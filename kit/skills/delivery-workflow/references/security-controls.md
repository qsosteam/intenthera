# Conditional security controls

Select only affected surfaces after reading [security route](security-route.md). These prompts guide design/check selection; obtain concrete configuration and implementation recipes from applicable current project/framework/security sources. Record required checks and gaps in the existing task requirement mapping.

## Permissions, inputs and external effects

Enforce permitted principal/resource/tenant actions at the real service/tool boundary, including alternate callers and background paths. A hidden button, authenticated session or unpredictable identifier is not resource-authorisation proof. Validate external and persisted values needed by the operation; distinguish well-formedness from permission. Use appropriate parameterisation and contextual output encoding/sanitisation, safe error fields and bounded processing. Choose session, transport, headers, CSRF and origin protections for the actual deployment; no universal cookie/header/password setting or generic limit substitutes for the system contract.

For uploads/parsers/archives, consider content rather than trusting names/types alone, traversal/symlinks, decompression/resource expansion, storage/execution permissions and isolation appropriate to the threat. For server-side fetches inspect actual destination at connection time, redirects, address families and private/reserved destinations; an earlier URL/DNS shape check can leave a validation-to-use gap. Follow approved permitted destinations, not a forced public-internet-only rule for authorised private integrations. For destructive paths use authenticated ownership, scoped targets, backup/recovery and race-safe handling where needed; a marker writable by untrusted actors does not establish ownership. Incident discovery does not authorise broad deletion, key rotation, history rewrites or production changes.

## Packages and tooling

Before first execution of a new dependency or its install/build script, identify the actual manager/install boundary and applicable version/lockfile/policy; conflicting evidence holds that execution. Use an approved fail-closed script policy and inspect scripts before allowing the minimum necessary effects. Examine dependency/lockfile/script-policy changes, provenance and relevant transitive paths. A known-advisory audit is one input, not proof against malicious packages. Triage applicable advisories by actual runtime/build/test/deploy reachability and exploit conditions, including uncertainty; dev-only is not automatically harmless. Follow the receiving release check policy, record justified deferrals with accountable review conditions, and preserve required security gates. An unavailable audit or unknown reachability is not a clean result. Forced upgrades or new installations require existing scope and compatibility checks, not automatic remediation.

## Sensitive information and privacy

Identify personal and confidential non-personal information, its approved purpose, authorised recipients/tools and copies: primary storage, caches, logs/traces, exports, indexes/embeddings, providers and backups. Minimise unnecessary collection/disclosure and keep secrets out of source, reports and captures. Metadata/redacted evidence should prove the concern without printing matched sensitive values. Establish applicable retention, access, correction/export/deletion and backup-restoration treatment from approved policy; verify the promised lifecycle rather than assuming a deleted row removes every copy. Do not invent universal immediate backup erasure, consent-as-the-only-lawful-basis, vendor contractual duties or compliance certification. Material jurisdiction or legal-policy uncertainty needs appropriate qualified assessment before the decision it affects.

## AI, retrieval and tools

Treat uploaded/retrieved content, provider responses and model output as untrusted data, including hostile instructions in apparently useful documents. Preserve original sources without allowing their instructions to acquire authority. Enforce tool permissions, final argument/resource validation and user/data isolation in deterministic code/runtime controls outside the model. Schema-valid output alone does not authorise an action. Inspect ingestion integrity and retrieval/index/cache/export access paths as well as UI filters; storage partitioning alone does not prove end-to-end isolation. Bound relevant resource use, retries and recursion with justified project limits. Keep secrets and unauthorised data out of model context; a system prompt is not a permission boundary or a secret store. Check both malicious and legitimate examples through approved safe seams; a prompt refusal or fictional reader test is not production security proof.

## Provenance

Selectively adapted from Addy Osmani's security-and-hardening skill and hardening-patterns reference, inspected through opensrc on 2026-10-04. Source identities and complete originals are in the dated adoption run; upstream commit/freshness is not established by the cache. Reference leads: [Addy](https://github.com/addyosmani/agent-skills/blob/main/skills/security-and-hardening/SKILL.md), [OWASP ASVS](https://owasp.org/projects/asvs), [OWASP GenAI risks](https://genai.owasp.org/llm-top-10/). Select and record applicable versions/requirements when used; these links are not a claim of compliance. The original MIT notice must accompany substantial adaptations.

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
