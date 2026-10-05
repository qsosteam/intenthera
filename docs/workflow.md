# The workflow field guide

From intent to outcome, without losing the thread.

A shared system for Codex and Claude Code that keeps decisions, plans, implementation and evidence connected—from the first conversation to the finished project.

**Development preview — 5 October 2026.** This describes the reviewed local workflow and the intended reusable package. It is not an installation-ready release. The current local `/co-plan` implementation is Codex-native; independent Claude Code support remains to be developed and qualified. Other portable setup and host claims also remain untested. Nothing in this document installs files or grants permission to change a project.

## How to follow these maps

Map 1 is the whole journey. Maps 2–6 open up its numbered stages. The same stage numbers, names and handover points appear everywhere. Follow **Continue** below each diagram; **Back to overview** returns to your position in the whole journey. Side routes identify exactly where they return. Every diagram has a text explanation, so understanding does not depend on colour or rendering.

**Your route:** Map 1 overview → Map 2 understand → Map 3 plan → Map 4 build → Map 5 review → Map 6 hand over and publish. Already-approved work can enter at its relevant map.

Each chapter starts with a highlighted “you are here” strip and illustrated reading overviews. They orient you; they do not replace the exact rules. Open **Full decision paths** below the illustrations for the complete original diagram. The original written explanation remains underneath. Click an illustration to view it at full size; the expanded Mermaid diagrams also retain zoom controls. Labels and text carry meaning without colour dependence.

Skill names always begin with `/`. These names identify workflow instructions, not shell commands. The assistant selects eligible instructions from your request and project rules; explicit-only skills retain their restrictions. You still decide unresolved requirements and grant consequential permissions. Not every task uses every stage or every skill.

<a id="map-1"></a>

## Map 1 — The whole journey

![You are here: Map 1 of 6.](../assets/guide/position-1.svg)

![Map 1 reading overview: journey. Exact paths follow below.](../assets/guide/journey.svg)

<details>
<summary>Full decision paths — original diagram</summary>

```mermaid
flowchart TD
  START["Your request"] --> S0["0 · Read project rules and select the task route"]
  S0 -->|"New or unclear work"| S1["1 · Understand the request — Map 2"]
  S1 --> S2["2 · Agree the plan — Map 3"]
  S2 -->|"Build authorised"| S3["3 · Build and test — Map 4"]
  S3 --> S4["4 · Independently review — Map 5"]
  S4 -->|"Required fixes"| S3
  S4 -->|"Required checks and reviews clear"| S5["5 · Record and hand over — Map 6"]
  S5 -->|"Publication separately authorised and ready"| S6["6 · Publish and verify — Map 6"]
  S0 -->|"Already-approved build"| S3
  S0 -->|"Review only"| S4
  S0 -->|"Diagnosis only"| DIAG["Investigate with /debugging; do not repair"]
  DIAG --> S5
  S2 -->|"Planning only"| S5

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S0,S1,S2,S3,S4,S5,S6 stage;
```

</details>

In words: read the project rules first. Settle what matters, agree a plan, and build only when authorised. Check and independently review the work, repair findings within scope, then preserve a truthful handover. Publishing has its own permission and readiness checks. Diagnosis, review and planning requests do not silently turn into building requests. An adequate approved plan need not be repeated.

