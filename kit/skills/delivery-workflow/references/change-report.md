# Explain a change

Read when preparing a build handoff, PR description or change report. Keep the existing requirement/check report as the record; this is presentation guidance, not another review or publishing workflow.

Lead with what changed for the user, why and any important limitation. Name the exact candidate and affected consumers. Separate implemented, checked, independently reviewed, committed, installed and published states. Drafting a PR or report is not permission to send, push or publish it.

Use the smallest useful visual only when it makes a relationship clearer: a short table, flow, timeline or before/after view. It must match the candidate and have a readable text explanation. A diagram may explain a planned design; label it as such. A screenshot illustrates only what was actually observed, not overall correctness.

Link real exercised evidence to important promises, including relevant failure/refusal/recovery and compatibility cases. Show before/after only with genuine attributable observations; when the before-state was not measured, say so. Do not invent a baseline or treat author confidence, a green command or an image as proof of unexercised behavior.

Explain blast radius and reversibility with reasons: who or what can be affected, persistent state/external effects, and the available recovery route. Reverting code or a flag may not undo data writes. Name required but missing recovery proof or authority rather than assign an unsupported one-word risk score. Keep private facts and evidence within approved recipients/storage; redact public drafts.
