---
project: "clipper-local2"
tags: ["code-map"]
files: 92
raw_tokens: 294041
---

# KlipCut: code map

Project card: [[clipper-local2]]. The most important files first. Reading all 92 files would cost about 294041 tokens; this page lets an AI open only the ones it needs.

- `frontend/src/api.js` (378 lines): Same-origin "/api" by default, which is what the dev server proxies and what · defines `friendlyMessage`, `authHeaders`, `submitJob`, `uploadJob`, `getSourcePreview`, `getClipReframe`, `getJob`, `createShare`
- `frontend/src/App.jsx` (1788 lines) · defines `stageState`, `useReveal`, `Magnetic`, `onMove`, `onLeave`, `CountUp`, `SpotlightCard`, `downloadName` · imports `frontend/src/api.js`, `frontend/src/LiveEditor.jsx`, `frontend/src/Dashboard.jsx`, `frontend/src/Pricing.jsx`, `frontend/src/AuthModal.jsx`, `frontend/src/ThemeToggle.jsx`
- `backend/app/main.py` (2359 lines): FastAPI backend for the clipping tool. · defines `serve_platform_logo`, `serve_font`, `caption_options`, `health`, `turnstile_site_key`, `list_templates`, `list_gameplay`, `on_startup`
- `frontend-premium/src/App.jsx` (720 lines) · defines `Glyph`, `authHeaders`, `readError`, `submitJob`, `getJob`, `clipUrl`, `formatDuration`, `useReveal`
- `backend/worker.py` (139 lines): The render worker.
- `backend/server.py` (39 lines): Deployment entrypoint for hosts that route `/api/*` to this service. · defines `lifespan`, `healthz`
- `frontend/index.html` (20 lines)
- `frontend/src/main.jsx` (21 lines): /s/<token> is the only public path, so it is resolved here rather than by · imports `frontend/src/App.jsx`, `frontend/src/Toast.jsx`, `frontend/src/SharePage.jsx`, `frontend/src/styles.css`, `frontend/src/polish.css`, `frontend/src/wizard.css`
- `frontend-premium/index.html` (17 lines)
- `frontend-premium/src/main.jsx` (11 lines) · imports `frontend-premium/src/App.jsx`, `frontend-premium/src/styles.css`
- `frontend/src/LiveEditor.jsx` (1945 lines) · defines `groupWords`, `strokeShadow`, `previewWordStyle`, `contentHeightFrac`, `fmt`, `wordsForRange`, `planTightSegments`, `buildTimelineMap` · imports `frontend/src/api.js`, `frontend/src/CaptionToolbar.jsx`, `frontend/src/useEditHistory.js`, `frontend/src/EditorPresets.jsx`, `frontend/src/TimelineTracks.jsx`, `frontend/src/CaptionPresets.jsx`
- `frontend/src/styles.css` (5399 lines)
- `deploy/aws/docker-compose.yml` (85 lines): KlipCut on a single EC2 box: Postgres + API + N workers, one command.
- `backend/requirements.txt` (53 lines)
- `frontend/package.json` (22 lines)
- `frontend-premium/package.json` (20 lines)
- `backend/app/pipeline/render.py` (1068 lines): Cuts a clip from the source video, reframes it to 9:16 without cropping · defines `probe_dimensions`, `caption_margin_from_position`, `caption_margin_v`, `content_height`, `blur_filter`, `fit_filter`, `podcast_filter`, `podcast_caption_margin_v`
- `backend/app/pipeline/subtitles.py` (1053 lines): Builds short-form captions as an ASS subtitle file with word-by-word highlighting. · defines `animation_tags`, `emoji_font`, `devanagari_font`, `font_entry`, `resolve_font`, `emoji_spans`, `flush_emoji`, `emoji_tail`
- `backend/app/pipeline/analyzer.py` (898 lines): Picks the best clip-worthy moments. · defines `model_for`, `tiers`, `pick_clips`, `resolve_clip_times`
- `frontend/src/Toast.jsx` (64 lines): Toasts, because failures used to render as a red block next to whatever · defines `useToast`, `Toast`, `ToastProvider`
- `frontend/src/StudioWizard.jsx` (535 lines): The studio, as three deliberate steps. · defines `LockIcon`, `ToggleChip`, `StepRail`, `Row`, `ChoiceButtons`, `StudioWizard`, `next` · imports `frontend/src/CaptionPresets.jsx`
- `frontend-premium/src/styles.css` (1346 lines)
- `frontend/src/polish.css` (672 lines): =========================================================================
- `frontend/src/wizard.css` (687 lines): =========================================================================
- `frontend/src/CaptionPresets.jsx` (166 lines): The caption preset picker. · defines `wordStyle`, `PresetCard`, `useCaptionPresets`, `CaptionPresetPicker` · imports `frontend/src/api.js`
- `backend/app/pipeline/reframe.py` (727 lines): Face-aware reframing for podcast footage. · defines `detect_faces`, `build_tracks`, `smooth`, `co_occurrence`, `primary_timeline`, `portrait_window`, `stacked_windows`, `stabilize_layouts`
- `frontend/src/EditorPresets.jsx` (100 lines): Platform handle presets, caption animations, speed and background. · defines `platformOverlay`, `logoSrc`
- `backend/app/pipeline/downloader.py` (654 lines): Fetches source media with yt-dlp. · defines `cookie_source`, `refresh_cookies_from_browser`, `watchdog`, `estimate_video_bytes`, `inspect_url`, `download_audio`, `download_video`, `extract_audio`
- `frontend/src/Pricing.jsx` (338 lines) · defines `ModalPlanCard`, `Pricing`, `choose`, `showPlan` · imports `frontend/src/api.js`
- `frontend/src/ThemeToggle.jsx` (59 lines): Theme lives on <html data-theme>, not in React state alone, so the editor · defines `initial`, `useTheme`, `ThemeToggle`
- `README.md` (93 lines): KlipCut
- `frontend/src/CaptionToolbar.jsx` (302 lines): Only the "keep the style's font" entry is fixed. Everything else is whatever · defines `installFontFaces`, `useFonts`, `useTitleStyles`, `titleLookCss`, `useOutsideClose`, `FontPicker`, `SizePicker`, `LanguagePicker` · imports `frontend/src/api.js`
- `frontend/src/Dashboard.jsx` (237 lines) · defines `when`, `sourceLabel`, `expiresIn`, `Dashboard`, `buy` · imports `frontend/src/api.js`
- `backend/app/editing.py` (402 lines): Re-cutting an already-rendered clip to new in/out points. · defines `words_in_range`, `ensure_source`, `words_from_lines`, `tightened_duration`, `rerender_clip`
- `backend/app/pipeline/caption_presets.py` (391 lines): The caption preset registry -- one definition per look, used by both sides. · defines `get`, `ass_to_css`, `css_to_ass`, `web_presets`
- `backend/app/billing.py` (469 lines): Plans, credit pricing, and metering. · defines `retention_hours_for`, `is_admin`, `entitlements_for`, `limits_for`, `allows`, `credits_for_clips`, `credits_for_job`, `cost_breakdown`
- `backend/app/models.py` (420 lines): Persistent schema: users, jobs, clips. · defines `to_dict`, `User`, `Job`, `CreditLedger`, `PolarWebhookEvent`, `PolarOrderGrant`, `PolarSubscription`, `DodoWebhookEvent`
- `frontend/src/TimelineTracks.jsx` (145 lines): Layered timeline: one row per kind of thing in the clip. · defines `fmt`, `TimelineTracks`, `move`, `pct`, `up` · imports `frontend/src/EditorPresets.jsx`
- `frontend/src/useTurnstile.js` (120 lines): Cloudflare Turnstile as a VISIBLE checkbox the caller places with <Turnstile/>. · defines `useTurnstile`, `tryMount` · imports `frontend/src/api.js`
- `frontend/src/WelcomeUpgrade.jsx` (133 lines) · defines `PaymentProcessing`, `WelcomeUpgrade`
- `frontend/src/useEditHistory.js` (128 lines): Undo/redo over the whole edit recipe. · defines `useEditHistory`, `onKey`, `bump`
- `frontend/src/SharePage.jsx` (118 lines): The public page for one clip. · defines `shareToken`, `SharePage` · imports `frontend/src/api.js`, `frontend/src/ThemeToggle.jsx`
- `frontend/src/UpgradeModal.jsx` (67 lines): The upgrade prompt. · defines `UpgradeModal`
- `frontend/src/usePlan.js` (60 lines): What this visitor can reach, in one object. · defines `usePlan`, `can` · imports `frontend/src/api.js`
- `frontend/src/AuthModal.jsx` (86 lines): Sign in / sign up. Kept to email + password -- anything more is friction · defines `AuthModal`, `submit` · imports `frontend/src/api.js`
- `backend/app/dodo_payments.py` (356 lines): Dodo Payments checkout creation and signed, idempotent webhook fulfillment. · defines `create_subscription_checkout`, `create_topup_checkout`, `validate_webhook`, `delivery_id`, `handle_event`, `DodoConfigurationError`
- `frontend/src/ClipEditor.jsx` (386 lines) · defines `fmt`, `ClipEditor`, `timeAt`, `onMove`, `onUp`, `save`, `seekTo`, `pct` · imports `frontend/src/api.js`
- `backend/app/queue.py` (290 lines): The job queue: what is waiting, who is running it, and what to do when a · defines `worker_name`, `enqueue`, `claim`, `complete`, `fail`, `retry`, `release_stale`, `abandoned_job_ids`
- `backend/app/pipeline/platform_logos.py` (248 lines): Platform logos as PNG assets, generated once from vector paths. · defines `brand_logo`, `logo_path`, `compose_handle`, `expand_handle`
- `backend/app/storage.py` (268 lines): Where rendered media lives, and how it reaches a browser. · defines `path`, `put`, `download`, `exists`, `size`, `url`, `delete_prefix`, `job_key`
- `backend/app/pipeline/overlays.py` (204 lines): Burning text and image overlays into a clip -- handles, logos, callouts. · defines `text_filter`, `build`
- `deploy/aws/README.md` (169 lines): Deploying KlipCut on AWS ($200-credit friendly)
- `backend/app/pipeline/energy.py` (209 lines): Prosody signal: how something is SAID, not just what is said. · defines `analyze`, `summarize`
- `backend/app/jobs.py` (197 lines): Job persistence. · defines `create_job`, `update_job`, `get_job`, `retention_deadline`, `expire_due_jobs`, `extend_user_retention`, `list_jobs`, `get_job_transcript`
- `backend/app/workspace.py` (172 lines): Disk hygiene for job working directories. · defines `free_bytes`, `human`, `ensure_space`, `clear_intermediates`, `purge_old_jobs`
- `backend/app/pipeline/pacing.py` (156 lines): Tightening dead air out of a clip. · defines `max_pause_for_frame`, `plan_segments`, `remap_time`, `remap_words`, `removed_seconds`, `tighten`
- `backend/app/pipeline/caption_emoji.py` (147 lines): Chooses emoji for caption cues, using the model to judge relevance. · defines `plan`
- `backend/DEPLOY.md` (141 lines): Deploying KlipCut
- `backend/seed_demo.py` (116 lines): Seeds a fake finished job so the editor can be exercised without API keys. · defines `build_transcript`, `make_video`
- `backend/DOWNLOADS.md` (109 lines): Fetching source video
