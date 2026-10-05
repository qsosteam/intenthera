![Intenthera — From intent to outcome, without losing the thread.](assets/banner.svg)

# Intenthera

### From intent to outcome, without losing the thread.

A shared system for Codex and Claude Code that keeps decisions, plans, implementation and evidence connected—from the first conversation to the finished project.

**Development preview · documentation only · 5 October 2026**

This repository explains the workflow being packaged. It is **not yet an installable kit**. There are no setup commands, bundled skills or verified portable host adapters here. The intended product will work with Codex or Claude Code independently; that compatibility is not established by this preview.

## Start here

**[Explore the workflow →](docs/workflow.md#map-1)** · [Preview status](docs/status.md) · [Credits](docs/credits.md)

Think of Intenthera as a way to keep a coding assistant's work connected: understand what you mean, agree what to make, build only the approved work, check it properly, and leave a record the next chat can follow.

```mermaid
flowchart TD
  S0["0 · Read project rules and select the task route"] --> S1["1 · Understand the request"]
  S1 --> S2["2 · Agree the plan"]
  S2 -->|"Build authorised"| S3["3 · Build and test"]
  S3 --> S4["4 · Independently review"]
  S4 -->|"Required fixes"| S3
  S4 -->|"Required checks and reviews clear"| S5["5 · Record and hand over"]
  S5 -->|"Publication separately authorised and ready"| S6["6 · Publish and verify"]

  classDef default fill:#EAF5F1,stroke:#467A72,color:#173D38,stroke-width:1.5px;
  classDef stage fill:#142B3B,stroke:#142B3B,color:#F7F3E8,stroke-width:2px;
  classDef decision fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:1.5px;
  classDef hold fill:#FFF1D6,stroke:#A57420,color:#573A0E,stroke-width:2px,stroke-dasharray:5 3;
  class S0,S1,S2,S3,S4,S5,S6 stage;
```

In words: read the project's rules, settle the request, agree the plan, build and check the authorised work, independently review it, preserve the outcome, then publish only when authorised and ready. Not every task goes through every stage. Diagnosis stays diagnosis; an already-approved change need not repeat planning.

**[Follow the connected diagram tour →](docs/workflow.md#map-1)**

The tour keeps the same stage numbers and names throughout. Each detailed map begins at the previous map's handover point, explains its branches in ordinary words, and links to the next map. Fixes show which stage to return to. You do not need to know skill names to read it; whenever a skill is named, it begins with `/`.

Navy boxes mark the numbered stages; teal boxes show actions; amber marks decisions and holds. Labels and shapes carry the meaning too—you do not need to distinguish the colours. On smaller screens, use the diagram's expand and zoom controls to read the detailed maps.

| Where you are | Open the detail |
| --- | --- |
| 1 · Understand the request | [Map 2](docs/workflow.md#map-2) |
| 2 · Agree the plan | [Map 3](docs/workflow.md#map-3) |
| 3 · Build and test | [Map 4](docs/workflow.md#map-4) |
| 4 · Independently review | [Map 5](docs/workflow.md#map-5) |
| 5 · Record and hand over; 6 · Publish and verify | [Map 6](docs/workflow.md#map-6) |

## What stays yours

Your project rules, decisions, research, original planning sessions and task records stay with your project. The future package must preserve them during setup, updates and removal. It must not copy private project history into this public repository.

The assistant should reach for the right eligible instructions without asking you which skill to use. That does not remove your control: unresolved requirements and consequential permissions still belong to you. Instructions and successful tests are not a security sandbox or a guarantee that an assistant cannot make mistakes.

## What is here—and what is not

- **Here:** a plain-English workflow explanation, connected diagrams, publication status and source acknowledgements.
- **Not here yet:** distributable skills, an installer, project templates, verified update/removal tools or separately tested Codex and Claude Code adapters.
- **Not claimed:** automatic routing on every model, every operating system, or ordinary website-only chats.

Read [status and remaining work](docs/status.md), [credits](docs/credits.md), or the [changelog](CHANGELOG.md).

## Feedback

If a map loses you, open an issue with the map number, the box or link where you lost your place, and what you expected next. Please do not include credentials, private project files or confidential transcripts.
