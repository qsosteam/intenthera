# Portable project configuration, upgrades and recovery

This contract belongs to the loaded 0.3.0-dev candidate, not older releases. Read the actual engine help and preserve the receiving commission. Commands are source-only: `python3 -I -B <loaded-plugin-root>/scripts/project_setup.py <command>`. The root download's `install.py` delegates to that engine. Importing it as a module is unsupported. No command installs or updates a native plugin, changes global skills, enables another provider or approves conflicting project rules.

## Two different checks

Think of committed configuration as the project's passport: it can travel to another computer. Private installation records are the original installation's receipt: keep them safe, but do not publish or require them in every cloud checkout. After one approved legacy upgrade, new sessions normally run the portable check automatically through startup. Ordinary planning answers and task checkpoints do not need setup approval again.

`check --project <absolute-root> --host codex|claude` validates portable configuration: logical project identity, configured host, full loaded-plugin content/version, independently reconstructed fixed guidance and exact startup pointers/custom-rule hashes. Commit `.intenthera/project-manifest.json`, `host.json`, `.gitignore`, approved project guidance and selected root instructions. Keep credentials and private instructions out of committed material. Hashes establish coherence, not provenance against an attacker able to rewrite every rule and receipt.

A fresh checkout does not need `.intenthera/state.json` or `.intenthera/private`. If either existing local record is incomplete, malformed or inconsistent, startup refuses; their absence alone is not failure. Any root `.intenthera-transition` blocks startup until reconciled. Do not copy an unfinished installation into a new checkout and call it complete merely because its private guard was omitted.

`check-installation --project <absolute-root> --host codex|claude` additionally requires this physical folder's completed private plan, originals, targets, receipts and journal. A relocated checkout cannot claim this original machine proof. Both checks are read-only and leave integration, runtime support and owner acceptance unassessed.

## Exact approved changes

First setup: `preview`, then `apply --plan <absolute-private-preview> --confirm <plan_sha256> --consumers-paused`. A preview contains current/proposed startup text, absolute paths and hashes: store it privately outside the receiving root. Replacement also needs `--policy-reviewed` and explicitly selected retained policy.

Existing setup: `migrate-preview --project <absolute-root> [--host codex|claude|both] [--previous-plugin <absolute-pinned-old-kit>] [--adopt-current]`. Supported predecessors are 0.2.0-dev, 0.2.1-dev and 0.2.2-dev; current-version custom startup-rule and host membership updates also use this route. Mode is preserved, not silently changed. Review all retained/current/proposed rules and policy conflicts. Same-version changes still need exact consent.

An old package supplied by `--previous-plugin` is inspected, never executed. Its full digest must match the old binding. Authentic complete legacy records are validated and preserved. A fresh legacy checkout with no private history can only establish a newly approved baseline, not prove its original installation. Without a verified old package, `--adopt-current` explicitly proposes that limited baseline; it does not bless arbitrary old rules. The preview displays complete current and target guide, entry and policy bodies, plus host changes. If the old source cannot be verified, reconcile any custom or mandatory rules with the owner before applying with `--baseline-reviewed`; that flag records the actual reconciliation, never historical proof. Unresolved policies hold adoption. With a verified old source, altered fixed guides refuse; changed or ambiguous pointers always require manual reconciliation. The exact preview states provenance and current deviations.

Apply with `migrate-apply --plan <absolute-private-preview> --confirm <plan_sha256> --consumers-paused` (plus `--policy-reviewed` for replace). Approval binds the full source and current files/records. Stale inputs refuse rather than overwrite newer work. Every mutation acquires a root-anchored claim and same-inode nonblocking process lock. This coordinates conforming setup processes, not unrelated editors; the actual cooperative pause is still required.

## Interrupted changes

Preserve `.intenthera-transition`, `.intenthera/private/operations`, previous records and all current files. Never delete a guard, fabricate a receipt, retry first setup or restore over unknown newer work.

Use read-only `recover-preview --project <absolute-root>`. A known staged transition with unchanged before/after files can propose finishing its exact original target. Review that proposal, then use `recover-apply --plan <absolute-private-preview> --confirm <plan_sha256> --consumers-paused --prior-owner-ended` only when each statement is true. The same original lock must be free; PID age or a newly created replacement lock is not evidence that the old writer ended. Recovery revalidates the proposal and private evidence under ownership before writing.

Incomplete staging, missing claim/lock, moved active folders, intervening edits or unknown records require manual preservation-first review. Recovery does not invent missing originals and never performs automatic rollback. Even interruption during final guard retirement may require manual review. Old operation history stays intact; a successor keeps exact predecessor snapshots rather than rewriting the past.

## Source inventory and boundaries

The isolated direct-source route does not load plugin-local Python bytecode. Only up to eight regular single-link non-executable files named `project_setup.cpython-3NN[.opt-1|.opt-2].pyc` under `scripts/__pycache__` are tolerated, each at most 1 MiB. A real compiled engine fixture is below the size ceiling; the cap leaves bounded growth margin rather than imposing a measured performance target. Eight allows a small mix of interpreter/optimisation variants without an unbounded ignored directory. More variants require manual inspection, not automatic deletion. Their bytes are not read as code or interpreted. Links, nested folders, other module names, executable cache files and caches elsewhere are refused. `-B` alone prevents writes, not cache reads; use `-I -B`. Normal workflow outputs stay outside the package. Existing bounded Claude `.in_use` housekeeping remains separate.

CLI success is exit 0; safety refusal/incomplete work is exit 1 with a preservation instruction; invalid arguments are exit 2. Read the specific diagnostic, not the exit code alone. A positive portable result says `files: coherent`; local recovery status and unassessed integration/runtime are reported separately. A failed check holds dependent workflow execution; do not substitute a weaker homemade check as equivalent.

This candidate requires macOS/Linux, Python 3.11+ and suitable POSIX lock/filesystem semantics. Local fixtures are not native or cloud support certification. Genuine fresh Codex and Claude Code sessions, including a fresh Claude cloud checkout using the exact candidate, remain separate release gates. Missing access holds that compatibility/release claim; only separately authorised experimental distribution can enable cloud qualification. Do not claim support from older-version tests or a source hash alone.
