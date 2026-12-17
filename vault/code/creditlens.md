---
project: "creditlens"
tags: ["code-map"]
files: 10
raw_tokens: 6330
---

# CreditLens: code map

Project card: [[creditlens]]. The most important files first. Reading all 10 files would cost about 6330 tokens; this page lets an AI open only the ones it needs.

- `api/main.py` (68 lines): Stage 4: prediction API. · defines `tier_for`, `health`, `predict`, `PredictRequest`, `PredictResponse`
- `requirements.txt` (12 lines)
- `README.md` (84 lines): CreditLens
- `sql/features.sql` (107 lines): Stage 2: one row per applicant (SK_ID_CURR) with credit-bureau, past-application,
- `pipeline/train.py` (137 lines): Stage 3: train a logistic regression baseline and an XGBoost default model, · defines `load_features`, `encode`, `ks_stat`, `metrics`, `drift_reference`
- `pipeline/load.py` (90 lines): Stage 1: raw Home Credit CSVs -> cleaned tables in data/creditlens.db. · defines `sha256`, `clean_application`, `clean_previous`
- `monitoring/drift.py` (73 lines): Stage 5: drift monitor. · defines `psi`, `status`, `drift_report`
- `api/benchmark.py` (34 lines): Latency benchmark for POST /predict: 500 calls in-process, reports p50/p95/p99.
- `pipeline/features.py` (21 lines): Stage 2 runner: executes sql/features.sql against data/creditlens.db.
- `tests/test_drift.py` (41 lines): The drift monitor must stay quiet on an unchanged population and flag a shifted one. · defines `batch`, `status_of`, `test_unchanged_population_is_stable`, `test_shifted_population_is_flagged`
