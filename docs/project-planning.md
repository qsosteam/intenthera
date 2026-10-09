# Plan a project, one section at a time

[← Workflow](workflow.md#map-3)

For a new idea or a rethink of an existing project—not every small change.

```mermaid
flowchart TD
  A["1 · Understand the project<br/>Ask about a new idea; inspect an existing project"] --> B["2 · Confirm the important points with you"]
  B --> C["3 · /co-plan the planning sections<br/>Check coverage, order and gaps"]
  C --> D["4 · You approve the section list"]
  D --> E["5 · Plan one section<br/>Usually three ready questions at a time"]
  E --> F["6 · Check for gaps<br/>Create a full-wording master; confirm completion"]
  F --> G{"More sections?"}
  G -->|"Yes"| E
  G -->|"No"| H["Check the whole plan<br/>Make the handover below"]
```

You do not need to choose the skills. /delivery-workflow selects this route for whole-project planning. An existing agreed programme resumes where it stopped.

The number of sections fits your project. /co-plan checks the **planning process** first; agreeing its section list does not mean the sections are finished.

Questions come in threes when all three can usefully be answered now. If one answer is needed first, or only one or two useful questions remain, we ask fewer and explain why. Partial answers remain partial; unclear “yes” replies are not guessed.

Each completed section gets one master with its original questions, answers and final decisions copied word for word. We check both missing copies and missing planning, then ask you to confirm. Required unanswered questions or missing evidence keep it incomplete.

Changed answers stay on record. We reopen affected sections—including dependent ones—without repeating everything. Your records remain in your project; this public repository does not collect them.

## After the last section

1. **Check everything fits.** Look for contradictions, missing decisions and requirements shared between sections. Resolve required gaps; essential research happens before the decision that needs it.
2. **Make the handover from the originals.** Reuse the section masters and agreed records. Show what is agreed, how it connects, outstanding concerns and the next step. If your project requires a complete combined master, copy the relevant original questions, answers and final decisions word for word—not just links or summaries. Check for missing copies and missing context; keep private material private.
3. **Explain it and confirm.** Give you a clear summary in chat and obtain any outstanding approval. Reuse unchanged approvals; don't repeat settled interviews. A gap can hold the affected part without stopping independently authorised work.
4. **Prepare the build when you commission it.** Reuse suitable specifications and tasks. Where needed, /write-spec describes the behavior and checks, then /plan-tickets divides it into verifiable work with real dependencies. Show the order, parallel work and blockers; check every requirement has somewhere to be built and tested. You review the breakdown before building.

Planning sections need not become separate components or tickets. Missing technical decisions remain visible, not guessed. Build-ready work goes to /implement only with build permission; planning approval does not also authorise publishing, installation or release.

[Agent instructions →](../kit/skills/delivery-workflow/references/project-planning.md#6-finish-the-whole-plan-and-hand-over)

Section planning was introduced in v0.2.2-dev; the whole-plan handover extends the **0.3.0-dev candidate, still under testing**. Downloading it does not update an installed plugin or an existing project's binding; follow [reviewed migration](migration.md) before adopting it there. Source checks and review do not prove automatic host discovery or universal planning completeness.
