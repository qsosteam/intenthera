# Stage 1 — Scope and check classification

Use the current accepted scope and exact baseline from a valid audit or current build/review package. Discover context without expanding transformation authority.

## Inventory and impact boundary

For every scoped unit record source identity, responsibility, callers/callees, exports, routes/registrations, contract strings and dynamic/non-source edges. Include reflection, dependency injection, configuration dispatch, generated inputs, framework registration and package entrypoints where applicable. Outside callers can enter verification context only within authorised access. Unresolved runtime edges require abstention from behaviour-bearing transformations.

Group connected callers/callees into verification components. Verify an actual entrypoint as well as affected units. Use dependency order when acyclic; treat strongly connected/cyclic units as components with integration checks instead of inventing a topological ordering.

Record binary, vendored, generated and run-output files without transforming them by default. Generator changes require their own approved scope. Freeze oracle tests/configuration during production cleanup; separate test cleanup requires retained-detection evidence.

## Classification

- A: existing stable checks exercise observable accepted behaviour through the real production path; Stage 2 validates their relevance and mutation sensitivity.
- B: accepted deterministic behaviour can be safely characterized with representative/edge inputs, pinned environmental assumptions and a relevant mutation check.
- C: abstain from behaviour-bearing transformations. Examples include unseamed nondeterminism/external services, unbounded runtime edges, or inadequate independent evidence for security, privacy, secrets, destructive persistence, migrations, concurrency, money/math or untrusted parsing.

High-harm units default to C until specialized checks cover applicable failure/abuse cases. Sensitive UI, storage/network, logs, APIs, asynchronous/concurrent and bundle-critical units require relevant nonfunctional criteria and measuring evidence, or abstain from affected changes. Identify actual applicable constraints; do not require unrelated measurements.

A C unit may receive Tier 0a only with the catalog's valid formatting admission and safe authorised execution. Failed formatting admission demotes to a behaviour-bearing tier only if its gates can be met; otherwise hold/abstain.

Types, lint, builds, coverage percentages, import-only/mock-only tests and implementation snapshots do not prove real behavioural promises. Inventory completeness means every scoped unit is classified or explicitly abstained, not a whole-repository graph or universal test coverage.

Collaborators validate relevant boundaries independently when the scope/risk requires them; use the local run protocol and actual identities. Final independent nonauthor review remains separate. Completion: a classified scoped worklist with boundary/check evidence and reasons for every abstention.
