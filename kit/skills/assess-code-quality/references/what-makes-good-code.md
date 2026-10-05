# What Makes Good Code

*Universal quality principles, illustrative application constraints and published-source leads. Historical source labels are context, not current verification receipts for this edition.*

> **Confidence legend used throughout:** **[source-summary; recheck original]** = a dated published-source lead, not an Intenthera verification receipt (including named studies and original texts; recheck decisive originals); **[expert consensus]** = widely held by named authorities, not a measured result; **[our inference]** = reasoned from the evidence but not directly measured; 


## TL;DR (plain language)
- **Good code keeps its promises over time** — it stays correct, stays changeable, and doesn't lie about what it did. *(This is the part the evidence supports most strongly.)*
- **"Good" is contextual.** What to optimize depends on what the code is *for*. For a data-driven application, the promises that matter most are: don't show a wrong number, don't leak another company's data, and don't claim "saved" when it wasn't.
- **Because you can't read the code, those promises must be enforced by machines** — validation, database rules, and tests — not by trusting that it "looks right."
- **Several famous "rules" are folklore** ("bugs cost 100× more later," "read 10× more than written," "duplication is worse than the wrong abstraction," "functions must be tiny"). Useful sayings; not proven law.
- **TypeScript is not a safety net by itself** — it disappears when the app runs and lets bad outside data through. **[source-summary; recheck original]**
- **Judge AI code by receipts, not confidence:** what did it validate, where's the real security boundary, what bad input did it test, could it show success with nothing saved.

---

## Part 1 — Universal principles (what good code is)

**The axis is maintainability — "programming integrated over time."** **[source-summary; recheck original]** The most consensus-backed framing in the literature judges code on how well it survives change, scale, and trade-offs — not on whether it runs once. *(Winters, Manshreck & Wright, Software Engineering at Google, 2020.)* *(Caveat: this is one influential model; formal quality models such as ISO/IEC 25010 enumerate other attributes — reliability, performance, security, usability — and which dominates is context-dependent.)*

**Correctness is the promise; comprehensibility is the enabler.** **[our inference / expert consensus]** A code unit's primary obligation is to keep its promise at the real boundary (don't corrupt the result, don't leak the data); the primary *enabler* of staying correct across change is comprehensibility (low complexity, honest names, local reasoning). Operational rule (Codex): *identify the promise the code must keep, make the mechanism that protects it as simple as possible, and if the two conflict, choose validated correctness — then refactor until that mechanism is understandable.* This is a principled stance, not a measured finding.

**Make illegal states impossible or loud.** **[expert consensus]** The worst code emits plausible-but-wrong results or swallows errors silently. Returning `0` for "couldn't parse this" is bad because `0` looks valid; returning `null` / excluding / flagging "missing" is good.

**Prefer simplicity and subtraction over speculative flexibility; favor consistency.** **[expert consensus]** Direct code is easier to audit; predictable patterns lower the cost of every future change (and make AI extensions safer).

### Myth-busting — stop citing these as fact
| Folklore | What the evidence actually says |
|---|---|
| "Bugs cost 10–100× more to fix later" (Boehm) | **Not reproduced** in the largest modern study (Menzies et al. 2017, 171 projects — *within Team Software Process*); original basis traces to a single 1981 chart. Refutes *universality*, not that *some* late bugs are very costly. **[source-summary; recheck original, scoped]** |
| "Smaller functions / lower cyclomatic complexity = fewer bugs" | **Not established.** Lines-of-code matched or beat cyclomatic complexity in >⅓ of studies (Shepperd 1988). A weak *metric* — which is **not** the same as "complexity doesn't matter." **[source-summary; recheck original]** |
| "Functions must be tiny (2–4 lines)" | Robert Martin's *opinion*, credibly contested by Ousterhout (over-decomposition harms readability). **[source-summary; recheck original as a debate]** |
| "Duplication is worse than the wrong abstraction" (Metz) | Influential **[expert consensus]** (widely cited; Sandi Metz), not empirical. A good heuristic, not a law. |
| "Code is read 10× more than written" | **Attributable aphorism, not a measurement.** Provenance confirmed — Robert Martin, *Clean Code* ("ratio… well over 10 to 1") — but no study is cited. The qualitative point survives; the number is opinion. **[source-summary; recheck original — provenance]** |
| Higher coverage ⇒ fewer field defects | **Confirmed weak signal:** coverage is *not* strongly correlated with test-suite effectiveness and should not be a quality target (Inozemtseva & Holmes, ICSE 2014, Distinguished Paper). *Targeted* tests on high-risk logic are what matter. **[source-summary; recheck original]** |

