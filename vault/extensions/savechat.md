---
id: "savechat"
title: "Saved Replies for AI Chats"
type: "browser-extension"
status: "paused"
one_liner: "Save important AI responses, jump back to them later, and show only saved moments in long chats."
languages: ["javascript", "css", "html"]
remote: "https://github.com/wenayy/SaveChat"
last_commit: "2026-04-28"
fingerprint: "ca01284a1070f5bd"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:18"
tags: ["project", "type/browser-extension", "status/paused", "stack/javascript"]
---

# Saved Replies for AI Chats

> Save important AI responses, jump back to them later, and show only saved moments in long chats.

**Type:** Browser extensions · **Status:** paused · **Repo:** https://github.com/wenayy/SaveChat · **Last commit:** 2026-04-28

<!-- brain:hubs -->
**In the brain:** [[Type - Browser extensions]] · [[Tech - javascript]] · code map: [[code/savechat|savechat code map]]
<!-- /brain:hubs -->

## What it is

A small Chrome extension for saving the best answers inside long AI chats. - Adds a `Save` pill beside detected AI responses. - Stores saved items per chat URL. - Shows a floating `Saved from this chat` drawer on the page. - Clicking a saved item jumps back to the exact saved response. - `Show only saved` hides the rest of the chat while keeping the matching prompt and response visible.

## Stack

javascript, css, html

## Architecture and key files

- Top level: `content-script.js`, `content.css`, `manifest.json`, `popup.css`, `popup.html`, `popup.js`, `README.md`
- Extension permissions: activeTab, storage, tabs.

## How to run

_Not clear from the files. Add it to My notes once you know._

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- _No close links found yet._
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Saved Replies for AI Chats** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore savechat`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
