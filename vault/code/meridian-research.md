---
project: "meridian-research"
tags: ["code-map"]
files: 30
raw_tokens: 30271
---

# Meridian: code map

Project card: [[meridian-research]]. The most important files first. Reading all 30 files would cost about 30271 tokens; this page lets an AI open only the ones it needs.

- `src/meridian/api/server.py` (118 lines): FastAPI service with a live research console. · defines `create_app`, `lifespan`, `health`, `research`, `emit`, `worker`, `stream`, `report_md` · imports `src/meridian/config.py`, `src/meridian/orchestrator.py`, `src/meridian/report.py`, `src/meridian/tracing.py`, `src/meridian/llm.py`
- `src/meridian/orchestrator.py` (307 lines): The research orchestrator: a planner/worker/editor multi-agent pipeline. · defines `exceeded`, `pmap`, `register`, `add_evidence`, `research_sub_question`, `read`, `run`, `finalize` · imports `src/meridian/agents/__init__.py`, `src/meridian/config.py`, `src/meridian/credibility.py`, `src/meridian/llm.py`, `src/meridian/models.py`, `src/meridian/tools/fetch.py`
- `src/meridian/llm.py` (160 lines): Provider-agnostic LLM client. · defines `complete`, `stream`, `structured`, `default_fake_handler`, `LLM`, `OpenAICompatLLM`, `FakeLLM` · imports `src/meridian/tracing.py`, `src/meridian/fakes.py`
- `src/meridian/cli.py` (113 lines): Command line: ``meridian research | bench | serve``. · defines `cmd_research`, `cmd_bench`, `cmd_serve` · imports `src/meridian/config.py`, `src/meridian/orchestrator.py`, `src/meridian/report.py`, `src/meridian/llm.py`, `src/meridian/eval/bench.py`
- `src/meridian/tracing.py` (134 lines): Tiny, dependency-free tracing: nested spans with timings, token usage and cost. · defines `set`, `to_dict`, `add`, `get`, `recent`, `trace`, `span`, `record_usage`
- `src/meridian/models.py` (111 lines): Typed contracts passed between agents. Every LLM output is validated against one of these. · defines `markdown`, `SubQuestion`, `ResearchPlan`, `GuardrailVerdict`, `Source`, `ExtractedClaim`, `Extraction`, `Evidence` · imports `src/meridian/report.py`
- `src/meridian/config.py` (45 lines): Configuration from environment variables (prefix ``MERIDIAN_``) or a .env file. · defines `get_settings`, `Settings`
- `pyproject.toml` (47 lines)
- `Dockerfile` (13 lines)
- `src/meridian/report.py` (96 lines): Render a Report to Markdown or standalone HTML. · defines `render_markdown`, `markdown_to_html`, `render_html` · imports `src/meridian/models.py`
- `src/meridian/tools/cache.py` (42 lines): A tiny SQLite key-value cache with TTL, shared by search and fetch tools. · defines `key`, `get`, `set`, `Cache`
- `src/meridian/tools/search.py` (184 lines): Pluggable web search. · defines `search`, `page`, `make_search`, `SearchResult`, `SearchProvider`, `TavilySearch`, `BraveSearch`, `SerperSearch` · imports `src/meridian/tracing.py`, `src/meridian/tools/cache.py`
- `README.md` (140 lines)
- `src/meridian/fakes.py` (87 lines): A deterministic, rule-based model that plays every agent role. · defines `scripted_handler`
- `src/meridian/api/static/index.html` (115 lines)
- `src/meridian/eval/bench.py` (76 lines): Benchmark harness for research quality on the offline synthetic web. · defines `contains`, `score`, `run_benchmark`, `markdown_table` · imports `src/meridian/models.py`, `src/meridian/orchestrator.py`
- `src/meridian/credibility.py` (72 lines): Source credibility scoring and near-duplicate detection. · defines `domain_of`, `score_source`, `shingles`, `jaccard`, `is_near_duplicate`
- `src/meridian/tools/fetch.py` (77 lines): Fetch a URL and extract the readable main text (boilerplate stripped), with caching. · defines `extract_text`, `fetch`, `Fetcher` · imports `src/meridian/tracing.py`, `src/meridian/tools/cache.py`, `src/meridian/tools/search.py`
- `src/meridian/agents/__init__.py` (1 lines)
- `src/meridian/agents/roles.py` (198 lines): The agent roles. Each is a small function around one structured LLM call, so it can be tested · defines `check_input`, `plan`, `quote_in_text`, `extract`, `format_evidence`, `review`, `outline`, `write_section` · imports `src/meridian/__init__.py`, `src/meridian/llm.py`, `src/meridian/models.py`, `src/meridian/tracing.py`
- `src/meridian/__init__.py` (1 lines)
- `scripts/build_benchmark.py` (147 lines): Generate the offline benchmark: a small *synthetic web* about a FICTIONAL grid-scale sodium-ion
- `src/meridian/prompts.py` (56 lines): Prompts for every agent role. The TASK tag at the top of each system prompt identifies the role
- `src/meridian/api/__init__.py` (1 lines)
- `src/meridian/eval/__init__.py` (1 lines)
- `src/meridian/tools/__init__.py` (1 lines)
- `tests/conftest.py` (24 lines) · defines `settings`, `make_orch` · imports `src/meridian/config.py`, `src/meridian/llm.py`, `src/meridian/orchestrator.py`
- `tests/test_pipeline.py` (159 lines) · defines `test_end_to_end_report_is_cited_and_renumbered`, `test_most_credible_sources_are_read_first`, `test_syndicated_copy_is_flagged_as_near_duplicate`, `test_review_gaps_trigger_a_second_round_on_gaps_only`, `handler`, `test_conflicts_are_reported_with_renumbered_sources`, `test_budget_stop_still_produces_a_report`, `test_guardrail_regex_blocks_without_llm_call` · imports `src/meridian/agents/__init__.py`, `src/meridian/api/server.py`, `src/meridian/eval/bench.py`, `src/meridian/fakes.py`, `src/meridian/llm.py`, `src/meridian/models.py`
- `tests/test_tools.py` (84 lines) · defines `test_credibility_ordering_and_reasons`, `test_near_duplicate_detection`, `test_extract_text_strips_boilerplate`, `test_quote_verification_catches_fabrication`, `test_cache_and_cached_search`, `test_local_corpus_ranks_relevant_page_first`, `test_pmap_preserves_order_and_trace_context`, `work` · imports `src/meridian/agents/roles.py`, `src/meridian/credibility.py`, `src/meridian/orchestrator.py`, `src/meridian/tools/cache.py`, `src/meridian/tools/fetch.py`, `src/meridian/tools/search.py`
- `tests/test_api.py` (13 lines) · defines `test_demo_mode_runs_offline_with_local_search` · imports `src/meridian/api/server.py`, `src/meridian/config.py`
