---
id: "buy1minute"
title: "vinext-starter"
type: "ai-agent"
status: "paused"
one_liner: "A clean full-stack starter running on vinext, with optional Cloudflare D1 and Drizzle support."
languages: ["typescript", "javascript", "sql", "css"]
frameworks: ["react", "tailwind"]
remote: "https://github.com/wenayy/buy1minute"
last_commit: "2026-08-30"
fingerprint: "7beeb807011ff75a"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:14"
tags: ["project", "type/ai-agent", "status/paused", "stack/react", "stack/tailwind", "stack/typescript", "stack/javascript", "stack/sql"]
---

# vinext-starter

> A clean full-stack starter running on vinext, with optional Cloudflare D1 and Drizzle support.

**Type:** AI, agents and RAG · **Status:** paused · **Repo:** https://github.com/wenayy/buy1minute · **Last commit:** 2026-08-30

<!-- brain:hubs -->
**In the brain:** [[Type - AI- agents and RAG]] · [[Tech - react]] · [[Tech - tailwind]] · [[Tech - typescript]] · [[Tech - javascript]] · [[Tech - sql]] · code map: [[code/buy1minute|buy1minute code map]]
<!-- /brain:hubs -->

## What it is

A clean full-stack starter running on vinext, with optional Cloudflare D1 and Drizzle support. This starter does not use `wrangler.jsonc`. - edit site code under `app/` - `.openai/hosting.json` declares optional Sites D1 and R2 bindings - `vite.config.ts` simulates declared bindings for local development - `db/schema.ts` starts intentionally empty - `examples/d1/` contains an optional D1 example surface - `drizzle.config.ts` supports local migration generation when needed

## Stack

typescript, javascript, sql, css, react, tailwind

## Architecture and key files

- Top level: `app/`, `cloudflare-env.d.ts`, `db/`, `drizzle/`, `drizzle.config.ts`, `eslint.config.mjs`, `examples/`, `next-env.d.ts`, `next.config.ts`, `package-lock.json`, `package.json`, `postcss.config.mjs`
- Built with react, tailwind.

## How to run

```bash
npm install
npm run dev
npm run start
npm run build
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

> I'm picking up my project **vinext-starter** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore buy1minute`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
