# Move an existing project safely

[← Setup](install.md) · [Status](status.md)

## 0.3.0-dev candidate — under testing

The source candidate introduces portable startup checks and explicit preview/apply routes for upgrading 0.2.0-dev, 0.2.1-dev and 0.2.2-dev installations, reviewing same-version startup-rule or host changes, and finishing a known interrupted operation. It preserves old records rather than rewriting them. Fresh copies can establish an explicitly reviewed new baseline without inventing missing history. See the complete [portable setup contract](../kit/skills/setup-project/references/portable-projects.md) for commands, exact consent, lock/recovery limits and separate local-history checks.

This is experimental source, not proof of Claude cloud compatibility or a supported production update. Real host qualification remains outstanding. Existing projects need their own approved exact upgrade preview; publication does not approve changing their bindings. Follow the [candidate test guide](cloud-testing.md) rather than mixing a new installer with an old loaded plugin.

## Last published v0.2.2-dev

**Keep the old version working until a reviewed cutover is ready.** v0.2.2-dev intentionally refuses existing `.intenthera` installations and competing project skill definitions. There is no migration, update or removal command.

1. Inventory the actual old installation: pinned version, host scope, complete receipt, startup entries, project/global discovery sources, shared skill bodies, mandatory rules, task records and any newer edits. Titles and similarly named vendor skills are not ownership evidence.
2. Preserve exact originals privately with modes and hashes. Keep all planning questions, answers, decisions and source records intact; do not reduce them to summaries or put private copies in this public repo. Verify recovery against the current project, including changes made since original setup.
3. Agree a scoped cutover and recovery plan: which independently verified old execution sources will be disabled/removed, where all existing project records will remain, which mandatory policies survive, and what happens if activation fails. Removing plugin settings, global skills or other-project sources needs its own actual authority. Pause all affected consumers and writers.
4. Execute only that approved migration, with exact preimage checks and preserved originals. Prepare the new plugin/project binding through preview, exact confirmation and check; use adapt or explicitly reviewed replace. Do not delete `.intenthera` or run generic cleanup merely to make preview succeed. Unknown/newer work holds the affected step for reconciliation.
5. Restart and qualify the receiving session. Observe the actual plugin source, selected host, absence of competing active sources, content check, receiving rules and record locations. Installation, semantic adoption and owner acceptance are separate results. Keep recovery data until the owner accepts the cutover.

For an update to an already configured plugin project, keep its pinned package while planning the same deliberate rebind. Content identity is location-independent: moving an identical cache does not require migration; changing bytes does.

The v0.2.1-dev cache compatibility patch changes the bound engine and manifests. An existing v0.2.0-dev project therefore still needs this reviewed rebind; accepting Claude's native housekeeping does not waive its old receipt. Keep the old package and records until the new setup and receiving sessions are verified.

Version v0.2.2-dev changes planning instructions, the required-resource list and version manifests. Projects bound to v0.2.1-dev still need the same reviewed cutover before using these changes. Publication alone does not update plugins, project bindings or previous accepted planning.

This release does not migrate existing projects or global skills automatically. Old [v0.1.1-dev](https://github.com/qsosteam/intenthera/tree/v0.1.1-dev) remains available unchanged. Instructions and preimage checks are cooperative controls, not a global lock, sandbox or guarantee against every concurrent writer.
