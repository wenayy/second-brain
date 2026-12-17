---
id: "nova-invoice-audit"
title: "Nova"
type: "ai-agent"
status: "active"
one_liner: "A multi-agent harness for accounts payable."
languages: ["python"]
remote: "https://github.com/wenayy/nova-invoice-audit"
last_commit: "2026-11-18"
fingerprint: "0cb55af2847ea6c1"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:17"
tags: ["project", "type/ai-agent", "status/active", "stack/python"]
---

# Nova

> A multi-agent harness for accounts payable.

**Type:** AI, agents and RAG · **Status:** active · **Repo:** https://github.com/wenayy/nova-invoice-audit · **Last commit:** 2026-11-18

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - python]] · code map: [[code/nova-invoice-audit|nova-invoice-audit code map]]
<!-- /brain:hubs -->

## What it is

A multi-agent harness for accounts payable. It reads a freight mailbox (emails with PDF invoices, Excel statements, contracts and amendments), remembers what the contracts say, and finds six kinds of overbilling with the amount and the quoted lines that prove it. **The idea: the model reads, Python decides.** An LLM turns every document into typed facts with exact quotes. Verdicts, amounts, actions and confidence all come from plain, testable Python over those facts. No money figure is ever written by a model, so a bad extraction shows up as a missed or short finding, never an invented one.

## Stack

python

## Architecture and key files

- Top level: `answer_sheet.json`, `data/`, `DESIGN.md`, `evals/`, `GLOSSARY.md`, `grader/`, `harness/`, `Makefile`, `README.md`, `report_card.json`, `report_card.txt`, `SOLUTION.md`

## How to run

```bash
make setup                    # .venv, Python 3.11+
export ANTHROPIC_API_KEY=...
make grade                    # practice mailbox -> report_card.txt / .json
make sheet                    # exam mailbox -> answer_sheet.json
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- _No close links found yet._
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Nova** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore nova-invoice-audit`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