### What the evidence *does* support
- **Maintainability/longevity is the consensus quality axis.** **[source-summary; recheck original]**
- **Code review is high-leverage and multi-benefit** (correctness, comprehension, consistency, knowledge-sharing — the last its most underrated value at Google). **[source-summary; recheck original]** Practical numbers: defects are caught best at ~200–400 lines per review, ~300–500 LOC/hour, with a drop-off after 60–90 minutes (SmartBear/Cisco, 2,500 reviews / 3.2M LOC). **Important caveat:** review's biggest *contribution* is code improvement + knowledge transfer — it is **not a reliable catcher of subtle defects** (Bacchelli & Bird, ICSE 2013). Don't make review (human or AI) your safety net for subtle correctness bugs. **[source-summary; recheck original]**
- **Static typing catches a real-but-modest slice of bugs** — ~15% of already-shipped public JS bugs (Gao, Bird & Barr, ICSE 2017), a deliberate under-estimate — **but does not automatically reduce real-world *field* defect rates** (Bogner & Merkel 2022, 604 projects; the bug-rate gap was *not statistically significant* — do not read it as "TS is worse"). "Detectable bugs" and "field defects" are different constructs. **[source-summary; recheck original]**

---

## Part 2 — What good code means for an illustrative data application *(a contextual application, not the universal theory)*

Consider a synthetic multi-tenant data application that may be AI-built and used by a nontechnical owner for commercially consequential financial results. For *this* context, the highest-risk promises (P0 invariants) are **tenant isolation, financial/benchmark correctness, and truthful persistence** ("saved means saved"). The dominant failure mode to fear is *silent wrongness*, not ugliness.

**Why static types don't cover this:** TypeScript is **deliberately unsound and compile-time-only** — it's stripped at runtime and silently lets untyped external data through. **[source-summary; recheck original — Troppmann/Fass/Staicu, ASE 2024.]** Concretely in an illustrative data application the gaps are `JSON.parse` (typed `any`), JSONB columns, weakly-typed RPC/edge-function responses, imported XLSX rows, and explicit `as any` casts on DB rows — *not* "all Supabase rows" (those can be generated-typed). In real projects, runtime checks are almost absent exactly at these boundaries. **[source-summary; recheck original]**

**The illustrative application quality bar — grouped, not a single ladder:**

*Product invariants (what must always be true):*
- Tenant/company data never crosses tenants; financial/benchmark math is correct or flagged; persistence is truthful (saved/copied/deleted mean what they say).

*Enforcement mechanisms (where those invariants are made true):*
- **Authorization in RLS / RPC / storage policies** (frontend checks are UX).
- **Runtime validation at external-data boundaries** — a schema (e.g. Zod) turning unknown input into a trusted domain object — *together with DB constraints, FKs, and typed adapters.* **[our inference from the unsoundness evidence + "parse, don't validate" expert consensus — the *outcome* (fewer defects) is reasoned, not measured.]**
- **Missing/invalid data → null / validation state / exclusion**, never a plausible fake number.

*Verification mechanisms (how you know):*
- **Targeted correctness tests** on dates, units, financial denominators and rollups, null/zero/blank, export totals; **RLS smoke tests** across the role matrix and cross-tenant attempts.
- **CI that actually typechecks and lints the whole `.ts/.tsx` app** and runs the tests.
- **Loud failure:** handle every Supabase `{ error }`; success UI only after confirmed success.

*Maintainability practices (so it stays true):*
- Cohesive modules, honest names, local reasoning, consistency; tiny-functions / max-DRY / max-abstraction are context heuristics, not goals.


**What can move faster:** low-risk UI work — *provided it doesn't touch persistence, permissions, irreversible actions, accessibility, or large-data rendering*. Speed at the UI; conservatism at data/security/math boundaries.

---

## Part 3 — How to judge AI-written code

AI code's danger is that it's **plausible**: right names, right libraries, visible style copied, real invariant missed — and the security evidence is now firm enough to take seriously. **[source-summary; recheck original]** Across MITRE's top-25 weakness scenarios, ~**40%** of GitHub Copilot's generated programs were vulnerable (Pearce et al., IEEE S&P 2022); and code-generating LLMs hallucinate ~**20%** of suggested package dependencies (≈5% commercial models, ≈22% open models), with the same fake names recurring predictably — the basis of "slopsquatting" supply-chain attacks (Spracklen et al., USENIX Security 2025). Typing also **relocates** AI risk rather than removing it (failures shift toward build/toolchain/config — Tang et al., MSR 2026, single/medium-confidence). Bottom line: **AI output is actively risky by default**, so the red flags below aren't paranoia — they're the expected failure surface.

