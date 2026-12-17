---
project: "nova-invoice-audit"
tags: ["code-map"]
files: 40
raw_tokens: 91122
---

# Nova: code map

Project card: [[nova-invoice-audit]]. The most important files first. Reading all 40 files would cost about 91122 tokens; this page lets an AI open only the ones it needs.

- `harness/nova/money.py` (91 lines): Money and date arithmetic, exactly as GLOSSARY.md states it: Decimal, half up to cents, nothing else rounded. · defines `D`, `r2`, `pct_of`, `money`, `to_date`, `days`, `add_days`, `ceil_div`
- `harness/nova/world.py` (528 lines): The world as of a date: every fact from documents received by then, joined up and ranked by authority. · defines `norm_id`, `norm_lane`, `norm_awb`, `norm_name`, `ev`, `cite`, `covers`, `holds` · imports `harness/nova/money.py`
- `harness/nova/store.py` (100 lines): Everything the harness knows lives under --state-dir, as JSON, so a fresh process can pick up where the last stopped. · defines `index`, `save_doc`, `doc`, `docs`, `facts`, `save_facts`, `feedback`, `save_feedback`
- `harness/nova/checks.py` (952 lines): The six checks, as GLOSSARY.md defines them. Each returns Items: a verdict, an amount and the citations behind it. · defines `key_tuple`, `cite`, `to_usd`, `pickup_of`, `is_pickup`, `chargeable_kg`, `dg_status`, `dg_cite` · imports `harness/nova/money.py`, `harness/nova/pricing.py`, `harness/nova/world.py`
- `GLOSSARY.md` (342 lines): Glossary
- `grader/make_sheet.py` (136 lines): report.json -> answer_sheet.json (Part 1 of the submission). · defines `money`, `item_id`, `items`, `sheet_from_items`, `make_sheet`
- `harness/nova/facts.py` (518 lines): Read facts out of one document with the model, then check every quote against the page text. · defines `obj`, `arr`, `fix_quote`, `parse_date`, `cell`, `ocr_pages`, `read_facts`, `lines_add_up` · imports `harness/nova/docs.py`, `harness/nova/llm.py`, `harness/nova/money.py`
- `harness/requirements.txt` (13 lines): Pinned. Add your own below; keep them pinned so the grader installs exactly what you ran.
- `grader/score.py` (981 lines): Score a replay: every report the harness printed, against a key. Deterministic; used by run_grader.py. · defines `name_tokens`, `names_match`, `dec`, `norm_invoice`, `key_class`, `key_tuple`, `key_str`, `doc_norm` · imports `grader/extract.py`, `grader/grade_sheet.py`, `grader/make_sheet.py`
- `evals/build_mailboxes.py` (523 lines): Build our own eval mailboxes: new carrier, new customer, new contract wording, new invoice layouts. · defines `r2`, `money`, `ddmm`, `pdf`, `addr`, `contract`, `advice`, `tracking`
- `grader/extract.py` (199 lines): Read mailbox files back as text, page by page, the way the grader checks a citation. · defines `norm`, `pdf_pages`, `pdf_is_image_only`, `xlsx_pages`, `parse_eml`, `email_lines`, `attachments`, `pages_of`
- `grader/grade_sheet.py` (283 lines): Compare an answer_sheet.json with a key and print one page: totals on top, then one row per class. · defines `items_from_answer_key`, `items_from_answers_dir`, `load_key`, `grade`, `page` · imports `grader/make_sheet.py`
- `harness/nova/docs.py` (81 lines): Read one batch folder of .eml files into documents: the email body and each attachment, page by page. · defines `to_json`, `read_batch`, `norm`, `find_quote`, `Document`
- `SOLUTION.md` (83 lines): Solution: results and limits
- `DESIGN.md` (78 lines): Design
- `README.md` (90 lines): Nova: an AI harness that finds the money leaking out of freight invoices
- `report_card.txt` (66 lines)
- `harness/nova/pricing.py` (172 lines): What a shipment should have cost: the rate in force on its pickup date, by precedence, or why we can't say. · defines `rate_for`, `RateAnswer` · imports `harness/nova/money.py`, `harness/nova/world.py`
- `harness/nova/llm.py` (116 lines): The one place the harness talks to a model: structured output through a forced tool call, cached on disk. · defines `model_name`, `call_tool`, `image_block`, `LLMError` · imports `harness/nova/store.py`
- `grader/run_grader.py` (247 lines): Replay the mailbox through a harness, batch by batch, and print the report card. · defines `world_dir`, `feedback_file`, `run_step`, `harness_env`, `absolute`, `replay`, `step`, `mailboxes`
- `harness/nova/__init__.py` (2 lines): Nova freight-invoice audit harness.
- `harness/nova/report.py` (191 lines): report: build the world as of a date, run the checks, apply a person's decisions, choose actions per mode. · defines `build_report`, `run_checks`, `apply_feedback`, `choose_actions`, `confidence`, `serialise` · imports `harness/nova/__init__.py`, `harness/nova/checks.py`, `harness/nova/money.py`, `harness/nova/store.py`, `harness/nova/world.py`
- `grader/validate.py` (133 lines): Check a report.json before grading: the schema, every citation, and the harness command line. · defines `schema_path`, `schema_errors`, `citation_errors`, `cli_errors` · imports `grader/extract.py`, `grader/make_sheet.py`
- `tools/run_mailbox.py` (125 lines): Run your harness over one mailbox and keep the report. Behind `make sheet` and `make run`. · defines `harness_cmd`, `step`, `batch_dates`, `run`
- `evals/run_evals.py` (102 lines): Run your eval cases (evals/cases/*.yaml) through your harness and score them. Behind `make eval`. · defines `find_item`, `check`
- `harness/harness.py` (86 lines): Your harness. The grader calls exactly these three commands, in a fresh process each time: · defines `ingest`, `report`, `feedback`
- `evals/README.md` (40 lines): Your eval set
- `harness/nova/ingest.py` (40 lines): ingest: store every document of a batch, then read facts out of the ones we haven't read before. · defines `ingest_batch`, `read` · imports `harness/nova/docs.py`, `harness/nova/facts.py`, `harness/nova/store.py`
- `harness/nova/feedback.py` (21 lines): feedback: keep a person's decisions, with the batch they came after, so later reports can apply them. · defines `take_feedback` · imports `harness/nova/store.py`
- `grader/README.md` (11 lines): Grader
- `data/README.md` (8 lines): Data
- `data/examples/cashback/EXPLANATION.md` (109 lines): Worked example: Cashback: quarterly rebate earned and not credited
- `data/examples/late_fees/EXPLANATION.md` (104 lines): Worked example: Late fee not owed: fee billed despite an extension
- `data/examples/overcharge/EXPLANATION.md` (100 lines): Worked example: Overcharge: wrong rate
- `data/examples/waived_but_billed/EXPLANATION.md` (97 lines): Worked example: Waived but billed
- `data/examples/conflict/EXPLANATION.md` (96 lines): Worked example: Conflict: two authorised sources disagree
- `data/examples/duplicate/EXPLANATION.md` (94 lines): Worked example: Duplicate: exact resend of a paid invoice
- `data/examples/duplicate_rebilled_4_months/EXPLANATION.md` (88 lines): Worked example: Duplicate: the same charge re-billed four months later
- `data/examples/expiry/EXPLANATION.md` (74 lines): Worked example: Expiry: contract deadline inside 60 days
- `data/examples/README.md` (11 lines): Worked examples
