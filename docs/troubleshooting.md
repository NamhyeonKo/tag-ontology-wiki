# Troubleshooting Guide

Common setup, runtime, and search issues in **TOW (`tag-ontology-wiki`)**. For host-specific install steps see [Installation](installation.md).

## Skills Do Not Appear After Installing or Updating

- **Cause:** Agent hosts cache plugin manifests per session.
- **Fix:** Start a brand-new Claude Code, Codex, or Antigravity session after installing or updating TOW, then check your host's plugin list to confirm the installed version.

## `npx --yes tag-ontology@0.3.2` Fails or Times Out

- **Cause:** Node.js `< 22.18`, `npx` not on `PATH`, or an unreachable npm registry (TOW disables npm fetch retries by default so offline failures return quickly).
- **Fix:**
  1. Run `python3 --version`, `node --version`, and `npx --yes tag-ontology@0.3.2 --version` in your shell.
  2. If working offline, warm the npm cache once while online or point `TOW_TAG_ONTOLOGY` to a local CLI binary.

## Vault vs. Project Scope Mismatch

- **Cause:** A vault containing your current working directory takes precedence over `$TOW_VAULT` and `~/.tow/config.json`; inside a vault, queries stay vault-only.
- **Fix:**
  1. For cross-project + vault search, open your **coding project** as the workspace rather than the vault.
  2. Use `--root <vault>` when invoking `scripts/tow.py` manually to target a specific vault.

## Project Reported Under `unavailable` During `tow-query`

- **Cause:** The Git repository has not been initialized with `.tow/config.json`, or project metadata is missing.
- **Fix:** This is intentional transparency rather than a crash—run `tow-setup` to register `.tow/` project metadata if you want concept tagging in that repository. Plain search still works without dictionaries.

## `tow verify-body` Fails After a Metadata Edit

- **Cause:** A metadata-only workflow accidentally altered body bytes (for example, trailing whitespace, line endings, or body formatting).
- **Fix:** Restore from the snapshot, restrict the change strictly to frontmatter/metadata, and re-verify with `tow verify-body`. Formatting fixes belong in `tow-check` with explicit user selection.

## Obsidian CLI Native Search Unavailable

- **Cause:** Obsidian is not running, the Obsidian CLI is not enabled, or the target vault is closed.
- **Fix:** TOW automatically falls back to direct file search without failing. Enable Obsidian CLI and open the vault only if you want native Obsidian search.
