# CI/CD within the existing delivery owner

Read for commissioned pipeline/check/deployment work, a change affecting automated verification or release integrity, or a CI failure. Reuse receiving-project check policy, actual stack/configuration and current platform documentation. This adds operational questions to the existing requirement/check mapping, not a new compulsory stage, universal toolchain or permission to publish. Ordinary changes with adequate unchanged automation need no pipeline redesign.

## 1. Identify the decision and actual enforcement

Distinguish checks that prepare a candidate (CI), delivery of deployable artifacts, deployment, activation/release and owner acceptance. Record what each required applicable check protects, when it runs, the exact source/configuration/input/environment and accountable owner. Reuse existing requirement IDs and executable commands. Select lint/types/build/unit/integration/browser/security/compatibility checks by applicable requirements and risk; no fixed list or timing target fits every project. Independent semantic/security/human reviews retain their own gates.

Inspect workflow events, tested ref/commit, dependencies, filters and the aggregation/status seen at the protected boundary. A configured job or green command is not proof of enforced merge/release protection. Verify the actual branch/ruleset/environment policy, required unique check contexts and authorized bypasses under permitted read access. When used, account for merge-queue candidate/events, stale base/spec/config, renamed jobs, skipped/neutral/cancelled/missing jobs, nonzero exits swallowed by shell/continue-on-error and false-green aggregates. For exclusions/path filters, show that the full affected runtime/build/shared contracts are still checked; docs-only is not inherently harmless when instructions or generation affect execution. Missing required coverage withholds the dependent claim, rather than assuming every skipped job passed. Use safe negative-path evidence at an approved boundary to demonstrate blocking; do not open/merge a real failing PR merely to test it without authority. Source inspection can support a limited conclusion where execution is unavailable.

## 2. Separate untrusted verification from privileged effects

When claiming that a changed rule actually blocks at an approved test boundary, exercise a compliant case, a meaningful intentional violation and the restored compliant case, where safe and authorized. Bind each result to the exact configuration/candidate and observed exit or boundary decision. Use a disposable or otherwise approved seam; do not mutate a real protected branch or deploy a bad candidate to obtain proof. Without that exercise, label enforcement as inspected or unverified rather than demonstrated. This guide installs no hooks.

Treat PR code, titles/branches, dependencies/scripts, reusable actions, artifacts and caches as untrusted until their provenance and approved boundary are established. Never interpolate untrusted context into shell source; use safe argument/environment handling and validation without eval. Do not execute untrusted checked-out code in a privileged event/job with repository write or deployment secrets; review privileged followup workflows and artifact consumption as well as the first job. Untrusted jobs must not seed caches/artifacts later trusted by privileged jobs without validated isolation/provenance. Self-hosted runners need appropriate isolation, cleanup and control of persistent credentials/state; ordinary PR permission restrictions alone do not establish that isolation.

Use least-privilege job permissions, approved immutable verified dependency/action identities, lockfile-compatible runtime/install policy and inspected necessary install/build scripts. A pinned SHA or advisory audit alone does not prove benign behavior. Test jobs use isolated approved nonproduction data/services and credentials. A deliberately public disposable test credential is not automatically a production secret; avoid disguising real credentials as fixtures. Privileged deployment access, when commissioned, is restricted to its job, target and approved trust boundary, preferably short-lived supported credentials with bounded issuer/subject/audience. The CI workflow may contain separately privileged deployment jobs; blanket 'CI never has production credentials' is not an adequate boundary. Keep logs, reports, screenshots, artifacts and retention/access within approved privacy policy; secret masking is not guaranteed disclosure prevention. Read existing security guidance for affected controls; do not launch specialist scans or mutate credentials/protections from this guide.

## 3. Promote the checked candidate safely

