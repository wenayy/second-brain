"""Build ``graph.html``: an interactive map of all projects.

The page is a single file with the data inside it, so it opens straight
from Finder with a double-click; no server and no internet needed.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Dict, List

from .cards import load_all, resume_prompt
from .classify import TYPES, type_label

COLORS = {
    "browser-extension": "#f97316", "macos-app": "#a855f7", "ai-agent": "#22c55e",
    "web-app": "#3b82f6", "backend": "#64748b", "automation": "#eab308",
    "data": "#14b8a6", "web3": "#ec4899", "cli-tool": "#06b6d4", "notes": "#94a3b8",
    "other": "#78716c",
}


def build_graph_data(vault: Path) -> Dict[str, object]:
    cards = load_all(vault)
    ids = {str(m["id"]) for _, m, _, _ in cards}
    nodes: List[Dict[str, object]] = []
    edges = []
    seen = set()
    links_file = vault / "links.json"
    links = json.loads(links_file.read_text()) if links_file.exists() else {}
    for path, meta, body, notes in cards:
        pid = str(meta["id"])
        local = meta.get("path")
        on_disk = bool(local) and os.path.isdir(os.path.expanduser(str(local)))
        has_notes = bool(notes) and "_Write anything here" not in notes
        nodes.append({
            "id": pid,
            "title": meta.get("title"),
            "type": meta.get("type"),
            "typeLabel": type_label(str(meta.get("type"))),
            "status": meta.get("status"),
            "oneLiner": meta.get("one_liner"),
            "languages": meta.get("languages") or [],
            "frameworks": meta.get("frameworks") or [],
            "remote": meta.get("remote"),
            "path": local,
            "onDisk": on_disk,
            "lastCommit": meta.get("last_commit"),
            "card": path.relative_to(vault).as_posix(),
            "hasNotes": has_notes,
            "resume": resume_prompt(meta),
        })
        for rel in links.get(pid, []):
            other = str(rel["id"])
            key = tuple(sorted((pid, other)))
            if other in ids and key not in seen:
                seen.add(key)
                edges.append({"source": pid, "target": other, "reason": rel["reason"],
                              "weight": rel.get("score", 1)})
    types = [{"id": t, "label": type_label(t), "color": COLORS[t]} for t in TYPES]
    return {"nodes": nodes, "edges": edges, "types": types}


def write_graph(vault: Path) -> Path:
    data = build_graph_data(vault)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.replace("__DATA__", payload)
    out = vault / "graph.html"
    out.write_text(html, encoding="utf-8")
    return out


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Second brain: project map</title>
<style>
  :root { --bg:#0b0d12; --panel:#141821; --line:#252b38; --text:#e6e8ee; --muted:#8a93a6; }
  @media (prefers-color-scheme: light) {
    :root { --bg:#f7f7f9; --panel:#ffffff; --line:#e3e5ea; --text:#15181f; --muted:#5f6778; }
  }
  * { box-sizing: border-box; }
  body { margin:0; font:14px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
         background:var(--bg); color:var(--text); overflow:hidden; }
  #top { position:fixed; top:12px; left:12px; right:12px; display:flex; gap:8px; align-items:center;
         flex-wrap:wrap; z-index:2; pointer-events:none; }
  #top > * { pointer-events:auto; }
  #search { width:260px; padding:8px 12px; border-radius:10px; border:1px solid var(--line);
            background:var(--panel); color:var(--text); font-size:14px; }
  .chip { padding:5px 10px; border-radius:999px; border:1px solid var(--line); background:var(--panel);
          cursor:pointer; font-size:12px; display:flex; gap:6px; align-items:center; user-select:none; }
  .chip.off { opacity:.35; }
  .dot { width:9px; height:9px; border-radius:50%; display:inline-block; }
  #count { color:var(--muted); font-size:12px; margin-left:4px; }
  canvas { display:block; }
  #panel { position:fixed; top:64px; right:12px; width:360px; max-height:calc(100vh - 80px); overflow:auto;
           background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:16px 18px;
           display:none; z-index:3; box-shadow:0 8px 30px rgba(0,0,0,.25); }
  #panel h2 { margin:0 0 4px; font-size:18px; }
  #panel .meta { color:var(--muted); font-size:12px; margin-bottom:10px; }
  #panel .tag { display:inline-block; font-size:11px; padding:2px 7px; border-radius:6px;
                border:1px solid var(--line); margin:0 4px 4px 0; }
  #panel a { color:#60a5fa; }
  #panel button { margin-top:8px; padding:7px 11px; border-radius:8px; border:1px solid var(--line);
                  background:transparent; color:var(--text); cursor:pointer; font-size:12px; }
  #panel ul { padding-left:18px; margin:6px 0; }
  #close { float:right; cursor:pointer; color:var(--muted); }
  #tip { position:fixed; pointer-events:none; background:var(--panel); border:1px solid var(--line);
         padding:6px 9px; border-radius:8px; font-size:12px; display:none; z-index:4; max-width:280px; }
  #help { position:fixed; bottom:10px; left:12px; color:var(--muted); font-size:12px; }
</style>
</head>
<body>
<div id="top">
  <input id="search" placeholder="Search projects, stack, ideas…" autocomplete="off">
  <span id="legend" style="display:contents"></span>
  <span id="count"></span>
</div>
<canvas id="c"></canvas>
<div id="panel"></div>
<div id="tip"></div>
<div id="help">Drag to move · scroll to zoom · click a dot to open its card · hollow dot = not on this Mac right now</div>
<script>
const DATA = __DATA__;
const canvas = document.getElementById('c'), ctx = canvas.getContext('2d');
const tip = document.getElementById('tip'), panel = document.getElementById('panel');
const colorOf = {}; DATA.types.forEach(t => colorOf[t.id] = t.color);
const hidden = new Set(); let query = '';
let W, H, dpr = window.devicePixelRatio || 1;
let view = { x: 0, y: 0, k: 1 };

const nodes = DATA.nodes.map((n, i) => ({ ...n, x: Math.cos(i) * 300, y: Math.sin(i) * 300, vx: 0, vy: 0 }));
const byId = {}; nodes.forEach(n => byId[n.id] = n);
const edges = DATA.edges.filter(e => byId[e.source] && byId[e.target])
  .map(e => ({ ...e, s: byId[e.source], t: byId[e.target] }));
nodes.forEach(n => n.degree = edges.filter(e => e.s === n || e.t === n).length);

// Each type gets its own home on a circle, so groups sit together.
const present = DATA.types.filter(t => nodes.some(n => n.type === t.id));
const anchor = {};
present.forEach((t, i) => {
  const a = (i / present.length) * Math.PI * 2;
  anchor[t.id] = { x: Math.cos(a) * 420, y: Math.sin(a) * 320, label: t.label };
});

function resize() {
  W = window.innerWidth; H = window.innerHeight;
  canvas.width = W * dpr; canvas.height = H * dpr; canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
}
window.addEventListener('resize', resize); resize();

function matches(n) {
  if (hidden.has(n.type)) return false;
  if (!query) return true;
  const hay = [n.title, n.id, n.oneLiner, n.typeLabel, n.status, ...(n.languages || []), ...(n.frameworks || [])]
    .join(' ').toLowerCase();
  return query.split(/\s+/).every(q => hay.includes(q));
}

let alpha = 1;
function tick() {
  if (alpha < 0.002) return;
  alpha *= 0.985;
  const vis = nodes.filter(n => !hidden.has(n.type));
  for (let i = 0; i < vis.length; i++) {
    const a = vis[i];
    for (let j = i + 1; j < vis.length; j++) {
      const b = vis[j];
      let dx = b.x - a.x, dy = b.y - a.y, d2 = dx * dx + dy * dy + 0.01;
      if (d2 > 90000) continue;
      const f = 900 / d2; dx *= f; dy *= f;
      a.vx -= dx; a.vy -= dy; b.vx += dx; b.vy += dy;
    }
    const an = anchor[a.type];
    if (an) { a.vx += (an.x - a.x) * 0.006; a.vy += (an.y - a.y) * 0.006; }
  }
  edges.forEach(e => {
    if (hidden.has(e.s.type) || hidden.has(e.t.type)) return;
    const dx = e.t.x - e.s.x, dy = e.t.y - e.s.y, d = Math.sqrt(dx * dx + dy * dy) || 1;
    const f = (d - 70) * 0.004 * Math.min(e.weight, 6) / 3;
    e.s.vx += dx / d * f; e.s.vy += dy / d * f; e.t.vx -= dx / d * f; e.t.vy -= dy / d * f;
  });
  vis.forEach(n => { if (n === drag) return; n.vx *= 0.6; n.vy *= 0.6; n.x += n.vx * alpha * 2; n.y += n.vy * alpha * 2; });
}

function radius(n) { return 5 + Math.min(n.degree, 8) * 1.2; }
function toScreen(x, y) { return [(x * view.k + view.x + W / 2), (y * view.k + view.y + H / 2)]; }
function toWorld(sx, sy) { return [(sx - W / 2 - view.x) / view.k, (sy - H / 2 - view.y) / view.k]; }

let hover = null, selected = null, drag = null, pan = null;
function draw() {
  tick();
  const dark = matchMedia('(prefers-color-scheme: dark)').matches;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, W, H);
  ctx.font = '600 13px -apple-system, sans-serif';
  ctx.textAlign = 'center';
  for (const id in anchor) {
    if (hidden.has(id)) continue;
    const [sx, sy] = toScreen(anchor[id].x, anchor[id].y - 150);
    ctx.fillStyle = dark ? 'rgba(230,232,238,.28)' : 'rgba(20,24,31,.3)';
    ctx.fillText(anchor[id].label, sx, sy);
  }
  const focus = selected || hover;
  const near = new Set();
  if (focus) edges.forEach(e => { if (e.s === focus) near.add(e.t); if (e.t === focus) near.add(e.s); });
  edges.forEach(e => {
    if (hidden.has(e.s.type) || hidden.has(e.t.type)) return;
    const on = focus && (e.s === focus || e.t === focus);
    const [x1, y1] = toScreen(e.s.x, e.s.y), [x2, y2] = toScreen(e.t.x, e.t.y);
    ctx.strokeStyle = on ? (dark ? 'rgba(255,255,255,.7)' : 'rgba(0,0,0,.6)') : (dark ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.08)');
    ctx.lineWidth = on ? 1.6 : 1;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  });
  let shown = 0;
  nodes.forEach(n => {
    if (hidden.has(n.type)) return;
    const ok = matches(n); if (ok) shown++;
    const dim = (query && !ok) || (focus && n !== focus && !near.has(n));
    const [sx, sy] = toScreen(n.x, n.y), r = radius(n) * Math.sqrt(view.k);
    ctx.globalAlpha = dim ? 0.15 : 1;
    ctx.beginPath(); ctx.arc(sx, sy, r, 0, Math.PI * 2);
    if (n.onDisk || !n.path) { ctx.fillStyle = colorOf[n.type] || '#888'; ctx.fill(); }
    ctx.lineWidth = n.onDisk || !n.path ? 0 : 2; ctx.strokeStyle = colorOf[n.type] || '#888';
    if (!(n.onDisk || !n.path)) ctx.stroke();
    if (n.hasNotes) { ctx.lineWidth = 1.5; ctx.strokeStyle = dark ? '#fff' : '#000'; ctx.stroke(); }
    if (view.k > 0.75 || n === focus || near.has(n) || (query && ok)) {
      ctx.font = (n === focus ? '600 ' : '') + '12px -apple-system, sans-serif';
      ctx.fillStyle = dark ? '#e6e8ee' : '#15181f';
      ctx.fillText(n.title, sx, sy + r + 13);
    }
    ctx.globalAlpha = 1;
  });
  document.getElementById('count').textContent = shown + ' of ' + nodes.length + ' projects';
  requestAnimationFrame(draw);
}

function pick(mx, my) {
  let best = null, bd = 1e9;
  nodes.forEach(n => {
    if (hidden.has(n.type)) return;
    const [sx, sy] = toScreen(n.x, n.y), d = Math.hypot(sx - mx, sy - my);
    if (d < radius(n) * Math.sqrt(view.k) + 5 && d < bd) { bd = d; best = n; }
  });
  return best;
}

let moved = false;
canvas.addEventListener('mousedown', e => {
  moved = false; const n = pick(e.clientX, e.clientY);
  if (n) drag = n; else pan = { x: e.clientX - view.x, y: e.clientY - view.y };
});
window.addEventListener('mousemove', e => {
  if (drag) { const [wx, wy] = toWorld(e.clientX, e.clientY); drag.x = wx; drag.y = wy; alpha = Math.max(alpha, 0.3); moved = true; }
  else if (pan) { view.x = e.clientX - pan.x; view.y = e.clientY - pan.y; moved = true; }
  hover = pick(e.clientX, e.clientY);
  canvas.style.cursor = hover ? 'pointer' : 'default';
  if (hover) {
    tip.style.display = 'block'; tip.style.left = (e.clientX + 14) + 'px'; tip.style.top = (e.clientY + 14) + 'px';
    tip.innerHTML = '<b>' + esc(hover.title) + '</b><br>' + esc(hover.oneLiner || '');
  } else tip.style.display = 'none';
});
window.addEventListener('mouseup', e => {
  if (!moved) { const n = pick(e.clientX, e.clientY); if (n) open(n); else if (!drag) close(); }
  drag = null; pan = null;
});
canvas.addEventListener('wheel', e => {
  e.preventDefault();
  const f = Math.exp(-e.deltaY * 0.0015), [wx, wy] = toWorld(e.clientX, e.clientY);
  view.k = Math.min(4, Math.max(0.2, view.k * f));
  view.x = e.clientX - W / 2 - wx * view.k; view.y = e.clientY - H / 2 - wy * view.k;
}, { passive: false });

function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
function open(n) {
  selected = n;
  const rel = edges.filter(e => e.s === n || e.t === n).map(e => ({ o: e.s === n ? e.t : e.s, r: e.reason }));
  const tags = [...n.languages, ...n.frameworks.filter(f => !n.languages.includes(f))].map(t => '<span class="tag">' + esc(t) + '</span>').join('');
  panel.innerHTML = '<span id="close">✕</span><h2>' + esc(n.title) + '</h2>' +
    '<div class="meta"><span class="dot" style="background:' + colorOf[n.type] + '"></span> ' + esc(n.typeLabel) +
    ' · ' + esc(n.status || '') + (n.lastCommit ? ' · last commit ' + esc(n.lastCommit) : '') + '</div>' +
    '<p>' + esc(n.oneLiner || '') + '</p>' + tags +
    '<p style="font-size:12px;color:var(--muted)">' +
    (n.path ? (n.onDisk ? 'On this Mac: ' : 'Was at (now deleted): ') + esc(n.path) + '<br>' : 'Not indexed from this Mac yet<br>') +
    'Card: <a href="' + encodeURI(n.card) + '">' + esc(n.card) + '</a>' +
    (n.remote ? '<br>Repo: <a href="' + esc(n.remote) + '" target="_blank" rel="noopener">' + esc(n.remote) + '</a>' : '') + '</p>' +
    (rel.length ? '<b>Related</b><ul>' + rel.map(x => '<li><a href="#" data-id="' + esc(x.o.id) + '">' + esc(x.o.title) + '</a> <span style="color:var(--muted)">(' + esc(x.r) + ')</span></li>').join('') + '</ul>' : '') +
    '<button id="copy">Copy "resume this project" prompt</button>' +
    (n.remote && !n.onDisk ? ' <button id="restore">Copy restore command</button>' : '');
  panel.style.display = 'block';
  document.getElementById('close').onclick = close;
  panel.querySelectorAll('a[data-id]').forEach(a => a.onclick = ev => { ev.preventDefault(); open(byId[a.dataset.id]); });
  document.getElementById('copy').onclick = () => copy(n.resume);
  const rb = document.getElementById('restore');
  if (rb) rb.onclick = () => copy('python3 -m brain restore ' + n.id);
}
function copy(text) { navigator.clipboard && navigator.clipboard.writeText(text); }
function close() { selected = null; panel.style.display = 'none'; }

const legend = document.getElementById('legend');
present.forEach(t => {
  const c = document.createElement('span');
  c.className = 'chip';
  c.innerHTML = '<span class="dot" style="background:' + t.color + '"></span>' + esc(t.label) + ' ' + nodes.filter(n => n.type === t.id).length;
  c.onclick = () => { hidden.has(t.id) ? hidden.delete(t.id) : hidden.add(t.id); c.classList.toggle('off'); alpha = 0.5; };
  legend.appendChild(c);
});
document.getElementById('search').addEventListener('input', e => { query = e.target.value.trim().toLowerCase(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); if (e.key === '/' && document.activeElement.id !== 'search') { e.preventDefault(); document.getElementById('search').focus(); } });
view.k = Math.min(1, Math.min(W, H) / 1100);
draw();
</script>
</body>
</html>
"""
