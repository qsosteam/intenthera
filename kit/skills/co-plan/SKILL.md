---
name: co-plan
description: "Run rigorous, resumable collaborative planning led by the installed host with two independent native host reviewer subagents. Use when the user requests co-plan, coplan, or its understanding, planning, premortem, and hardening workflow. Discover relevant skills, tools, plugins, maps, audits, and evidence first. Completion requires all three roles to approve the same frozen candidate; implementation remains separate."
metadata:
  short-description: "Host-native planning with two native reviewers"
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

# Co-plan

Before starting or resuming, read [the protocol](references/co-plan-protocol.md) and [native reviewer runtime](references/reviewer-runtime.md). Installing, inspecting, or explaining this skill does not start a planning run.

For commissioned new-project planning or whole-project replanning, read [project planning](../delivery-workflow/references/project-planning.md). First establish or confirm the project, then use this run to design the section programme before the section interviews. If this run already concerns that programme, continue its phases once; do not recursively launch another programme run. Resume an adequate approved programme rather than recreate it. Bounded changes retain the ordinary route below.

Before understanding or planning decisions that affect permissions, sensitive data, untrusted inputs/files, external integrations, dependencies/install scripts or AI/tool actions, read [security guidance](../delivery-workflow/references/security-route.md). Keep this planning commission and the specialist invocation restrictions; guidance does not launch a scan or authorise implementation.

Before planning dependent decisions about a requested performance assessment/optimisation, approved performance requirement, a slow/regressing path or an important workload/resource change, read [performance guidance](../delivery-workflow/references/performance.md). Keep this planning authority; the guide adds conditional checks, not implementation or benchmark permission.

When operational visibility is requested, a meaningful API, background-job, retry or integration change needs evidence, or an investigation exposes a visibility gap, read [observability guidance](../delivery-workflow/references/observability.md). Reuse adequate existing signals and keep this skill's scope and authority; ordinary tasks need no new monitoring stack. Diagnosis or review alone does not authorize instrumentation, alert changes or production probes.

When planning CI/CD, automated-check changes or release-integrity decisions, read [CI/CD guidance](../delivery-workflow/references/ci-cd.md). Reuse current check policy; this guidance adds no implementation or release authority.

When planning commit/history/version decisions, read [Git guidance](../delivery-workflow/references/git.md). For documentation or decision-record work and changed documented promises, read [documentation guidance](../delivery-workflow/references/documentation.md). For replacement/retirement/migration or supported-consumer compatibility, read [migration guidance](../delivery-workflow/references/migration.md). For release/activation, rollout/recovery or operational-handoff planning, read [release guidance](../delivery-workflow/references/release.md). Read only applicable branches; keep this planning commission and existing approval gates.

## Workflow

0. Discover relevant skills, plugins, native tools, codebase maps, audits, tests, evidence, and current project policy. Record availability, freshness, intended use, actual use, gaps, and justified fallbacks.
1. Initialize or safely resume the exact task. Record the active skill and reference hashes and establish two distinct native host reviewer subagents.
2. Converge on **understanding**: outcome, context, constraints, assumptions, coverage, and material unknowns.
3. Converge on the **plan**: approach, acceptance criteria, dependencies, testing, security, operations, ownership, and decisions.
4. Converge on a **premortem** with stable failure-mode IDs.
5. **Harden** the plan against every failure mode and complete a full coherence and coverage review.
6. At each completed, paused or blocked owner handoff, give the [owner summary in chat](references/co-plan-protocol.md#owner-summary-in-chat). The owner must be able to understand the planning outcome without opening the records.
7. Apply a target artifact only when separately requested and authorized. Planning alone never authorizes implementation.

## Roles and votes

- **Orchestrator:** the current host task leads discovery, writes run artifacts, freezes candidates, records actual tool results, resolves objections, and casts its own reasoned vote.
- **Reviewer A and Reviewer B:** two different native host subagents created through the collaboration API exposed in the current session. Each gives a separately attributable first assessment of the same frozen candidate before seeing the other's current conclusions.

All three roles must cast genuine votes on the identical run, phase, iteration, turn, manifest path, and manifest hash. Save each exact reviewer prompt and raw reply. The authoritative reviewer identity is the native reviewer identity established by the active adapter’s actual dispatch result, such as `<actual-native-reviewer-identity>`; never invent, infer or substitute an identity. A reviewer vote counts only when it appears inside that reviewer's matching raw response envelope and carries that exact native reviewer identity. Store it verbatim inside a vote record that also contains the computed raw-response hash; do not rewrite the response or manufacture a separate vote. Never simulate a reviewer, reuse one task or response as two votes, copy a vote into another identity, count an old provider vote, or replace a missing vote with the orchestrator's judgment.

The orchestrator is the designated run-artifact writer as a procedural responsibility. Native subagents may have tools; read-only, no-edit, no-contact, and no-child-agent directions are behavioral commission rules, not sandbox guarantees. State any observed violation or uncertainty and reject affected votes. Do not claim cryptographic execution proof, global exclusion from other tasks, or automatic convergence certification.

## Convergence

There is no fixed iteration, retry, failure-mode-count, or elapsed-time cap. Continue until evidence, coverage, objections, material unknowns, and all three votes converge. Every changed candidate gets a new immutable iteration and a fresh three-vote round. Repeated objections require new evidence, decomposition, a changed candidate, or an explicit blocker; they never justify lowering the gate or forcing agreement.

Pause only for a genuine missing prerequisite, user decision, unavailable required reviewer capability, ambiguous delivery or identity, or unavoidable execution limit. Write a resumable checkpoint that states exactly what remains. Unlimited loops support rigor but do not prove exhaustive coverage; report exclusions and residual risks honestly.

## Runtime and project policy

- Use only native collaboration tools actually exposed in the current session. Verify callable names and contracts at run start. The current contract uses the actual create, dispatch, wait, inspect and cancel tools named by [the active runtime](../../runtime/codex.md) or [Claude runtime](../../runtime/claude.md).
- Do not launch another provider CLI, tmux, or a terminal reviewer. Do not use `create_thread` for reviewers because it creates a user-owned persistent task.
- Follow the target project's current model policy. Use only current supported native model/settings permitted by the receiving project; record requested, accepted and observable effective settings separately.
- Use fresh run-owned reviewer identities. Do not borrow persistent project tasks or repurpose unrelated agents.

## Resume and migration

Resume only after matching the original task hash, current run directory, recorded orchestrator task, frozen candidate hashes, and native reviewer identities against current native tool results. If a reviewer task is unavailable, record replacement lineage, run a fresh probe, and obtain a fresh vote. Stored native identities remain historical until the current API confirms them.

For a run created under an older protocol, preserve its request, artifacts, evidence, decisions, objections, transcripts, votes, authors, and provider identities without rewriting them. Inspect its state and every in-flight turn. If delivery, activity, ownership, or lock state is ambiguous, leave the old run read-only and exclude all uncertain turns and votes. Start a clearly named successor run only after old work is safely ended or explicitly recorded as unknown and ineligible. Record the predecessor/successor relationship and role mapping. Obtain two fresh native reviewer votes plus a fresh orchestrator vote on the current frozen candidate; never relabel an old Claude or other-provider vote.

## Provenance

This edition ports the active three-role protocol to independent native Codex and Claude Code runtimes. Historical run records retain their real identities and remain outside this public payload. Old votes never satisfy a fresh native round.
