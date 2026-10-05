# Schemas

All JSON/JSONL records include `schema_version`, `id`, `run_id`, timestamps, author role, status, and typed links where applicable. IDs are immutable and use run-local prefixes: `SRC`, `EVD`, `CLM`, `CON`, `COV`, `ASN`, `AUD`, `TST`.

Core relationships:

- Evidence references exactly one known source.
- Claims reference known evidence/source IDs; accepted dependencies must remain `relied_on` sources and `accepted` evidence. Accepted material factual claims require nonempty source/evidence links and a passing audit.
- A `material_claim_semantic` audit's subject hash is `claim_audit_hash(claim, sources, evidence)`: canonical `{claim:<exact record>, evidence:{<referenced ID>:<exact record>}, sources:{<direct and evidence-source ID>:<exact record>}}`. Freeze linked records after source `relied_on`/evidence `accepted`; any edit invalidates review even when the claim statement is unchanged. Legacy claim-only hashes cannot approve current compilation/acceptance; preserve history and obtain fresh reviews rather than silently rehashing old approval decisions.
- Contradictions reference known claim IDs and retain disposition evidence.
- Assignments freeze input hashes, allowed tools, owned output, status, and retry/supersession.
- Manifests list every required artifact with path, bytes, SHA-256, schema, exclusions, and prior manifest.
- `state.json` separates `operation_mode`, `assurance_tier`, `stage`, and `run_status` and hashes the contract, routing, and resource policy.
- `resources.json` contains hard limits with `limit`, `consumed`, `reserved_in_flight`, and unit, plus reservations/events/checkpoint/status.
- `model-routing.yaml` binds requested and actual model/effort/runtime/tools per role and records fallback/escalation authority.
- Accepted evaluation receipts are JSON files whose manifest entries bind path and SHA-256. Independent oracle review binds all five frozen inputs, reviewer configuration, every held-out question and reopened original snapshots/locators. Isolation binds the frozen evaluation subject; each scorer binds one unique scorer route, session, configuration, and score subset; automated acceptance binds the frozen subject, complete score set, policy and all review receipts. See [evaluation](evaluation.md) for exact fields.
- Accepted state and evaluation both declare `acceptance_basis=automated_only`, `human_certified=false`; state mirrors `evaluation_status=accepted`. Legacy human approvals cannot substitute for automated acceptance.

Acceptance additionally rejects a `coverage_limited`/unknown resource status, any overspent hard dimension and active reservations. Recomputed committed consumptive use must stay below 100%, even if a ledger is labelled `active` or `stopped`; spent discrete evaluation/repair quotas alone do not invalidate acceptance when consumptive headroom remains. Both recorded budget checkpoints must agree with computed committed consumptive use. Run artifacts cannot be symlinks. An unfinished checkpoint journal blocks handoff until the checkpoint controller recognizes or restores its known endpoints.

Use `validate_run.py` for structural and referential checks. A structural PASS does not establish semantic entailment, source authenticity, independence, or expert acceptance.
