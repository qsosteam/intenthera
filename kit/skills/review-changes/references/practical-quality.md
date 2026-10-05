# Practical quality within the independent review

## Method and ownership

Reviewer A owns the practical quality screen as well as Standards, with separate reports. Start with trusted intent and the exact candidate/baseline. Inspect agreed tests and check configuration first for missing behaviours, self-oracles, weakened assertions, skipped cases and false-green scope; tests cannot redefine approved intent. Then trace implementation, callers and real enforcement boundaries. Relevant preexisting defects may block the integrated result without granting unrelated repair authority.

Inspect five dimensions at applicable depth; name inspected coverage and any inapplicability with reason. A short ordinary low-risk screen does not need five tables or a full threat model/load test. A requested quality/ship verdict or required risk/policy depth uses the current local [verifier](../../assess-code-quality/SKILL.md) in this same assignment, including its applicable references, promise/lens/attack records, severity and verdict rules. Do not invent a competing approval matrix. A screen alone gives no quality/ship verdict. Preserve receiving-project full-suite, specialist and qualified-human gates.

- **Correctness:** inputs, outputs, edge/error paths and truthful state changes keep the trusted promise. Trace live wiring; a passing import/build is health evidence, not proof of behaviour. Missing critical execution is a verification blocker, not a fabricated defect or reason to waive proof.
- **Readability and simplicity:** can a maintainer reconstruct the purpose, invariant, side effects and failure handling? Honest names, direct code and existing patterns matter more than function size, comment quotas or maximum DRY.
- **Architecture:** cohesive ownership, clear interfaces, compatibility and boundary placement. Distinguish a demonstrated maintenance/comprehension impact from a possible structural smell or optional preference.
- **Security:** validate external input and authorisation at the actual trust boundary; inspect applicable exposure, injection, dependencies, secrets and failure paths. The absence of documented standards never makes security inapplicable. No production attack or confidential-data exposure is authorised by this reference.
- **Performance:** cite actual cost, confirmed scale or scale-independent pathology, evidence and consequence. No fabricated timing or universal size threshold; a scale-dependent concern without confirmed scale remains qualified rather than a proven defect.

## Useful remedies, not automatic rules

For structural feedback show the concrete impact and a smaller understandable design: collapse duplicated branches, reuse an existing canonical helper, separate orchestration from domain logic, place feature logic in its owning module, expose an explicit boundary or remove an unnecessary wrapper. The main skill retains all 12 Fowler smells as qualified heuristics with documented repo overrides. Do not impose universal line counts, third-use extraction, forced abstraction or a conceptual-count reduction on a behaviour-preserving refactor. Optional taste is not a blocker. Dead-code deletion needs actual repair authority; a review recommendation grants none.

Dependency review keeps existence, lockfile integrity, compatibility, breaking changes and applicable advisories as separate verifier promises. Inspect existing alternatives, changelog/migration notes, transitive changes and applicable licence/maintenance evidence. Current version/security claims need current applicable primary evidence under authorised access. One-at-a-time upgrades and focused diffs are options, not mandatory extra PRs; installation is not verification. Do not substitute an invented API for an unverified one.

Explain findings so they stand alone: what is wrong, why it matters, exact source/check receipt and minimal remedy. Mark required fixes, optional improvements and unknown evidence separately. Resolve disagreement with requirements and evidence; preserve dissent when unresolved. Author confidence, seniority or model agreement does not clear critical proof. A positive Quality result does not erase failed Standards/Spec or delivery gates.

Do not import overall-improvement approval over safety, author-deference over critical evidence, compulsory one-business-day SLAs, forced cleanup of unrelated legacy code, all-refactors-separate policy, absent-prefix-means-required semantics or mandatory third reviewers. Keep review read-only; fixes belong to the authorised implementing invocation.

## Source and licence

Adapted selectively from Addy Osmani's [code-review-and-quality skill](https://github.com/addyosmani/agent-skills/blob/main/skills/code-review-and-quality/SKILL.md), inspected 2026-10-03 via opensrc. Exact inspected source SHA-256: `d4ec6843e78a8ab2049185d7c2742e2f1e343143c6c915eb5b4f9a3a00a44f94`; upstream commit unknown (no commit custody claimed). This local adaptation deliberately retains the local verifier and independent Spec policy instead of adopting upstream approval rules. Re-evaluate changed upstream guidance before adopting it; the source pin is provenance, not effectiveness evidence.

MIT License

Copyright (c) 2025 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
