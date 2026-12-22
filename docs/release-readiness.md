# Release readiness for TOW 0.6.1

## Release scope (0.6.1)

- Pin `tag-ontology@0.7.0`, the version the Obsidian plugin and the VS Code extension use. The previous pin was 0.3.2.
- Set the Python project, host manifests, lockfile, README editions and installation guides to 0.6.1. The README headers had stayed at 0.5.10; a test now compares every edition with the manifest version. Skills, settings and vault files are unchanged.

## Candidate verification (0.6.1) — 2026-12-22

- Ruff lint and format checks and strict Pyright passed.
- All 420 tests passed with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.7.0"`, including the 10 real CLI integration tests.
- On a copy of the fixture vault, three `tow search` queries, `tow ontology check --json` and `tow ontology usage --json` gave byte-identical output and equal exit codes with 0.3.2 and 0.7.0.
- Skill scenarios were not run on any host. The two-host search evaluation does not apply because `tow search` and `tow-query` are unchanged.

---

## Historical release readiness for TOW 0.6.0

### Release scope (0.6.0)

- The project owns its canonical `.tow/tag-dictionary.json`. Tagging preserves existing entries and adds only missing concepts. Shared mode applies its tracked-document requirement to new concepts. Edit the dictionary directly to redefine an existing concept.
- Project lookup prefers the project entry when the vault has a concept with the same name. Existing dictionaries require no migration. [PR #56](https://github.com/tag-ontology/tag-ontology-wiki/pull/56)
- Set the Python project, host manifests, lockfile, and installation guide to 0.6.0. Keep the `tag-ontology@0.3.2` pin. The README editions describe project metadata and tagging at a level that still applies to the canonical dictionary.

### Candidate verification (0.6.0) — 2026-12-08

- Ruff lint and format checks and strict Pyright passed. The default pytest run had 409 passed and 10 real CLI tests skipped.
- All 419 tests passed with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.3.2"`, including the 10 real CLI integration tests.
- Packaging passed all 13 tests with `uv run pytest tests/test_packaging.py -v`.
- Skill scenarios were not run on any host. The two-host search evaluation does not apply because `tow search` and `tow-query` are unchanged.

---

## Historical release readiness for TOW 0.5.10

### Release scope (0.5.10)

- `tow-review`, `tow-link`, `tow-merge` and `tow-ingest` name one `tow search` query with an example for their step. In 0.5.9 they only pointed to the shared search policy, and models that did not open the conventions searched with grep or find.
- `tow lookup` lists a current project without `.tow/config.json` under `unavailable`, like `tow search`.
- CONTRIBUTING lists three model checks for releases that change `tow search` or `tow-query`.
- README editions say the four skills use the same `tow search`. Pin `tag-ontology@0.3.2` (published: `add` writes `facet` after `related`); update host manifests, Python metadata, lockfile, README editions and the installation guide to 0.5.10.

### Candidate verification (0.5.10) — 2026-11-12

- Local checks: Ruff lint/format and strict Pyright pass; `pytest` 403 passed with 10 real-CLI tests skipped; all 413 pass with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.3.2"`.
- Installed 0.5.9 on Claude Code, Codex and Antigravity matched `main` byte for byte. Installed-skill runs of five skills on all three hosts stopped for approval and wrote nothing (vault copies). Flash and Sonnet used grep or find in the four skills above; Luna used `tow search`.
- With the candidate skills, Gemini 3.8 Flash used `tow search` in all four (`category:ai/rag`, `"Knowledge Graph" OR "지식그래프" OR "KG"`, `text:"[[Graph RAG" OR text:"[[Light RAG"`, `"GraphRAG" OR "Leiden" OR "HNSW"`); its link run still opened an excluded `archive/` note when locating mentions.
- Not run: Claude Sonnet 5.5 on the candidate skills (quota exhausted), and installed-host checks after release.

---

## Historical release readiness: TOW 0.5.9

### Release scope (0.5.9)

- Every `tow search` warning carries the same `retry`, with all repairs applied. In 0.5.8 each `unknown-tag` warning fixed only its own tag, so a query with two misspelled tags had no retry that ran clean as-is.
- From a project without `.tow/config.json`, `tow search` lists it under `unavailable` (only the vault was searched) instead of skipping it silently; `tow-query` covers it with host file search when the request includes the project.
- Update `tow-query` and the conventions; update host manifests, Python metadata, lockfile, README editions and the installation guide to 0.5.9. Keep `tag-ontology@0.3.1` pinned.

### Candidate verification (0.5.9) — 2026-11-12

- Local checks: Ruff lint/format and strict Pyright pass; `pytest` 403 passed with 10 real-CLI tests skipped.
- On the maintainer's vault from an unregistered project: `tag:#ontolgy OR tag:#second-brian` gives two warnings with the same `retry`, `tag:ontology OR tag:second-brain`, which runs with no warning and finds the note; the project is listed under `unavailable`. Run inside the vault, nothing is added.
- Model-backed runs (see [evaluation](evaluation.md)): Flash, Luna and Sonnet each ran the shared `retry` as-is (32–61 s); Sonnet reported the unregistered project from `unavailable` with the right reason.
- Not run: installed-host checks after release.

---

## Historical release readiness: TOW 0.5.8

### Release scope (0.5.8)

- `tow search` accepts Obsidian's `tag:#x` form: a leading `#` in a `tag:` value is dropped, so `tag:#ontology` searches the tag `ontology` and `query.interpreted` shows `tag:ontology`. In 0.5.7 it was an unknown tag whose `retry` searched the word `#ontology`.
- An unknown tag gets its similar tags from one `tag-ontology suggest` run; the CLI shortens the term itself (tag-ontology 0.3.1). In 0.5.7 the helper ran the CLI once per shortened prefix.
- `tow-query` no longer tells agents to consult the tag dictionary before searching: `tow search` resolves tags and answers unknown ones, so the dictionary is not opened or grepped; `tow ontology show` is used only for broader concepts the user asks about.
- Pin `tag-ontology@0.3.1` (published); update host manifests, Python metadata, lockfile, README editions and the installation guide.

### Candidate verification (0.5.8) — 2026-11-12

- Local checks: Ruff lint/format and strict Pyright pass; `pytest` 401 passed with 10 real-CLI tests skipped; all 411 pass with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.3.1"`.
- On the maintainer's vault with the published CLI, run from outside the vault: `tag:#ontology` and `tag:=#ontology` find the same note as `tag:ontology` with no warning and `query.interpreted` `tag:ontology` (0.5.7: no match, 4.1 s); `tag:ontolgy` suggests `ontology` in 1.0 s (0.5.7: 2.1 s); a 20-character misspelling still suggests `ontology` in 0.9 s.
- Not run: model-backed runs (the skill change removes one instruction) and installed-host checks after release.

---

## Historical release readiness: TOW 0.5.7

### Release scope (0.5.7)

- New `tow search "<query>"`: one query over concepts (tags, aliases, narrower tags), titles, headings, body text, paths and TOW fields (`category:`, `type:`, `status:`, `kind:`), with `source:vault`/`source:project`; space = AND, `OR`, `-` = NOT, `( )` groups, `"…"` phrases. It applies the configured scope, project archives and Git ignore rules itself (`git ls-files` inside a Git repository; no `.gitignore` outside one; body and heading search skipped when the vault is a Git repository and `git` is missing).
- Malformed queries never fail: `query.interpreted` shows what ran, and every warning carries a `retry` query that runs as-is (a fixed point). An unknown tag gets similar dictionary tags (through `tag-ontology suggest`, shortening the term when needed) and a `retry` with the closest tag or the plain word.
- `tow lookup` and `tow find` are shortcuts over the same code with unchanged output; a query starting with `-` works without `--`.
- `tow-query` runs one `tow search`, follows `retry` when the interpretation differs from the intent, and uses host file search only for what the helper reports as unavailable.
- `tow config` no longer reads the plugin's `manifest.json` or copies its discovery order; it warns only about an explicit custom plugin dictionary path that differs from TOW's.
- `facet` is set in the draft of a changes file (tag-ontology 0.3.0).
- Pin `tag-ontology@0.3.0` (published); update host manifests, Python metadata, lockfile, README editions and the installation guide.

### Candidate verification (0.5.7) — 2026-11-12

- Local checks: Ruff lint/format and strict Pyright pass; `pytest` 397 passed with 10 real-CLI tests skipped; all pass with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.3.0"`.
- On the maintainer's vault with the published CLI: intersection, union, exclusion, field and phrase queries answer in one to two seconds; `(tag:rag OR title:graph` repairs to `tag:rag OR title:graph`; `tag:ontolgy` suggests `ontology` with `retry: tag:ontology`; `tow find ai --type resource` returns the same 121 paths as 0.5.6; ignored files and project archives are never candidates.
- Model-backed runs (counts in [evaluation](evaluation.md)): Gemini 3.8 Flash 104 s, GPT-6 Luna 399 s (0.5.6: 508 s), Claude Sonnet 5.5 35 s (0.5.6: 58 s); all used `tow search`, stayed in scope and opened five notes; Flash handled a malformed query from its warning.
- Not run: installed-host checks after release.

---

## Historical release readiness: TOW 0.5.6

### Release scope (0.5.6)

- `tow-query` looks up concepts first: before any text search it runs `tow lookup` for likely concepts when the vault has a tag dictionary; an empty result or a missing dictionary leads to text search, not to "no matches".
- `tow-query` lists matches first (title, path, source, reason) and, for a topic request, opens at most five notes; a specific recollection is opened until confirmed, and every note reported as meeting a predicate is checked. Text search lists file names first and stays in the configured scope folders, never `tow/` or `.tow/`.
- `tow-query` searches only the vault or only the project when the user names one, and reads the category manual only for category conditions.
- Every skill says that `tow` is `scripts/tow.py` two directories above the skill file, run by absolute path.
- The shared search policy in the conventions is a general rule (scope, concept lookup or scoped file search, verify what you report); how many notes to open is each skill's own rule. `tow-link`, `tow-merge`, `tow-ingest` and `tow-review` call it "the shared search policy".
- The helper turns npm's fetch retries off (unless the user set them) and explains an npm network failure, so a sandbox without network fails in about a second instead of a minute.
- README editions describe the lookup-first search order; update host manifests, Python metadata, lockfile and README editions to 0.5.6. Keep `tag-ontology@0.2.0` pinned.

### Candidate verification (0.5.6) — 2026-11-11

- Local checks on Python 3.13 with Node.js 22: Ruff lint/format and strict Pyright passed; `pytest` passed 342 tests with 9 real-CLI tests skipped, and all 351 passed with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.2.0"`.
- Under `codex sandbox` (no network), `tow lookup ontology` returned in under a second with the network hint under `unavailable` (0.5.5: 70 s).
- Model-backed runs on the maintainer's vault (counts in [evaluation](evaluation.md)): against the 0.5.5 skill on Codex (`gpt-6-luna`, `xhigh`), the candidate used 34 instead of 74 commands and opened 5 instead of 22 notes. Gemini 3.8 Flash (medium), GPT-6 Luna (xhigh) and Claude Sonnet 5.5 (medium) each looked up concepts first, opened five notes and stayed in the PARA folders (Flash and Sonnet after step 4 named the scope folders).
- Not run: installed-host checks after the release. No tag, release or publication is made by these candidate checks.

---

## Historical release readiness: TOW 0.5.5

### Release scope (0.5.5)

- `tow connect <vault>` previews a vault with a visible `tow/` folder instead of refusing it as "not a TOW vault"; the preview now uses the same layout check as `--apply`.
- `tow project init` writes `.tow/.gitignore` instead of appending to Git's `info/exclude`: `*` in local mode, `documents.local.json` in shared mode. The project's own `.gitignore` and Git's exclude files are not edited. Replacing `*` with `documents.local.json` switches a project to shared mode; projects set up before 0.5.5 keep their `info/exclude` entry. A shared project's `documents.local.json` rule now travels with the repository, so a fresh clone can tag untracked documents without local setup.
- Update the conventions, the installation guide and `tow-setup`; update host manifests, Python metadata, lockfile and README editions to 0.5.5. Keep `tag-ontology@0.2.0` pinned.

### Candidate verification (0.5.5) — 2026-11-11

- Local checks on Python 3.13 with Node.js 22: Ruff lint/format and strict Pyright passed; `pytest` passed 336 tests with 9 real-CLI tests skipped, and all 345 passed with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.2.0"`.
- Against a real vault with a visible `tow/` folder, `tow connect <vault>` previewed `would connect not connected → <vault>` (0.5.4 refused it); nothing was written.
- In fresh Git repositories with that vault connected, `project init --mode local --apply` left `git status` empty, and `--mode shared --apply` showed every `.tow/` file, including `.tow/.gitignore`, as committable while `documents.local.json` stayed ignored.
- Not run: model-backed skill application and installed-host checks for the changed `tow-setup` text. No tag, release or publication is made by these candidate checks.

---

## Historical release readiness: TOW 0.5.4

### Release scope (0.5.4)

- Stop an empty default search scope (`"scope": "para"` with no PARA folder) from giving false or silent results: pathless `ontology usage` exits 2, `lookup` lists the vault under `unavailable`, and `lint` prints `no notes checked`.
- Add `init --scope {para,vault}` and `migrate --scope {para,vault}` so a vault that keeps its own folders, such as one used only with the Tag Ontology plugin, gets `"scope": "vault"` without hand-editing JSON. Existing config files are never rewritten.
- Name the fix for the vault's layout in every empty-scope warning; update `tow-setup`, `tow-tag-sync`, `tow-query`, the conventions and the installation guide.
- Name the allowed folders and the config change in the `tow send` destination error; state the limit in `tow-send-vault` and the installation guide. The accepted destinations are unchanged.
- After a migration that copied files, say that the kept originals no longer change and how to remove them.
- Say Tag Ontology plugin "0.10.1 or later" in helper messages, `tow-setup` and the installation guide; describe `tow find` in `tow-query`.
- Move the TOW recipe (§1–6) verbatim from `docs/methodology.md` to `docs/recipe.md`, so the conventions every skill reads drop from 41 KB to 20 KB; only the seven skills that apply the recipe link it.
- Narrow the `tow-edit`, `tow-ingest`, `tow-merge` and `tow-review` descriptions to their default result (question, plan or read-only report); `tow-edit` drops the "edit this note" trigger.
- State that agents write the tag dictionary only through `tow ontology plan`/`apply`, that the plugin's sidebar editor keeps the same layout, and that `facet` is set in the plugin's edit form (0.11.0 or later) or in the file; the installation guide points to the plugin's “Kebab-case tag names” setting.
- Update host manifests, Python metadata, lockfile and README editions to 0.5.4. Keep `tag-ontology@0.2.0` pinned.

### Candidate verification (0.5.4) — 2026-11-11

- Local checks on Python 3.13 with Node.js 22: Ruff lint/format and strict Pyright passed; `pytest` passed 335 tests with 9 real-CLI tests skipped, and all 344 passed with `TOW_TAG_ONTOLOGY="npx --yes tag-ontology@0.2.0"`.
- Helper scenario on a copy of the Tag Ontology plugin's sample vault (root `Tag-Dictionary.json`, six notes under `Notes/`): before migration, `ontology usage` exited 2 and `lookup python` exited 1 with the vault under `unavailable`; after `migrate --scope vault --apply`, `usage` scanned six notes and `lookup python` returned `Notes/Python basics.md`.
- After the recipe split, description and dictionary-writer changes, the same checks passed again (335 passed with 9 skipped; 344 with the real CLI), and every relative link in the conventions, recipe and skills resolves.
- Not run: model-backed skill application and installed-host checks for the changed skill text. No tag, release or publication is made by these candidate checks.

---

## Historical release readiness: TOW 0.5.3

### Release scope (0.5.3)

- Carry legacy Markdown rule-document bodies into `tow/tags.md` and `tow/categories.md` across legacy, dot and existing tow layouts.
- Verify Markdown body containment before `--remove-legacy` deletes originals, and explain old-note link updates.
- Keep an existing `tow/` dictionary when its legacy source is missing instead of conflicting with an empty replacement.
- Update host manifests, Python metadata, lockfile and README editions to 0.5.3.

### Candidate verification (0.5.3) — pending

Run all required local checks and CLI integration tests before recording candidate results. No tag, release or publication is made by these candidate checks.

---

## Historical release readiness: TOW 0.5.2

### Release scope (0.5.2)

- Move vault configuration, dictionaries and rule manuals to visible `tow/`; retain project `.tow/` metadata and user `~/.tow/` connections.
- Keep older `.tow/` and legacy vaults readable; provide preview-first migration and verified, separately approved removal.
- Update Obsidian Sync guidance and require Tag Ontology plugin 0.10.1 on every device before migration/removal.
- Center the title, badges and language links in all README editions; update manifests, Python metadata and lockfile to 0.5.2. Keep `tag-ontology@0.2.0` pinned.

### Release order (0.5.2)

1. Release Tag Ontology plugin 0.10.1 from its engine repository first.
2. Verify and release TOW 0.5.2 only after plugin 0.10.1 is available.
3. Users update the plugin on every device before migrating vault files; legacy removal remains separately opt-in.

### Candidate verification (0.5.2) — pending

Run the full local checks, CLI integration tests, and final-commit archive validation before recording candidate results. Model-backed skill application, installed-host checks, post-merge CI, and publication remain separate gates. No 0.5.2 release, tag, or publication is made by these candidate checks.

---

## Historical release readiness: TOW 0.5.1

### Release scope (0.5.1)

- Fix vault resolution so the nearest vault wins over personal connections, and treat the plugin's empty root dictionary starter as a non-legacy marker.
- Correct initialization, migration reporting/removal, lookup, atomic-write fallback, and project Git/status edge cases; restore Markdown dictionary synonym guidance.
- Advance the host manifests, Python project, lockfile, and README editions to 0.5.1. Keep the pinned `tag-ontology@0.2.0`.
- Obsidian Sync users: do not run `tow migrate` yet; Sync does not carry a vault's `.tow/` folder to other devices.

### Candidate verification (0.5.1) — 2026-11-06

- Final committed candidate checks: `uv run ruff check` passed; `uv run ruff format --check` reported 62 files already formatted; `uv run pyright` reported 0 errors, warnings, or informations.
- `uv run pytest`: 284 passed, 9 skipped. The exact local-engine integration command passed all 9 tests. `uv lock --check` and committed-diff whitespace checks passed; documentation parity/link checks passed in the full suite.
- Model-backed skill application, installed-host checks, post-merge CI, and publication remain separate gates. The 0.5.1 release archive must be built from its committed candidate; no tag, release, or publication was made here.

---

## Historical release readiness: TOW 0.5.0

## Release order and hand-off

1. Publish `tag-ontology` 0.2.0 to npm before merging or releasing TOW 0.5.0. TOW's pinned integration job depends on that package being available.
2. Promote and release TOW 0.5.0 only after the dependency is published and the candidate checks pass. This documentation task does not run the release workflow, create tags, publish a marketplace package, or push changes.
3. Users migrating a legacy vault must update the Tag Ontology Obsidian plugin to 0.10.0 before running `tow migrate`, so the plugin recognizes `.tow/tag-dictionary.json`.

### Release scope (0.5.0)

- Add cross-project query, project metadata, personal vault connections, and approved send-to-vault workflows; move vault config and dictionaries into `.tow/` while retaining legacy compatibility.
- Keep the exact `tag-ontology@0.2.0` pin and advance all host manifests, the Python project, lockfile and README editions to 0.5.0 so native plugin updates can fetch this package.
- Preserve the existing skill names, paths, approval gates and content-preservation contract. Project tagging writes `.tow/` metadata without editing project documents.

## Candidate verification (0.5.0) — pending

The maintainer runs the release-candidate checks at release time and records their actual results here. **Status: pending; no 0.5.0 release-candidate results are recorded in this historical section.** Record the final local test, lint, format, type-check, lockfile and documentation-link results after running those checks.

Model-backed skill application, installed-host checks, post-merge CI and publication are separate release gates; do not infer those results from local checks.

---

## Historical verification: TOW 0.4.2

Checked on 2026-11-04 before promotion through `dev` to `main`. This patch moved the pinned `tag-ontology` CLI to 0.1.3 and changed how the tag skills treat a broader tag that sits next to its narrower tag. Skill names, paths, approval gates and the preservation contract were unchanged.

### Release scope

- Pin the default executable, CI and current install/contributing/README instructions to `npx --yes tag-ontology@0.1.3`, the published npm `latest` (engines `node >=22.18`, matching TOW's Node.js requirement). In 0.1.3, `usage` reports `redundant` as a structural review candidate that `--strict` does not fail on, and it also treats a single word of the file name as the title concept. Its `scan` text output also lists `description`, `aliases` and all headings. TOW doesn't publish the npm package.
- `docs/methodology.md` §3/§6: a narrower tag alone no longer removes its broader tag; both stay when the note explains each directly (rule "Broader and narrower tags together").
- `tow-tag-sync` reviews each `redundant` pair with exact-path `scan --json` and proposes a drop candidate only for background use. `tow-tag-suggest` recommends a broader concept next to its narrower one when the note explains it directly ([#20](https://github.com/tag-ontology/tag-ontology-wiki/pull/20)).

### Candidate verification

- Fresh full suite: **112 passed**, including all six integration tests against published `tag-ontology@0.1.3`; synthetic vaults only. The new integration test fails against 0.1.2 (`--strict` exits 1), so it checks the pinned behavior.
- Ruff lint/format, strict Pyright and `uv sync --locked` passed. `npx --yes tag-ontology@0.1.3 --version` printed `0.1.3`.
- Not run: a fresh agent applying the updated tag skills to the evaluation scenarios, and installed-host checks. Dev/main CI and the GitHub release are recorded as they complete.
- The draft release was created by the Release workflow from reviewed main commit `8d32996`. Locally, its script reproduced byte-identical archives to a manual build of that commit, and `claude plugin validate --strict` (Claude Code 2.1.318) passed on the portable archive.

---

## Historical verification: TOW 0.4.1

Checked on 2026-11-03 before promotion through `dev` to `main`. This patch prepares the public documentation and contribution workflow without changing skills or their canonical runtime guidance.

### Release scope

- Keep English `README.md` at the root and publish six reader translations under `readme/`: Korean, Simplified/Traditional Chinese, Japanese, Spanish, and French.
- Document native install/update commands, installed-version checks, and troubleshooting for Claude Code, Codex, and Antigravity.
- Add `CONTRIBUTING.md` and focused GitHub issue/PR templates. Retire the separate Korean installation guide; every README uses the same detailed English guides.
- Keep `docs/methodology.md`, `docs/preservation.md`, `docs/post-curation.md`, all skill files, and the Python helper unchanged. Do not create translated `docs/` trees or widen skill discovery.
- Advance all host manifests, the Python project, and lockfile to 0.4.1 so native plugin updates can fetch this package. The separate `tag-ontology` npm package remains at the pinned 0.1.2; it is not published by this release.

### Candidate verification

- Fresh full suite: **110 passed**, including all five integration tests against published `tag-ontology@0.1.2`; synthetic vaults only.
- Ruff lint/format and strict Pyright passed. Documentation tests check translation command/skill-list parity and repository-local links.
- Final-commit archive validation, dev/main CI, release assets, and post-publication installed-host checks are recorded in the GitHub release as they complete. Candidate checks alone do not establish those results.

---

## Historical verification: TOW 0.4.0

Checked on 2026-11-03 before promotion through `dev` to `main`. This release manages documents inside the Obsidian vault opened as the agent host's workspace. It retains all eleven skill names and targets Claude Code, Codex and Google Antigravity.

### Release scope

- Search existing vault notes with CLI-first retrieval and scoped file fallback; custom layouts and notes without frontmatter remain supported.
- Keep PARA, TOW classification and tag ontology independently optional. Setup uses the user's choice and never migrates notes automatically.
- Preserve prose, math/code payloads and table values/order during selected metadata/format maintenance. Metadata-only changes use independent originals and `tow verify-body`.
- Keep body aftercare under explicit selected operations and the user's templates/rules. A review or formatting request does not generate or rewrite filled prose.
- Correct existing CLI coverage guidance: ontology usage/show read the configured scope minus exclusions and include both frontmatter/body tags; selected usage paths and show output flags do not narrow every read. Dictionary apply does not edit notes.
- Reject dictionary paths ending in `/` before initialization writes; a malformed file path must not create a dictionary directory. The four regression cases failed before the fix and passed afterward.
- Keep `docs/superpowers/` local-only and excluded from tracked release contents. This release does not add persistent personal-vault connections, external-project authoring or a new retrieval/formatting backend. No Git history rewrite is included.

### Candidate verification

- Fresh full suite: **108 passed**, including five published `tag-ontology@0.1.2` integration tests and four dictionary-path regression cases, in 11.51 seconds. Synthetic copies only; no user vault was used.
- Ruff lint passed; Ruff format check reported 44 files already formatted; strict Pyright reported zero errors/warnings.
- All three host manifests, Python project and lockfile agree on **0.4.0**. Relative package links and tracked-file exclusion of local planning passed.
- Review, final-commit archive validation, post-merge CI and publication are recorded in the GitHub release. The candidate test result alone is not a native Obsidian/GUI or new installed-host functional result.

See [preservation evaluation](preservation-evaluation.md) and [vault compatibility review](vault-compatibility-review.md) for the synthetic skill observations, retained failures and limits. Release archives follow the portable/native manifest projection below, using the 0.4.0 final commit and filenames. Official-directory submissions and the separate tag-ontology npm package are outside this release.

---

## Historical verification: TOW 0.1.1 candidate

Checked on 2026-11-02 before main promotion. This is a verification record, not a directory-approval claim. The GitHub release records the final publication and post-promotion installation checks.

### Functional checks

| Gate | Result |
| --- | --- |
| Codex query and all three editing workflows | Passed on installed 0.1.0 runtime `33f09ab`; exact deltas and approval-phase hashes independently checked |
| Antigravity query and all three editing workflows | Passed; sync needed normal scoped host permission retries |
| Claude installed query | Passed on native-updated 0.1.1 after the account reset; installed helper used, both exact notes read, count 2, all 11 fixture files unchanged |
| User vaults | Not used; each scenario had an independent synthetic copy |

See [evaluation](evaluation.md) for scenarios, preserved boundaries, versions, and runtime failures. Model-backed tests are individual observations, not a statistical reliability benchmark.

### Candidate changes

- Raise all manifests and Python project metadata from 0.1.0 to 0.1.1. An observed `claude plugin update` kept the older installed copy when both versions were 0.1.0. Native reinstall confirmed the new conventions loaded. Versioned releases must advance so an ordinary update can fetch them. [Claude release guidance](https://code.claude.com/docs/en/plugins/publish).
- Pin the default executable to `npx --yes tag-ontology@0.1.2`, which is the package used in the successful integration and editing checks. This supersedes the earlier 0.1 minor-range choice for public distribution. Exact registry versions are required by the [Anthropic pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist). The explicit `TOW_TAG_ONTOLOGY` override remains available.
- Declare OpenAI's `requires_local_executor: true`, include listing text and a shared 512-pixel PNG, and keep TOW skills-only. A local vault and Python/npm execution are required. [Desktop-only skills submission](https://developers.openai.com/plugins/deploy/desktop-only), [listing metadata](https://developers.openai.com/plugins/deploy/submission).
- Add an Antigravity-specific manifest for its display name, logo, and starter prompts while sharing every skill and helper. [Antigravity authoring requirements](https://antigravity.google/docs/build-plugins).

### Distribution artifacts

The [Release workflow](../.github/workflows/release.yml) automates this procedure. Run it manually with the version, the reviewed commit, a title and the notes. [`release_assets.py`](../.github/scripts/release_assets.py) refuses a commit whose manifests and Python project declare another version. It builds both archives below and checks their integrity, helper mode, symlinks and native root manifest, then writes `SHA256SUMS`. The workflow attaches all three to a **draft** release targeting that commit; publishing the draft creates its `v<version>` tag. It refuses an existing release or tag. Host validators (`claude plugin validate --strict`, `agy plugin validate --strict`) still run outside it.

Keep archives outside the repository; a bundled ZIP would itself be an extra binary for directory review. Export committed files with executable modes preserved:

```bash
git archive --format=zip --prefix=tow/ HEAD > /absolute/output/tow-0.1.1.zip
```

The portable/Claude archive includes root `plugin.json` and the host overlays. For the Antigravity archive, replace `tow/plugin.json` with the contents of `tow/.antigravity-plugin/plugin.json`, omit the nested overlay copy, and preserve every other ZIP entry and its metadata. The native manifest then sits at the canonical root location without duplicating any skill source. Validate the extracted archive with `agy plugin validate --strict <extracted/tow>`.

Antigravity CLI 1.4.12 warns when a root manifest is shadowed by its native overlay; `--strict` rejects that warning. This is why its public artifact contains one native root manifest. Direct GitHub installation still selects the native overlay, but is not the strict public-artifact check. No warning is suppressed and no validator flag is bypassed.

### Candidate checks completed

- Full suite: 51 passed against `tag-ontology` 0.1.2; Ruff lint/format and Pyright strict passed.
- Claude Code 2.1.310 validated the portable archive in strict mode with no icon warning.
- Antigravity CLI 1.4.12 validated the normalized native archive in strict JSON mode: four skills, no findings.
- Codex CLI 0.159.2 installed and enabled candidate 0.1.1; Antigravity installed candidate 0.1.1 with the four expected skills.
- Claude's ordinary native update advanced 0.1.0 to 0.1.1 after `dev` merge `5db6477`; the fresh installed query passed with no permission denials. Earlier quota-blocked and evaluator-denied attempts remain documented in the evaluation record.
- ZIP integrity, complete skill/reference assets, file-count/size bounds, absence of development caches/symlinks, and executable mode on `scripts/tow.py` were checked. Archives stay outside the repository.
- These are local candidate/artifact checks. Authenticated portal scans and post-promotion `main` installs are separate gates below.

### Main release gate

At this pre-promotion snapshot, `main` was the initial repository commit `b9fe178`; tested implementation work was on `dev`. The README install commands intentionally keep the default/main source. The Claude functional gate is now clear. Promote through a reviewed `dev` to `main` PR, then test those exact default-branch install commands. Do not repair release documentation directly on `main`.

A release should identify the final reviewed commit, attach the checked archives, and record post-merge CI and default-branch installation results. Local archive checks alone do not prove installation from a branch that has not been promoted.

### Public-directory gate

| Destination | Concrete next check |
| --- | --- |
| Own public GitHub marketplace | Main promotion and default-branch installation; no central listing form is required for the repository catalog |
| OpenAI directory | Upload the skills-only desktop archive, choose the submitting verified developer identity, and inspect portal metadata/skill scans before submission |
| Anthropic directory | Validate the repository in `claude.ai/directory/manage`, confirm the connected account's repository write access, and inspect directory findings |
| Antigravity Marketplace | Validate the native archive strictly, then provide it with the public repository through the official partner intake process |

These are different distribution paths. The [Claude directory process](https://code.claude.com/docs/en/plugins/publish) does not grant a listing in `claude-plugins-official`; official-marketplace placement uses Anthropic partner contact. The [OpenAI submission process](https://developers.openai.com/plugins/deploy/submission) requires publishing identity/access and portal checks. Antigravity links its [partner intake form](https://forms.gle/2EX5RFYPoJe1UgxR9) from the authoring guide.

This session could not access authenticated portals: computer-use inventory returned no browsers, with `The browser access host is unavailable` and native pipe startup failure. Portal access, name availability, verified publishing identity, linked GitHub access, automated directory scans, and review decisions therefore remain unverified. Do not infer account permissions from local CLI authentication, and do not claim a registration from a locally valid package.

### Ready-to-review listing data

- Product: **TOW**; identifier `tow`; candidate 0.1.1; category Productivity; publisher field `NamhyeonKo` (the existing public repository author, subject to the portal's verified identity).
- Subtitle: **Tag-first wiki for your notes**.
- Purpose: search/check local Obsidian notes, suggest concept tags, and reconcile the dictionary after the user's selection/approval.
- Requirements: local vault access, Python 3.10+, Node.js 22.18+, and the pinned npm CLI.
- Data behavior: the agent host processes the notes it opens; TOW has no hosted backend. npm fetches the CLI. File access and any elevated command approval remain controlled by the host.
- Source/website: `https://github.com/tag-ontology/tag-ontology-wiki`; support: the repository's Issues page; license Apache-2.0.
- Artwork: `assets/icon.png` (512x512 PNG) and editable `assets/icon.svg`.
- No MCP server, hooks, embedded credentials, demo account, or invented business/contact identity is included. Skills-only submission does not require the MCP-specific review cases or demo recording; portal requirements must still be checked.
