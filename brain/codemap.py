"""Build a *code map* for a project: its important files, a one-line summary
of each, and the functions and classes inside.

> **Code map** (plain meaning): like a map of a city that shows the main
> streets and buildings, not every brick. An AI reads the map first and then
> opens only the one or two files it really needs.

No AI is used here; everything comes from the file text itself, so it is
free and fast. Maps are saved as JSON in ``vault/maps/<project>.json``.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional

from .config import Config
from .extract import EXT_LANG, read_text
from .scanner import iter_files

CODE_EXT = {e for e, lang in EXT_LANG.items() if lang not in ("html", "css", "jupyter")}
DOC_EXT = {".md", ".mdx", ".txt", ".rst"}
CONFIG_NAMES = {"package.json", "requirements.txt", "pyproject.toml", "manifest.json", "Package.swift",
                "Dockerfile", "docker-compose.yml", "docker-compose.yaml", "Cargo.toml", "go.mod",
                "vite.config.ts", "next.config.js", "next.config.mjs", "tsconfig.json"}
ENTRY_NAMES = {"main", "app", "index", "server", "cli", "background", "content", "popup", "service-worker",
               "worker", "manage", "api", "routes", "__main__"}
SKIP_PARTS = {"test", "tests", "__tests__", "spec", "fixtures", "examples", "docs", "assets", "public",
              "static", "migrations", "generated", "icons", "images"}

SYMBOL_PATTERNS = {
    "python": [r"^\s*(?:async\s+)?def\s+([A-Za-z_]\w*)", r"^class\s+([A-Za-z_]\w*)"],
    "javascript": [r"^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s*\*?\s*([A-Za-z_$][\w$]*)",
                   r"^\s*(?:export\s+)?(?:default\s+)?class\s+([A-Za-z_$][\w$]*)",
                   r"^\s*(?:export\s+)?const\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>"],
    "swift": [r"^\s*(?:@\w+\s+)*(?:public\s+|private\s+|fileprivate\s+|internal\s+|final\s+|open\s+)*"
              r"(?:class|struct|enum|protocol|actor|extension)\s+([A-Za-z_]\w*)",
              r"^\s*(?:@\w+\s+)*(?:public\s+|private\s+|static\s+|override\s+|internal\s+)*func\s+([A-Za-z_]\w*)"],
    "go": [r"^func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)", r"^type\s+([A-Za-z_]\w*)\s+(?:struct|interface)"],
    "rust": [r"^\s*(?:pub\s+)?(?:async\s+)?fn\s+([A-Za-z_]\w*)", r"^\s*(?:pub\s+)?(?:struct|enum|trait)\s+([A-Za-z_]\w*)"],
    "java": [r"^\s*(?:public\s+)?(?:abstract\s+)?(?:class|interface|enum)\s+([A-Za-z_]\w*)"],
    "kotlin": [r"^\s*(?:data\s+)?(?:class|object|interface)\s+([A-Za-z_]\w*)", r"^\s*fun\s+([A-Za-z_]\w*)"],
    "c++": [r"^\s*(?:class|struct)\s+([A-Za-z_]\w*)"],
    "objective-c": [r"^@interface\s+([A-Za-z_]\w*)", r"^@implementation\s+([A-Za-z_]\w*)"],
}
SYMBOL_PATTERNS["typescript"] = SYMBOL_PATTERNS["javascript"] + [
    r"^\s*(?:export\s+)?(?:interface|type)\s+([A-Za-z_$][\w$]*)"]

MAX_FILES = 120
MAX_SYMBOLS = 14

# Import lines that point at other files in the same project. These become
# "file imports file" edges in the knowledge graph.
IMPORT_PATTERNS = {
    "python": [r"^\s*from\s+(\.+[\w.]*|[\w.]+)\s+import", r"^\s*import\s+([\w.]+)"],
    "javascript": [r"(?:from|import)\s+['\"](\.{1,2}/[^'\"]+)['\"]", r"require\(\s*['\"](\.{1,2}/[^'\"]+)['\"]\s*\)"],
}
IMPORT_PATTERNS["typescript"] = IMPORT_PATTERNS["javascript"]
JS_EXTS = ["", ".ts", ".tsx", ".js", ".jsx", ".mjs", "/index.ts", "/index.tsx", "/index.js", "/index.jsx"]


def estimate_tokens(chars: int) -> int:
    """Rough rule used by most AI tools: about 4 characters per token."""
    return max(1, chars // 4)


def file_summary(text: str, lang: str, name: str) -> str:
    """First meaningful comment or docstring line, or a markdown heading."""
    if lang == "python":
        m = re.match(r'\s*(?:#![^\n]*\n)?\s*(?:#[^\n]*\n)*\s*[rubf]*("""|\'\'\')\s*(.+?)(?:\n|\1)', text)
        if m:
            return m.group(2).strip()[:140]
    for line in text.splitlines()[:25]:
        s = line.strip()
        if not s or s.startswith(("#!", "import ", "from ", "use ", "package ", "'use", '"use')):
            continue
        m = re.match(r"^(?://+|#+|/\*+|\*+|--)\s*(.+?)\s*(\*/)?$", s)
        if m and len(m.group(1)) > 8 and not re.match(r"(eslint|@ts-|prettier|copyright|swift-tools|-\*-)", m.group(1), re.I):
            return m.group(1)[:140]
        if name.endswith((".md", ".mdx")) and s.startswith("#"):
            return s.lstrip("# ").strip()[:140]
        if not s.startswith(("//", "#", "/*", "*")):
            break
    return ""


def symbols(text: str, lang: str) -> List[str]:
    found: List[str] = []
    for pat in SYMBOL_PATTERNS.get(lang, []):
        for m in re.finditer(pat, text, re.M):
            name = m.group(1)
            if name not in found and not name.startswith("_") and name not in ("init", "body", "main"):
                found.append(name)
    return found[:MAX_SYMBOLS]


