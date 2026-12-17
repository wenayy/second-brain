"""Tests for the AI-facing parts: code maps, stable identity, search,
knowledge graph, Obsidian output, context export and the MCP server."""

from __future__ import annotations

import io
import json
import shutil
import subprocess
import unittest
from pathlib import Path

from brain import embeddings
from brain.bench import bench
from brain.cards import NOTES_MARK, find_card, load_all, read_card
from brain.codemap import build_map, load_map, render_map
from brain.kgraph import load as load_kgraph, neighbourhood
from brain.mcp import Server, serve
from brain.publish import project_context
from brain.search import search, search_files

from tests.test_brain import Workspace, git, write


class AdvancedWorkspace(Workspace):
    def setUp(self) -> None:
        super().setUp()
        rag = self.root / "doc-rag"
        write(rag / "rag" / "__init__.py", "")
        write(rag / "rag" / "store.py", '"""Vector store wrapper around ChromaDB."""\n\n'
                                        "class VectorStore:\n    pass\n\ndef add_documents(docs):\n    pass\n")
        write(rag / "app.py", '"""FastAPI app that answers questions over PDFs."""\n'
                              "from rag.store import VectorStore\n\ndef ask(question):\n    return question\n")
        write(self.root / "snapsave" / "src" / "background.js",
              "// Downloads videos when the user clicks save\nimport { saveTweet } from './content';\n"
              "export function onClick() {}\n")


class CodeMapTests(AdvancedWorkspace):
    def test_map_has_summaries_symbols_and_imports(self):
        cmap = build_map(self.root / "doc-rag", self.cfg)
        files = {f["path"]: f for f in cmap["files"]}
        self.assertIn("app.py", files)
        self.assertEqual(files["app.py"]["summary"], "FastAPI app that answers questions over PDFs.")
        self.assertIn("ask", files["app.py"]["symbols"])
        self.assertEqual(files["app.py"]["imports"], ["rag/store.py"])
        self.assertIn("VectorStore", files["rag/store.py"]["symbols"])
        self.assertGreater(cmap["raw_tokens"], 0)
        js = {f["path"]: f for f in build_map(self.root / "snapsave", self.cfg)["files"]}
        self.assertEqual(js["src/background.js"]["imports"], ["src/content.js"])
        self.assertNotIn(".env", " ".join(js))

    def test_render_map_is_one_line_per_file(self):
        text = render_map(build_map(self.root / "doc-rag", self.cfg))
        self.assertIn("app.py", text)
        self.assertIn("[ask]", text)
        self.assertTrue(all(len(line) < 300 for line in text.splitlines()))

    def test_index_saves_maps_even_for_unchanged_projects(self):
        self.run_index()
        (self.vault / "maps" / "doc-rag.json").unlink()
        self.run_index()
        self.assertIsNotNone(load_map(self.vault, "doc-rag"))


class IdentityTests(AdvancedWorkspace):
    """Delete a project, bring it back somewhere else: the brain still knows it."""

    def test_recloned_repo_keeps_card_and_notes(self):
        src = self.tmp / "origin" / "doc-rag"
        shutil.copytree(self.root / "doc-rag", src)
        shutil.rmtree(self.root / "doc-rag")
        git(src, "init", "-q")
        git(src, "add", ".")
        git(src, "commit", "-qm", "init")
        git(src, "remote", "add", "origin", "git@github.com:vinay/doc-rag.git")
        shutil.copytree(src, self.root / "doc-rag")
        self.run_index()
        card = find_card(self.vault, "doc-rag")
        text = card.read_text()
        card.write_text(text.replace("_Write anything here", "Chose Chroma over FAISS. _Write anything here"))

        shutil.rmtree(self.root / "doc-rag")  # deleted to free disk space
        self.run_index()
        self.assertIn("Chose Chroma", find_card(self.vault, "doc-rag").read_text())  # still remembered

        new_home = self.root / "restored" / "my-rag-copy"  # cloned back under another name
        subprocess.run(["git", "clone", "-q", str(src), str(new_home)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(new_home), "remote", "set-url", "origin",
                        "https://github.com/vinay/doc-rag"], check=True)
        self.run_index()
        ids = [str(m["id"]) for _, m, _, _ in load_all(self.vault)]
        self.assertEqual(ids.count("doc-rag"), 1)
        self.assertNotIn("my-rag-copy", ids)
        meta, _, notes = read_card(find_card(self.vault, "doc-rag"))
        self.assertIn("Chose Chroma", notes)
        self.assertIn("my-rag-copy", str(meta["path"]))

    def test_moved_folder_without_git_is_matched_by_content(self):
        self.run_index()
        card = find_card(self.vault, "notchy")
        card.write_text(card.read_text() + "\nUses MediaRemote.\n")
        shutil.move(str(self.root / "apps" / "notchy"), str(self.root / "notchy-renamed"))
        self.run_index()
        ids = [str(m["id"]) for _, m, _, _ in load_all(self.vault)]
        self.assertNotIn("notchy-renamed", ids)
        self.assertIn("MediaRemote", find_card(self.vault, "notchy").read_text())


class SearchTests(AdvancedWorkspace):
    def tearDown(self) -> None:
        embeddings.EMBED_FN = None
        super().tearDown()

    def test_bm25_uses_synonyms_and_code(self):
        self.run_index()
        top = search(self.vault, "retrieval over pdf documents", semantic=False)
        self.assertEqual(top[0][1]["id"], "doc-rag")
        files = search_files(self.vault, "vector store")
        self.assertEqual((files[0][1]["id"], files[0][2]), ("doc-rag", "rag/store.py"))

    def test_semantic_scores_are_mixed_in_when_available(self):
        self.run_index()

        def fake(texts):  # "music" means notchy; everything else is far away
            return [[1.0, 0.0] if ("music" in t.lower() or "notch" in t.lower()) else [0.0, 1.0] for t in texts]

        embeddings.EMBED_FN = fake
        top = search(self.vault, "music")
        self.assertEqual(top[0][1]["id"], "notchy")
        self.assertTrue((self.vault / "maps" / "_embeddings.json").exists())

    def test_no_embeddings_backend_is_fine(self):
        self.run_index()
        embeddings.EMBED_FN = lambda texts: None
        self.assertTrue(search(self.vault, "tweets"))


