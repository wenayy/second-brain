---
project: "mynotch"
tags: ["code-map"]
files: 41
raw_tokens: 141825
---

# mynotch: code map

Project card: [[mynotch]]. The most important files first. Reading all 41 files would cost about 141825 tokens; this page lets an AI open only the ones it needs.

- `Package.swift` (24 lines)
- `Sources/MyNotch/App/main.swift` (8 lines)
- `Sources/MyNotch/Tools/ShelfClipboardViews.swift` (623 lines): MARK: - Shelf · defines `ShelfView`, `ShelfTile`, `Paster`, `ClipboardView`, `Filter`, `ClipTile`, `ClipRow`, `Color`
- `Sources/MyNotch/Services/PhoneDrop.swift` (533 lines): Drop from iPhone: a tiny HTTP server on the local network. The phone scans a QR code, opens · defines `PhoneDrop`, `Outgoing`, `Client`, `PhonePage`, `start`, `listen`, `stop`, `localHostName`
- `README.md` (132 lines)
- `Sources/MyNotch/Settings/SettingsViews.swift` (511 lines) · defines `SettingsRootView`, `Section`, `GeneralSettings`, `AppearanceSettings`, `ToolsSettings`, `LiveSettings`, `AISettings`, `AppsSettings`
- `Sources/MyNotch/Views/NotchViews.swift` (583 lines) · defines `NotchRootView`, `NotchBody`, `NotchBackground`, `ClosedNotchView`, `LeftWing`, `RightWing`, `TickerView`, `PeekView`
- `Sources/MyNotch/Tools/AIUsageView.swift` (519 lines) · defines `AIUsageView`, `Page`, `ProviderHeader`, `WindowRing`, `StatLine`, `ClaudeCard`, `CodexCard`, `SessionsList`
- `Sources/MyNotch/Tools/ProductivityViews.swift` (511 lines): MARK: - Calendar · defines `CalendarView`, `EventRow`, `TimersView`, `StatsView`, `Page`, `NotesView`, `Field`, `NoteRow`
- `Sources/MyNotch/Tools/ExtraViews.swift` (461 lines): MARK: - Weather · defines `WeatherView`, `LinksView`, `InlineSearch`, `InlineResults`, `WebResults`, `Coordinator`, `UnitsView`, `Category`
- `Sources/MyNotch/Services/Converter.swift` (448 lines): File converter: images ⇄ JPG/PNG/HEIC/TIFF, images → PDF, PDF → images, merge PDFs. · defines `ConvertFormat`, `ConvertDestination`, `ConvertResult`, `ConverterStore`, `Job`, `isDocument`, `add`, `remove`
- `Sources/MyNotch/Settings/AppSettings.swift` (382 lines): MARK: - Tools · defines `ToolKind`, `Pin`, `Kind`, `KeyCombo`, `OpenTrigger`, `DisplayChoice`, `PanelSize`, `NotchTheme`
- `Sources/MyNotch/Services/ClaudeService.swift` (374 lines) · defines `ClaudeLimits`, `Share`, `ClaudeService`, `FetchError`, `start`, `refreshNow`, `fetchLimitsIfDue`, `readCredentials`
- `Sources/MyNotch/Services/TranscriptScanner.swift` (427 lines): Fast, incremental readers for the JSONL transcripts Claude Code and Codex write to disk. · defines `ByteLine`, `LocalDay`, `FileCursor`, `ClaudeTranscriptIndex`, `Entry`, `CodexTranscriptIndex`, `LatestLimits`, `State`
- `Sources/MyNotch/Services/ShelfClipboard.swift` (382 lines): MARK: - Shelf · defines `ShelfItem`, `ShelfStore`, `ClipItem`, `Kind`, `ClipboardService`, `save`, `add`, `remove`
- `Sources/MyNotch/Tools/AppsView.swift` (390 lines) · defines `AppsView`, `PinIcon`, `RunningAppIcon`, `AddPinButton`, `MenuHandler`, `MenuBarExtraIcon`, `loadExtras`, `refreshRunning`
- `Sources/MyNotch/App/AppDelegate.swift` (350 lines) · defines `AppDelegate`, `URLRouter`, `StatusItemController`, `HotKeyCenter`, `LaunchAtLogin`, `applicationDidFinishLaunching`, `installMainMenu`, `openSettingsFromMenu`
- `Sources/MyNotch/Tools/HomeMedia.swift` (367 lines): MARK: - Home · defines `HomeView`, `AIMiniCard`, `AIUsageCenter`, `DockRow`, `MiniPlayer`, `Artwork`, `Controls`, `PressStyle`
- `Sources/MyNotch/Services/MiscServices.swift` (361 lines): MARK: - Notes · defines `Note`, `NotesStore`, `WeatherNow`, `WeatherHour`, `WeatherDay`, `WeatherService`, `CameraService`, `CurrencyRates`
- `Sources/MyNotch/Services/NowPlayingService.swift` (328 lines): One app with a media session (Safari tab, Chrome video, Spotify…). · defines `MediaPlayer`, `NowPlayingService`, `position`, `start`, `stop`, `consume`, `handle`, `handleClients`
- `Sources/MyNotch/Services/SystemStats.swift` (316 lines) · defines `SystemStats`, `ScreenTime`, `Day`, `watchResources`, `alert`, `start`, `attach`, `detach`
- `Bridge/MediaBridge.m` (302 lines): MediaBridge — streams "Now Playing" state from the private MediaRemote framework.
- `Sources/MyNotch/Services/CodexService.swift` (311 lines) · defines `CodexLimits`, `CodexService`, `AIUsageCenter`, `Activity`, `start`, `refreshNow`, `fetchIfDue`, `applyFallback`
- `Sources/MyNotch/Views/Components.swift` (345 lines) · defines `Theme`, `NotchShape`, `Card`, `Ring`, `UsageRing`, `LinearMeter`, `IconButton`, `PillButton`
- `Sources/MyNotch/Util/Utilities.swift` (327 lines): MARK: - Paths · defines `Paths`, `Store`, `Debouncer`, `Shell`, `Fmt`, `DateParse`, `Color`, `NSImage`
- `Sources/MyNotch/Services/AgentApprovals.swift` (264 lines): "Ask me in the notch": Claude Code's PermissionRequest hook posts each permission prompt to · defines `AgentApprovals`, `Request`, `Decision`, `HookClient`, `readSettings`, `writeSettings`, `strip`, `hookInstalled`
- `Sources/MyNotch/Services/HUDService.swift` (278 lines): Volume & brightness levels shown in the notch. · defines `HUDService`, `Kind`, `Event`, `apply`, `teardown`, `show`, `defaultOutputDevice`, `setVolume`
- `Sources/MyNotch/Notch/NotchViewModel.swift` (318 lines): What the closed notch shows in its "wings". · defines `LiveActivity`, `NotchViewModel`, `State`, `rect`, `handle`, `updateHover`, `updateMouseCapture`, `scheduleOpen`
- `Sources/MyNotch/Tools/ConvertView.swift` (208 lines) · defines `ConvertView`, `InputTile`, `resultView`
- `Sources/MyNotch/Services/CalendarTimers.swift` (290 lines): MARK: - Calendar · defines `AgendaEvent`, `CalendarService`, `Countdown`, `TimerEngine`, `PomodoroPhase`, `start`, `requestAccess`, `reload`
- `Sources/MyNotch/Notch/NotchCore.swift` (227 lines): MARK: - Geometry · defines `NotchGeometry`, `NotchPanel`, `Peek`, `Style`, `PeekCenter`, `MouseKind`, `MouseMonitor`, `FullscreenWatcher`
- `Sources/MyNotch/Notch/NotchManager.swift` (188 lines): One borderless panel per display, hosting the SwiftUI notch. · defines `NotchWindowController`, `NotchManager`, `frame`, `update`, `teardown`, `start`, `targetScreens`, `rebuild`
- `Sources/MyNotch/Services/PerAppMedia.swift` (141 lines): Controls one specific app's playback. · defines `PerAppMedia`, `Action`, `Outcome`, `Browser`, `canControl`, `perform`, `run`, `osa`
- `Sources/MyNotch/Services/AmbientEngine.swift` (188 lines): Procedurally generated ambient soundscapes — nothing to download and nothing ever loops. · defines `AmbientSound`, `Voice`, `AmbientEngine`, `sample`, `setVolume`, `toggle`, `stopAll`, `startEngine`
- `Sources/MyNotch/Views/PreviewOverlay.swift` (156 lines): Large in-notch preview (the notch grows taller while it's showing). · defines `PreviewItem`, `Kind`, `PreviewCenter`, `PreviewOverlay`, `PreviewContent`, `show`, `close`, `step`
- `scripts/make_icon.swift` (94 lines): Renders the MyNotch app icon → <outdir>/AppIcon.icns · defines `render`, `ring`
- `scripts/build.sh` (88 lines): Builds MyNotch.app (no Xcode needed — Command Line Tools are enough).
- `Sources/MyNotch/Services/MenuBarExtras.swift` (86 lines): Menu bar extras (the status icons on the right of the menu bar) of every running app. · defines `MenuBarExtra`, `MenuBarExtras`, `requestAccess`, `load`, `open`, `string`, `frame`
- `Sources/MyNotch/Services/UsageModels.swift` (112 lines): One rate-limit window (e.g. Claude's 5-hour session or a weekly cap). · defines `UsageWindow`, `DayUsage`, `TokenBreakdown`, `LocalStats`, `AgentStatus`, `AgentSession`, `Source`, `label`
- `Sources/MyNotch/Services/KeepAwake.swift` (38 lines): Keep Mac Awake: holds a display-sleep assertion (which also keeps the system awake) until · defines `KeepAwake`, `turnOn`, `turnOff`
- `scripts/package.sh` (14 lines): Builds MyNotch.app and packs it into build/MyNotch.dmg (drag-to-Applications layout).
