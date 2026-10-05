#!/usr/bin/env python3
"""Create an append-only manifest checkpoint for a valid run."""

from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

from validate_run import PENDING_CHECKPOINT, is_sha256, manifest_scope, reject_run_symlinks, safe_run_path, validate, validate_manifest_chain, validate_manifest_checkpoint_identity


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def json_bytes(data: dict) -> bytes:
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("utf-8")


def atomic_bytes(path: Path, payload: bytes) -> None:
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("wb", dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(payload); handle.flush(); os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def atomic_json(path: Path, data: dict) -> None:
    atomic_bytes(path, json_bytes(data))


def verify_recovery_members(run: Path, manifest: dict) -> None:
    entries = manifest.get("files")
    if not isinstance(entries, list):
        raise ValueError("invalid checkpoint recovery manifest")
    listed = set()
    errors = []
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("invalid checkpoint recovery manifest entry")
        relative = entry.get("path")
        path = safe_run_path(run, relative, "recovery member", errors)
        if path is None or relative in listed or not is_sha256(entry.get("sha256")):
            raise ValueError("invalid checkpoint recovery member identity")
        listed.add(relative)
        if relative != "state.json" and (not path.is_file() or path.stat().st_size != entry.get("bytes") or sha256(path) != entry["sha256"]):
            raise ValueError(f"checkpoint recovery conflict: unknown member edit: {relative}")
    if listed != set(manifest_scope(run)):
        raise ValueError("checkpoint recovery conflict: unknown member addition/removal")


def recover_pending(run: Path, label: str, expected_prior_manifest: str) -> bool:
    """Restore an interrupted old transaction, or recognize its completed commit.

    Never overwrite unknown external edits. The journal retains exact old bytes;
    its three known endpoints are the only combinations we can recover safely.
    """
    journal_path = run / PENDING_CHECKPOINT
    if not journal_path.exists():
        return False
    journal = json.loads(journal_path.read_text(encoding="utf-8"))
    if not isinstance(journal, dict) or journal.get("version") != 1:
        raise ValueError("invalid checkpoint recovery journal")
    values = [journal.get(key) for key in ("old_state", "new_state", "new_manifest")]
    if not all(isinstance(value, str) for value in values) or not is_sha256(journal.get("prior_manifest")):
        raise ValueError("invalid checkpoint recovery journal payload")
    old_state, new_state, new_manifest = [value.encode("utf-8") for value in values]
    old_payload, new_payload, manifest_payload = [json.loads(value) for value in values]
    if not all(isinstance(value, dict) for value in (old_payload, new_payload, manifest_payload)):
        raise ValueError("invalid checkpoint recovery journal objects")
    if not old_payload.get("run_id") or old_payload.get("run_id") != new_payload.get("run_id") or old_payload.get("run_id") != manifest_payload.get("run_id") or manifest_payload.get("prior_manifest") != journal["prior_manifest"]:
        raise ValueError("checkpoint recovery journal identity mismatch")
    state_bytes = (run / "state.json").read_bytes()
    manifest_hash = sha256(run / "manifest.json")
    verify_recovery_members(run, manifest_payload)
    if manifest_hash == journal["prior_manifest"] and state_bytes in (old_state, new_state):
        atomic_bytes(run / "state.json", old_state)
        journal_path.unlink()
        return False
    if manifest_hash == hashlib.sha256(new_manifest).hexdigest() and state_bytes == new_state:
        errors = validate(run, verify_manifest=True, allow_pending_checkpoint=True)
        if errors:
            raise ValueError("checkpoint recovery conflict: committed run validation failed: " + "; ".join(errors))
        journal_path.unlink()
        return manifest_payload.get("checkpoint_label") == label and journal["prior_manifest"] == expected_prior_manifest
    raise ValueError("checkpoint recovery conflict: state/manifest contain unknown edits; preserve journal for owner review")


def checkpoint(run: Path, label: str, expected_prior_manifest: str) -> Path:
    reject_run_symlinks(run)
    lock_path = run / "checkpoints" / "checkpoint.lock"
    with lock_path.open("a+", encoding="utf-8") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        return checkpoint_locked(run, label, expected_prior_manifest)


def checkpoint_locked(run: Path, label: str, expected_prior_manifest: str) -> Path:
    if recover_pending(run, label, expected_prior_manifest):
        return run / "manifest.json"
    errors = validate(run, verify_manifest=False, allow_stale_manifest=True)
    if errors:
        raise ValueError("run validation failed: " + "; ".join(errors))
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", label):
        raise ValueError("label must match [a-z0-9][a-z0-9_-]{0,63}")
    manifest_path = run / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError("a prior manifest is required")
    prior_hash = sha256(manifest_path)
    if not is_sha256(expected_prior_manifest) or prior_hash != expected_prior_manifest:
        raise ValueError("current manifest does not match --expected-prior-manifest")
    prior_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    state_path = run / "state.json"
    old_state_bytes = state_path.read_bytes()
    state = json.loads(old_state_bytes.decode("utf-8"))
    if not isinstance(prior_manifest, dict) or prior_manifest.get("run_id") != state.get("run_id") or not isinstance(prior_manifest.get("files"), list):
        raise ValueError("prior manifest is malformed or belongs to another run")
    chain_errors: list[str] = []
    validate_manifest_checkpoint_identity(prior_manifest, state, chain_errors)
    validate_manifest_chain(run, prior_manifest, state["run_id"], chain_errors)
    if chain_errors:
        raise ValueError("prior manifest chain is invalid: " + "; ".join(chain_errors))
    history = run / "checkpoints" / "manifests"
    history.mkdir(parents=True, exist_ok=True)
    if prior_hash:
        historical = history / f"{prior_hash}.json"
        if historical.exists() and sha256(historical) != prior_hash:
            raise ValueError("existing historical manifest does not match its filename hash")
        if not historical.exists():
            # Exclusive creation refuses a link/file installed after preflight.
            with historical.open("xb") as handle:
                handle.write(manifest_path.read_bytes())
    created = utc_now()
    state["last_checkpoint"] = {"label": label, "created_at": created, "prior_manifest": prior_hash}
    state["updated_at"] = created
    new_state_bytes = json_bytes(state)
    excluded_prefix = "checkpoints/manifests/"
    files = []
    for path in sorted(p for p in run.rglob("*") if p.is_file()):
        relative = str(path.relative_to(run))
        if relative in {"manifest.json", PENDING_CHECKPOINT} or relative.startswith(excluded_prefix) or relative.endswith(".lock"):
            continue
        payload = new_state_bytes if relative == "state.json" else path.read_bytes()
        files.append({"path": relative, "bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()})
    manifest = {"schema_version": "1.0.0", "run_id": state["run_id"], "created_at": created, "checkpoint_label": label, "prior_manifest": prior_hash, "files": files, "exclusions": ["manifest.json", "checkpoints/manifests/", "*.lock", PENDING_CHECKPOINT]}
    new_manifest_bytes = json_bytes(manifest)
    journal = {"version": 1, "prior_manifest": prior_hash, "old_state": old_state_bytes.decode("utf-8"), "new_state": new_state_bytes.decode("utf-8"), "new_manifest": new_manifest_bytes.decode("utf-8")}
    atomic_json(run / PENDING_CHECKPOINT, journal)
    # Persist recovery data before either endpoint. A crash leaves a recognizable
    # old, intermediate, or committed pair; standalone validation rejects pending.
    atomic_bytes(state_path, new_state_bytes)
    atomic_bytes(manifest_path, new_manifest_bytes)
    (run / PENDING_CHECKPOINT).unlink()
    return manifest_path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--label", required=True)
    parser.add_argument("--expected-prior-manifest", required=True)
    args = parser.parse_args()
    try:
        print(checkpoint(args.run.resolve(), args.label, args.expected_prior_manifest))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
