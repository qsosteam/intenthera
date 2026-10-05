---
name: write-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

Use the receiving project’s current tracker instructions and authorized label vocabulary. If absent, read [package tracker setup](../../project/TRACKER.md) and use its local-markdown fallback within the task’s write authority. Do not install or contact an external tracker just to run this workflow.

## Process

0. Identify the commissioned initiative/capability and exact current approved decision/spec sources, revision and owner authority. Use the receiving project's existing index/master and requirement IDs; when no capability map is needed, use the originating issue/criteria. Compare requested behavior, consumer and exclusions with the selected source, not only approval or a fresh hash: a current sibling spec may be wrong. Resolve material identity, authority or revision conflicts before affected readiness; preserve other writers' work. Reuse the original answers and approved assumptions. Mark missing material decisions as unresolved with a precise clarification handoff rather than guessing or restarting an interview. A draft may proceed from known facts without claiming implementation readiness.

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below in the existing authorized record. Publish to the configured issue tracker only within the current commission's write authority; otherwise hand over a draft without an external write. Apply `ready-for-agent` only when blocking decisions/prerequisites are resolved and that status is authorized. Existing approval/write authority need not be requested again. Spec approval, publication and implementation authorization remain separate.

Preserve the approved original wording and available questions/answers, attribution, order and qualifications under project policy. Where a complete planning master is required, reconcile relevant original blocks and final decisions into it verbatim before claiming completion; a source link or summary alone is insufficient. Disclose unavailable originals and protected-source boundaries without inventing quotes or moving confidential material outside its approved scope.

Propose material requirement/interface/scope changes as dated amendments with reason, affected specs/tickets/checks and required approval; preserve predecessor wording and identify the new current revision only after appropriate authorization. Do not rewrite approved requirements to excuse existing code. Authorized nonmaterial technical or clerical refinements retain normal autonomy.

<spec-template>

## Source and Scope

Commissioned initiative/capability, exact authoritative sources and approved revisions, relevant requirement references, permitted scope and links to the original decision/master record. Reuse an equivalent existing field rather than duplicate it.

## Change State and Open Prerequisites

Approved versus proposed decisions/amendments, superseded-source references and unresolved prerequisites with the next clearing question/check. State draft/readiness separately from publication or execution authority.

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
