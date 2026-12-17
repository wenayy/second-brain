---
project: "interview-copilot"
tags: ["code-map"]
files: 16
raw_tokens: 26791
---

# Interview Copilot for macOS: code map

Project card: [[interview-copilot]]. The most important files first. Reading all 16 files would cost about 26791 tokens; this page lets an AI open only the ones it needs.

- `Sources/InterviewCopilot/main.swift` (253 lines): MARK: - Hidden overlay panel · defines `OverlayPanel`, `AppDelegate`, `applicationDidFinishLaunching`, `applicationShouldTerminateAfterLastWindowClosed`, `setupMainMenu`, `setupMenuBar`, `add`, `startListening`
- `Package.swift` (16 lines)
- `README.md` (269 lines): Interview Copilot for macOS
- `make_icon.swift` (73 lines): Turn a raw square art PNG (possibly on a dark background) into a proper macOS
- `build_app.sh` (73 lines): Build InterviewCopilot and wrap it in a proper .app bundle so macOS will
- `INSTALL.md` (77 lines): Install — Interview Copilot (macOS)
- `package.sh` (19 lines): Build the app and produce a distributable zip for a GitHub Release.
- `Sources/InterviewCopilot/AIProvider.swift` (479 lines): A single turn of the interview transcript that we send to the model. · defines `TranscriptSegment`, `Speaker`, `AnswerStyle`, `AIProvider`, `AnthropicProvider`, `OpenAIProvider`, `GeminiProvider`, `EchoProvider`
- `Sources/InterviewCopilot/CopilotViewModel.swift` (406 lines) · defines `CopilotViewModel`, `makeEngines`, `make`, `toggle`, `setMic`, `rebuildProvider`, `start`, `isScreenPermissionError`
- `Sources/InterviewCopilot/ContentView.swift` (273 lines) · defines `ContentView`, `contextEditor`, `line`
- `Sources/InterviewCopilot/AppSettings.swift` (233 lines): Persisted user settings (provider choice, API keys, model). Stored in · defines `AppSettings`, `ProviderKind`, `TranscriptionEngine`, `SettingsView`, `field`
- `Sources/InterviewCopilot/AudioCapture.swift` (165 lines) · defines `AudioCapture`, `Once`, `startSystemAudio`, `stopSystemAudio`, `startMic`, `stopMic`, `convert`, `stream`
- `Sources/InterviewCopilot/DeepgramEngine.swift` (140 lines): Streaming speech-to-text via Deepgram's realtime WebSocket API. Much more · defines `DeepgramEngine`, `start`, `receive`, `handle`, `append`, `stop`
- `Sources/InterviewCopilot/Transcriber.swift` (105 lines): A streaming speech-to-text engine. We run two instances (interviewer + you), · defines `SpeechEngine`, `Transcriber`, `start`, `append`, `stop`, `requestAuthorization`, `restartAfterFinal`
- `Sources/InterviewCopilot/HotKeys.swift` (77 lines): System-wide hotkeys via Carbon's RegisterEventHotKey. Unlike NSEvent global · defines `HotKeyCenter`, `Shortcut`, `Shortcuts`, `register`, `installHandlerIfNeeded`, `fourCharCode`
- `Sources/InterviewCopilot/ScreenGrabber.swift` (45 lines): Captures a single still frame of the main display as PNG data, for the · defines `ScreenGrabber`, `capturePNG`, `png`
