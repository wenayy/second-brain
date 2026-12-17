"""Tests for the second brain. Run with: python3 -m unittest discover tests"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

from brain.cards import NOTES_MARK, load_all, read_card
from brain.classify import classify
from brain.config import Config
from brain.extract import extract, normalize_remote, readme_intro, redact
from brain.graph import build_graph_data, write_graph
from brain.indexer import index_projects, short_title
from brain.links import stem
from brain.scanner import find_projects, fingerprint
from brain.search import search
from brain.summarize import summarize


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                   env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
                        "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"})


class Workspace(unittest.TestCase):
    """Builds a fake ~/Developer with a few projects in a temp folder."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "Developer"
        self.vault = self.tmp / "vault"
        self.cfg = Config(roots=[str(self.root)], vault=str(self.vault), use_ai=False)

        ext = self.root / "snapsave"
        write(ext / "manifest.json", json.dumps({"manifest_version": 3, "name": "SnapSave",
                                                  "description": "Save tweets with one click.",
                                                  "permissions": ["storage", "downloads"]}))
        write(ext / "README.md", "# SnapSave\n\nA browser extension that saves tweets and X videos in one click.\n")
        write(ext / "src" / "content.js", "// TODO: support threads\nconsole.log('hi')\n")
        write(ext / ".env", "OPENAI_API_KEY=sk-should-never-be-read-1234567890\n")
        write(ext / "node_modules" / "left-pad" / "package.json", "{}")

        mac = self.root / "apps" / "notchy"
        write(mac / "Package.swift", "// swift-tools-version:5.9\n")
        write(mac / "Sources" / "App.swift", "import SwiftUI\nstruct App {}\n")
        write(mac / "README.md", "# Notchy\n\nTurns the MacBook notch into a music controller.\n")

        rag = self.root / "doc-rag"
        write(rag / "requirements.txt", "langchain>=0.2\nchromadb\nfastapi\n")
        write(rag / "README.md", "# DocRAG\n\nAsk questions over PDFs with a RAG pipeline. Uses SnapSave exports too.\n\n"
                                 "## Install\n\n```bash\npip install -r requirements.txt\npython app.py\n```\n")
        write(rag / "app.py", "print('rag')\n")

        write(self.root / "Photos" / "holiday" / "package.json", "{}")  # private folder, must be skipped

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_index(self, **kw):
        return index_projects(self.cfg, quiet=True, **kw)


class ScannerTests(Workspace):
    def test_finds_projects_and_skips_private_folders(self):
        found = {p.name for p in find_projects(self.cfg.root_paths(), self.cfg)}
        self.assertEqual(found, {"snapsave", "notchy", "doc-rag"})

    def test_fingerprint_ignores_file_dates(self):
        proj = self.root / "doc-rag"
        before = fingerprint(proj, self.cfg)
        future = time.time() + 10_000
        for f in proj.rglob("*"):
            os.utime(f, (future, future))
        self.assertEqual(before, fingerprint(proj, self.cfg))

    def test_fingerprint_changes_with_content(self):
        proj = self.root / "doc-rag"
        before = fingerprint(proj, self.cfg)
        write(proj / "app.py", "print('changed')\n")
        self.assertNotEqual(before, fingerprint(proj, self.cfg))

    def test_git_fingerprint_survives_reclone(self):
        repo = self.tmp / "origin"
        write(repo / "README.md", "# Thing\n\nA thing that does things.\n")
        git(repo, "init", "-q")
        git(repo, "add", ".")
        git(repo, "commit", "-q", "-m", "init")
        clone = self.tmp / "clone"
        subprocess.run(["git", "clone", "-q", str(repo), str(clone)], check=True)
        self.assertEqual(fingerprint(repo, self.cfg), fingerprint(clone, self.cfg))


class ExtractTests(Workspace):
    def test_never_reads_env_files_or_node_modules(self):
        facts = extract(self.root / "snapsave", self.cfg)
        blob = json.dumps(facts)
        self.assertNotIn("should-never-be-read", blob)
        self.assertNotIn("left-pad", blob)

    def test_extension_facts(self):
        facts = extract(self.root / "snapsave", self.cfg)
        self.assertIn("browser-extension", facts["flags"])
        self.assertEqual(facts["description"], "Save tweets with one click.")
        self.assertTrue(any("support threads" in t for t in facts["todos"]))

    def test_redacts_keys(self):
        self.assertEqual(redact("key sk-abcdefghijklmnopqrstuv end"), "key [redacted] end")

    def test_readme_intro_skips_badges_and_templates(self):
        text = "# X\n\n[![build](https://x/b.svg)](https://x)\n\nReal description of the project here.\n"
        self.assertEqual(readme_intro(text), "Real description of the project here.")
        template = "# React + Vite\n\nThis template provides a minimal setup to get React working in Vite.\n"
        self.assertEqual(readme_intro(template), "")

    def test_normalize_remote(self):
        self.assertEqual(normalize_remote("git@github.com:wenayy/Pluck.git"), "https://github.com/wenayy/Pluck")
        self.assertEqual(normalize_remote("https://token123@github.com/a/b.git"), "https://github.com/a/b")


