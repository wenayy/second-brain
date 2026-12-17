---
id: "outbid-2"
title: "Outbid"
type: "web-app"
status: "paused"
one_liner: "A paid GitHub leaderboard built with Next.js, Prisma, Neon Postgres, and Polar."
languages: ["typescript", "javascript", "sql", "css"]
frameworks: ["prisma", "next.js", "react", "websockets", "tailwind"]
remote: "https://github.com/wenayy/outbid-2"
last_commit: "2026-08-23"
related: ["codesync", "reimburser", "subycontacts-prod", "subycrm", "upskillr", "warmaps"]
fingerprint: "11c1e75fed6099d4"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:17"
tags: ["project", "type/web-app", "status/paused", "stack/prisma", "stack/next-js", "stack/react", "stack/websockets", "stack/tailwind", "stack/typescript", "stack/javascript", "stack/sql"]
---

# Outbid

> A paid GitHub leaderboard built with Next.js, Prisma, Neon Postgres, and Polar.

**Type:** Web apps · **Status:** paused · **Repo:** https://github.com/wenayy/outbid-2 · **Last commit:** 2026-08-23

<!-- brain:hubs -->
**In the brain:** [[Type - Web apps]] · [[Tech - prisma]] · [[Tech - next.js]] · [[Tech - react]] · [[Tech - websockets]] · [[Tech - tailwind]] · [[Tech - typescript]] · [[Tech - javascript]] · [[Tech - sql]] · code map: [[code/outbid-2|outbid-2 code map]]
<!-- /brain:hubs -->

## What it is

A paid GitHub leaderboard built with Next.js, Prisma, Neon Postgres, and Polar. Create `.env` from `.env.example`, then install dependencies and apply the database migration: Open http://localhost:3000 in your browser. Set these variables for Production and Preview, then redeploy: - `DATABASE_URL`: Neon pooled connection string - `DIRECT_URL`: Neon direct connection string, used by Prisma migrations - `GITHUB_TOKEN`: optional GitHub API token - `POLAR_ACCESS_TOKEN`: Polar organization access token - `POLAR_WEBHOOK_SECRET`: secret for the Polar webhook endpoint at `/api/webhook` -…

## Stack

typescript, javascript, sql, css, prisma, next.js, react, websockets, tailwind

## Architecture and key files

- Top level: `AGENTS.md`, `app/`, `CLAUDE.md`, `components/`, `eslint.config.mjs`, `lib/`, `next.config.ts`, `package-lock.json`, `package.json`, `postcss.config.mjs`, `prisma/`, `prisma.config.ts`
- Built with prisma, next.js, react, websockets, tailwind.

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
- [[codesync]] (same type, both use next.js, react)
- [[reimburser]] (same type, both use next.js, react)
- [[subycontacts-prod]] (both use next.js, prisma, react)
- [[subycrm]] (both use next.js, prisma, react)
- [[upskillr]] (same type, both use next.js, react)
- [[warmaps]] (same type, both use next.js, react)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **Outbid** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore outbid-2`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
