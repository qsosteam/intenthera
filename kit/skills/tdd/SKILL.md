---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
---

Before using this workflow, follow [installed host startup](../../project/START_HERE.md) and its native adapter. Read complete selected instructions and applicable references; preserve explicit-only invocation and the receiving project’s current authority.

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, use [vocabulary resolution](../domain-modeling/vocabulary.md) and read the applicable authoritative glossary (including legacy/custom paths) so tests match domain language. Respect relevant ADRs; an ambiguous glossary does not authorize terminology rewrites.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test only at pre-agreed seams.** Before writing tests, identify the seams under test and their current user approval. An existing approved plan or recorded user decision already confirming those seams is sufficient; do not ask for the same approval again. Confirm new or materially changed seams with the user before testing them. You can't test everything, so agreeing the seams up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

Ask: "What's the public interface, and which seams should we test?"

When the shape of that interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), load the installed skill instructions through the active native adapter for "module-design" for the vocabulary. It is the shared source of the module, interface, depth, seam, adapter, leverage and locality terms, and it is a reference to consult, not a session to run.

## Reproducing a bug

At the agreed seam, write a regression test for the reported behavior before changing the implementation. Derive its expected result from the approved requirement or an independent reference, not the proposed fix or the implementation's output; resolve conflicting expectations before treating a failure as a defect.

Run the focused test against the current code and inspect why it failed. Count it as a reproduction only when the observed failure demonstrates the reported behavior. An unrelated setup, import, dependency or environment error is not reproduction. For new behavior, a missing approved interface can be the expected red result; distinguish that from reproducing an existing bug.

If the test already passes, investigate whether the report, inputs, exercised path, version or environment differs. Keep a useful regression check without claiming that it reproduced the bug, and do not deliberately break code to create a red result. If safe reproduction is unavailable or intermittent, keep the unsafe step diagnostic or unresolved and record the limitation and clearing evidence through the current diagnostic/verification route before claiming the bug is fixed. Use only authorized test data and environments; follow the receiving project's backup/recovery rules before destructive setup or cleanup.

For a difficult or risky bug, a separately commissioned native agent may draft the reproduction from the approved requirements and report without the proposed fix. Give it the relevant seam, inputs and environment context; follow the project's current coordination and data rules. Test-file writes require authorized scoped, serialized ownership; without that, keep the assignment read-only or use the ordinary TDD route. No clone or worktree is implied. The implementing agent must still check the expected result, inspect the actual failure and rerun after the fix. Separate authorship may expose shared blind spots; it does not guarantee an independent oracle or replace existing review/verification gates. If delegation is unavailable or adds no value, use the ordinary TDD route.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `review-changes` skill), not the red → green implementation cycle.
