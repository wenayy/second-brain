---
id: "interview-copilot"
title: "Interview Copilot for macOS"
type: "macos-app"
status: "paused"
one_liner: "A native macOS interview assistant that helps you during live interviews by listening to the conversation, detecting questions, and giving you fast AI-generated answer suggestions in real time."
languages: ["swift", "shell"]
remote: "https://github.com/wenayy/Interview_Copilot"
last_commit: "2026-08-15"
related: ["interview-copilot-v2"]
fingerprint: "fb5a63f9ff855311"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:16"
tags: ["project", "type/macos-app", "status/paused", "stack/swift", "topic/interviews"]
---

# Interview Copilot for macOS

> A native macOS interview assistant that helps you during live interviews by listening to the conversation, detecting questions, and giving you fast AI-generated answer suggestions in real time.

**Type:** macOS and iOS apps · **Status:** paused · **Repo:** https://github.com/wenayy/Interview_Copilot · **Last commit:** 2026-08-15

<!-- brain:hubs -->
**In the brain:** [[Type - macOS and iOS apps]] · [[Tech - swift]] · [[Topic - interviews]] · code map: [[code/interview-copilot|interview-copilot code map]]
<!-- /brain:hubs -->

## What it is

A native macOS interview assistant that helps you during live interviews by listening to the conversation, detecting questions, and giving you fast AI-generated answer suggestions in real time. It transcribes both sides of the call and shows the answers in an overlay that is **hidden from screen sharing and recordings**. Bring your own API keys; runs entirely on your machine.

## Stack

swift, shell

## Architecture and key files

- Top level: `AppIcon.png`, `build_app.sh`, `Info.plist`, `INSTALL.md`, `InterviewCopilot.entitlements`, `make_icon.swift`, `package.sh`, `Package.swift`, `README.md`, `Sources/`

## How to run

```bash
xattr -dr com.apple.quarantine /Applications/InterviewCopilot.app
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[interview-copilot-v2]] (same project family; both about interviews)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Interview Copilot for macOS** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore interview-copilot`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