def raw_imports(text: str, lang: str) -> List[str]:
    out: List[str] = []
    for pat in IMPORT_PATTERNS.get(lang, []):
        for m in re.finditer(pat, text, re.M):
            if m.group(1) not in out:
                out.append(m.group(1))
    return out[:40]


def resolve_imports(rel: str, lang: str, targets: List[str], known: set) -> List[str]:
    """Turn import strings into paths of files inside the same project."""
    here = Path(rel).parent
    found: List[str] = []
    for t in targets:
        cands: List[str] = []
        if lang == "python":
            if t.startswith("."):
                dots = len(t) - len(t.lstrip("."))
                base = here
                for _ in range(dots - 1):
                    base = base.parent
                mod = t.lstrip(".").replace(".", "/")
                stem = (base / mod).as_posix() if mod else base.as_posix()
            else:
                stem = t.replace(".", "/")
            stem = stem.lstrip("./") if stem not in (".", "") else ""
            cands = [f"{stem}.py", f"{stem}/__init__.py"] if stem else []
            if not t.startswith("."):  # absolute import: also try from inside src/
                cands += [f"src/{c}" for c in cands]
        else:
            joined = (here / t).as_posix()
            parts: List[str] = []
            for part in joined.split("/"):
                if part == "..":
                    if parts:
                        parts.pop()
                elif part not in (".", ""):
                    parts.append(part)
            stem = "/".join(parts)
            cands = [stem + e for e in JS_EXTS]
        for c in cands:
            if c in known and c != rel:
                if c not in found:
                    found.append(c)
                break
    return found


def importance(rel: str, size: int) -> float:
    parts = rel.lower().split("/")
    stem = Path(parts[-1]).stem
    score = 1.0
    if stem in ENTRY_NAMES:
        score += 3
    if Path(rel).name in CONFIG_NAMES:
        score += 2
    if len(parts) == 1:
        score += 1
    if any(p in SKIP_PARTS for p in parts[:-1]):
        score -= 2
    if ".test." in rel or ".spec." in rel or stem.startswith("test_"):
        score -= 1.5
    score += min(size, 40_000) / 20_000  # bigger files usually hold more logic
    return score


def build_map(project: Path, cfg: Config) -> Dict[str, object]:
    files: List[Dict[str, object]] = []
    raw_chars = 0
    for fp in iter_files(project, cfg):
        ext = fp.suffix.lower()
        name = fp.name
        if ext not in CODE_EXT and ext not in DOC_EXT and name not in CONFIG_NAMES and ext not in (".html", ".css"):
            continue
        try:
            size = fp.stat().st_size
        except OSError:
            continue
        if size > 400_000 or name.endswith((".min.js", ".lock")) or name == "package-lock.json":
            continue
        text = read_text(fp, 400_000)
        raw_chars += len(text)
        rel = fp.relative_to(project).as_posix()
        lang = EXT_LANG.get(ext, "doc" if ext in DOC_EXT else "config")
        files.append({
            "path": rel,
            "lang": lang,
            "lines": text.count("\n") + 1,
            "summary": file_summary(text, lang, name),
            "symbols": symbols(text, lang) if ext in CODE_EXT else [],
            "_imports": raw_imports(text, lang),
            "_score": importance(rel, size),
        })
    known = {str(f["path"]) for f in files}
    for f in files:
        imps = resolve_imports(str(f["path"]), str(f["lang"]), list(f.pop("_imports")), known)  # type: ignore[arg-type]
        if imps:
            f["imports"] = imps
    # A file that many others import is central, so it moves up the list.
    imported_by: Dict[str, int] = {}
    for f in files:
        for t in f.get("imports", []):  # type: ignore[union-attr]
            imported_by[t] = imported_by.get(t, 0) + 1
    for f in files:
        f["_score"] = float(f["_score"]) + min(imported_by.get(str(f["path"]), 0), 5) * 0.6  # type: ignore[arg-type]
    files.sort(key=lambda f: (-float(f["_score"]), str(f["path"])))  # type: ignore[arg-type]
    kept = files[:MAX_FILES]
    keep_paths = {str(f["path"]) for f in kept}
    for f in kept:
        f.pop("_score", None)
        if f.get("imports"):
            f["imports"] = [i for i in f["imports"] if i in keep_paths]  # type: ignore[union-attr]
            if not f["imports"]:
                f.pop("imports")
    return {
        "file_count": len(files),
        "raw_tokens": estimate_tokens(raw_chars),
        "files": kept,
    }


def map_path(vault: Path, project_id: str) -> Path:
    return vault / "maps" / f"{project_id}.json"


def save_map(vault: Path, project_id: str, data: Dict[str, object]) -> None:
    p = map_path(vault, project_id)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=0, ensure_ascii=False), encoding="utf-8")


def load_map(vault: Path, project_id: str) -> Optional[Dict[str, object]]:
    p = map_path(vault, project_id)
    if not p.is_file():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def render_map(data: Dict[str, object], limit: int = 40) -> str:
    """Compact text version: one line per file. This is what an AI reads."""
    lines = []
    for f in list(data.get("files") or [])[:limit]:  # type: ignore[arg-type]
        line = f"{f['path']} ({f['lines']} lines)"
        if f.get("summary"):
            line += f": {f['summary']}"
        if f.get("symbols"):
            line += " [" + ", ".join(f["symbols"]) + "]"
        lines.append(line)
    more = int(data.get("file_count", 0)) - limit  # type: ignore[arg-type]
    if more > 0:
        lines.append(f"... and {more} more files")
    return "\n".join(lines)
