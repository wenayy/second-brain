---
project: "twitter-live-alert"
tags: ["code-map"]
files: 8
raw_tokens: 9114
---

# X Space Alert: code map

Project card: [[twitter-live-alert]]. The most important files first. Reading all 8 files would cost about 9114 tokens; this page lets an AI open only the ones it needs.

- `background.js` (385 lines): background.js — X Space Alert · defines `getSettings`, `setupAlarm`, `checkSpaces`, `doCheck`, `fetchFollowedSpaces`, `fetchWatchedSpaces`, `resolveUserIds`, `lookupUserId`
- `popup.js` (198 lines) · defines `save`, `splitCsvLine`, `parseCsv`, `run`, `show`, `render`, `$`, `handleOf`
- `popup.html` (93 lines)
- `manifest.json` (52 lines)
- `hook.js` (35 lines): Runs in x.com's page. When X's own app loads a Following list, pass the · defines `emit`, `isFollowing`
- `README.md` (27 lines): X Space Alert — Chrome extension
- `quota.js` (10 lines): Shared by background.js and popup.js: EmailJS free plan monthly quota. · defines `quotaPeriod`
- `relay.js` (7 lines): Forwards Following lists captured by hook.js (page world) to the background.
