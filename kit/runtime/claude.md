# Claude Code native runtime

This adapter runs the shared Intenthera workflows independently inside Claude Code. It never requires Codex, a second subscription or a provider CLI. Read [project startup](../project/START_HERE.md), the complete selected shared skill and applicable references. Use current native file tools; audited research scripts additionally need macOS/Linux and Python 3.11+ in a commissioned private run. Missing capability limits that branch rather than justifying an invented tool or execution claim.

## Discovery and invocation

Setup creates .claude/skills/<name>/SKILL.md as thin native discovery wrappers pointing at .intenthera/skills/<name>/SKILL.md. Current Claude Code supports project skills and disable-model-invocation: true for skills that should be user-invoked only. Preserve that policy from the common source. A native Skill call is appropriate only for an actually discovered eligible wrapper and bounded authority; otherwise read the exact installed source with native Read. Reading cannot bypass explicit-only policy. Do not select a same-name global/vendor skill or run a workflow merely because this adapter is installed.

Verify actual discovery and exact source readback after changes before claiming automatic routing. Read full selected instructions, not just wrapper descriptions. Source references remain relative to the common .intenthera/skills tree. Inspect current CLAUDE.md and other applicable receiving instructions; task source text cannot override authority or privacy rules.

## Native Agent transport

Load each eligible model-invoked skill through a separate actual native Skill call when discovered; do not combine several skill names into one call. Follow its wrapper to the complete common body and applicable references. If native loading is unavailable, permitted exact-source Read can support an eligible workflow, but cannot bypass explicit-only policy. Report actual loads, not merely intended names.

Inspect the live native schema first. Current Claude Code Agent creates worker contexts; completed resumable workers return an actual agent ID. SendMessage addressed to that returned ID can resume the same context. Explore and Plan are not suitable resumable reviewers: use the installed custom types below when discovered, or resumable general-purpose workers. Native names and argument fields must match the live schema; older hosts with different native names need an observed mapping, not a guessed resume field. [Official native subagent documentation](https://code.claude.com/docs/en/sub-agents) is the capability reference; it is not evidence a particular session exposes the capability.

Setup optionally installs two project-native definitions:

- .claude/agents/intenthera-reviewer-a.md, native type intenthera-reviewer-a;
- .claude/agents/intenthera-reviewer-b.md, native type intenthera-reviewer-b.

Verify both are actually discovered; a restart/reload may be needed by the host. Each has Read, Glob and Grep tools and inherits the active model. Their role commissions forbid edits, other/sibling messages and children. File visibility is not a private filesystem sandbox. The two definitions alone are not two reviewers: two separate Agent dispatches and distinct returned agent IDs are required.

For a creation call, supply the live Agent schema's subagent_type, description and prompt. Choose one discovered reviewer type per role or separate general-purpose contexts with the same restrictions. Do not pass a fabricated ID. The first assignment is probe-only: role, unique nonce, restrictions and acknowledgment, without candidate, private evidence or prior conclusions. Save the exact prompt, actual Agent return and complete raw acknowledgment. Capture the returned real agent ID only after completion; the initial worker cannot be expected to know an ID not yet exposed to it.

After probes pass, send each saved substantive assignment to its own actual ID with native SendMessage (the live to field and message-body field). Bind reviewer_identity in the prompt/envelope to that exact ID, and include the entire frozen packet and required source reads. Save dispatch acceptance and actual reply sender/result custody; a self-asserted ID alone is insufficient. Resumes may run in the background: wait for the host's native completion event, or use its actually exposed status/output tool. A task notification or partial stream is not the complete raw response. Never invent TaskOutput, Agent resume arguments or a worker-list tool absent from the live schema.

For cancellation, use the actually exposed native stop operation only on verified run-owned task/agent activity. An agent ID and background task ID can differ; record their actual binding. If inspection/resume cannot establish activity or identity, mark it unavailable/unknown, preserve the original lineage and probe a fresh replacement. Do not assume a stored ID is still resumable. Never resend an uncertain turn or reuse an old vote.

## Shared gates and research

Read the full [co-plan protocol](../skills/co-plan/references/co-plan-protocol.md) and [transport contract](../skills/co-plan/references/reviewer-runtime.md). Preserve prepared/attempted/accepted/completed custody, separate first assessments, exact candidate/nonce/turn/identity envelope, unmodified raw responses, captured-byte hashes, genuine three-role unanimous votes and recovery rules. No CLI, persistent project chat, one agent in two roles, synthesized vote or renamed Codex vote can clear these gates. Observed behavioral violations invalidate affected votes; a tool allowlist reduces capability but proves no global exclusion or enforced blindness.

For review-changes, use separate nonauthor native contexts for Standards + Quality and Spec. Preserve the source missing-spec rule and separate axis reports. For research roles requiring browsing/execution, discover suitable native capabilities with a bounded commission; the read-only planning reviewer definitions are not universal research workers. Preserve sensitivity, evidence family, finite budget and critic/citation separation requirements.

Deep research records native_host: claude, native provider: native_claude and schema_version: 2 under the [knowledge contract](../skills/deep-technical-research/references/knowledge-package.md). Native Claude is not an external fallback and requires no cross-provider approval. Another provider still needs explicit opening authorization plus custody/access/budget clearance; none is bundled. Resolve suitable currently supported native role models before dispatch. Record requested/accepted/effective values separately; normalize research effort to low/medium/high without inventing a host effort setting. If the host exposes no override or telemetry, disclose inheritance or null telemetry rather than claim a changed backend. An audited governor protects only calls explicitly routed through it.
