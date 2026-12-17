---
id: "agora-trading-floor"
title: "Agora"
type: "ai-agent"
status: "active"
one_liner: "Agora: an autonomous paper-trading floor where LLM trader agents operate through MCP servers, with hard risk limits, a market simulator and a backtest harness."
languages: ["python", "typescript", "html", "css"]
frameworks: ["pydantic", "openai", "fastapi"]
remote: "https://github.com/wenayy/agora-trading-floor"
last_commit: "2026-11-19"
related: ["clipgenerator", "groupmeal", "meridian-research", "swiggy-broke-student", "verity-rag"]
fingerprint: "3b86fb9f150d7255"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:14"
tags: ["project", "type/ai-agent", "status/active", "stack/pydantic", "stack/openai", "stack/fastapi", "stack/python", "stack/typescript", "topic/mcp", "topic/trading-and-markets"]
---

# Agora

> Agora: an autonomous paper-trading floor where LLM trader agents operate through MCP servers, with hard risk limits, a market simulator and a backtest harness.

**Type:** AI, agents and RAG · **Status:** active · **Repo:** https://github.com/wenayy/agora-trading-floor · **Last commit:** 2026-11-19

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - pydantic]] · [[Tech - openai]] · [[Tech - fastapi]] · [[Tech - python]] · [[Tech - typescript]] · [[Topic - MCP]] · [[Topic - trading and markets]] · code map: [[code/agora-trading-floor|agora-trading-floor code map]]
<!-- /brain:hubs -->

## What it is

**An autonomous paper-trading floor where AI trader agents run real portfolios entirely through MCP tools, with a risk engine they cannot talk their way around.** Four traders work the floor, each with its own strategy, account and private notebook: Every trading day, each agent opens MCP sessions to the floor's servers. It reads its account, its notes and the market, consults a **research analyst sub-agent**, places orders with written rationales, and writes a note for tomorrow. The dashboard shows it all live: the equity race against an equal-weight benchmark, every order ticket with its…

## Stack

python, typescript, html, css, pydantic, openai, fastapi

## Architecture and key files

- Top level: `Dockerfile`, `docs/`, `Makefile`, `pyproject.toml`, `README.md`, `scripts/`, `src/`, `tests/`, `web/`
- Built with pydantic, openai, fastapi.

## How to run

```bash
pip install -e ".[dev]" && (cd web && npm ci)
make serve                 # builds the dashboard, then http://localhost:8000
# press "Run next day", or turn on Autopilot
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[clipgenerator]] (same type, both use fastapi, openai)
- [[groupmeal]] (both about MCP)
- [[meridian-research]] (same type, both use fastapi, openai)
- [[swiggy-broke-student]] (both about MCP)
- [[verity-rag]] (same type, both use fastapi, openai)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Agora** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore agora-trading-floor`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