Where release work is commissioned, bind tests/review/approvals to the exact source and built artifact digest, resolved inputs/build configuration and target environment. Prefer promotion of that checked immutable artifact; if rebuilding is required, establish equivalence or rerun affected gates rather than assuming the same commit yields the same output. Validate provenance before a privileged consumer downloads or executes an artifact. Protect credentials and approved contents of previews; a PR does not itself authorize public exposure or paid hosting.

Define appropriate staging/preview/canary/flag or other rollout controls for the project's risk, authority and available environments—not every PR needs a preview, fixed percentage, manual staging step or fixed monitoring window. Deployment and activation permissions remain separate, even with a feature flag. Verify that incomplete behavior stays inactive across UI, API, jobs and data effects until permitted. Serialize or safely coordinate overlapping releases and shared state. Canceling obsolete test runs may be useful; canceling deployment mid-migration can leave partial effects, so define interruption/reconciliation before enabling automatic cancellation.

Recovery covers persistent data, schema/API compatibility, in-flight jobs and irreversible external effects, not only the previous code image. Verify required scoped backups/restoration or approved forward repair before destructive steps. A flag toggle or old artifact cannot undo data writes. Define target, accountable operator, failure triggers, safe recovery evidence and observation conditions using existing observability/performance guidance where relevant. No automatic rollback, rerun, deployment or production probe is authorized here. Unavailable required release/recovery evidence holds that release; unrelated safely isolated work may continue.

## 4. Feed failures back without weakening checks

Preserve the relevant redacted run/job/event, exact candidate/ref and environment, actual failure/exit, attempted fixes and evidence in the existing task record. Route diagnosis through local debugging; authorized corrections remain with implement. A rerun is not causal proof. Distinguish deterministic code failure, legitimate test expectation issue, flaky timing/isolation, runner/tool/network outage and missing permissions. Stateful replay, new instrumentation and external effects need their actual authority. Do not automatically fix lint, commit, push, skip tests or weaken thresholds to obtain green. Authorized equivalent replacements or requirement redesign retain independent check-integrity review and fresh proof.

Bound retries by the platform/operation's safe contract and resource cost, especially for effectful jobs; don't repeat indefinitely or hide failed attempts. Temporary quarantine/exceptions require existing narrow authority, compensating checks, accountable upkeep and expiry/revisit; they cannot clear missing critical proof. A warning/advisory is not a required-check pass. Automatic updates, auto-merge, secrets rotation and repair/revert bots need their own scopes and review boundaries.

## 5. Keep the feedback loop useful

Prefer useful fast checks early and parallel independent work when prerequisites allow. Optimize measured bottlenecks, not an arbitrary ten-minute target. Validate cache key/source/environment compatibility and trust boundaries, cold-cache correctness, matrix/shard coverage and full affected dependencies before relying on changed-only checks. Moving slow checks to a schedule cannot protect a merge/release that occurs first; preserve the gate timing promised by the receiving policy. Budget runner minutes, storage/retention, third-party effects and upkeep; larger/self-hosted runners or paid services need actual authority. Name who handles failures, maintains checks/dependencies/credentials and revisits exceptions; a generic 'build cop' label is not ownership evidence.

## Handoff and limits

Supply current identities, scoped configuration/delta, required-versus-advisory checks, exercised successes/failures, demonstrated enforcement boundary and unknowns through the existing report. Changed configuration, candidate, base, dependency/environment or required checks invalidates affected evidence. Keep planning, configured automation, exercised checks, demonstrated blocking, reviewed, committed, installed, deployed, activated and accepted states separate. This personal instruction guide installs no pipeline/protection and proves neither automatic selection nor real-world CI security/effectiveness.

## Sources

Selectively adapted from Addy Osmani's CI/CD and Automation skill, inspected via opensrc on 4 October 2026. Exact source and licence snapshots are preserved in the dated adoption record; cached commit/latest parity is unknown. Current implementation must consult the receiving platform/version: [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use), [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches). Documented capabilities are not configured enforcement. Generic YAML/tool versions from the inspected upstream are deliberately not installed.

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
