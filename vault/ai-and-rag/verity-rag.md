---
id: "verity-rag"
title: "Verity"
type: "ai-agent"
status: "active"
one_liner: "Verity: a self-verifying agentic RAG engine with hybrid retrieval, corrective retrieval loop and an evaluation harness."
languages: ["python", "html"]
frameworks: ["numpy", "scikit-learn", "pydantic", "openai", "fastapi"]
remote: "https://github.com/wenayy/verity-rag"
last_commit: "2026-11-19"
related: ["agora-trading-floor", "clipgenerator", "meridian-research"]
fingerprint: "35b84b888dea22f6"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:19"
tags: ["project", "type/ai-agent", "status/active", "stack/numpy", "stack/scikit-learn", "stack/pydantic", "stack/openai", "stack/fastapi", "stack/python"]
---

# Verity

> Verity: a self-verifying agentic RAG engine with hybrid retrieval, corrective retrieval loop and an evaluation harness.

**Type:** AI, agents and RAG · **Status:** active · **Repo:** https://github.com/wenayy/verity-rag · **Last commit:** 2026-11-19

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - numpy]] · [[Tech - scikit-learn]] · [[Tech - pydantic]] · [[Tech - openai]] · [[Tech - fastapi]] · [[Tech - python]] · code map: [[code/verity-rag|verity-rag code map]]
<!-- /brain:hubs -->

## What it is

**A self-verifying agentic RAG engine.** Ask a question about a company's knowledge base. Verity plans its searches, checks whether the evidence it found is enough, searches again when something is missing, and fact-checks its own answer before returning it, with a citation on every sentence. Most RAG demos embed the documents, take the top-k chunks and stuff them into a prompt. That breaks down on the questions people actually ask at work:

## Stack

python, html, numpy, scikit-learn, pydantic, openai, fastapi

## Architecture and key files

- Top level: `docker-compose.yml`, `Dockerfile`, `docs/`, `evals/`, `knowledge_base/`, `Makefile`, `pyproject.toml`, `README.md`, `scripts/`, `src/`, `tests/`
- Built with numpy, scikit-learn, pydantic, openai, fastapi.

## How to run

```bash
pip install -e ".[dev]"
cp .env.example .env            # set VERITY_LLM_API_KEY (or point VERITY_LLM_BASE_URL at Groq / OpenRouter / Ollama)
verity ingest                       # chunk + embed + index  (offline)
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[agora-trading-floor]] (same type, both use fastapi, openai)
- [[clipgenerator]] (same type, both use fastapi, openai)
- [[meridian-research]] (same type, both use fastapi, openai)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Verity** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore verity-rag`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
