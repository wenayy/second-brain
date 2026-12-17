---
id: "the-long-train"
title: "The Long Train"
type: "browser-extension"
status: "active"
one_liner: "Scrolls an X followers/following page you have open and exports what it shows to CSV, plus profile pictures."
languages: ["javascript", "html", "css"]
remote: "https://github.com/wenayy/the-long-train"
last_commit: "2026-12-12"
related: ["pluck", "tweetvault-3", "twitter-live-alert", "x-reply-helper"]
fingerprint: "42ddff63637c0c0a"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:19"
tags: ["project", "type/browser-extension", "status/active", "stack/javascript", "topic/x-twitter"]
---

# The Long Train

> Scrolls an X followers/following page you have open and exports what it shows to CSV, plus profile pictures.

**Type:** Browser extensions · **Status:** active · **Repo:** https://github.com/wenayy/the-long-train · **Last commit:** 2026-12-12

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · [[Topic - X - Twitter]] · code map: [[code/the-long-train|the-long-train code map]]
<!-- /brain:hubs -->

## What it is

Every member is a carriage with their own profile picture. Visitors draw the rails, the whole crew rides them. Static site: plain HTML/CSS/JS, no build step, no server, no X API. (Opening `index.html` directly from the file system will not work: browsers block loading the CSV that way.) 1. Open `data/members.csv` in Excel, Numbers or Google Sheets. 2. Add one row per new person:

## Stack

javascript, html, css

## Architecture and key files

- Top level: `avatars/`, `css/`, `data/`, `extension/`, `index.html`, `js/`, `README.md`, `tools/`
- Extension permissions: storage, downloads, activeTab, scripting.

## How to run

_Not clear from the files. Add it to My notes once you know._

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[pluck]] (both about X / Twitter)
- [[tweetvault-3]] (both about X / Twitter)
- [[twitter-live-alert]] (both about X / Twitter)
- [[x-reply-helper]] (both about X / Twitter)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **The Long Train** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore the-long-train`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
