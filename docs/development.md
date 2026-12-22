# Development Guide

This guide covers local development, testing, and skill authoring for **TOW (`tag-ontology-wiki`)**. For pull request and release guidelines, see [CONTRIBUTING.md](../CONTRIBUTING.md).

## Prerequisites

- **Git**
- **Python:** `3.10` or later (runtime helper uses standard library only)
- **[uv](https://docs.astral.sh/uv/getting-started/installation/):** for dev dependencies (`ruff`, `pyright`, `pytest`)
- **Node.js `22.18+`** and `npm`/`npx`: required for real `tag-ontology` CLI integration tests

## Setup & Verification

```bash
git clone https://github.com/tag-ontology/tag-ontology-wiki.git
cd tag-ontology-wiki
uv sync --locked
uv run ruff check
uv run ruff format --check
uv run pyright
uv run pytest
```

### Real `tag-ontology` CLI Integration Tests

Integration tests are opt-in via `TOW_TAG_ONTOLOGY`:

```bash
# Against the pinned npm CLI
TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.7.0" uv run pytest

# Or against a local tag-ontology build
TOW_TAG_ONTOLOGY="node /absolute/path/to/tag-ontology/packages/tag-ontology/dist/cli/main.js" uv run pytest
```

All tests copy `tests/fixtures/vault` into temporary directories—never point tests at a personal Obsidian vault.

## Repository Layout

| Path | Responsibility |
| --- | --- |
| `skills/` | All 12 `SKILL.md` definitions and skill assets |
| `scripts/` | Python standard-library helper (`scripts/tow.py`) and starter templates |
| `docs/methodology.md`, `recipe.md`, `preservation.md`, `post-curation.md` | **Runtime skill inputs** — keep paths and relative links stable |
| `docs/installation.md`, `usage.md`, `reference.md`, `development.md` | Human-facing standardized documentation |
| `readme/` | Reader translations of `README.md` (`ko`, `zh-CN`, `zh-TW`, `ja`, `es`, `fr`) |
| `tests/` | Unit, packaging, documentation, and CLI integration tests |
| `plugin.json`, `.claude-plugin/`, `.antigravity-plugin/`, `.agents/plugins/` | Host plugin and marketplace manifests |

## Important Contributor Constraints

- **Keep runtime doc paths stable:** Skills read `docs/methodology.md`, `docs/recipe.md`, `docs/preservation.md`, and `docs/post-curation.md` directly at runtime; `methodology.md` resolves the plugin root relative to `docs/`.
- **Keep README editions in sync:** `tests/test_documentation.py` verifies that all `readme/README.<lang>.md` editions keep exact install/update commands, skill tables, and valid relative links.
- **Verify skill behavior on synthetic fixtures:** Automated Python checks do not prove an LLM follows prompt rules; follow [Evaluation](evaluation.md) and [Preservation Evaluation](preservation-evaluation.md) when modifying skill instructions.
