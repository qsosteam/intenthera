# HTML Report Format

The architectural review is rendered as a single self-contained HTML file in the OS temp directory. Use inline CSS, semantic HTML and inline SVG only. No CDN, remote script/font/image, fetch or external resource is required. Draw graph-shaped dependencies and sequences as accessible SVG and use HTML/SVG for mass diagrams or cross-sections.

## Scaffold

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Architecture review for {{repo name}}</title>
    <style>
      body { margin: 0; color: #172033; background: #fafaf9; font: 16px system-ui, sans-serif; }
      main { max-width: 76rem; margin: auto; padding: 3rem 1.5rem; }
      article { margin: 2rem 0; padding: 1.5rem; border: 1px solid #d6d3d1; border-radius: .75rem; }
      svg { max-width: 100%; height: auto; }
      .diagram { display: grid; grid-template-columns: repeat(auto-fit, minmax(18rem, 1fr)); gap: 1rem; }
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

## Header

Repo name, date, and a compact legend: solid box = module, dashed line = seam, red arrow = leakage, thick dark box = deep module. No introduction paragraph. Straight into the candidates.

## Candidate card

The diagrams carry the weight. Prose is sparse, plain, and uses the glossary terms (from the `/module-design` skill) without ceremony.

Each candidate is one `<article>`:

- **Title**: short, names the deepening (e.g. "Collapse the Order intake pipeline").
- **Badge row**: recommendation strength (`Strong` = emerald, `Worth exploring` = amber, `Speculative` = slate), plus a tag for the dependency category (`in-process`, `local-substitutable`, `ports & adapters`, `mock`).
- **Files**: monospaced list, `font-mono text-sm`.
- **Before / After diagram**: the centrepiece. Two columns, side by side. See patterns below.
- **Problem**: one sentence. What hurts.
- **Solution**: one sentence. What changes.
- **Wins**: bullets, ≤6 words each. e.g. "Tests hit one interface", "Pricing logic stops leaking", "Delete 4 shallow wrappers".
- **ADR callout** (if applicable): one line in an amber-tinted box.

No paragraphs of explanation. If the diagram needs a paragraph to be understood, redraw the diagram.

## Diagram patterns

Pick the pattern that fits the candidate. Mix them. Don't make every diagram look the same. Variety is part of the point.

### Inline SVG graph

Use a labelled SVG with a title/description, nodes and explicit arrows when the point is “X calls Y calls Z.” Draw dependency chains with rectangles and lines/paths; use dashed arrows for leaks and text labels for interfaces. Include a text description so readers can understand the relationships without visual layout. Do not output graph-description syntax that requires an absent renderer or load a renderer remotely; inline SVG itself is rendered directly by the browser.

### Hand-built boxes-and-arrows (when inline SVG's layout fights you)

Modules as `<div>`s with borders and labels. Arrows as inline SVG `<line>` or `<path>` elements positioned absolutely over a relative container. Reach for this when you want the "after" diagram to feel like one thick-bordered deep module with greyed-out internals, since a fixed graph layout would obscure the relationship.

### Cross-section (good for layered shallowness)

Stack horizontal bands (`h-12 border-l-4`) to show layers a call passes through. Before: 6 thin layers each doing nothing. After: 1 thick band labelled with the consolidated responsibility.

### Mass diagram (good for "interface as wide as implementation")

Two rectangles per module: one for interface surface area, one for implementation. Before: interface rectangle is nearly as tall as the implementation rectangle (shallow). After: interface rectangle is short, implementation rectangle is tall (deep).

### Call-graph collapse

Before: a tree of function calls rendered as nested boxes. After: the same tree collapsed into one box, with the now-internal calls shown faded inside it.

## Style guidance

- Lean editorial, not corporate-dashboard. Generous whitespace. Serif optional for headings (`font-serif` works well with stone/slate).
- Colour sparingly: one accent (emerald or indigo) plus red for leakage and amber for warnings.
- Keep diagrams ~320px tall so before/after sits comfortably side by side without scrolling.
- Use `text-xs uppercase tracking-wider` for module labels inside diagrams, so they read as schematic, not as UI.
- No scripts or external assets are required. Keep the report static, with inline CSS/SVG and normal anchor links; if explicitly commissioned local interaction is needed, implement it inline using only synthetic/authorized content.

## Top recommendation section

One larger card. Candidate name, one sentence on why, anchor link to its card. That's it.

## Tone

Plain English, concise, but the architectural nouns and verbs come straight from the `/module-design` skill. Concision is not an excuse to drift.

**Use precise architecture terms:** module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality, where those concepts are meant.

Do not blur distinct architecture concepts with casual synonyms. Preserve established domain names such as “Order service”, and actual API or boundary names; explain their relationship to a module, interface or seam rather than renaming them. Follow the receiving project's resolved vocabulary; unresolved authoritative conflicts hold dependent conclusions.

**Phrasings that fit the style:**

- "Order intake module is shallow: interface nearly matches the implementation."
- "Pricing leaks across the seam."
- "Deepen: one interface, one place to test."
- "This seam isolates the changing HTTP contract; its one adapter has a demonstrated purpose."

**Wins bullets** name the gain in glossary terms: *"locality: bugs concentrate in one module"*, *"leverage: one interface, N call sites"*, *"interface shrinks; implementation absorbs the wrappers"*. Don't write *"easier to maintain"* or *"cleaner code"*, because those terms aren't in the glossary and don't earn their place.

Use short, evidence-backed statements. Preserve material uncertainty and limitations; concise wording must not imply certainty without evidence. Prefer established receiving vocabulary and precise architecture concepts over invented synonyms.
