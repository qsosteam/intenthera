![Intenthera — From intent to outcome, without losing the thread.](assets/banner.svg)

# From intent to outcome, without losing the thread.

A shared system for Codex and Claude Code that keeps decisions, plans, implementation and evidence connected—from the first conversation to the finished project.

**Development preview · documentation only · 5 October 2026**

This repository explains the workflow being packaged. It is **not yet an installable kit**. There are no setup commands, bundled skills or verified portable host adapters here. The intended product will work with Codex or Claude Code independently; that compatibility is not established by this preview.

## Start here

**[Explore the workflow →](docs/workflow.md#map-1)** · [Preview status](docs/status.md) · [Credits](docs/credits.md)

Think of Intenthera as a way to keep a coding assistant's work connected: understand what you mean, agree what to make, build only the approved work, check it properly, and leave a record the next chat can follow.

![The connected normal build route, stages 0–6; other task routes are in the tour.](assets/guide/main-route.svg)

In words: read the project's rules, settle the request, agree the plan, build and check the authorised work, independently review it, preserve the outcome, then publish only when authorised and ready. Not every task goes through every stage. Diagnosis stays diagnosis; an already-approved change need not repeat planning.

**[Follow the connected diagram tour →](docs/workflow.md#map-1)**

The tour keeps the same stage numbers and names throughout. Each detailed map begins at the previous map's handover point, explains its branches in ordinary words, and links to the next map. Fixes show which stage to return to. You do not need to know skill names to read it; whenever a skill is named, it begins with `/`.

The illustrated cards are reading overviews, not the complete decision paths. Each chapter keeps its full decision diagram in an expandable section, followed by the original plain-English explanation. Click an illustration to view it at full size; use the full diagram's expand and zoom controls when needed.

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
