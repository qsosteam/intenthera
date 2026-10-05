#!/usr/bin/env python3
"""Deterministically copy approved pack-source sections into a knowledge pack."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile

from validate_run import claim_audit_hash, normalized_section_bytes as normalized_bytes, reject_run_symlinks, validate_claim_dependencies


COMPILER_VERSION = "1.0.0"
SECTION_ID = re.compile(r"SEC-[A-Za-z0-9][A-Za-z0-9_-]{0,59}")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def reject_constant(value: str) -> None:
    raise ValueError(f"non-finite JSON number is not permitted: {value}")


def load_json(path: Path, content: bytes | None = None) -> dict:
    value = json.loads((content if content is not None else path.read_bytes()).decode("utf-8"), parse_constant=reject_constant)
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def canonical_hash(value: object) -> str:
    return sha256_bytes(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))


def safe_source(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative:
        raise ValueError("section path must be a non-empty string")
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError as exc:
        raise ValueError(f"section path escapes pack-source: {relative}") from exc
    return candidate


def safe_output(root: Path, filename: str) -> Path:
    candidate = (root / filename).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError as exc:
        raise ValueError(f"section output escapes handbook: {filename}") from exc
    return candidate


def read_jsonl(path: Path) -> dict[str, dict]:
    records = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        record = json.loads(line, parse_constant=reject_constant)
        if not isinstance(record, dict):
            raise ValueError(f"record must be a JSON object at {path}:{number}")
        record_id = record.get("id")
        if not isinstance(record_id, str) or record_id in records:
            raise ValueError(f"invalid or duplicate record id at {path}:{number}")
        records[record_id] = record
    return records


def compile_pack(run: Path) -> Path:
    reject_run_symlinks(run)
    source_root = run / "pack-source"
    claims = read_jsonl(run / "claims.jsonl")
    audits = read_jsonl(run / "audits.jsonl")
    sources = read_jsonl(run / "sources.jsonl")
    evidence = read_jsonl(run / "evidence.jsonl")
    passing_audits: dict[str, set[str]] = {}
    for audit in audits.values():
        subject_ids = audit.get("subject_ids")
        subject_hashes = audit.get("subject_hashes")
        if (
            audit.get("result") != "pass"
            or audit.get("status") != "completed"
            or audit.get("author_role") != "citation_auditor"
            or audit.get("check_type") != "material_claim_semantic"
            or not isinstance(subject_ids, list)
            or not isinstance(subject_hashes, list)
            or len(subject_ids) != len(subject_hashes)
        ):
            continue
        for subject_id, subject_hash in zip(subject_ids, subject_hashes):
            if isinstance(subject_id, str) and isinstance(subject_hash, str):
                passing_audits.setdefault(subject_id, set()).add(subject_hash)
    section_map_bytes = (source_root / "section-map.json").read_bytes()
    section_map = load_json(source_root / "section-map.json", section_map_bytes)
    sections = section_map.get("sections")
    if not isinstance(sections, list):
        raise ValueError("section-map sections must be an array")
    seen: set[str] = set()
    prepared = []
    for entry in sections:
        if not isinstance(entry, dict):
            raise ValueError("each section-map entry must be an object")
        section_id = entry.get("id")
        if not isinstance(section_id, str) or not SECTION_ID.fullmatch(section_id) or section_id in seen:
            raise ValueError("section IDs must be unique and match SEC-[A-Za-z0-9][A-Za-z0-9_-]{0,59}")
        seen.add(section_id)
        if entry.get("status") != "approved":
            raise ValueError(f"section is not approved: {section_id}")
        source = safe_source(source_root, entry.get("path", ""))
        if not source.is_file():
            raise ValueError(f"missing section source: {source}")
        # Approval and rendering must refer to the same immutable read snapshot.
        source_bytes = source.read_bytes()
        raw_hash = sha256_bytes(source_bytes)
        if raw_hash != entry.get("sha256"):
            raise ValueError(f"section hash mismatch: {section_id}")
        claim_ids = entry.get("claim_ids")
        if not isinstance(claim_ids, list) or not claim_ids or any(not isinstance(claim_id, str) for claim_id in claim_ids):
            raise ValueError(f"section {section_id} claim_ids must be a non-empty array of strings")
        owner = entry.get("owner")
        reviewer = entry.get("reviewer")
        approval = entry.get("approval_receipt")
        if not isinstance(owner, str) or not owner or not isinstance(reviewer, str) or not reviewer or owner == reviewer:
            raise ValueError(f"section {section_id} requires distinct owner and reviewer")
        if (
            not isinstance(approval, dict)
            or approval.get("status") != "approved"
            or approval.get("reviewer") != reviewer
            or approval.get("section_sha256") != raw_hash
            or approval.get("claim_ids_sha256") != canonical_hash(claim_ids)
        ):
            raise ValueError(f"section {section_id} has an invalid approval receipt")
        title = entry.get("title") or section_id
        if not isinstance(title, str) or "\n" in title or "\r" in title:
            raise ValueError(f"section {section_id} title must be a single-line string")
        competencies = entry.get("competencies", [])
        if not isinstance(competencies, list) or any(not isinstance(item, str) for item in competencies):
            raise ValueError(f"section {section_id} competencies must be an array of strings")
        for claim_id in claim_ids:
            claim = claims.get(claim_id)
            if claim is None:
                raise ValueError(f"section {section_id} references unknown claim {claim_id}")
            if claim.get("status") != "accepted" or claim.get("author_role") != "consolidator":
                raise ValueError(f"section {section_id} references an unaccepted or non-consolidator claim {claim_id}")
            if claim.get("claim_type") not in ("source_assertion", "observation", "inference", "recommendation"):
                raise ValueError(f"section {section_id} references an invalid claim type {claim_id}")
            if (
                claim.get("material") is True
                and claim.get("claim_type") in ("source_assertion", "observation")
                and claim_audit_hash(claim, sources, evidence) not in passing_audits.get(claim_id, set())
            ):
                raise ValueError(f"section {section_id} references unaudited material factual claim {claim_id}")
            dependency_errors = []
            validate_claim_dependencies(claim, sources, evidence, dependency_errors)
            if dependency_errors:
                raise ValueError("; ".join(dependency_errors))
        prepared.append((entry, normalized_bytes(source_bytes)))
    temporary = Path(tempfile.mkdtemp(prefix="pack-build-", dir=run))
    try:
        handbook = temporary / "handbook"
        handbook.mkdir(parents=True)
        index_lines = ["# Knowledge pack", "", "Status: `provisional`", "", "## Sections", ""]
        load_lines = ["# Load map", "", "Load only the sections relevant to the question.", ""]
        manifest_files = []
        for entry, content in prepared:
            output_name = f"{entry['id']}.md"
            output = safe_output(handbook, output_name)
            output.write_bytes(content)
            title = entry.get("title") or entry["id"]
            index_lines.append(f"- [{title}](handbook/{output_name})")
            load_lines.append(f"- `{entry['id']}`: {', '.join(entry.get('competencies', [])) or 'unspecified'}")
            manifest_files.append({"path": f"handbook/{output_name}", "sha256": sha256_bytes(content), "source_sha256": entry["sha256"], "claim_ids": entry.get("claim_ids", [])})
        index_path = temporary / "INDEX.md"
        load_path = temporary / "LOAD.md"
        index_path.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
        load_path.write_text("\n".join(load_lines) + "\n", encoding="utf-8")
        manifest_files.extend([
            {"path": "INDEX.md", "sha256": sha256_bytes(index_path.read_bytes()), "generated": True},
            {"path": "LOAD.md", "sha256": sha256_bytes(load_path.read_bytes()), "generated": True},
        ])
        manifest = {"compiler_version": COMPILER_VERSION, "section_map_sha256": sha256_bytes(section_map_bytes), "files": manifest_files}
        (temporary / "pack-manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        destination = run / "pack"
        if destination.exists() and any(destination.iterdir()):
            raise ValueError("pack directory is not empty; preserve/supersede it before recompiling")
        if destination.exists():
            destination.rmdir()
        os.replace(temporary, destination)
        return destination
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    try:
        print(compile_pack(args.run.resolve()))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
