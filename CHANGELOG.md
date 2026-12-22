# Changelog

All notable changes to **Tag Ontology Wiki (TOW)** are documented in this file.

## Unreleased

## 0.6.1 — 2026-12-22

### Changed & Performance

- **Same core as the editors:** The helper now runs `tag-ontology` 0.7.0 instead of 0.3.2, the version the Obsidian plugin and the VS Code extension use. Commands, settings and vault files are unchanged; `tow ontology scan --json` additionally lists each note's `links`. The first run downloads the new version from npm.

[Full changelog](https://github.com/tag-ontology/tag-ontology-wiki/compare/v0.6.0...v0.6.1)

## 0.6.0 — 2026-12-08

Makes the project tag dictionary (`.tow/tag-dictionary.json`) the canonical source for project concepts. Existing project dictionaries require no migration.

### Changed & Performance

- **Canonical project tag dictionary:** Project tagging preserves existing `.tow/tag-dictionary.json` entries and adds only missing concepts; shared mode requires newly added concepts to be used by tracked documents.
- **Direct concept editing & lookup precedence:** Edit the dictionary directly to redefine an existing concept; project lookup prefers the project entry when the connected vault defines a concept with the same name.

[Full changelog](https://github.com/tag-ontology/tag-ontology-wiki/compare/v0.5.0...v0.6.0)
