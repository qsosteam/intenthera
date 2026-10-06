![Intenthera — From intent to outcome, without losing the thread.](assets/banner.svg)

# From intent to outcome, without losing the thread.

Plan clearly. Build what was agreed. Check the result. Keep the record.

**A plugin for Codex and Claude Code.** One shared workflow, with separate rules and records for each project. Development release—not production certification. [Limits →](docs/status.md)

**0.3.0-dev is under testing—not production-ready or cloud-qualified.** This GitHub source contains the portable setup and reviewed-upgrade candidate. Local checks and independent source reviews passed; fresh Codex, Claude Code and Claude cloud tests are still outstanding. [Test this candidate →](docs/cloud-testing.md) · [Status →](docs/status.md)

## Put it in your project

The steps below use the older **v0.2.2-dev tagged download**, not the cloud-test candidate. Existing projects must not silently follow a moving `main`; review the exact version and approve their upgrade first.

1. [Download v0.2.2-dev](https://github.com/qsosteam/intenthera/archive/refs/tags/v0.2.2-dev.zip) and unzip it.
2. [Install the plugin in your app](docs/install.md#1-install-the-plugin). You only need the app you use.
3. Open your project, then ask:

> Use Intenthera's /setup-project for this project. Inspect my existing rules first. Show the preview and explain adapt or replace. Preserve my code, documents and mandatory policies. Apply only the preview I approve while affected sessions are paused, then check it against the loaded plugin.

**Adapt:** keep existing instructions and add the workflow. **Replace:** rebuild selected startup instructions after reviewing their policies; keep originals backed up. Neither option deletes your code or planning documents.

[Setup instructions and terminal commands →](docs/install.md)

```mermaid
flowchart LR
  A["1 · Install plugin<br/>Shared skills and tools"] --> B["2 · Set up project<br/>Your rules and records"]
  B --> C["3 · Follow workflow<br/>Start at stage 0 below"]
```

Already using the old kit? Keep it working and [review migration first](docs/migration.md). Do not install duplicate skill sources.

## Start here

Read down the numbered path. Use the same stage numbers in the [guided tour](docs/workflow.md#map-1).

![The connected normal build route, stages 0–6.](assets/guide/main-route.svg)

**[Follow the route, one stage at a time →](docs/workflow.md#map-1)**

## Want the detail?

[Workflow with skills](docs/complete-workflow.md) · [Optional supporting skills](docs/complete-workflow.md#optional-help) · [Detailed decision paths](docs/workflow.md#map-1)

The main path stays simple. Branches and supporting rules appear only when you need them.

[Planning a whole project in sections →](docs/project-planning.md)

## What stays yours

Your project rules, research, decisions and original planning records stay with your project. Setup keeps originals in private recovery storage and refuses conflicting installations.

The assistant should choose eligible skills; you keep control of unresolved decisions and consequential permissions. Instructions are not a security sandbox or a guarantee against mistakes.

## What’s included?

22 workflow skills plus /setup-project, their references, native Codex/Claude Code adapters, Claude reviewers, project guidance, one setup engine and the workflow maps. No hooks or forced paid APIs. Tests and private review records are not part of the download.

Updates are deliberate: a project checks the exact approved plugin. The testing candidate adds reviewed upgrades and explicit recovery—not automatic updates, removal or cleanup. No guarantee that every model follows instructions perfectly; ordinary website chats are not supported.

[Status](docs/status.md) · [Matt v1.3 adaptations](docs/matt-v1.3.md) · [Credits](docs/credits.md) · [Changelog](CHANGELOG.md)

Found a confusing route? Open an issue with the map and box name. Keep private files and credentials out.
