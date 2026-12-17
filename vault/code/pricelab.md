---
project: "pricelab"
tags: ["code-map"]
files: 9
raw_tokens: 4317
---

# PriceLab: code map

Project card: [[pricelab]]. The most important files first. Reading all 9 files would cost about 4317 tokens; this page lets an AI open only the ones it needs.

- `requirements.txt` (5 lines)
- `src/strategy.py` (116 lines): Pure functions for a WTI–Brent mean-reversion backtest. · defines `build_features`, `positions_from_zscore`, `run_backtest`, `calculate_metrics`, `StrategyConfig`
- `README.md` (84 lines): PriceLab — WTI–Brent Spread Mean-Reversion Study
- `run_analysis.py` (78 lines): Run the complete PriceLab research pipeline. · defines `parse_args` · imports `src/data.py`, `src/research.py`, `src/strategy.py`
- `REPORT_TEMPLATE.md` (52 lines): PriceLab Research Report
- `src/data.py` (58 lines): Download and validate the real WTI–Brent daily price dataset. · defines `download_latest_prices`, `load_prices`
- `src/research.py` (34 lines): Out-of-sample evaluation and deliberately small parameter checks. · defines `period_metrics`, `sensitivity_table` · imports `src/strategy.py`
- `src/__init__.py` (2 lines): PriceLab strategy package.
- `tests/test_strategy.py` (68 lines) · defines `test_spread_is_wti_minus_brent`, `test_stateful_entries_and_exits`, `test_signal_is_lagged_before_earning_pnl`, `test_cost_is_charged_on_position_change`, `test_metrics_rebase_an_isolated_period`, `StrategyTests` · imports `src/strategy.py`
