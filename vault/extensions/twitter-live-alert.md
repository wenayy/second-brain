---
id: "twitter-live-alert"
title: "X Space Alert"
type: "browser-extension"
status: "active"
one_liner: "Email + notification when someone you follow on X starts or joins a Space."
languages: ["javascript", "html"]
remote: "https://github.com/wenayy/twitter-live-alert"
last_commit: "2026-11-05"
related: ["pluck", "the-long-train", "tweetvault-3", "x-reply-helper"]
fingerprint: "4ebc03620a4260e5"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:19"
tags: ["project", "type/browser-extension", "status/active", "stack/javascript", "topic/x-twitter"]
---

# X Space Alert

> Email + notification when someone you follow on X starts or joins a Space.

**Type:** Browser extensions · **Status:** active · **Repo:** https://github.com/wenayy/twitter-live-alert · **Last commit:** 2026-11-05

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · [[Topic - X - Twitter]] · code map: [[code/twitter-live-alert|twitter-live-alert code map]]
<!-- /brain:hubs -->

## What it is

Email + Chrome notification when anyone you follow on X starts or joins a Space (same list as the Spaces bar on your x.com home), plus any extra @handles you add in Settings that you don't follow. Runs while Chrome is open.

## Stack

javascript, html

## Architecture and key files

- Top level: `background.js`, `hook.js`, `icon128.png`, `icon16.png`, `icon48.png`, `manifest.json`, `popup.html`, `popup.js`, `quota.js`, `README.md`, `relay.js`
- Extension permissions: storage, alarms, notifications, cookies, scripting.

## How to run

_Not clear from the files. Add it to My notes once you know._

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[pluck]] (both about X / Twitter)
- [[the-long-train]] (both about X / Twitter)
- [[tweetvault-3]] (both about X / Twitter)
- [[x-reply-helper]] (both about X / Twitter)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **X Space Alert** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore twitter-live-alert`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
