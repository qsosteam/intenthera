---
name: assess-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
disable-model-invocation: true
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

# Assess Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

This command is _informed_ by the project's domain model and built on a shared design vocabulary:

- Separately load eligible /module-design through the active native adapter for architecture definitions and its principles: deletion test, interface test surface and earned seams. Preserve established receiving terminology; a useful seam is justified by actual benefit, not adapter count.
- Use [vocabulary resolution](../domain-modeling/vocabulary.md) for the applicable authoritative domain glossary, including legacy/custom sources. Relevant ADRs record decisions not to re-litigate without new evidence.

## Process

### 1. Explore

**Scope before you scan: YAGNI.** Deepening a module pays off by making future changes to it easier, so put extra weight on the parts of the codebase that have recently changed. Decide *where* to look before you look:

- If the user named a direction (a module, a subsystem, a pain point), take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline`) to find the codebase's hot spots, the files and areas that keep coming up, and let those paths pull your attention first. If the changes are scattered with no clear hot spot, widen the net.

Read the selected authoritative domain glossary and relevant ADRs first; resolve material source conflicts before dependent terminology claims.

Then spawn a sub-agent to walk the codebase. Don't follow rigid heuristics; explore organically and note where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the **deletion test** to anything you suspect is shallow: would deleting it concentrate complexity, or just move it? A "yes, concentrates" is the signal you want.

### 2. Present candidates as an HTML report

Write a self-contained HTML file to the OS temp directory so nothing lands in the repo. Resolve the temp dir from `$TMPDIR`, falling back to `/tmp` (or `%TEMP%` on Windows), and write to `<tmpdir>/architecture-review-<timestamp>.html` so each run gets a fresh file. Open it for the user (`xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows) and tell them the absolute path.

The report uses inline CSS and hand-crafted accessible SVG/HTML diagrams. Keep it offline and self-contained: no CDN scripts, remote fonts, application data fetches or external assets. Use graph-shaped SVG for call graphs, dependencies and sequences, and HTML/SVG layouts for mass diagrams, cross-sections or collapse views. Each candidate gets a **before/after visualisation**. Be visual.

For each candidate, render a card with:

- **Files**: which files/modules are involved
- **Problem**: why the current architecture is causing friction
- **Solution**: plain English description of what would change
- **Benefits**: explained in terms of locality and leverage, and how tests would improve
- **Before / After diagram**: side-by-side, custom-drawn, illustrating the shallowness and the deepening
- **Recommendation strength**: one of `Strong`, `Worth exploring`, `Speculative`, rendered as a badge

End the report with a **Top recommendation** section: which candidate you'd tackle first and why.

**Use the selected glossary for domain names and /module-design for architecture definitions.** Prefer a meaningful domain description such as “Order intake module” over an opaque class name, while preserving “Order service” if that is the established domain or deployment term. Clarify the distinction rather than ban it.

**ADR conflicts**: if a candidate contradicts an existing ADR, only surface it when the friction is real enough to warrant revisiting the ADR. Mark it clearly in the card (e.g. a warning callout: _"contradicts ADR-0007, but worth reopening because…"_). Don't list every theoretical refactor an ADR forbids.

See [HTML-REPORT.md](HTML-REPORT.md) for the full HTML scaffold, diagram patterns, and styling guidance.

Do NOT propose interfaces yet. After the file is written, ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, load the installed skill instructions through the active native adapter for "clarify-requirements" to walk the decision tree with them: constraints, dependencies, the shape of the deepened module, what sits behind the seam, what tests survive.

Side effects happen inline as decisions crystallize; load the installed skill instructions through the active native adapter for "domain-modeling" to keep the domain model current as you go:

- **Resolving a new or fuzzy domain term?** Record it in the selected authoritative glossary through eligible /domain-modeling within current write authority. With no established source, create GLOSSARY.md lazily; preserve legacy/custom paths and history. Otherwise hand back proposed wording.
- **User rejects the candidate with a load-bearing reason?** Offer an ADR, framed as: _"Want me to record this as an ADR so future architecture reviews don't re-suggest it?"_ Only offer when the reason would actually be needed by a future explorer to avoid re-suggesting the same thing; skip ephemeral reasons ("not worth it right now") and self-evident ones.
- **Want to explore alternative interfaces for the deepened module?** load the installed skill instructions through the active native adapter for "module-design" and use its design-it-twice parallel sub-agent pattern.
