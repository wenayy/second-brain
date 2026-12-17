---
id: "tweetvault-3"
title: "TweetVault"
type: "browser-extension"
status: "paused"
one_liner: "See anyone's real tweets sorted oldest→newest, by year, or top posts. Works while you browse X.com — no API key needed."
languages: ["javascript", "css", "html"]
remote: "https://github.com/wenayy/tweetvault-3"
last_commit: "2026-03-13"
related: ["pluck", "the-long-train", "twitter-live-alert", "x-reply-helper"]
fingerprint: "bd423475e6b27db4"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:19"
tags: ["project", "type/browser-extension", "status/paused", "stack/javascript", "topic/x-twitter"]
---

# TweetVault

> See anyone's real tweets sorted oldest→newest, by year, or top posts. Works while you browse X.com — no API key needed.

**Type:** Browser extensions · **Status:** paused · **Repo:** https://github.com/wenayy/tweetvault-3 · **Last commit:** 2026-03-13

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · [[Topic - X - Twitter]] · code map: [[code/tweetvault-3|tweetvault-3 code map]]
<!-- /brain:hubs -->

## What it is

Browse anyone's tweet history the way Twitter won't let you. 1. Open your browser and go to: `chrome://extensions` 2. Enable **"Developer mode"** (toggle in top right) 3. Click **"Load unpacked"** 4. Select the `tweetvault` folder 5. Done! You'll see the 📼 icon in your toolbar This is **Draft 1** — here's what's working and what's next:

## Stack

javascript, css, html

## Architecture and key files

- Top level: `background.js`, `content/`, `icons/`, `manifest.json`, `popup/`, `README.md`, `results/`
- Extension permissions: activeTab, storage, scripting, tabs, webRequest.

## How to run

_Not clear from the files. Add it to My notes once you know._

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[pluck]] (both about X / Twitter)
- [[the-long-train]] (both about X / Twitter)
- [[twitter-live-alert]] (both about X / Twitter)
- [[x-reply-helper]] (both about X / Twitter)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **TweetVault** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore tweetvault-3`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
