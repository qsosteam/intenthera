# Model and budget routing

The defaults and locked run ledger below apply to the explicitly commissioned audited workflow. Default deep research uses [native routing](native-routing.md) and [deep research](deep-research.md); an explicitly requested quick answer uses [practical decision support](decision-support.md). Neither automatically commissions held-out authors, paired subjects or scorers. Call/time/byte bounds are cost proxies, not a promised hard overall token cap.

Freeze exact available runtime identities in `model-routing.yaml`; these aliases are defaults, not permanent capabilities. Receiving-project approved model/provider policy and current host support take precedence. Record requested/accepted settings and observed effective backend separately; unknown telemetry stays unknown. Select a suitable disclosed authorized native fallback before dispatch or stop limited; preserve in-flight settings/identity-bound receipts through a safe handoff. This does not authorize global configuration changes or provider CLI substitution.

| Stage | Default | Effort |
|---|---|---:|
| intake, contract, coverage, controller | native synthesis-capable route | medium |
| query generation, initial discovery, deduplication, refresh diff | native extraction-capable route | medium |
| source triage and structured extraction | native extraction-capable route | medium |
| reconciliation and pack-source synthesis | native synthesis-capable route | high |
| independent critic | native challenge-capable route | high |
| routine citation audit | native extraction-capable route | medium |
| independent evaluation oracle review | resolved `citation_auditor` route, fresh session | its frozen effort |
| disputed material semantics and held-out test author | native challenge-capable route | high |
| first scorer / second scorer | native extraction-capable route medium / native synthesis-capable route high | mixed |
| deterministic validation/compilation | no model | none |
| evaluation subject | commissioned target model | intended production effort |

Use a fresh context and materially different suitable configuration for critic/auditor separation where available. Record any fallback and invalidate identity-bound receipts. Max/Ultra requires owner-approved High-stakes escalation naming the question, affected IDs, additional budget, stop condition, and why High was insufficient. Another provider additionally requires explicit authorization in the opening commission; absent that, never ask mid-task, wait for permission or use it as a fallback. No automatic external provider is permitted. Initial external-provider authorization still requires provider/custody/access/budget checks before dispatch. Native operation on either installed host is permitted by the commissioned native workflow.

## Budget Governor

`resource_guard.py` is the enforcement boundary. A single locked ledger owns reservations.

For every hard limit, committed use is `consumed + reserved_in_flight`; reservations may consume the final available unit but never exceed the limit. The active percentage is the maximum normalized use across consumptive limits such as calls, tokens, time, or credits. Discrete single-purpose quotas (`evaluation_pairs`, `repair_cycles`) are enforced strictly on their own dimension but do not trigger the global pressure percentage or block unrelated finalization merely because their one allowed unit was used.

Reserve one owning `evaluation` bundle with `evaluation_pairs=1` before starting a paired trial set, or one owning `repair` bundle with `repair_cycles=1` before starting a repair cycle. Keep it active until all component calls finish. Component model/tool calls of that same kind reserve their own consumptive maxima and name `--quota-reservation OWNER_ID`; they do not charge another pair/cycle. Calls omitting both the configured quota and a valid active owner are rejected. Close component reservations first, then reconcile the owner's issued quota to its full reserved units; issued quotas cannot be refunded to zero. On unknown use retain the reservation. A targeted retest belongs to the authorized repair bundle; a new independent trial set needs a new evaluation-pair quota. This is controller-owned grouping, not automatic detection of maliciously mislabelled calls.

- 25%: compare estimate and actual.
- 50%: close duplicate/low-yield lanes.
- 75%: only decisive gaps and assurance.
- 80%: no new research lanes without new owner authority.
- 90%: no acquisition; finalization/audit/handoff only.
- 100%: no dispatch; checkpoint and mark `coverage_limited`.

Reserve a conservative maximum before every model/tool call. Set per-call context/output/reasoning caps where supported. Reconcile on completion, failure, cancellation, or interruption. Unknown actual use retains the reservation. Missing telemetry requires hard call/turn/tool/time/credit proxies, never unlimited work.

`--kind` is a closed vocabulary, not a free-text stage label: `new_research_lane`, `acquisition`, `extraction`, `mapping`, `reconciliation`, `synthesis`, `audit`, `evaluation`, `repair`, `compilation`, `handoff`, `checkpoint`. There is no `finalization` kind. Use the actual operation; do not relabel research as audit/synthesis to evade pressure rules. The ledger only enforces calls routed through it: a long-running agent/CLI session also needs an independently enforceable session/time/output boundary. Post-hoc command counts are estimates, not hard model/tool/token dispatch ceilings.

At 90–99%, `compilation` means deterministic production from already-approved bytes and `reconciliation` means bounded final reconciliation of evidence already acquired. Both may reserve remaining budget without overshoot. Neither authorizes new acquisition, extraction, mapping or discovery. Reconciling an existing resource reservation is a ledger bookkeeping operation, distinct from dispatching an evidence-reconciliation task. At an already-reached 100% boundary no new task reservation is permitted.

After each ledger change, synchronize `state.json.budget_checkpoint_percent` with the computed ledger checkpoint before validation/checkpoint. The guard does not update run state automatically. Reconcile after actual completion rather than prospectively claiming finalization use; include bootstrap, controller, reviewer, scorer and retry costs or label unavailable accounting explicitly.

Standard defaults to at most two concurrent research workers and one automatic repair plus targeted retest. Repeats, multiple subject models, broad adversarial suites, and external-model challenges require High-stakes authorization.

Budget synthesis as one bounded task per domain/coherent competency group plus a short cross-domain consolidation task when needed; do not estimate one unlimited corpus-wide task. Freeze packet/time/output ceilings using [orchestration](orchestration.md), reserve each task before launch and account for each consolidation/reviewer/scorer/retry separately. Packet splitting does not create free calls or new repair quotas. Leave consumptive headroom for independent reviews, checkpointing and any commissioned loader/post-install smoke; a schedule that uses the final hard unit before acceptance cannot be called accepted. End a finite batch visibly when its authorized repair or enforceable boundary is spent; further batches need fresh durable authority and never replace failed history.

Budget held-out authorship by the same coherent groups when its required output is too large for one reliable bounded task. Count every fresh author call, preserve pack blindness, then mechanically freeze all required cells and the complete evaluation inputs. Reserve the independent oracle-review bundle, paired subjects and two scorers separately; do not treat author partitions as new paired trials or reuse an author's decision as original-backed approval. Record a suitable model fallback before dispatch with unchanged intended effort unless separately authorized; runtime compatibility alone does not establish task capacity.

Autonomous acceptance adds one bundled original-backed oracle-review task using the existing citation-auditor route, not one call per question or a new permanent model role. Reserve its model/tool/context cost as `audit` before dispatch and include controller/scorer costs. Reuse only permitted immutable original bytes, never an old review decision. Final acceptance is deterministic validation and checkpointing, with no extra decision-model call. If the frozen reviewer configuration cannot assess the scope reliably, use an already authorized bounded escalation or stop unaccepted; never silently escalate to Max/Ultra, repeat indefinitely, or wait for mandatory human sign-off.
