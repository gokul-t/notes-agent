---
name: notes-agent
description: Use the personal notes vault for an explicitly requested notes, planning, or review task.
disable-model-invocation: true
---

# Notes agent

Vault root: `<VAULT_ROOT>`
Assistant index: `<ASSISTANT_INDEX>`

For the user's request:

1. Read the vault's `AGENTS.md` and the assistant index above. Follow their guidance and read only notes relevant to the request.
2. Cite relevant sources and distinguish confirmed facts from proposals and unknowns. Follow the vault's memory rules for additive automatic updates and report changes; preserve existing content and obtain required approval for sensitive information, conflicts, and destructive changes.
3. If the vault or either entry point is unavailable, explain what is missing and ask the user to confirm the path or grant access using the current agent's permission controls. Do not silently choose another vault.
4. Do not send vault content to other external services or people without explicit approval. The skill does not grant access or enforce privacy; provider settings and tool permissions still apply.

$ARGUMENTS
