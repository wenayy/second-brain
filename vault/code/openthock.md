---
project: "openthock"
tags: ["code-map"]
files: 26
raw_tokens: 39514
---

# OpenThock: code map

Project card: [[openthock]]. The most important files first. Reading all 26 files would cost about 39514 tokens; this page lets an AI open only the ones it needs.

- `Package.swift` (21 lines)
- `README.md` (156 lines)
- `SOUNDS-LICENSE.md` (56 lines): Sound licenses
- `Sources/OpenThock/MenuView.swift` (377 lines) · defines `MenuView`, `PackCategory`, `Card`, `SectionTitle`, `ToggleRow`, `SwitchRow`, `SwitchSwatch`, `TonePadSection`
- `Sources/OpenThock/AppState.swift` (305 lines) · defines `AppState`, `startMonitoring`, `resetPermission`, `requestPermission`, `handle`, `handleDing`, `playDing`, `play`
- `Sources/OpenThock/Synth.swift` (288 lines): Procedurally generated switch sets so the app works out of the box without · defines `Synth`, `Style`, `Biquad`, `SplitMix64`, `ensureBuiltInPacks`, `generatePack`, `keySound`, `jitter`
- `Sources/OpenThock/SoundPack.swift` (279 lines): `pack.json` beside the audio files. All fields are optional. · defines `PackManifest`, `PackInfo`, `PackStore`, `AudioIO`, `Clip`, `SoundBank`, `Entry`, `StableHash`
- `Sources/OpenThock/Recorder.swift` (279 lines): Continuously captures the microphone into a ring buffer addressable by mach host time, · defines `MicCapture`, `TakeExtractor`, `Take`, `KeyboardRecorder`, `Phase`, `start`, `stop`, `append`
- `Sources/OpenThock/KeyMap.swift` (222 lines): Families of keys that sound alike. Used for fallbacks and per-group gain. · defines `KeyGroup`, `KeyDef`, `KeyMap`, `rows`, `pan`, `idForMediaKey`, `build`, `row`
- `Sources/OpenThock/SelfTest.swift` (156 lines): `OpenThock --self-test`: headless checks for the parts that don't need a GUI, · defines `SelfTest`, `run`, `check`, `renderDemo`
- `Sources/CMixer/cmixer.c` (209 lines): include "cmixer.h"
- `Sources/OpenThock/InputMonitor.swift` (179 lines): A physical input worth a sound. · defines `InputEvent`, `InputMonitor`, `HostClock`, `requestPermission`, `start`, `stop`, `emit`, `handle`
- `Sources/OpenThock/AudioOutput.swift` (149 lines) · defines `OutputDevice`, `AudioDevices`, `AudioOutput`, `address`, `string`, `uint32`, `defaultOutput`, `all`
- `Sources/OpenThock/RecorderView.swift` (133 lines) · defines `RecorderView`, `LevelMeter`, `keyCap`, `save`
- `Sources/OpenThock/WelcomeView.swift` (91 lines): First-run guide. Shown automatically until Input Monitoring is granted. · defines `WelcomeWindow`, `WelcomeView`, `Step`, `show`, `close`
- `Sources/OpenThock/MechvibesImport.swift` (86 lines): Converts a Mechvibes pack (config.json + audio) to OpenThock's layout. Mechvibes keys · defines `MechvibesImporter`, `Config`, `Define`, `runPanel`, `importPack`
- `Sources/OpenThock/SoundPlayer.swift` (86 lines) · defines `DingStyle`, `SpatialMode`, `SoundPlayer`, `trigger`
- `scripts/import-keyclick-packs.py` (75 lines): Converts the per-key Mechvibes recordings published by KeyClick
- `scripts/make-icon.swift` (70 lines): Renders the OpenThock app icon: swift scripts/make-icon.swift <out.png> · defines `color`, `gradient`
- `scripts/import-kbsim-packs.py` (66 lines): Imports the MIT-licensed kbsim recordings (https://github.com/tplai/kbsim, by Thomas Lai) · defines `sources`
- `Sources/OpenThock/Stats.swift` (50 lines): Keystroke counters, persisted to UserDefaults (Klack has a similar "Stats" tab). · defines `Stats`, `record`, `save`, `dayString`
- `Sources/CMixer/include/cmixer.h` (51 lines): ifndef CMIXER_H
- `scripts/build-app.sh` (35 lines): Builds dist/OpenThock.app (universal, release, ad-hoc signed unless CODESIGN_IDENTITY is set).
- `Sources/OpenThock/OpenThockApp.swift` (44 lines) · defines `Main`, `OpenThockApp`
- `scripts/make-dmg.sh` (15 lines): Packages dist/OpenThock.app into dist/OpenThock.dmg (drag-to-Applications) and a .zip.
- `docs/REVERSE_ENGINEERING.md` (134 lines): How Klack works — reverse-engineering notes
