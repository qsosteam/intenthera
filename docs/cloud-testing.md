# Test the portable-setup candidate

[← Start page](../README.md) · [Status](status.md) · [Upgrade and recovery contract](../kit/skills/setup-project/references/portable-projects.md)

**0.3.0-dev is under testing.** Local tests and independent source review passed. Fresh Codex, Claude Code and Claude cloud qualification has not been completed. This is not a production-ready release.

## Select the right candidate

This test handoff is pinned to commit `efd432e1c332eae964b12d01217c4cb239e85d10`. The version and fingerprint below identify that published portable-setup candidate, not later source changes sharing the same development version. Keep that exact candidate for the existing test; a different candidate needs its own identity and test handoff.

- Version: `0.3.0-dev`.
- Expected full plugin content fingerprint: `9a811e6ceae6e5fa54bfa204588ce55c7ded90edb624546be0a8b1f66f487439`.
- Use the exact published commit supplied with the test handoff—not moving `main`, a version label alone, or the older v0.2.2-dev download.

The fingerprint covers the consumed plugin kit; it is not the Git commit ID or a ZIP checksum. Verify all of them at their own boundaries. A matching fingerprint does not approve changing project rules.

## Test an existing project

1. **Keep the baseline.** Record the actual loaded plugin, current project binding and original real-check failure. Preserve all setup, project rules and planning records. Keep private installation files and backups out of Git.
2. **Load the exact candidate.** Inspect the host's actual plugin configuration and supported immutable-source selection. Show any settings change for owner approval before applying it. An unpinned GitHub source can change between sessions. Do not invent pinning syntax or claim that editing settings changes an already-loaded plugin. If a restart/new session is needed, record this as a fresh-session test.
3. **Verify what loaded.** Confirm version, complete fingerprint and resolved source commit from the actual loaded plugin. Do not use a downloaded new engine alongside an old loaded workflow. If the candidate cannot load, stop and explain the prerequisite.
4. **Show the upgrade preview.** Read /setup-project and the [portable contract](../kit/skills/setup-project/references/portable-projects.md) from that candidate. Use `migrate-preview` with the verified pinned old package where available. Missing private history is expected in a clean cloud checkout; never invent original installation proof. Store the full preview privately outside the project and explain changed rules, retained policies, provenance and cautions.
5. **Wait for exact approval.** Apply only the unchanged preview the owner approves, with affected sessions/editors paused. Unverified old rules need explicit reconciliation. Do not delete `.intenthera`, edit fingerprints, bypass a refusal or silently discard policies.
6. **Run the real portable check.** Use the actually loaded candidate engine:

```sh
python3 -I -B "/absolute/loaded-plugin-root/scripts/project_setup.py" check --project "/absolute/project-root" --host claude
```

For Codex, use `--host codex`. Paths must identify real directories without traversal or symlink aliases. A successful check reports `files: coherent`; absent private history can report `local_recovery: unavailable`. Runtime and owner integration remain separately unassessed. `check-installation` is the strict same-folder history check, not the cloud startup test.

## Record what the test proves

Record the exact loaded version/fingerprint/commit, approved configuration changes, real command and exit/result, preserved rules, whether a manual waiver was needed, and whether ordinary planning can continue. Put a safe result record in the project's normal indexed records; never commit private previews, originals or journals.

An existing-session pass proves only that session. A fresh-session pass proves that tested fresh session, not every host/model. A deliberately wrong-plugin check must refuse rather than accept matching guidance alone. Report failed or unavailable checks honestly; retain missing qualification gates before claiming broader support. Cloud success does not also qualify local Codex or Claude Code, and source publication does not install or migrate anyone's project.
