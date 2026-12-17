"""Command line: ``python3 -m brain <command>``."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

from .cards import find_card, load_all, read_card, resume_prompt
from .config import load_config
from .graph import write_graph
from .indexer import index_projects
from .search import search

REPO = Path(__file__).resolve().parent.parent

PLIST = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.secondbrain.refresh</string>
  <key>ProgramArguments</key>
  <array><string>/bin/bash</string><string>{script}</string></array>
  <key>StartCalendarInterval</key>
  <dict><key>Weekday</key><integer>0</integer><key>Hour</key><integer>11</integer><key>Minute</key><integer>0</integer></dict>
  <key>StandardOutPath</key><string>{log}</string>
  <key>StandardErrorPath</key><string>{log}</string>
</dict>
</plist>
"""


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="brain", description="A second brain for all your projects.")
    p.add_argument("--config", type=Path, default=REPO / "brain.config.json", help="path to brain.config.json")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("index", help="scan your project folders and write or refresh cards")
    s.add_argument("paths", nargs="*", type=Path, help="folders to scan (default: roots in the config)")
    s.add_argument("--force", action="store_true", help="rewrite every card, even unchanged ones")
    s.add_argument("--no-ai", action="store_true", help="do not call Claude, even if a key is set")

    s = sub.add_parser("seed-github", help="make cards for your GitHub repos (even ones not on this Mac)")
    s.add_argument("user")
    s.add_argument("--forks", action="store_true", help="include forks")
    s.add_argument("--no-ai", action="store_true")

    sub.add_parser("graph", help="build graph.html, the visual map")

    s = sub.add_parser("search", help="find projects by words, e.g. 'chrome extension react'")
    s.add_argument("query", nargs="+")

    s = sub.add_parser("show", help="print a project's card")
    s.add_argument("project")

    s = sub.add_parser("resume", help="print a prompt to paste into Claude to pick a project back up")
    s.add_argument("project")

    s = sub.add_parser("restore", help="clone a deleted project back from GitHub")
    s.add_argument("project")
    s.add_argument("--to", type=Path, help="parent folder (default: first root in the config)")

    s = sub.add_parser("context", help="print the compact AI context for one project (card + code map)")
    s.add_argument("project")

    s = sub.add_parser("files", help="find files across all projects, e.g. 'payment webhook'")
    s.add_argument("query", nargs="+")

    s = sub.add_parser("query", help="walk the knowledge graph from a project, tech or topic")
    s.add_argument("start")
    s.add_argument("--depth", type=int, default=2)

    sub.add_parser("export", help="rewrite CONTEXT.md, STACK.md, Obsidian hubs and the knowledge graph")
    sub.add_parser("bench", help="show how many tokens the brain saves compared with reading the code")
    sub.add_parser("mcp", help="run the MCP server (AI apps start this for you)")

    s = sub.add_parser("watch", help="keep the brain up to date: re-index every few minutes")
    s.add_argument("--every", type=float, default=10, help="minutes between checks (default 10)")

    sub.add_parser("status", help="which projects are on this Mac and which only live in the brain")
    sub.add_parser("schedule", help="write a weekly auto-refresh job for macOS (you load it yourself)")

    args = p.parse_args(argv)
    cfg = load_config(args.config)
    vault = cfg.vault_path

    if args.cmd == "index":
        if args.no_ai:
            cfg.use_ai = False
        if not os.environ.get("ANTHROPIC_API_KEY") and cfg.use_ai:
            print("No ANTHROPIC_API_KEY set: cards are built from READMEs and manifests (free).")
        roots = [x.expanduser().resolve() for x in args.paths] if args.paths else None
        if roots is None and not cfg.root_paths():
            print("None of the folders in brain.config.json exist. Pass a folder: python3 -m brain index ~/Developer")
            return 1
        index_projects(cfg, roots=roots, force=args.force)
        out = write_graph(vault)
        print(f"Map updated: {out}")
    elif args.cmd == "seed-github":
        from .github import seed_from_github
        if args.no_ai:
            cfg.use_ai = False
        seed_from_github(cfg, args.user, include_forks=args.forks)
        write_graph(vault)
    elif args.cmd == "graph":
        print(write_graph(vault))
    elif args.cmd == "search":
        results = search(vault, " ".join(args.query))
        if not results:
            print("Nothing found.")
        for score, meta, snip in results:
            print(f"\n{meta['title']}  [{meta.get('type')}]  ({score:.1f})")
            print(f"  {meta.get('one_liner') or ''}")
            if snip:
                print(f"  … {snip}")
    elif args.cmd in ("show", "resume", "restore"):
        path = find_card(vault, args.project.lower())
        if not path:
            print(f"No card called '{args.project}'. Try: python3 -m brain search {args.project}")
            return 1
        meta, body, notes = read_card(path)
        if args.cmd == "show":
            print(path.read_text(encoding="utf-8"))
        elif args.cmd == "resume":
            print(resume_prompt(meta) + "\n\n---\n\n" + path.read_text(encoding="utf-8"))
        else:
            if not meta.get("remote"):
                print("This project has no GitHub remote, so it cannot be restored.")
                return 1
            parent = args.to or (cfg.root_paths()[0] if cfg.root_paths() else Path.home() / "Developer")
            dest = parent.expanduser() / str(meta["id"])
            if dest.exists():
                print(f"Already there: {dest}")
                return 0
            parent.expanduser().mkdir(parents=True, exist_ok=True)
            print(f"Cloning {meta['remote']} into {dest} …")
            return subprocess.call(["git", "clone", str(meta["remote"]) + ".git", str(dest)])
    elif args.cmd == "context":
        from .publish import project_context
        out = project_context(vault, args.project.lower())
        if out is None:
            print(f"No card called '{args.project}'.")
            return 1
        print(out)
    elif args.cmd == "files":
        from .search import search_files
        for score, meta, f in search_files(vault, " ".join(args.query)):
            print(f"{meta['id']}: {f}  ({score})")
    elif args.cmd == "query":
        from .kgraph import neighbourhood
        print(neighbourhood(vault, args.start, depth=args.depth))
    elif args.cmd == "export":
        from .publish import publish_all
        publish_all(vault)
        print(f"Updated CONTEXT.md, STACK.md, AI_GUIDE.md, HOME.md, hubs/, code/, GRAPH_REPORT.md in {vault}")
    elif args.cmd == "bench":
        from .bench import bench
        print(bench(vault))
    elif args.cmd == "mcp":
        from .mcp import serve
        serve(vault)
    elif args.cmd == "watch":
        import time
        print(f"Watching {', '.join(str(r) for r in cfg.root_paths())} every {args.every:g} min. Ctrl+C to stop.")
        try:
            while True:
                st = index_projects(cfg, quiet=True)
                if st.new or st.updated:
                    print(time.strftime("%H:%M") + "  " + st.line())
                time.sleep(max(args.every, 0.1) * 60)
        except KeyboardInterrupt:
            print("Stopped.")
    elif args.cmd == "status":
        on, off, never = [], [], []
        for _, meta, _, _ in load_all(vault):
            loc = meta.get("path")
            if not loc:
                never.append(meta)
            elif os.path.isdir(os.path.expanduser(str(loc))):
                on.append(meta)
            else:
                off.append(meta)
        print(f"On this Mac: {len(on)}  ·  deleted locally but remembered: {len(off)}  ·  only from GitHub: {len(never)}")
        for m in off:
            print(f"  - {m['id']} (was at {m['path']})  → python3 -m brain restore {m['id']}")
    elif args.cmd == "schedule":
        script = REPO / "scripts" / "refresh.sh"
        log = REPO / ".brain-refresh.log"
        out = REPO / "scripts" / "com.secondbrain.refresh.plist"
        out.write_text(PLIST.format(script=script, log=log), encoding="utf-8")
        print(f"Wrote {out}\nIt runs every Sunday at 11:00. To turn it on, run:\n")
        print(f"  cp '{out}' ~/Library/LaunchAgents/ && launchctl load ~/Library/LaunchAgents/com.secondbrain.refresh.plist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
