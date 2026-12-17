---
project: "warmaps"
tags: ["code-map"]
files: 19
raw_tokens: 13932
---

# MapWars 🗺️⚔️: code map

Project card: [[warmaps]]. The most important files first. Reading all 19 files would cost about 13932 tokens; this page lets an AI open only the ones it needs.

- `package.json` (33 lines)
- `tsconfig.json` (21 lines)
- `next.config.mjs` (7 lines): @type {import('next').NextConfig}
- `README.md` (132 lines): MapWars 🗺️⚔️
- `components/WorldMap.tsx` (374 lines) · defines `loadStates`, `clamp`, `WorldMap`, `drillInto`, `backToWorld`, `toggleView`, `zoomBy`, `onPointerDown`
- `schema.sql` (35 lines): Territories: one row per claimed piece of the map (country or state).
- `app/globals.css` (351 lines)
- `lib/db.ts` (34 lines) · defines `getSql`, `Territory`
- `lib/store.ts` (250 lines): The app has two interchangeable backends: · defines `isDemo`, `usePostgres`, `readFile`, `writeFile`, `currentAmount`, `applyClaim`, `getFeed`, `ensureSchema` · imports `lib/db.ts`
- `components/BidPanel.tsx` (231 lines) · defines `BidPanel`, `submit` · imports `components/WorldMap.tsx`
- `components/Leaderboard.tsx` (157 lines) · defines `timeAgo`, `host`, `Label`, `Leaderboard`, `TopTerritory`, `TopSpender`, `Recent`
- `app/api/checkout/route.ts` (131 lines) · defines `clampStr`, `normalizeWebsite`, `POST`
- `app/page.tsx` (69 lines) · defines `Home`, `fetcher`, `Feed`
- `app/api/webhook/route.ts` (56 lines) · defines `POST`
- `lib/geo.ts` (49 lines): Shared geo constants + helpers used by both client and server. · defines `countryId`, `stateId`, `centsToDisplay`, `normalizeCountryName`
- `app/api/territories/route.ts` (27 lines) · defines `GET`
- `app/api/init/route.ts` (16 lines) · defines `GET`
- `app/layout.tsx` (21 lines) · defines `RootLayout` · imports `app/globals.css`
- `lib/dodo.ts` (8 lines)
