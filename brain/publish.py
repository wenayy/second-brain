"""Write everything that sits on top of the cards: Obsidian notes, the
knowledge graph, and the small context files an AI reads first.

Files written into the vault:

* ``HOME.md``: the start page in Obsidian.
* ``CONTEXT.md``: one short line per project. The cheapest way to give any
  AI the whole picture (a few thousand tokens for everything).
* ``AI_GUIDE.md`` (+ ``CLAUDE.md`` / ``AGENTS.md`` that point to it): tells an
  AI how to use the brain: card first, code map second, real code last.
* ``STACK.md``: technology to projects ("who uses React?").
* ``hubs/``: one note per type, technology and topic, linking to projects.
  In Obsidian's graph view these hubs pull related projects together.
* ``code/<project>.md``: the code map as a note, with links between files.
* ``knowledge-graph.json`` and ``GRAPH_REPORT.md`` (see ``kgraph.py``).
* ``.obsidian/``: colours for Obsidian's graph view, one per type.
"""

from __future__ import annotations

import json
import re
import shutil
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional

from .cards import dump_front, find_card, load_all, read_card
from .classify import TYPES, type_label
from .codemap import estimate_tokens, load_map, render_map
from .graph import COLORS, write_graph
from .kgraph import GENERIC_TECH, topic_id, write as write_kgraph
from .links import mention_text, topics

GUIDE = """# How to use this second brain (for AI assistants)

You are reading Vinay's second brain: one card per project, plus code maps
and a knowledge graph. It exists so you can understand his projects
**without reading their code**, which saves tokens and time.

Follow this order and stop as soon as you have enough:

1. `CONTEXT.md`: one line per project. Find the project(s) that matter.
2. The project's card (path is in `brain.json` under `card`): what it is,
   stack, how to run it, next steps, related projects and **My notes**
   (Vinay's own words; trust them over generated text).
3. `code/<project>.md`: the code map. Every important file with a one-line
   summary, its functions and classes, and which files it imports.
   Pick the one or two files you need from here.
4. Only now open real source files, and only those.

Other files:

- `STACK.md`: which projects use which technology.
- `GRAPH_REPORT.md` and `knowledge-graph.json`: groups of related projects,
  hub technologies and surprising connections. Lines marked EXTRACTED were
  read from files; INFERRED ones were worked out and may be wrong.
- A project may be deleted from the Mac and still have a card (the card's
  `path` folder is missing). The card still tells you what it was. To bring
  the code back: `python3 -m brain restore <project>`.

If an MCP server called `second-brain` is connected, prefer its tools
(`search_projects`, `get_project_card`, `get_code_map`, `get_context`,
`query_graph`): they return the same information in fewer tokens.

When you learn something important about a project (a decision, a gotcha),
suggest adding it under **My notes** in its card, so the next AI knows too.
"""


