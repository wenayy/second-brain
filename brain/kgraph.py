"""The knowledge graph: every project, technology, topic, type and key file as
a dot, with labelled lines between them.

> **Knowledge graph** (plain meaning): a web of facts. Each dot is a thing
> (a project, "react", a file) and each line says how two things relate
> ("uses", "imports", "is a"). An AI can start at one dot and walk the lines
> to find what it needs, instead of reading everything.

Every line carries a **confidence** label, so nothing is passed off as fact:

* ``EXTRACTED``: read directly from the files (package.json says it uses React).
* ``INFERRED``: worked out by the brain (two projects both talk about MCP).

Groups of closely connected projects are found with *label propagation*
(each dot repeatedly takes the most common group among its neighbours until
nothing changes). These groups are called **communities**.

Outputs: ``vault/knowledge-graph.json`` and ``vault/GRAPH_REPORT.md``.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict, deque
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from .cards import load_all
from .classify import type_label
from .codemap import load_map
from .links import mention_text, topics

GENERIC_TECH = {"html", "css", "markdown", "json", "yaml", "shell"}


def tech_id(name: str) -> str:
    return "tech:" + re.sub(r"[^a-z0-9+#.]+", "-", name.lower()).strip("-")


def topic_id(name: str) -> str:
    return "topic:" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def build(vault: Path) -> Dict[str, object]:
    nodes: Dict[str, Dict[str, object]] = {}
    edges: List[Dict[str, object]] = []

    def node(nid: str, kind: str, label: str, **extra: object) -> None:
        if nid not in nodes:
            nodes[nid] = {"id": nid, "kind": kind, "label": label, **extra}

    def edge(a: str, b: str, rel: str, conf: str, why: str = "") -> None:
        e: Dict[str, object] = {"source": a, "target": b, "relation": rel, "confidence": conf}
        if why:
            e["why"] = why
        edges.append(e)

    cards = load_all(vault)
    for path, meta, body, notes in cards:
        pid = str(meta["id"])
        node(pid, "project", str(meta.get("title") or pid), type=meta.get("type"),
             one_liner=meta.get("one_liner"), card=path.relative_to(vault).as_posix(),
             remote=meta.get("remote"), path=meta.get("path"))
        t = str(meta.get("type") or "other")
        node("type:" + t, "type", type_label(t))
        edge(pid, "type:" + t, "is_a", "INFERRED", "classified from manifest and README")
        langs = [str(x) for x in meta.get("languages") or []]  # type: ignore[union-attr]
        for tech in list(meta.get("frameworks") or []) + langs:  # type: ignore[operator]
            if str(tech) in GENERIC_TECH:
                continue
            node(tech_id(str(tech)), "tech", str(tech), language=str(tech) in langs)
            edge(pid, tech_id(str(tech)), "uses", "EXTRACTED", "listed in a manifest or file extensions")
        for top in sorted(topics(mention_text(body, notes) + " " + str(meta.get("title") or ""))):
            node(topic_id(top), "topic", top)
            edge(pid, topic_id(top), "about", "INFERRED", "mentioned in its description or notes")
        for other in meta.get("related") or []:  # type: ignore[union-attr]
            if pid < str(other):
                edge(pid, str(other), "related_to", "INFERRED", "see the card's Related projects")
        cmap = load_map(vault, pid) or {}
        for f in list(cmap.get("files") or [])[:25]:  # type: ignore[arg-type]
            fid = f"file:{pid}/{f['path']}"
            node(fid, "file", str(f["path"]), project=pid, summary=f.get("summary") or "",
                 symbols=f.get("symbols") or [])
            edge(pid, fid, "contains", "EXTRACTED")
        kept = {f"file:{pid}/{f['path']}" for f in list(cmap.get("files") or [])[:25]}  # type: ignore[arg-type]
        for f in list(cmap.get("files") or [])[:25]:  # type: ignore[arg-type]
            for imp in f.get("imports") or []:
                target = f"file:{pid}/{imp}"
                if target in kept:
                    edge(f"file:{pid}/{f['path']}", target, "imports", "EXTRACTED", "import statement")

    # Drop technologies used by only one project from the community step's view
    # but keep them as nodes: they still answer "which project uses X?".
    communities = detect_communities(nodes, edges)
    for nid, cid in communities.items():
        nodes[nid]["community"] = cid
    degree: Counter = Counter()
    for e in edges:
        degree[e["source"]] += 1
        degree[e["target"]] += 1
    for nid in nodes:
        nodes[nid]["degree"] = degree.get(nid, 0)
    return {"nodes": list(nodes.values()), "edges": edges,
            "communities": name_communities(nodes, edges, communities)}


def detect_communities(nodes: Dict[str, Dict[str, object]], edges: List[Dict[str, object]]) -> Dict[str, int]:
    """Label propagation over projects, using shared tech/topics and related links."""
    projects = sorted(n for n, d in nodes.items() if d["kind"] == "project")
    users: Dict[str, Set[str]] = defaultdict(set)
    nbrs: Dict[str, Counter] = {p: Counter() for p in projects}
    for e in edges:
        a, b = str(e["source"]), str(e["target"])
        if e["relation"] == "related_to" and a in nbrs and b in nbrs:
            nbrs[a][b] += 3
            nbrs[b][a] += 3
        elif e["relation"] in ("uses", "about") and a in nbrs and not nodes[b].get("language"):
            users[b].add(a)  # languages are too broad to group by
    for shared, ps in users.items():
        if 2 <= len(ps) <= max(3, len(projects) // 8):  # very common tech says little
            w = 2 if shared.startswith("topic:") else 1
            for a in ps:
                for b in ps:
                    if a != b:
                        nbrs[a][b] += w
    label = {p: i for i, p in enumerate(projects)}
    for _ in range(30):
        changed = False
        for p in projects:
            if not nbrs[p]:
                continue
            votes: Counter = Counter()
            for q, w in nbrs[p].items():
                votes[label[q]] += w
            best = max(votes.items(), key=lambda kv: (kv[1], -kv[0]))[0]
            if votes[best] > votes.get(label[p], 0) and best != label[p]:
                label[p] = best
                changed = True
        if not changed:
            break
    # renumber 0..n by size
    sizes = Counter(label.values())
    order = {old: new for new, (old, _) in enumerate(sorted(sizes.items(), key=lambda kv: (-kv[1], kv[0])))}
    return {p: order[label[p]] for p in projects}


def name_communities(nodes: Dict[str, Dict[str, object]], edges: List[Dict[str, object]],
                     communities: Dict[str, int]) -> List[Dict[str, object]]:
    members: Dict[int, List[str]] = defaultdict(list)
    for p, c in communities.items():
        members[c].append(p)
    uses: Dict[str, List[str]] = defaultdict(list)
    for e in edges:
        if e["relation"] in ("uses", "about", "is_a"):
            uses[str(e["source"])].append(str(e["target"]))
    out = []
    for c, ps in sorted(members.items()):
        counts: Counter = Counter(t for p in ps for t in uses[p])
        common = [nodes[t]["label"] for t, n in counts.most_common(8)
                  if n >= max(2, len(ps) // 2) and not nodes[t].get("language")]
        # cohesion: share of members' related links that stay inside the group
        inside = total = 0
        for e in edges:
            if e["relation"] == "related_to" and (e["source"] in ps or e["target"] in ps):
                total += 1
                inside += int(e["source"] in ps and e["target"] in ps)
        name = " + ".join(str(x) for x in common[:3]) if common and len(ps) > 1 else (
            str(nodes[ps[0]]["label"]) if len(ps) == 1 else "mixed")
        out.append({"id": c, "name": name, "size": len(ps), "members": sorted(ps),
                    "cohesion": round(inside / total, 2) if total else None})
    return out


def write(vault: Path) -> Dict[str, object]:
    data = build(vault)
    (vault / "knowledge-graph.json").write_text(json.dumps(data, indent=0, ensure_ascii=False), encoding="utf-8")
    (vault / "GRAPH_REPORT.md").write_text(report(data), encoding="utf-8")
    return data


def report(data: Dict[str, object]) -> str:
    nodes = {str(n["id"]): n for n in data["nodes"]}  # type: ignore[union-attr]
    edges = list(data["edges"])  # type: ignore[arg-type]
    projects = [n for n in nodes.values() if n["kind"] == "project"]
    conf = Counter(str(e["confidence"]) for e in edges)
    lines = [
        "# Graph report",
        "",
        f"{len(nodes)} dots ({len(projects)} projects) and {len(edges)} lines. "
        f"{conf.get('EXTRACTED', 0)} lines were read straight from files (EXTRACTED) and "
        f"{conf.get('INFERRED', 0)} were worked out by the brain (INFERRED).",
        "",
        "## Communities (groups of projects that belong together)",
        "",
    ]
    for c in data["communities"]:  # type: ignore[union-attr]
        if c["size"] < 2:
            continue
        coh = f", cohesion {c['cohesion']}" if c["cohesion"] is not None else ""
        lines.append(f"- **{c['name']}** ({c['size']} projects{coh}): " +
                     ", ".join(f"[[{m}]]" for m in c["members"]))
    solo = [c["members"][0] for c in data["communities"] if c["size"] == 1]  # type: ignore[union-attr]
    if solo:
        lines.append(f"- Standing alone: " + ", ".join(f"[[{m}]]" for m in solo))
    lines += ["", "## Hub technologies and topics (most connected)", ""]
    hubs = sorted((n for n in nodes.values() if n["kind"] in ("tech", "topic")),
                  key=lambda n: -int(n["degree"]))[:10]  # type: ignore[arg-type]
    for n in hubs:
        lines.append(f"- {n['label']}: used by or about {n['degree']} projects")
    lines += ["", "## Surprising connections (across different types)", ""]
    n_surprise = 0
    for e in edges:
        if e["relation"] != "related_to":
            continue
        a, b = nodes.get(str(e["source"])), nodes.get(str(e["target"]))
        if a and b and a.get("type") != b.get("type"):
            lines.append(f"- [[{a['id']}]] ({type_label(str(a.get('type')))}) and "
                         f"[[{b['id']}]] ({type_label(str(b.get('type')))})")
            n_surprise += 1
            if n_surprise >= 8:
                break
    if not n_surprise:
        lines.append("- None yet.")
    lines += ["", "## Questions this graph can answer", "",
              "- Which projects use a given technology? Follow the `uses` lines from that tech.",
              "- What did I build around a topic? Follow the `about` lines from that topic.",
              "- Where does a feature live in the code? Open the project's code map, then the file.",
              ""]
    return "\n".join(lines)


def load(vault: Path) -> Optional[Dict[str, object]]:
    p = vault / "knowledge-graph.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def neighbourhood(vault: Path, start: str, depth: int = 2, budget_tokens: int = 1200) -> str:
    """Walk the graph outward from one dot (breadth-first) and describe what is
    found, stopping at a token budget so the answer stays small."""
    data = load(vault)
    if not data:
        return "No knowledge graph yet. Run: python3 -m brain index"
    nodes = {str(n["id"]): n for n in data["nodes"]}  # type: ignore[union-attr]
    adj: Dict[str, List[Tuple[str, str, str]]] = defaultdict(list)
    for e in data["edges"]:  # type: ignore[union-attr]
        a, b = str(e["source"]), str(e["target"])
        adj[a].append((b, str(e["relation"]), str(e["confidence"])))
        adj[b].append((a, "<-" + str(e["relation"]), str(e["confidence"])))
    if start not in nodes:
        for cand in (f"tech:{start.lower()}", topic_id(start), start.lower()):
            if cand in nodes:
                start = cand
                break
        else:
            hits = [n for n in nodes if start.lower() in str(nodes[n]["label"]).lower()]
            if not hits:
                return f"Nothing called '{start}' in the graph."
            start = hits[0]
    out = [f"Start: {nodes[start]['label']} ({nodes[start]['kind']})"]
    used = len(out[0]) // 4
    seen = {start}
    q = deque([(start, 0)])
    while q:
        cur, d = q.popleft()
        if d >= depth:
            continue
        for nxt, rel, conf in sorted(adj[cur], key=lambda x: (nodes[x[0]]["kind"] == "file", x[0])):
            if nxt in seen:
                continue
            seen.add(nxt)
            n = nodes[nxt]
            extra = f": {n['one_liner']}" if n.get("one_liner") else (f": {n['summary']}" if n.get("summary") else "")
            name = f"{n['label']} [{nxt}]" if n["kind"] == "project" else str(n["label"])
            line = f"{'  ' * (d + 1)}{nodes[cur]['label']} --{rel} [{conf}]--> {name} ({n['kind']}){extra}"
            used += len(line) // 4
            if used > budget_tokens:
                out.append("... (stopped at the token budget)")
                return "\n".join(out)
            out.append(line)
            q.append((nxt, d + 1))
    return "\n".join(out)
