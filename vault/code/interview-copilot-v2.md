---
project: "interview-copilot-v2"
tags: ["code-map"]
files: 19
raw_tokens: 49689
---

# Interview Copilot for macOS: code map

Project card: [[interview-copilot-v2]]. The most important files first. Reading all 19 files would cost about 49689 tokens; this page lets an AI open only the ones it needs.

- `Sources/InterviewCopilot/main.swift` (501 lines): MARK: - Hidden overlay panel · defines `OverlayPanel`, `AppDelegate`, `sendEvent`, `becomeKey`, `enableCursorRects`, `resetCursorRects`, `invalidateCursorRects`, `zoom`
- `Package.swift` (16 lines)
- `Sources/InterviewCopilot/AIProvider.swift` (931 lines): A single turn of the interview transcript that we send to the model. · defines `TranscriptSegment`, `Speaker`, `SessionMemory`, `Event`, `Kind`, `AnswerStyle`, `CaptureKind`, `AIProvider`
- `README.md` (345 lines): Interview Copilot for macOS
- `Sources/InterviewCopilot/CopilotViewModel.swift` (730 lines) · defines `CopilotViewModel`, `makeEngines`, `make`, `toggle`, `setMic`, `rebuildProvider`, `makeProvider`, `setProvider`
- `build_app.sh` (108 lines): Build InterviewCopilot and wrap it in a proper .app bundle so macOS will
- `INSTALL.md` (57 lines): Installing Interview Copilot
- `package.sh` (22 lines): Build a universal (Apple Silicon + Intel) finder.app and zip it for
- `Sources/InterviewCopilot/ContentView.swift` (506 lines) · defines `ContentView`, `content`, `header`, `rowLabel`, `actionButton`, `contextEditor`, `line`
- `Sources/InterviewCopilot/AppSettings.swift` (356 lines): Persisted user settings (provider choice, API keys, model). Stored in · defines `AppSettings`, `ProviderKind`, `ScreenProvider`, `TranscriptionEngine`, `SettingsView`, `key`, `model`, `field`
- `Sources/InterviewCopilot/DeepgramEngine.swift` (229 lines): Streaming speech-to-text via Deepgram's realtime WebSocket API. Much more · defines `DeepgramEngine`, `start`, `openConnection`, `receive`, `scheduleReconnect`, `startKeepAlive`, `stopKeepAlive`, `handle`
- `Sources/InterviewCopilot/ScrollCapture.swift` (210 lines): Scrolling screenshot: drag out a region, then scroll it yourself while we · defines `ScreenRegion`, `RegionPicker`, `KeyableWindow`, `RegionSelectView`, `ScrollCaptureSession`, `pick`, `finish`, `draw`
- `Sources/InterviewCopilot/HotKeys.swift` (147 lines): System-wide hotkeys via Carbon's RegisterEventHotKey. Unlike NSEvent global · defines `HotKeyCenter`, `Shortcut`, `Shortcuts`, `register`, `repeatTick`, `stopRepeat`, `installHandlerIfNeeded`, `fourCharCode`
- `Sources/InterviewCopilot/AudioCapture.swift` (165 lines) · defines `AudioCapture`, `Once`, `startSystemAudio`, `stopSystemAudio`, `startMic`, `stopMic`, `convert`, `stream`
- `Sources/InterviewCopilot/AnswerView.swift` (138 lines): Renders an answer for a quick glance instead of showing raw markdown: · defines `AnswerView`, `AnswerBlock`, `view`, `inline`, `parse`, `flush`
- `Sources/InterviewCopilot/ScreenGrabber.swift` (104 lines): Captures a single still frame of the main display as PNG data, for the · defines `ScreenGrabber`, `RegionShot`, `capturePNG`, `captureRegion`, `fingerprint`, `difference`, `png`
- `Sources/InterviewCopilot/Transcriber.swift` (105 lines): A streaming speech-to-text engine. We run two instances (interviewer + you), · defines `SpeechEngine`, `Transcriber`, `start`, `append`, `stop`, `requestAuthorization`, `restartAfterFinal`
- `Sources/InterviewCopilot/ScreenOCR.swift` (56 lines): On-device text recognition (Apple Vision) for captured screens. Free and · defines `ScreenOCR`, `text`, `recognize`
- `Sources/InterviewCopilot/SessionStore.swift` (29 lines): Saves the current session's memory to · defines `SessionStore`, `load`, `save`
