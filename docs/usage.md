# Usage & Workflows Guide

This guide walks through everyday workflows with **TOW (Tag Ontology for Wiki)** across Claude Code, Codex, and Google Antigravity.

For installation and host setup see [Installation](installation.md). For the full 12-skill table and helper commands see [Reference](reference.md). For runtime conventions read directly by skills, see [Methodology](methodology.md), [Preservation](preservation.md), and [Post-Curation](post-curation.md).

## 1. Invoking Skills Across Hosts

All three supported agent hosts share the same twelve skills and conventions:

| Host | Example Invocation |
| --- | --- |
| **Claude Code** | `/tow:tow-query` |
| **Codex** | Select `tow-query` via `$` or `/skills` |
| **Google Antigravity** | `/tow-query` |

## 2. Setting Up a Vault or Project (`tow-setup`)

- **Vault-only workflow:** Open your Obsidian vault as the workspace and run `tow-setup`. TOW stores vault settings in visible `tow/` (`tow/config.json`, `tow/tag-dictionary.json`) so Obsidian Sync can sync them. You can adopt PARA folders or keep your existing folder structure.
- **Project + connected vault workflow:** Open a coding project as the workspace and run `tow-setup` to connect your personal vault (`$TOW_VAULT` or `~/.tow/config.json`, never written into tracked project files) and optionally initialize `.tow/` project metadata.

## 3. Searching Vault & Project Notes (`tow-query`)

`tow-query` is strictly read-only. It runs a single `tow search` query combining concepts from the tag dictionary (including descendant roll-up and `AND` / `OR` / `NOT`), titles, headings, body text, and frontmatter properties, then opens only the matching notes needed to answer:

```text
Find project notes about RAG by concept or category, excluding superseded
documents. Search both this project and the connected vault, read matching
notes before summarizing, and return source, path, and match reason.
```

## 4. Tagging, Syncing & Preserving Content

- **Tag suggestions (`tow-tag-suggest`):** Recommends concept tags for vault notes or project documents (stored in `.tow/` overlays without editing project files). Applies only the tags you pick.
- **Dictionary sync (`tow-tag-sync`):** Reconciles new tags, aliases, and hierarchy changes with `tow/tag-dictionary.json`, or imports project concepts into the vault dictionary after approval.
- **Formatting & lint checks (`tow-check`):** Audits frontmatter, Markdown, math, code fences, tables, and references. Reports first; optional fixes preserve prose, math/code payloads, and table values verified with `tow verify-body`.
- **Sending project notes to the vault (`tow-send-vault`):** Creates a new vault note from selected project content after explicit approval.

## 5. Optional Post-Curation Workflows

`tow-edit`, `tow-merge`, `tow-ingest`, and `tow-review` are opt-in workflows governed by your own templates and explicit per-case choices. By default, captures and merges move content verbatim without rewriting or discarding prose. See [Post-Curation](post-curation.md) and [Preservation](preservation.md) for exact boundaries.