**Red flags to look for** *(illustrative plausible probes)*: plausible-but-wrong API use (treating Supabase writes as if they throw); silent error-swallowing; boundary confusion (a hidden button ≠ authorization); read/write conflation; falsy-value bugs (`if (value)` drops `0`/`""`); types that lie (`as any`); over-abstraction or *dead* abstractions (extracted-but-unused hooks); hallucinated/stale APIs or package names; security theatre (overlay "redaction," permissive CORS, hardcoded fallbacks); inconsistent patterns across save paths.

**Guardrails** *(process heuristics — their effectiveness should itself be measured by findings vs. false-positives)*:
1. **Make the machine the reviewer** — CI typecheck + lint over the whole app + targeted tests.
2. **Validate at boundaries; test the money and the auth** specifically.
3. **Ban silent failure and unreviewed `as any`** at data/API boundaries.
4. **Verify against reality** — run it; a model reading its own diff shares its own blind spots.
5. **Adversarial second opinion** — a *different* model trying to refute the code (an independent commissioned review) — useful, but a *supplement*: review (human or AI) is weak at subtle defects (Bacchelli & Bird), so it never replaces validation + tests as the safety net.
6. **Demand receipts:** *What invariant does this enforce? Where's the real security boundary? What bad input did you test? What errors are handled? Could it show success with nothing saved? Could a viewer or another tenant do this anyway? What did you not test?*

> **Good AI code comes with receipts. Dangerous AI code comes with confidence.** *(Codex)*

---

## A fuller picture of good code
A complete answer goes beyond correctness and validation. Include these applicable dimensions:
1. **Data modeling / schema design** — constraints, normalization vs JSONB, FKs/indexes, generated types, DB-level invariants (often more decisive than code style).
2. **Error-handling *architecture* & transactionality** — idempotency, retries, compensation, partial save/copy/delete recovery — not just "check the error."
3. **Observability / operability** — logs, audit trails, metrics, alerting; can you tell when it's broken in production?
4. **Security beyond authorization** — injection, XSS, SSRF, secrets, service-role boundaries, file-upload and dependency/supply-chain risk.
5. **Testing *strategy*** — property-based, fuzzing imported data, mutation testing, integration/RLS tests, independently derived golden datasets — beyond "test the math."
6. **API / interface design** — stable contracts, narrow RPCs, domain adapters at boundaries.
7. **Performance / scale** — query plans, N+1s, indexes, large PDF/table workflows, bundle size.
8. **Concurrency / races** — autosave, multi-tab edits, stale writes, sequence generation.
9. **Accessibility** — product correctness for keyboard/screen-reader users, not polish.
10. **Reproducibility / process** — migrations, rollbacks, seed data, deploy checks, ownership.

---

## The practical checklist
1. **Validate external data at the boundary** (schema on JSON/JSONB/RPC/imports/`as any`) — turn unknown input into trusted objects.
2. **Authorization lives in RLS/RPC/storage policies**, with role-matrix smoke tests.
3. **Tests on the math** — dates, units, denominators, rollups, null/zero/blank, totals.
4. **No silent failure** — handle every `{ error }`; "saved/deleted" must be earned.
5. **CI must typecheck + lint the whole TS app** and run tests (not just `vite build`).
6. **Missing/invalid data → null / validation / exclusion**, never a fake number.
7. **Prefer simple, direct, consistent code;** tiny-functions/DRY/abstraction are heuristics.
8. **High-risk changes (security/data/math) get adversarial review + receipts;** UI polish opportunistic — unless it touches persistence, permissions, irreversible actions, a11y, or large-data rendering.

## Published-source leads and honest limits
*Foundational source leads:* Winters et al. *SE at Google* (2020); Menzies et al. 2017 (arXiv 1609.04886); Shepperd 1988; Ousterhout *aposd-vs-clean-code*; Gao/Bird/Barr ICSE 2017; Bogner & Merkel 2022 (arXiv 2203.11115); Troppmann/Fass/Staicu ASE 2024; Tang et al. MSR 2026.
*Published-source leads:* Pearce et al. *Asleep at the Keyboard?* IEEE S&P 2022 (arXiv 2108.09293); Spracklen et al. *We Have a Package for You!* USENIX Security 2025; Inozemtseva & Holmes ICSE 2014; Bacchelli & Bird ICSE 2013; SmartBear/Cisco code-review study (2009); *Clean Code* (2008) for the "10×" provenance. See [published-source methods and limits](verification-report.md); private audit histories are not part of this edition.
**Still genuinely uncertain:** no direct *outcome* study shows that *adding* boundary validation reduces field defects (it rests on the unsoundness evidence + "parse, don't validate" consensus, not a measured before/after); whether "no defect-cost-escalation" holds outside heavyweight TSP process; the TypeScript field-defect studies are observational (association, not causation); the AI-risk-relocation study is single and recent. Consequential dated claims must be rechecked against originals before being used to make a current decision.
