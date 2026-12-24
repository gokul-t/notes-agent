# Agent integration

Configure only the chosen provider with explicit approval. Access to the vault, instruction discovery, skill discovery, and actual note retrieval are separate concerns.

## Copilot global pointer

For ordinary conversations to use relevant notes or capture eligible memory, add a concise pointer to `$COPILOT_HOME/copilot-instructions.md`, defaulting to `~/.copilot/copilot-instructions.md`. Determine the actual home first. If unavailable or conflicting, leave it unchanged and report the issue.

Inspect existing content, preserve unrelated guidance, and obtain approval for the exact change. Replace duplicated vault policy only when explicitly authorized; otherwise propose the replacement. Example, substituting the actual local path:

> Skip the vault for unrelated tasks without new durable memory. Otherwise use `<VAULT_ROOT>` for relevant context or explicit useful durable facts/decisions, including from other projects: read `<VAULT_ROOT>/AGENTS.md` and follow its retrieval and memory rules. Read only relevant notes; respect tool permissions and do not preload the vault.

The detailed policy belongs in the vault, not in this global file. A global pointer does not grant filesystem access.

## Optional notes skill

The explicitly invoked skill provides an entry point, not automatic memory capture. [Its template](../templates/SKILL.md) contains placeholders, not personal notes.

With Python 3.9+ and a full checkout, first preview using actual paths:

```sh
python3 setup_skill.py --vault "/absolute/path/to/vault" --index "relative/path/to/assistant/README.md"
```

Inspect the result, obtain approval, then apply:

```sh
python3 setup_skill.py --vault "/absolute/path/to/vault" --index "relative/path/to/assistant/README.md" --apply
```

The installer owns:

- `$COPILOT_HOME/skills/notes-agent/SKILL.md` (default home as above).
- `~/.claude/skills/notes-agent`, a shared skill link used by Claude Code and OpenCode.
- `$COPILOT_HOME/notes-agent/skill-setup.json`, a local vault binding and installed-content hash.

An identical unmanaged skill can be adopted. Managed updates proceed only when installed content still matches the recorded version. A different/locally edited skill, another vault binding, invalid state, or conflicting link stops without overwriting it. Do not delete/reset state to force an update. These protections apply to installer-managed files, not agent-generated vault content.

Without Python/full checkout, render the template manually using actual paths only after inspecting existing skills/links and obtaining approval for changes. Do not install software or alter global permissions. Manual setup does not establish installer-managed state.

Invoke `/notes-agent <request>` in Copilot or Claude Code; OpenCode uses its skill discovery and `@notes-agent` invocation. Preserve this compatibility, but verify discovery with the installed provider rather than claiming it from the shared link alone. Reload skills or start a new session when necessary.

## Launcher

If an `ai` launcher already selects a provider, preserve its aliases, defaults, flags, and local override mechanism unless an approved change is needed. A shared default differing from the effective environment is not itself a defect.

In Copilot, `--add-dir <vault-path>` permits file access and loads that directory's `.github` skills/agents. It does not mean every note is loaded or establish that root `AGENTS.md` was loaded. The global pointer requests relevant retrieval. `/add-dir` is also available interactively; do not save access without approval.

Check quoting for paths with spaces and behavior when the vault is absent using isolated stubs, not a live agent/private startup files. Do not incidentally change autopilot or permission modes.

## Other providers

Keep existing Claude/OpenCode compatibility, but do not write their global configuration by assumption. Their access and instruction-loading rules differ. If ordinary-conversation capture is wanted, establish the provider's supported global mechanism, explain the broader exposure, and obtain approval for a concise vault pointer. If unavailable, capture is limited to conversations where vault guidance is loaded or the skill is invoked.

Do not assume another provider's global settings or remote machine are configured. Follow workplace policy and verify actual discovery where possible.
