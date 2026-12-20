# Notes Agent

A Markdown-only framework for an AI assistant working in a PARA and Zettelkasten notes vault. The framework is shared; each vault's notes, context, and decisions stay separate.

## What goes where

- [FRAMEWORK.md](FRAMEWORK.md): shared agent guidance and workflows.
- [vault/AGENTS.md](vault/AGENTS.md): a small vault-root entry point for compatible agents.
- [vault/context-index.md](vault/context-index.md): a starting point for a vault-local context index.
- [vault/current-state.md](vault/current-state.md) and [vault/ideal-state.md](vault/ideal-state.md): optional blank local context notes.
- [templates/](templates/): reusable weekly review and goal/project templates.

Do not put private notes, work information, credentials, or personal context in this repository. No installer, background process, AI provider, or synchronization service is included.

## Set up another computer

1. Make this repository available on the computer at `~/Developer/notes-agent`. Once you have chosen and configured a remote, clone it there, or use a stable link to a `ghq`-managed checkout. If using a link, check that the destination does not already exist. Both the entry point and the commands below expect this path.
2. Keep the computer's own vault at `~/Documents/notes`; do not copy another vault's private or work notes into it.
3. If the vault has no root `AGENTS.md`, copy [vault/AGENTS.md](vault/AGENTS.md) there. If it already has one, merge the relevant entry-point instructions manually; do not overwrite existing guidance.
4. If needed, copy the blank context files into `2.Areas/life-os/` and the reusable templates into `Templates/`. Preserve any existing files. Update the context index to point to this vault's actual local notes and review location. The examples below use `2.Areas/life-os/`, but you can choose a different location by updating the vault's entry point.
5. Start your agent in the vault and ask it to read `AGENTS.md`. If it cannot read the shared framework path, grant access through the agent's normal permissions or explicitly provide the framework instructions. Some agents do not load `AGENTS.md` automatically.

For a vault without any of these files, the following commands copy only missing files on macOS and Linux:

```sh
set -e
framework="$HOME/Developer/notes-agent"
vault="$HOME/Documents/notes"
test -f "$framework/FRAMEWORK.md"
mkdir -p "$vault/2.Areas/life-os" "$vault/Templates"
test -e "$vault/AGENTS.md" || cp "$framework/vault/AGENTS.md" "$vault/AGENTS.md"
test -e "$vault/2.Areas/life-os/README.md" || cp "$framework/vault/context-index.md" "$vault/2.Areas/life-os/README.md"
test -e "$vault/2.Areas/life-os/current-state.md" || cp "$framework/vault/current-state.md" "$vault/2.Areas/life-os/current-state.md"
test -e "$vault/2.Areas/life-os/ideal-state.md" || cp "$framework/vault/ideal-state.md" "$vault/2.Areas/life-os/ideal-state.md"
test -e "$vault/Templates/weekly-review.md" || cp "$framework/templates/weekly-review.md" "$vault/Templates/weekly-review.md"
test -e "$vault/Templates/goal-project.md" || cp "$framework/templates/goal-project.md" "$vault/Templates/goal-project.md"
```

These commands do not update existing files. Review each new file and configure the local context index and any policy constraints. If the vault already has `AGENTS.md`, add the shared framework reference manually.

## Updating

Update this repository using your normal Git workflow after a remote is configured. Agents will read the updated `FRAMEWORK.md` on their next task. Vault-local context and copied templates are not automatically updated: compare them with this repository and apply desired changes manually, preserving local content.

## Privacy and boundaries

Each vault is independent. A work vault may contain work-specific context, subject to employer policy; do not transfer it to a personal vault or provider without authorization. Cloud agents may send any notes they read to their provider. Markdown instructions cannot enforce privacy or permissions; configure agent access, provider settings, and sync separately.
