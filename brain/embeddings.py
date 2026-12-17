"""Optional meaning-based search, fully local, through Ollama.

**Ollama** is a free Mac app that runs AI models on your own computer.
If it is installed and running, and you have pulled an embedding model
(``ollama pull nomic-embed-text``), search also understands meaning.
If not, this module quietly does nothing and keyword search is used alone.

Vectors are cached in ``vault/maps/_embeddings.json`` and only recomputed
for cards whose fingerprint changed.
"""

from __future__ import annotations

import json
import math
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Callable, Dict, List, Optional

OLLAMA_URL = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
MODEL = os.environ.get("BRAIN_EMBED_MODEL", "nomic-embed-text")

# Tests replace this with a fake function.
EMBED_FN: Optional[Callable[[List[str]], Optional[List[List[float]]]]] = None


def _ollama_embed(texts: List[str]) -> Optional[List[List[float]]]:
    if os.environ.get("BRAIN_NO_EMBEDDINGS"):
        return None
    body = json.dumps({"model": MODEL, "input": texts}).encode()
    req = urllib.request.Request(f"{OLLAMA_URL}/api/embed", data=body,
                                 headers={"content-type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
    except (urllib.error.URLError, OSError, ValueError):
        return None
    vecs = data.get("embeddings")
    return vecs if isinstance(vecs, list) and len(vecs) == len(texts) else None


def embed(texts: List[str]) -> Optional[List[List[float]]]:
    return (EMBED_FN or _ollama_embed)(texts)


def cosine(a: List[float], b: List[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def semantic_scores(vault: Path, query: str, docs) -> Optional[Dict[str, float]]:
    """Cosine similarity between the query and every project, or None if unavailable."""
    qv = embed([query])
    if not qv:
        return None
    cache_file = vault / "maps" / "_embeddings.json"
    try:
        cache = json.loads(cache_file.read_text()) if cache_file.exists() else {}
    except ValueError:
        cache = {}
    if cache.get("model") != MODEL:
        cache = {"model": MODEL, "vectors": {}}
    vectors: Dict[str, Dict[str, object]] = cache["vectors"]

    todo = [d for d in docs if vectors.get(d.key, {}).get("fp") != d.meta.get("fingerprint")]
    for i in range(0, len(todo), 16):
        batch = todo[i:i + 16]
        vecs = embed([d.text[:4000] for d in batch])
        if not vecs:
            return None
        for d, v in zip(batch, vecs):
            vectors[d.key] = {"fp": d.meta.get("fingerprint"), "v": v}
    if todo:
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(cache))
    return {d.key: cosine(qv[0], vectors[d.key]["v"]) for d in docs if d.key in vectors}  # type: ignore[arg-type]
