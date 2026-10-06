# Set up Intenthera

[← Start page](../README.md) · [Workflow maps →](workflow.md#map-1)

**0.3.0-dev is published as source under testing, not host/cloud-qualified.** To test it, use the [candidate test guide](cloud-testing.md) and [portable setup contract](../kit/skills/setup-project/references/portable-projects.md). Do not use moving `main` as an approved upgrade or assume older-version checks certify this candidate.

## Older v0.2.2-dev instructions

The rest of this page describes the older tagged v0.2.2-dev download only. Its commands and limitations must not be used as the 0.3.0-dev test procedure.

There are two steps: install the plugin in your app, then set up each project. You only need **Codex or Claude Code**, not both. Use the [pinned v0.2.2-dev download](https://github.com/qsosteam/intenthera/archive/refs/tags/v0.2.2-dev.zip); keep that folder intact. Do not use a moving `main` download as an approved update.

Before installing, check for older Intenthera global/project skills. If present, follow [migration](migration.md) first. Never enable duplicate workflow sources as a shortcut.

## 1. Install the plugin

From your receiving project, replace the example with the absolute **unzipped repository** folder, not its `kit/` subfolder.

### Codex

```sh
codex plugin marketplace add "/path/to/intenthera-0.2.2-dev"
codex plugin add intenthera@intenthera
```

These commands register the marketplace and install/enable the plugin in your Codex user configuration. They are a deliberate host operation, not project-local setup. Review existing skill sources and affected sessions first; use supported project enablement controls where you need narrower activation. Restart the receiving session and confirm the Intenthera plugin's actual source, version and discovered skills. Hosts without these CLI commands need a supported local-marketplace installation route; do not substitute global skill copies.

### Claude Code

```sh
claude plugin marketplace add "/path/to/intenthera-0.2.2-dev" --scope local
claude plugin install intenthera@intenthera --scope local
```

`local` selects this project for you, rather than enabling it globally. Restart the session; Claude exposes names such as /intenthera:setup-project and /intenthera:co-plan. Native scope/settings remain your choice; project setup changes none of them.

The manifests/catalogs use the [Codex plugin format](https://developers.openai.com/plugins/build/plugins) and [Claude Code plugin format](https://code.claude.com/docs/en/plugin-marketplaces). Directory listing/submission is not required for this GitHub download route.

## 2. Set up each project

Use the [start-page prompt](../README.md#put-it-in-your-project), with /intenthera:setup-project in Claude Code or the actual discovered /setup-project name in Codex. An assistant should inspect existing rules before proposing a preview. A new project still needs this step: plugin installation alone does not create project authority.

## Choose your setup

- **Adapt** keeps your existing startup instructions and adds Intenthera. The assistant must resolve conflicting rules with you before relying on them.
- **Replace** rebuilds explicitly selected `AGENTS.md` and/or `CLAUDE.md`. First put the policies you want to keep in a reviewed UTF-8 file, such as `retained-policies.md`. Both apps are directed to read the installed copy. It does not wipe nested rules, hooks, code or documents. Originals are backed up.

Pause chats and editors using the affected instructions while setup runs. This is a cooperative safety step, not a global lock.

## Terminal route

Requires Python 3.11+, Git and a POSIX filesystem (macOS/Linux). Windows setup is not supported in this version. Run these from the downloaded kit folder; use your actual absolute project path.

```sh
python3 -B install.py preview --project "/path/to/project" --host both --mode adapt > intenthera-plan.json
```

Review the proposed paths and hashes. Copy the `plan_sha256` value from the JSON, then:

```sh
python3 -B install.py apply --plan intenthera-plan.json --confirm "PLAN_SHA256" --consumers-paused
python3 -B install.py check --project "/path/to/project" --host codex
```

Use `--host codex` or `--host claude` if you use only one app. For replacement, add `--mode replace --replace-entry AGENTS.md --replace-entry CLAUDE.md --retained-policy "/absolute/path/retained-policies.md"` (only select entries for your chosen app). The policy file must have a normal filename without spaces. Apply with `--policy-reviewed` after reviewing its contents. An explicitly reviewed empty file means no policy is retained; setup never makes that decision for you. The preview binds its exact bytes; changes require a new preview.

The selected policies are installed at `.intenthera/project/RETAINED_POLICIES.md` and may be committed with your project. Keep credentials and private records out of them. The preview contains the source path and hashes, not its text. Do not pass confirmation flags unless their statements are true.

Keep previews privately outside the receiving project. Use `--host claude` for the check in Claude Code; check both separately when both are selected. The root `install.py` delegates to the same `kit/scripts/project_setup.py` engine bundled with the plugin. Agents must check through the **actually loaded** plugin engine, not a newer or unrelated download. Identical package content in another cache location is valid; changed content requires reviewed migration.

Start at `.intenthera/project/START_HERE.md`; it binds receiving authority and the loaded plugin before the assistant chooses eligible workflows. A structural pass does not prove correct routing or owner acceptance. Python bytecode/cache files in the plugin are refused rather than silently excluded from its content identity; use `python3 -B` and keep workflow run outputs outside the package.

Claude Code's root `.in_use/<PID>` JSON markers are checked separately as bounded native housekeeping, not workflow content. Valid markers can appear or disappear without changing the approved content binding. Unexpected shapes, links, nested folders and unsafe permissions are refused; a concurrently changing marker may require a retry. Setup never edits these markers or stops their processes.

Claude's resumable independent reviewers need normal session storage; disabling session persistence can prevent reviewer follow-up. This kit does not change your app settings.

## What changes?

- `.intenthera/project/`: four protected guidance files (and retained policies for replace).
- `.intenthera/host.json`: selected apps, version and exact plugin-content binding.
- `.intenthera/private/` and `state.json`: excluded recovery originals, journal and setup receipt.
- Selected root `AGENTS.md` / `CLAUDE.md`: workflow pointer, preserving original bytes in adapt mode.

Shared skills, adapters and reviewers stay in the plugin. No `.agents/skills`, `.claude/skills`, reviewer wrappers or workflow bodies are copied into the project. Genuine task records can evolve in existing approved locations or `.intenthera/private/records`; the four seeded guidance documents are protected instructions, not editable checkpoints. Changing them needs reviewed migration.

Setup refuses an existing `.intenthera` installation, conflicting skill files, symlinks and stale previews. It does not change global skills or app permissions. There is no automatic update or removal yet.

For an existing installation, keep using the version that created it for integrity checks. v0.2.2-dev neither checks nor upgrades earlier versions, including v0.2.1-dev. Native plugin updates do not rewrite project bindings. See [migration](migration.md); never delete an installation or edit its receipt to bypass refusal.

## If setup stops halfway

Keep consuming sessions paused. Do not rerun setup, delete the folder or copy backups over newer work blindly. Preserve `.intenthera/private/` and ask your assistant to inspect its journal.

For each affected startup file, the journal's `attempt` record identifies the original backup and the before/after hashes and mode. Verify the backup hash matches the original. Compare the current file with the recorded installed hash: restore the original bytes and mode only if it is unchanged. If the current file differs, preserve it and resolve the conflict with you. Newly created files must likewise be checked for attribution before any manual cleanup. No automatic rollback is provided.

Private originals and journals use restricted filesystem modes and a Git-ignore boundary. Setup refuses already tracked private recovery paths. Ignore rules cannot prevent deliberate force-adding files: never publish recovery originals or credentials.
