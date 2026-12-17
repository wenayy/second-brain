---
id: "livekeep"
title: "LiveKeep"
type: "browser-extension"
status: "paused"
one_liner: "One click records the livestream you're watching and saves it to your Google Drive or your computer as it goes."
languages: ["javascript", "html", "css"]
remote: "https://github.com/wenayy/livekeep"
last_commit: "2026-10-15"
fingerprint: "1373a93a5a37234c"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:16"
tags: ["project", "type/browser-extension", "status/paused", "stack/javascript", "topic/youtube"]
---

# LiveKeep

> One click records the livestream you're watching and saves it to your Google Drive or your computer as it goes.

**Type:** Browser extensions · **Status:** paused · **Repo:** https://github.com/wenayy/livekeep · **Last commit:** 2026-10-15

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · [[Topic - YouTube]] · code map: [[code/livekeep|livekeep code map]]
<!-- /brain:hubs -->

## What it is

A Chrome extension that records the YouTube livestream you're watching (just the video, full frame) and saves it **while it records**, either to your Google Drive or to your computer. If the creator deletes the stream or makes it private, everything up to that moment is already saved. 1. Install LiveKeep from the Chrome Web Store. 2. Click the LiveKeep icon and pick where recordings go: - **Google Drive:** click **Sign in with Google** once. Video uploads as it records, so it's safe even if your computer dies. LiveKeep can only see the recordings it saves, nothing else in your Drive. -…

## Stack

javascript, html, css

## Architecture and key files

- Top level: `extension/`, `package-lock.json`, `package.json`, `README.md`, `scripts/`, `test/`
- Extension permissions: tabCapture, offscreen, identity, storage, unlimitedStorage, activeTab, scripting, downloads, alarms.

## How to run

```bash
npm install
npm run test
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- _No close links found yet._
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **LiveKeep** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore livekeep`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
