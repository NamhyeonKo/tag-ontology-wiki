"""Opt-in tests against a real CLI selected by TOW_TAG_ONTOLOGY."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

FIXTURE = Path(__file__).parent / "fixtures" / "vault"
TOW = Path(__file__).parents[1] / "scripts" / "tow.py"
pytestmark = pytest.mark.skipif(not os.environ.get("TOW_TAG_ONTOLOGY"), reason="set TOW_TAG_ONTOLOGY to a real CLI")


@pytest.fixture
def real_vault(tmp_path: Path) -> Path:
    return Path(shutil.copytree(FIXTURE, tmp_path / "vault"))


def run(root: Path, *args: str, code: int = 0) -> str:
    result = subprocess.run(
        [sys.executable, str(TOW), "--root", str(root), *args], capture_output=True, text=True, check=False
    )
    assert result.returncode == code, (args, result.returncode, result.stdout, result.stderr)
    return result.stdout


def snapshot(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_real_cli_freeform_scan_needs_no_dictionaries_and_keeps_all_note_folders(tmp_path: Path) -> None:
    (tmp_path / "tow.json").write_text('{"scope": "vault"}')
    for name in ("notes", "00_Inbox", "99_Etc", "archive"):
        folder = tmp_path / name
        folder.mkdir()
        (folder / "RAG.md").write_text("---\nstatus: reading\nrating: 4\ntags: [rag]\n---\n# RAG\n")
    (tmp_path / "Plain.md").write_text("# Plain\nA body-only #rag note.\n")
    before = snapshot(tmp_path)
    scan = json.loads(run(tmp_path, "ontology", "scan", "--json"))
    assert {n["path"] for n in scan["notes"]} == {
        "notes/RAG.md",
        "00_Inbox/RAG.md",
        "99_Etc/RAG.md",
        "archive/RAG.md",
        "Plain.md",
    }
    assert run(tmp_path, "find", "--tag", "rag").splitlines() == [
        "00_Inbox/RAG.md",
        "99_Etc/RAG.md",
        "archive/RAG.md",
        "notes/RAG.md",
    ]
    assert snapshot(tmp_path) == before


def test_real_cli_finds_only_matching_fields_in_configured_folders(real_vault: Path) -> None:
    before = snapshot(real_vault)
    assert json.loads(run(real_vault, "config"))["tagDictionary"] == "meta/Tag-Dictionary.json"
    assert run(real_vault, "lint").strip() == "OK"
    assert run(real_vault, "find", "ai/rag", "--type", "project").splitlines() == ["Projects/Category Project.md"]
    assert run(real_vault, "find", "--type", "project", "--tag", "RAG").splitlines() == ["Projects/Search.md"]
    assert run(real_vault, "find", "--status", "in-progress", "--kind", "design").splitlines() == ["Projects/Search.md"]
    assert run(real_vault, "find", "--type", "project", "--all").splitlines() == [
        "Projects/Category Project.md",
        "Projects/Search.md",
        "Projects/superseded/Old Search.md",
    ]
    assert snapshot(real_vault) == before


def test_real_cli_usage_and_show_respect_aliases_hierarchy_and_scope(real_vault: Path) -> None:
    before = snapshot(real_vault)
    usage = json.loads(run(real_vault, "ontology", "usage", "--json"))
    assert usage["scanned"] == 7
    assert usage["unregistered"] == []
    assert usage["nonCanonical"] == [
        {"path": "Resources/Pipeline.md", "tag": "retrieval-augmented-generation", "canonical": "rag"}
    ]
    # A review candidate for tow-tag-sync, not an error: the note explains both concepts in their own sections.
    assert usage["redundant"] == [
        {"path": "Resources/Search Basics.md", "tag": "information-retrieval", "narrower": ["bm25"]}
    ]
    direct = json.loads(run(real_vault, "ontology", "show", "information-retrieval", "--notes", "--exact", "--json"))
    assert direct["notePaths"] == ["Resources/Chunking.md", "Resources/Pipeline.md", "Resources/Search Basics.md"]
    rollup = json.loads(run(real_vault, "ontology", "show", "information-retrieval", "--notes", "--json"))
    assert rollup["notePaths"] == [
        "Projects/Category Project.md",
        "Projects/Search.md",
        "Resources/Chunking.md",
        "Resources/Example.md",
        "Resources/Pipeline.md",
        "Resources/Search Basics.md",
    ]
    alias = json.loads(run(real_vault, "ontology", "show", "retrieval-augmented-generation", "--json"))
    assert alias["tag"] == "rag"
    assert snapshot(real_vault) == before


def test_real_cli_redundant_pairs_are_review_candidates_except_title_concepts(tmp_path: Path) -> None:
    (tmp_path / "tow.json").write_text('{"scope": "vault"}')
    (tmp_path / "Tag-Dictionary.json").write_text(
        json.dumps(
            {
                "bm25": {
                    "description": "A lexical ranking function.",
                    "aliases": [],
                    "broader": ["information-retrieval"],
                },
                "information-retrieval": {
                    "description": "Finding relevant material.",
                    "aliases": ["Retrieval"],
                    "broader": [],
                },
            }
        )
    )
    for title in ("Search Basics", "Notes on Retrieval"):
        (tmp_path / f"{title}.md").write_text(f"---\ntags:\n  - information-retrieval\n  - bm25\n---\n# {title}\n")
    # --strict passes: a broader + narrower pair is left to tow-tag-sync's review, not a failure.
    usage = json.loads(run(tmp_path, "ontology", "usage", "--strict", "--json"))
    # A word of the file name ("Retrieval", an alias) makes the broader tag the title concept.
    assert usage["redundant"] == [{"path": "Search Basics.md", "tag": "information-retrieval", "narrower": ["bm25"]}]


def test_real_cli_checks_explicit_paths_without_treating_show_tags_as_paths(real_vault: Path) -> None:
    for path in ["./Inbox/Draft.md", str(real_vault / "Inbox" / "Draft.md")]:
        assert "unknown-category Inbox/Draft.md" in run(real_vault, "lint", path, code=1)
        scan = json.loads(run(real_vault, "ontology", "scan", path, "--json"))
        assert [n["path"] for n in scan["notes"]] == ["Inbox/Draft.md"]
    show = json.loads(run(real_vault, "ontology", "show", "Inbox", "--notes", "--json"))
    assert show["notePaths"] == []


def test_real_cli_subset_and_overlay(real_vault: Path, tmp_path: Path) -> None:
    before = snapshot(real_vault)
    overlay = tmp_path / "tags.json"
    overlay.write_text(json.dumps({"Resources/Example.md": {"tags": ["rag"]}}))

    show = json.loads(run(real_vault, "ontology", "show", "rag", "--notes", "--tags-file", str(overlay), "--json"))
    assert {m["path"] for m in show["noteMatches"]} >= {"Resources/Example.md"}
    match = next(m for m in show["noteMatches"] if m["path"] == "Resources/Example.md")
    assert match["matches"] == [{"tag": "rag", "source": "overlay"}]

    subset = json.loads(run(real_vault, "ontology", "subset", "rag", "--json"))
    assert set(subset["dictionary"]) == {"information-retrieval", "rag"}
    assert snapshot(real_vault) == before


def test_real_cli_plan_apply_and_stale_base_preserve_write_boundaries(
    real_vault: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(real_vault)
    before = snapshot(real_vault)
    draft = json.loads(run(real_vault, "ontology", "show", "rag", "--json"))["draft"]
    draft["description"] = "An answer-generation method that retrieves supporting material before generating an answer."
    changes = tmp_path / "changes.json"
    changes.write_text(json.dumps({"schemaVersion": 1, "changes": [{"kind": "edit", "tag": "rag", "draft": draft}]}))
    assert run(real_vault, "ontology", "plan", str(changes), "--json", code=2) == ""
    assert snapshot(real_vault) == before
    scratch = real_vault / ".tow-tmp"
    scratch.mkdir()
    changes = Path(shutil.copy2(changes, scratch / "changes.json"))
    before = snapshot(real_vault)
    plan = json.loads(run(real_vault, "ontology", "plan", str(changes), "--json"))
    assert plan["ok"] and [d["tag"] for d in plan["diff"]] == ["rag"]
    assert snapshot(real_vault) == before
    applied = json.loads(run(real_vault, "ontology", "apply", str(changes), "--base", plan["base"], "--json"))
    assert applied["written"] is True
    after = snapshot(real_vault)
    assert {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)} == {"meta/Tag-Dictionary.json"}
    dictionary = json.loads((real_vault / "meta" / "Tag-Dictionary.json").read_text())
    assert dictionary["rag"]["description"] == draft["description"]
    conflict = json.loads(run(real_vault, "ontology", "apply", str(changes), "--base", plan["base"], "--json", code=3))
    assert conflict["conflict"]["current"] == applied["hash"]
    assert snapshot(real_vault) == after


def test_real_cli_project_concepts_imports_each_broader_link_once(
    real_vault: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    project = tmp_path / "project"
    (project / ".tow").mkdir(parents=True)
    (project / ".tow" / "config.json").write_text('{"kind": "project"}\n')
    (project / ".tow" / "tag-dictionary.json").write_text(
        json.dumps(
            {
                "project-parent": {"description": "Parent", "broader": []},
                "project-child": {"description": "Child", "broader": ["project-parent"]},
            }
        )
    )
    monkeypatch.chdir(real_vault)
    changes = json.loads(run(real_vault, "project", "concepts", str(project)))
    change_file = real_vault / ".tow-tmp" / "changes.json"
    change_file.parent.mkdir()
    change_file.write_text(json.dumps({"schemaVersion": 1, "changes": changes["changes"]}))
    before = snapshot(real_vault)

    plan = json.loads(run(real_vault, "ontology", "plan", str(change_file), "--json"))
    assert plan["ok"]
    assert [item["tag"] for item in plan["diff"]] == ["project-child", "project-parent"]
    applied = json.loads(run(real_vault, "ontology", "apply", str(change_file), "--base", plan["base"], "--json"))
    assert applied["written"] is True
    dictionary = json.loads((real_vault / "meta" / "Tag-Dictionary.json").read_text())
    assert dictionary["project-child"]["broader"] == ["project-parent"]
    assert dictionary["project-parent"]["broader"] == []
    after = snapshot(real_vault)
    assert {path for path in before.keys() | after.keys() if before.get(path) != after.get(path)} == {
        "meta/Tag-Dictionary.json"
    }


def test_real_cli_project_tag_adds_missing_concepts_and_validates_them(
    real_vault: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "gitconfig").write_text("")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "gitconfig"))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "-C", str(project), "init", "-q"], check=True)
    (project / "notes.md").write_text("# Notes\n")
    subprocess.run(["git", "-C", str(project), "add", "notes.md"], check=True)
    monkeypatch.chdir(project)
    run(real_vault, "project", "init", "--mode", "shared", "--apply")
    vault_before = snapshot(real_vault)
    concept = {"description": "Our ranking experiments.", "broader": ["bm25"]}
    changes = tmp_path / "changes.json"
    changes.write_text(
        json.dumps({"documents": {"notes.md": ["rag", "ranking-lab"]}, "concepts": {"ranking-lab": concept}})
    )

    assert "would add notes.md to .tow/documents.json" in run(real_vault, "project", "tag", str(changes))
    run(real_vault, "project", "tag", str(changes), "--apply")

    dictionary = json.loads((project / ".tow" / "tag-dictionary.json").read_text())
    assert set(dictionary) == {"bm25", "information-retrieval", "rag", "ranking-lab"}
    assert dictionary["ranking-lab"] == concept
    assert json.loads((project / ".tow" / "documents.json").read_text())["notes.md"]["tags"] == ["rag", "ranking-lab"]
    dictionary["rag"]["description"] = "Ours"
    (project / ".tow" / "tag-dictionary.json").write_text(json.dumps(dictionary))
    changes.write_text(json.dumps({"documents": {"notes.md": ["rag", "ranking-lab"]}, "concepts": {}}))
    run(real_vault, "project", "tag", str(changes), "--apply")
    assert json.loads((project / ".tow" / "tag-dictionary.json").read_text())["rag"]["description"] == "Ours"
    project_before = snapshot(project / ".tow")
    broken = {"description": "B", "broader": ["nowhere"]}
    changes.write_text(
        json.dumps(
            {"documents": {"notes.md": ["rag", "ranking-lab", "broken-lab"]}, "concepts": {"broken-lab": broken}}
        )
    )
    run(real_vault, "project", "tag", str(changes), "--apply", code=2)
    assert snapshot(project / ".tow") == project_before
    assert snapshot(real_vault) == vault_before


def test_real_cli_search_matches_tag_and_title(real_vault: Path) -> None:
    before = snapshot(real_vault)
    result = json.loads(run(real_vault, "search", "tag:rag title:search"))

    assert [(item["path"], item["reasons"]) for item in result["results"]] == [
        (
            "Projects/Search.md",
            [
                {"clause": "tag:rag", "kind": "exact"},
                {"clause": "title:search", "kind": "title"},
            ],
        )
    ]
    assert snapshot(real_vault) == before