def hub_name(kind: str, label: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9+#. -]+", "-", label).strip("- ")
    return {"type": "Type", "tech": "Tech", "topic": "Topic"}[kind] + " - " + safe


def tags_for(meta: Dict[str, object], tops: List[str]) -> List[str]:
    tags = ["project", "type/" + str(meta.get("type") or "other")]
    if meta.get("status"):
        tags.append("status/" + str(meta["status"]))
    for t in list(meta.get("frameworks") or []) + list(meta.get("languages") or []):  # type: ignore[operator]
        if str(t) not in GENERIC_TECH:
            tags.append("stack/" + re.sub(r"[^a-z0-9+#]+", "-", str(t).lower()).strip("-"))
    for t in tops:
        tags.append("topic/" + topic_id(t).split(":", 1)[1])
    seen: List[str] = []
    for t in tags:
        if t not in seen:
            seen.append(t)
    return seen


def write_obsidian(vault: Path) -> None:
    cards = load_all(vault)
    by_type: Dict[str, List[Dict[str, object]]] = defaultdict(list)
    by_tech: Dict[str, List[Dict[str, object]]] = defaultdict(list)
    by_topic: Dict[str, List[Dict[str, object]]] = defaultdict(list)
    for path, meta, body, notes in cards:
        tops = sorted(topics(mention_text(body, notes) + " " + str(meta.get("title") or "")))
        tags = tags_for(meta, tops)
        hubs = [hub_name("type", type_label(str(meta.get("type"))))]
        by_type[str(meta.get("type") or "other")].append(meta)
        for t in list(meta.get("frameworks") or []) + list(meta.get("languages") or []):  # type: ignore[operator]
            if str(t) not in GENERIC_TECH:
                by_tech[str(t)].append(meta)
                hubs.append(hub_name("tech", str(t)))
        for t in tops:
            by_topic[t].append(meta)
            hubs.append(hub_name("topic", t))
        # Tags (for Obsidian search and graph colours) and an "In the brain" line
        # with links to hubs and the code map, kept inside markers so it can be
        # rewritten safely every run.
        changed = meta.get("tags") != tags
        meta["tags"] = tags
        line = ("<!-- brain:hubs -->\n**In the brain:** " + " · ".join(f"[[{h}]]" for h in hubs) +
                (f" · code map: [[code/{meta['id']}|{meta['id']} code map]]" if load_map(vault, str(meta["id"])) else "") +
                "\n<!-- /brain:hubs -->\n")
        if "<!-- brain:hubs -->" in body:
            new_body = re.sub(r"<!-- brain:hubs -->.*?<!-- /brain:hubs -->\n", lambda _m: line, body, flags=re.S)
        else:
            new_body = re.sub(r"(\n## What it is|\n## Stack)", "\n" + line + r"\1", body, count=1)
        text = dump_front(meta) + new_body + notes
        if changed or text != path.read_text(encoding="utf-8"):
            path.write_text(text, encoding="utf-8")

    hub_dir = vault / "hubs"
    if hub_dir.exists():
        shutil.rmtree(hub_dir)  # fully regenerated each run
    hub_dir.mkdir()

    def hub(kind: str, label: str, items: List[Dict[str, object]], intro: str) -> None:
        lines = ["---", f"kind: {json.dumps(kind)}", f"tags: {json.dumps(['hub', 'hub/' + kind])}", "---", "",
                 f"# {label}", "", intro, ""]
        for m in sorted(items, key=lambda m: str(m["id"])):
            lines.append(f"- [[{m['id']}]]: {m.get('one_liner') or ''}")
        (hub_dir / f"{hub_name(kind, label)}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    for t, items in by_type.items():
        hub("type", type_label(t), items, f"{len(items)} projects of this type.")
    for t, items in by_tech.items():
        hub("tech", t, items, f"Projects that use {t}.")
    for t, items in by_topic.items():
        hub("topic", t, items, f"Projects about {t}.")

    write_code_notes(vault, cards)
    write_obsidian_config(vault)


def write_code_notes(vault: Path, cards) -> None:
    code_dir = vault / "code"
    code_dir.mkdir(exist_ok=True)
    keep = set()
    for path, meta, _, _ in cards:
        pid = str(meta["id"])
        cmap = load_map(vault, pid)
        if not cmap:
            continue
        keep.add(f"{pid}.md")
        lines = ["---", f"project: {json.dumps(pid)}", f"tags: {json.dumps(['code-map'])}",
                 f"files: {cmap.get('file_count')}", f"raw_tokens: {cmap.get('raw_tokens')}", "---", "",
                 f"# {meta.get('title')}: code map", "",
                 f"Project card: [[{pid}]]. The most important files first. "
                 f"Reading all {cmap.get('file_count')} files would cost about {cmap.get('raw_tokens')} tokens; "
                 "this page lets an AI open only the ones it needs.", ""]
        for f in list(cmap.get("files") or [])[:60]:  # type: ignore[arg-type]
            line = f"- `{f['path']}` ({f['lines']} lines)"
            if f.get("summary"):
                line += f": {f['summary']}"
            if f.get("symbols"):
                line += " · defines " + ", ".join(f"`{s}`" for s in f["symbols"][:8])
            if f.get("imports"):
                line += " · imports " + ", ".join(f"`{i}`" for i in f["imports"][:6])
            lines.append(line)
        (code_dir / f"{pid}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for old in code_dir.glob("*.md"):
        if old.name not in keep:
            old.unlink()


def write_obsidian_config(vault: Path) -> None:
    """Colour Obsidian's graph view by project type. Only written if missing,
    so your own Obsidian settings are never overwritten."""
    cfg_dir = vault / ".obsidian"
    cfg_dir.mkdir(exist_ok=True)
    graph = cfg_dir / "graph.json"
    if graph.exists():
        return
    groups = []
    for t in TYPES:
        rgb = int(COLORS[t].lstrip("#"), 16)
        groups.append({"query": f"tag:#type/{t}", "color": {"a": 1, "rgb": rgb}})
    groups.append({"query": "tag:#hub", "color": {"a": 1, "rgb": 0xE5E7EB}})
    groups.append({"query": "tag:#code-map", "color": {"a": 1, "rgb": 0x475569}})
    graph.write_text(json.dumps({"colorGroups": groups, "showTags": False, "showOrphans": True,
                                 "search": "-path:maps"}, indent=2), encoding="utf-8")
    app = cfg_dir / "app.json"
    if not app.exists():
        app.write_text(json.dumps({"userIgnoreFilters": ["maps/", "graph.html"]}, indent=2), encoding="utf-8")


def context_line(meta: Dict[str, object]) -> str:
    stack = ", ".join([str(x) for x in list(meta.get("frameworks") or [])[:3]] or
                      [str(x) for x in list(meta.get("languages") or [])[:2]])  # type: ignore[arg-type]
    where = "" if meta.get("path") else " (GitHub only)"
    return f"- {meta['id']} [{meta.get('type')}, {meta.get('status') or '?'}]{where}: {meta.get('one_liner') or ''}" + \
        (f" Stack: {stack}." if stack else "")


def write_context(vault: Path) -> None:
    cards = load_all(vault)
    groups: Dict[str, List[Dict[str, object]]] = defaultdict(list)
    for _, meta, _, _ in cards:
        groups[str(meta.get("type") or "other")].append(meta)
    lines = ["# All projects in one page", "",
             f"{len(cards)} projects. Read a project's card for more; see AI_GUIDE.md for the order to read things in.", ""]
    for t in TYPES:
        if groups.get(t):
            lines.append(f"## {type_label(t)}")
            lines += [context_line(m) for m in sorted(groups[t], key=lambda m: str(m["id"]))]
            lines.append("")
    (vault / "CONTEXT.md").write_text("\n".join(lines), encoding="utf-8")

    tech: Dict[str, List[str]] = defaultdict(list)
    for _, meta, _, _ in cards:
        for t in list(meta.get("frameworks") or []) + list(meta.get("languages") or []):  # type: ignore[operator]
            if str(meta["id"]) not in tech[str(t)]:
                tech[str(t)].append(str(meta["id"]))
    st = ["# Tech stack map", "", "Which projects use which technology, most used first.", ""]
    for t, ids in sorted(tech.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        st.append(f"- **{t}** ({len(ids)}): " + ", ".join(f"[[{i}]]" for i in sorted(ids)))
    (vault / "STACK.md").write_text("\n".join(st) + "\n", encoding="utf-8")

    (vault / "AI_GUIDE.md").write_text(GUIDE, encoding="utf-8")
    pointer = "Read `AI_GUIDE.md` first. It explains how to use this second brain without reading code.\n"
    for name in ("CLAUDE.md", "AGENTS.md"):
        (vault / name).write_text(pointer, encoding="utf-8")

    home = ["# Home", "", f"My second brain: {len(cards)} projects.", "",
            "- [[CONTEXT]]: every project in one line",
            "- [[STACK]]: who uses what",
            "- [[GRAPH_REPORT]]: groups of related projects and surprising links",
            "- [[README]]: projects by type, newest first",
            "- [[AI_GUIDE]]: how an AI should read this brain", "",
            "## Types", ""]
    for t in TYPES:
        if groups.get(t):
            home.append(f"- [[{hub_name('type', type_label(t))}|{type_label(t)}]] ({len(groups[t])})")
    home += ["", "Open the graph view (Cmd+G) to see everything connected. "
             "Coloured dots are projects (one colour per type), grey dots are hubs.", ""]
    (vault / "HOME.md").write_text("\n".join(home), encoding="utf-8")


def project_context(vault: Path, project: str, files: int = 25) -> Optional[str]:
    """The compact package an AI needs for one project: brief card + code map."""
    path = find_card(vault, project)
    if not path:
        return None
    meta, body, notes = read_card(path)
    brief = brief_card(meta, body, notes)
    cmap = load_map(vault, str(meta["id"]))
    out = brief
    if cmap:
        out += "\n\n## Code map\n" + render_map(cmap, limit=files)
        out += (f"\n\n(This context is about {estimate_tokens(len(out))} tokens; reading all "
                f"{cmap.get('file_count')} files would be about {cmap.get('raw_tokens')}.)")
    return out


def brief_card(meta: Dict[str, object], body: str, notes: str) -> str:
    """The card without the long parts: header facts, what it is, run steps,
    next steps, related and the user's own notes."""
    keep = ["What it is", "How to run", "Next steps", "Decisions"]
    lines = [f"# {meta.get('title')} ({meta['id']})", str(meta.get("one_liner") or ""),
             f"Type: {type_label(str(meta.get('type')))} · status: {meta.get('status') or '?'} · "
             f"stack: {', '.join(list(meta.get('frameworks') or []) + list(meta.get('languages') or []))}"]  # type: ignore[operator]
    if meta.get("remote"):
        lines.append(f"Repo: {meta['remote']}")
    loc = meta.get("path")
    lines.append(f"On disk: {loc}" if loc else "On disk: not on this Mac (restore with: python3 -m brain restore "
                 f"{meta['id']})")
    for sec in keep:
        m = re.search(rf"## {sec}\n(.*?)(?=\n## |\n<!--|\Z)", body, re.S)
        if m and "_Nothing found yet._" not in m.group(1) and m.group(1).strip():
            lines.append(f"\n## {sec}\n" + m.group(1).strip())
    if meta.get("related"):
        lines.append("\nRelated: " + ", ".join(str(r) for r in meta["related"]))  # type: ignore[union-attr]
    mine = re.sub(r"<!-- brain:notes -->\s*## My notes\s*", "", notes)
    mine = re.sub(r"_Write anything here:.*?forever\._", "", mine, flags=re.S).strip()
    if mine:
        lines.append("\n## My notes (written by Vinay)\n" + mine)
    return "\n".join(lines)


def publish_all(vault: Path) -> None:
    write_obsidian(vault)
    write_kgraph(vault)
    write_context(vault)
    write_graph(vault)
