---
project: "verity-rag"
tags: ["code-map"]
files: 76
raw_tokens: 43668
---

# Verity: code map

Project card: [[verity-rag]]. The most important files first. Reading all 76 files would cost about 43668 tokens; this page lets an AI open only the ones it needs.

- `src/verity/api/server.py` (145 lines): FastAPI service. · defines `create_app`, `lifespan`, `provider_errors`, `health`, `ask`, `ask_stream`, `worker`, `events` · imports `src/verity/agent/agent.py`, `src/verity/config.py`, `src/verity/index/store.py`, `src/verity/tracing.py`, `src/verity/llm.py`
- `src/verity/llm.py` (230 lines): Provider-agnostic LLM client. · defines `complete`, `stream`, `structured`, `default_fake_handler`, `extractive_demo_handler`, `LLM`, `OpenAICompatLLM`, `FakeLLM` · imports `src/verity/tracing.py`, `src/verity/index/bm25.py`
- `src/verity/cli.py` (145 lines): Command line: ``verity ingest | ask | chat | eval | serve``. · defines `cmd_ingest`, `cmd_ask`, `cmd_chat`, `cmd_eval`, `cmd_serve` · imports `src/verity/config.py`, `src/verity/index/store.py`, `src/verity/tracing.py`, `src/verity/agent/agent.py`, `src/verity/eval/__init__.py`, `src/verity/ingest/loaders.py`
- `src/verity/tracing.py` (137 lines): Tiny, dependency-free tracing: nested spans with timings, token usage and cost. · defines `set`, `to_dict`, `add`, `get`, `recent`, `trace`, `span`, `record_usage`
- `src/verity/index/store.py` (86 lines): The knowledge index: chunks + BM25 + dense vectors, persisted to a directory. · defines `make_embedder`, `build`, `from_settings`, `dense_search`, `bm25_search`, `chunks_for_doc`, `save`, `load` · imports `src/verity/config.py`, `src/verity/ingest/chunking.py`, `src/verity/ingest/loaders.py`, `src/verity/tracing.py`, `src/verity/index/bm25.py`, `src/verity/index/embeddings.py`
- `src/verity/config.py` (60 lines): Runtime configuration, read from environment variables (prefix ``VERITY_``) or a .env file. · defines `get_settings`, `Settings`
- `src/verity/ingest/loaders.py` (41 lines): Load Markdown, plain-text and PDF files into ``Document`` objects. · defines `load_file`, `load_documents`, `Document`
- `pyproject.toml` (48 lines)
- `docker-compose.yml` (29 lines): Option A (cloud LLM):   cp .env.example .env  # set VERITY_LLM_API_KEY
- `Dockerfile` (20 lines)
- `src/verity/agent/agent.py` (261 lines): The agentic RAG loop: an explicit, inspectable state machine (no framework magic). · defines `stream`, `step`, `ask`, `build_agent`, `Route`, `Standalone`, `Grade`, `Verdict` · imports `src/verity/__init__.py`, `src/verity/ingest/chunking.py`, `src/verity/llm.py`, `src/verity/retrieval/retriever.py`, `src/verity/tracing.py`, `src/verity/config.py`
- `src/verity/retrieval/retriever.py` (164 lines): Hybrid retrieval pipeline. · defines `doc_ids`, `rrf`, `mmr`, `expand_query`, `fuse`, `llm_rerank`, `retrieve`, `Hit` · imports `src/verity/__init__.py`, `src/verity/index/store.py`, `src/verity/ingest/chunking.py`, `src/verity/llm.py`, `src/verity/tracing.py`
- `src/verity/ingest/chunking.py` (133 lines): Chunking strategies. · defines `chunk_document`, `chunk_documents`, `Chunk` · imports `src/verity/ingest/loaders.py`
- `src/verity/index/embeddings.py` (107 lines): Embedding providers. All return L2-normalised float32 matrices. · defines `fit`, `embed`, `save`, `load`, `Embedder`, `LSAEmbedder`, `HashingEmbedder`, `OpenAIEmbedder` · imports `src/verity/tracing.py`
- `src/verity/index/bm25.py` (74 lines): Okapi BM25 over an inverted index, implemented from scratch (no rank_bm25 dependency). · defines `tokenize`, `fit`, `scores`, `search`, `to_dict`, `from_dict`, `BM25`
- `src/verity/__init__.py` (1 lines)
- `scripts/build_corpus.py` (521 lines): Generate the Helix Freight synthetic knowledge base and its golden eval set. · defines `money`, `write_employee`, `write_product`, `write_contract`, `golden`, `add`, `hard_questions`, `Employee`
- `README.md` (163 lines)
- `src/verity/api/static/index.html` (118 lines)
- `src/verity/eval/metrics.py` (39 lines): Retrieval metrics over document-level rankings. · defines `reciprocal_rank`, `recall_at_k`, `ndcg_at_k`, `keyword_coverage`
- `src/verity/eval/runner.py` (178 lines): Evaluation harness. · defines `load_golden`, `row`, `eval_retrieval`, `mean`, `judge`, `eval_answers`, `run_ablation`, `ablation_markdown` · imports `src/verity/__init__.py`, `src/verity/agent/agent.py`, `src/verity/index/store.py`, `src/verity/llm.py`, `src/verity/retrieval/retriever.py`, `src/verity/tracing.py`
- `src/verity/eval/__init__.py` (1 lines)
- `src/verity/prompts.py` (59 lines): All prompts in one place. Each system prompt carries a TASK tag so logs/traces and the
- `evals/results/retrieval.md` (46 lines): Retrieval evaluation (k=5)
- `knowledge_base/policies/leave-policy.md` (9 lines): Leave and Time Off Policy
- `knowledge_base/policies/security-incident-policy.md` (9 lines): Information Security and Incident Response Policy
- `knowledge_base/products/routeiq.md` (24 lines): RouteIQ
- `knowledge_base/products/docksense.md` (24 lines): DockSense
- `knowledge_base/products/pulse.md` (24 lines): Pulse
- `knowledge_base/products/ledgerlink.md` (24 lines): LedgerLink
- `knowledge_base/policies/support-sla.md` (9 lines): Customer Support Tiers and SLAs
- `knowledge_base/policies/remote-work-policy.md` (8 lines): Remote and Hybrid Work Policy
- `knowledge_base/policies/expense-policy.md` (9 lines): Travel and Expense Policy
- `knowledge_base/contracts/bharat-steel.md` (18 lines): Contract: Bharat Steel Movers
- `knowledge_base/contracts/nordhavn-logistics.md` (17 lines): Contract: Nordhavn Logistics
- `knowledge_base/contracts/helvetia-parcel.md` (18 lines): Contract: Helvetia Parcel
- `knowledge_base/contracts/kaveri-foods.md` (18 lines): Contract: Kaveri Foods
- `knowledge_base/contracts/gulfstar-distribution.md` (18 lines): Contract: Gulfstar Distribution
- `knowledge_base/employees/tanvi-joshi.md` (15 lines): Tanvi Joshi
- `knowledge_base/contracts/tejas-pharma.md` (18 lines): Contract: Tejas Pharma
- `knowledge_base/employees/priya-nair.md` (15 lines): Priya Nair
- `knowledge_base/employees/arjun-bhatt.md` (14 lines): Arjun Bhatt
- `knowledge_base/employees/meera-iyer.md` (14 lines): Meera Iyer
- `knowledge_base/employees/daniel-okoro.md` (15 lines): Daniel Okoro
- `knowledge_base/employees/lena-fischer.md` (15 lines): Lena Fischer
- `knowledge_base/contracts/lusitania-cold.md` (17 lines): Contract: Lusitania Cold Chain
- `knowledge_base/contracts/atlantico-retail.md` (17 lines): Contract: Atlantico Retail
- `knowledge_base/contracts/saffron-ecom.md` (17 lines): Contract: Saffron eCom
- `knowledge_base/employees/sofia-mendes.md` (14 lines): Sofia Mendes
- `knowledge_base/contracts/oasis-mart.md` (17 lines): Contract: Oasis Mart
- `knowledge_base/employees/omar-haddad.md` (15 lines): Omar Haddad
- `knowledge_base/employees/rhea-kapoor.md` (15 lines): Rhea Kapoor
- `knowledge_base/employees/kabir-rao.md` (15 lines): Kabir Rao
- `knowledge_base/contracts/medina-trading.md` (17 lines): Contract: Medina Trading Co
- `knowledge_base/contracts/deccan-agro.md` (17 lines): Contract: Deccan Agro
- `knowledge_base/employees/vikram-sethi.md` (14 lines): Vikram Sethi
- `knowledge_base/employees/rohan-das.md` (14 lines): Rohan Das
- `knowledge_base/employees/fatima-zahra.md` (14 lines): Fatima Zahra
- `knowledge_base/employees/neha-kulkarni.md` (14 lines): Neha Kulkarni
- `knowledge_base/employees/joao-pereira.md` (14 lines): Joao Pereira
