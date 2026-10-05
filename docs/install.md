# Set up Intenthera

[← Start page](../README.md) · [Workflow maps →](workflow.md#map-1)

Use the downloaded kit from a separate folder. Open your receiving project in **Codex or Claude Code** and use the setup prompt on the start page. You only need the app you use.

## Choose your setup

- **Adapt** keeps your existing startup instructions and adds Intenthera. The assistant must resolve conflicting rules with you before relying on them.
- **Replace** rebuilds explicitly selected `AGENTS.md` and/or `CLAUDE.md`. First put the policies you want to keep in a reviewed UTF-8 file, such as `retained-policies.md`. Both apps are directed to read the installed copy. It does not wipe nested rules, hooks, code or documents. Originals are backed up.

Pause chats and editors using the affected instructions while setup runs. This is a cooperative safety step, not a global lock.

## Terminal route

Requires Python 3.11+, Git and a POSIX filesystem (macOS/Linux). Windows setup is not supported in this version. Run these from the downloaded kit folder; use your actual absolute project path.

```sh
python3 install.py preview --project "/path/to/project" --host both --mode adapt > intenthera-plan.json
```

Review the proposed paths and hashes. Copy the `plan_sha256` value from the JSON, then:

```sh
python3 install.py apply --plan intenthera-plan.json --confirm "PLAN_SHA256" --consumers-paused
python3 install.py check --project "/path/to/project"
```

Use `--host codex` or `--host claude` if you use only one app. For replacement, add `--mode replace --replace-entry AGENTS.md --replace-entry CLAUDE.md --retained-policy "/absolute/path/retained-policies.md"` (only select entries for your chosen app). The policy file must have a normal filename without spaces. Apply with `--policy-reviewed` after reviewing its contents. An explicitly reviewed empty file means no policy is retained; setup never makes that decision for you. The preview binds its exact bytes; changes require a new preview.

The selected policies are installed at `.intenthera/project/RETAINED_POLICIES.md` and may be committed with your project. Keep credentials and private records out of them. The preview contains the source path and hashes, not its text. Do not pass confirmation flags unless their statements are true.

Restart the app session after installation so new project skills and native reviewer definitions are discovered. Start at `.intenthera/project/START_HERE.md`; the assistant should then choose the eligible skills for the task. File integrity is not proof of correct routing or owner acceptance.

Claude's resumable independent reviewers need normal session storage; disabling session persistence can prevent reviewer follow-up. This kit does not change your app settings.

## What changes?

- `.intenthera/`: shared skills, native instructions and project guidance.
- `.agents/skills/`: Codex discovery wrappers, when selected.
- `.claude/skills/` and native reviewer definitions: Claude Code, when selected.
- Selected startup instructions: added or adapted pointer to the workflow.

Setup refuses an existing `.intenthera` installation, conflicting skill files, symlinks and stale previews. It does not change global skills or app permissions. There is no automatic update or removal yet.

For an existing installation, keep using the kit version that created it for integrity checks. The v0.1.1-dev installer does not check or upgrade v0.1.0-dev installations. Do not delete an existing installation to bypass this refusal; any manual upgrade needs its own reviewed plan and preservation of current work.

## If setup stops halfway

Keep consuming sessions paused. Do not rerun setup, delete the folder or copy backups over newer work blindly. Preserve `.intenthera/private/` and ask your assistant to inspect its journal.

For each affected startup file, the journal's `attempt` record identifies the original backup and the before/after hashes and mode. Verify the backup hash matches the original. Compare the current file with the recorded installed hash: restore the original bytes and mode only if it is unchanged. If the current file differs, preserve it and resolve the conflict with you. Newly created files must likewise be checked for attribution before any manual cleanup. No automatic rollback is provided.

Private originals and journals use restricted filesystem modes and a Git-ignore boundary. Setup refuses already tracked private recovery paths. Ignore rules cannot prevent deliberate force-adding files: never publish recovery originals or credentials.
