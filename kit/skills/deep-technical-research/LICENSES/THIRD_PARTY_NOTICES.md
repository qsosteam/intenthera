# Third-party notices

This implementation independently re-expresses the concepts below. It does not import upstream executable code or depend on those repositories at runtime. No managed/proprietary plugin assets are included. This inventory is attribution, not a legal opinion or proof from a similarity audit.

Pinned source and licence files were retrieved using `opensrc` and inspected on 2026-09-16. Licence SHA-256 values identify the original upstream file bytes, not this combined notice.

| Source and pinned revision | Upstream copyright | Licence SHA-256 | Re-expressed concepts and local files |
|---|---|---|---|
| [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills/tree/49d50a8650b90c550f5084f5d7d3e64cb6441dfe), `49d50a8650b90c550f5084f5d7d3e64cb6441dfe` | Copyright (c) 2025 daymade | `945fb5acb5c4bc9af45b54b9a02be060f5dfca5e0a77244e8aa567de63aed5d1` | Decision/coverage decomposition, evidence families, counter-evidence, decisive-original reopening, claim-based stopping: `references/evidence-method.md`, `references/contract-and-risk.md`, evidence/coverage templates, worker/critic roles. |
| [agamarora/deep-research](https://github.com/agamarora/deep-research/tree/fa4f916217ac1fce99f2ca512abff495ef015cc8), `fa4f916217ac1fce99f2ca512abff495ef015cc8` | Copyright (c) 2026 Agam Arora | `62ee49625d645419dfab3b05beec8ceeb68cb1dc03f95077a7583ac5f3c667e3` | Durable run artifacts and separated lead/worker/critic/citation roles: `references/orchestration.md`, `references/refresh-and-resume.md`, `roles/`, assignment/audit/state templates. Claude-specific tools, installer and bounded spot-check audit were not adopted. |
| [atchisonbrent/deep-research](https://github.com/atchisonbrent/deep-research/tree/b3e81b7b052981b4a85f717e899e32e928701c31), `b3e81b7b052981b4a85f717e899e32e928701c31` | Copyright (c) 2026 Brent Atchison | `27a49d819b94d35bf0ad2ff783f80cb9eb255a46e6630cd3a69444e734969201` | Explicit evidence/claim links, validation-versus-truth distinction, provenance and lineage: `references/schemas.md`, ledger templates, independently written `scripts/validate_run.py` and checkpoint/compiler contracts. Upstream CLI and publication workflow were not copied. |

Other repositories compared in the research report were comparison-only, not adapted dependencies. The model routing, resource governor, paired evaluation envelopes, scoring policy and automated-only acceptance bindings are local additions. Update this notice and invalidate the package manifest whenever another source is adapted.

The default deep-research profile also independently re-expresses the same pinned concepts in `references/deep-research.md`, `references/native-routing.md` and `references/knowledge-package.md`: Daymade's coverage/evidence/counterargument method, Agamarora's bounded role/artifact separation, and Atchison's explicit evidence links and validation-versus-truth distinction. `scripts/validate_knowledge_package.py` is locally written readonly structural validation, not upstream executable code or a semantic-truth/consent/dispatch guarantee. No new upstream dependency or proprietary asset was imported.

## MIT permission and warranty notice

The following identical permission and warranty terms accompany each of the three upstream copyright notices above:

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
