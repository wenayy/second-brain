---
id: "cachetray-v4"
title: "cachetray_v4"
type: "browser-extension"
status: "active"
one_liner: "Copy screenshots, links and code — send them directly to Claude or ChatGPT in one click. Your clipboard for AI workflows."
languages: ["javascript", "html", "sql", "css"]
remote: "https://github.com/wenayy/cachetray_v4"
last_commit: "2026-11-30"
related: ["quicknotes", "x-reply-helper"]
fingerprint: "e18b6e3c3aa1ccf9"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:14"
tags: ["project", "type/browser-extension", "status/active", "stack/javascript", "stack/sql", "topic/claude-chatgpt"]
---

# cachetray_v4

> Copy screenshots, links and code — send them directly to Claude or ChatGPT in one click. Your clipboard for AI workflows.

**Type:** Browser extensions · **Status:** active · **Repo:** https://github.com/wenayy/cachetray_v4 · **Last commit:** 2026-11-30

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · [[Tech - sql]] · [[Topic - Claude - ChatGPT]] · code map: [[code/cachetray-v4|cachetray-v4 code map]]
<!-- /brain:hubs -->

## What it is

Your clipboard remembers one thing. CacheTray keeps the context you need next. Install for Chrome · Website · Phone app · Run locally CacheTray is a local-first clipboard manager for research, coding and AI workflows. Collect screenshots, links, code and text in one tray, pick the context that matters, and send it to ChatGPT or Claude without repeatedly downloading files and copying things back and forth.

## Stack

javascript, html, sql, css

## Architecture and key files

- Top level: `background.js`, `billing-ui.js`, `CacheTray-Feature-Phone-Sync.png`, `CacheTray-Feature-Select-Copy-Save.png`, `CacheTray-YouTube-Thumbnail-Demo.png`, `cachetraywebsite/`, `cloud-controller.js`, `cloud-sync.js`, `cloud-ui.js`, `collection-store.js`, `content-script.js`, `firebase-config.js`
- Extension permissions: storage, unlimitedStorage, contextMenus, activeTab, scripting, offscreen, clipboardRead, clipboardWrite, sidePanel, alarms.

## How to run

_Not clear from the files. Add it to My notes once you know._

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[quicknotes]] (quicknotes mentions cachetray-v4)
- [[x-reply-helper]] (both about Claude / ChatGPT)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **cachetray_v4** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore cachetray-v4`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
