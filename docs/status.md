# Development status

[← Start page](../README.md) · [Setup →](install.md)

## Version 0.1.1-dev

An installable development kit: 22 project-local skills, required references, Codex and Claude Code native instructions, templates and preview/apply/check setup. It is not the full production-qualified distribution.

Setup needs Python 3.11+, Git and POSIX filesystem support. Initial v0.1.0-dev setup was exercised on macOS with Python 3.14.7. Small live checks verified installed-source reads and two separate native reviewers in Codex CLI 0.157.1 (gpt-5.6-sol, high) and Claude Code 2.1.289 (Sonnet 5.5). These are bounded checks, not proof of every workflow or model. Linux and the Python-version range have not been independently exercised; Windows and ordinary website chats are not supported.

Version 0.1.1-dev incorporates the [Matt v1.3 adaptations](matt-v1.3.md), still within 22 skills. Its installer passed the 16 existing regression tests. Fresh native Codex reviewers read the updated local sources and interpreted ten bounded cases; a separate Claude Code check loaded two eligible skills and their shared references for four cases. These were instructed source-use checks, not proof of automatic routing or every skill branch. The architecture report helper was reviewed for consistency, not rendered as part of those checks.

## Included safety boundaries

Exact preview confirmation, paused consumers, conflict refusal, preserved originals, private recovery storage and installed-file readback. Adaptation still needs review of conflicting project rules. Instructions are not a security sandbox.

## Not included yet

Automatic updates, removal or recovery; exhaustive native planning/review qualification; a production release/support matrix. A file check does not certify runtime behaviour, semantic adoption or human security approval.

Private qualification tests and review evidence are intentionally not uploaded. Operational skill guidance about testing and verification remains in the kit because the workflow uses it.
