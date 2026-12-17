---
id: "x-reply-helper"
title: "X Reply Helper"
type: "browser-extension"
status: "active"
one_liner: "Filter your X feed to the best accounts to reply to, and draft replies with Claude."
languages: ["javascript"]
remote: "https://github.com/wenayy/x-reply-helper"
last_commit: "2026-12-18"
related: ["cachetray-v4", "pluck", "the-long-train", "tweetvault-3", "twitter-live-alert"]
fingerprint: "8dd3658fbb2b4225"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:19"
tags: ["project", "type/browser-extension", "status/active", "stack/javascript", "topic/claude-chatgpt", "topic/x-twitter"]
---

# X Reply Helper

> Filter your X feed to the best accounts to reply to, and draft replies with Claude.

**Type:** Browser extensions · **Status:** active · **Repo:** https://github.com/wenayy/x-reply-helper · **Last commit:** 2026-12-18

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · [[Topic - Claude - ChatGPT]] · [[Topic - X - Twitter]] · code map: [[code/x-reply-helper|x-reply-helper code map]]
<!-- /brain:hubs -->

## What it is

Chrome extension that makes replying on X faster and better aimed. - **Feed filter**: by account size (pick several ranges), post age, who (mutuals, followers…), and a max number of replies per person per day. Filtered posts are removed from X's feed data before it renders, so there are no gaps. - **Topics**: AI labels each feed batch (AI/tech, fun, other) and drops politics, TV serials and outrage. - **🔥 Rising**: views per minute; rising posts sort to the top of each batch. - **Pill under each name**: followers, follow status, views, age, replies you made today. - **✨ Reply**: AI reads the…

## Stack

javascript

## Architecture and key files

- Top level: `background.js`, `bridge.js`, `keys.example.js`, `manifest.json`, `page.js`, `README.md`
- Extension permissions: storage.

## How to run

_Not clear from the files. Add it to My notes once you know._

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[cachetray-v4]] (both about Claude / ChatGPT)
- [[pluck]] (both about X / Twitter)
- [[the-long-train]] (both about X / Twitter)
- [[tweetvault-3]] (both about X / Twitter)
- [[twitter-live-alert]] (both about X / Twitter)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **X Reply Helper** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore x-reply-helper`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
