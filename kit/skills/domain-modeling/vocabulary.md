# Find the authoritative vocabulary

Read before relying on or changing domain terms. This plain reference can inform another skill without invoking active /domain-modeling.

1. Follow the receiving project's established authoritative domain route, including a custom filename or approved context map. It takes precedence over a generic naming convention.
2. Otherwise inspect `GLOSSARY-MAP.md` or legacy `CONTEXT-MAP.md`, when present, and follow its links to the applicable context. Resolve an unclear domain before using its terms.
3. With no map, use the existing authoritative `GLOSSARY.md` or legacy `CONTEXT.md`. If both names/maps are plausible and no current authority selects one, surface their differences and hold dependent terminology writes or claims needing that choice. Do not silently choose the newer name, combine conflicting definitions or create a competing file.
4. Only when there is no established source, create `GLOSSARY.md` lazily when an authorized resolved term needs recording; use `GLOSSARY-MAP.md` if multiple contexts actually require it. Creation still needs current write authority.

Preserve established legacy/custom paths and history. This update does not rename or migrate receiving files. A glossary records domain definitions, not an implementation plan or scratchpad. Use the selected source in downstream tests, tickets and design briefs; unresolved conflicts remain explicit. Creating/choosing a glossary is not automatic acceptance of new terminology or authority to alter code.