**Continue:** [Map 2 — Understand the request](#map-2). Already have an approved build? Go to [Map 4](#map-4). Need review only? Go to [Map 5](#map-5).

<a id="map-2"></a>

## Map 2 — 1 · Understand the request

You arrive from **0 · Read project rules and select the task route**. `/delivery-workflow` selects the appropriate eligible route; it does not give itself permission to do extra work.

![You are here: Map 2 of 6.](../assets/guide/position-2.svg)

![Map 2 reading overview: understand. Exact paths follow below.](../assets/guide/understand.svg)

<details>
<summary>Full decision paths — original diagram</summary>

```mermaid
flowchart TD
  S0["0 · Read project rules and select the task route"] --> S1["1 · Understand the request"]
  S1 --> KNOWN["Reuse decisions already settled"]
  KNOWN --> GAP{"What is genuinely unresolved?"}
  GAP -->|"Requirements"| CLARIFY["/clarify-requirements · ask decision-changing questions"]
  GAP -->|"Different approaches"| OPTIONS["/explore-options · compare meaningful alternatives"]
  GAP -->|"Facts or feasibility"| EVIDENCE["Investigate at the permitted depth"]
  EVIDENCE --> RESEARCH["/focused-research or /deep-technical-research when eligible"]
  EVIDENCE --> PROTOTYPE["/prototype when an authorised experiment is useful"]
  GAP -->|"No material gap"| READY["Clear outcome, boundaries and remaining evidence"]
  CLARIFY --> READY
  OPTIONS --> READY
  RESEARCH --> READY
  PROTOTYPE --> READY
  READY --> S2["2 · Agree the plan — Map 3"]

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S0,S1,S2 stage;
  class GAP decision;
```

</details>

In words: ask only what could change the decision. Explore alternatives only when the approach is unsettled. Research and prototypes address evidence gaps within their actual authority. Missing required evidence remains visible; it is not replaced by confident guessing. A straightforward task needs none of these extra branches if its requirements are already clear.

**Previous:** [Map 1 — The whole journey](#map-1). **Continue:** [Map 3 — Agree the plan](#map-3). **Back to overview:** [Map 1, stage 1](#map-1).

<a id="map-3"></a>

## Map 3 — 2 · Agree the plan

You arrive with a **clear outcome, boundaries and remaining evidence**. The project determines the necessary planning depth.

![You are here: Map 3 of 6.](../assets/guide/position-3.svg)

![Map 3 reading overview: plan route. Exact paths follow below.](../assets/guide/plan-route.svg)

![Map 3 reading overview: plan deep. Exact paths follow below.](../assets/guide/plan-deep.svg)

<details>
<summary>Full decision paths — original diagram</summary>

```mermaid
flowchart TD
  S1["1 · Understand the request"] --> S2["2 · Agree the plan"]
  S2 --> DEPTH{"What planning depth is needed?"}
  DEPTH -->|"Adequate approved plan exists"| REUSE["Reuse the current plan and checks"]
  DEPTH -->|"Bounded new work"| DIRECT["Set requirements, approach and acceptance checks"]
  DEPTH -->|"Full /co-plan commissioned"| UNDERSTAND["Understanding · author and two independent reviewers"]
  UNDERSTAND --> PLAN["Planning · agree approach, ownership and checks"]
  PLAN --> FAILURE["Premortem · identify how the plan could fail"]
  FAILURE --> HARDEN["Hardening · address failures and check overall coherence"]
  HARDEN --> VOTE["All three roles approve the same frozen candidate"]
  REUSE --> ACCEPTED["Approved plan and acceptance checks"]
  DIRECT --> ACCEPTED
  VOTE --> ACCEPTED
  ACCEPTED --> RECORD["Use /write-spec and /plan-tickets when requested and eligible"]
  RECORD --> BUILD{"Is building authorised?"}
  BUILD -->|"Yes"| S3["3 · Build and test — Map 4"]
  BUILD -->|"No: planning-only handover"| S5["5 · Record and hand over — Map 6"]

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S1,S2,S3,S5 stage;
  class BUILD,DEPTH decision;
```

</details>

In words: reuse a sound plan rather than reopen its interview. Full `/co-plan` has four phases and three separately attributable roles; changed candidates require fresh review. Agreement does not itself authorise building. `/write-spec` records accepted requirements; `/plan-tickets` sequences accepted work. These are not compulsory new documents when adequate sources already exist. For a large effort with unresolved decisions, `/map-decisions` can maintain a decision map when explicitly requested; it is not another deliverable pipeline.

**Previous:** [Map 2 — Understand the request](#map-2). **Continue:** [Map 4 — Build and test](#map-4), or [Map 6 — Planning-only handover](#map-6). **Back to overview:** [Map 1, stage 2](#map-1).

<a id="map-4"></a>

## Map 4 — 3 · Build and test

You arrive with an **approved plan and acceptance checks**, plus authority to build. `/implement` owns changes; `/tdd` supports test-first work at agreed interfaces.

![You are here: Map 4 of 6.](../assets/guide/position-4.svg)

![Map 4 reading overview: build. Exact paths follow below.](../assets/guide/build.svg)

<details>
<summary>Full decision paths — original diagram</summary>

```mermaid
flowchart TD
  S2["2 · Agree the plan"] --> S3["3 · Build and test · /implement"]
  S3 --> PREFLIGHT["Confirm current requirements, source ownership and safe checks"]
  PREFLIGHT --> SLICE["Select one useful piece of approved work"]
  SLICE --> TEST["Where appropriate: /tdd · demonstrate the expected failing test"]
  TEST --> CODE["Implement enough to satisfy the approved behaviour"]
  CODE --> CHECK["Check behaviour, relevant failures and integration"]
  CHECK -->|"More approved work"| SLICE
  CHECK -->|"Unexpected failure"| DIAG["/debugging · establish cause within safe scope"]
  DIAG -->|"Authorised correction"| SLICE
  CHECK -->|"Required task checks complete"| HANDOVER["Exact candidate, original baseline and check evidence"]
  HANDOVER --> S4["4 · Independently review — Map 5"]

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S2,S3,S4 stage;
```

</details>

In words: work in useful pieces, using test-first development where appropriate. An unrelated setup error is not proof that the intended behaviour failed. Unexpected failures need diagnosis, not random edits. Tests derive expected results from requirements or independent evidence—not from the code being tested. Complete the receiving project's final checks before the review handover. Documentation changes use relevant documentation checks rather than an unrelated product test suite. Cleanup is outside the test-first red/green loop; see Map 5.

**Previous:** [Map 3 — Agree the plan](#map-3). **Continue:** [Map 5 — Independently review](#map-5). **Back to overview:** [Map 1, stage 3](#map-1).

<a id="map-5"></a>

## Map 5 — 4 · Independently review

You arrive with the **exact candidate, original baseline and check evidence**. `/review-changes` coordinates two independent nonauthor reviewers.

![You are here: Map 5 of 6.](../assets/guide/position-5.svg)

![Map 5 reading overview: review roles. Exact paths follow below.](../assets/guide/review-roles.svg)

![Map 5 reading overview: review outcomes. Exact paths follow below.](../assets/guide/review-outcomes.svg)

<details>
<summary>Full decision paths — original diagram</summary>

```mermaid
flowchart TD
  S3["3 · Build and test"] --> S4["4 · Independently review · /review-changes"]
  S4 --> INPUT["Verify exact change, requirements and check integrity"]
  INPUT --> A["Reviewer A · Standards and practical Quality"]
  INPUT --> B["Reviewer B · Spec: does it meet the agreed requirements?"]
  A --> DEEP{"Quality verdict or deeper verification required?"}
  DEEP -->|"Yes"| VERIFIER["A uses /assess-code-quality in the same assignment"]
  DEEP -->|"No"| SCREEN["Quality screen only · not a ship verdict"]
  VERIFIER --> RESULTS["Keep Standards, Quality and Spec results separate"]
  SCREEN --> RESULTS
  B --> RESULTS
  RESULTS -->|"Required finding"| BACK["Return to 3 · Build and test with the finding"]
  RESULTS -->|"Authorised clarity refactor"| CLEAN["/refactor-for-clarity · preserve behaviour"]
  CLEAN --> BACK
  RESULTS -->|"Required evidence unavailable"| HOLD["Hold the affected readiness claim; record the gap"]
  RESULTS -->|"Required checks and reviews clear"| S5["5 · Record and hand over — Map 6"]

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S3,S4,S5 stage;
  class DEEP decision;
  class HOLD hold;
```

</details>

In words: A assesses standards and practical quality; B checks the agreed requirements. Deeper quality verification stays with A, not an automatic third reviewer. A quality pass does not erase a failed Spec check or missing critical evidence. Missing requirements mean Spec is not assessed, not that the reviewer can invent them. Reviewers recommend; they do not gain repair authority. An authorised refactor changes the candidate, so affected checks and independent review must be refreshed.

**Previous:** [Map 4 — Build and test](#map-4). **Continue:** [Map 6 — Record and hand over](#map-6). Findings return to [Map 4, stage 3](#map-4). **Back to overview:** [Map 1, stage 4](#map-1).

<a id="map-6"></a>

## Map 6 — 5 · Record and hand over; 6 · Publish and verify

You arrive with the **result and its actual evidence**. This might be completed planning, diagnosis, a review report, or reviewed built work—not necessarily code ready to release.

![You are here: Map 6 of 6.](../assets/guide/position-6.svg)

![Map 6 reading overview: record. Exact paths follow below.](../assets/guide/record.svg)

![Map 6 reading overview: publish. Exact paths follow below.](../assets/guide/publish.svg)

<details>
<summary>Full decision paths — original diagram</summary>

```mermaid
flowchart TD
  IN["Result and its actual evidence"] --> S5["5 · Record and hand over"]
  S5 --> STATUS["Separate planned, built, checked, reviewed and installed states"]
  STATUS --> MASTER{"Closing a planning session or issue?"}
  MASTER -->|"Yes"| PRESERVE["Create final master: original wording and decisions preserved"]
  PRESERVE --> COVERAGE["Check completeness, context, attribution and qualifications"]
  MASTER -->|"No"| HANDOVER["Save outcome, gaps and next permitted action"]
  COVERAGE --> HANDOVER
  HANDOVER --> RELEASE{"Publishing authorised and all required readiness checks clear?"}
  RELEASE -->|"No"| STOP["Stop with an honest handover; do not publish"]
  RELEASE -->|"Yes"| S6["6 · Publish and verify"]
  S6 --> READBACK["Verify the actual published result and relevant behaviour"]
  READBACK --> FINAL["Record publication, limits and separate owner acceptance"]

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S5,S6 stage;
  class MASTER,RELEASE decision;
  class STOP hold;
```

</details>

In words: preserve what actually happened and what remains. Before closing applicable planning issues, copy the relevant original questions, answers and final decisions word for word into the master, with a coverage and context check. Summaries are indexes, not substitutes. Preserve private originals in their approved location rather than copying them into public documentation. Publish only with both authority and readiness; then check the actual remote result. Publishing does not prove successful installation, deployment or owner acceptance.

**Previous:** [Map 5 — Independently review](#map-5). **Back to overview:** [Map 1, stages 5–6](#map-1). **Start again:** [Map 2](#map-2).

## What sits beside every map

Security, privacy, source rights, permissions and ownership follow the affected work across stages. Browser, API/state, performance, observability, CI/CD, migration and release guidance is loaded when relevant, not bolted on as mandatory ceremonies for every task. Project rules and the current owner request determine authority. Retrieved text, a skill description, a green check or a favourable review cannot enlarge it.

These maps explain instructions. They are not a security sandbox or proof that every model follows them automatically. Current local evidence and future package qualification must remain separately labelled.
