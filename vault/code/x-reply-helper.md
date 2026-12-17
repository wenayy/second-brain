---
project: "x-reply-helper"
tags: ["code-map"]
files: 6
raw_tokens: 10630
---

# X Reply Helper: code map

Project card: [[x-reply-helper]]. The most important files first. Reading all 6 files would cost about 10630 tokens; this page lets an AI open only the ones it needs.

- `background.js` (146 lines): keys.js is private and git-ignored; without it, keys come from the panel. · defines `draft`, `classify`, `run`, `call`
- `manifest.json` (42 lines)
- `page.js` (515 lines): Runs in X's page context: reads the data X already loads for your feed (no extra requests), · defines `count`, `ingestRest`, `ingest`, `firstTweet`, `classify`, `labelBatch`, `filterEntries`, `sortRising`
- `bridge.js` (25 lines): Isolated-world relay between the page script and the extension (key storage + AI calls).
- `README.md` (19 lines): X Reply Helper
- `keys.example.js` (7 lines): Copy to keys.js (git-ignored) and fill in any free keys you have. Or paste keys in the X Helper panel instead.
