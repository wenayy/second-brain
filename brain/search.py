"""Simple keyword search over all cards (title and stack count the most)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Tuple

from .cards import load_all


def tokens(text: str) -> List[str]:
    return re.findall(r"[a-z0-9][a-z0-9.+#-]*", text.lower())


def search(vault: Path, query: str, limit: int = 8) -> List[Tuple[float, Dict[str, object], str]]:
    words = tokens(query)
    if not words:
        return []
    results = []
    for path, meta, body, notes in load_all(vault):
        fields = {
            "title": (f"{meta.get('title', '')} {meta.get('id', '')}", 6.0),
            "one_liner": (str(meta.get("one_liner") or ""), 3.0),
            "stack": (" ".join(list(meta.get("languages") or []) + list(meta.get("frameworks") or []) +  # type: ignore[arg-type]
                              [str(meta.get("type", ""))]), 3.0),
            "notes": (notes, 2.0),
            "body": (body, 1.0),
        }
        score = 0.0
        for w in words:
            hit = False
            for text, weight in fields.values():
                n = len(re.findall(r"(?<![a-z0-9])" + re.escape(w), text.lower()))
                if n:
                    hit = True
                    score += weight * (1 + min(n, 5) * 0.2)
            if not hit:
                score *= 0.5  # every word should match somewhere
        if score > 0:
            results.append((score, meta, snippet(body + notes, words)))
    results.sort(key=lambda r: -r[0])
    return results[:limit]


def snippet(text: str, words: List[str], width: int = 140) -> str:
    low = text.lower()
    for w in words:
        i = low.find(w)
        if i != -1:
            start = max(0, i - width // 2)
            s = text[start:start + width].replace("\n", " ").strip()
            return ("…" if start else "") + s + "…"
    return ""
