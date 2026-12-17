---
project: "cliffcut"
tags: ["code-map"]
files: 39
raw_tokens: 83242
---

# cliffcut: code map

Project card: [[cliffcut]]. The most important files first. Reading all 39 files would cost about 83242 tokens; this page lets an AI open only the ones it needs.

- `web/src/App.tsx` (710 lines) · defines `App`, `ListItem`, `PromoGroups`, `Rejected`, `PassGate`, `ReviewBar`, `StoryStrip`, `AskTrailer` · imports `web/src/components/CutStrip.tsx`, `web/src/components/Inspector.tsx`, `web/src/components/LinedScript.tsx`, `web/src/components/Logo.tsx`, `web/src/components/ModelsTable.tsx`, `web/src/components/QualityReport.tsx`
- `server/app.py` (580 lines): Cliffcut API. · defines `sess`, `run_dir`, `episodes`, `config`, `list_shows`, `get_show`, `get_episode`, `check` · imports `promo/cuts.py`, `promo/pipeline.py`, `promo/providers.py`, `promo/run.py`, `promo/timeline.py`
- `promo/pipeline.py` (762 lines): Find, cut, check and rank promos and next-episode teasers for a whole show. · defines `main_characters`, `guidance`, `trailer_system`, `story_map`, `script_lines`, `transcript`, `after_cut`, `synopsis` · imports `promo/cuts.py`, `promo/providers.py`, `promo/rubric.py`, `promo/timeline.py`
- `web/src/lib.ts` (249 lines) · defines `tc`, `rememberKey`, `setPasscode`, `checkKey`, `demoReq`, `req`, `smpte`, `toEDL`
- `web/src/index.css` (61 lines)
- `promo/providers.py` (229 lines): One interface for every model: anything that speaks the OpenAI chat-completions API. · defines `load_presets`, `cache_get`, `cache_put`, `add`, `from_preset`, `complete`, `list_models`, `parse_json` · imports `promo/anthropic_provider.py`
- `promo/timeline.py` (180 lines): One timeline per episode: every shot, action, line and sound effect, with times. · defines `duration`, `of`, `by_id`, `seconds`, `stamp`, `looks_like_kuku`, `parse_kuku`, `load_episode` · imports `promo/formats.py`
- `Dockerfile` (26 lines): The public test server (Render free web service, or any Docker host): the web app and the API in one container.
- `web/index.html` (14 lines)
- `web/src/main.tsx` (11 lines) · imports `web/src/index.css`, `web/src/App.tsx`
- `promo/cuts.py` (195 lines): Turn "event A to event B" into clean cut times. · defines `boundaries`, `inside`, `speech_at`, `on_boundary`, `sliver_ok`, `clean_boundaries`, `snap_in`, `snap_out` · imports `promo/timeline.py`
- `web/src/components/Inspector.tsx` (498 lines) · defines `withoutShots`, `plainCheck`, `Inspector`, `WhyCard`, `VideoSection`, `Section`, `Row`, `Clock` · imports `web/src/lib.ts`, `web/src/components/VideoPreview.tsx`
- `web/package.json` (34 lines)
- `web/vite.config.ts` (9 lines)
- `web/tsconfig.json` (8 lines)
- `web/src/components/RunPanel.tsx` (389 lines) · defines `parseEpisodes`, `RunPanel`, `StageList`, `loadModels`, `run`, `upload`, `Props` · imports `web/src/lib.ts`, `web/src/components/Logo.tsx`
- `promo/rubric.py` (151 lines): Scores that can be checked, not vibes. · defines `apply_rubric`, `add` · imports `promo/timeline.py`
- `web/src/components/Logo.tsx` (68 lines): The mark is a lined script in miniature: two staggered coverage lines (two · defines `Logo`, `Working`, `play`, `line`
- `promo/formats.py` (260 lines): Read scripts in formats other than Kuku's. · defines `match`, `looks_like_screenplay`, `parse_screenplay`, `add`, `convert_with_model`, `read_text`, `fdx_to_screenplay`, `looks_like_subtitles` · imports `promo/providers.py`, `promo/timeline.py`
- `README.md` (72 lines)
- `web/src/components/QualityReport.tsx` (147 lines): Kuku's brief asks two things of every run: "Rank them: which would you post first, and why?" · defines `rankReason`, `QualityReport`, `label`, `failed`, `pct`, `Bucket` · imports `web/src/lib.ts`
- `web/src/components/ModelsTable.tsx` (135 lines) · defines `overlap`, `ModelsTable`, `judged`, `share`, `Metric` · imports `web/src/lib.ts`
- `web/src/components/LinedScript.tsx` (138 lines) · defines `fmt`, `Beat`, `PromoScript`, `LinedScript`, `Marker`, `Tag`, `Key`, `inSeg` · imports `web/src/lib.ts`
- `web/src/components/VideoPreview.tsx` (71 lines): Plays the promo itself from the episode videos on this computer: piece 1, then piece 2…, · defines `VideoPreview`, `playPiece`, `go`, `onTime` · imports `web/src/lib.ts`
- `web/src/components/CutStrip.tsx` (51 lines) · defines `m`, `CutStrip`, `pct` · imports `web/src/lib.ts`
- `promo/anthropic_provider.py` (69 lines): Claude, through the official Anthropic SDK (not an OpenAI-compatible shim). · defines `complete`, `list_models`, `AnthropicProvider` · imports `promo/providers.py`
- `promo/run.py` (71 lines): Command line: run the whole pipeline on a show folder and save the run. · defines `load_env`, `episodes_arg` · imports `promo/pipeline.py`, `promo/providers.py`, `promo/timeline.py`
- `promo/__init__.py` (1 lines)
- `samples/sample-show/episode-01.txt` (179 lines)
- `samples/sample-show/episode-02.txt` (147 lines)
- `samples/sample-show/episode-03.txt` (143 lines)
- `scripts/export_demo.py` (78 lines): Bake the online demo: the web app plus finished runs as static JSON (no server, no keys). · defines `num`, `check_key`, `write` · imports `server/app.py`
- `samples/genres/thriller/episode-01.txt` (87 lines)
- `web/src/vite-env.d.ts` (2 lines): <reference types="vite/client" />
- `server/__init__.py` (1 lines)
- `tests/fixtures/mini_episode.txt` (47 lines)
- `tests/test_pipeline.py` (298 lines): Pipeline tests with a replayed model: no network, deterministic, cover every stage. · defines `lines`, `fake_model`, `answer`, `test_full_run_on_sample_show`, `test_failed_candidate_goes_back_once_with_the_reason`, `test_rank_spreads_hook_types_and_drops_duplicates`, `item`, `test_parse_json_recovers_common_model_mess` · imports `promo/pipeline.py`, `promo/providers.py`, `promo/timeline.py`, `promo/cuts.py`, `promo/__init__.py`, `promo/rubric.py`
- `tests/test_server.py` (148 lines) · defines `test_sample_show_and_live_check`, `test_upload_unseen_format_then_run_with_a_model`, `answer`, `test_locked_show_needs_passcode`, `test_missing_key_is_a_400_with_the_reason`, `test_editor_decisions_are_remembered`, `test_render_cuts_the_promo_from_episode_videos`, `test_public_server_needs_the_visitors_own_key` · imports `promo/pipeline.py`, `promo/providers.py`, `server/app.py`
- `tests/test_core.py` (147 lines) · defines `test_time_round_trip`, `test_parse_fixture`, `test_rejects_other_formats`, `test_line_crossing_a_shot_boundary_moves_the_cut`, `test_segment_snaps_to_clean_shot_boundaries`, `test_long_shot_is_trimmed_not_waited_on`, `test_flash_frame_is_avoided`, `test_unknown_event_id_fails_loudly` · imports `promo/cuts.py`, `promo/timeline.py`
