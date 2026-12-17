---
id: "cliffcut"
title: "cliffcut"
type: "ai-agent"
status: "active"
one_liner: "Finds the promos in a microdrama's scripts: the hook, the cliffhanger, and a clean cut."
languages: ["python", "typescript", "html", "css"]
remote: "https://github.com/wenayy/cliffcut"
last_commit: "2026-11-21"
related: ["claudesign", "clip-pipeline-skill"]
fingerprint: "b23471f2493b9142"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:15"
tags: ["project", "type/ai-agent", "status/active", "stack/python", "stack/typescript", "topic/claude-chatgpt"]
---

# cliffcut

> Finds the promos in a microdrama's scripts: the hook, the cliffhanger, and a clean cut.

**Type:** AI, agents and RAG · **Status:** active · **Repo:** https://github.com/wenayy/cliffcut · **Last commit:** 2026-11-21

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - python]] · [[Tech - typescript]] · [[Topic - Claude - ChatGPT]] · code map: [[code/cliffcut|cliffcut code map]]
<!-- /brain:hubs -->

## What it is

Finds the promos in a microdrama's scripts: the hook, the cliffhanger, and a clean cut. **Try it on your own script: cliffcut.onrender.com**. Upload any script, paste your own API key (OpenAI, Gemini, Groq or Claude), and run it. Your key is used for that run only and never stored; uploads are private and wiped after a few hours. The first load can take a minute (free server waking up).

## Stack

python, typescript, html, css

## Architecture and key files

- Top level: `Dockerfile`, `docs/`, `promo/`, `providers.json`, `README.md`, `render.yaml`, `samples/`, `scripts/`, `server/`, `tests/`, `web/`

## How to run

```bash
python3 -m venv .venv && .venv/bin/pip install fastapi uvicorn httpx python-multipart anthropic pytest
cp .env.example .env
.venv/bin/uvicorn server.app:app --port 8790
cd web && npm install && npm run dev        # http://localhost:5173
.venv/bin/python -m promo.run --show samples/sample-show --provider openai
.venv/bin/python -m pytest -q
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[claudesign]] (both about Claude / ChatGPT)
- [[clip-pipeline-skill]] (both about Claude / ChatGPT)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **cliffcut** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore cliffcut`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
