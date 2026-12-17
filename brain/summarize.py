"""Turn raw facts into a short, human summary.

Two ways:

* **With an Anthropic API key** (``ANTHROPIC_API_KEY``): ask Claude to write
  the summary from the facts. Only the README excerpt, manifest data, file
  layout and TODO lines are sent, never secret files.
* **Without a key**: build the summary from the README and manifests.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from typing import Callable, Dict, Optional

API_URL = "https://api.anthropic.com/v1/messages"

PROMPT = """You are writing a compact "project card" for a developer's personal second brain.
The developer often deletes local folders to save disk space and later re-clones them,
so this card must let them (or an AI assistant) pick the project back up WITHOUT re-reading the code.

Here are facts extracted from the project (JSON):
{facts}

Reply with ONLY a JSON object with these keys (plain, simple English; short sentences):
- "one_liner": one sentence, what the project is.
- "what": 2-4 sentences: the problem it solves and how it works.
- "architecture": 2-5 bullet strings: main parts, key files/folders and how data flows.
- "run": short steps (strings) to run it locally, or [] if unclear.
- "status": one of "active", "paused", "done", "experiment", "learning".
- "decisions": up to 4 bullet strings with notable technical choices visible in the facts.
- "next_steps": up to 4 bullet strings (use the TODOs if any).
Never invent features that the facts do not support."""


def fallback_summary(facts: Dict[str, object]) -> Dict[str, object]:
    """Summary built only from the README and manifests (no AI)."""
    intro = str(facts.get("readme_intro") or "")
    desc = str(facts.get("description") or "")
    title = str(facts.get("readme_title") or facts.get("folder"))
    one = desc or first_sentence(intro) or f"{title} ({', '.join(facts.get('languages') or []) or 'code'} project)."  # type: ignore[arg-type]

    arch = []
    top = list(facts.get("top_level") or [])  # type: ignore[arg-type]
    if top:
        arch.append("Top level: " + ", ".join(f"`{t}`" for t in top[:12]))
    fw = list(facts.get("frameworks") or [])  # type: ignore[arg-type]
    if fw:
        arch.append("Built with " + ", ".join(fw[:8]) + ".")
    perms = facts.get("extension_permissions")
    if perms:
        arch.append("Extension permissions: " + ", ".join(map(str, perms)) + ".")  # type: ignore[arg-type]

    run = []
    scripts = facts.get("scripts") or {}
    if scripts:
        run.append("npm install")
        for key in ("dev", "start", "build", "test"):
            if key in scripts:  # type: ignore[operator]
                run.append(f"npm run {key}")
    if not run and facts.get("readme_run"):
        cmds = re.findall(r"```[a-z]*\n(.*?)```", str(facts["readme_run"]), re.S)
        for block in cmds[:2]:
            run.extend(ln.strip() for ln in block.strip().splitlines()[:4] if ln.strip())
    if not run and any(d for d in (facts.get("deps") or [])) and "python" in (facts.get("languages") or []):  # type: ignore[operator]
        run.append("pip install -r requirements.txt")

    last = str(facts.get("last_commit_date") or "")
    status = "active" if last >= recent_cutoff() else ("paused" if last else "experiment")
    if any(w in str(facts.get("folder", "")).lower() for w in ("notes", "leetcode", "assignment", "practice")):
        status = "learning"

    one = re.sub(r"[*_`]{1,3}", "", one).strip()
    return {
        "one_liner": one,
        "what": intro if intro and intro != one else "",
        "architecture": arch,
        "run": run[:6],
        "status": status,
        "decisions": [],
        "next_steps": [t.split(" ", 1)[1] for t in list(facts.get("todos") or [])[:4]],  # type: ignore[arg-type]
        "source": "readme",
    }


def first_sentence(text: str) -> str:
    m = re.match(r"(.{20,240}?[.!?])(\s|$)", text)
    return m.group(1) if m else text[:200]


def recent_cutoff() -> str:
    import datetime as _dt
    return (_dt.date.today() - _dt.timedelta(days=60)).isoformat()


def ai_summary(facts: Dict[str, object], model: str, api_key: str,
               post: Optional[Callable[[dict, dict], dict]] = None) -> Dict[str, object]:
    """Ask Claude for a summary. ``post`` can be swapped out in tests."""
    slim = {k: v for k, v in facts.items() if k not in ("path",)}
    slim["readme_excerpt"] = str(slim.get("readme_excerpt", ""))[:5000]
    body = {
        "model": model,
        "max_tokens": 900,
        "messages": [{"role": "user", "content": PROMPT.format(facts=json.dumps(slim, default=str))}],
    }
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    data = (post or _http_post)(body, headers)
    text = "".join(block.get("text", "") for block in data.get("content", []) if block.get("type") == "text")
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("model did not return JSON")
    out = json.loads(m.group(0))
    out["source"] = "claude"
    return out


def _http_post(body: dict, headers: dict) -> dict:
    req = urllib.request.Request(API_URL, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def summarize(facts: Dict[str, object], model: str, use_ai: bool = True,
              post: Optional[Callable[[dict, dict], dict]] = None) -> Dict[str, object]:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if use_ai and key:
        try:
            result = ai_summary(facts, model, key, post=post)
            base = fallback_summary(facts)
            for k, v in base.items():
                result.setdefault(k, v)
            return result
        except (urllib.error.URLError, ValueError, KeyError, OSError) as exc:
            print(f"  ! AI summary failed for {facts.get('folder')}: {exc}; using README instead")
    return fallback_summary(facts)
