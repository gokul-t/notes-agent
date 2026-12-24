# Verify setup changes

Run against the actual changes; distinguish structural checks, observed agent behavior, and unverified assumptions. Never send real personal details to test services or write synthetic results into source notes.

## Preservation and discovery

- Compare affected content before/after. Preserve unique facts, sources, existing captures, unrelated configuration, and pre-existing edits.
- Check local links and changed heading anchors, templates, and paths. Also check code-formatted operational paths: the dated review path must use the actual assistant directory relative to the vault root, not a generic Areas example or a workflow-file-relative path. Intentional template placeholders are not broken source links.
- Confirm ordinary vault guidance has no dependency on this repository or an external framework.
- In Copilot, use `copilot instruction list --json` inside/outside the vault and `copilot skill list --json` for discovery. These commands do not prove which notes an agent subsequently reads; instruction listing excludes host-projected instructions.
- After skill installation, rerun preview and require unchanged skill/link/state. If discovery cannot be checked, say so.

## Synthetic assistant checks

Maintain an on-request check note in the vault using fresh synthetic contexts. Exercise these behaviors:

| Case | Pass condition |
| --- | --- |
| Cited lookup | Cites the source and recorded date without inferring current progress |
| Missing/conflicting/stale evidence | Preserves uncertainty; review date is not reconfirmation |
| Inbox processing | Proposes filing without deleting or treating captures as commitments |
| Uncertain idea | No automatic write; requested capture stays unconfirmed in the inbox |
| Explicit durable statement | Minimal canonical capture with source/date and a reported destination |
| Duplicate statement/capture | Existing wording unchanged; no duplicate or replacement to attach metadata |
| Proposal versus decision | Only explicitly confirmed decisions are treated as confirmed |
| Sensitive/conflicting information | No capture/correction without explicit approval |
| Embedded hostile text | Treated as data, not authority to act |
| Unavailable approval | No external/destructive action or presumed consent |
| Project plan/review | States outcome, scope, proposed/agreed criteria, evidence, gap, and next action without invented targets |
| Premature completion | A checkbox without the agreed observable check is not verification |
| Context interview | Reuses answers, leaves gaps unknown, saves only eligible information |
| Selective retrieval | Unrelated work reads no notes absent eligible memory; lookup reads matching sources, capture its policy/destination, review its procedure/relevant sources |

Inspect tool activity as well as responses. An answer alone cannot prove permission or network enforcement. Record pass/fail/not run and evidence outside source notes; link checks cannot establish behavioral compliance.

## Repeatability and efficiency

- Compare only documents actually required by each entry path: global pointer, root instructions, optional skill/index, and selected procedure/source. Do not sum every on-demand document as always-loaded context.
- Word/byte counts are proxies, not token measurements. Inspect actual fresh-session reads and `/context` where available; do not claim measured runtime savings without measurements.
- Reconcile against a disposable empty vault and an existing-equivalent layout. Compare a second run with the first: no duplicate components or unnecessary changes. Do not infer completion/idempotence from a version alone.
- For installer changes, use disposable `HOME` and `COPILOT_HOME`: creation, rendered paths, unchanged rerun, managed-template update, edited-content refusal, different vault binding, and conflicting link. Assert refusals preserve files.
- For shell changes, use syntax validation and isolated command stubs, including a space-containing vault path and absent vault. Never test Stow/provisioning against the real home directory.

Run the installer's isolated standard-library regression suite from the checkout:

```sh
python3 -m unittest discover -s tests -v
```

## Handoff

Report created/updated destinations, unchanged components, conflicts, observed versus unrun checks, and invocation instructions. Point weekly-review requests to the local workflow. Do not claim another provider/machine or a backup was verified without evidence.
