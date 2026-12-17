"""Token benchmark: how much cheaper it is to give an AI the brain instead of
the raw code. Uses the common rule of about 4 characters per token."""

from __future__ import annotations

from pathlib import Path

from .cards import load_all
from .codemap import estimate_tokens, load_map
from .publish import project_context


def bench(vault: Path) -> str:
    rows = []
    raw_total = ctx_total = 0
    for _, meta, _, _ in load_all(vault):
        cmap = load_map(vault, str(meta["id"]))
        if not cmap:
            continue
        raw = int(cmap.get("raw_tokens") or 0)  # type: ignore[arg-type]
        ctx = estimate_tokens(len(project_context(vault, str(meta["id"])) or ""))
        raw_total += raw
        ctx_total += ctx
        rows.append((raw, ctx, str(meta["id"])))
    if not rows:
        return "No code maps yet. Run: python3 -m brain index"
    overview = estimate_tokens(len((vault / "CONTEXT.md").read_text(encoding="utf-8"))) if (vault / "CONTEXT.md").exists() else 0
    rows.sort(reverse=True)
    out = [f"Projects measured: {len(rows)}",
           f"Reading all their code:      ~{raw_total:,} tokens",
           f"Reading their brain context: ~{ctx_total:,} tokens  ({raw_total / max(ctx_total, 1):.0f}x less)",
           f"Overview of every project (CONTEXT.md): ~{overview:,} tokens",
           "", "Biggest savings:"]
    for raw, ctx, pid in rows[:8]:
        out.append(f"  {pid}: {raw:,} -> {ctx:,} tokens ({raw / max(ctx, 1):.0f}x)")
    return "\n".join(out)
