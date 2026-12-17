---
project: "mytoolbox"
tags: ["code-map"]
files: 47
raw_tokens: 260642
---

# MyToolbox: code map

Project card: [[mytoolbox]]. The most important files first. Reading all 47 files would cost about 260642 tokens; this page lets an AI open only the ones it needs.

- `Package.swift` (33 lines)
- `Tests/e2e/main.swift` (914 lines): End-to-end: runs every file tool's *real* processing code (pulled out of its view, exactly what the · defines `check`, `spin`, `wait`, `sh`, `url`, `makeVideo`, `draw`, `text`
- `Tests/harness/main.swift` (657 lines): Logic + integration checks. Build and run: · defines `check`, `spin`, `wait`, `makeImage`, `pixel`, `textPDF`
- `Sources/MyToolbox/Tools/DeveloperTools.swift` (1104 lines) · defines `ToolRegistry`, `JSONIndent`, `JSONTool`, `JSONFormatterView`, `Base64View`, `HashView`, `UUIDInfo`, `UUIDView`
- `Sources/MyToolbox/Tools/DocTools.swift` (818 lines) · defines `ToolRegistry`, `CombineToolView`, `MergePDFView`, `ImagesToPDFView`, `SplitPDFView`, `CompressPDFView`, `AddPasswordView`, `RemovePasswordView`
- `Sources/MyToolbox/Tools/ImageTools.swift` (939 lines) · defines `ToolRegistry`, `ObscureStyle`, `ImageJobs`, `ResizeMode`, `FitMode`, `Backdrop`, `Gradient`, `BeautifyBackground`
- `Sources/MyToolbox/Tools/MacSystemTools.swift` (820 lines): MARK: - Clean Keyboard · defines `KeyboardLock`, `KeyableWindow`, `KeyboardLockOverlay`, `CleanKeyboardView`, `PixelTest`, `DeadPixelView`, `LaunchItem`, `Scope`
- `Sources/MyToolbox/Tools/MacTools.swift` (982 lines) · defines `ToolRegistry`, `MacKit`, `AppInfo`, `AccessibilityAccess`, `AccessibilityBanner`, `StatTile`, `SpeedResult`, `SpeedTestView`
- `Sources/MyToolbox/Tools/PDFEditors.swift` (1090 lines): MARK: - Page grid: Organize, Delete Pages, Extract Pages · defines `PageGridModel`, `Mode`, `PageItem`, `PageGridView`, `PDFDropPlaceholder`, `SavedFileBar`, `ScanFilter`, `ScanKit`
- `Sources/MyToolbox/Tools/VideoEditTools.swift` (1188 lines) · defines `ToolRegistry`, `VideoEditArgs`, `Fit`, `SubtitleStyle`, `Size`, `Position`, `Look`, `Clip`
- `Sources/MyToolbox/Tools/SpeechTools.swift` (862 lines) · defines `ToolRegistry`, `DocText`, `VNImageRequestHandler`, `OCR`, `ExtractTextModel`, `Item`, `ExtractTextView`, `CaptureTextModel`
- `Sources/MyToolbox/Tools/PDFEditor.swift` (886 lines) · defines `ToolRegistry`, `PDFTool`, `ImageStampAnnotation`, `VectorAnnotation`, `Kind`, `PDFEditorModel`, `Change`, `EditorPDFView`
- `Sources/MyToolbox/Tools/VideoTools.swift` (801 lines) · defines `ToolRegistry`, `DownloadOptions`, `Quality`, `YTDLP`, `Failure`, `DownloadManager`, `Item`, `State`
- `Sources/MyToolbox/Tools/ImageEditors.swift` (881 lines): MARK: - Geometry · defines `FitGeometry`, `CGFloat`, `CGRect`, `Markup`, `Kind`, `MarkupHandle`, `ObscureLayers`, `MarkupRenderer`
- `README.md` (276 lines)
- `Sources/MyToolbox/Tools/FileTools.swift` (681 lines) · defines `ToolRegistry`, `QR`, `QRCodeView`, `Mode`, `BatchRenameView`, `CaseChange`, `DateMode`, `RenameRow`
- `Sources/MyToolbox/Tools/LanguageTools.swift` (728 lines): MARK: - Summarize · defines `SummaryLength`, `SummaryStyle`, `Summarizer`, `SummarizeModel`, `SummarizeView`, `DocChunk`, `DocIndex`, `AskDocumentModel`
- `Sources/MyToolbox/Tools/OrganizeDownloads.swift` (592 lines) · defines `ToolRegistry`, `SourceRule`, `DownloadSources`, `OrganizeMode`, `OrganizeBy`, `FileKind`, `FileMeta`, `Organizer`
- `Sources/MyToolbox/Tools/ScreenRecorder.swift` (575 lines): MARK: - Record Screen · defines `CaptureTarget`, `RecordResolution`, `RecordFileType`, `ScreenRecordingOptions`, `ScreenRecorder`, `RecordScreenView`, `Countdown`, `Ticker`
- `Tests/snapshots/main.swift` (91 lines): Renders the real window for every tool off-screen and saves PNGs plus contact sheets for review. · defines `pump`
- `Sources/MyToolbox/Core/Batch.swift` (588 lines): What one file produced. · defines `BatchOutput`, `BatchRun`, `Status`, `Item`, `ToolActions`, `BatchToolView`, `QuickLookPreview`, `ResultPreviewCard`
- `Sources/MyToolbox/Tools/DocKit.swift` (402 lines): Shared PDF and document plumbing for the Docs tools. · defines `DocKit`, `Paper`, `WebPDF`, `PrintDone`, `Box`, `open`, `write`, `ranges`
- `Sources/MyToolbox/Core/Media.swift` (430 lines): MARK: - What's in a media file · defines `MediaProbe`, `AudioEncoding`, `VideoOutput`, `VideoFrame`, `MediaClip`, `PlayerView`, `RangeTimeline`, `TimecodeField`
- `Sources/MyToolbox/Tools/AudioTools.swift` (397 lines) · defines `ToolRegistry`, `CleanStrength`, `CleanAudioArgs`, `CleanUpAudioView`, `RecordingFormat`, `RecorderModel`, `State`, `Recording`
- `Sources/MyToolbox/Core/RootView.swift` (402 lines) · defines `RootView`, `HoverSelect`, `View`, `FavoriteButton`, `ToolPage`, `HomeView`, `CategoryCard`, `ToolTile`
- `Sources/MyToolbox/Tools/MediaInfo.swift` (295 lines): Media Info's report: plain sections of label → value, built from ffprobe's output. · defines `MediaReport`, `Section`, `MediaInfoModel`, `Entry`, `MediaInfoView`, `sections`, `tag`, `text`
- `Sources/MyToolbox/Core/LivePreview.swift` (312 lines): Live preview: a short piece of the file is run through the tool's *own* processing code into a temporary · defines `PreviewContext`, `Previewing`, `PreviewNote`, `LivePreview`, `LivePreviewModel`, `Phase`, `LivePreviewPane`, `AnimatedImageView`
- `Sources/MyToolbox/Tools/CropPDF.swift` (315 lines) · defines `ToolRegistry`, `PDFCropSize`, `PDFCropScope`, `PDFCrop`, `CropPDFModel`, `CropPDFView`, `boxRect`, `map`
- `Sources/MyToolbox/Core/Support.swift` (351 lines): MARK: - Output folders · defines `Output`, `ToolError`, `ShellError`, `Shell`, `Result`, `DataBox`, `LineSplitter`, `Pasteboard`
- `Sources/MyToolbox/Core/Components.swift` (359 lines): MARK: - Plain-text editor (no smart quotes / dashes, monospaced by default) · defines `CodeTextView`, `Coordinator`, `EditorBox`, `ToolbarRow`, `ControlBar`, `CopyButton`, `ErrorText`, `ValueRow`
- `Sources/MyToolbox/Tools/KeepAwake.swift` (286 lines): MARK: - Keep Awake · defines `KeepAwake`, `Mode`, `KeepAwakeKind`, `KeepAwakeView`, `start`, `extend`, `stop`, `check`
- `Sources/MyToolbox/Tools/MediaConvert.swift` (189 lines) · defines `ToolRegistry`, `MediaArgs`, `VideoTarget`, `AudioTarget`, `ConvertVideoView`, `VideoToGIFView`, `ExtractAudioView`, `ConvertAudioView`
- `Sources/MyToolbox/Core/MicRecorder.swift` (184 lines): A microphone or other audio input. · defines `AudioInput`, `AudioInputs`, `MicRecorder`, `Options`, `all`, `deviceID`, `requestAccess`, `settings`
- `Sources/MyToolbox/Tools/CoordinatePicker.swift` (210 lines) · defines `Geo`, `CoordinatePickerView`, `Mode`, `ListRow`, `dms`, `distance`, `formats`, `describe`
- `Sources/MyToolbox/Tools/TextTools.swift` (189 lines): MARK: - Word Counter · defines `WordCounterView`, `TextStats`, `CaseStyle`, `CaseConverterView`, `stat`, `duration`, `words`, `apply`
- `Sources/MyToolbox/Core/ImageKit.swift` (180 lines) · defines `ImageFormat`, `ImageKit`, `of`, `source`, `load`, `properties`, `pixelSize`, `carriedMetadata`
- `Sources/MyToolbox/Core/QuickOpen.swift` (204 lines): Spotlight-style launcher opened with ⌃⌥Space from any app: type, arrow, Return. · defines `QuickOpenPanel`, `FloatingPanel`, `QuickOpenView`, `Toast`, `toggle`, `show`, `close`, `cancelOperation`
- `Sources/MyToolbox/Core/Settings.swift` (153 lines) · defines `SettingsView`, `GeneralSettings`, `HelperSettings`, `AIModel`, `loadVersions`, `update`
- `Sources/MyToolbox/Core/AppModel.swift` (154 lines): App-wide navigation and hand-off state. Lives for the whole app, so running jobs · defines `AppModel`, `View`, `InboxReceiver`, `goBack`, `goForward`, `isFavorite`, `toggleFavorite`, `open`
- `scripts/build.sh` (108 lines): Builds MyToolbox.app (no Xcode needed — Command Line Tools are enough).
- `Sources/MyToolbox/Core/SavedFiles.swift` (113 lines): Watches the output folder so the Saved Files page updates as tools save results. · defines `SavedFilesModel`, `File`, `SavedFilesView`, `reload`, `watch`, `trash`
- `Sources/MyToolbox/Core/Tool.swift` (127 lines) · defines `ToolCategory`, `Tool`, `ToolRegistry`, `UTType`, `score`, `accepts`, `tools`, `tool`
- `Sources/MyToolbox/Core/Helpers.swift` (103 lines): Free command-line programs some tools rely on, and installing them through Homebrew from inside the app. · defines `Helper`, `Helpers`, `HelperInstallButton`, `MissingHelpersBanner`, `install`
- `Sources/MyToolbox/App/MyToolboxApp.swift` (87 lines) · defines `MyToolboxApp`, `AppCommands`
- `scripts/make_icon.swift` (57 lines): Renders the MyToolbox app icon → <outdir>/AppIcon.icns · defines `render`
- `Sources/MyToolbox/App/AppDelegate.swift` (67 lines) · defines `AppDelegate`, `HotKeys`, `LoginItem`, `applicationDidFinishLaunching`, `application`, `applicationShouldHandleReopen`, `applicationShouldTerminateAfterLastWindowClosed`, `applicationWillTerminate`
- `scripts/install.sh` (40 lines): Installs (or updates) the latest MyToolbox release into /Applications.
