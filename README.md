# Notes agent setup

Set up or update an independent personal-assistant vault using plain Markdown, PARA, and atomic notes. The vault owns its runtime guidance; it does not depend on this repository after setup.

## Set up or update

Start your agent in the target vault and ask:

> Read this repository's `docs/vault-setup.md` and follow it to inspect this vault and propose the necessary setup changes. Preserve existing notes and configuration. Apply only approved changes, then follow `docs/verification.md`.

Use an existing local checkout rather than creating a duplicate. For updates, bring that checkout up to date using your normal repository workflow first; uncommitted changes on another computer are not included. Do not automatically commit, push, pull, or synchronize.

- [Vault setup](docs/vault-setup.md) owns the vault contract and safe reconciliation procedure.
- [Agent integration](docs/copilot-integration.md) covers the global pointer, optional skill, and launcher.
- [Verification](docs/verification.md) covers preservation, selective retrieval, and repeat setup.

Python 3.9+ and the full checkout are needed for the skill installer, not for ordinary vault use. Do not install software merely to follow this guide. A remote starting point is:

`https://raw.githubusercontent.com/gokul-t/notes-agent/main/docs/vault-setup.md`

Obtain permission to read remote documents and follow linked setup/integration documents as needed. If a local checkout or Python is unavailable, the integration guide describes a manual skill setup; inspect existing files and ask before changing them.

## Another machine

Repeat setup against that machine's own vault and actual paths. This reproduces the workflow, not personal notes, credentials, sync, backups, tool installations, permissions, or exact provider configuration. Do not copy private notes or credentials between machines; follow workplace policy.

Setup/update is deliberate. Routine conversations should read only relevant vault notes, not this guide.
