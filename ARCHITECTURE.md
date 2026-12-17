# Architecture

This page explains how the second brain is built, for me and for any AI that works on this repo.

## The goal

Remember every project I build, in a form that is cheap for an AI to read, and keep that memory even when the project folder is deleted from my Mac.

## The pipeline

```
project folders
   │
   ▼
scanner.py ── finds projects (.git, a manifest, or an .xcodeproj), skips private and secret files,
   │          computes a fingerprint (git HEAD + uncommitted changes, or a content hash)
   ▼
unchanged fingerprint? ──yes──► only update the folder path (no reading, no tokens)
   │ no
   ▼
extract.py ── README, manifests, languages, frameworks, git facts, TODOs (secrets redacted)
classify.py ─ one type per project (extension, mac app, AI, web app, ...)
summarize.py  Claude summary if a key is set, otherwise a summary built from the README
codemap.py ── important files, one-line summaries, functions/classes, imports between files
   │
   ▼
cards.py ──── vault/<type>/<project>.md   (frontmatter + generated body + "My notes", never overwritten)
   │
   ▼
links.py ──── related projects (same family, mentions, shared topic, same type + stack)
publish.py ── Obsidian tags and hubs, code notes, CONTEXT.md, STACK.md, AI_GUIDE.md, HOME.md
kgraph.py ─── knowledge-graph.json + GRAPH_REPORT.md (communities, hubs, surprising links)
graph.py ──── graph.html (self-contained interactive map)
```

## Identity: why a deleted project is never forgotten

A card's identity is the project's **GitHub remote address**, not its folder. When a folder is deleted, the card stays and `path` simply points to a missing folder. When the repo is cloned back, anywhere and under any folder name, the indexer finds the card by its remote and reattaches it, keeping "My notes". Because the fingerprint of a git project comes from its commit, a fresh clone has the same fingerprint and is not re-read at all. Folders without git are matched by their content fingerprint instead.

## What an AI reads, in order

| Step | File or MCP tool | Size |
|---|---|---|
| 1. Overview | `CONTEXT.md` / `list_projects` | ~40 tokens per project |
| 2. One project | card / `get_project_card`, `get_context` | ~500-1,500 tokens |
| 3. Pick files | `code/<project>.md` / `get_code_map`, `get_file_summary` | ~300-1,000 tokens |
| 4. Real code | only the files chosen in step 3 | as needed |

## The knowledge graph

Dots (nodes): projects, types, technologies, topics and each project's top files.
Lines (edges): `is_a`, `uses`, `about`, `related_to`, `contains`, `imports`.

Every line has a confidence label:

- `EXTRACTED`: read directly from files (manifests, import statements).
- `INFERRED`: worked out by the brain (type, topics, related projects).

Communities are found with label propagation: each project repeatedly joins the group most common among its neighbours (weighted by related links, shared frameworks and shared topics; languages are ignored because they are too broad). `query_graph` walks the graph breadth-first from any dot and stops at a token budget.

## Search

`search.py` ranks with BM25 over cards and code maps, with a small synonym list. If Ollama is running locally, `embeddings.py` adds meaning-based scores (cosine similarity of embeddings, cached per fingerprint) and the two are mixed (55% keyword, 45% meaning).

## The MCP server

`mcp.py` implements the Model Context Protocol over stdio with JSON-RPC 2.0: `initialize`, `ping`, `tools/list`, `tools/call`. It is read-only and uses only the standard library. `mcp_server.py` is the entry point AI apps run.

## Rules the code follows

- Standard library only, Python 3.9+.
- Never read secret files, private Mac folders or generated folders; redact anything that looks like a key.
- Never overwrite "My notes" or existing Obsidian settings.
- Everything is safe to run again and again.
