#!/usr/bin/env python3
"""Atomically reserve and reconcile bounded research resources."""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import fcntl
import json
import math
import os
from pathlib import Path
import tempfile
from typing import Any, Iterator


CHECKPOINTS = (100, 90, 80, 75, 50, 25, 0)
RESEARCH_KINDS = {"new_research_lane", "acquisition", "extraction"}
FINALIZATION_KINDS = {"reconciliation", "synthesis", "audit", "evaluation", "repair", "compilation", "handoff", "checkpoint"}
ALLOWED_KINDS = RESEARCH_KINDS | FINALIZATION_KINDS | {"mapping"}
QUOTA_ONLY_LIMITS = {"evaluation_pairs", "repair_cycles"}
KIND_QUOTAS = {"evaluation": "evaluation_pairs", "repair": "repair_cycles"}


class BudgetError(RuntimeError):
    pass


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _number(value: Any, label: str, *, positive: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise BudgetError(f"{label} must be a finite number")
    try:
        converted = float(value)
    except OverflowError as exc:
        raise BudgetError(f"{label} must be a finite number") from exc
    if not math.isfinite(converted):
        raise BudgetError(f"{label} must be a finite number")
    if positive and converted <= 0:
        raise BudgetError(f"{label} must be greater than zero")
    if not positive and converted < 0:
        raise BudgetError(f"{label} must be a non-negative number")
    return converted


def validate_ledger(data: dict[str, Any]) -> None:
    if not isinstance(data.get("operation_mode"), str) or data.get("operation_mode") not in {"new", "refresh"}:
        raise BudgetError("invalid operation_mode")
    if not isinstance(data.get("assurance_tier"), str) or data.get("assurance_tier") not in {"scout", "standard", "high_stakes"}:
        raise BudgetError("invalid assurance_tier")
    limits = data.get("limits")
    if not isinstance(limits, dict) or not limits:
        raise BudgetError("at least one hard limit is required")
    for name, item in limits.items():
        if not isinstance(item, dict):
            raise BudgetError(f"limit {name} must be an object")
        limit = _number(item.get("limit"), f"{name}.limit")
        if limit <= 0:
            raise BudgetError(f"{name}.limit must be greater than zero")
        _number(item.get("consumed"), f"{name}.consumed")
        _number(item.get("reserved_in_flight"), f"{name}.reserved_in_flight")
    if not isinstance(data.get("reservations"), dict):
        raise BudgetError("reservations must be an object")
    if not isinstance(data.get("events"), list):
        raise BudgetError("events must be an array")
    for name, item in limits.items():
        calculated = 0.0
        for reservation_id, record in data["reservations"].items():
            if not isinstance(record, dict) or not isinstance(record.get("amounts"), dict):
                raise BudgetError(f"reservation {reservation_id} must contain an amounts object")
            calculated += _number(record["amounts"].get(name, 0), f"reservation.{reservation_id}.{name}")
        recorded = float(item["reserved_in_flight"])
        if abs(calculated - recorded) > 1e-9:
            raise BudgetError(f"{name}.reserved_in_flight does not match active reservations")


def normalized_ratio(data: dict[str, Any]) -> float:
    validate_ledger(data)
    checkpoint_limits = {
        name: item for name, item in data["limits"].items() if name not in QUOTA_ONLY_LIMITS
    }
    return max((
        (_number(item["consumed"], name) + _number(item["reserved_in_flight"], name))
        / _number(item["limit"], name)
        for name, item in checkpoint_limits.items()
    ), default=0.0)


def checkpoint_percent(ratio: float) -> int:
    percent = ratio * 100
    return next(point for point in CHECKPOINTS if percent >= point)


def _atomic_write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
        temporary = Path(handle.name)
    os.replace(temporary, path)


@contextlib.contextmanager
def locked_ledger(path: Path) -> Iterator[dict[str, Any]]:
    lock_path = path.with_suffix(path.suffix + ".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+", encoding="utf-8") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        validate_ledger(data)
        yield data
        _atomic_write(path, data)
        fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def reserve(path: Path, reservation_id: str, kind: str, amounts: dict[str, float], *, quota_reservation: str | None = None) -> dict[str, Any]:
    if not reservation_id or not amounts:
        raise BudgetError("reservation id and at least one amount are required")
    if not isinstance(kind, str) or kind not in ALLOWED_KINDS:
        raise BudgetError(f"unknown reservation kind: {kind}")
    with locked_ledger(path) as data:
        if data.get("status") != "active":
            raise BudgetError(f"resource ledger is not active: {data.get('status')}")
        if reservation_id in data["reservations"]:
            raise BudgetError(f"reservation already exists: {reservation_id}")
        current_ratio = normalized_ratio(data)
        if current_ratio >= 1:
            raise BudgetError("hard resource boundary already reached")
        if data["assurance_tier"] == "scout" and kind == "evaluation":
            raise BudgetError("scout does not permit transfer evaluation")
        active_research = sum(
            1 for item in data["reservations"].values() if item.get("kind") in RESEARCH_KINDS
        )
        max_research = 1 if data["assurance_tier"] == "scout" else 2 if data["assurance_tier"] == "standard" else None
        if kind in RESEARCH_KINDS and max_research is not None and active_research >= max_research:
            raise BudgetError(f"{data['assurance_tier']} permits at most {max_research} concurrent research reservations")
        cleaned: dict[str, float] = {}
        for name, amount in amounts.items():
            if name not in data["limits"]:
                raise BudgetError(f"unknown hard limit: {name}")
            value = _number(amount, f"reservation.{name}", positive=True)
            item = data["limits"][name]
            committed = _number(item["consumed"], name) + _number(item["reserved_in_flight"], name)
            if committed + value > _number(item["limit"], name):
                raise BudgetError(f"reservation would exceed {name} hard limit")
            cleaned[name] = value
        quota = KIND_QUOTAS.get(kind)
        if quota_reservation is not None:
            parent = data["reservations"].get(quota_reservation) if isinstance(quota_reservation, str) else None
            if (quota is None or quota not in data["limits"] or quota in cleaned
                or not isinstance(parent, dict) or parent.get("kind") != kind
                or parent.get("amounts", {}).get(quota, 0) < 1):
                raise BudgetError("invalid active pair/cycle quota reservation")
        elif quota in data["limits"] and cleaned.get(quota, 0) < 1:
            raise BudgetError(f"{kind} requires its {quota} quota or an active --quota-reservation")
        projected_ratio = max((
            (
                _number(item["consumed"], name)
                + _number(item["reserved_in_flight"], name)
                + cleaned.get(name, 0)
            )
            / _number(item["limit"], name)
            for name, item in data["limits"].items()
            if name not in QUOTA_ONLY_LIMITS
        ), default=0.0)
        if projected_ratio >= 0.9 and kind not in FINALIZATION_KINDS:
            raise BudgetError("90% boundary permits finalization, audit, evaluation, or handoff only")
        if projected_ratio >= 0.8 and kind == "new_research_lane":
            raise BudgetError("80% boundary prohibits a new research lane")
        for name, value in cleaned.items():
            data["limits"][name]["reserved_in_flight"] += value
        record = {"kind": kind, "amounts": cleaned, "created_at": utc_now()}
        if quota_reservation is not None:
            record["quota_reservation"] = quota_reservation
        data["reservations"][reservation_id] = record
        ratio = normalized_ratio(data)
        data["checkpoint_percent"] = checkpoint_percent(ratio)
        data["events"].append({"event": "reserve", "reservation_id": reservation_id, "kind": kind, "amounts": cleaned, "committed_ratio": ratio, "at": utc_now()})
        return {"reservation_id": reservation_id, "committed_ratio": ratio, "checkpoint_percent": data["checkpoint_percent"]}


def reconcile(path: Path, reservation_id: str, actuals: dict[str, float] | None) -> dict[str, Any]:
    with locked_ledger(path) as data:
        record = data["reservations"].get(reservation_id)
        if record is None:
            raise BudgetError(f"unknown reservation: {reservation_id}")
        if actuals is None:
            data["events"].append({"event": "unknown_actual_retained", "reservation_id": reservation_id, "at": utc_now()})
            return {"reservation_id": reservation_id, "retained": True, "checkpoint_percent": data["checkpoint_percent"]}
        if any(child.get("quota_reservation") == reservation_id for child in data["reservations"].values()):
            raise BudgetError("cannot close pair/cycle quota while child dispatch reservations are active")
        unknown = set(actuals) - set(record["amounts"])
        if unknown:
            raise BudgetError(f"actuals contain unreserved limits: {sorted(unknown)}")
        exceeded_reservation = False
        retained: dict[str, float] = {}
        for name, reserved in record["amounts"].items():
            if name not in actuals:
                retained[name] = reserved
                continue
            actual = _number(actuals[name], f"actual.{name}")
            if name in QUOTA_ONLY_LIMITS and actual < reserved:
                raise BudgetError("issued pair/cycle quota cannot be refunded; unknown use must remain reserved")
            item = data["limits"][name]
            item["reserved_in_flight"] = max(0, item["reserved_in_flight"] - reserved)
            item["consumed"] += actual
            exceeded_reservation = exceeded_reservation or actual > reserved
        if retained:
            record["amounts"] = retained
            record["partially_reconciled_at"] = utc_now()
        else:
            del data["reservations"][reservation_id]
        ratio = normalized_ratio(data)
        if exceeded_reservation or ratio >= 1:
            data["status"] = "coverage_limited"
            data["stop_reason"] = "actual usage reached/exceeded a hard reservation or limit"
        data["checkpoint_percent"] = checkpoint_percent(ratio)
        data["events"].append({"event": "reconcile", "reservation_id": reservation_id, "actuals": actuals, "retained_unknown": sorted(retained), "exceeded_reservation": exceeded_reservation, "committed_ratio": ratio, "at": utc_now()})
        return {"reservation_id": reservation_id, "committed_ratio": ratio, "checkpoint_percent": data["checkpoint_percent"], "status": data["status"], "exceeded_reservation": exceeded_reservation, "retained_unknown": sorted(retained)}


def parse_amounts(values: list[str]) -> dict[str, float]:
    amounts: dict[str, float] = {}
    for value in values:
        if "=" not in value:
            raise BudgetError(f"amount must be NAME=NUMBER: {value}")
        name, raw = value.split("=", 1)
        if not name or name in amounts:
            raise BudgetError(f"invalid or duplicate amount: {value}")
        try:
            amounts[name] = _number(float(raw), f"amount.{name}")
        except ValueError as exc:
            raise BudgetError(f"invalid number: {value}") from exc
    return amounts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("resources", type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    reserve_parser = sub.add_parser("reserve")
    reserve_parser.add_argument("reservation_id")
    reserve_parser.add_argument("--kind", required=True)
    reserve_parser.add_argument("--amount", action="append", default=[], metavar="NAME=NUMBER")
    reserve_parser.add_argument("--quota-reservation", help="active owning evaluation-pair or repair-cycle reservation")
    reconcile_parser = sub.add_parser("reconcile")
    reconcile_parser.add_argument("reservation_id")
    reconcile_parser.add_argument("--amount", action="append", default=[], metavar="NAME=NUMBER")
    reconcile_parser.add_argument("--unknown", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "status":
            with args.resources.open(encoding="utf-8") as handle:
                data = json.load(handle)
            validate_ledger(data)
            result = {"status": data["status"], "committed_ratio": normalized_ratio(data), "checkpoint_percent": checkpoint_percent(normalized_ratio(data)), "active_reservations": sorted(data["reservations"])}
        elif args.command == "reserve":
            result = reserve(args.resources, args.reservation_id, args.kind, parse_amounts(args.amount), quota_reservation=args.quota_reservation)
        else:
            result = reconcile(args.resources, args.reservation_id, None if args.unknown else parse_amounts(args.amount))
        print(json.dumps(result, sort_keys=True))
        return 0
    except (BudgetError, FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
