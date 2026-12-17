---
project: "livekeep"
tags: ["code-map"]
files: 24
raw_tokens: 35723
---

# LiveKeep: code map

Project card: [[livekeep]]. The most important files first. Reading all 24 files would cost about 35723 tokens; this page lets an AI open only the ones it needs.

- `extension/background.js` (683 lines): Service worker: signs in to Google, prepares where the recording goes (a Drive · defines `videoIdFromUrl`, `signIn`, `authStatus`, `updateRecordings`, `getRecordings`, `activeRecordingForTab`, `updateBadge`, `hasOffscreen` · imports `extension/lib/drive.js`, `extension/lib/db.js`, `extension/lib/auth.js`, `extension/lib/settings.js`, `extension/lib/youtube.js`
- `extension/popup.js` (354 lines) · defines `h`, `svg`, `mb`, `duration`, `send`, `act`, `renderDestination`, `filesLink` · imports `extension/lib/settings.js`, `extension/lib/youtube.js`
- `extension/content.js` (170 lines): Watches the YouTube page: · defines `send`, `videoId`, `info`, `videoRegion`, `reportRegion`, `setTracking`, `startAuto`, `stopAuto`
- `extension/popup.css` (118 lines)
- `extension/popup.html` (38 lines)
- `package.json` (13 lines)
- `extension/lib/db.js` (147 lines): IndexedDB is the source of truth for recorded bytes that haven't been saved yet. · defines `openDb`, `run`, `putPart`, `getPart`, `allParts`, `updatePart`, `appendChunk`, `readRange`
- `extension/lib/settings.js` (26 lines) · defines `loadSettings`
- `extension/manifest.json` (72 lines)
- `extension/lib/youtube.js` (101 lines): Understands YouTube links and pages, for the watch list. · defines `parseWatchInput`, `statusUrl`, `extractJson`, `readLiveStatus`, `video`
- `extension/lib/cropper.js` (171 lines): Crops the captured tab down to just the video and scales it into a fixed-size, · defines `contentBox`, `VideoCropper`, `validRegion`
- `README.md` (98 lines): LiveKeep
- `extension/lib/drive.js` (97 lines): Minimal Google Drive v3 client. Uses the drive.file scope, so it only ever sees · defines `check`, `getUser`, `createFolder`, `ensureRootFolder`, `createUploadSession`, `putChunk`, `DriveError`, `auth`
- `extension/lib/uploader.js` (104 lines): Drains recorded chunks from IndexedDB to where the user chose to save them. · defines `withToken`, `pumpPart`, `pumpAll` · imports `extension/lib/db.js`, `extension/lib/drive.js`
- `extension/lib/auth.js` (91 lines): Google sign-in for the service worker. Chrome uses its built-in account flow · defines `isConfigured`, `chromeToken`, `webToken`, `getToken`, `forget`, `signOut`, `unsupported` · imports `extension/lib/config.js`
- `extension/offscreen.js` (385 lines): Runs in the offscreen document: owns the tab-capture streams, the MediaRecorders · defines `partName`, `pickMimeType`, `startRecording`, `kickUploads`, `sleep`, `getToken`, `saveLocal`, `reportError` · imports `extension/lib/db.js`, `extension/lib/uploader.js`, `extension/lib/settings.js`, `extension/lib/cropper.js`
- `extension/autorec.js` (341 lines): Records a stream that LiveKeep opened by itself for the watch list. Chrome only · defines `toSW`, `toRecorder`, `dismissPrompts`, `startPlayback`, `AudioBridge`, `AutoRecorder`, `sleep`, `player` · imports `extension/lib/cropper.js`
- `extension/lib/config.js` (8 lines): Publisher configuration, set once before building. End users never see any of this.
- `extension/options.html` (51 lines)
- `extension/options.js` (35 lines) · imports `extension/lib/settings.js`
- `scripts/package.mjs` (25 lines): Builds livekeep.zip for the Chrome Web Store. The store assigns its own key, so
- `extension/offscreen.html` (5 lines)
- `test/uploader.test.js` (274 lines): A fake Drive that enforces the resumable-upload rules the real one does. · defines `newPart`, `bytes`, `append`, `concat`, `FakeDrive`, `getToken`, `saveLocal` · imports `extension/lib/db.js`, `extension/lib/uploader.js`
- `test/youtube.test.js` (49 lines) · defines `page` · imports `extension/lib/youtube.js`
