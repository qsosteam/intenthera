# Release and launch within the existing delivery owner

Read for commissioned release/activation planning or execution and changes affecting release readiness, rollout, recovery or operational handoff. Reuse receiving release policy, targets and actual tooling. An approved build, review, merge or flag mechanism does not grant deployment/activation, public exposure, paid services or announcements.

## Bind readiness to a real target

Identify exact candidate and checked artifact, resolved inputs/configuration, environment, release scope, operator, authority and affected consumers/data. Select readiness criteria by the promised behavior and risk: meaningful critical user/API/job journeys, compatibility and data integrity, security/privacy, applicable performance/accessibility, required user/operational docs and support/recovery. Reuse current criteria and evidence through [CI/CD](ci-cd.md), [security](security-route.md), [performance](performance.md), [observability](observability.md), [migration](migration.md) and [documentation](documentation.md) when applicable. Do not force every check/tool onto every project, invent thresholds, or treat health-200/green build as proof of the whole promise.

Required checks/independent or qualified-human reviews retain their named gates. Stale, missing or failed required evidence holds that release; it does not freeze unrelated safely isolated work. A low-risk docs change need not become a product launch, and a clean log or zero TODO count does not replace functional evidence.

## Roll out and observe

Choose staging, preview, canary, cohort, flags or direct release by receiving policy, permitted environment and realistic ability to detect and recover from failure. No universal percentage, observation window or every-feature flag. Define rollout/hold/failure conditions, relevant sample/workload/window, current signals, accountable decision maker and operational capacity. Measure against approved targets and adequate coverage, not arbitrary error-budget fractions. Sparse traffic may require other approved evidence before widening exposure.

Separate deployment from activation and check the boundary across UI, APIs, background jobs, schedules and data effects. A hidden UI or disabled flag may not isolate effects. Flags need ownership, tested on/off behavior, compatibility and a revisit/removal condition; temporary cleanup is not automatic retirement permission. Coordinate overlapping releases and effectful cancellation/retry; do not interrupt an in-progress migration merely to save time.

## Recovery and handoff

Before effectful release steps, identify failure triggers, operator, safe recovery or forward-repair plan and required evidence covering persistent data/schema, in-flight jobs, new writes and external effects. Verify required backups/restoration at the receiving gate. Reverting code, a Git tag or toggling a flag cannot necessarily undo data writes or payments. Do not run generic rollback commands or discard newer data without exact scope, authority and preservation. If a failure occurs, preserve approved redacted evidence, contain only within current authority and reconcile state before further action.

After authorized deployment/activation, verify actual critical paths and relevant signals/data/background effects for the agreed conditions; not merely process start or health endpoint. Keep monitoring access, alerts, production probes, costs, announcements and customer communications within their actual scope. Record result, residual risks, support/runbook and accountable operator in the existing handoff. A release can be deployed but not activated, observed but not owner accepted, or held despite successful local tests.

## Sources and limits

Selectively adapted from Addy Osmani's Shipping and Launch skill, inspected via opensrc on 4 October 2026. Exact source/licence/adoption record is preserved; cached latest parity is unknown. This text configures no flags, deployment, monitoring, automated rollback or automatic skill discovery.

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
