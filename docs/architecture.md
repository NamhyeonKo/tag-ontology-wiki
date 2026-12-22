# Architecture

**TOW (`tag-ontology-wiki`)** combines host-agnostic agent skills, canonical runtime policy documents, a zero-dependency Python helper, and the deterministic `tag-ontology` npm CLI.

## Layered Execution Flow

```text
Agent Host (Claude Code · Codex · Google Antigravity)
  │  loads plugin manifest (.claude-plugin/ · .agents/plugins/ · plugin.json)
  ▼
skills/<skill>/SKILL.md
  │  reads canonical runtime contracts directly from docs/:
  │  • docs/methodology.md   (scope, tow search, helper path resolution)
  │  • docs/recipe.md        (optional PARA / classification / ontology recipe)
  │  • docs/preservation.md  (snapshot + verify-body contract)
  │  • docs/post-curation.md (opt-in aftercare boundaries)
  ▼
scripts/tow.py  (Python 3.10+ stdlib only)
  │  • vault & project scope resolution (tow/ vs .tow/ vs ~/.tow/config.json)
  │  • unified `tow search` (concepts + titles + headings + text + properties)
  │  • byte-exact `verify-body` snapshot verification
  │  • classification lint & starter templates
  ▼  npx --yes tag-ontology@0.3.2 … --json
tag-ontology CLI
  │  deterministic note parsing, hierarchy roll-up, dictionary validation & plan/apply
  ▼
Obsidian Vault (tow/)  +  Coding Project (.tow/, source files untouched)
```

## Key Architectural Properties

1. **Deterministic Core + Model Judgment Split:** The LLM interprets user intent, picks candidate concepts, and explains results; deterministic code (`scripts/tow.py` + `tag-ontology` CLI) executes hierarchy roll-ups, boolean `AND`/`OR`/`NOT` matching, and byte-level body verification.
2. **Runtime Documentation as Code:** `docs/methodology.md`, `docs/recipe.md`, `docs/preservation.md`, and `docs/post-curation.md` are read at runtime by skills—keeping their paths stable directly under `docs/` is verified by `tests/test_packaging.py`.
3. **One Search, Few Opens:** `tow-query` runs a single `tow search` query across vault and project scopes and opens only the matched notes needed to answer, avoiding full-vault scanning or embedding pipelines.
4. **Zero Third-Party Python Runtime Dependencies:** `scripts/tow.py` uses only the Python 3.10+ standard library so it runs immediately across macOS, Linux, and Windows hosts without virtualenvs.

For local testing and contributor rules, see [Development](development.md) and [Evaluation](evaluation.md).
