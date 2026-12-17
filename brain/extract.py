"""Pull facts out of a project folder without any AI.

This is the "no API key" path: it reads the README, manifest files, the
folder layout and git history, and turns them into plain facts. The AI
summary (when available) is built on top of these same facts.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional

from .config import Config
from .scanner import git, is_secret, iter_files

EXT_LANG = {
    ".py": "python", ".ipynb": "jupyter", ".js": "javascript", ".jsx": "javascript",
    ".mjs": "javascript", ".cjs": "javascript", ".ts": "typescript", ".tsx": "typescript",
    ".swift": "swift", ".m": "objective-c", ".mm": "objective-c", ".go": "go",
    ".rs": "rust", ".java": "java", ".kt": "kotlin", ".rb": "ruby", ".php": "php",
    ".c": "c", ".h": "c", ".cpp": "c++", ".cc": "c++", ".hpp": "c++", ".cs": "c#",
    ".dart": "dart", ".sol": "solidity", ".vue": "vue", ".svelte": "svelte",
    ".html": "html", ".css": "css", ".scss": "css", ".sh": "shell", ".sql": "sql",
    ".r": "r", ".lua": "lua",
}

# Dependency name (or prefix) -> friendly framework name.
FRAMEWORKS = {
    "react": "react", "next": "next.js", "vue": "vue", "svelte": "svelte",
    "@angular/core": "angular", "express": "express", "fastify": "fastify",
    "hono": "hono", "@trpc/server": "trpc", "prisma": "prisma",
    "@prisma/client": "prisma", "mongoose": "mongodb", "tailwindcss": "tailwind",
    "electron": "electron", "react-native": "react-native", "expo": "expo",
    "socket.io": "websockets", "ws": "websockets", "recoil": "recoil",
    "redux": "redux", "@reduxjs/toolkit": "redux", "jest": "jest", "vitest": "vitest",
    "openai": "openai", "@anthropic-ai/sdk": "anthropic", "anthropic": "anthropic",
    "langchain": "langchain", "@langchain/core": "langchain", "langgraph": "langgraph",
    "llama-index": "llamaindex", "llama_index": "llamaindex", "crewai": "crewai",
    "autogen": "autogen", "chromadb": "chromadb", "pinecone": "pinecone",
    "faiss-cpu": "faiss", "qdrant-client": "qdrant", "sentence-transformers": "embeddings",
    "transformers": "huggingface", "torch": "pytorch", "tensorflow": "tensorflow",
    "scikit-learn": "scikit-learn", "sklearn": "scikit-learn", "pandas": "pandas",
    "numpy": "numpy", "streamlit": "streamlit", "gradio": "gradio",
    "fastapi": "fastapi", "flask": "flask", "django": "django", "uvicorn": "fastapi",
    "pydantic": "pydantic", "sqlalchemy": "sqlalchemy", "celery": "celery",
    "redis": "redis", "playwright": "playwright", "puppeteer": "puppeteer",
    "selenium": "selenium", "yt-dlp": "yt-dlp", "ffmpeg-python": "ffmpeg",
    "moviepy": "ffmpeg", "whisper": "whisper", "openai-whisper": "whisper",
    "ethers": "web3", "web3": "web3", "@solana/web3.js": "solana", "hardhat": "web3",
    "discord.js": "discord", "discord.py": "discord", "telegraf": "telegram",
    "python-telegram-bot": "telegram", "stripe": "stripe", "razorpay": "razorpay",
    "supabase": "supabase", "@supabase/supabase-js": "supabase", "firebase": "firebase",
    "plotly": "plotly", "matplotlib": "matplotlib", "duckdb": "duckdb",
}

SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9_\-]{16,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_\-]{30,}|xox[baprs]-[A-Za-z0-9\-]{10,})"
)

TODO_RE = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b[:\s-]*(.{3,120})")


def redact(text: str) -> str:
    """Hide anything that looks like an API key or token."""
    return SECRET_RE.sub("[redacted]", text)


def read_text(path: Path, limit: int = 60_000) -> str:
    try:
        data = path.read_bytes()[:limit]
    except OSError:
        return ""
    return redact(data.decode("utf-8", errors="ignore"))


def find_readme(project: Path) -> Optional[Path]:
    for name in ("README.md", "readme.md", "Readme.md", "README.MD", "README.rst",
                 "README.txt", "README"):
        p = project / name
        if p.is_file():
            return p
    return None


def clean_markdown(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)  # images and badges
    text = re.sub(r"\[\s*\]\([^)]*\)", "", text)  # empty links left by badges
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)  # links -> text
    return text


BOILERPLATE = (
    "this template provides a minimal setup", "bootstrapped with `create-next-app`",
    "bootstrapped with create-next-app", "this turborepo starter is maintained",
    "here are your instructions", "getting started with create react app",
    "this project was bootstrapped", "this project was generated with",
    "currently, two official plugins are available", "first, run the development server",
    "run the following command:", "this turborepo includes",
)


def is_boilerplate(text: str) -> bool:
    low = text.lower()
    return any(b in low for b in BOILERPLATE)


def readme_intro(text: str, max_chars: int = 600) -> str:
    """First real paragraph(s) of a README: skip titles, badges and tables."""
    text = clean_markdown(text)
    if is_boilerplate(text[:3000]):
        return ""  # an untouched starter-template README says nothing about the project
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    paras = []
    for block in re.split(r"\n\s*\n", text):
        b = block.strip()
        if not b or b.startswith("#") or b.startswith("|") or b.startswith("---"):
            continue
        lines = [ln.strip().lstrip(">").strip() for ln in b.splitlines()]
        b = " ".join(ln for ln in lines if ln and not ln.startswith("#"))
        if len(b) < 25 or is_boilerplate(b):
            continue
        paras.append(b)
        if sum(len(p) for p in paras) > max_chars // 2:
            break
    out = " ".join(paras)
    if len(out) > max_chars:
        out = out[: max_chars - 1].rsplit(" ", 1)[0] + "…"
    return out


def readme_title(text: str) -> Optional[str]:
    for line in clean_markdown(text).splitlines():
        m = re.match(r"^#\s+(.+)", line.strip())
        if m:
            return m.group(1).strip()
    return None


def readme_section(text: str, keywords: List[str], max_chars: int = 900) -> str:
    """Return the body of the first README section whose heading matches a keyword."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if not m:
            continue
        heading = m.group(2).lower()
        if any(k in heading for k in keywords):
            level = len(m.group(1))
            body = []
            for nxt in lines[i + 1:]:
                m2 = re.match(r"^(#{1,4})\s+", nxt)
                if m2 and len(m2.group(1)) <= level:
                    break
                body.append(nxt)
            out = "\n".join(body).strip()
            if len(out) > max_chars:
                out = out[:max_chars].rsplit("\n", 1)[0] + "\n…"
            return out
    return ""


