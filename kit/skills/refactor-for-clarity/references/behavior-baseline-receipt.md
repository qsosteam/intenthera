# Stage 2 — Behaviour-check receipt

For behaviour-bearing Tier 0b/1/2 candidates, capture accepted behaviour from current authoritative requirements, source/callers and validated check evidence. Source describes current behaviour, not necessarily correct intent; conflicts require the delivery owner's resolution. Tier 0a uses the catalog's admission receipt instead and skips behavioural mutation/characterization gates.

## Per candidate

Record in the existing task evidence:

- Unit/purpose, exact source identity and fresh source receipts.
- Accepted input/output contract, effects and order, invariants, failure modes, public contracts and real caller/dynamic boundary.
- Relevant nonfunctional criteria for sensitive units and the measuring check for each applicable criterion. Explain actual inapplicability, not an automatic check quota.
- Starting acceptance source and evidence: current valid audit or build/review package, not a green label.
- A/B classification and actual check command, configuration, inputs/environment, exercised production path and independently derived assertions.
- Targeted mutation, observed failure and exact safe restoration; this demonstrates detection of that mutation only.
- Repeatability controls (seed/timezone/locale/order/tolerances and justified repeated runs), sandbox boundaries and redaction.
- Counterexamples/edge cases exercised and remaining unchecked domains.
- Lifecycle/authority for generated scaffolding or durable test-suite additions.

A build/import/lint pass, empty assertion, mock-only test, unwired helper or snapshot of unaccepted output cannot establish the behaviour promise. Inspect expected-result changes, skipped assertions and exact-input special cases against trusted intent; legitimate authorised check replacements require fresh meaningful evidence.

Class B captures representative and edge outputs only from accepted behaviour. A characterization snapshot records observed behaviour, not proof of correctness; uncertain or latent-bug behaviour holds affected cleanup rather than becoming a golden truth. Generated scaffolding remains in approved scratch/evidence space unless a durable test is separately authorised.

## Admission and limits

A stable, relevant behaviour check and locus-targeted mutation evidence are required for Tier 0b/1/2. If unavailable or insufficient for a risky promise, restrict or abstain. Finite test success and one red mutation do not establish universal equivalence.

Collaborators may independently validate baseline evidence under the local run protocol; use actual role/agent identities, not assumed providers. Resolve contradictions against authoritative requirements and fresh evidence. Unresolved behaviour/security/custody disagreement holds the affected candidate; final acceptance still needs nonauthor reviewers. A valid Tier 0a receipt replaces this stage, never a missing Tier 0b/1/2 oracle.
