# The workflow, with skills

[← Start page](../README.md) · [Full-size map](../assets/guide/complete-workflow.svg) · [Guided tour](workflow.md#map-1)

This covers the maintained **delivery workflow**, not every installed plugin. The development kit provides setup; the map itself is not proof of automatic routing.

![The workflow with skills: a single top-to-bottom route, stages 0–6.](../assets/guide/complete-workflow.svg)

[Follow each stage →](workflow.md#map-1) · [Optional help ↓](#optional-help)

<details>
<summary>Stage-by-stage rules and exceptions</summary>

## Follow the numbers

0. **Choose the route.** `/delivery-workflow` reads project rules and the current request. New work starts at 1; an approved build at 3; change review at 4. Diagnosis uses `/debugging` and reports at 5. Standalone existing-code quality uses `/assess-code-quality` and reports at 5. Continue restores the saved stage, scope and permission.
1. **Understand.** Reuse answers; ask only what matters. Ordinary clarification is simple. Commissioned interviews use `/clarify-requirements`; unsettled approaches can use `/explore-options`. Evidence goes back into the relevant decision.
2. **Plan.** Reuse a sound plan or plan bounded work directly. Commissioned `/co-plan` runs understanding → planning → premortem → hardening. **Every phase needs the author and two independent reviewers to approve the same version.** Changed versions need fresh votes. Planning alone hands over at 5; building needs authority.
3. **Build and test.** `/implement` owns authorised edits. Use `/tdd` where appropriate, at agreed test surfaces. Check useful pieces and the required final result. Unexpected failures go to `/debugging`; authorised fixes return to the builder.
4. **Review independently.** `/review-changes` assigns A standards + quality, B requirements. A uses `/assess-code-quality` in the same assignment when a verdict or risk/policy requires it; a screen alone is not a ship verdict. **No spec: skip B and report Spec not assessed—not a pass.** Keep results separate. Required findings return to 3 only with repair authority; otherwise report. Missing required proof holds the affected claim. Authorised `/refactor-for-clarity` preserves checked behaviour, then gets fresh checks and review.
5. **Record and hand over.** Keep result, evidence, gaps and next permitted action. Before closing applicable planning, reconcile the original questions, answers and final decisions verbatim into a complete master. Summaries do not replace originals. `/handoff` is an explicit portable-session transfer, not that master. Built, checked, reviewed, installed and accepted are different states.
6. **Publish and verify.** Publish only with separate authority and readiness. Check the actual published result. Failed readback holds the success claim; owner acceptance stays separate.

</details>

## Optional help

Whole-project planning has a [section-by-section route](project-planning.md): confirm the project, /co-plan its planning sections, approve the list, then answer normally three ready questions per batch. Each completed section needs a gap check, full-wording master and owner confirmation. Included in v0.2.2-dev; existing projects need [reviewed migration](migration.md).

Choose only what the task needs and permits. These are supporting tools, not another sequence to complete.

| Need | Skill and boundary |
| --- | --- |
| Bounded source questions | `/focused-research` |
| Substantial technical investigation | `/deep-technical-research` — explicitly commissioned; not a universal QS/legal/academic method |
| A runnable answer to a design question | `/prototype` — authorised throwaway work, not production proof |
| Interview with glossary records | `/clarify-and-record` — by request |
| Clear terminology and decisions | `/domain-modeling` |
| Clear code interfaces | `/module-design` |
| A long effort with unresolved decisions | `/map-decisions` — by request; decisions, not a build pipeline |
| Accepted requirements or build slices | `/write-spec`, `/plan-tickets` — by request; reuse adequate records |
| Structural assessment | `/assess-architecture` — by request; a chosen idea returns to understanding |
| Agent instruction edits | `/writing-for-agents` |
| Make checked code easier to follow | `/refactor-for-clarity` — authorised only; preserve behaviour, recheck and review |

Diagnosis-only uses `/debugging`; standalone existing-code quality uses `/assess-code-quality`. Both report their findings at stage 5 without gaining repair authority. Continue restores the saved stage and permission.

<details>
<summary>Supporting guidance — only when relevant</summary>

## The guidance rail

The same map now includes conditional whole-build coordination under /implement; recipient questionnaires under /clarify-requirements; and incoming work, session learning and change explanations under /delivery-workflow. They add no new skill boxes or compulsory stages. [Per-skill v1.3 decisions](matt-v1.3.md).

These are references, not extra mandatory skills: security/privacy/source rights/permissions; source checks, frontend, API/shared state and risky assumptions; browser checks, performance, observability and CI/CD; Git, migration and release/recovery; documentation, exact baselines, check evidence and review records. Load only what applies. Specialist security work retains its own commission and gates.

Project rules and the owner’s request control authority. The kit includes separate native Codex and Claude Code instructions. Full production and cross-host qualification remain deferred; see [status](status.md).

</details>
