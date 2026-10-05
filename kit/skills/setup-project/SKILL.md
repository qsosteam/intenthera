---
name: setup-project
description: "Set up Intenthera in a new or existing project, or explain a setup refusal. Inspect project rules, propose adapt or replace, and preview exact changes before separately authorised application."
---

# Set up a project

This entry is available before project setup. It grants inspection and a proposal, not consent to install, replace rules, update plugins or remove other workflows.

1. Locate the actual loaded Intenthera plugin root from native discovery. Read its `scripts/project_setup.py --help` and the current receiving root's instructions, workflow, safety policies, authoritative decisions, tracker and record locations. Keep unrelated code and records unchanged. Discover competing Intenthera project/global sources without treating similarly named vendor skills as substitutes.
2. Explain the choice plainly: **adapt** keeps existing root instructions and adds the Intenthera pointer; conflicting routes still need the owner's decision. **replace** replaces only explicitly selected AGENTS.md/CLAUDE.md after the owner has chosen retained mandatory policies in an absolute UTF-8 file. Preserve actual policy wording. An existing `.intenthera` or competing same-name project source requires preservation-first reviewed migration, not another setup attempt.
3. Run read-only preview using `python3 -B <loaded-plugin-root>/scripts/project_setup.py preview --project <absolute-root> --host codex|claude|both --mode adapt|replace`. For replace, supply `--replace-entry` for each existing selected entry and `--retained-policy`. Save the complete JSON privately outside the receiving root; show exact proposed paths, risks and confirmation hash.
4. Apply only after explicit owner approval of that unchanged preview and verified pause of consuming/editing sessions. Run the same engine with `apply --plan <absolute-preview> --confirm <exact-hash> --consumers-paused`; replace additionally requires `--policy-reviewed`. A flag records an actual agreed pause; it does not create a lock. Source/target drift requires a new preview and confirmation.
5. Run `check --project <absolute-root> --host <actual-host>` using the loaded engine. Inspect installed guidance, original backups, exclusions and the exact native plugin source. A structural pass is not semantic adoption or runtime certification. Continue through the receiving `.intenthera/project/START_HERE.md` only under its current commission.

After interruption, keep consumers paused, preserve all current files and the private operation/journal/originals, and reconcile their actual preimages before any separately authorised recovery. This version has no updater, remover, resume or automatic rollback. For old installations and source/version mismatch, keep the coherent pinned release or commission a reviewed migration; never delete `.intenthera` to make preview succeed.

Projects own their rules and records. The plugin owns its shared skills, native adapters, definitions and setup engine. Setup copies four guidance files and a content/host binding, not workflow bodies or discovery wrappers. Manual native plugin installation remains a separate host operation; this entry does not alter global settings.
