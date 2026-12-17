---
id: "predictionmodel-by-fastapi"
title: "Integrated Healthcare Management System"
type: "data"
status: "paused"
one_liner: "A comprehensive healthcare solution with insurance premium prediction and patient management."
languages: ["python", "shell", "jupyter"]
remote: "https://github.com/wenayy/PredictionModel-by-fastapi"
last_commit: "2026-04-11"
fingerprint: "821b19bd97cf33d5"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:17"
tags: ["project", "type/data", "status/paused", "stack/python", "stack/jupyter"]
---

# Integrated Healthcare Management System

> A comprehensive healthcare solution with insurance premium prediction and patient management.

**Type:** Data, ML and finance · **Status:** paused · **Repo:** https://github.com/wenayy/PredictionModel-by-fastapi · **Last commit:** 2026-04-11

<!-- brain:hubs -->
**In the brain:** [[Type - Data- ML and finance]] · [[Tech - python]] · [[Tech - jupyter]] · code map: [[code/predictionmodel-by-fastapi|predictionmodel-by-fastapi code map]]
<!-- /brain:hubs -->

## What it is

A comprehensive healthcare solution with insurance premium prediction and patient management. - **Insurance API** (Port 8000) - `app.py` - **Patient Management API** (Port 8001) - `main.py` - **Streamlit Frontend** - `frontend.py` Open **3 separate terminals** and run: **Terminal 1 - Insurance API:** **Terminal 2 - Patient Management API:**

## Stack

python, shell, jupyter

## Architecture and key files

- Top level: `app.py`, `fastapi_ml_model.ipynb`, `frontend.py`, `insurance.csv`, `main.py`, `model.pkl`, `patients.json`, `README.md`, `run-frontend.sh`, `run-insurance-api.sh`, `run-patient-api.sh`

## How to run

```bash
cd /Users/vinay/Desktop/fastapi-demo-api
./.venv/bin/python -m uvicorn app:app --port 8000 --reload
cd /Users/vinay/Desktop/fastapi-demo-api
./.venv/bin/python -m uvicorn main:app --port 8001 --reload
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- _No close links found yet._
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Integrated Healthcare Management System** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore predictionmodel-by-fastapi`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
