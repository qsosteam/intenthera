---
name: domain-modeling
description: "Build and sharpen a project's domain model. Use when discussing terminology, editing a domain glossary (GLOSSARY.md, legacy CONTEXT.md or an established custom source), or recording an ADR."
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

# Domain Modeling

Actively build and sharpen the project's domain model as you design: challenge terms, discuss concrete edge cases and record resolved definitions and decisions within current write authority. Merely consuming the glossary is not this active workflow; other owners can read the plain [vocabulary resolver](vocabulary.md) without invoking domain-model mutation.

## File structure

Read [vocabulary resolution](vocabulary.md) first. It preserves authoritative custom and legacy sources and holds conflicting selections; the following are new-project examples, not a migration instruction. Most repos have a single context:

```
/
├── GLOSSARY.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

An authoritative context map points to where each context's definitions live. New projects may use `GLOSSARY-MAP.md`; legacy `CONTEXT-MAP.md` remains supported:

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── GLOSSARY.md
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── GLOSSARY.md
│       └── docs/adr/
```

Create files lazily within authority: only when there is something resolved to record. With no established source, create `GLOSSARY.md` for the first resolved term. Preserve an existing `CONTEXT.md` or custom source instead. Create an ADR directory only when an authorized ADR is needed.

## During the session

### Challenge against the glossary

When a term conflicts with the selected glossary, explain the conflict. "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?" Resolve material ambiguity rather than overwrite an earlier definition automatically.

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account': do you mean the Customer or the User? Those are different things."

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"

### Record resolved terms

Record the resolved term promptly in the selected authoritative glossary within write authority, preserving existing decisions/history and other writers. Use [the glossary format](CONTEXT-FORMAT.md); its legacy filename is a compatibility asset, not a receiving-file naming requirement. If writes are not authorized, hand back the proposed wording without claiming it recorded.

The glossary holds domain definitions, not implementation details, specifications or a scratchpad. Keep implementation decisions in their actual approved records.

### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the ADR. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md).