class KnowledgeGraphTests(AdvancedWorkspace):
    def test_graph_has_labelled_edges_and_report(self):
        self.run_index()
        data = load_kgraph(self.vault)
        rels = {(e["source"], e["relation"], e["target"], e["confidence"]) for e in data["edges"]}
        self.assertIn(("doc-rag", "uses", "tech:fastapi", "EXTRACTED"), rels)
        self.assertIn(("file:doc-rag/app.py", "imports", "file:doc-rag/rag/store.py", "EXTRACTED"), rels)
        self.assertTrue(any(r[1] == "is_a" and r[3] == "INFERRED" for r in rels))
        self.assertIn("Communities", (self.vault / "GRAPH_REPORT.md").read_text())
        walk = neighbourhood(self.vault, "fastapi")
        self.assertIn("doc-rag", walk)
        self.assertLess(len(neighbourhood(self.vault, "doc-rag", budget_tokens=40)) // 4, 80)


class ObsidianAndContextTests(AdvancedWorkspace):
    def test_vault_is_an_obsidian_vault_with_hubs(self):
        self.run_index()
        for name in ("HOME.md", "CONTEXT.md", "STACK.md", "AI_GUIDE.md", "CLAUDE.md", "AGENTS.md",
                     ".obsidian/graph.json", "code/doc-rag.md", "hubs/Tech - fastapi.md"):
            self.assertTrue((self.vault / name).exists(), name)
        meta, body, _ = read_card(find_card(self.vault, "doc-rag"))
        self.assertIn("type/ai-agent", meta["tags"])
        self.assertIn("[[Tech - fastapi]]", body)
        self.assertIn("[[doc-rag]]", (self.vault / "hubs" / "Tech - fastapi.md").read_text())
        self.assertEqual(len(load_all(self.vault)), 3)  # hubs and code notes are not cards

    def test_settings_in_obsidian_are_never_overwritten(self):
        self.run_index()
        (self.vault / ".obsidian" / "graph.json").write_text('{"mine": true}')
        self.run_index(force=True)
        self.assertEqual(json.loads((self.vault / ".obsidian" / "graph.json").read_text()), {"mine": True})

    def test_project_context_is_small_and_complete(self):
        self.run_index()
        card = find_card(self.vault, "doc-rag")
        card.write_text(card.read_text().replace("_Write anything here", "Deployed on Fly. _Write anything here"))
        ctx = project_context(self.vault, "doc-rag")
        self.assertIn("DocRAG", ctx)
        self.assertIn("app.py", ctx)
        self.assertIn("Deployed on Fly", ctx)
        self.assertIn("pip install", ctx)
        self.assertIn("Projects measured: 3", bench(self.vault))

    def test_context_for_deleted_project_says_how_to_restore(self):
        self.run_index()
        shutil.rmtree(self.root / "doc-rag")
        self.run_index()
        self.assertIn("DocRAG", project_context(self.vault, "doc-rag"))


class MCPTests(AdvancedWorkspace):
    def call(self, server, name, **args):
        out = server.handle({"jsonrpc": "2.0", "id": 9, "method": "tools/call",
                             "params": {"name": name, "arguments": args}})
        self.assertFalse(out["result"]["isError"], out)
        return out["result"]["content"][0]["text"]

    def test_protocol_handshake_over_stdio(self):
        self.run_index()
        msgs = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "t"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "nope"},
        ]
        out = io.StringIO()
        serve(self.vault, io.StringIO("\n".join(json.dumps(m) for m in msgs) + "\nnot json\n"), out)
        replies = [json.loads(line) for line in out.getvalue().splitlines()]
        self.assertEqual([r.get("id") for r in replies], [1, 2, 3, None])
        self.assertEqual(replies[0]["result"]["serverInfo"]["name"], "second-brain")
        names = {t["name"] for t in replies[1]["result"]["tools"]}
        self.assertTrue({"search_projects", "get_context", "get_code_map", "query_graph"} <= names)
        self.assertEqual(replies[2]["error"]["code"], -32601)
        self.assertEqual(replies[3]["error"]["code"], -32700)

    def test_tools_answer_briefly(self):
        self.run_index()
        s = Server(self.vault)
        self.assertIn("doc-rag", self.call(s, "list_projects"))
        self.assertIn("doc-rag", self.call(s, "search_projects", query="questions over PDFs"))
        brief = self.call(s, "get_project_card", project="doc-rag")
        full = self.call(s, "get_project_card", project="doc-rag", detail="full")
        self.assertLess(len(brief), len(full))
        self.assertIn("Imported by: app.py", self.call(s, "get_file_summary", project="doc-rag", path="rag/store.py"))
        self.assertIn("snapsave", self.call(s, "find_by_stack", tech="javascript"))
        self.assertIn("doc-rag", self.call(s, "get_related", project="snapsave"))
        self.assertIn("app.py", self.call(s, "get_code_map", project="docrag"))  # fuzzy name works
        self.assertIn("fastapi", self.call(s, "query_graph", start="doc-rag"))
        bad = s.handle({"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "rm", "arguments": {}}})
        self.assertIn("error", bad)


if __name__ == "__main__":
    unittest.main()
