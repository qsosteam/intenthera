# Deprecation and migration within the existing delivery owner

Read for commissioned replacement, retirement or migration work, or a change affecting supported consumers/persistent-state compatibility. Reuse the receiving compatibility and retention policy. Age, low edit activity, code size or an AI judgment of neatness is not deletion authority.

## Decide what may change

Inventory affected consumers and states proportionately to risk: internal callers, public or undocumented relied-on behavior, older clients, offline/rare jobs, cached payloads, persisted records, external integrations and organizational owners. Source search and a quiet telemetry window alone may miss them. Distinguish measured absence from unknown usage; choose a justified observation period/coverage and accountable owner. If required consumer evidence is missing, keep retirement provisional rather than declare zero use.

Establish the approved outcome, replacement or intentionally withdrawn capability, support/notice obligations, migration effort and retirement criteria in the existing decision record. A working supported replacement is needed when continuity is promised, not universally when the owner explicitly withdraws a capability or urgently isolates a risk. Emergency restrictions still need their actual authority, preservation, notification and recovery requirements; do not silently equate them with routine completed migration. Keep destructive retirement separately gated.

## Make mixed states safe

Choose compatibility adapters, gradual replacement/strangler, expand-contract, backfill or a direct cutover by actual consumers, downtime/consistency tolerance and receiving policy. These are options, not a mandatory pattern. Validate old/new code, schemas, APIs, jobs and clients in the combinations actually exposed during deploy and rollback. An additive change can still alter defaults, constraints, locking, performance or semantics; prove the relevant promise rather than label it safe.

For stateful work specify source of truth, transformation/mapping, validation and reconciliation, bounded batches/checkpoints, concurrent writes, conflicts, repeat/interruption behavior and expected failure handling. Dual write/read strategies need their consistency and partial-failure contract; they are not a free safety net. Rehearse applicable success, refusal, interruption, compatibility and recovery checks using approved representative nonproduction data. Do not use confidential production data or execute effects merely because a plan mentions them.

Before destructive data steps, follow the receiving backup policy: verified scoped backup, locator, preservation/access policy and restoration method with required evidence. Account for new writes, irreversible external effects, in-flight work and old/new compatibility. A down migration or old image is not necessarily an inverse; use a verified safe restoration or approved forward-repair route. If recovery is infeasible, name the risk and obtain the required owner decision rather than imply reversibility. This guide authorizes no deletion, backfill, schema execution, restore or rollout.

## Retire and record

Remove the old path only after current owner-approved retirement conditions, compatibility/use evidence and required reviews/checks are satisfied. Notice, support dates, adapters and migration aids follow actual obligations; no universal fixed window. Preserve required audit/decision history and useful migration guidance, update active docs/tests/callers and avoid deleting evidence just because a path is retired. Recheck after relevant consumer, source/configuration/data or deployment drift.

Link [API/state guidance](../../implement/references/api.md), [CI/CD](ci-cd.md), [release](release.md) and [observability](observability.md) only for their affected boundaries. Record planned, implemented, rehearsed, executed, cut over, retired and accepted states separately, with remaining consumers, recovery limitations, owner and next permitted step.

## Sources

Selectively adapted from Addy Osmani's Deprecation and Migration skill, inspected via opensrc on 4 October 2026. Exact source/licence and adoption record are preserved; cached latest parity is unknown. No production migration or retirement evidence is supplied by installation.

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
