# Observability: evidence about a running system

Use this guide when operational visibility is requested, a meaningful API, background job, retry or integration change needs evidence, or an investigation exposes a visibility gap. Follow the owning skill and approved scope. Ordinary styling, offline edits and small tasks do not automatically require telemetry. Reuse adequate existing signals before adding anything.

## Start with a question

State what needs to be known, who needs it, the decision it supports, and the relevant workload and environment. Examples: did this job finish, where did time go, what failed, and can the operator recover? Select logs, measurements or traces that answer those questions. Record existing coverage and gaps. An exploratory assessment can recommend later work without configuring anything.

Preserve existing requirement and check records. Describe how each important check will run, what failure looks like, its owner, and which completion or release claim it protects. Numerical targets, alert windows and retention need workload-specific reasons, not imported defaults. Instruction guidance is not installed enforcement.

Choose a usable, authorized query, search or dashboard surface. Check that the operator can find the relevant job or incident and interpret its signals in time to answer the question. A dashboard is optional; emission and delivery alone do not prove that the evidence is usable.

## Events and connected work

Prefer structured, deliberately selected fields over uncontrolled text or raw payloads. Link a logical operation to its attempts and related work with safe correlation identifiers. Distinguish retries from new user operations; record queue delay, partial completion, cancellation and final outcome where relevant. Carry context across selected asynchronous boundaries and fan-out without treating every hop as compulsory tracing.

Record the actual entry point from a trusted boundary. Correlation identifiers and tracing context are not authentication, authorization or proof of provenance. Validate and bound untrusted incoming context; decide what may propagate and to which recipients. Do not blindly forward baggage to third parties. Use an appropriate existing tracing mechanism; OpenTelemetry is an option, not a mandated SDK.

## Measurements and their limits

Choose rate, errors and duration when they answer the question; queue depth, saturation or utilization can be useful too. Specify units, denominators, aggregation windows and what counts as success. Retry counts must not inflate logical success or throughput. Percentiles and distributions can reveal tails; averages remain useful for questions they actually answer.

Bound both individual label sets and their combined series count. Avoid user, tenant, request and run identifiers or raw URLs in metric labels. Estimate signal volume, storage, retention and upkeep costs. Sampling, truncation, dropped signals and clock uncertainty limit conclusions. No observed error is not proof of no error, and sampling upstream can prevent later retention of every error.

## Protect information before emission

Use minimal allowlisted fields before the first emission. Check library auto-capture as well as handwritten logging. Protect secrets, personal data, confidential documents and contracts, prompts, retrieved passages, tool arguments and raw bodies. Redacting after an external export cannot undo disclosure. Hashing a predictable identifier does not guarantee anonymity.

Identify approved sinks, recipient boundaries, access controls, retention and deletion requirements. Keep operational signals distinct from durable audit or legally required accountability records. Ordinary telemetry failure should have bounded overhead and backpressure and a deliberate loss policy; required audit failure needs its own explicit contract. Do not assume universal fail-open behavior or report success when required evidence was not recorded.

## Alerts that lead to action

Use the existing severity scheme and a named operator or later commissioning prerequisite. An alert needs a real response, runbook, routing destination and justification for its threshold and window. User-impact symptoms are often useful; imminent capacity failure, resource exhaustion and security conditions can also justify alerts. Do not delete or silence existing alerts automatically.

Consider degradation, recovery, duplicates, low traffic, missing data and a broken monitoring pipeline. A green dashboard with a failed exporter does not establish system health. An unowned alert is a gap, not a completed operating arrangement.

## Check the actual path safely

Use approved synthetic fixtures or safe existing evidence to check emitted fields, correlation across relevant boundaries, metric calculations, trace coverage and the receiving sink. Include failure, retry, cancellation, privacy filtering, sampling and signal-loss cases where applicable. A schema test, mock export or dashboard screenshot establishes only the part actually checked.

Testing real alert delivery, fault injection, production probes, new collectors or subscriptions requires separate appropriate authority. Prefer intercepted notifications or an approved test destination. Do not page real recipients without permission. For an authorized temporary change, record the exact preimage, change only owned configuration, and restore and read back attributable changes while preserving intervening work.

Keep telemetry overhead and exporter failure bounded and check the chosen failure policy. Record actual emitted-path evidence and limitations, not merely supplied configuration. Diagnosis authority permits investigation, not adding instrumentation or changing alert thresholds by itself.

## Handoff without overstating

Report the selected questions, signals, sensitive-field controls, operational ownership, upkeep and cost assumptions, checks actually exercised, and remaining coverage gaps. Withhold the affected verification or readiness claim when critical evidence is missing. Installed instructions, configured monitoring, tested telemetry, deployment and owner acceptance are separate states. This guide supplies no automatic discovery, production health or reliability guarantee.

Related controls: [security routing](security-route.md), [security controls](security-controls.md), and [performance](performance.md).

## Source and license

Adapted selectively from Addy Osmani's [Observability and Instrumentation](https://github.com/addyosmani/agent-skills/blob/main/skills/observability-and-instrumentation/SKILL.md), inspected 4 October 2026. Upstream commit identity is not established. Technical privacy premises were checked against OpenTelemetry's [sensitive-data guidance](https://opentelemetry.io/docs/security/handling-sensitive-data/) and [baggage guidance](https://opentelemetry.io/docs/concepts/signals/baggage/); no SDK version or product integration is selected.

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

