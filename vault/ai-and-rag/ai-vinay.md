---
id: "ai-vinay"
title: "AI Vinay"
type: "ai-agent"
status: "paused"
one_liner: "Local AI voice proxy and owner dashboard"
languages: ["python", "javascript", "html", "css"]
frameworks: ["pydantic", "fastapi"]
remote: "https://github.com/wenayy/ai-vinay"
last_commit: "2026-10-05"
fingerprint: "dc757fae9764c16f"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:14"
tags: ["project", "type/ai-agent", "status/paused", "stack/pydantic", "stack/fastapi", "stack/python", "stack/javascript"]
---

# AI Vinay

> Local AI voice proxy and owner dashboard

**Type:** AI, agents and RAG · **Status:** paused · **Repo:** https://github.com/wenayy/ai-vinay · **Last commit:** 2026-10-05

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - pydantic]] · [[Tech - fastapi]] · [[Tech - python]] · [[Tech - javascript]] · code map: [[code/ai-vinay|ai-vinay code map]]
<!-- /brain:hubs -->

## What it is

A personal AI voice proxy with natural Hindi, English, and Hinglish conversations. It introduces itself as **AI Vinay**, uses Vinay’s saved context for known callers, remembers completed calls, and records follow-up requests when Vinay needs to respond. The local owner dashboard includes browser voice calls, microphone mute, live captions, saved transcripts, a follow-up inbox, context and caller-profile editors, and configuration status. The voice client is bundled locally; Node and a frontend build are not required.

## Stack

python, javascript, html, css, pydantic, fastapi

## Architecture and key files

- Top level: `agent.py`, `caller_profiles.example.yaml`, `college_persona.yaml`, `data/`, `main.py`, `package.json`, `README.md`, `requirements.txt`, `src/`, `tests/`, `transcription_vocabulary.yaml`, `vinay_context.example.yaml`
- Built with pydantic, fastapi.

## How to run

```bash
npm install
npm run dev
npm run start
npm run test
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- _No close links found yet._
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **AI Vinay** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore ai-vinay`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
