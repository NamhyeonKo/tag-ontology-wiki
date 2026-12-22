# Frequently Asked Questions (FAQ)

## Do I have to use PARA folders or frontmatter to use TOW?

No. PARA folders (`Projects`, `Areas`, `Resources`, `Archives`), classification fields (`category`, `type`, `status`, `kind`), and the concept tag ontology are three independently selectable layers. `tow-query` works on existing vault layouts, including notes with no frontmatter at all.

## Does TOW rewrite, summarize, or reorganize my notes automatically?

No. Ordinary maintenance workflows (`tow-check`, `tow-tag-suggest`, `tow-tag-sync`, `tow-classify`, `tow-link`) preserve your prose, math/code payloads, and table values—verified via snapshots and `tow verify-body`. Optional post-curation skills (`tow-edit`, `tow-merge`, `tow-ingest`, `tow-review`) move content verbatim by default and only modify or discard content under explicit user choices and templates. See [Preservation](preservation.md) and [Post-Curation](post-curation.md).

## Does TOW send my vault to a hosted server?

No. TOW has no hosted backend. Everything runs locally through your chosen agent host (Claude Code, Codex, or Antigravity), which controls file permissions and processes only the notes opened under your scoped request.

## Why does TOW store vault files in `tow/` but project files in `.tow/`?

Obsidian Sync does not sync hidden dot-folders other than `.obsidian`, so vault-side TOW files live in visible `tow/`. Code repositories use `.tow/` to stay out of the way of project files and keep project documents unedited.

## What is the difference between `tow lint` and `tow-check`?

`tow lint` is the deterministic helper check for adopted TOW classification fields and tag counts. The `tow-check` skill runs `lint` plus a note-by-note review of Markdown, math, code fences, tables, and references.

## Can I use TOW alongside the Obsidian plugin and VS Code extension?

Yes—that is the core design of the Tag Ontology ecosystem. All three tools read and govern the exact same `tow/tag-dictionary.json` / `.tow/tag-dictionary.json` file.
