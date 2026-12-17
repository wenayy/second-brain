---
id: "meridian-research"
title: "Meridian"
type: "ai-agent"
status: "active"
one_liner: "Meridian: an autonomous deep-research multi-agent system that produces cited, fact-checked reports."
languages: ["python", "html"]
frameworks: ["pydantic", "openai", "fastapi"]
remote: "https://github.com/wenayy/meridian-research"
last_commit: "2026-11-19"
related: ["agora-trading-floor", "clipgenerator", "verity-rag"]
fingerprint: "bf816be31078fc66"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:16"
tags: ["project", "type/ai-agent", "status/active", "stack/pydantic", "stack/openai", "stack/fastapi", "stack/python"]
---

# Meridian

> Meridian: an autonomous deep-research multi-agent system that produces cited, fact-checked reports.

**Type:** AI, agents and RAG · **Status:** active · **Repo:** https://github.com/wenayy/meridian-research · **Last commit:** 2026-11-19

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - pydantic]] · [[Tech - openai]] · [[Tech - fastapi]] · [[Tech - python]] · code map: [[code/meridian-research|meridian-research code map]]
<!-- /brain:hubs -->

## What it is

**An autonomous deep-research agent that produces analyst-grade, fully cited reports, and fact-checks its own citations before you read them.** Give Meridian a question like *"How do sodium-ion batteries compare with LFP for grid storage?"* It then: 1. plans the research, 2. sends parallel researcher agents to search the web, 3. reads and scores the sources, 4. extracts claims with verbatim quotes, 5. has an editor agent look for gaps and contradictions, and runs another round if needed, 6. writes the report section by section, 7. audits every citation, so a sentence that its source doesn't…

## Stack

python, html, pydantic, openai, fastapi

## Architecture and key files

- Top level: `benchmark/`, `Dockerfile`, `docs/`, `Makefile`, `pyproject.toml`, `README.md`, `scripts/`, `src/`, `tests/`
- Built with pydantic, openai, fastapi.

## How to run

```bash
pip install -e ".[dev]"
make demo                     # full multi-agent pipeline offline: no API keys at all
cp .env.example .env          # add an LLM key (OpenAI / Groq / OpenRouter / local Ollama)
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[agora-trading-floor]] (same type, both use fastapi, openai)
- [[clipgenerator]] (same type, both use fastapi, openai)
- [[verity-rag]] (same type, both use fastapi, openai)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Meridian** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore meridian-research`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
