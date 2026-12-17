"""Seed the vault from GitHub: clone each repo for a moment, index it, delete it.

This is how a project you deleted from your Mac (or never had there)
still gets a card. Clones are shallow (only the latest commit) and live
in a temporary folder that is removed afterwards.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from typing import Dict, List

from .config import Config
from .indexer import index_projects


def list_repos(user: str, include_forks: bool = False) -> List[Dict[str, object]]:
    """Use the GitHub CLI if it is installed (sees private repos), else the public API."""
    repos: List[Dict[str, object]] = []
    if shutil.which("gh"):
        out = subprocess.run(
            ["gh", "repo", "list", user, "--limit", "400", "--json", "name,url,isFork,isPrivate"],
            capture_output=True, text=True,
        )
        if out.returncode == 0:
            for r in json.loads(out.stdout):
                repos.append({"name": r["name"], "url": r["url"], "fork": r["isFork"]})
    if not repos:
        page = 1
        while True:
            url = f"https://api.github.com/users/{user}/repos?per_page=100&page={page}"
            with urllib.request.urlopen(url, timeout=30) as resp:
                batch = json.loads(resp.read().decode())
            if not batch:
                break
            repos += [{"name": r["name"], "url": r["html_url"], "fork": r["fork"]} for r in batch]
            page += 1
    return [r for r in repos if include_forks or not r["fork"]]


def seed_from_github(cfg: Config, user: str, include_forks: bool = False) -> None:
    repos = list_repos(user, include_forks)
    print(f"{len(repos)} repos on GitHub for {user}.")
    with tempfile.TemporaryDirectory(prefix="brain-seed-") as tmp:
        root = Path(tmp)
        for r in repos:
            dest = root / str(r["name"])
            res = subprocess.run(["git", "clone", "--depth", "1", "-q", str(r["url"]) + ".git", str(dest)],
                                 capture_output=True, text=True)
            if res.returncode != 0:
                print(f"  ! could not clone {r['name']}")
        # record_path=False: these temporary folders are not where the code lives.
        index_projects(cfg, roots=[root], record_path=False)
