---
name: notes-agent
description: Use the personal notes vault for an explicitly requested notes, planning, or review task.
disable-model-invocation: true
---

# Notes agent

Vault root: `<VAULT_ROOT>`
Assistant index: `<ASSISTANT_INDEX>`

For the user's request:

1. Read the vault's `AGENTS.md` and follow its retrieval, evidence, memory, and privacy rules. Use the assistant index only when routing is needed; do not preload notes.
2. If the vault or entry point is unavailable, explain what is missing and ask for the correct path or access. Do not silently choose another vault. This skill grants no permissions.

$ARGUMENTS