def parse_requirements(text: str) -> List[str]:
    deps = []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if not line or line.startswith("-"):
            continue
        name = re.split(r"[<>=!~\[; ]", line, maxsplit=1)[0].strip().lower()
        if name:
            deps.append(name)
    return deps


def parse_pyproject(text: str) -> Dict[str, object]:
    out: Dict[str, object] = {}
    m = re.search(r'^name\s*=\s*"([^"]+)"', text, re.M)
    if m:
        out["name"] = m.group(1)
    m = re.search(r'^description\s*=\s*"([^"]+)"', text, re.M)
    if m:
        out["description"] = m.group(1)
    deps = []
    m = re.search(r"dependencies\s*=\s*\[(.*?)\]", text, re.S)
    if m:
        for d in re.findall(r'"([^"]+)"', m.group(1)):
            deps.append(re.split(r"[<>=!~\[; ]", d, maxsplit=1)[0].lower())
    for d in re.findall(r"^([A-Za-z0-9_\-]+)\s*=", text.split("[tool.poetry.dependencies]")[-1], re.M) \
            if "[tool.poetry.dependencies]" in text else []:
        if d.lower() != "python":
            deps.append(d.lower())
    out["deps"] = deps
    return out


def detect_frameworks(deps: List[str]) -> List[str]:
    found = []
    for d in deps:
        d = d.lower()
        name = FRAMEWORKS.get(d)
        if name is None and d.startswith("@langchain/"):
            name = "langchain"
        if name and name not in found:
            found.append(name)
    return found


