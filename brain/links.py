"""Find which projects are related, and write the links into each card.

Two projects are linked when they look like versions of the same idea
(``clipper_local`` and ``clipper_local2``), when one card mentions the
other, or when they share a type and several frameworks.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

from .extract import EXT_LANG, FRAMEWORKS
from .cards import REL_END, REL_START, dump_front, load_all, related_block

URL_RE = re.compile(r"(https?://|www\.)\S+|\S+\.(com|dev|in|io|app)/\S*")
GENERIC = {"jest", "vitest", "tailwind", "numpy", "pydantic"}

# Project names that are also everyday tech words: seeing "typescript" in a
# README does not mean it talks about your repo called "typescript".
COMMON_WORDS = set(EXT_LANG.values()) | set(FRAMEWORKS.values()) | {
    "docker", "docker compose", "dockercompose", "chatty", "minor", "notes", "react",
    "typescript", "javascript", "python", "rust", "golang", "custom hooks", "customhooks",
    "jest testing", "jesttesting", "dapp", "wallet", "server", "client", "backend", "frontend",
}


TOPICS = {
    "X / Twitter": r"(?-i:\bX\b)|twitter|tweet|x\.com",
    "YouTube": r"youtube|livestream",
    "video clips": r"\bclips?\b|clipper|shorts\b",
    "Swiggy / food": r"swiggy|food",
    "interviews": r"interview",
    "trading and markets": r"trading|stock|market|sips?\b|crude",
    "loans and credit": r"\bloans?\b|credit|lending|disbursal",
    "Claude / ChatGPT": r"claude|chatgpt",
    "MCP": r"(?-i:\bMCP\b)",
    "Mac menu bar / notch": r"notch|menu bar|macbook",
}


def topics(text: str) -> set:
    return {name for name, pat in TOPICS.items()
            if re.search(pat, text, re.I)}


def mention_text(body: str, notes: str = "") -> str:
    """Only the parts a person wrote: the one-liner, 'What it is' and My notes."""
    keep = []
    m = re.search(r"^> (.*)$", body, re.M)
    if m:
        keep.append(m.group(1))
    m = re.search(r"## What it is\n(.*?)(\n## |\Z)", body, re.S)
    if m:
        keep.append(m.group(1))
    keep.append(notes)
    return " ".join(keep)


def stem(name: str) -> str:
    """Name without version tails: 'cachetray_v4' -> 'cachetray', 'Chatty--draft1' -> 'chatty'."""
    s = name.lower()
    s = re.sub(r"[-_ ]*(v\d+|\d+|draft\d*|prod|local\d*|final|new|old|copy|concepts?|notes)$", "", s)
    s = re.sub(r"[-_ ]*(v\d+|\d+|draft\d*|prod)$", "", s)
    return re.sub(r"[^a-z0-9]", "", s)


def score_pair(a: Dict[str, object], b: Dict[str, object], a_text: str, b_text: str) -> Tuple[int, str]:
    a_raw, b_raw = a_text, b_text
    reasons = []
    score = 0
    sa, sb = stem(str(a["id"])), stem(str(b["id"]))
    if len(sa) >= 4 and len(sb) >= 4 and (sa == sb or sa in sb or sb in sa):
        score += 6
        reasons.append("same project family")
    for x, y, text in ((a, b, a_text), (b, a, b_text)):
        text = URL_RE.sub(" ", text).lower()  # links to github.com/<you>/... are not mentions
        names = {str(y.get("title") or "").lower(), str(y["id"]).replace("-", " "), stem(str(y["id"]))}
        names -= COMMON_WORDS
        if any(len(n) >= 5 and re.search(r"(?<![a-z0-9])" + re.escape(n) + r"(?![a-z0-9])", text) for n in names):
            score += 4
            reasons.append(f"{x['id']} mentions {y['id']}")
            break
    shared_topics = sorted(topics(a_raw) & topics(b_raw))
    if shared_topics:
        score += 2
        reasons.append("both about " + ", ".join(shared_topics[:2]))
    same_type = a.get("type") == b.get("type")
    fa = set(a.get("frameworks") or []) - GENERIC  # type: ignore[arg-type]
    fb = set(b.get("frameworks") or []) - GENERIC  # type: ignore[arg-type]
    shared = sorted(fa & fb)
    if same_type:
        score += 1
    if shared:
        score += min(len(shared), 3)
    if same_type and shared:
        reasons.append("same type, both use " + ", ".join(shared[:3]))
    elif len(shared) >= 2:
        reasons.append("both use " + ", ".join(shared[:3]))
    return score, "; ".join(reasons)


def compute_links(cards: List[Tuple[Path, Dict[str, object], str, str]],
                  max_links: int = 6, min_score: int = 3) -> Dict[str, List[Dict[str, object]]]:
    links: Dict[str, List[Dict[str, object]]] = {str(m["id"]): [] for _, m, _, _ in cards}
    texts = [mention_text(body, notes) for _, _, body, notes in cards]
    for i in range(len(cards)):
        a = cards[i][1]
        for j in range(i + 1, len(cards)):
            b = cards[j][1]
            s, reason = score_pair(a, b, texts[i], texts[j])
            if s >= min_score and reason:
                links[str(a["id"])].append({"id": b["id"], "reason": reason, "score": s})
                links[str(b["id"])].append({"id": a["id"], "reason": reason, "score": s})
    for k in links:
        links[k] = sorted(links[k], key=lambda r: (-int(r["score"]), str(r["id"])))[:max_links]
    return links


def apply_links(vault: Path) -> Dict[str, List[Dict[str, object]]]:
    """Recompute links for the whole vault and rewrite each card's related block."""
    cards = load_all(vault)
    links = compute_links(cards)
    for path, meta, body, notes in cards:
        rel = links.get(str(meta["id"]), [])
        meta["related"] = [r["id"] for r in rel]
        block = related_block([{"id": str(r["id"]), "reason": str(r["reason"])} for r in rel])
        if REL_START in body and REL_END in body:
            body = re.sub(re.escape(REL_START) + r".*?" + re.escape(REL_END), lambda _m: block, body, flags=re.S)
        text = dump_front(meta) + body + notes
        if path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
    (vault / "links.json").write_text(json.dumps(links, indent=1), encoding="utf-8")
    return links
