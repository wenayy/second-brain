"""Find project folders on disk and fingerprint them.

A folder counts as a *project* when it has a ``.git`` folder or a known
manifest file (``package.json``, ``Package.swift`` and so on). Once a
project is found we do not walk deeper into it.
"""

from __future__ import annotations

import fnmatch
import hashlib
import os
import subprocess
from pathlib import Path
from typing import Iterable, Iterator, List, Optional

from .config import Config

MANIFESTS = [
    "package.json", "pyproject.toml", "requirements.txt", "setup.py",
    "Cargo.toml", "go.mod", "Package.swift", "pom.xml", "build.gradle",
    "build.gradle.kts", "Gemfile", "composer.json", "manifest.json",
    "pubspec.yaml", "CMakeLists.txt", "Makefile", "deno.json",
]

PROJECT_SUFFIXES = (".xcodeproj", ".xcworkspace")


def is_secret(name: str, patterns: Iterable[str]) -> bool:
    low = name.lower()
    return any(fnmatch.fnmatch(low, p.lower()) for p in patterns)


def is_project(path: Path) -> bool:
    try:
        names = set(os.listdir(path))
    except OSError:
        return False
    if ".git" in names:
        return True
    if names & set(MANIFESTS):
        return True
    return any(n.endswith(PROJECT_SUFFIXES) for n in names)


def find_projects(roots: List[Path], cfg: Config) -> List[Path]:
    """Walk each root (up to ``cfg.max_depth`` levels) and return project folders."""
    found: List[Path] = []
    seen = set()
    ignore = set(cfg.ignore_dirs)
    vault = cfg.vault_path

    def walk(path: Path, depth: int) -> None:
        real = path.resolve()
        if real in seen or real == vault:
            return
        seen.add(real)
        if is_project(path):
            found.append(real)
            return
        if depth >= cfg.max_depth:
            return
        try:
            entries = sorted(os.scandir(path), key=lambda e: e.name.lower())
        except OSError:
            return
        for e in entries:
            if not e.is_dir(follow_symlinks=False):
                continue
            if e.name in ignore or e.name.startswith("."):
                continue
            walk(Path(e.path), depth + 1)

    for root in roots:
        walk(root, 0)
    return found


def iter_files(project: Path, cfg: Config, limit: int = 5000) -> Iterator[Path]:
    """Yield project files, skipping ignored folders and secret files."""
    ignore = set(cfg.ignore_dirs)
    count = 0
    for dirpath, dirnames, filenames in os.walk(project):
        dirnames[:] = sorted(
            d for d in dirnames if d not in ignore and not d.startswith(".")
        )
        for f in sorted(filenames):
            if f.startswith(".") and f not in (".gitignore",):
                continue
            if is_secret(f, cfg.secret_patterns):
                continue
            yield Path(dirpath) / f
            count += 1
            if count >= limit:
                return


def git(project: Path, *args: str) -> Optional[str]:
    try:
        out = subprocess.run(
            ["git", "-C", str(project), *args],
            capture_output=True, text=True, timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if out.returncode != 0:
        return None
    return out.stdout.strip()


def fingerprint(project: Path, cfg: Config) -> str:
    """A short hash that only changes when the project's *content* changes.

    It deliberately ignores file dates, so deleting a folder and cloning it
    again from GitHub gives the same fingerprint, and no tokens are spent
    summarising it a second time.
    """
    h = hashlib.sha256()
    head = git(project, "rev-parse", "HEAD") if (project / ".git").exists() else None
    if head:
        h.update(b"git:" + head.encode())
        # Uncommitted edits also count as a change.
        dirty = git(project, "status", "--porcelain", "--untracked-files=no")
        if dirty:
            h.update(dirty.encode())
            for line in dirty.splitlines():
                rel = line[3:].strip()
                fp = project / rel
                if fp.is_file() and not is_secret(fp.name, cfg.secret_patterns):
                    try:
                        h.update(fp.read_bytes()[:200_000])
                    except OSError:
                        pass
        return h.hexdigest()[:16]
    for fp in iter_files(project, cfg, limit=3000):
        rel = fp.relative_to(project).as_posix()
        try:
            size = fp.stat().st_size
        except OSError:
            continue
        h.update(f"{rel}:{size}\n".encode())
        if size < 200_000:
            try:
                h.update(fp.read_bytes())
            except OSError:
                pass
    return h.hexdigest()[:16]
