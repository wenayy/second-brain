"""Render docs/demo.gif: a short terminal demo followed by the project graph.

Needs Pillow (``pip install pillow``). The brain itself does not.

    python3 scripts/make_demo.py

The terminal scenes run the real commands against the vault, so the GIF
always shows current output.
"""

from __future__ import annotations

import json
import math
import os
import random
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "demo.gif"
W, H = 960, 560
BG = (13, 17, 23)
PANEL = (22, 27, 34)
FG = (201, 209, 217)
DIM = (125, 133, 144)
GREEN = (63, 185, 80)
BLUE = (88, 166, 255)
YELLOW = (210, 153, 34)
PALETTE = [
    (88, 166, 255), (63, 185, 80), (210, 153, 34), (219, 97, 162),
    (163, 113, 247), (255, 123, 114), (57, 197, 207), (240, 136, 62),
    (139, 148, 158), (121, 192, 255), (126, 231, 135),
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    names = ["DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf", "Menlo.ttc", "Courier New.ttf"]
    for name in names:
        for base in ("/usr/share/fonts/truetype/dejavu", "/System/Library/Fonts", "/Library/Fonts", ""):
            try:
                return ImageFont.truetype(os.path.join(base, name) if base else name, size)
            except OSError:
                continue
    return ImageFont.load_default()


MONO = font(15)
MONO_B = font(15, bold=True)
TITLE = font(20, bold=True)
SMALL = font(12)


def run(*args: str) -> List[str]:
    env = dict(os.environ, BRAIN_NO_EMBEDDINGS="1")
    out = subprocess.run([sys.executable, "-m", "brain", *args], cwd=ROOT, env=env,
                         capture_output=True, text=True).stdout
    return out.splitlines()


def clip(line: str, width: int = 98) -> str:
    return line if len(line) <= width else line[: width - 1] + "…"


def frame(lines: List[Tuple[str, Tuple[int, int, int]]], caption: str) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([16, 16, W - 16, H - 52], radius=10, fill=PANEL)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([34 + i * 20, 30, 46 + i * 20, 42], fill=c)
    d.text((W // 2, 36), "second-brain", fill=DIM, font=SMALL, anchor="mm")
    y = 60
    for text, color in lines[-24:]:
        d.text((32, y), text, fill=color, font=MONO_B if color == GREEN else MONO)
        y += 19
    d.text((W // 2, H - 26), caption, fill=FG, font=TITLE, anchor="mm")
    return img


def terminal_scene(command: str, output: List[str], caption: str,
                   frames: List[Image.Image], durations: List[int]) -> None:
    shown: List[Tuple[str, Tuple[int, int, int]]] = []
    typed = ""
    for ch in "$ " + command:
        typed += ch
        frames.append(frame(shown + [(typed + "▌", GREEN)], caption))
        durations.append(35)
    shown.append((typed, GREEN))
    for line in output:
        color = BLUE if line and not line.startswith(" ") and "(" in line[:40] else FG
        if line.startswith("##") or line.startswith("#"):
            color = YELLOW
        shown.append((clip(line), color))
        frames.append(frame(shown, caption))
        durations.append(60)
    durations[-1] = 2600


def layout(nodes: List[str], groups: Dict[str, int], multi: List[int]) -> Dict[str, Tuple[float, float]]:
    """Groups sit on an inner ring, each as a small circle of its members; solo projects ring the outside."""
    pos: Dict[str, Tuple[float, float]] = {}
    for i, g in enumerate(multi):
        a = 2 * math.pi * i / max(1, len(multi)) - math.pi / 2
        cx, cy = math.cos(a) * 0.6, math.sin(a) * 0.6
        members = [n for n in nodes if groups[n] == g]
        r = 0.05 + 0.012 * len(members)
        for j, n in enumerate(members):
            b = 2 * math.pi * j / len(members)
            pos[n] = (cx + math.cos(b) * r, cy + math.sin(b) * r)
    solos = [n for n in nodes if n not in pos]
    for j, n in enumerate(solos):
        b = 2 * math.pi * j / max(1, len(solos))
        pos[n] = (math.cos(b) * 0.97, math.sin(b) * 0.97)
    return pos


def graph_scene(frames: List[Image.Image], durations: List[int]) -> None:
    g = json.loads((ROOT / "vault" / "knowledge-graph.json").read_text(encoding="utf-8"))
    projects = {n["id"]: n for n in g["nodes"] if n["kind"] == "project"}
    nodes = sorted(projects)
    groups = {n: int(projects[n].get("community", 0)) for n in nodes}
    edges = [(e["source"], e["target"]) for e in g["edges"]
             if e["relation"] == "related_to" and e["source"] in projects and e["target"] in projects]
    names = {c["id"]: c["name"] for c in g.get("communities", []) if c.get("size", 0) > 1}
    multi = sorted(names, key=lambda c: -len([n for n in nodes if groups[n] == c]))
    pos = layout(nodes, groups, multi)
    big = multi[:6]

    def to_px(p: Tuple[float, float]) -> Tuple[int, int]:
        return int(380 + p[0] * 300), int(262 + p[1] * 200)

    steps = 14
    for s in range(steps + 1):
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        shown_edges = edges[: int(len(edges) * s / steps)]
        for a, b in shown_edges:
            d.line([to_px(pos[a]), to_px(pos[b])], fill=(48, 54, 61), width=1)
        for n in nodes:
            x, y = to_px(pos[n])
            r = 3 + min(int(projects[n].get("degree", 0)) // 8, 6)
            color = PALETTE[groups[n] % len(PALETTE)] if groups[n] in names else (110, 118, 129)
            d.ellipse([x - r, y - r, x + r, y + r], fill=color)
        if s == steps:
            for c in multi:
                top = max((n for n in nodes if groups[n] == c), key=lambda n: int(projects[n].get("degree", 0)))
                x, y = to_px(pos[top])
                d.text((x + 8, y - 6), clip(projects[top]["label"], 18), fill=FG, font=SMALL)
            ly = 70
            for c in big:
                d.ellipse([W - 250, ly + 3, W - 240, ly + 13], fill=PALETTE[c % len(PALETTE)])
                d.text((W - 232, ly), clip(names[c], 30), fill=DIM, font=SMALL)
                ly += 18
        d.text((24, 22), f"{len(nodes)} projects · {len(g['nodes'])} nodes · {len(g['edges'])} links", fill=DIM, font=SMALL)
        d.text((W // 2, H - 26), "Every project linked into groups, like an Obsidian graph", fill=FG, font=TITLE, anchor="mm")
        frames.append(img)
        durations.append(120)
    durations[-1] = 3500


def main() -> None:
    frames: List[Image.Image] = []
    durations: List[int] = []
    search = run("search", "notch music player")
    terminal_scene('brain search "notch music player"', [l for l in search if l.strip()][:7],
                   "Ask in plain words, get the right project", frames, durations)
    ctx = [l for l in run("context", "pluck") if l.strip()]
    keep = ctx[:4] + [l for l in ctx if l.startswith("## Code map")] + [l for l in ctx if l.startswith("src/")][:4]
    terminal_scene("brain context pluck", keep, "A deleted project, explained without reading its code",
                   frames, durations)
    bench = [l for l in run("bench") if l.strip()][:8]
    terminal_scene("brain bench", bench, "82x fewer tokens than reading the code", frames, durations)
    graph_scene(frames, durations)
    OUT.parent.mkdir(exist_ok=True)
    pal = [f.convert("P", palette=Image.ADAPTIVE, colors=64) for f in frames]
    pal[0].save(OUT, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True)
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB, {len(frames)} frames)")


if __name__ == "__main__":
    main()
