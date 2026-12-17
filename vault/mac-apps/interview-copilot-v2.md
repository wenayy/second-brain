---
id: "interview-copilot-v2"
title: "Interview Copilot for macOS"
type: "macos-app"
status: "active"
one_liner: "A native macOS interview assistant that helps you during live interviews by listening to the conversation, detecting questions, and giving you fast AI-generated answer suggestions in real time."
languages: ["swift", "shell"]
remote: "https://github.com/wenayy/interview-copilot-v2"
last_commit: "2026-11-05"
related: ["interview-copilot"]
fingerprint: "a1bc8e5bfe2915da"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:16"
tags: ["project", "type/macos-app", "status/active", "stack/swift", "topic/interviews"]
---

# Interview Copilot for macOS

> A native macOS interview assistant that helps you during live interviews by listening to the conversation, detecting questions, and giving you fast AI-generated answer suggestions in real time.

**Type:** macOS and iOS apps · **Status:** active · **Repo:** https://github.com/wenayy/interview-copilot-v2 · **Last commit:** 2026-11-05

<!-- brain:hubs -->
**In the brain:** [[Type - macOS and iOS apps]] · [[Tech - swift]] · [[Topic - interviews]] · code map: [[code/interview-copilot-v2|interview-copilot-v2 code map]]
<!-- /brain:hubs -->

## What it is

A native macOS interview assistant that helps you during live interviews by listening to the conversation, detecting questions, and giving you fast AI-generated answer suggestions in real time. It transcribes both sides of the call and shows the answers in an overlay that is **hidden from screen sharing and recordings**. Bring your own API keys; runs entirely on your machine.

## Stack

swift, shell

## Architecture and key files

- Top level: `build_app.sh`, `Info.plist`, `INSTALL.md`, `InterviewCopilot.entitlements`, `package.sh`, `Package.swift`, `README.md`, `Sources/`

## How to run

```bash
xattr -dr com.apple.quarantine /Applications/finder.app
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[interview-copilot]] (same project family; both about interviews)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Interview Copilot for macOS** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore interview-copilot-v2`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
