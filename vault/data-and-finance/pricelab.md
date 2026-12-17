---
id: "pricelab"
title: "PriceLab"
type: "data"
status: "paused"
one_liner: "A small research project I built to test a simple idea: the price gap between WTI and Brent crude tends to pull back toward its recent average, and I wanted to see whether trading that pullback surviv"
languages: ["python", "jupyter"]
frameworks: ["numpy", "pandas", "matplotlib"]
remote: "https://github.com/wenayy/pricelab"
last_commit: "2026-08-24"
related: ["sip-watch"]
fingerprint: "ed3b05dc02e1892a"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:17"
tags: ["project", "type/data", "status/paused", "stack/numpy", "stack/pandas", "stack/matplotlib", "stack/python", "stack/jupyter", "topic/trading-and-markets"]
---

# PriceLab

> A small research project I built to test a simple idea: the price gap between WTI and Brent crude tends to pull back toward its recent average, and I wanted to see whether trading that pullback surviv

**Type:** Data, ML and finance · **Status:** paused · **Repo:** https://github.com/wenayy/pricelab · **Last commit:** 2026-08-24

<!-- brain:hubs -->
**In the brain:** [[Type - Data- ML and finance]] · [[Tech - numpy]] · [[Tech - pandas]] · [[Tech - matplotlib]] · [[Tech - python]] · [[Tech - jupyter]] · [[Topic - trading and markets]] · code map: [[code/pricelab|pricelab code map]]
<!-- /brain:hubs -->

## What it is

A small research project I built to test a simple idea: the price gap between WTI and Brent crude tends to pull back toward its recent average, and I wanted to see whether trading that pullback survives once transaction costs are in the picture. The short answer is that a clean backtest is not proof of anything — it's evidence about one historical sample. I tried to build the thing so I could defend every number in it, rather than tune it until it looked profitable.

## Stack

python, jupyter, numpy, pandas, matplotlib

## Architecture and key files

- Top level: `PriceLab_Walkthrough.ipynb`, `README.md`, `REPORT_TEMPLATE.md`, `requirements.txt`, `run_analysis.py`, `src/`, `tests/`
- Built with numpy, pandas, matplotlib.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_analysis.py --refresh
python -m unittest discover -s tests -v
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[sip-watch]] (both about trading and markets)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **PriceLab** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore pricelab`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
