---
id: "clipgenerator"
title: "AI Video Lab"
type: "ai-agent"
status: "paused"
one_liner: "An internal lab for generating short-form vertical videos from a topic."
languages: ["python", "html"]
frameworks: ["openai", "fastapi"]
remote: "https://github.com/wenayy/clipgenerator"
last_commit: "2026-08-14"
related: ["agora-trading-floor", "meridian-research", "verity-rag"]
fingerprint: "fc90b69ca0562f69"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:15"
tags: ["project", "type/ai-agent", "status/paused", "stack/openai", "stack/fastapi", "stack/python"]
---

# AI Video Lab

> An internal lab for generating short-form vertical videos from a topic.

**Type:** AI, agents and RAG · **Status:** paused · **Repo:** https://github.com/wenayy/clipgenerator · **Last commit:** 2026-08-14

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - openai]] · [[Tech - fastapi]] · [[Tech - python]] · code map: [[code/clipgenerator|clipgenerator code map]]
<!-- /brain:hubs -->

## What it is

An internal lab for generating short-form vertical videos from a topic. Not a SaaS — a workbench for making the *output* good, then iterating. The product is the creative engine (writer → director → scene planner → editor → caption engine → renderer). External models (OpenAI, Replicate, Deepgram, ElevenLabs) are interchangeable components.

## Stack

python, html, openai, fastapi

## Architecture and key files

- Top level: `app/`, `assets/`, `config/`, `examples/`, `presets/`, `README.md`, `requirements.txt`, `run.py`
- Built with openai, fastapi.

## How to run

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # ffmpeg must be on PATH (brew install ffmpeg)
cp .env.example .env                      # then fill in your keys
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[agora-trading-floor]] (same type, both use fastapi, openai)
- [[meridian-research]] (same type, both use fastapi, openai)
- [[verity-rag]] (same type, both use fastapi, openai)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **AI Video Lab** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore clipgenerator`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
