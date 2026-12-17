---
project: "ai-vinay"
tags: ["code-map"]
files: 29
raw_tokens: 38922
---

# AI Vinay: code map

Project card: [[ai-vinay]]. The most important files first. Reading all 29 files would cost about 38922 tokens; this page lets an AI open only the ones it needs.

- `web/app.js` (358 lines) · defines `toast`, `el`, `api`, `showPage`, `callerName`, `date`, `empty`, `callRows`
- `main.py` (7 lines): Start the local dashboard: python main.py. · imports `src/config.py`
- `web/index.html` (19 lines)
- `src/config.py` (98 lines): Configuration validation without exposing credentials to the browser. · defines `configuration_status`, `require_configuration`, `unique_mapping`, `load_mapping`, `validate_document`, `configured_voices`, `resolve_voice`, `UniqueLoader`
- `src/personality.py` (281 lines): AI Vinay — Personality & System Prompt Builder · defines `get_language_instruction`, `build_system_prompt` · imports `src/config.py`, `src/memory.py`, `src/college_style.py`, `src/transcription.py`
- `src/storage.py` (35 lines): Atomic JSON files with locks shared by the dashboard and voice workers. · defines `locked`, `atomic_write`, `read_json`
- `requirements.txt` (14 lines): Agent and plugins share one supported minor release.
- `package.json` (11 lines)
- `src/__init__.py` (2 lines)
- `agent.py` (165 lines): AI Vinay LiveKit worker. Run: python agent.py dev (or console/start). · defines `on_enter`, `record_item`, `write`, `on_user_turn_completed`, `request_followup`, `finish`, `entrypoint`, `on_error` · imports `src/config.py`, `src/speech.py`, `src/transcription.py`, `src/personality.py`, `src/memory.py`, `src/escalation.py`
- `src/transcription.py` (37 lines): Vocabulary hints for code-switched Hindi/English microphone input. · defines `transcription_settings` · imports `src/config.py`
- `README.md` (162 lines): AI Vinay
- `src/college_style.py` (102 lines): Local character card and bounded style retrieval from the full licensed corpus. · defines `tokens`, `build_college_style` · imports `src/config.py`
- `src/memory.py` (90 lines): Durable call transcripts; atomic writes protected across worker processes. · defines `now`, `start_new_conversation`, `save_turn`, `write`, `get_recent_history`, `read`, `get_past_conversations_summary`, `end_conversation` · imports `src/storage.py`
- `src/speech.py` (55 lines): Shared speech settings for call audio and pre-call voice previews. · defines `speech_settings`, `synthesize_preview` · imports `src/config.py`
- `src/escalation.py` (208 lines): AI Vinay — Escalation Detection & Notification · defines `check_escalation`, `notify_real_vinay`, `EscalationResult` · imports `src/storage.py`
- `web/styles.css` (7 lines)
- `src/dashboard.py` (199 lines): Local owner dashboard and room-scoped browser call tokens. · defines `local_owner_access`, `index`, `status`, `config_get`, `config_path`, `config_put`, `write`, `list_json` · imports `src/speech.py`, `src/config.py`, `src/__init__.py`, `src/storage.py`
- `data/style_sources/hinglish-college/UPSTREAM_README.md` (107 lines): Hinglish Conversations Dataset
- `data/style_sources/hinglish-college/NOTICE.md` (21 lines)
- `src/agent.py` (13 lines): Compatibility entrypoint. Prefer `python agent.py dev`. · imports `agent.py`
- `tests/dom.mjs` (111 lines): Functional UI checks without a browser process. LINKEDOM_PATH can point to worker.js. · defines `request`, `until`, `transcript`, `FakeRoom`, `$`
- `tests/browser.mjs` (77 lines) · defines `request`
- `tests/browser_bridge.py` (47 lines): Expose the real FastAPI app over stdio for browser tests without a TCP port. · defines `path`, `seed` · imports `src/__init__.py`, `src/config.py`
- `tests/test_project.py` (181 lines) · defines `asyncSetUp`, `asyncTearDown`, `test_concurrent_transcript_writes_and_summary`, `test_parallel_calls_are_isolated`, `test_invalid_path`, `test_word_boundaries`, `test_urgent_and_explicit_requests`, `test_money_sensitivity` · imports `src/__init__.py`, `src/config.py`, `src/storage.py`
- `tests/test_agent.py` (85 lines): Exercise LiveKit hooks without microphone access or paid service requests. · defines `asyncSetUp`, `asyncTearDown`, `test_caller_and_agent_turns_saved_and_finalized`, `test_urgent_turn_records_request_and_instructs_llm`, `test_followup_tool_deduplicates_and_does_not_claim_transfer`, `test_assistant_writes_remain_ordered`, `test_selected_voice_low_delay_and_error_reporting`, `AgentHooksTests` · imports `agent.py`, `src/__init__.py`, `src/storage.py`
- `tests/test_speech.py` (50 lines) · defines `asyncSetUp`, `test_preview_and_calls_share_settings_and_preview_has_correct_header`, `handler`, `test_invalid_provider_audio_is_not_cached`, `test_speech_prompt_uses_native_script_and_quiet_delivery`, `SpeechTests` · imports `src/__init__.py`, `src/personality.py`
- `tests/test_college_style.py` (45 lines) · defines `test_full_dataset_is_present_and_retrievable`, `test_strong_banter_is_available_for_matching_friend`, `test_parent_and_optout_exclude_strong_vocabulary`, `test_serious_turn_drops_banter`, `test_personality_actually_uses_college_card`, `CollegeStyleTests` · imports `src/college_style.py`, `src/personality.py`
- `tests/test_transcription.py` (33 lines) · defines `test_installed_provider_accepts_multilingual_slang_hints`, `test_prompt_understands_variants_without_inventing_missing_words`, `test_invalid_vocabulary_fails_before_connecting`, `TranscriptionTests` · imports `src/transcription.py`, `src/personality.py`
