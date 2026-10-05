---
name: plan-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

# Plan Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

Use the receiving project’s current tracker instructions and authorized label vocabulary. If absent, read [package tracker setup](../../project/TRACKER.md) and use its local-markdown fallback within the task’s write authority. Do not install or contact an external tracker just to run this workflow.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

Select the exact commissioned initiative/capability and current authoritative source/revision through the receiving project's approved index or commission. Compare requested behavior/scope as well as approval and freshness; a valid sibling source is not enough. Surface material identity, authority or revision conflicts before affected readiness. Preserve original requirements and use existing IDs/check references; where absent, add stable references in the existing spec, not a separate registry.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Do enabling prefactoring before the slice that needs it. Resolve material uncertainty before prefactoring it could invalidate, except for the minimum scoped enabling work needed to obtain that evidence.

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers is logically eligible, subject to current execution authority and safe coordination.

Carry source/revision and relevant requirement/criterion references into each ticket, including many-to-many shared constraints. Acceptance describes behavior and links appropriate verifying checks/evidence through the existing mapping/configuration. Include relevant integrated, failure/refusal/recovery and compatibility obligations; a final integration ticket is needed only when those obligations require one. At breakdown approval, reconcile every in-scope requirement/shared criterion to accountable work/checks or an explicit unresolved/deferred disposition authorized by the current scope. Undelivered production requirements cannot disappear into a pilot exclusion. Local passes/checkmarks do not prove whole-system completion.

Distinguish runtime interaction from build dependencies: a producer and consumer may implement independently once their shared contract is settled. Add a build-blocking edge only where the dependent work genuinely needs the other ticket's delivered output. Reuse existing checks in the affected ticket or plan; routine reruns and retries do not need separate tickets. A standalone verification ticket is appropriate only for genuinely separate assignable work.

Among eligible work, bring forward a verifying slice that can resolve a material uncertainty before costly commitment. If a bounded experiment is needed, record its question, required evidence, protected decision and response to a negative or inconclusive result in the existing plan. For a newly drafted experiment, obtain the ordinary breakdown approval before executing it; the downstream approach or production decision waits for its evidence. Reuse already-given authority. Explain the necessity and scope of any minimum enabling work. Keep production requirements allocated; an experiment does not prove production completion. This is a priority, not a forced serial order or a requirement for every task.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish approved, ready tickets only within the configured tracker and current write/status authority. If publication is not authorized or material prerequisites remain unresolved, hand over drafts with their actual status instead; preserve already-given authority without ceremonial reapproval. **How** depends on the tracker selected under [package tracker setup](../../project/TRACKER.md); the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** → write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers/titles it depends on. Use the per-ticket file template below: one ticket per file, never a single combined file.
- **A real issue tracker (GitHub, Linear, …)** → publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking / sub-issue relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. Apply the authorized `ready-for-agent` label only after actual readiness is established, unless instructed otherwise.

Work the **frontier**: any ticket whose blockers are all done. For a purely linear chain that means top to bottom.

For later commissioned execution of the whole set, hand over to /implement and its [whole-build coordination](../implement/references/whole-spec.md). Ticket publication is not builder reservation, verified integration or closure authority; this explicit planning invocation does not launch the build.

Do NOT close or modify any parent issue.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Source and requirements:** exact authoritative source/revision and relevant requirement/shared-criterion references.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (logically eligible; execution still requires current authority and safe coordination)".

**Status:** <draft/blocked/ready-for-agent, as actually established and authorized>

**Verify:** relevant behavior/check/evidence references; include integrated obligations where applicable.

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

<issue-template>

## Source and Requirements

Exact authoritative source/revision and relevant requirement/shared-criterion references.

## Parent

A reference to the parent issue on the tracker (if the source was an existing issue, otherwise omit this section).

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Verification

Relevant behavior/check/evidence references; include integrated obligations where applicable.

## Blocked by

- A reference to each blocking ticket, or "None (logically eligible; execution still requires current authority and safe coordination)".

</issue-template>

Material requirement/scope/interface changes use the existing amendment/approval process: preserve original wording and predecessor/replacement links, then reconcile affected ticket allocations and checks against the newly approved revision. Do not silently mutate history or reinterpret completed work as satisfying a changed promise. Reuse original complete planning records/master where required; ticket summaries do not replace them.

In either form, avoid specific file paths or code snippets: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.
