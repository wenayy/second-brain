---
project: "klip-cut"
tags: ["code-map"]
files: 116
raw_tokens: 402990
---

# KlipCut: code map

Project card: [[klip-cut]]. The most important files first. Reading all 116 files would cost about 402990 tokens; this page lets an AI open only the ones it needs.

- `frontend/src/api.js` (393 lines): Same-origin "/api" by default, which is what the dev server proxies and what · defines `friendlyMessage`, `authHeaders`, `submitJob`, `uploadJob`, `getSourcePreview`, `getClipReframe`, `getJob`, `createShare`
- `frontend/src/App.jsx` (1968 lines) · defines `identifyUser`, `stageState`, `useReveal`, `Magnetic`, `onMove`, `onLeave`, `CountUp`, `SpotlightCard` · imports `frontend/src/api.js`, `frontend/src/HighlightResult.jsx`, `frontend/src/LiveEditor.jsx`, `frontend/src/Dashboard.jsx`, `frontend/src/Pricing.jsx`, `frontend/src/AuthModal.jsx`
- `backend/app/main.py` (2924 lines): FastAPI backend for the clipping tool. · defines `serve_platform_logo`, `serve_font`, `caption_options`, `health`, `turnstile_site_key`, `list_templates`, `list_gameplay`, `on_startup`
- `backend/app/pipeline/content.py` (1217 lines): Works out WHAT a clip is, and therefore how it should be framed. · defines `probe_duration`, `audio_energy`, `audio_events`, `highlight_curve`, `highlight_moments`, `speech_coverage`, `guess_genre`, `scene_cuts`
- `backend/worker.py` (139 lines): The render worker.
- `backend/server.py` (39 lines): Deployment entrypoint for hosts that route `/api/*` to this service. · defines `lifespan`, `healthz`
- `frontend/src/posthog.js` (30 lines)
- `frontend/index.html` (21 lines)
- `frontend/src/main.jsx` (22 lines): /s/<token> is the only public path, so it is resolved here rather than by · imports `frontend/src/App.jsx`, `frontend/src/Toast.jsx`, `frontend/src/SharePage.jsx`, `frontend/src/posthog.js`, `frontend/src/styles.css`, `frontend/src/polish.css`
- `frontend/src/LiveEditor.jsx` (2389 lines) · defines `groupWords`, `strokeShadow`, `previewWordStyle`, `keyToken`, `keywordHits`, `keywordRuns`, `keywordColour`, `keywordStyle` · imports `frontend/src/api.js`, `frontend/src/CaptionToolbar.jsx`, `frontend/src/useEditHistory.js`, `frontend/src/EditorPresets.jsx`, `frontend/src/TimelineTracks.jsx`, `frontend/src/CaptionPresets.jsx`
- `frontend/src/styles.css` (5616 lines)
- `frontend/src/StudioWizard.jsx` (669 lines): The studio, as three deliberate steps. · defines `LockIcon`, `ToggleChip`, `StepRail`, `Row`, `ChoiceButtons`, `StudioWizard`, `chooseOutput`, `next` · imports `frontend/src/CaptionPresets.jsx`
- `deploy/aws/docker-compose.yml` (85 lines): KlipCut on a single EC2 box: Postgres + API + N workers, one command.
- `backend/requirements.txt` (53 lines)
- `frontend/package.json` (23 lines)
- `backend/app/pipeline/analyzer.py` (1221 lines): Picks the best clip-worthy moments. · defines `model_for`, `tiers`, `genre_profile`, `best_replacement`, `highlight_candidates`, `pick_clips`, `resolve_clip_times`, `ModelAuthError`
- `backend/app/pipeline/highlight.py` (962 lines): Highlight video: the best parts of a long video, cut into one. · defines `target_seconds`, `select_segments`, `length`, `fits`, `meme_slots`, `timeline`, `total_duration`, `context_tags`
- `backend/app/pipeline/reframe.py` (2011 lines): Face-aware reframing for podcast footage. · defines `probe_dimensions`, `media_duration`, `analysis_clip`, `analysis_source`, `detect_faces`, `build_tracks`, `smooth`, `co_occurrence`
- `backend/app/pipeline/render.py` (1450 lines): Cuts a clip from the source video, reframes it to 9:16 without cropping · defines `probe_dimensions`, `has_audio`, `caption_margin_from_position`, `caption_margin_v`, `content_height`, `blur_filter`, `fit_filter`, `podcast_filter`
- `backend/app/pipeline/subtitles.py` (1622 lines): Builds short-form captions as an ASS subtitle file with word-by-word highlighting. · defines `animation_tags`, `emoji_font`, `devanagari_font`, `font_entry`, `resolve_font`, `text_width`, `emoji_spans`, `flush_emoji`
- `frontend/src/Toast.jsx` (64 lines): Toasts, because failures used to render as a red block next to whatever · defines `useToast`, `Toast`, `ToastProvider`
- `frontend/src/CaptionToolbar.jsx` (302 lines): Only the "keep the style's font" entry is fixed. Everything else is whatever · defines `installFontFaces`, `useFonts`, `useTitleStyles`, `titleLookCss`, `useOutsideClose`, `FontPicker`, `SizePicker`, `LanguagePicker` · imports `frontend/src/api.js`
- `frontend/src/polish.css` (672 lines): =========================================================================
- `frontend/src/wizard.css` (773 lines): =========================================================================
- `README.md` (251 lines): KlipCut
- `frontend/src/CaptionPresets.jsx` (230 lines): The caption preset picker. · defines `wordStyle`, `PresetCard`, `useCaptionPresets`, `CaptionPresetPicker` · imports `frontend/src/api.js`, `frontend/src/CaptionToolbar.jsx`
- `backend/app/pipeline/caption_presets.py` (602 lines): The caption preset registry -- one definition per look, used by both sides. · defines `keyword_palette`, `get`, `ass_to_css`, `css_to_ass`, `web_presets`
- `backend/app/pipeline/hinglish.py` (556 lines): Hinglish (Hindi-English code-mixed) transcript repair. · defines `keyterms`, `add`, `has_devanagari`, `retime`, `clean`, `is_hinglish`, `romanize_word`, `romanize_text`
- `backend/app/pipeline/downloader.py` (695 lines): Fetches source media with yt-dlp. · defines `cookie_source`, `refresh_cookies_from_browser`, `watchdog`, `estimate_video_bytes`, `inspect_url`, `download_audio`, `download_video`, `extract_audio`
- `frontend/src/Pricing.jsx` (354 lines) · defines `ModalPlanCard`, `Pricing`, `choose`, `showPlan` · imports `frontend/src/api.js`, `frontend/src/posthog.js`
- `frontend/src/EditorPresets.jsx` (100 lines): Platform handle presets, caption animations, speed and background. · defines `platformOverlay`, `logoSrc`
- `frontend/src/ThemeToggle.jsx` (59 lines): Theme lives on <html data-theme>, not in React state alone, so the editor · defines `initial`, `useTheme`, `ThemeToggle`
- `backend/app/editing.py` (485 lines): Re-cutting an already-rendered clip to new in/out points. · defines `words_in_range`, `ensure_source`, `words_from_lines`, `tightened_duration`, `rerender_clip`
- `frontend/src/Dashboard.jsx` (258 lines) · defines `when`, `sourceLabel`, `expiresIn`, `minutes`, `Dashboard`, `buy` · imports `frontend/src/api.js`, `frontend/src/posthog.js`
- `backend/app/billing.py` (526 lines): Plans, credit pricing, and metering. · defines `retention_hours_for`, `is_admin`, `entitlements_for`, `limits_for`, `allows`, `credits_for_clips`, `credits_for_job`, `credits_for_highlight`
- `backend/app/models.py` (420 lines): Persistent schema: users, jobs, clips. · defines `to_dict`, `User`, `Job`, `CreditLedger`, `PolarWebhookEvent`, `PolarOrderGrant`, `PolarSubscription`, `DodoWebhookEvent`
- `frontend/src/TimelineTracks.jsx` (145 lines): Layered timeline: one row per kind of thing in the clip. · defines `fmt`, `TimelineTracks`, `move`, `pct`, `up` · imports `frontend/src/EditorPresets.jsx`
- `backend/app/dodo_payments.py` (404 lines): Dodo Payments checkout creation and signed, idempotent webhook fulfillment. · defines `create_subscription_checkout`, `create_topup_checkout`, `validate_webhook`, `delivery_id`, `handle_event`, `DodoConfigurationError`
- `frontend/src/useTurnstile.js` (120 lines): Cloudflare Turnstile as a VISIBLE checkbox the caller places with <Turnstile/>. · defines `useTurnstile`, `tryMount` · imports `frontend/src/api.js`
- `frontend/src/WelcomeUpgrade.jsx` (133 lines) · defines `PaymentProcessing`, `WelcomeUpgrade`
- `frontend/src/useEditHistory.js` (128 lines): Undo/redo over the whole edit recipe. · defines `useEditHistory`, `onKey`, `bump`
- `frontend/src/SharePage.jsx` (118 lines): The public page for one clip. · defines `shareToken`, `SharePage` · imports `frontend/src/api.js`, `frontend/src/ThemeToggle.jsx`
- `frontend/src/HighlightResult.jsx` (102 lines): The result of a highlight-video job: ONE video, so one player -- with the · defines `fmt`, `youtubeChapters`, `HighlightResult`, `seek`, `copyChapters` · imports `frontend/src/api.js`
- `frontend/src/UpgradeModal.jsx` (67 lines): The upgrade prompt. · defines `UpgradeModal`
- `frontend/src/usePlan.js` (67 lines): What this visitor can reach, in one object. · defines `usePlan`, `can` · imports `frontend/src/api.js`
- `frontend/src/AuthModal.jsx` (90 lines): Sign in / sign up. Kept to email + password -- anything more is friction · defines `AuthModal`, `submit` · imports `frontend/src/api.js`, `frontend/src/posthog.js`
- `frontend/src/ClipEditor.jsx` (386 lines) · defines `fmt`, `ClipEditor`, `timeAt`, `onMove`, `onUp`, `save`, `seekTo`, `pct` · imports `frontend/src/api.js`
- `backend/app/queue.py` (290 lines): The job queue: what is waiting, who is running it, and what to do when a · defines `worker_name`, `enqueue`, `claim`, `complete`, `fail`, `retry`, `release_stale`, `abandoned_job_ids`
- `backend/app/pipeline/platform_logos.py` (248 lines): Platform logos as PNG assets, generated once from vector paths. · defines `brand_logo`, `logo_path`, `compose_handle`, `expand_handle`
- `backend/app/pipeline/caption_emoji.py` (251 lines): Chooses emoji for caption cues, using the model to judge relevance. · defines `plan`
- `backend/app/storage.py` (268 lines): Where rendered media lives, and how it reaches a browser. · defines `path`, `put`, `download`, `exists`, `size`, `url`, `delete_prefix`, `job_key`
- `backend/app/pipeline/energy.py` (273 lines): Prosody signal: how something is SAID, not just what is said. · defines `window_rms`, `analyze`, `summarize`
- `backend/app/pipeline/emoji_overlay.py` (247 lines): Color emoji, composited as PNG stickers instead of font glyphs. · defines `asset_path`, `plan_overlays`
- `backend/app/pipeline/pacing.py` (211 lines): Tightening dead air out of a clip. · defines `max_pause_for_frame`, `ring_out`, `plan_segments`, `remap_time`, `remap_words`, `removed_seconds`, `tighten`
- `backend/app/pipeline/overlays.py` (204 lines): Burning text and image overlays into a clip -- handles, logos, callouts. · defines `text_filter`, `build`
- `deploy/aws/README.md` (169 lines): Deploying KlipCut on AWS ($200-credit friendly)
- `backend/app/jobs.py` (200 lines): Job persistence. · defines `create_job`, `update_job`, `get_job`, `retention_deadline`, `expire_due_jobs`, `extend_user_retention`, `list_jobs`, `get_job_transcript`
- `backend/tools/make_music.py` (217 lines): Generate the three original music beds shipped with KlipCut. · defines `adsr`, `voice`, `lowpass`, `place`, `kick`, `snare`, `hat`, `write`
- `backend/app/workspace.py` (173 lines): Disk hygiene for job working directories. · defines `free_bytes`, `human`, `ensure_space`, `clear_intermediates`, `purge_old_jobs`
- `backend/app/pipeline/transcriber.py` (150 lines): Transcribes audio with Deepgram, preserving word-level timestamps. · defines `transcribe`, `get_utterances`, `build_numbered_transcript`
