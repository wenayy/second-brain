---
id: "sip-watch"
title: "SIP Watch worker"
type: "data"
status: "active"
one_liner: "Free nightly mail for three SIPs."
languages: ["typescript"]
remote: "https://github.com/wenayy/sip-watch"
last_commit: "2026-11-16"
related: ["pricelab"]
fingerprint: "fac02ce0f58f1b82"
summary_source: "readme"
indexed_at: "2026-12-17T23:16:18"
tags: ["project", "type/data", "status/active", "stack/typescript", "topic/trading-and-markets"]
---

# SIP Watch worker

> Free nightly mail for three SIPs.

**Type:** Data, ML and finance · **Status:** active · **Repo:** https://github.com/wenayy/sip-watch · **Last commit:** 2026-11-16

<!-- brain:hubs -->
**In the brain:** [[Type - Data- ML and finance]] · [[Tech - typescript]] · [[Topic - trading and markets]] · code map: [[code/sip-watch|sip-watch code map]]
<!-- /brain:hubs -->

## What it is

Free nightly mail for three SIPs. Plain TypeScript on Cloudflare Workers. It does not call Grok. Direct Growth is the default. Change `PLAN` if your SIP is Regular. - **Weeknights**, after AMFI publishes NAV: one email only if a fund **fell** by your line (default 1%) versus the previous NAV. The subject and the body name the weekday (Monday, Tuesday, and so on). The mail shows from-NAV → to-NAV, the rupee drop per unit, the percent, and — if you set units — the rupee drop on your holding. Rises are not mailed. A smaller fall is not mailed. - **Monday 8:00am IST**: one report of all three…

## Stack

typescript

## Architecture and key files

- Top level: `package-lock.json`, `package.json`, `README.md`, `src/`, `tsconfig.json`, `wrangler.toml`

## How to run

```bash
npm install
npm run dev
```

## Next steps

- _Nothing found yet._

## Related projects

<!-- brain:related -->
- [[pricelab]] (both about trading and markets)
<!-- /brain:related -->

## Resume this project

Paste this into Claude:

> I'm picking up my project **SIP Watch worker** again. Read this card first instead of the whole codebase. The code is at (not on disk; restore it first with `python3 -m brain restore sip-watch`). Start by checking the 'Next steps' and 'My notes' sections, then tell me the 3 most useful things to do next and which files you need to open for them.

<!-- brain:notes -->
## My notes

_Write anything here: why you built it, decisions, ideas, what broke. The indexer keeps this part forever._
