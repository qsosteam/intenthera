# What we took from Matt's v1.3

[← Workflow](workflow.md) · [Setup](install.md)

Reviewed on 5 October 2026 against [v1.3.1](https://github.com/mattpocock/skills/tree/v1.3.1): all 27 shipped skills, all 10 repository-only skills and the removed merge-conflict skill. We kept 22 Intenthera skills, adding useful guidance inside existing owners rather than more commands.

These adaptations are included in the v0.1.1-dev kit. They do not update projects already installed. **Adapt** means selected ideas with our safeguards; **keep** means the current workflow already covers the useful behavior. **Leave out** means no core delivery need, not that the skill is bad.

## Shipped skills

| Matt's skill | Decision and Intenthera home |
| --- | --- |
| /ask-matt | Adapt routing for whole builds, incoming work and session learning in /delivery-workflow. |
| /code-review | Keep /review-changes: separate Standards, Quality and Spec evidence. |
| /codebase-design | Keep /module-design; qualify vocabulary/seam rules and support both glossary names. |
| /diagnosing-bugs | Keep /debugging; optional session-learning proposal after observed workflow friction. |
| /domain-modeling | Adapt GLOSSARY names in /domain-modeling while preserving legacy/custom sources. |
| /grill-with-docs | Keep /clarify-and-record; load both eligible sources separately through the host adapter. |
| /implement | Keep /implement's build/check/review and authority gates. |
| /implement-spec | Adapt whole-build coordination inside /implement; safe parallel or sequential execution. |
| /improve-codebase-architecture | Keep /assess-architecture; compatible glossary selection and earned seams. |
| /pr | Adapt small useful visuals, real evidence and recovery/blast radius in /delivery-workflow reports. |
| /prototype | Keep /prototype; repair inherited no-test, promotion and branch wording. |
| /research | Keep /focused-research; substantial work stays with /deep-technical-research. |
| /retro | Adapt evidence-linked, proposal-first session learning in /delivery-workflow. |
| /setup-matt-pocock-skills | Keep preview/apply/check setup; find established vocabulary without renaming it. |
| /tdd | Keep /tdd; use the authoritative glossary, including legacy names. |
| /to-spec | Keep /write-spec's originals, requirement revisions and readiness protections. |
| /to-tickets | Keep /plan-tickets; add the handoff to whole-build /implement coordination. |
| /triage | Adapt full incoming-report context and actual readiness in /delivery-workflow. |
| /wayfinder | Keep /map-decisions; qualify claims, status changes and history preservation. |
| /wizard | Adapt human prerequisite checklists; no automatic access, secret capture or provisioning. |
| /grill-me | Keep /clarify-requirements; no duplicate interview command. |
| /grilling | Keep manageable rounds and genuine user decisions in /clarify-requirements. |
| /handoff | Adapt durable current state, original locators and next authority in /handoff. |
| /teach | Leave out lesson workspaces; reuse plain concept grounding in explanations. |
| /to-questionnaire | Adapt recipient-held questions as a /clarify-requirements reference. |
| /wait-what | Adapt clearer explanations in /delivery-workflow without restarting planning. |
| /writing-for-agents | Keep pointer/disclosure principles; strengthen host-specific separate source loads. |

## Repository-only skills

| Matt's skill | Decision |
| --- | --- |
| /claude-handoff | Leave out provider/background CLI launch; retain native /handoff and host adapters. |
| /loop-me | Keep relevant clarification/checkpoint principles; no new life-automation workflow. |
| /setup-ts-deep-modules | Adapt safe compliant/violation/restored enforcement proof in existing CI/CD guidance. |
| /writing-beats | Adapt grounding for explanations, not a mandatory article-writing pipeline. |
| /writing-fragments | Keep raw-input/user-edit preservation through existing record policy. |
| /writing-shape | Adapt audience-appropriate visuals, not forced paragraph approvals. |
| /git-guardrails-claude-code | Keep Git boundaries; don't install hooks or call regex interception a security sandbox. |
| /migrate-to-shoehorn | Leave out default TypeScript fixture-library migration; adopt only for an actual use case. |
| /scaffold-exercises | Leave out course-specific scaffolding and automatic commits. |
| /setup-pre-commit | Keep stack-appropriate check guidance; no universal hook/tool installation. |

Removed upstream: /resolving-merge-conflicts. Intenthera has no matching skill to remove; authorized conflict diagnosis/resolution still follows /debugging and Git guidance.

## Boundaries we kept

Planning is not build permission. Build success is not permission to close issues, commit or publish. Parallel workers need safe ownership, and a diagram is not verification. Old CONTEXT files remain valid; ambiguous definitions are resolved rather than merged silently. Useful regression tests survive until equivalent protection exists. Prototypes stay safe learning artifacts until an authorized build checks them.

The instructions are cooperative guidance, not locks or enforced security. Installation-layout checks do not prove every native host/model follows every branch. Tests and original review records remain private; see [status](status.md) for qualification limits and [credits](credits.md) for source notices.
