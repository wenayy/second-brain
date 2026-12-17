---
project: "sip-watch"
tags: ["code-map"]
files: 12
raw_tokens: 11141
---

# SIP Watch worker: code map

Project card: [[sip-watch]]. The most important files first. Reading all 12 files would cost about 11141 tokens; this page lets an AI open only the ones it needs.

- `src/index.ts` (288 lines): SIP Watch — Cloudflare Worker. · defines `settingsFromEnv`, `loadSettings`, `loadState`, `saveState`, `cachedBoard`, `dashboardUrl`, `dashboardLinkHtml`, `sendMail` · imports `src/funds.ts`, `src/dashboard.ts`, `src/format.ts`, `src/load-board.ts`, `src/run.ts`, `src/email.ts`
- `src/series.ts` (116 lines) · defines `sortNewest`, `moveBetween`, `weekAgoPoint`, `dayMove`, `weekMove`, `directionOf`, `shouldAlert`, `toMoneyMove` · imports `src/format.ts`
- `src/format.ts` (103 lines) · defines `amfiDateToIso`, `mfapiDateToIso`, `dayParts`, `formatDay`, `formatDayShort`, `formatNav`, `formatRupee`, `formatSignedInr`
- `package.json` (16 lines)
- `tsconfig.json` (15 lines)
- `src/load-board.ts` (64 lines) · defines `historyFor`, `planSnapshots`, `loadBoard`, `FundSnapshot`, `Board` · imports `src/funds.ts`, `src/nav.ts`, `src/series.ts`
- `src/funds.ts` (35 lines) · defines `planLabel`, `PlanKind`, `Family`
- `src/email.ts` (95 lines) · defines `holdingChange`, `rowHtml`, `rowText`, `shell`, `range`, `dailyMail`, `weeklyMail`, `tone` · imports `src/format.ts`, `src/series.ts`
- `README.md` (70 lines): SIP Watch worker
- `src/dashboard.ts` (170 lines) · defines `moveCell`, `dashboardHtml`, `api`, `renderUnits`, `load`, `$`, `msg`, `Info` · imports `src/format.ts`, `src/load-board.ts`, `src/series.ts`
- `src/run.ts` (111 lines) · defines `cleanThreshold`, `cleanUnits`, `unitsFor`, `dropRows`, `weekRows`, `dailyDecision`, `weeklyDecision`, `codesFor` · imports `src/email.ts`, `src/funds.ts`, `src/format.ts`, `src/load-board.ts`, `src/series.ts`
- `src/nav.ts` (69 lines) · defines `fetchText`, `parseAmfiNav`, `parseMfapi`, `fetchMfapiPoints`, `fetchAmfiLatest`, `mergeOfficial`, `MfapiPayload` · imports `src/format.ts`, `src/series.ts`
