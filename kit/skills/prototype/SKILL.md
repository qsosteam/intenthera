---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

## Pick a branch

Identify which question is being answered, using the user's prompt, the surrounding code, or by asking if the user is around:

- **"Does this logic / state model feel right?"** → [LOGIC.md](LOGIC.md). Build a single shareable HTML file (free-play buttons plus tabbed guided walkthroughs) that pushes the state machine through cases that are hard to reason about on paper, and that a non-developer can drive.
- **"What should this look like?"** → [UI.md](UI.md). Generate several radically different UI variations on a single route, switchable via a URL search param and a floating bottom bar.

The two branches produce very different artifacts, so getting this wrong wastes the whole prototype. If the question is genuinely ambiguous and the user isn't reachable, default to whichever branch better matches the surrounding code (a backend module → logic; a page or component → UI) and state the assumption at the top of the prototype.

## Rules that apply to both

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious, but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure.
2. **Trivial to run.** A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc. A logic demo is a single HTML file the user double-clicks. Either way, no thinking required to start it.
3. **No persistence by default.** State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on. If the question explicitly involves a database, hit a scratch DB or a local file with a clear "PROTOTYPE, wipe me" name.
4. **Skip production polish, keep safe learning.** Use the minimum checks and failure handling needed to answer the question reliably and protect data, privacy and external effects. An effectful or uncertain experiment may need targeted tests; “throwaway” is not a safety exemption. Avoid speculative abstractions and a full product build.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed.
6. **Capture learning, hand over deliberately.** Preserve the question, exercised cases, result, limitations and prototype original in the approved durable private record, with a context pointer. Promotion to real code returns to an authorized /implement build with its checks/review; a promising demo is not production proof. A throwaway branch/commit or tracker update is optional only with actual Git/tracker authority. Do not delete originals or automatically fold code into production.

Keep prototypes inside the approved isolated development boundary and use synthetic or authorized nonproduction data. Preserve existing project files and conventions. A scratch database still needs actual setup/data/cleanup authority; naming it “wipe me” grants none. Verify incomplete behavior stays inactive across routes, APIs, workers and data effects; hiding a switcher is not proof of isolation. If safe isolation or essential checks are unavailable, hold the affected execution and explain the prerequisite.
