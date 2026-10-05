# Published-source methods and limits

This is a reference for interpreting source summaries, not an Intenthera test report or an inherited approval receipt. Check decisive originals and their dates/methods before a consequential current claim. No private research transcripts or verification history ships here.

## Published-source summaries
| Item | Verdict | Source |
|---|---|---|
| **AI/LLM code is insecure by default at a high rate** | **Source summary** — ~**40%** of 1,689 Copilot-generated programs across 89 MITRE-CWE-Top-25 scenarios were vulnerable. | Pearce, Ahmad, Tan, Dolan-Gavitt & Karri, *Asleep at the Keyboard?*, IEEE S&P 2022 (arXiv 2108.09293; CACM 2023). |
| **LLMs hallucinate dependencies ("slopsquatting")** | **Source summary** — across 576,000 samples / 16 models, **19.7%** of suggested packages don't exist (5.2% commercial, 21.7% open-source); 43% of hallucinated names recur on every re-run → exploitable. | Spracklen et al., *We Have a Package for You!*, USENIX Security 2025. |
| **Test coverage is a weak quality signal** | **Source summary** — coverage is not strongly correlated with test-suite effectiveness once test count is controlled; "should not be used as a quality target." | Inozemtseva & Holmes, ICSE 2014 (ACM Distinguished Paper). |
| **"Code is read 10× more than written"** | **Source summary as provenance, not as measurement** — it's Robert Martin's own assertion in *Clean Code* ("ratio… well over 10 to 1"); echoed earlier (Raymond Chen, 2007). No empirical study cited. Treat as an attributable aphorism. | *Clean Code* (2008); devblogs.microsoft.com/oldnewthing (2007). |
| **Code-review effectiveness** | **Source summary + NUANCED** — SmartBear/Cisco (2,500 reviews, 3.2M LOC): defects caught best at ~200–400 LOC/review, ~300–500 LOC/hr, drop-off after 60–90 min. **But** Bacchelli & Bird (ICSE 2013): review's top *contribution* is code improvement + knowledge transfer, and it is **not a reliable catcher of subtle defects.** | SmartBear/Cisco (2009 study); Bacchelli & Bird, *Expectations, Outcomes, and Challenges of Modern Code Review*, ICSE 2013. |

## Additional source leads
Maintainability-as-axis (SE at Google); defect-cost-escalation not universal (Menzies 2017, TSP-scoped); cyclomatic complexity a weak defect predictor (Shepperd 1988); tiny-functions contested (Ousterhout vs Martin); TS catches ~15% of detectable JS bugs but doesn't auto-reduce field defects and is unsound at the boundary (Gao/Bird/Barr 2017; Bogner 2022; ASE 2024).

## Practical implication
**Don't lean on review — human *or* AI — as the primary guarantee of subtle correctness.** Bacchelli & Bird show review reliably delivers *improvement and knowledge transfer*, not subtle-defect detection; and the AI-security numbers (40% vulnerable, ~20% hallucinated deps) show AI output is *actively risky by default*. Together these **strengthen**, not weaken, the document's headline: for an owner-can't-read-code app, correctness must rest on **machine-checkable guarantees** — runtime validation at boundaries, server-enforced RLS, and targeted tests on the math — with review (incl. adversarial AI review) as a valuable *supplement*, explicitly not the safety net. Treat review as supplementary to the checks at the actual enforcement boundary.

## Still genuinely UNCERTAIN (honest limits)
- **No direct *outcome* study** was found showing that *adding* runtime/boundary validation reduces field defects. The lever rests on the unsoundness evidence + strong expert consensus ("parse, don't validate"), not a measured before/after. Keep it labelled `[our inference / expert consensus]`.
- Whether "no defect-cost-escalation" holds **outside** heavyweight TSP process.
- The TS field-defect studies are **observational** (association, not causation); the AI-risk-relocation study is single/recent.

