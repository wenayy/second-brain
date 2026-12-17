"""An MCP server for the second brain.

> **MCP** (Model Context Protocol, plain meaning): a standard plug that lets
> AI apps (Claude Code, Claude Desktop, Cursor, and others) call tools on
> your computer. Here the tools answer questions about your projects with
> short answers, so the AI does not need to read your code.

It speaks JSON-RPC over stdin/stdout (one JSON message per line), uses only
the Python standard library, and only ever reads the vault.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Callable, Dict, List, Optional

from . import __version__
from .cards import find_card, load_all
from .classify import TYPES
from .codemap import load_map, render_map
from .kgraph import neighbourhood
from .publish import brief_card, context_line, project_context
from .search import search, search_files

PROTOCOL = "2025-06-18"

INSTRUCTIONS = (
    "Vinay's second brain: a card for every project he has built. Before reading any code, "
    "call list_projects or search_projects, then get_project_card or get_context for the project, "
    "then get_code_map to pick files. Open real source files only after that. A project that is "
    "not on disk still has a card that says what it was."
)


def _s(desc: str, **props: Dict[str, object]) -> Dict[str, object]:
    return {"description": desc, "inputSchema": {"type": "object", "properties": props,
                                                 "required": [k for k, v in props.items() if v.pop("_req", False)]}}


TOOLS: Dict[str, Dict[str, object]] = {
    "list_projects": _s("One line per project (id, type, status, one-liner). Cheap overview of everything.",
                        type={"type": "string", "enum": list(TYPES), "description": "only this type"}),
    "search_projects": _s("Find projects by words or meaning, e.g. 'chrome extension that downloads videos'.",
                          query={"type": "string", "_req": True}, limit={"type": "integer", "default": 6}),
    "get_project_card": _s("A project's card. detail='brief' (default) is short; 'full' is the whole card.",
                           project={"type": "string", "_req": True},
                           detail={"type": "string", "enum": ["brief", "full"]}),
    "get_context": _s("Everything an AI needs to start work on one project: brief card plus code map.",
                      project={"type": "string", "_req": True}),
    "get_code_map": _s("Important files of a project with one-line summaries, functions and imports.",
                       project={"type": "string", "_req": True}, limit={"type": "integer", "default": 40}),
    "get_file_summary": _s("What one file does, its functions and what it imports, without reading it.",
                           project={"type": "string", "_req": True}, path={"type": "string", "_req": True}),
    "find_files": _s("Search files across all projects by path, summary and function names.",
                     query={"type": "string", "_req": True}, limit={"type": "integer", "default": 10}),
    "get_related": _s("Projects linked to this one, with the reason for each link.",
                      project={"type": "string", "_req": True}),
    "find_by_stack": _s("Projects that use a technology, e.g. 'fastapi' or 'swift'.",
                        tech={"type": "string", "_req": True}),
    "query_graph": _s("Walk the knowledge graph from a project, technology or topic and list what is connected.",
                      start={"type": "string", "_req": True}, depth={"type": "integer", "default": 2}),
}


class Server:
    def __init__(self, vault: Path):
        self.vault = vault
        self.handlers: Dict[str, Callable[[Dict[str, object]], str]] = {
            "list_projects": self.list_projects, "search_projects": self.search_projects,
            "get_project_card": self.get_project_card, "get_context": self.get_context,
            "get_code_map": self.get_code_map, "get_file_summary": self.get_file_summary,
            "find_files": self.find_files, "get_related": self.get_related,
            "find_by_stack": self.find_by_stack, "query_graph": self.query_graph,
        }

    # tools ---------------------------------------------------------------
    def _card(self, project: str):
        pid = project.strip().lower()
        path = find_card(self.vault, pid)
        if not path:
            hits = search(self.vault, project, limit=1, semantic=False)
            if hits:
                path = find_card(self.vault, str(hits[0][1]["id"]))
        return path

    def list_projects(self, a: Dict[str, object]) -> str:
        rows = [context_line(m) for _, m, _, _ in load_all(self.vault)
                if not a.get("type") or m.get("type") == a.get("type")]
        return "\n".join(rows) or "No projects yet."

    def search_projects(self, a: Dict[str, object]) -> str:
        res = search(self.vault, str(a["query"]), limit=int(a.get("limit") or 6))  # type: ignore[arg-type]
        return "\n".join(context_line(m) for _, m, _ in res) or "Nothing found."

    def get_project_card(self, a: Dict[str, object]) -> str:
        path = self._card(str(a["project"]))
        if not path:
            return f"No project called '{a['project']}'."
        from .cards import read_card
        meta, body, notes = read_card(path)
        if a.get("detail") == "full":
            return path.read_text(encoding="utf-8")
        return brief_card(meta, body, notes)

    def get_context(self, a: Dict[str, object]) -> str:
        path = self._card(str(a["project"]))
        if not path:
            return f"No project called '{a['project']}'."
        from .cards import read_card
        meta, _, _ = read_card(path)
        return project_context(self.vault, str(meta["id"])) or ""

    def get_code_map(self, a: Dict[str, object]) -> str:
        path = self._card(str(a["project"]))
        if not path:
            return f"No project called '{a['project']}'."
        from .cards import read_card
        meta, _, _ = read_card(path)
        cmap = load_map(self.vault, str(meta["id"]))
        return render_map(cmap, limit=int(a.get("limit") or 40)) if cmap else "No code map yet."  # type: ignore[arg-type]

    def get_file_summary(self, a: Dict[str, object]) -> str:
        path = self._card(str(a["project"]))
        if not path:
            return f"No project called '{a['project']}'."
        from .cards import read_card
        meta, _, _ = read_card(path)
        cmap = load_map(self.vault, str(meta["id"])) or {}
        want = str(a["path"]).lstrip("./")
        for f in cmap.get("files", []):  # type: ignore[union-attr]
            if f["path"] == want or str(f["path"]).endswith("/" + want):
                parts = [f"{f['path']} ({f['lang']}, {f['lines']} lines)"]
                if f.get("summary"):
                    parts.append("Summary: " + f["summary"])
                if f.get("symbols"):
                    parts.append("Defines: " + ", ".join(f["symbols"]))
                if f.get("imports"):
                    parts.append("Imports: " + ", ".join(f["imports"]))
                users = [g["path"] for g in cmap.get("files", []) if f["path"] in (g.get("imports") or [])]  # type: ignore[union-attr]
                if users:
                    parts.append("Imported by: " + ", ".join(users))
                return "\n".join(parts)
        return "That file is not in the code map (it may be small or unimportant). Open it directly if needed."

    def find_files(self, a: Dict[str, object]) -> str:
        res = search_files(self.vault, str(a["query"]), limit=int(a.get("limit") or 10))  # type: ignore[arg-type]
        return "\n".join(f"{m['id']}: {f}" for _, m, f in res) or "Nothing found."

    def get_related(self, a: Dict[str, object]) -> str:
        path = self._card(str(a["project"]))
        if not path:
            return f"No project called '{a['project']}'."
        from .cards import read_card
        meta, _, _ = read_card(path)
        links = json.loads((self.vault / "links.json").read_text()) if (self.vault / "links.json").exists() else {}
        rows = [f"- {r['id']}: {r['reason']}" for r in links.get(str(meta["id"]), [])]
        return "\n".join(rows) or "No related projects."

    def find_by_stack(self, a: Dict[str, object]) -> str:
        want = str(a["tech"]).lower()
        rows = [context_line(m) for _, m, _, _ in load_all(self.vault)
                if want in [str(x).lower() for x in list(m.get("frameworks") or []) + list(m.get("languages") or [])]]  # type: ignore[operator]
        return "\n".join(rows) or f"No project uses {a['tech']}."

    def query_graph(self, a: Dict[str, object]) -> str:
        return neighbourhood(self.vault, str(a["start"]), depth=int(a.get("depth") or 2))  # type: ignore[arg-type]

    # protocol ------------------------------------------------------------
    def handle(self, msg: Dict[str, object]) -> Optional[Dict[str, object]]:
        method = msg.get("method")
        mid = msg.get("id")
        if mid is None:  # a notification, e.g. notifications/initialized: no answer
            return None
        try:
            if method == "initialize":
                params = msg.get("params") or {}
                result: Dict[str, object] = {
                    "protocolVersion": params.get("protocolVersion") or PROTOCOL,  # type: ignore[union-attr]
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": "second-brain", "version": __version__},
                    "instructions": INSTRUCTIONS,
                }
            elif method == "ping":
                result = {}
            elif method == "tools/list":
                result = {"tools": [{"name": n, **spec} for n, spec in TOOLS.items()]}
            elif method == "tools/call":
                params = msg.get("params") or {}
                name = str(params.get("name"))  # type: ignore[union-attr]
                if name not in self.handlers:
                    return _error(mid, -32602, f"Unknown tool: {name}")
                text = self.handlers[name](dict(params.get("arguments") or {}))  # type: ignore[union-attr]
                result = {"content": [{"type": "text", "text": text}], "isError": False}
            else:
                return _error(mid, -32601, f"Method not found: {method}")
        except Exception as exc:  # a broken tool must never kill the server
            return {"jsonrpc": "2.0", "id": mid,
                    "result": {"content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True}}
        return {"jsonrpc": "2.0", "id": mid, "result": result}


def _error(mid: object, code: int, message: str) -> Dict[str, object]:
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}


def serve(vault: Path, stdin=None, stdout=None) -> None:
    stdin = stdin or sys.stdin
    stdout = stdout or sys.stdout
    server = Server(vault)
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            out: Optional[Dict[str, object]] = _error(None, -32700, "Parse error")
        else:
            out = server.handle(msg)
        if out is not None:
            stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
            stdout.flush()


def tools_list() -> List[str]:
    return list(TOOLS)
