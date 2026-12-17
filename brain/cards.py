"""Read and write project cards (markdown files with a small header).

A card has three parts:

1. **Frontmatter** (the header between ``---`` lines): facts that tools read.
2. **Generated body**: rewritten every time the project changes.
3. **My notes**: everything below ``<!-- brain:notes -->``. The indexer never
   touches it, so this is where you write decisions, ideas and context
   that only lives in your head.
"""

from __future__ import annotations

import datetime as _dt
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .classify import type_label

NOTES_MARK = "<!-- brain:notes -->"
REL_START = "<!-- brain:related -->"
REL_END = "<!-- /brain:related -->"

DEFAULT_NOTES = (
    NOTES_MARK
    + "\n## My notes\n\n"
    + "_Write anything here: why you built it, decisions, ideas, what broke. "
    + "The indexer keeps this part forever._\n"
)

FRONT_KEYS = [
    "id", "title", "type", "status", "one_liner", "languages", "frameworks",
    "remote", "path", "last_commit", "commits", "related", "fingerprint",
    "summary_source", "indexed_at",
]


def slugify(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "project"


def dump_front(meta: Dict[str, object]) -> str:
    """Write frontmatter. Values are JSON, which is also valid YAML."""
    lines = ["---"]
    keys = [k for k in FRONT_KEYS if k in meta] + sorted(k for k in meta if k not in FRONT_KEYS)
    for k in keys:
        v = meta[k]
        if v is None or v == "" or v == []:
            continue
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def parse_card(text: str) -> Tuple[Dict[str, object], str, str]:
    """Split a card into (frontmatter, generated body, notes part)."""
    meta: Dict[str, object] = {}
    body = text
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" not in line:
                    continue
                k, v = line.split(":", 1)
                v = v.strip()
                try:
                    meta[k.strip()] = json.loads(v)
                except ValueError:
                    meta[k.strip()] = v.strip('"')
            body = text[end + 5:]
    notes = ""
    if NOTES_MARK in body:
        body, notes = body.split(NOTES_MARK, 1)
        notes = NOTES_MARK + notes
    return meta, body, notes


def read_card(path: Path) -> Tuple[Dict[str, object], str, str]:
    return parse_card(path.read_text(encoding="utf-8"))


def bullets(items: List[str]) -> str:
    return "\n".join(f"- {i}" for i in items) if items else "- _Nothing found yet._"


def related_block(related: List[Dict[str, str]]) -> str:
    if not related:
        lines = "- _No close links found yet._"
    else:
        lines = "\n".join(f"- [[{r['id']}]] ({r['reason']})" for r in related)
    return f"{REL_START}\n{lines}\n{REL_END}"


def resume_prompt(meta: Dict[str, object]) -> str:
    where = meta.get("path") or "(not on disk; restore it first with `python3 -m brain restore " + str(meta.get("id")) + "`)"
    return (
        f"I'm picking up my project **{meta.get('title')}** again. "
        f"Read this card first instead of the whole codebase. "
        f"The code is at {where}. "
        f"Start by checking the 'Next steps' and 'My notes' sections, then tell me "
        f"the 3 most useful things to do next and which files you need to open for them."
    )


def render_card(meta: Dict[str, object], summary: Dict[str, object], facts: Dict[str, object],
                notes: str = "") -> str:
    title = str(meta["title"])
    parts = [dump_front(meta), f"# {title}\n", f"> {summary.get('one_liner', '')}\n"]

    info = [f"**Type:** {type_label(str(meta['type']))}", f"**Status:** {meta.get('status', '?')}"]
    if meta.get("remote"):
        info.append(f"**Repo:** {meta['remote']}")
    if meta.get("last_commit"):
        info.append(f"**Last commit:** {meta['last_commit']}")
    parts.append(" · ".join(info) + "\n")

    if summary.get("what"):
        parts.append("## What it is\n\n" + str(summary["what"]).strip() + "\n")

    stack = list(facts.get("languages") or []) + [f for f in (facts.get("frameworks") or [])
                                                  if f not in (facts.get("languages") or [])]  # type: ignore[operator]
    parts.append("## Stack\n\n" + (", ".join(stack) if stack else "_Unknown_") + "\n")
    parts.append("## Architecture and key files\n\n" + bullets(list(summary.get("architecture") or [])) + "\n")  # type: ignore[arg-type]

    run = list(summary.get("run") or [])  # type: ignore[arg-type]
    if run:
        parts.append("## How to run\n\n```bash\n" + "\n".join(run) + "\n```\n")
    else:
        parts.append("## How to run\n\n_Not clear from the files. Add it to My notes once you know._\n")

    if summary.get("decisions"):
        parts.append("## Decisions\n\n" + bullets(list(summary["decisions"])) + "\n")  # type: ignore[arg-type]
    parts.append("## Next steps\n\n" + bullets(list(summary.get("next_steps") or [])) + "\n")  # type: ignore[arg-type]

    todos = list(facts.get("todos") or [])  # type: ignore[arg-type]
    if todos:
        parts.append("## TODOs found in the code\n\n" + bullets([f"`{t}`" for t in todos]) + "\n")

    parts.append("## Related projects\n\n" + related_block(list(meta.get("related_detail") or [])) + "\n")  # type: ignore[arg-type]
    parts.append("## Resume this project\n\nPaste this into Claude:\n\n> " + resume_prompt(meta) + "\n")
    parts.append(notes.strip() + "\n" if notes.strip() else DEFAULT_NOTES)
    text = "\n".join(parts)
    # related_detail is only used for rendering, never stored.
    return text


def now_iso() -> str:
    return _dt.datetime.now().replace(microsecond=0).isoformat()


def load_all(vault: Path) -> List[Tuple[Path, Dict[str, object], str, str]]:
    out = []
    for p in sorted(vault.rglob("*.md")):
        if p.name in ("README.md", "INDEX.md") or "graph" in p.parts:
            continue
        meta, body, notes = read_card(p)
        if meta.get("id"):
            out.append((p, meta, body, notes))
    return out


def find_card(vault: Path, project_id: str) -> Optional[Path]:
    for p, meta, _, _ in load_all(vault):
        if meta.get("id") == project_id:
            return p
    return None
