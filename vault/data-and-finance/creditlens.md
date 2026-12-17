---
id: "creditlens"
title: "CreditLens"
type: "data"
status: "active"
one_liner: "Loan default prediction pipeline for consumer lending, built on the Home Credit Default Risk dataset (307,511 applicants, 17.3M source rows)."
languages: ["python", "sql"]
frameworks: ["pandas", "numpy", "scikit-learn", "fastapi"]
remote: "https://github.com/wenayy/creditlens"
last_commit: "2026-10-30"
fingerprint: "e1ba58eb128893b7"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:15"
tags: ["project", "type/data", "status/active", "stack/pandas", "stack/numpy", "stack/scikit-learn", "stack/fastapi", "stack/python", "stack/sql", "topic/loans-and-credit"]
---

# CreditLens

> Loan default prediction pipeline for consumer lending, built on the Home Credit Default Risk dataset (307,511 applicants, 17.3M source rows).

**Type:** Data, ML and finance · **Status:** active · **Repo:** https://github.com/wenayy/creditlens · **Last commit:** 2026-10-30

<!-- brain:hubs -->
**In the brain:** [[Type - Data- ML and finance]] · [[Tech - pandas]] · [[Tech - numpy]] · [[Tech - scikit-learn]] · [[Tech - fastapi]] · [[Tech - python]] · [[Tech - sql]] · [[Topic - loans and credit]] · code map: [[code/creditlens|creditlens code map]]
<!-- /brain:hubs -->

## What it is

Loan default prediction pipeline for consumer lending, built on the Home Credit Default Risk dataset (307,511 applicants, 17.3M source rows). Each stage is a script, and every output can be traced back to the exact source file that produced it. Held-out test set: 61,503 applicants, never seen during training.

## Stack

python, sql, pandas, numpy, scikit-learn, fastapi

## Architecture and key files

- Top level: `api/`, `docs/`, `monitoring/`, `pipeline/`, `README.md`, `reports/`, `requirements.txt`, `sql/`, `tests/`
- Built with pandas, numpy, scikit-learn, fastapi.

## How to run

```bash
pip install -r requirements.txt
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- _No close links found yet._
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **CreditLens** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore creditlens`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
