# Performance within the current delivery owner

Read this for a requested performance assessment/optimisation, or when an approved performance requirement, slow/regressing path, or important workload/resource change affects planning, diagnosis, building or review. Ordinary work with no such effect needs no new benchmark. Stay with the current owner: planning sets expectations/checks, debugging establishes causes, implement makes authorised changes, and review-changes/verifier judge evidence under their existing rules. For an exploratory request without a known bottleneck, select the current diagnostic/review owner and establish useful scoped evidence first; no preexisting failed metric is needed to investigate. This reference adds no new stage, verdict, permission or performance tool.

## Define the promise before measuring

Reuse the approved requirement and existing check record. Identify the journey/operation, relevant latency, throughput, memory, CPU, bytes, query count or operational cost; expected data size, concurrency and device/network conditions; and the justified target or comparison. Use current project requirements, not universal bundle/API/Web Vitals numbers. A new feature can have a justified budget without an old implementation. An observed baseline is evidence, not permission to lower a requirement.

Choose the smallest safe measurement that can answer the question. Controlled tests can establish a reproducible result for their conditions; field data, when authorised and available, adds actual-user evidence, not a compulsory installation. Lab results alone do not prove production improvement. Existing approved checks can be reused. Production/load probes, instrumentation, provider calls, new dependencies, data disclosure and operational monitoring require their actual scope/authority. Traces and query/heap captures can expose private information: use authorised data, tools, recipients and retention, with relevant [security guidance](security-route.md). Browser investigation also follows [browser checks](browser-checks.md). Name unavailable required evidence rather than invent a pass.

## Establish cause and a fair comparison

Start from the symptom, not a favourite optimisation. Separate browser transfer/render/interaction, application work, database execution versus connection wait, external-service delay and memory/resource growth as relevant. Treat symptoms as leads, not confirmed causes. Trace the affected path and use a distinguishing profile/query/count/resource check before selecting a fix.

For a claimed improvement preserve exact baseline/candidate/configuration, tool and command, workload/data/concurrency, hardware/runtime/network, cache warm/cold state, repetitions/sample size and relevant raw results in the existing task record. Compare equivalent conditions and complete work; explain unavoidable differences and limits. Check repeatability and uncertainty: a small gain inside measurement noise is inconclusive, not a win. Tail latency, errors/timeouts, completed operations and resource/cost trade-offs matter where applicable; an average can conceal failures or worse slow requests. One attributable hypothesis is preferred; coupled changes can be assessed together if causality limits and integrated trade-offs remain explicit.

Static cost/contract evidence can justify preventing a confirmed scale-independent pathology without inventing timings; a scale-dependent opportunity with unknown workload remains qualified. This does not block ordinary bounded design or require profiling every loop. Actual speed-up claims still need measurement.

## Select a targeted correction

Consult applicable current stack/version source guidance before executing recipes. These are investigation branches, not automatic fixes:

- Query fan-out or unbounded processing: inspect actual query/round-trip count, cardinality and memory. Consider batching, suitable relation loading, streaming or stable bounded pagination; preserve filters, tenant permission, ordering and complete results. Finite complete exports/batches need their own bounded delivery contract, not forced pagination that drops required data.
- Index/query changes: inspect the relevant plan, statistics, selectivity and read/write/storage costs. A sequential scan or unchanged plan alone does not prove failure. Executed plan tools such as `EXPLAIN ANALYZE` execute the query, may write through statement/functions, and can impose load; use an authorised safe fixture/environment or nonexecuting inspection. Schema/index/statistics changes retain authority, compatibility and recovery gates.
- Connection wait: inspect held/leaked connections, transactions, queueing and total connection demand across processes/instances plus other consumers and reserve capacity. A larger pool or new proxy is not an automatic fix; check platform limits, measured trade-offs and operating cost.
- Caching/coalescing: establish expensive repeated work and acceptable freshness before adding complexity. Preserve permission checks and isolate every response-varying principal/tenant/input/version. A user ID alone does not handle permission changes. Define invalidation/freshness, capacity/eviction and concurrent miss/failure behaviour; inspect expiry bursts, error versus genuine absence, newly-created records, and stale-data/security consequences. Multiple intentional strategies can be valid. Request coalescing must preserve callers' permissions, cancellation and failure semantics. Use public/shared caches only for appropriately public responses; stale-while-refresh is unsuitable when stale results violate the promise.
- Frontend: attribute the actual transfer/render/interaction cost before memoising, splitting code, deferring work, virtualising lists or changing image/font priorities. Preserve accessibility, keyboard/focus, supported content and the complete user journey; prioritise the actual critical resource instead of lazy-loading it indiscriminately. Framework recipes and synthetic scores are not proof of a better experience.
- Resource growth or heavy background/AI work: inspect bounded queues, retained state, concurrency, retries and expensive calls against the real contract. Faster work cannot silently omit extraction content, grounding, validation, durable writes or other required results.

## Decide, guard and hand off

Remeasure the relevant candidate under comparable conditions and rerun affected correctness/security/accessibility/failure/recovery checks. A faster result that weakens a promise is not an acceptable optimisation. Do not retain optional complexity solely because it was written: when benefit is absent, noisy or worse, recommend rejecting or safely removing only the attributable experiment within authority, preserving other work and data. An independently justified correctness, capacity or simplicity change may remain without a claimed speed-up; record that separate reason. Reversal of installed/schema/data/external effects follows the existing compatible recovery route, not an automatic revert or reset.

Record attempted hypotheses, actual results, retained/discarded/inconclusive status and reasons in the existing report/PR/checkpoint so future work can distinguish failed ideas from changed conditions worth retesting. No compulsory new PERF ledger or commit. Select a proportionate regression guard for the protected promise: an existing deterministic bound/query/resource check, repeatable benchmark, or separately authorised field monitor. State when it runs, accountable upkeep and whether advisory or blocking; a local pass is not installed CI or a demonstrated merge/release gate. Handle noisy checks without changing critical targets merely to pass.

Independent review receives the actual requirements, before/after custody, integrated candidate, failed attempts, check/configuration changes and limits. Retain the current verifier's Cost + Scale + Evidence + consequence rules, severity/evidence buckets and verdict authority; this guide cannot fabricate findings or waive critical missing proof. A required unavailable check holds the claim/decision it protects. Installed guidance and fictional reader tests establish neither application performance nor automatic discovery or long-term effectiveness.

## Provenance

Selectively adapted from [Addy's performance skill](https://github.com/addyosmani/agent-skills/blob/main/skills/performance-optimization/SKILL.md) and performance-checklist through opensrc, inspected 2026-10-04. Exact inspected originals/hashes are retained in the dated performance-workflow-adoption record. Cached inline patterns differ from the live web packaging; upstream commit and latest parity are unverified. Recipes and thresholds require applicable current source checks at actual use. The original MIT notice follows.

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
