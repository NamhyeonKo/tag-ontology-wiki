import json
import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
LANGUAGES = {"ko", "zh-CN", "zh-TW", "ja", "es", "fr"}
COMMAND_PREFIXES = ("/plugin", "codex ", "agy ", "claude ", "python3 ")


def test_readme_translations_keep_the_same_install_and_update_commands() -> None:
    source = (ROOT / "README.md").read_text()
    translations = list((ROOT / "readme").glob("README.*.md"))
    assert {path.name for path in translations} == {f"README.{language}.md" for language in LANGUAGES}
    commands = re.findall(r"```(?:bash|text)\n(.*?)\n```", source, re.DOTALL)
    commands = [block for block in commands if block.startswith(COMMAND_PREFIXES)]
    skills = re.findall(r"^\| `(tow-[a-z-]+)`", source, re.MULTILINE)
    for path in translations:
        text = path.read_text()
        blocks = re.findall(r"```(?:bash|text)\n(.*?)\n```", text, re.DOTALL)
        assert [block for block in blocks if block.startswith(COMMAND_PREFIXES)] == commands, path
        assert re.findall(r"^\| `(tow-[a-z-]+)`", text, re.MULTILINE) == skills, path


def test_public_documentation_links_resolve_inside_the_repository() -> None:
    documents = [
        ROOT / "README.md",
        ROOT / "CONTRIBUTING.md",
        ROOT / "docs/installation.md",
        ROOT / "docs/usage.md",
        ROOT / "docs/reference.md",
        ROOT / "docs/troubleshooting.md",
        ROOT / "docs/faq.md",
        ROOT / "docs/architecture.md",
        ROOT / "docs/development.md",
        ROOT / "docs/ko/installation.md",
        ROOT / "docs/ko/usage.md",
        ROOT / "docs/ko/reference.md",
        ROOT / "docs/ko/troubleshooting.md",
        ROOT / "docs/ko/faq.md",
        ROOT / "docs/ko/architecture.md",
        ROOT / "docs/ko/development.md",
        ROOT / "docs/methodology.md",
        ROOT / "docs/recipe.md",
        *(ROOT / "skills").rglob("*.md"),
        *(ROOT / "readme").glob("*.md"),
    ]
    for document in documents:
        for href in re.findall(r"\[[^\]]+\]\(([^)]+)\)", document.read_text()):
            if href.startswith(("https://", "http://", "#")):
                continue
            target = (document.parent / href.split("#", 1)[0]).resolve()
            assert target.is_relative_to(ROOT), (document, href)
            assert target.exists(), (document, href)


def test_tag_skills_cite_the_broader_narrower_rule_in_the_conventions() -> None:
    rule = "Broader and narrower tags together"
    assert f"**{rule}**" in (ROOT / "docs/recipe.md").read_text()
    for skill in ("tow-tag-sync", "tow-tag-suggest"):
        assert f'"{rule}"' in (ROOT / "skills" / skill / "SKILL.md").read_text(), skill


def test_starter_manuals_do_not_create_obsidian_tagged_notes() -> None:
    for name in ("tags.md", "categories.md"):
        content = (ROOT / "scripts/starters" / name).read_text()
        assert not content.startswith("---\n"), name
        assert not re.search(r"(?m)^tags\s*:", content), name


def test_tow_query_runs_one_search_and_opens_few_notes() -> None:
    text = (ROOT / "skills/tow-query/SKILL.md").read_text()
    assert 'Run `tow search "<query>"` once' in text
    assert "`query.interpreted`" in text and "`retry`" in text
    assert "do not run `tow lookup`, `tow find`, `rg` or a dictionary grep before it" in text
    assert "unless the user names only one of them" in text
    assert "only when the request names a category" in text
    assert "do not open or grep the tag dictionary" in text
    assert "Consult the configured vault tag dictionary" not in text
    assert "rg -l" in text
    assert "Never search `tow/` or `.tow/`" in text
    assert "open at most five notes" in text
    assert "until one is confirmed" in text
    assert "of every note you report as meeting them" in text


def test_every_readme_edition_names_the_released_version() -> None:
    version = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["version"]
    for path in [ROOT / "README.md", *sorted((ROOT / "readme").glob("README.*.md"))]:
        text = path.read_text(encoding="utf-8")
        named = set(re.findall(r"\b0\.\d+\.\d+\b", text.split("\n## ", 1)[0])) | set(
            re.findall(r"TOW (\d+\.\d+\.\d+)", text)
        )
        assert named == {version}, f"{path.name}: {sorted(named)}"
