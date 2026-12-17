---
project: "agora-trading-floor"
tags: ["code-map"]
files: 45
raw_tokens: 41926
---

# Agora: code map

Project card: [[agora-trading-floor]]. The most important files first. Reading all 45 files would cost about 41926 tokens; this page lets an AI open only the ones it needs.

- `web/src/api.ts` (169 lines): Typed client for the Agora API. In demo mode (static build) it reads a recorded snapshot instead. · defines `get`, `SessionSummary`, `TraderRow`, `FloorView`, `Point`, `EquityView`, `Position`, `Transaction`
- `src/agora/api/server.py` (208 lines): FastAPI backend for the floor dashboard. · defines `create_app`, `autopilot_loop`, `run_cycle_safely`, `lifespan`, `f`, `trading_day`, `floor_view`, `equity` · imports `src/agora/agents/personas.py`, `src/agora/config.py`, `src/agora/floor.py`, `src/agora/market/sim.py`, `src/agora/metrics.py`, `src/agora/tracing.py`
- `web/src/App.tsx` (222 lines) · defines `App`, `onEvent`, `runDay`, `toggleAuto` · imports `web/src/api.ts`, `web/src/components/Activity.tsx`, `web/src/components/EquityChart.tsx`, `web/src/components/MarketTable.tsx`, `web/src/components/Tickets.tsx`, `web/src/components/TraceView.tsx`
- `src/agora/cli.py` (119 lines): Command line: ``agora setup | cycle | backtest | serve | mcp-config``. · defines `cmd_setup`, `cmd_cycle`, `cmd_backtest`, `go`, `cmd_serve`, `cmd_mcp_config` · imports `src/agora/config.py`, `src/agora/floor.py`, `src/agora/db.py`, `src/agora/metrics.py`
- `src/agora/ledger.py` (159 lines): Accounts, order execution and the risk engine. · defines `from_settings`, `open_account`, `price`, `cash`, `holdings`, `equity`, `report`, `transactions` · imports `src/agora/db.py`
- `src/agora/floor.py` (157 lines): The trading floor: advances the market, runs every trader concurrently, and records what happened. · defines `brain_factory`, `setup`, `run_trader`, `emit`, `research`, `run_cycle`, `run`, `Floor` · imports `src/agora/agents/brains.py`, `src/agora/agents/personas.py`, `src/agora/agents/policies.py`, `src/agora/agents/runtime.py`, `src/agora/config.py`, `src/agora/db.py`
- `src/agora/db.py` (96 lines): SQLite storage shared by the floor, the MCP servers and the API. · defines `q`, `one`, `x`, `tx`, `get_meta`, `set_meta`, `today`, `log_event`
- `src/agora/mcp_servers/__main__.py` (41 lines): Run one floor MCP server over stdio, e.g. for Claude Desktop, Cursor or the stdio transport: · imports `src/agora/config.py`, `src/agora/db.py`, `src/agora/ledger.py`, `src/agora/mcp_servers/servers.py`
- `src/agora/config.py` (38 lines): Configuration from environment variables (prefix ``AGORA_``) or a .env file. · defines `get_settings`, `Settings`
- `web/src/format.ts` (23 lines) · defines `fmtMoney`, `fmtPrice`, `fmtPct`, `fmtWeight`, `tone`
- `pyproject.toml` (44 lines)
- `Dockerfile` (24 lines): --- build the dashboard
- `web/index.html` (15 lines)
- `web/src/main.tsx` (14 lines) · imports `web/src/App.tsx`, `web/src/styles.css`
- `src/agora/market/sim.py` (160 lines): A seeded, explainable market simulator. · defines `initialise`, `warm_up`, `last_prices`, `step`, `history`, `snapshot`, `ret`, `Security` · imports `src/agora/db.py`
- `src/agora/tracing.py` (136 lines): Tiny, dependency-free tracing: nested spans with timings, token usage and cost. · defines `set`, `to_dict`, `add`, `get`, `recent`, `trace`, `span`, `record_usage`
- `src/agora/agents/brains.py` (72 lines): Brains decide what an agent does next: either an LLM with native tool calling, or a deterministic · defines `respond`, `ToolCall`, `Turn`, `Brain`, `LLMBrain` · imports `src/agora/tracing.py`
- `src/agora/mcp_servers/servers.py` (151 lines): The MCP servers that make up the trading floor. · defines `accounts_server`, `get_account`, `buy_shares`, `sell_shares`, `get_transactions`, `account_report`, `market_server`, `get_market_snapshot` · imports `src/agora/db.py`, `src/agora/ledger.py`, `src/agora/market/__init__.py`
- `web/package.json` (30 lines)
- `web/tsconfig.json` (17 lines)
- `web/vite.config.ts` (8 lines)
- `src/agora/metrics.py` (86 lines): Performance and risk metrics for each trader, computed from daily equity snapshots. · defines `max_drawdown`, `summarize`, `benchmark_curve`, `floor_report`, `report_markdown` · imports `src/agora/db.py`
- `src/agora/agents/personas.py` (46 lines): The four traders on the floor and the researcher they can consult. Names are fictional. · defines `Trader`
- `src/agora/agents/policies.py` (202 lines): Deterministic rule-based brains. · defines `target_weights`, `clean`, `respond`, `PolicyBrain`, `PolicyResearcher` · imports `src/agora/agents/brains.py`
- `README.md` (149 lines)
- `web/src/styles.css` (320 lines): Agora · tokens
- `web/src/components/ui.tsx` (57 lines): Small accessible primitives built on Radix (the same primitives shadcn/ui and 21st.dev components use), · defines `Hint`, `Toggle`, `AnimatedNumber`
- `web/src/components/EquityChart.tsx` (140 lines) · defines `niceTicks`, `EquityChart`, `toRet`, `x`, `y`, `path`, `onMove`, `at` · imports `web/src/api.ts`, `web/src/format.ts`
- `src/agora/agents/runtime.py` (122 lines): A minimal, explicit agent loop over MCP. · defines `add_session`, `add_local`, `openai_tools`, `call`, `run_agent`, `ToolSpec`, `ToolBelt`, `AgentResult` · imports `src/agora/tracing.py`, `src/agora/agents/brains.py`
- `web/src/components/Activity.tsx` (83 lines) · defines `brainLabel`, `lastSession`, `describe`, `Activity` · imports `web/src/api.ts`
- `web/src/components/TraceView.tsx` (65 lines) · defines `flatten`, `label`, `TraceView`, `Row` · imports `web/src/api.ts`
- `web/src/components/TraderPanel.tsx` (61 lines) · defines `TraderPanel` · imports `web/src/api.ts`, `web/src/format.ts`, `web/src/components/ui.tsx`
- `web/src/components/Tickets.tsx` (70 lines) · defines `rejectedOrders`, `Tickets`, `Rejected`, `Item` · imports `web/src/api.ts`, `web/src/format.ts`
- `web/src/components/MarketTable.tsx` (51 lines) · defines `MarketTable` · imports `web/src/api.ts`, `web/src/format.ts`
- `src/agora/market/__init__.py` (1 lines)
- `scripts/export_demo.py` (55 lines): Record a run of the floor into static JSON so the dashboard can be published as a demo without a backend. · defines `go` · imports `src/agora/api/server.py`, `src/agora/config.py`, `src/agora/db.py`, `src/agora/floor.py`
- `src/agora/__init__.py` (1 lines)
- `src/agora/agents/__init__.py` (1 lines)
- `src/agora/api/__init__.py` (1 lines)
- `src/agora/mcp_servers/__init__.py` (1 lines)
- `tests/test_agents_and_floor.py` (103 lines) · defines `floor`, `test_cycle_runs_all_traders_with_research_and_trades`, `test_multi_day_run_is_deterministic`, `run`, `test_rejected_orders_are_resized_and_retried`, `test_negative_research_vetoes_new_position`, `respond`, `test_llm_style_brain_with_bad_tool_name_gets_error_not_crash` · imports `src/agora/agents/brains.py`, `src/agora/agents/personas.py`, `src/agora/agents/policies.py`, `src/agora/config.py`, `src/agora/db.py`, `src/agora/floor.py`
- `tests/test_mcp_servers.py` (88 lines) · defines `db`, `payload`, `test_tools_are_discoverable_with_schemas`, `test_buy_through_mcp_and_risk_rejection_is_a_tool_error`, `test_accounts_server_is_scoped_to_one_trader`, `test_market_and_news_servers`, `test_memory_server_persists_and_is_private`, `test_server_runs_over_stdio_as_separate_process` · imports `src/agora/db.py`, `src/agora/ledger.py`, `src/agora/market/sim.py`, `src/agora/mcp_servers/servers.py`
- `tests/test_market_and_ledger.py` (96 lines) · defines `db`, `test_simulator_is_deterministic_per_seed`, `test_snapshot_has_returns_vol_and_news`, `make_ledger`, `test_buy_sell_roundtrip_costs_spread_and_fees`, `test_risk_limits_are_enforced_by_the_ledger`, `test_position_limit_tells_agent_how_much_room_is_left`, `test_trade_count_limit_per_cycle` · imports `src/agora/db.py`, `src/agora/ledger.py`, `src/agora/market/sim.py`
- `tests/test_api.py` (51 lines) · defines `client`, `test_floor_equity_and_trader_views`, `test_market_news_metrics_events`, `test_cycle_endpoint_runs_a_day` · imports `src/agora/api/server.py`, `src/agora/config.py`, `src/agora/db.py`, `src/agora/floor.py`
- `tests/test_metrics_cli.py` (28 lines) · defines `test_drawdown_and_summary_known_values`, `test_backtest_cli_writes_report`, `test_mcp_config_points_at_module_entrypoint` · imports `src/agora/cli.py`, `src/agora/metrics.py`
