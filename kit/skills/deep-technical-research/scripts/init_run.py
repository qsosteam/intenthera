#!/usr/bin/env python3
"""Create a new expert-research run without overwriting existing content."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
from typing import Any


SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
TEMPLATES = SKILL_DIR / "templates"


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:64] or "research"


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--topic", required=True)
    parser.add_argument("--operation-mode", choices=("new", "refresh"), default="new")
    parser.add_argument("--assurance-tier", choices=("scout", "standard", "high_stakes"), default="standard")
    parser.add_argument("--max-model-calls", type=int, required=True)
    parser.add_argument("--max-tool-calls", type=int, required=True)
    parser.add_argument("--max-tokens", type=int)
    parser.add_argument("--max-evaluation-pairs", type=int, default=1)
    parser.add_argument("--max-repair-cycles", type=int, default=1)
    args = parser.parse_args()
    if args.max_model_calls <= 0 or args.max_tool_calls <= 0 or args.max_evaluation_pairs <= 0 or args.max_repair_cycles <= 0 or (args.max_tokens is not None and args.max_tokens <= 0):
        parser.error("hard limits must be positive")
    root = args.output.resolve()
    if root.exists() and any(root.iterdir()):
        parser.error(f"refusing to overwrite non-empty directory: {root}")
    root.mkdir(parents=True, exist_ok=True)
    now = utc_now()
    run_id = f"{slugify(args.topic)}-{now.replace(':', '').replace('-', '')}"
    for directory in ("notes", "evidence", "checkpoints", "pack-source/sections", "pack", "evaluation/with-pack", "evaluation/no-pack"):
        (root / directory).mkdir(parents=True, exist_ok=True)
    contract = (TEMPLATES / "contract.md").read_text(encoding="utf-8")
    replacements = {"{{RUN_ID}}": run_id, "{{TOPIC}}": args.topic, "{{OPERATION_MODE}}": args.operation_mode, "{{ASSURANCE_TIER}}": args.assurance_tier}
    for key, value in replacements.items():
        contract = contract.replace(key, value)
    (root / "contract.md").write_text(contract, encoding="utf-8")
    state = json.loads((TEMPLATES / "state.json").read_text(encoding="utf-8"))
    state.update({"run_id": run_id, "operation_mode": args.operation_mode, "assurance_tier": args.assurance_tier, "created_at": now, "updated_at": now})
    write_json(root / "state.json", state)
    limits: dict[str, Any] = {
        "model_calls": {"unit": "calls", "limit": args.max_model_calls, "consumed": 0, "reserved_in_flight": 0},
        "tool_calls": {"unit": "calls", "limit": args.max_tool_calls, "consumed": 0, "reserved_in_flight": 0},
        "repair_cycles": {"unit": "cycles", "limit": args.max_repair_cycles, "consumed": 0, "reserved_in_flight": 0}
    }
    if args.assurance_tier != "scout":
        limits["evaluation_pairs"] = {"unit": "pairs", "limit": args.max_evaluation_pairs, "consumed": 0, "reserved_in_flight": 0}
    if args.max_tokens is not None:
        limits["tokens"] = {"unit": "tokens", "limit": args.max_tokens, "consumed": 0, "reserved_in_flight": 0}
    resources = json.loads((TEMPLATES / "resources.json").read_text(encoding="utf-8"))
    resources.update({"run_id": run_id, "operation_mode": args.operation_mode, "assurance_tier": args.assurance_tier, "limits": limits})
    write_json(root / "resources.json", resources)
    routing = json.loads((TEMPLATES / "model-routing.yaml").read_text(encoding="utf-8")); routing["run_id"] = run_id
    write_json(root / "model-routing.yaml", routing)
    coverage = json.loads((TEMPLATES / "coverage.yaml").read_text(encoding="utf-8")); coverage["run_id"] = run_id
    write_json(root / "coverage.yaml", coverage)
    for name in ("sources.jsonl", "evidence.jsonl", "claims.jsonl", "contradictions.jsonl", "assignments.jsonl", "audits.jsonl"):
        (root / name).write_text("", encoding="utf-8")
    evaluation = json.loads((TEMPLATES / "evaluation.json").read_text(encoding="utf-8"))
    evaluation["run_id"] = run_id
    write_json(root / "evaluation" / "evaluation.json", evaluation)
    (root / "pack-source" / "section-map.json").write_text('{"schema_version":"1.0.0","sections":[]}\n', encoding="utf-8")
    files = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p.name != "manifest.json"):
        files.append({"path": str(path.relative_to(root)), "bytes": path.stat().st_size, "sha256": sha256(path)})
    write_json(root / "manifest.json", {"schema_version": "1.0.0", "run_id": run_id, "created_at": now, "prior_manifest": None, "files": files, "exclusions": ["manifest.json", "checkpoints/manifests/", "*.lock"]})
    print(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
