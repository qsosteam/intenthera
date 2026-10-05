#!/usr/bin/env python3
"""Print an owner-readable resource summary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from resource_guard import normalized_ratio, validate_ledger


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("resources", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.resources.read_text(encoding="utf-8"))
    validate_ledger(data)
    if args.json:
        print(json.dumps({"status": data["status"], "checkpoint_percent": data.get("checkpoint_percent"), "committed_ratio": normalized_ratio(data), "limits": data["limits"], "active_reservations": sorted(data["reservations"]), "stop_reason": data.get("stop_reason")}, indent=2, sort_keys=True))
        return 0
    print(f"Status: {data['status']}")
    print(f"Committed: {normalized_ratio(data) * 100:.1f}% (maximum normalized hard limit)")
    print(f"Checkpoint: {data.get('checkpoint_percent', 0)}%")
    for name, item in sorted(data["limits"].items()):
        print(f"- {name}: consumed={item['consumed']} reserved={item['reserved_in_flight']} limit={item['limit']} {item.get('unit', '')}".rstrip())
    print(f"Active reservations: {len(data['reservations'])}")
    if data.get("stop_reason"):
        print(f"Stop reason: {data['stop_reason']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
