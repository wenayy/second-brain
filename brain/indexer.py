"""The main job: scan folders, write or refresh one card per project."""

from __future__ import annotations

import json
import re

from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .cards import dump_front, load_all, now_iso, render_card, slugify
from .codemap import build_map, load_map, save_map
from .classify import TYPES, classify, type_folder, type_label
from .config import Config
from .extract import extract, normalize_remote
from .links import apply_links
from .scanner import find_projects, fingerprint, git
from .summarize import summarize


def pretty_path(p: Path) -> str:
    """Show paths with ~ so the vault does not depend on one machine's home folder."""
    home = str(Path.home())
    s = str(p)
    return "~" + s[len(home):] if s.startswith(home) else s


def project_id(project: Path) -> Tuple[str, Optional[str]]:
    remote = None
    if (project / ".git").exists():
        r = git(project, "config", "--get", "remote.origin.url")
        if r:
            remote = normalize_remote(r)
    name = remote.rstrip("/").rsplit("/", 1)[-1] if remote else project.name
    return slugify(name), remote


def short_title(readme_title: str, folder: str) -> str:
    """Prefer a short, clean name: 'Pluck – Instagram Reels Downloader' -> 'Pluck'."""
    t = re.sub(r"[*_`]", "", readme_title).strip()
    t = re.split(r"\s+[–—|:-]\s+|:\s", t, maxsplit=1)[0].strip()
    t = re.sub(r"^[^\w]+", "", t).strip()
    if not t or len(t) > 40 or t.lower().startswith(("welcome", "about", "readme", "hi ")):
        return folder
    return t


class Stats:
    def __init__(self) -> None:
        self.new = self.updated = self.unchanged = self.moved = 0
        self.ai_calls = 0

    def line(self) -> str:
        return (f"{self.new} new, {self.updated} updated, {self.unchanged} unchanged "
                f"(no tokens spent), {self.ai_calls} AI summaries")


def index_projects(cfg: Config, roots: Optional[List[Path]] = None, force: bool = False,
                   record_path: bool = True, post=None, quiet: bool = False) -> Stats:
    vault = cfg.vault_path
    vault.mkdir(parents=True, exist_ok=True)
    stats = Stats()

    existing: Dict[str, Tuple[Path, Dict[str, object], str, str]] = {}
    by_remote: Dict[str, str] = {}
    by_fp: Dict[str, str] = {}
    for path, meta, body, notes in load_all(vault):
        existing[str(meta["id"])] = (path, meta, body, notes)
        if meta.get("remote"):
            by_remote[str(meta["remote"]).lower()] = str(meta["id"])
        elif meta.get("fingerprint"):
            by_fp[str(meta["fingerprint"])] = str(meta["id"])

    projects = find_projects(roots if roots is not None else cfg.root_paths(), cfg)
    if not quiet:
        print(f"Found {len(projects)} projects.")

    for project in projects:
        pid, remote = project_id(project)
        if remote and remote.lower() in by_remote:
            pid = by_remote[remote.lower()]
        old = existing.get(pid)
        if old and remote and old[1].get("remote") and str(old[1]["remote"]).lower() != remote.lower():
            pid = f"{pid}-{slugify(project.parent.name)}"  # same name, different project
            old = existing.get(pid)

        fp = fingerprint(project, cfg)
        # A project's identity is its GitHub remote, never its folder path, so a
        # deleted and re-cloned (or moved) folder finds its old card and notes.
        # Folders without git are recognised by their content fingerprint.
        if not remote and pid not in existing and fp in by_fp:
            pid = by_fp[fp]
            old = existing.get(pid)
        shown_path = pretty_path(project) if record_path else None

        if old and old[1].get("fingerprint") == fp and not force:
            stats.unchanged += 1
            path, meta, body, notes = old
            if record_path and meta.get("path") != shown_path:
                meta["path"] = shown_path
                path.write_text(dump_front(meta) + body + notes, encoding="utf-8")
            if load_map(vault, pid) is None:
                save_map(vault, pid, build_map(project, cfg))
            continue

        if not quiet:
            print(f"  • {pid}: {'refreshing' if old else 'new'}")
        facts = extract(project, cfg)
        type_id = classify(facts)
        if remote and remote.rstrip("/").split("/")[-2:][0].lower() == remote.rstrip("/").split("/")[-1].lower():
            type_id = "other"  # the GitHub profile README repo (user/user)
        use_ai = cfg.use_ai
        summary = summarize(facts, cfg.model, use_ai=use_ai, post=post)
        if summary.get("source") == "claude":
            stats.ai_calls += 1

        title = short_title(str(facts.get("readme_title") or ""), project.name)
        meta = {
            "id": pid,
            "title": str(title),
            "type": type_id,
            "status": summary.get("status"),
            "one_liner": summary.get("one_liner"),
            "languages": facts.get("languages"),
            "frameworks": facts.get("frameworks"),
            "remote": remote,
            "path": shown_path if record_path else (old[1].get("path") if old else None),
            "last_commit": facts.get("last_commit_date"),
            "commits": facts.get("commit_count"),
            "related": old[1].get("related") if old else [],
            "fingerprint": fp,
            "summary_source": summary.get("source"),
            "indexed_at": now_iso(),
        }
        notes = old[3] if old else ""
        save_map(vault, pid, build_map(project, cfg))
        target = vault / type_folder(type_id) / f"{pid}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render_card(meta, summary, facts, notes), encoding="utf-8")
        if old and old[0] != target and old[0].exists():
            old[0].unlink()
            stats.moved += 1
        existing[pid] = (target, meta, "", notes)
        if remote:
            by_remote[remote.lower()] = pid
        if old:
            stats.updated += 1
        else:
            stats.new += 1

    apply_links(vault)
    write_index(vault)
    from .publish import publish_all
    publish_all(vault)
    if not quiet:
        print("Done: " + stats.line())
    return stats


def write_index(vault: Path) -> None:
    """Write README.md (a map of the vault by type) and brain.json (for tools and AI)."""
    cards = load_all(vault)
    groups: Dict[str, List[Dict[str, object]]] = {}
    records = []
    for path, meta, _, _ in cards:
        groups.setdefault(str(meta.get("type", "other")), []).append(meta)
        rec = {k: meta.get(k) for k in ("id", "title", "type", "status", "one_liner", "languages",
                                         "frameworks", "remote", "path", "last_commit", "related")}
        rec["card"] = path.relative_to(vault).as_posix()
        records.append(rec)

    lines = [
        "# My second brain",
        "",
        f"{len(cards)} projects, grouped by type. Each card says what the project is, "
        "how it is built, how to run it and what to do next.",
        "",
        "Open `graph.html` in a browser to see everything as a map, or open this folder in Obsidian.",
        "",
    ]
    for type_id in TYPES:
        items = groups.get(type_id)
        if not items:
            continue
        lines.append(f"## {type_label(type_id)} ({len(items)})")
        lines.append("")
        for m in sorted(items, key=lambda m: str(m.get("last_commit") or ""), reverse=True):
            when = f" · {m['last_commit']}" if m.get("last_commit") else ""
            lines.append(f"- [[{m['id']}]]: {m.get('one_liner') or ''}{when}")
        lines.append("")
    (vault / "README.md").write_text("\n".join(lines), encoding="utf-8")
    (vault / "brain.json").write_text(json.dumps(sorted(records, key=lambda r: str(r["id"])), indent=1,
                                                 ensure_ascii=False), encoding="utf-8")
