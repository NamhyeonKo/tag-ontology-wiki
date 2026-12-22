# Reference: Skills, Helper CLI & Conventions

Complete skill index and file/helper reference for **TOW (Tag Ontology for Wiki)**. For exact runtime rules read by skills, see [Methodology](methodology.md) and [Recipe](recipe.md).

## All 12 Agent Skills

| Skill | Category | When to Use | Write Behavior |
| --- | --- | --- | --- |
| `tow-setup` | Setup | Set up a vault, connect a vault for project use, or register `.tow/` project metadata | Inspects first; writes only approved `tow/` / `.tow/` or personal connection settings |
| `tow-query` | Search | Find vault and/or project documents by concept, property, tag, folder, or text | Read-only; runs one `tow search` and opens only matched notes described in the answer |
| `tow-send-vault` | Cross-project | Send selected project content to the connected Obsidian vault as a new note | Creates a new note after approval; preserves selected body verbatim by default |
| `tow-tag-suggest` | Tagging | Recommend concept tags for vault notes or project documents | Applies only user-selected additions/removals (`.tow/` overlays for projects) |
| `tow-tag-sync` | Ontology | Reconcile tags with the dictionary, resolve aliases, or import project concepts | Proposes changes first; applies only approved dictionary/tag updates |
| `tow-classify` | Metadata | Register categories, reclassify notes, or convert legacy classification fields | Requires approval for entries/conversions; retroactive edits are a separate choice |
| `tow-check` | Validation | Audit frontmatter, Markdown, math, code, tables, and links | Report-only by default; selected safe syntax fixes preserve body semantics |
| `tow-link` | Linking | Add Obsidian wikilinks at existing title/alias mentions | Approved first mentions only; preserves displayed words |
| `tow-review` | Review | Audit a domain for ownership, duplication, missing hubs, or oversized notes | Read-only until the user selects a specific follow-up workflow |
| `tow-ingest` | Post-curation | File inbox captures or source notes to chosen destinations | Verbatim moves by default; metadata/rewriting/derivation require explicit selection |
| `tow-edit` | Post-curation | Fill empty sections or restructure selected content under your template/rules | Never rewrites prose without explicit rules or user approval |
| `tow-merge` | Post-curation | Merge duplicates, pick a canonical note, or split an oversized note | Verbatim transfer by default; summarizing or discarding requires separate confirmation |

## Architecture & Helper CLI (`scripts/tow.py`)

```text
tag-ontology CLI          dictionary checks, queries, edits, note parsing
      ▲  npx --yes tag-ontology@0.3.2 … --json
scripts/tow.py            vault convention checks, search orchestration, verify-body
      ▲  Claude Code / Codex / Antigravity
your Obsidian vault & coding projects
```

- **Python helper:** `scripts/tow.py` uses Python 3.10+ standard library only (zero third-party runtime dependencies).
- **Core CLI integration:** Delegates note parsing, ontology queries, and dictionary validation/edits to the pinned `tag-ontology` npm CLI (override with `TOW_TAG_ONTOLOGY` for local testing).

## Key Files & Storage Locations

| Path / Variable | Scope | Purpose |
| --- | --- | --- |
| `tow/config.json` | Vault | Vault TOW configuration (visible folder compatible with Obsidian Sync) |
| `tow/tag-dictionary.json` | Vault | Shared SKOS-style concept tag dictionary |
| `.tow/config.json` | Project | Optional project scope (`docs`, `exclude`) |
| `.tow/tag-dictionary.json` | Project | Project-local concept dictionary |
| `.tow/documents.json` | Project | Overlay tags for project documents without editing source files |
| `~/.tow/config.json` / `$TOW_VAULT` | Personal | Local pointer from coding projects to your personal Obsidian vault |

## Canonical Runtime Contracts

- [Vault Conventions & Helper Commands (`methodology.md`)](methodology.md)
- [Optional Organization Recipe (`recipe.md`)](recipe.md)
- [Content Preservation Contract (`preservation.md`)](preservation.md)
- [Optional Post-Curation Rules (`post-curation.md`)](post-curation.md)
- [Evaluation & Verification Limits (`evaluation.md`)](evaluation.md)
