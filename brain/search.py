"""Search the brain.

Two kinds of search work together (this mix is called *hybrid search*):

* **Keyword search with BM25.** BM25 is the classic ranking formula used by
  search engines: a word that is rare across your projects but frequent in
  one project counts a lot; common words count little. Always on, no setup.
* **Meaning search with embeddings** (optional). An *embedding* turns text
  into a list of numbers so that texts with similar meaning get similar
  numbers; "scraper" then also finds "crawler". It runs fully on your Mac
  through Ollama when Ollama is installed (see ``embeddings.py``).
"""

from __future__ import annotations

import math
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .cards import load_all
from .codemap import load_map

# Small built-in synonym list so keyword search understands a few common ideas.
SYNONYMS = {
    "scraper": ["scrape", "crawl", "crawler", "puppeteer", "playwright", "selenium"],
    "cache": ["caching", "redis", "memo", "memoize"],
    "chat": ["chatbot", "messaging", "socket"],
    "realtime": ["websocket", "websockets", "socket"],
    "llm": ["gpt", "claude", "openai", "anthropic", "ai"],
    "ai": ["llm", "gpt", "claude", "openai", "agent"],
    "rag": ["retrieval", "embeddings", "vector", "chromadb"],
    "extension": ["chrome", "manifest", "browser"],
    "mac": ["macos", "swift", "swiftui", "appkit", "notch"],
    "video": ["clip", "clips", "ffmpeg", "youtube", "reels"],
    "twitter": ["x", "tweet", "tweets", "spaces"],
    "payment": ["payments", "stripe", "razorpay", "upi"],
    "auth": ["login", "jwt", "oauth", "clerk"],
    "database": ["db", "postgres", "prisma", "mongodb", "sql"],
    "deploy": ["docker", "ci", "kubernetes", "vercel"],
    "finance": ["loan", "credit", "trading", "stock", "sip", "fund"],
}

STOP = {"the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "with", "is", "it", "my", "i",
        "that", "this", "what", "which", "how", "did", "do", "does", "use", "used", "uses", "from", "by",
        "project", "projects", "app", "code"}


def tokens(text: str) -> List[str]:
    out = []
    for t in re.findall(r"[a-z0-9][a-z0-9+#]*", text.lower().replace(".js", "js")):
        if t in STOP or len(t) < 2:
            continue
        # tiny stemmer: "extensions" -> "extension", "caching" stays (synonyms cover it)
        if len(t) > 4 and t.endswith("s") and not t.endswith("ss"):
            t = t[:-1]
        out.append(t)
    return out


def split_identifier(name: str) -> str:
    """'fetchUserProfile' -> 'fetch user profile', 'save_card' -> 'save card'."""
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|_", " ", name)


class Doc:
    def __init__(self, key: str, meta: Dict[str, object], text: str, file: Optional[str] = None,
                 raw: str = ""):
        self.raw = raw or text  # readable text for snippets
        self.key = key
        self.meta = meta
        self.file = file
        self.text = text
        self.terms = Counter(tokens(text))
        self.length = sum(self.terms.values()) or 1


class BM25:
    def __init__(self, docs: List[Doc], k1: float = 1.4, b: float = 0.75):
        self.docs = docs
        self.k1, self.b = k1, b
        self.avg = sum(d.length for d in docs) / max(len(docs), 1)
        df: Counter = Counter()
        for d in docs:
            df.update(d.terms.keys())
        n = len(docs)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}

    def score(self, query_terms: Dict[str, float]) -> List[Tuple[float, Doc]]:
        out = []
        for d in self.docs:
            s = 0.0
            for t, w in query_terms.items():
                f = d.terms.get(t)
                if not f:
                    continue
                idf = self.idf.get(t, 0.0)
                s += w * idf * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * d.length / self.avg))
            if s > 0:
                out.append((s, d))
        out.sort(key=lambda x: -x[0])
        return out


def expand(query: str) -> Dict[str, float]:
    """Query words get weight 1, their synonyms weight 0.4."""
    terms: Dict[str, float] = {}
    for t in tokens(query):
        terms[t] = 1.0
        for syn in SYNONYMS.get(t, []):
            for s in tokens(syn):
                terms.setdefault(s, 0.4)
    return terms


def project_docs(vault: Path) -> List[Doc]:
    docs = []
    for path, meta, body, notes in load_all(vault):
        title = f"{meta.get('title', '')} {meta.get('id', '')}".replace("-", " ")
        stack = " ".join(list(meta.get("languages") or []) + list(meta.get("frameworks") or []))  # type: ignore[arg-type]
        cmap = load_map(vault, str(meta["id"])) or {}
        files = " ".join(f"{f['path']} {f.get('summary', '')} {split_identifier(' '.join(f.get('symbols', [])))}"
                         for f in list(cmap.get("files", []))[:40])  # type: ignore[arg-type]
        # Repeating a field is the simplest way to give it more weight in BM25.
        text = " ".join([title] * 4 + [str(meta.get("one_liner") or "")] * 2 + [stack] * 2 +
                        [str(meta.get("type", ""))] * 2 + [notes] * 2 + [body, files])
        docs.append(Doc(str(meta["id"]), meta, text, raw=body + " " + notes))
    return docs


def file_docs(vault: Path) -> List[Doc]:
    docs = []
    for _, meta, _, _ in load_all(vault):
        cmap = load_map(vault, str(meta["id"])) or {}
        for f in cmap.get("files", []):  # type: ignore[union-attr]
            text = " ".join([str(f["path"]).replace("/", " ").replace(".", " ")] * 2 +
                            [str(f.get("summary", ""))] * 2 +
                            [split_identifier(" ".join(f.get("symbols", [])))])
            docs.append(Doc(f"{meta['id']}:{f['path']}", meta, text, file=str(f["path"])))
    return docs


def search(vault: Path, query: str, limit: int = 8, semantic: Optional[bool] = None
           ) -> List[Tuple[float, Dict[str, object], str]]:
    """Rank projects for a query. Returns (score, card frontmatter, snippet)."""
    docs = project_docs(vault)
    if not docs or not tokens(query):
        return []
    ranked = BM25(docs).score(expand(query))
    scores: Dict[str, float] = {}
    top = ranked[0][0] if ranked else 1.0
    for s, d in ranked:
        scores[d.key] = s / top  # 0..1
    by_key = {d.key: d for d in docs}

    from .embeddings import semantic_scores
    sem = semantic_scores(vault, query, docs) if semantic is not False else None
    if sem:
        for key, cos in sem.items():
            scores[key] = 0.55 * scores.get(key, 0.0) + 0.45 * max(cos, 0.0)

    results = []
    for key, s in sorted(scores.items(), key=lambda kv: -kv[1])[:limit]:
        if s <= 0.02:
            continue
        d = by_key[key]
        results.append((round(s * 10, 2), d.meta, snippet(d.raw, [t for t in tokens(query)])))
    return results


def search_files(vault: Path, query: str, limit: int = 10) -> List[Tuple[float, Dict[str, object], str]]:
    """Find individual files across all projects (by path, summary and function names)."""
    docs = file_docs(vault)
    if not docs:
        return []
    ranked = BM25(docs).score(expand(query))[:limit]
    return [(round(s, 2), d.meta, d.file or "") for s, d in ranked]


def snippet(text: str, words: List[str], width: int = 140) -> str:
    low = text.lower()
    for w in words:
        i = low.find(w)
        if i != -1:
            start = max(0, i - width // 2)
            s = re.sub(r"\s+", " ", text[start:start + width]).strip()
            return ("…" if start else "") + s + "…"
    return ""
