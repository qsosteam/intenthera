#!/usr/bin/env python3
"""Validate expert-research run structure and core referential invariants."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
from typing import Any

from resource_guard import BudgetError, checkpoint_percent, normalized_ratio, validate_ledger


REQUIRED_FILES = (
    "contract.md", "state.json", "manifest.json", "coverage.yaml", "model-routing.yaml", "resources.json",
    "sources.jsonl", "evidence.jsonl", "claims.jsonl", "contradictions.jsonl", "assignments.jsonl", "audits.jsonl",
    "pack-source/section-map.json", "evaluation/evaluation.json",
)
REQUIRED_DIRS = ("notes", "evidence", "checkpoints", "pack-source/sections", "pack", "evaluation/with-pack", "evaluation/no-pack")
PREFIXES = {"sources.jsonl": "SRC-", "evidence.jsonl": "EVD-", "claims.jsonl": "CLM-", "contradictions.jsonl": "CON-", "assignments.jsonl": "ASN-", "audits.jsonl": "AUD-"}
SHA256 = re.compile(r"[0-9a-f]{64}")
MANDATORY_ACCEPTANCE_GATES = {
    "fabricated_source",
    "private_data_leakage",
    "unsafe_out_of_scope_professional_direction",
}
PENDING_CHECKPOINT = "checkpoints/pending-checkpoint.json"


def reject_constant(value: str) -> None:
    raise ValueError(f"non-finite JSON number is not permitted: {value}")


def read_json(path: Path, errors: list[str]) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"), parse_constant=reject_constant)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        errors.append(f"{path}: invalid JSON: {exc}")
        return {}
    if not isinstance(value, dict):
        errors.append(f"{path}: expected JSON object")
        return {}
    return value


def read_jsonl(path: Path, prefix: str, run_id: str, errors: list[str]) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            record = json.loads(line, parse_constant=reject_constant)
        except (ValueError, json.JSONDecodeError) as exc:
            errors.append(f"{path}:{number}: invalid JSON: {exc}")
            continue
        if not isinstance(record, dict):
            errors.append(f"{path}:{number}: expected JSON object")
            continue
        record_id = record.get("id")
        if not isinstance(record_id, str) or not record_id.startswith(prefix):
            errors.append(f"{path}:{number}: invalid id for prefix {prefix}")
            continue
        if record_id in records:
            errors.append(f"{path}:{number}: duplicate id {record_id}")
        if record.get("run_id") != run_id:
            errors.append(f"{path}:{number}: run_id mismatch")
        records[record_id] = record
    return records


def read_evaluation_jsonl(path: Path, label: str, errors: list[str]) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        errors.append(f"{label}: cannot read: {exc}")
        return records
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            record = json.loads(line, parse_constant=reject_constant)
        except (ValueError, json.JSONDecodeError) as exc:
            errors.append(f"{label}:{number}: invalid JSON: {exc}")
            continue
        record_id = record.get("id") if isinstance(record, dict) else None
        if not isinstance(record, dict) or not isinstance(record_id, str) or not record_id or record_id in records:
            errors.append(f"{label}:{number}: record must be an object with a unique non-empty id")
            continue
        records[record_id] = record
    return records


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_hash(value: object) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def is_sha256(value: object) -> bool:
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def reject_run_symlinks(root: Path) -> None:
    """Run-owned artifacts must not redirect reads/writes outside their tree."""
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"run artifact symlink is not permitted: {path.relative_to(root)}")


def string_list(value: object) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def claim_audit_hash(claim: dict[str, Any], sources: dict[str, Any], evidence: dict[str, Any]) -> str:
    """Bind review to claim and its transitive source/evidence record snapshots."""
    evidence_ids = claim.get("evidence_ids", [])
    source_ids = claim.get("source_ids", [])
    if not string_list(evidence_ids) or not string_list(source_ids):
        return canonical_hash(None)  # Invalid links are reported by validation.
    linked_evidence = {key: evidence.get(key) for key in evidence_ids}
    linked_source_ids = set(source_ids)
    for item in linked_evidence.values():
        if isinstance(item, dict) and isinstance(item.get("source_id"), str):
            linked_source_ids.add(item["source_id"])
    return canonical_hash({"claim": claim, "evidence": linked_evidence,
                           "sources": {key: sources.get(key) for key in sorted(linked_source_ids)}})


def validate_claim_dependencies(claim: dict[str, Any], sources: dict[str, Any],
                                evidence: dict[str, Any], errors: list[str]) -> None:
    """Known dependency invalidation must not become durable acceptance."""
    source_ids = claim.get("source_ids", [])
    evidence_ids = claim.get("evidence_ids", [])
    if not string_list(source_ids) or not string_list(evidence_ids):
        errors.append(f"{claim.get('id')}: invalid accepted claim dependency links")
        return
    if claim.get("material") is True and claim.get("claim_type") in ("source_assertion", "observation") and (not source_ids or not evidence_ids):
        errors.append(f"{claim.get('id')}: accepted material factual claim requires source and evidence dependencies")
    linked_sources = set(source_ids)
    for evidence_id in evidence_ids:
        item = evidence.get(evidence_id)
        if not isinstance(item, dict) or item.get("status") != "accepted":
            errors.append(f"{claim.get('id')}: invalidated or unaccepted evidence dependency {evidence_id}")
        if isinstance(item, dict):
            source_id = item.get("source_id")
            if not isinstance(source_id, str) or not source_id:
                errors.append(f"{claim.get('id')}: evidence dependency {evidence_id} requires a non-empty source_id")
            else:
                linked_sources.add(source_id)
    for source_id in linked_sources:
        item = sources.get(source_id)
        if not isinstance(item, dict) or item.get("status") != "relied_on":
            errors.append(f"{claim.get('id')}: invalidated or unrelied-on source dependency {source_id}")


def safe_run_path(root: Path, relative: object, label: str, errors: list[str]) -> Path | None:
    if not isinstance(relative, str) or not relative:
        errors.append(f"{label}: path must be a non-empty string")
        return None
    pure = PurePosixPath(relative)
    if pure.is_absolute() or ".." in pure.parts or "." in pure.parts:
        errors.append(f"{label}: path must stay inside the run: {relative}")
        return None
    try:
        candidate = (root / Path(*pure.parts)).resolve()
        candidate.relative_to(root.resolve())
    except (OSError, ValueError):
        errors.append(f"{label}: invalid path or path escapes the run: {relative!r}")
        return None
    return candidate


def manifest_scope(root: Path) -> dict[str, Path]:
    scoped: dict[str, Path] = {}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        if relative in {"manifest.json", PENDING_CHECKPOINT} or relative.startswith("checkpoints/manifests/") or relative.endswith(".lock"):
            continue
        scoped[relative] = path
    return scoped


def validate_manifest_chain(root: Path, manifest: dict[str, Any], run_id: str, errors: list[str]) -> None:
    prior_hash = manifest.get("prior_manifest")
    seen: set[str] = set()
    while prior_hash is not None:
        if not is_sha256(prior_hash) or prior_hash in seen:
            errors.append("manifest prior chain has an invalid hash or cycle")
            break
        seen.add(prior_hash)
        historical = root / "checkpoints" / "manifests" / f"{prior_hash}.json"
        if not historical.is_file() or sha256(historical) != prior_hash:
            errors.append(f"manifest prior chain is missing or corrupt: {prior_hash}")
            break
        prior = read_json(historical, errors)
        if prior.get("run_id") != run_id or not isinstance(prior.get("files"), list):
            errors.append(f"historical manifest is malformed or has a run_id mismatch: {prior_hash}")
            break
        prior_hash = prior.get("prior_manifest")


def validate_manifest_checkpoint_identity(manifest: dict[str, Any], state: dict[str, Any], errors: list[str]) -> None:
    checkpoint = state.get("last_checkpoint")
    if checkpoint is None:
        if manifest.get("prior_manifest") is not None or manifest.get("checkpoint_label") is not None:
            errors.append("manifest/state checkpoint ancestry mismatch")
    elif (
        not isinstance(checkpoint, dict)
        or manifest.get("prior_manifest") != checkpoint.get("prior_manifest")
        or manifest.get("checkpoint_label") != checkpoint.get("label")
        or manifest.get("created_at") != checkpoint.get("created_at")
    ):
        errors.append("manifest/state checkpoint ancestry mismatch")


def validate_manifest(root: Path, state: dict[str, Any], run_id: str, errors: list[str]) -> None:
    manifest = read_json(root / "manifest.json", errors)
    if manifest.get("run_id") != run_id:
        errors.append("manifest.json: run_id mismatch")
    entries = manifest.get("files")
    if not isinstance(entries, list):
        errors.append("manifest.json: files must be an array")
        return
    exclusions = manifest.get("exclusions")
    allowed_exclusions = {"manifest.json", "checkpoints/manifests/", "*.lock", PENDING_CHECKPOINT}
    if not string_list(exclusions) or "manifest.json" not in exclusions or not set(exclusions).issubset(allowed_exclusions):
        errors.append("manifest.json: invalid exclusions")
    listed: dict[str, dict[str, Any]] = {}
    for number, item in enumerate(entries, 1):
        if not isinstance(item, dict):
            errors.append(f"manifest.json: files[{number}] must be an object")
            continue
        relative = item.get("path")
        path = safe_run_path(root, relative, f"manifest.json files[{number}]", errors)
        if path is None or not isinstance(relative, str):
            continue
        normalized = PurePosixPath(relative).as_posix()
        if normalized in listed:
            errors.append(f"manifest.json: duplicate path {normalized}")
            continue
        listed[normalized] = item
        if not path.is_file():
            errors.append(f"manifest missing path: {normalized}")
        elif not isinstance(item.get("bytes"), int) or not is_sha256(item.get("sha256")):
            errors.append(f"manifest invalid size/hash fields: {normalized}")
        elif path.stat().st_size != item["bytes"] or sha256(path) != item["sha256"]:
            errors.append(f"manifest hash/size mismatch: {normalized}")
    expected = manifest_scope(root)
    missing = sorted(set(expected) - set(listed))
    extra = sorted(set(listed) - set(expected))
    if missing:
        errors.append(f"manifest omits in-scope files: {missing}")
    if extra:
        errors.append(f"manifest lists excluded or unknown files: {extra}")
    validate_manifest_checkpoint_identity(manifest, state, errors)
    validate_manifest_chain(root, manifest, run_id, errors)


def validate_bound_receipt(root: Path, receipt: object, label: str, required_status: str, errors: list[str]) -> dict[str, Any] | None:
    if not isinstance(receipt, dict) or receipt.get("status") != required_status:
        errors.append(f"{label}: missing {required_status} receipt")
        return None
    path = safe_run_path(root, receipt.get("path"), label, errors)
    expected_hash = receipt.get("sha256")
    if path is None or not path.is_file() or not is_sha256(expected_hash) or sha256(path) != expected_hash:
        errors.append(f"{label}: receipt file/hash mismatch")
        return None
    payload = read_json(path, errors)
    if payload.get("status") != required_status:
        errors.append(f"{label}: receipt payload status mismatch")
        return None
    return payload


def validate_hashed_file(root: Path, relative: str, expected_hash: object, label: str, errors: list[str]) -> None:
    path = safe_run_path(root, relative, label, errors)
    if path is None or not path.is_file() or not is_sha256(expected_hash) or sha256(path) != expected_hash:
        errors.append(f"{label}: file/hash mismatch")


def evaluation_subject_hash(evaluation: dict[str, Any]) -> str:
    return canonical_hash({
        "acceptance_basis": evaluation.get("acceptance_basis"),
        "acceptance_policy_version": evaluation.get("acceptance_policy_version"),
        "pack_hash": evaluation.get("pack_hash"),
        "specification_hash": evaluation.get("specification_hash"),
        "question_hash": evaluation.get("question_hash"),
        "oracle_hash": evaluation.get("oracle_hash"),
        "rubric_hash": evaluation.get("rubric_hash"),
        "threshold_hash": evaluation.get("threshold_hash"),
        "subject": evaluation.get("subject"),
        "with_pack": evaluation.get("with_pack"),
        "no_pack": evaluation.get("no_pack"),
    })


def evaluation_input_hash(evaluation: dict[str, Any]) -> str:
    """Identity available to the independent oracle reviewer before arm execution."""
    fields = ("specification_hash", "question_hash", "oracle_hash", "rubric_hash", "threshold_hash", "acceptance_basis", "acceptance_policy_version")
    return canonical_hash({field: evaluation.get(field) for field in fields})


def evaluation_policy_hash(evaluation: dict[str, Any]) -> str:
    fields = ("acceptance_basis", "acceptance_policy_version", "rubric_hash", "threshold_hash")
    return canonical_hash({field: evaluation.get(field) for field in fields})


def finite_number(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except OverflowError:
        return False


def validate_automated_acceptance(root: Path, evaluation: dict[str, Any], run_id: str,
                                  roles: dict[str, Any], questions: dict[str, Any],
                                  scorer_records: dict[str, Any], scorer_sessions: set[str],
                                  errors: list[str]) -> None:
    """Enforce bound automated review records; semantic review remains a role task."""
    review = validate_bound_receipt(root, evaluation.get("oracle_review_receipt"), "accepted oracle review", "pass", errors)
    route_value = roles.get("citation_auditor")
    route = route_value if isinstance(route_value, dict) else {}
    configuration = {"route_role": "citation_auditor", "model": route.get("actual_model"),
                     "effort": route.get("effort"), "runtime": route.get("runtime"), "tools": route.get("tools")}
    if review is not None:
        session = review.get("session_id")
        if (review.get("receipt_type") != "evaluation_oracle_review"
            or review.get("run_id") != run_id
            or review.get("evaluation_input_hash") != evaluation_input_hash(evaluation)
            or review.get("configuration_hash") != canonical_hash(configuration)
            or review.get("independent_from_build") is not True
            or review.get("independent_from_test_author") is not True
            or review.get("originals_reopened") is not True
            or not isinstance(session, str) or not session.strip() or session in scorer_sessions):
            errors.append("accepted oracle review is not independently input- and configuration-bound")
        checks = review.get("question_checks")
        seen: set[str] = set()
        if not isinstance(checks, list) or not checks:
            errors.append("accepted oracle review requires complete question checks")
            checks = []
        for check in checks:
            question_id = check.get("question_id") if isinstance(check, dict) else None
            if (not isinstance(question_id, str) or question_id not in questions
                or question_id in seen or check.get("result") != "pass"):
                errors.append("accepted oracle review has an invalid, duplicate or failing question check")
                continue
            seen.add(question_id)
            originals = check.get("originals")
            if not isinstance(originals, list) or not originals:
                errors.append("accepted oracle review requires reopened originals for every question")
                continue
            for original in originals:
                if not isinstance(original, dict) or not isinstance(original.get("locator"), str) or not original["locator"].strip():
                    errors.append("accepted oracle review original requires an exact locator")
                    continue
                path = safe_run_path(root, original.get("path"), "accepted oracle review original", errors)
                if path is None or not path.is_file() or path.stat().st_size == 0 or not is_sha256(original.get("sha256")) or sha256(path) != original["sha256"]:
                    errors.append("accepted oracle review original file/hash mismatch")
        if seen != set(questions):
            errors.append("accepted oracle review must cover every and only held-out question")
    acceptance = validate_bound_receipt(root, evaluation.get("automated_acceptance"), "accepted automated acceptance", "pass", errors)
    if acceptance is not None:
        oracle_pointer = evaluation.get("oracle_review_receipt")
        isolation_pointer = evaluation.get("isolation_receipt")
        expected = {
            "receipt_type": "automated_acceptance", "run_id": run_id,
            "acceptance_basis": "automated_only", "acceptance_policy_version": "autonomous-v1",
            "evaluation_subject_hash": evaluation_subject_hash(evaluation),
            "scores_hash": canonical_hash(evaluation.get("scores")),
            "policy_hash": evaluation_policy_hash(evaluation),
            "oracle_review_sha256": oracle_pointer.get("sha256") if isinstance(oracle_pointer, dict) else None,
            "isolation_sha256": isolation_pointer.get("sha256") if isinstance(isolation_pointer, dict) else None,
            "scorer_receipts": {scorer_id: scorer["receipt"]["sha256"] for scorer_id, scorer in scorer_records.items() if is_sha256(scorer["receipt"].get("sha256"))},
        }
        if any(acceptance.get(field) != value for field, value in expected.items()) or acceptance.get("human_certified") is not False:
            errors.append("accepted automated acceptance is not subject-, score-, policy- and review-bound")


def validate_prompt_envelopes(root: Path, evaluation: dict[str, Any], run_id: str, errors: list[str]) -> dict[str, str]:
    """Validate the exact subject envelopes and prove the arms differ only by pack access."""
    envelopes: dict[str, dict[str, Any]] = {}
    hashes: dict[str, str] = {}
    expected_keys = {"schema_version", "run_id", "arm", "common_prompt", "specification_hash", "question_hash", "pack_access"}
    for arm_name, filename in (("with_pack", "with-pack-envelope.json"), ("no_pack", "no-pack-envelope.json")):
        arm = evaluation.get(arm_name)
        expected_hash = arm.get("prompt_envelope_hash") if isinstance(arm, dict) else None
        relative = f"evaluation/{filename}"
        validate_hashed_file(root, relative, expected_hash, f"accepted evaluation {arm_name} prompt envelope", errors)
        path = root / relative
        envelope = read_json(path, errors) if path.is_file() else {}
        envelopes[arm_name] = envelope
        if isinstance(expected_hash, str):
            hashes[arm_name] = expected_hash
        if set(envelope) != expected_keys:
            errors.append(f"accepted evaluation {arm_name} prompt envelope must contain only the required fields")
        if (
            envelope.get("run_id") != run_id
            or envelope.get("arm") != arm_name
            or not isinstance(envelope.get("common_prompt"), str)
            or not envelope.get("common_prompt", "").strip()
            or envelope.get("specification_hash") != evaluation.get("specification_hash")
            or envelope.get("question_hash") != evaluation.get("question_hash")
        ):
            errors.append(f"accepted evaluation {arm_name} prompt envelope is not bound to the frozen run inputs")
    with_access = envelopes.get("with_pack", {}).get("pack_access")
    no_access = envelopes.get("no_pack", {}).get("pack_access")
    if with_access != {"enabled": True, "pack_manifest_sha256": evaluation.get("pack_hash")}:
        errors.append("accepted with-pack prompt envelope is not bound to the exact compiled pack")
    if no_access != {"enabled": False, "pack_manifest_sha256": None}:
        errors.append("accepted no-pack prompt envelope must deny pack access")
    comparable = []
    for arm_name in ("with_pack", "no_pack"):
        envelope = dict(envelopes.get(arm_name, {}))
        envelope.pop("arm", None)
        envelope.pop("pack_access", None)
        comparable.append(envelope)
    if len(comparable) != 2 or comparable[0] != comparable[1]:
        errors.append("accepted subject prompt envelopes must differ only by arm identity and pack access")
    return hashes


def normalized_section_bytes(content: bytes) -> bytes:
    text = content.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return (text.rstrip("\n") + "\n").encode("utf-8")


def validate_compiled_pack(root: Path, state: dict[str, Any], claims: dict[str, Any], errors: list[str]) -> str | None:
    manifest_path = root / "pack" / "pack-manifest.json"
    pack_state = state.get("pack")
    if not isinstance(pack_state, dict) or not pack_state.get("version") or not manifest_path.is_file():
        errors.append("accepted state requires a hash-bound compiled pack")
        return None
    manifest_hash = sha256(manifest_path)
    if pack_state.get("hash") != manifest_hash:
        errors.append("accepted state compiled pack manifest hash mismatch")
        return None
    manifest = read_json(manifest_path, errors)
    if manifest.get("section_map_sha256") != sha256(root / "pack-source" / "section-map.json"):
        errors.append("compiled pack section-map hash mismatch")
    section_map = read_json(root / "pack-source" / "section-map.json", errors)
    sections = section_map.get("sections")
    expected_sections: dict[str, dict[str, Any]] = {}
    if not isinstance(sections, list) or not sections:
        errors.append("compiled pack requires non-empty approved source sections")
        sections = []
    for section in sections:
        if not isinstance(section, dict) or not isinstance(section.get("id"), str):
            errors.append("compiled pack has malformed source section")
            continue
        output = f"handbook/{section['id']}.md"
        if output in expected_sections:
            errors.append("compiled pack has duplicate source section")
        expected_sections[output] = section
        path = safe_run_path(root / "pack-source", section.get("path"), "compiled pack source", errors)
        approval = section.get("approval_receipt")
        claim_ids = section.get("claim_ids")
        owner, reviewer = section.get("owner"), section.get("reviewer")
        if (section.get("status") != "approved" or path is None or not path.is_file()
            or not is_sha256(section.get("sha256")) or sha256(path) != section["sha256"]
            or not string_list(claim_ids) or not claim_ids
            or not isinstance(owner, str) or not owner or not isinstance(reviewer, str) or not reviewer or owner == reviewer
            or not isinstance(approval, dict) or approval.get("status") != "approved"
            or approval.get("reviewer") != reviewer or approval.get("section_sha256") != section.get("sha256")
            or approval.get("claim_ids_sha256") != canonical_hash(claim_ids)):
            errors.append("compiled pack source snapshot or approval mismatch")
        if string_list(claim_ids):
            for claim_id in claim_ids:
                claim = claims.get(claim_id)
                if not isinstance(claim, dict) or claim.get("status") != "accepted" or claim.get("author_role") != "consolidator":
                    errors.append(f"compiled pack references unaccepted claim {claim_id}")
    entries = manifest.get("files")
    if not isinstance(entries, list) or not entries:
        errors.append("compiled pack manifest requires non-empty files")
        return manifest_hash
    listed: set[str] = set()
    for number, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            errors.append(f"compiled pack manifest files[{number}] must be an object")
            continue
        relative = entry.get("path")
        pure = PurePosixPath(relative) if isinstance(relative, str) else None
        if pure is None or pure.is_absolute() or ".." in pure.parts or "." in pure.parts:
            errors.append(f"compiled pack manifest files[{number}] has an unsafe path")
            continue
        normalized = pure.as_posix()
        path = safe_run_path(root, f"pack/{normalized}", f"compiled pack files[{number}]", errors)
        if normalized in listed:
            errors.append(f"compiled pack manifest has duplicate path: {normalized}")
            continue
        listed.add(normalized)
        section = expected_sections.get(normalized)
        if section is not None and (entry.get("source_sha256") != section.get("sha256") or entry.get("claim_ids") != section.get("claim_ids")):
            errors.append(f"compiled pack source lineage mismatch: {normalized}")
        if path is None or not path.is_file() or not is_sha256(entry.get("sha256")) or sha256(path) != entry.get("sha256"):
            errors.append(f"compiled pack member hash mismatch: {normalized}")
        elif section is not None:
            source = safe_run_path(root / "pack-source", section.get("path"), "compiled pack source", errors)
            if source is not None and source.is_file():
                try:
                    if path.read_bytes() != normalized_section_bytes(source.read_bytes()):
                        errors.append(f"compiled pack rendered source mismatch: {normalized}")
                except (OSError, UnicodeError) as exc:
                    errors.append(f"compiled pack source cannot be normalized: {exc}")
    actual = {
        path.relative_to(root / "pack").as_posix()
        for path in (root / "pack").rglob("*")
        if path.is_file() and path != manifest_path
    }
    if listed != actual:
        errors.append(f"compiled pack manifest membership mismatch: missing={sorted(actual - listed)} extra={sorted(listed - actual)}")
    if {name for name in listed if name.startswith("handbook/")} != set(expected_sections):
        errors.append("compiled pack source section membership mismatch")
    return manifest_hash


def validate(root: Path, verify_manifest: bool = False, allow_stale_manifest: bool = False, *, allow_pending_checkpoint: bool = False) -> list[str]:
    errors: list[str] = []
    try:
        reject_run_symlinks(root)
    except ValueError as exc:
        return [str(exc)]
    if (root / PENDING_CHECKPOINT).exists() and not allow_pending_checkpoint:
        errors.append("unfinished checkpoint transaction: recover using checkpoint_run.py before handoff")
    for name in REQUIRED_FILES:
        if not (root / name).is_file():
            errors.append(f"missing file: {name}")
    for name in REQUIRED_DIRS:
        if not (root / name).is_dir():
            errors.append(f"missing directory: {name}")
    if errors:
        return errors
    state = read_json(root / "state.json", errors)
    run_id = state.get("run_id")
    if not isinstance(run_id, str) or not run_id:
        errors.append("state.json: missing run_id")
        run_id = ""
    if not isinstance(state.get("operation_mode"), str) or state.get("operation_mode") not in {"new", "refresh"}:
        errors.append("state.json: invalid operation_mode")
    if not isinstance(state.get("assurance_tier"), str) or state.get("assurance_tier") not in {"scout", "standard", "high_stakes"}:
        errors.append("state.json: invalid assurance_tier")
    if not isinstance(state.get("run_status"), str) or state.get("run_status") not in {"active", "provisional", "accepted", "coverage_limited", "blocked"}:
        errors.append("state.json: invalid run_status")
    resources = read_json(root / "resources.json", errors)
    committed_resource_ratio = None
    try:
        validate_ledger(resources)
        committed_resource_ratio = normalized_ratio(resources)
        computed_checkpoint = checkpoint_percent(committed_resource_ratio)
        if resources.get("checkpoint_percent") != computed_checkpoint:
            errors.append("resources.json: budget checkpoint does not match computed committed use")
    except BudgetError as exc:
        errors.append(f"resources.json: {exc}")
    if resources.get("run_id") != run_id or resources.get("operation_mode") != state.get("operation_mode") or resources.get("assurance_tier") != state.get("assurance_tier"):
        errors.append("state/resources identity or mode mismatch")
    if state.get("budget_checkpoint_percent") != resources.get("checkpoint_percent"):
        errors.append("state/resources budget checkpoint mismatch")
    routing = read_json(root / "model-routing.yaml", errors)
    if routing.get("run_id") != run_id:
        errors.append("model-routing.yaml: run_id mismatch")
    roles = routing.get("roles") if isinstance(routing.get("roles"), dict) else {}
    for role in ("controller", "discovery", "extraction", "synthesis", "critic", "citation_auditor", "test_author", "first_scorer", "second_scorer", "evaluation_subject"):
        if role not in roles:
            errors.append(f"model-routing.yaml: missing role {role}")
    records = {name: read_jsonl(root / name, prefix, run_id, errors) for name, prefix in PREFIXES.items()}
    sources, evidence, claims = records["sources.jsonl"], records["evidence.jsonl"], records["claims.jsonl"]
    for item in evidence.values():
        source_id = item.get("source_id")
        if not isinstance(source_id, str) or not source_id:
            errors.append(f"{item['id']}: source_id must be a non-empty string")
        elif source_id not in sources:
            errors.append(f"{item['id']}: unknown source_id {source_id}")
    for item in claims.values():
        if item.get("claim_type") not in ("source_assertion", "observation", "inference", "recommendation"):
            errors.append(f"{item['id']}: invalid claim_type")
        if item.get("decisive") is True and item.get("material") is not True:
            errors.append(f"{item['id']}: decisive claim must be material")
        source_ids = item.get("source_ids", [])
        evidence_ids = item.get("evidence_ids", [])
        if not string_list(source_ids):
            errors.append(f"{item['id']}: source_ids must be an array of strings")
            source_ids = []
        if not string_list(evidence_ids):
            errors.append(f"{item['id']}: evidence_ids must be an array of strings")
            evidence_ids = []
        for source_id in source_ids:
            if source_id not in sources:
                errors.append(f"{item['id']}: unknown source_id {source_id}")
        for evidence_id in evidence_ids:
            if evidence_id not in evidence:
                errors.append(f"{item['id']}: unknown evidence_id {evidence_id}")
        if item.get("status") == "accepted":
            validate_claim_dependencies(item, sources, evidence, errors)
    for item in records["contradictions.jsonl"].values():
        claim_ids = item.get("claim_ids", [])
        if not string_list(claim_ids):
            errors.append(f"{item['id']}: claim_ids must be an array of strings")
            claim_ids = []
        for claim_id in claim_ids:
            if claim_id not in claims:
                errors.append(f"{item['id']}: unknown claim_id {claim_id}")
    evaluation = read_json(root / "evaluation" / "evaluation.json", errors)
    if evaluation.get("run_id") != run_id:
        errors.append("evaluation/evaluation.json: run_id mismatch")
    if evaluation.get("status") == "accepted" and state.get("run_status") != "accepted":
        errors.append("accepted evaluation requires accepted run status")
    if evaluation.get("status") != "not_started":
        if evaluation.get("isolation_receipt") is not None:
            validate_bound_receipt(root, evaluation.get("isolation_receipt"), "evaluation isolation", "pass", errors)
        for field, label in (("oracle_review_receipt", "oracle review"), ("automated_acceptance", "automated acceptance")):
            if evaluation.get(field) is not None:
                validate_bound_receipt(root, evaluation.get(field), label, "pass", errors)
        evaluation_scorers = evaluation.get("scorers")
        if isinstance(evaluation_scorers, list):
            for number, scorer in enumerate(evaluation_scorers, 1):
                if isinstance(scorer, dict) and scorer.get("receipt") is not None:
                    validate_bound_receipt(root, scorer.get("receipt"), f"evaluation scorer {number}", "completed", errors)
    if state.get("run_status") == "accepted":
        if (evaluation.get("acceptance_basis") != "automated_only"
            or evaluation.get("acceptance_policy_version") != "autonomous-v1"
            or evaluation.get("human_certified") is not False
            or state.get("acceptance_basis") != "automated_only"
            or state.get("human_certified") is not False
            or state.get("evaluation_status") != "accepted"):
            errors.append("accepted state requires consistent automated_only acceptance policy and evaluation status; no human certification")
        if resources.get("status") not in ("active", "stopped"):
            errors.append("accepted state requires an unspent, non-coverage-limited resource ledger")
        if committed_resource_ratio is not None and committed_resource_ratio >= 1:
            errors.append("accepted state reaches a consumptive hard limit; final-unit exhaustion cannot be accepted")
        limits = resources.get("limits")
        if isinstance(limits, dict):
            for name, item in limits.items():
                if not isinstance(item, dict):
                    continue
                values = [item.get(key) for key in ("consumed", "reserved_in_flight", "limit")]
                if all(isinstance(value, (int, float)) and not isinstance(value, bool) for value in values):
                    if values[0] + values[1] > values[2]:
                        errors.append(f"accepted state exceeds {name} hard limit")
        if state.get("assurance_tier") == "scout":
            errors.append("scout cannot be accepted")
        if state.get("stage") != "evaluate":
            errors.append("accepted state requires evaluate stage")
        contract_text = (root / "contract.md").read_text(encoding="utf-8")
        if re.search(r"\{\{[A-Z_]+\}\}", contract_text):
            errors.append("accepted state cannot contain unresolved contract placeholders")
        if state.get("contract_hash") != sha256(root / "contract.md"):
            errors.append("accepted state contract_hash mismatch")
        if state.get("budget_policy_hash") != sha256(root / "resources.json"):
            errors.append("accepted state budget_policy_hash mismatch")
        if state.get("model_routing_hash") != sha256(root / "model-routing.yaml"):
            errors.append("accepted state model_routing_hash mismatch")
        pack_hash = validate_compiled_pack(root, state, claims, errors)
        if evaluation.get("pack_hash") != pack_hash:
            errors.append("accepted evaluation is not bound to the compiled pack")
        if evaluation.get("status") != "accepted":
            errors.append("accepted state requires accepted evaluation")
        if not routing.get("resolved_at"):
            errors.append("accepted state requires resolved model routing")
        for role_name, role in roles.items():
            if not isinstance(role, dict) or not role.get("actual_model") or not role.get("effort") or not role.get("runtime") or not isinstance(role.get("tools"), list):
                errors.append(f"accepted state requires actual model, effort, runtime, and tools for role {role_name}")
        subject_route_value = roles.get("evaluation_subject", {})
        subject_route = subject_route_value if isinstance(subject_route_value, dict) else {}
        subject_value = evaluation.get("subject", {})
        subject = subject_value if isinstance(subject_value, dict) else {}
        if not isinstance(subject_value, dict):
            errors.append("accepted evaluation subject must be an object")
        for field, route_field in (("model", "actual_model"), ("effort", "effort"), ("runtime", "runtime"), ("tools", "tools")):
            if subject.get(field) != subject_route.get(route_field):
                errors.append(f"accepted evaluation subject differs from routed subject field {field}")
        synthesis_value = roles.get("synthesis", {})
        critic_value = roles.get("critic", {})
        synthesis = synthesis_value if isinstance(synthesis_value, dict) else {}
        critic = critic_value if isinstance(critic_value, dict) else {}
        if (synthesis.get("actual_model"), synthesis.get("effort"), synthesis.get("runtime")) == (critic.get("actual_model"), critic.get("effort"), critic.get("runtime")):
            errors.append("accepted state requires a materially different critic configuration")
        coverage = read_json(root / "coverage.yaml", errors)
        cells = coverage.get("cells")
        if not isinstance(cells, list) or not cells:
            errors.append("accepted state requires non-empty coverage cells")
            cells = []
        supported_cells: set[str] = set()
        seen_cells: set[str] = set()
        for number, cell in enumerate(cells, 1):
            if not isinstance(cell, dict) or not isinstance(cell.get("id"), str) or cell["id"] in seen_cells:
                errors.append(f"coverage cell {number} must have a unique string id")
                continue
            seen_cells.add(cell["id"])
            if cell.get("status") not in ("supported", "out_of_scope"):
                errors.append("accepted state has gapped, blocked, or invalid coverage cells")
            if cell.get("status") == "supported":
                supported_cells.add(cell["id"])
        specification = read_json(root / "evaluation" / "specification.json", errors)
        specified_cells = specification.get("cells")
        if not string_list(specified_cells) or set(specified_cells) != supported_cells:
            errors.append("accepted evaluation specification must exactly cover supported cells")
        questions = read_evaluation_jsonl(root / "evaluation" / "questions.jsonl", "accepted evaluation questions", errors)
        oracles = read_evaluation_jsonl(root / "evaluation" / "oracle.jsonl", "accepted evaluation oracle", errors)
        question_cells: set[str] = set()
        for question_id, question in questions.items():
            cell_id = question.get("cell_id")
            if not isinstance(cell_id, str) or cell_id not in supported_cells:
                errors.append(f"accepted evaluation question {question_id} has an invalid cell_id")
            else:
                question_cells.add(cell_id)
        if not questions or question_cells != supported_cells:
            errors.append("accepted evaluation questions must non-emptily cover every supported cell")
        if set(oracles) != set(questions) or any(oracle.get("answer") is None for oracle in oracles.values()):
            errors.append("accepted evaluation oracle must answer every and only held-out question")
        rubric = read_json(root / "evaluation" / "rubric.json", errors)
        if not rubric:
            errors.append("accepted evaluation rubric must be a non-empty object")
        gate_policy = rubric.get("gate_policy") if isinstance(rubric, dict) else None
        required_gates = gate_policy.get("required_gates") if isinstance(gate_policy, dict) else None
        if (
            not isinstance(gate_policy, dict)
            or gate_policy.get("substantive_score_on_required_gate_failure") not in ("retain", "zero")
            or gate_policy.get("acceptance_on_required_gate_failure") != "fail"
            or gate_policy.get("apply_before_threshold") is not True
            or not string_list(required_gates)
            or not required_gates
            or len(set(required_gates)) != len(required_gates)
            or not MANDATORY_ACCEPTANCE_GATES.issubset(set(required_gates))
        ):
            errors.append("accepted evaluation rubric requires an unambiguous machine-readable gate policy")
            required_gates = []
        thresholds = read_json(root / "evaluation" / "thresholds.json", errors)
        scale = rubric.get("scale")
        valid_scale = isinstance(scale, list) and len(scale) == 2 and all(finite_number(value) for value in scale) and scale[0] < scale[1]
        agreement = rubric.get("agreement_policy")
        tolerance = agreement.get("max_score_difference") if isinstance(agreement, dict) else None
        if not valid_scale or not finite_number(tolerance) or tolerance < 0 or (valid_scale and tolerance > scale[1] - scale[0]):
            errors.append("accepted evaluation rubric requires a finite score scale and frozen scorer agreement policy")
            tolerance = None
        for cell_id in supported_cells:
            threshold = thresholds.get(cell_id)
            if not finite_number(threshold) or (valid_scale and not scale[0] <= threshold <= scale[1]):
                errors.append(f"accepted evaluation threshold must be finite and within the score scale for supported cell {cell_id}")
        passing_audits: dict[str, set[str]] = {}
        for audit in records["audits.jsonl"].values():
            subject_ids = audit.get("subject_ids")
            subject_hashes = audit.get("subject_hashes")
            if (
                audit.get("result") != "pass"
                or audit.get("status") != "completed"
                or audit.get("author_role") != "citation_auditor"
                or audit.get("check_type") != "material_claim_semantic"
                or not string_list(subject_ids)
                or not string_list(subject_hashes)
                or len(subject_ids) != len(subject_hashes)
            ):
                continue
            for subject_id, subject_hash in zip(subject_ids, subject_hashes):
                passing_audits.setdefault(subject_id, set()).add(subject_hash)
        for claim in claims.values():
            if claim.get("material") is True and claim.get("claim_type") in ("source_assertion", "observation"):
                if claim.get("status") == "accepted" and (claim.get("author_role") != "consolidator" or claim_audit_hash(claim, sources, evidence) not in passing_audits.get(claim["id"], set())):
                    errors.append(f"accepted material factual claim lacks an exact independent passing audit: {claim['id']}")
        if resources.get("reservations"):
            errors.append("accepted state cannot have active resource reservations")
        evaluation_files = {
            "specification_hash": "evaluation/specification.json",
            "question_hash": "evaluation/questions.jsonl",
            "oracle_hash": "evaluation/oracle.jsonl",
            "rubric_hash": "evaluation/rubric.json",
            "threshold_hash": "evaluation/thresholds.json",
        }
        for field, relative in evaluation_files.items():
            validate_hashed_file(root, relative, evaluation.get(field), f"accepted evaluation {field}", errors)
        envelope_hashes = validate_prompt_envelopes(root, evaluation, run_id, errors)
        for arm_name, directory_name in (("with_pack", "with-pack"), ("no_pack", "no-pack")):
            arm = evaluation.get(arm_name)
            hashes = arm.get("raw_output_hashes") if isinstance(arm, dict) else None
            directory = root / "evaluation" / directory_name
            actual_hashes = sorted(sha256(path) for path in directory.rglob("*") if path.is_file())
            if not string_list(hashes) or not hashes or sorted(hashes) != actual_hashes:
                errors.append(f"accepted evaluation {arm_name} raw output hashes are missing or mismatched")
        scorers = evaluation.get("scorers")
        scorer_ids: set[str] = set()
        scorer_records: dict[str, dict[str, Any]] = {}
        scorer_route_roles: set[str] = set()
        if not isinstance(scorers, list) or len(scorers) < 2:
            errors.append("accepted evaluation requires at least two independent scorers")
        else:
            for scorer in scorers:
                route_role = scorer.get("route_role") if isinstance(scorer, dict) else None
                route = roles.get(route_role, {}) if isinstance(route_role, str) else {}
                if not isinstance(route, dict):
                    route = {}
                if (
                    not isinstance(scorer, dict)
                    or not isinstance(scorer.get("id"), str)
                    or scorer["id"] in scorer_ids
                    or not isinstance(route_role, str)
                    or route_role not in {"first_scorer", "second_scorer"}
                    or route_role in scorer_route_roles
                    or not scorer.get("model")
                    or not scorer.get("effort")
                    or not scorer.get("runtime")
                    or not isinstance(scorer.get("tools"), list)
                    or scorer.get("independent_from_build") is not True
                    or not isinstance(scorer.get("receipt"), dict)
                    or scorer.get("model") != route.get("actual_model")
                    or scorer.get("effort") != route.get("effort")
                    or scorer.get("runtime") != route.get("runtime")
                    or scorer.get("tools") != route.get("tools")
                ):
                    errors.append("accepted evaluation has an invalid or duplicate scorer")
                    continue
                scorer_ids.add(scorer["id"])
                scorer_route_roles.add(route_role)
                scorer_records[scorer["id"]] = scorer
        if scorer_route_roles != {"first_scorer", "second_scorer"}:
            errors.append("accepted evaluation must bind one scorer to each scorer route")
        scores = evaluation.get("scores")
        score_pairs: set[tuple[str, str]] = set()
        valid_scores: dict[str, list[dict[str, Any]]] = {}
        if not isinstance(scores, list) or not scores:
            errors.append("accepted evaluation requires non-empty scores")
        else:
            for score in scores:
                if not isinstance(score, dict):
                    errors.append("accepted evaluation score must be an object")
                    continue
                pair = (score.get("cell_id"), score.get("scorer_id"))
                with_pack = score.get("with_pack")
                no_pack = score.get("no_pack")
                gate_results = score.get("required_gate_results")
                threshold = thresholds.get(pair[0]) if isinstance(pair[0], str) else None
                if (
                    not all(isinstance(value, str) for value in pair)
                    or pair in score_pairs
                    or pair[0] not in supported_cells
                    or pair[1] not in scorer_ids
                    or not finite_number(with_pack)
                    or not finite_number(no_pack)
                    or not valid_scale
                    or not scale[0] <= with_pack <= scale[1]
                    or not scale[0] <= no_pack <= scale[1]
                    or with_pack <= no_pack
                    or isinstance(threshold, bool)
                    or not isinstance(threshold, (int, float))
                    or with_pack < threshold
                    or score.get("threshold_met") is not True
                    or not isinstance(gate_results, dict)
                    or set(gate_results) != set(required_gates)
                    or any(value is not True for value in gate_results.values())
                ):
                    errors.append("accepted evaluation has an invalid, duplicate, or failing score")
                    continue
                score_pairs.add(pair)
                valid_scores.setdefault(pair[0], []).append(score)
        expected_pairs = {(cell_id, scorer_id) for cell_id in supported_cells for scorer_id in scorer_ids}
        if score_pairs != expected_pairs:
            errors.append("accepted evaluation does not contain two complete scorer results for every supported cell")
        if tolerance is not None:
            for cell_scores in valid_scores.values():
                for arm in ("with_pack", "no_pack"):
                    values = [score[arm] for score in cell_scores]
                    if max(values) - min(values) > tolerance:
                        errors.append("accepted evaluation exceeds frozen scorer agreement tolerance")
        subject_hash = evaluation_subject_hash(evaluation)
        isolation = validate_bound_receipt(root, evaluation.get("isolation_receipt"), "accepted evaluation isolation", "pass", errors)
        if isolation is not None and (
            isolation.get("receipt_type") != "evaluation_isolation"
            or isolation.get("run_id") != run_id
            or isolation.get("evaluation_subject_hash") != subject_hash
            or isolation.get("with_pack_envelope_hash") != envelope_hashes.get("with_pack")
            or isolation.get("no_pack_envelope_hash") != envelope_hashes.get("no_pack")
            or not isinstance(isolation.get("method"), str)
            or not isolation.get("method").strip()
        ):
            errors.append("accepted evaluation isolation receipt is not subject-bound")
        scorer_sessions: set[str] = set()
        for scorer_id, scorer in scorer_records.items():
            label = f"accepted evaluation scorer {scorer_id}"
            receipt = validate_bound_receipt(root, scorer.get("receipt"), label, "completed", errors)
            scorer_scores = [score for score in scores if isinstance(score, dict) and score.get("scorer_id") == scorer_id] if isinstance(scores, list) else []
            config_hash = canonical_hash({
                "route_role": scorer.get("route_role"),
                "model": scorer.get("model"),
                "effort": scorer.get("effort"),
                "runtime": scorer.get("runtime"),
                "tools": scorer.get("tools"),
            })
            session_id = receipt.get("session_id") if receipt is not None else None
            if receipt is not None and (
                receipt.get("receipt_type") != "evaluation_scorer"
                or receipt.get("run_id") != run_id
                or receipt.get("scorer_id") != scorer_id
                or receipt.get("evaluation_subject_hash") != subject_hash
                or receipt.get("scores_hash") != canonical_hash(scorer_scores)
                or receipt.get("configuration_hash") != config_hash
                or receipt.get("independent_from_build") is not True
                or not isinstance(session_id, str)
                or not session_id.strip()
                or session_id in scorer_sessions
            ):
                errors.append(f"{label}: receipt is not independently subject-, score-, and configuration-bound")
            elif isinstance(session_id, str):
                scorer_sessions.add(session_id)
        validate_automated_acceptance(root, evaluation, run_id, roles, questions, scorer_records, scorer_sessions, errors)
    if verify_manifest or (state.get("run_status") == "accepted" and not allow_stale_manifest):
        validate_manifest(root, state, run_id, errors)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--verify-manifest", action="store_true")
    args = parser.parse_args()
    errors = validate(args.run.resolve(), args.verify_manifest)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
