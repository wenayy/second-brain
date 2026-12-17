---
id: "doccheck"
title: "DocCheck"
type: "ai-agent"
status: "active"
one_liner: "AI pre-disbursal document verification for loan applications. Upload KYC and income documents."
languages: ["typescript", "javascript", "css"]
frameworks: ["next.js", "react", "tailwind"]
remote: "https://github.com/wenayy/doccheck"
last_commit: "2026-10-30"
related: ["subycontacts-prod", "subycrm"]
fingerprint: "4b9e862d4b3da414"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:15"
tags: ["project", "type/ai-agent", "status/active", "stack/next-js", "stack/react", "stack/tailwind", "stack/typescript", "stack/javascript", "topic/loans-and-credit"]
---

# DocCheck

> AI pre-disbursal document verification for loan applications. Upload KYC and income documents.

**Type:** AI, agents and RAG · **Status:** active · **Repo:** https://github.com/wenayy/doccheck · **Last commit:** 2026-10-30

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - next.js]] · [[Tech - react]] · [[Tech - tailwind]] · [[Tech - typescript]] · [[Tech - javascript]] · [[Topic - loans and credit]] · code map: [[code/doccheck|doccheck code map]]
<!-- /brain:hubs -->

## What it is

**AI pre-disbursal document verification for loan applications.** Upload KYC and income documents. DocCheck extracts the key fields, masks identity numbers, and flags missing documents, name mismatches, stale statements, and salary-to-bank-credit gaps, in about 15 seconds. **Live:** https://doccheck.cachetray-vinay.workers.dev · click "Try sample documents" to run a check without uploading anything.

## Stack

typescript, javascript, css, next.js, react, tailwind

## Architecture and key files

- Top level: `AGENTS.md`, `app/`, `components/`, `components.json`, `docs/`, `eslint.config.mjs`, `lib/`, `next.config.ts`, `open-next.config.ts`, `package-lock.json`, `package.json`, `public/`
- Built with next.js, react, tailwind.

## How to run

```bash
npm install
npm run dev
npm run start
npm run build
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[subycontacts-prod]] (same type, both use next.js, react)
- [[subycrm]] (same type, both use next.js, react)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **DocCheck** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore doccheck`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
