---
project: "tweetvault-3"
tags: ["code-map"]
files: 11
raw_tokens: 13335
---

# TweetVault: code map

Project card: [[tweetvault-3]]. The most important files first. Reading all 11 files would cost about 13335 tokens; this page lets an AI open only the ones it needs.

- `background.js` (118 lines): TweetVault Background — intercepts Twitter's own API responses · defines `handleWebRequest`, `getTweets`, `sortTweets`
- `popup/popup.html` (140 lines)
- `popup/popup.js` (135 lines): TweetVault Popup v3 — shows captured tweet count, launches results tab · defines `populateYears`, `getSort`, `restoreState`, `autoDetect`, `checkCaptureStatus`, `launch`, `setStatus`, `debounce`
- `content/content.js` (96 lines): TweetVault Content Script · defines `showCaptureIndicator`
- `manifest.json` (53 lines)
- `content/content.css` (5 lines): TweetVault Content Styles
- `README.md` (81 lines): 📼 TweetVault — Twitter Time Machine Extension
- `results/results.css` (342 lines): , *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
- `results/results.js` (270 lines): TweetVault Results Page v3 — shows real intercepted tweets · defines `setupSidebarControls`, `populateYears`, `applyParamsToControls`, `loadTweets`, `sortTweets`, `applyFilter`, `renderTweets`, `renderMore`
- `content/interceptor.js` (163 lines): TweetVault Interceptor — runs in PAGE context (not isolated content script world) · defines `isTargetUrl`, `HookedXHR`, `processTweetData`, `extractUsernameFromData`, `parseTweetObject`, `walkObject`
- `results/results.html` (121 lines)
