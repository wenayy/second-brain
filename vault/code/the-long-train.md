---
project: "the-long-train"
tags: ["code-map"]
files: 20
raw_tokens: 41005
---

# The Long Train: code map

Project card: [[the-long-train]]. The most important files first. Reading all 20 files would cost about 41005 tokens; this page lets an AI open only the ones it needs.

- `js/main.js` (695 lines) · defines `Game`, `test`, `up` · imports `js/config.js`, `js/members.js`, `js/world.js`, `js/train.js`, `js/render.js`, `js/audio.js`
- `index.html` (143 lines)
- `extension/content.js` (207 lines): Runs on x.com. Collects the people X renders on a followers/following list while it scrolls. · defines `bigAvatar`, `cells`, `parseCell`, `scan`, `xIsLimiting`, `tick`, `start`, `finishFullScan`
- `extension/popup.js` (196 lines) · defines `send`, `savedLists`, `refresh`, `goneRows`, `renderGone`, `rowsOf`, `lastRunInfo`, `csv`
- `extension/popup.html` (47 lines)
- `js/util.js` (63 lines) · defines `hashStr`, `mulberry`, `wrapAngle`, `segX`, `closest`, `rr`, `clamp`, `lerp`
- `extension/background.js` (34 lines): Downloads profile pictures one at a time so X's image server isn't hammered. · defines `pump`
- `js/config.js` (49 lines): Everything you are likely to tweak lives in this file.
- `js/members.js` (251 lines) · defines `loadMembers`, `photoSrcs`, `parseCSV`, `drawMonogram`, `makeAvatar`, `refreshMonograms`, `avatarURL`, `ring` · imports `js/config.js`, `js/util.js`
- `extension/manifest.json` (18 lines)
- `js/render.js` (675 lines) · defines `wheel`, `drawLoco`, `heartPath`, `Renderer`, `mk` · imports `js/members.js`, `js/util.js`
- `js/train.js` (517 lines) · defines `railPos`, `railTan`, `advance`, `Train`, `k` · imports `js/config.js`, `js/util.js`
- `README.md` (124 lines): The Long Train
- `js/ui.js` (249 lines) · defines `esc`, `UI`, `fmtDate`, `$` · imports `js/config.js`, `js/members.js`
- `js/world.js` (262 lines) · defines `Rail`, `World`, `key` · imports `js/util.js`
- `js/audio.js` (145 lines): Tiny synth: every sound is generated, no audio files to host. · defines `Sound`
- `css/style.css` (266 lines)
- `js/lines.js` (30 lines): Things passengers say. Members can also set their own "quote" in members.json.
- `tools/gen-fake-members.mjs` (35 lines): Generates fictional members for development: node tools/gen-fake-members.mjs [count] · defines `r`, `pick`, `cell`
- `tools/phone.html` (10 lines)
