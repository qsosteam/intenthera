# Pack compiler

Synthesis writes reviewed Markdown only under versioned `pack-source/sections/`. Section state is `draft → evidence_reviewed → editorially_reviewed → approved → stale|superseded` with owner, reviewer, claim IDs, content hash, and approval receipt.

`compile_pack.py` accepts a frozen `section-map.json` and approved section hashes. Every section must name at least one accepted consolidator-owned claim; material factual claims also require an exact independent passing citation audit. It may validate, order, normalize newlines, copy approved prose, render indexes, and emit hashes. It must not generate or rewrite prose.

Approval validation and rendering use one immutable byte snapshot per section. The section-map manifest hash also binds the map snapshot actually consumed, not a later reopening. Run-owned artifact symlinks are rejected so a run cannot redirect compiler/checkpoint reads or writes into another tree. The lead still serializes all artifact writers; advisory locks do not protect against an uncooperative external writer or storage administrator.

The pack begins with `INDEX.md` and `LOAD.md`, then provides expert brief, domain map, glossary, procedures, comparisons, diagnostics, challenges, sources, and gaps/limits as supported. Consumers load only dependency-relevant sections.

Any invalidated source, evidence, claim, or section makes dependent pack and evaluation versions stale. Recompile only after affected review passes.

Material-claim reviews bind the exact claim and linked source/evidence records using `claim_audit_hash` (see [schemas](schemas.md)); a claim-only legacy hash cannot approve new builds. Accepted-pack validation rechecks current raw section bytes, approval bindings, active claim status, source-to-member metadata and normalized rendered bytes, so a new checkpoint cannot bless an unreviewed source replacement.

The compiler processes every entry in the current map and rejects a stale/draft entry; it does not select an active subset or derive supersession. Archive prior maps and replace current membership using [refresh and resume](refresh-and-resume.md). Scout drafts are allowed stopping artifacts, but receive no independent-review exemption for compilation.