class ClassifyTests(Workspace):
    def test_types(self):
        self.assertEqual(classify(extract(self.root / "snapsave", self.cfg)), "browser-extension")
        self.assertEqual(classify(extract(self.root / "apps" / "notchy", self.cfg)), "macos-app")
        self.assertEqual(classify(extract(self.root / "doc-rag", self.cfg)), "ai-agent")

    def test_short_title(self):
        self.assertEqual(short_title("Pluck – Instagram Reels & Twitter Video Downloader", "Pluck"), "Pluck")
        self.assertEqual(short_title("", "folder"), "folder")

    def test_stem(self):
        self.assertEqual(stem("cachetray_v4"), "cachetray")
        self.assertEqual(stem("Chatty--draft1"), "chatty")


class IndexTests(Workspace):
    def test_writes_cards_grouped_by_type(self):
        stats = self.run_index()
        self.assertEqual(stats.new, 3)
        self.assertTrue((self.vault / "extensions" / "snapsave.md").exists())
        self.assertTrue((self.vault / "mac-apps" / "notchy.md").exists())
        self.assertTrue((self.vault / "ai-and-rag" / "doc-rag.md").exists())
        self.assertIn("[[snapsave]]", (self.vault / "README.md").read_text())
        records = json.loads((self.vault / "brain.json").read_text())
        self.assertEqual(len(records), 3)

    def test_unchanged_projects_are_skipped(self):
        self.run_index()
        stats = self.run_index()
        self.assertEqual((stats.new, stats.updated, stats.unchanged), (0, 0, 3))

    def test_my_notes_survive_refresh(self):
        self.run_index()
        card = self.vault / "ai-and-rag" / "doc-rag.md"
        card.write_text(card.read_text() + "\nChose Chroma because it runs offline.\n")
        write(self.root / "doc-rag" / "app.py", "print('v2')\n")
        stats = self.run_index()
        self.assertEqual(stats.updated, 1)
        text = card.read_text()
        self.assertIn("Chose Chroma because it runs offline.", text)
        self.assertEqual(text.count(NOTES_MARK), 1)

    def test_related_links_from_mentions(self):
        self.run_index()
        meta, body, _ = read_card(self.vault / "ai-and-rag" / "doc-rag.md")
        self.assertIn("snapsave", meta["related"])
        self.assertIn("[[snapsave]]", body)

    def test_deleted_project_keeps_its_card(self):
        self.run_index()
        shutil.rmtree(self.root / "apps" / "notchy")
        self.run_index()
        self.assertTrue((self.vault / "mac-apps" / "notchy.md").exists())
        node = [n for n in build_graph_data(self.vault)["nodes"] if n["id"] == "notchy"][0]
        self.assertFalse(node["onDisk"])

    def test_card_has_run_steps_and_resume_prompt(self):
        self.run_index()
        text = (self.vault / "ai-and-rag" / "doc-rag.md").read_text()
        self.assertIn("pip install -r requirements.txt", text)
        self.assertIn("## Resume this project", text)


class SearchAndGraphTests(Workspace):
    def test_search_ranks_title_first(self):
        self.run_index()
        results = search(self.vault, "notch music")
        self.assertEqual(results[0][1]["id"], "notchy")

    def test_graph_html_is_self_contained(self):
        self.run_index()
        out = write_graph(self.vault)
        html = out.read_text()
        self.assertIn('"id": "snapsave"', html)
        self.assertNotIn("__DATA__", html)
        self.assertNotIn("<script src", html)


class SummaryTests(unittest.TestCase):
    FACTS = {"folder": "demo", "readme_intro": "Demo does a thing well.", "languages": ["python"],
             "frameworks": [], "top_level": ["app.py"], "todos": [], "deps": []}

    def test_ai_summary_is_used_when_key_is_set(self):
        def fake_post(body, headers):
            self.assertEqual(headers["x-api-key"], "test-key")
            self.assertNotIn("path", body["messages"][0]["content"])
            return {"content": [{"type": "text", "text": json.dumps({
                "one_liner": "Demo from Claude.", "what": "x", "architecture": [], "run": [],
                "status": "active", "decisions": [], "next_steps": []})}]}

        os.environ["ANTHROPIC_API_KEY"] = "test-key"
        try:
            out = summarize(dict(self.FACTS), "claude-haiku-5-5", post=fake_post)
        finally:
            del os.environ["ANTHROPIC_API_KEY"]
        self.assertEqual(out["one_liner"], "Demo from Claude.")
        self.assertEqual(out["source"], "claude")

    def test_falls_back_without_key(self):
        os.environ.pop("ANTHROPIC_API_KEY", None)
        out = summarize(dict(self.FACTS), "m")
        self.assertEqual(out["source"], "readme")
        self.assertEqual(out["one_liner"], "Demo does a thing well.")

    def test_falls_back_when_ai_fails(self):
        def broken(body, headers):
            raise ValueError("boom")

        os.environ["ANTHROPIC_API_KEY"] = "k"
        try:
            out = summarize(dict(self.FACTS), "m", post=broken)
        finally:
            del os.environ["ANTHROPIC_API_KEY"]
        self.assertEqual(out["source"], "readme")


if __name__ == "__main__":
    unittest.main()
