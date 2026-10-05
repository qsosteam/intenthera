# Documentation and decisions within the existing delivery owner

Read for commissioned documentation/decision-record work or a change that affects a user, maintainer, interface or operational promise. Reuse the receiving project's entry route, document locations, stable identifiers, templates and approval rules. A small internal edit with no changed promise needs no new ADR, README or documentation tree.

## Write for the actual reader

Identify who needs the information and what they must do or decide. Explain behavior, reasons, boundaries and non-obvious failure/recovery cases, rather than narrating obvious code. User guidance, maintainer instructions, API contracts and agent instructions have different audiences; use current writing-for-agents for the latter when eligible. Read actual sources/configuration and relevant approved requirements before documenting behavior. For consequential version-dependent advice, verify current source-owner documentation; examples and commands must match the receiving environment and permitted operations.

Keep affected public interface docs/examples, setup and operational guidance consistent with the approved implementation. Describe inputs/outputs, permissions, errors and compatibility where material. Verify links and meaningful examples at an authorized safe seam; an example in a document is not proof it ran. Mark draft, intended, implemented and exercised behavior honestly. Documentation-only authority does not authorize code cleanup, dependency changes, provider calls or running state-mutating examples. Preserve privacy and approved storage/recipient boundaries for logs, screenshots, examples and quoted sources.

## Preserve decision and planning history

Use a decision record where a consequential choice needs durable explanation: context/problem, constraints and evidence, considered alternatives, chosen approach, reasons/consequences, owner, date, status and relevant current spec/revision. Reuse an existing adequate record instead of creating another ledger. Proposed decisions remain proposed until the receiving approval gate is satisfied. Approved changes use dated amendment or supersession with predecessor/replacement links; preserve original wording, dissent, qualifications and attribution. Do not rewrite an approved spec or old ADR to justify already-built behavior.

Where an applicable owner requirement or receiving record policy requires a final planning master, produce it before closing the planning issue containing all relevant substantive original questions/answers and final planning decisions word for word, with attribution, sequence, qualifications and superseded-versus-current status clear. Reconcile original blocks against the master with a coverage receipt and semantic missing-context check. Summaries, short ADRs and links can be indexes, not replacements. Do not present a partial extract or reconstructed quotation as complete. Missing/protected originals hold the completeness/closure claim until recovered or the owner resolves the record boundary; preserve unrelated authorized work. Do not copy secrets or unauthorized confidential originals into a broader master.

A throwaway prototype still needs a proportionate question, method/result, limitations and decision record; it does not need production manuals or a new full document system. Preserve useful historical records while updating current entrypoints so readers can identify active vs superseded guidance.

## Completion

At the existing handoff, identify changed promises and affected docs, current versions/approval status, actual link/source/example checks, limitations and accountable upkeep. A structural validator or AI agreement cannot establish that wording is complete, correct or accepted; require the relevant semantic and independent review. Documentation cannot by itself change authority, runtime behavior or automatic skill discovery.

## Sources

Selectively adapted from Addy Osmani's Documentation and ADRs skill, inspected via opensrc on 4 October 2026. Exact inspected source/licence and wording-preservation decisions are in the dated remaining-workflow-skills adoption record; cached latest parity is unknown.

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
