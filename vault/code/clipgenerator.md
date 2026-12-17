---
project: "clipgenerator"
tags: ["code-map"]
files: 27
raw_tokens: 20087
---

# AI Video Lab: code map

Project card: [[clipgenerator]]. The most important files first. Reading all 27 files would cost about 20087 tokens; this page lets an AI open only the ones it needs.

- `config/settings.py` (78 lines): Central config. Loads .env once and exposes a typed Settings object. · defines `has`, `load_model_costs`, `load_preset`, `Settings`
- `app/types.py` (87 lines): Shared data shapes. Everything downstream speaks these, not provider JSON. · defines `duration`, `to_json`, `from_json`, `save`, `load`, `Scene`, `VideoPlan`, `VoiceResult`
- `requirements.txt` (16 lines): AI Video Lab — Milestone 1 dependencies.
- `app/ffmpeg_util.py` (31 lines): Thin wrappers around the ffmpeg / ffprobe binaries. · defines `run`, `probe_duration`, `FFmpegError`
- `app/generation.py` (232 lines): Orchestrator — the director. Runs the pipeline stage by stage into an · defines `new_generation_dir`, `run_generation`, `set_stage`, `timed`, `do_stt`, `GenerationRequest` · imports `app/__init__.py`, `app/creative/planner.py`, `app/providers/images.py`, `app/providers/llm.py`, `app/providers/timestamps.py`, `app/providers/video.py`
- `app/providers/replicate_util.py` (100 lines): Shared Replicate runner: paced create + self-polling + throttle-aware retry. · defines `run`, `download`, `ReplicateRunner` · imports `config/settings.py`
- `app/providers/images.py` (76 lines): ImageProvider — Replicate (FLUX by default), with a graceful stub. · defines `generate`, `ImageUsage`, `ImageProvider` · imports `app/providers/replicate_util.py`, `config/settings.py`, `app/ffmpeg_util.py`
- `app/providers/llm.py` (72 lines): LLMProvider — OpenAI wrapper for structured creative work. · defines `client`, `complete_json`, `LLMUsage`, `LLMProvider` · imports `config/settings.py`
- `app/providers/video.py` (68 lines): VideoProvider — Replicate image-to-video / text-to-video (Milestone 2). · defines `image_to_video`, `text_to_video`, `VideoUsage`, `VideoProvider` · imports `app/providers/replicate_util.py`, `config/settings.py`
- `README.md` (61 lines): AI Video Lab
- `run.py` (47 lines): AI Video Lab — CLI entrypoint. One command -> one generation. · imports `app/generation.py`
- `app/providers/voice.py` (108 lines): VoiceProvider — TTS abstraction. · defines `synthesize`, `get_voice_provider`, `VoiceProvider`, `DeepgramVoiceProvider`, `ElevenLabsVoiceProvider`, `StubVoiceProvider` · imports `app/ffmpeg_util.py`, `app/types.py`, `config/settings.py`
- `app/creative/planner.py` (77 lines): The creative engine: topic -> angle -> script -> punch-up -> scene plan. · defines `scene_count_for`, `build_plan` · imports `app/creative/__init__.py`, `app/providers/llm.py`, `app/types.py`
- `app/providers/timestamps.py` (58 lines): TimestampProvider — Deepgram STT, the canonical timing source. · defines `transcribe`, `DeepgramTimestampProvider` · imports `config/settings.py`
- `app/__init__.py` (1 lines)
- `app/creative/__init__.py` (1 lines)
- `app/web_index.html` (212 lines)
- `app/scenes.py` (138 lines): Scene assets: per scene, get a visual and turn it into a motion clip. · defines `generate_scene`, `generate_all`, `work` · imports `app/ffmpeg_util.py`, `app/providers/images.py`, `app/providers/video.py`, `app/types.py`
- `app/align.py` (130 lines): Alignment: the ORIGINAL script is the source of truth for what's DISPLAYED; · defines `align_script`, `set_scene_spans` · imports `app/types.py`
- `app/creative/prompts.py` (125 lines): Prompt assembly. Presets are DATA; these functions turn them into prompts. · defines `language_directive`, `writing_system`, `angles_user`, `select_angle_user`, `script_user`, `punchup_user`, `scene_plan_user`
- `app/web.py` (145 lines): One-screen AI Video Lab. A thin FastAPI wrapper over run_generation. · defines `presets`, `generate`, `collect`, `worker`, `status`, `read_json`, `video`, `index` · imports `app/generation.py`, `config/settings.py`
- `app/captions.py` (110 lines): Captions: aligned words -> one strong short-form ASS style. · defines `build_ass`, `word_text` · imports `app/types.py`
- `app/costs.py` (76 lines): Cost estimation + budget guard. Prices live in config/model_costs.json only. · defines `image_unit_cost`, `video_unit_cost`, `estimate_image_spend`, `estimate_run_spend`, `guard`, `summarize`, `BudgetExceeded` · imports `config/settings.py`
- `app/render.py` (44 lines): Final assembly with ffmpeg: concat scene clips, burn captions, mux voice. · defines `concat_scenes`, `finalize` · imports `app/ffmpeg_util.py`
- `app/cache.py` (20 lines): Reuse strategy. · defines `scene_assets_exist`
- `app/audio.py` (15 lines): Audio mixing. M1: the voiceover IS the audio track (muxed in render.finalize). · defines `mix`
- `app/providers/__init__.py` (1 lines)
