# Verdict decision tree — worked map of the matrix (so a branch can't be mis-applied)

*Maps evidence → owner decision deterministically. Walk top-down; **first match wins.** When two branches seem to apply, pick the **safer (more conservative)** one and say why — a wrong branch flips the owner's SHIP/HOLD, which is the blast radius of FM-S1.*

1. **Any CRITICAL finding** — a *proven* failure of a critical promise (security/privacy breach · tenant-isolation break · durable false-success · data loss · persisted money/data corruption · a loaded-profile P0)? → **FAIL → DON'T SHIP YET.**
2. **Any HIGH finding**, OR **any Not-verified HIGH-risk promise**, OR **any *critical* promise that is only Reasoned (not mechanically verified)**? → **HOLD → DON'T SHIP YET.** Name each blocker + the exact check that clears it.
3. **Max severity MEDIUM**, no blockers? → **WORKS-NOT-BEST → SHIP ONLY AFTER FIXES.** List the required-before-ship fixes.
4. **No MED+ findings, no blockers, but a non-critical HIGH-risk OR a MEDIUM-risk behavioural promise is only soundly Reasoned** (not Verified)? → **GOOD (with named conditions) → SHIP** (name the conditions to accept/monitor; LOW findings stay as conditions; never BEST).
5. **LOW max severity, all risky promises Verified?** → **GOOD → SHIP.**
6. **No findings, no blockers, ALL high-risk (behavioural + structural) + MEDIUM-risk-behavioural promises mechanically Verified (or none exist), and ≥1 real health check ran?** → **BEST → SHIP.**

## Worked examples
- *A swallowed `{ error }` on a save, proven* → CRITICAL (durable false-success) → **FAIL.**
- *RLS tenant policy reads correct but no DB to run the role×tenant test* → a critical promise only Reasoned → **HOLD** (clears by running the matrix).
- *One misleading name + one untested non-critical edge, traced sound* → **GOOD with conditions.**
- *Money math has independent-oracle tests passing, RLS matrix run green, no findings* → **BEST.**

*This tree is the same rule as `SKILL.md`'s severity/verdict matrix. If they ever disagree, the SKILL matrix wins and this tree is the bug — report it.*
