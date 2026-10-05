# Native reviewer transport

Read the installed host’s [Codex adapter](../../../runtime/codex.md) or [Claude Code adapter](../../../runtime/claude.md) completely before dispatch. The shared protocol governs candidate, record, independence and unanimous-vote gates; adapters govern transport and actual identity custody. No provider CLI, other subscription or terminal reviewer is a fallback.

## Establish two independent reviewers

Create two distinct fresh native worker contexts. The initial assignment is a probe only: role, unique nonce, read-only/no-edit/no-contact/no-child commission and exact acknowledgment. Include no candidate, private project evidence or prior conclusions. Save each exact prompt, actual tool return and complete raw acknowledgment. Verify role/nonce and host-returned identity. A failed, partial or ambiguous probe is ineligible; do not claim a probe proves future behavior or a security sandbox.

Some hosts reveal an immutable worker identity only after the probe completes. In that case, bind that actual identity in the next substantive dispatch; never demand an identity the worker cannot yet know or fill it in yourself. A human label is an index, not runtime evidence. Two roles must have two distinct host-returned identities and independent first contexts.

## Dispatch and capture

After successful probes and resolved activity, save each exact prompt containing run, role, native reviewer_identity, phase, iteration, turn, nonce, manifest path/hash, complete ordered candidate, evidence and required response envelope. Record prepared, dispatch_attempted, accepted/rejected/uncertain from actual tool results and completed only after saving a matching full raw reply. Send the same frozen packet separately; do not expose the other current conclusion until both first responses are captured.

Save every raw reply unchanged. Confirm sender custody from the actual dispatch/result, not the agent’s self-assertion alone; verify envelope, role/nonce/turn, phase, iteration, manifest hash, embedded vote, unchanged candidate and compliance. Reject fabricated/missing identity, partial output, duplicate raw replies across roles, stale/ambiguous delivery, copied or separately authored votes and observed commission violations. Hash raw bytes after capture and wrap the exact embedded vote in votes.jsonl; never edit the reply to insert a hash or repair a vote. Ask the real reviewer to correct its own malformed reply in a newly recorded turn.

## Recovery

The adapter’s resume/inspection evidence must bind the original context and actual identity. Stored IDs alone establish no current activity. If native identity or transport is unavailable, preserve lineage and create/probe a replacement; obtain fresh required votes. A possibly delivered call with no definitive result makes the entire turn uncertain: preserve later replies but never count or resend that turn. Safely end or exclude uncertain work before a new turn. Interrupt only verified run-owned activity under the actual native tool contract; do not disturb unrelated workers.

Reviewers inspect only their packet, challenge material assumptions and return their own reasoned critique/vote. They make no project/run edits, send no external or sibling messages, start no children and report tool use/limitations. These commissions are behavioral restrictions unless actual host controls enforce them. Preserve uncertainty; never claim cryptographic execution, enforced blindness or global exclusion.