def extract(project: Path, cfg: Config) -> Dict[str, object]:
    """Collect everything we can learn about a project without AI."""
    facts: Dict[str, object] = {"folder": project.name, "path": str(project)}
    deps: List[str] = []
    scripts: Dict[str, str] = {}
    flags: List[str] = []

    readme = find_readme(project)
    readme_text = read_text(readme) if readme else ""
    template = bool(readme_text) and is_boilerplate(clean_markdown(readme_text)[:3000])
    facts["readme_title"] = readme_title(readme_text) if readme_text and not template else None
    facts["readme_intro"] = readme_intro(readme_text) if readme_text else ""
    facts["readme_run"] = readme_section(
        readme_text, ["install", "getting started", "setup", "usage", "run", "quick start", "how to"]
    ) if readme_text else ""
    facts["readme_excerpt"] = clean_markdown(readme_text)[:6000]

    description = None
    pkg = project / "package.json"
    if pkg.is_file():
        try:
            data = json.loads(read_text(pkg))
        except ValueError:
            data = {}
        if isinstance(data, dict):
            description = data.get("description") or description
            for key in ("dependencies", "devDependencies", "peerDependencies"):
                if isinstance(data.get(key), dict):
                    deps.extend(k.lower() for k in data[key])
            if isinstance(data.get("scripts"), dict):
                scripts = {str(k): str(v) for k, v in list(data["scripts"].items())[:10]}
            if data.get("bin"):
                flags.append("cli")

    manifest = project / "manifest.json"
    if not manifest.is_file():
        for cand in list(project.glob("*/manifest.json")) + list(project.glob("*/*/manifest.json")):
            if not any(part in cfg.ignore_dirs for part in cand.parts) and '"manifest_version"' in read_text(cand, 20_000):
                manifest = cand
                break
    if manifest.is_file():
        try:
            m = json.loads(read_text(manifest))
        except ValueError:
            m = {}
        if isinstance(m, dict) and "manifest_version" in m:
            flags.append("browser-extension")
            description = description or m.get("description")
            facts["extension_permissions"] = list(m.get("permissions", []))[:12]

    for req in ("requirements.txt", "requirements-dev.txt"):
        rp = project / req
        if rp.is_file():
            deps.extend(parse_requirements(read_text(rp)))
    pp = project / "pyproject.toml"
    if pp.is_file():
        info = parse_pyproject(read_text(pp))
        description = description or info.get("description")
        deps.extend(info.get("deps", []))  # type: ignore[arg-type]

    if (project / "Package.swift").is_file():
        flags.append("swift-package")
    if any(p.suffix in (".xcodeproj", ".xcworkspace") for p in project.iterdir() if p.is_dir()):
        flags.append("xcode")
    if (project / "Dockerfile").is_file() or (project / "docker-compose.yml").is_file() \
            or (project / "docker-compose.yaml").is_file():
        flags.append("docker")
    if (project / ".github" / "workflows").is_dir():
        flags.append("ci")

    # Walk files once: languages, layout, TODOs, notes.
    lang_counter: Counter = Counter()
    top_level: List[str] = []
    todos: List[str] = []
    md_files = 0
    swiftui = appkit = uikit = False
    total = 0
    for fp in iter_files(project, cfg):
        total += 1
        rel = fp.relative_to(project).as_posix()
        ext = fp.suffix.lower()
        if ext in EXT_LANG:
            lang_counter[EXT_LANG[ext]] += 1
        if ext in (".md", ".mdx"):
            md_files += 1
        if ext in (".swift", ".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".m") \
                and len(todos) < 12 and fp.stat().st_size < 300_000:
            text = read_text(fp, 300_000)
            if ext == ".swift":
                swiftui = swiftui or "import SwiftUI" in text
                appkit = appkit or "import AppKit" in text or "import Cocoa" in text
                uikit = uikit or "import UIKit" in text
            for line_no, line in enumerate(text.splitlines(), 1):
                m = TODO_RE.search(line)
                if m and len(todos) < 12:
                    todos.append(f"{rel}:{line_no} {m.group(1)}: {m.group(2).strip()}")
    try:
        for entry in sorted(project.iterdir(), key=lambda p: p.name.lower()):
            if entry.name.startswith(".") or entry.name in cfg.ignore_dirs:
                continue
            if is_secret(entry.name, cfg.secret_patterns):
                continue
            top_level.append(entry.name + ("/" if entry.is_dir() else ""))
    except OSError:
        pass

    if swiftui:
        flags.append("swiftui")
    if appkit:
        flags.append("appkit")
    if uikit:
        flags.append("uikit")

    facts["description"] = redact(str(description)) if description else None
    facts["deps"] = sorted(set(deps))
    facts["frameworks"] = detect_frameworks(deps)
    facts["languages"] = [lang for lang, _ in lang_counter.most_common(4)]
    facts["scripts"] = scripts
    facts["flags"] = flags
    facts["top_level"] = top_level[:30]
    facts["todos"] = todos
    facts["file_count"] = total
    facts["markdown_files"] = md_files

    # Git facts.
    if (project / ".git").exists():
        remote = git(project, "config", "--get", "remote.origin.url")
        facts["remote"] = normalize_remote(remote) if remote else None
        facts["branch"] = git(project, "rev-parse", "--abbrev-ref", "HEAD")
        last = git(project, "log", "-1", "--format=%cs|%s")
        if last and "|" in last:
            date, msg = last.split("|", 1)
            facts["last_commit_date"] = date
            facts["last_commit_msg"] = redact(msg)[:140]
        shallow = git(project, "rev-parse", "--is-shallow-repository") == "true"
        count = None if shallow else git(project, "rev-list", "--count", "HEAD")
        facts["commit_count"] = int(count) if count and count.isdigit() else None
    return facts


def normalize_remote(url: str) -> str:
    """Turn any git remote form into a plain https URL without credentials."""
    url = url.strip()
    m = re.match(r"git@([^:]+):(.+)", url)
    if m:
        url = f"https://{m.group(1)}/{m.group(2)}"
    url = re.sub(r"https?://[^@/]+@", "https://", url)  # drop tokens in URLs
    if url.endswith(".git"):
        url = url[:-4]
    return url
