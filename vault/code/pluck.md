---
project: "pluck"
tags: ["code-map"]
files: 45
raw_tokens: 92992
---

# Pluck: code map

Project card: [[pluck]]. The most important files first. Reading all 45 files would cost about 92992 tokens; this page lets an AI open only the ones it needs.

- `src/content/main.js` (573 lines): Pluck content script entry point. · defines `alive`, `retire`, `loadSettings`, `ingest`, `flushQueue`, `scanEmbeddedJson`, `completePost`, `resolve`
- `src/popup/popup.js` (209 lines) · defines `el`, `summary`, `setStatus`, `openTool`, `renderSite`, `renderRecent`, `checkSiteAccess`, `$`
- `src/shared/util.js` (254 lines): Pluck shared helpers. · defines `parseJsonLoose`, `walk`, `pickLargest`, `extFromUrl`, `assetKey`, `sanitizeSegment`, `pad2`, `formatDate`
- `src/popup/popup.css` (93 lines)
- `src/popup/popup.html` (112 lines)
- `manifest.json` (116 lines)
- `package.json` (18 lines)
- `src/content/panel.js` (989 lines): Bulk tools panel: "Download everything" and "Delete my content". · defines `open`, `build`, `close`, `renderDownload`, `onBatchProgress`, `renderDelete`, `scanMatches`, `renderPreview`
- `src/content/bulk/delete.js` (772 lines): Bulk delete for the signed-in user's OWN content. · defines `xMe`, `xArticles`, `xInfo`, `siteSaysSlowDown`, `igMe`, `igGridLinks`, `igTilePinned`, `igTileViews`
- `docs/index.html` (172 lines)
- `src/shared/parsers/meta.js` (203 lines): Parser for Instagram and Threads media objects. · defines `bestImage`, `bestVideo`, `itemFromNode`, `childrenOf`, `captionOf`, `authorOf`, `looksLikeMedia`, `postFromNode` · imports `src/shared/util.js`
- `src/shared/parsers/x.js` (191 lines): Parser for X (Twitter) tweets. · defines `originalPhotoUrl`, `bestVariant`, `itemFromMedia`, `screenNameOf`, `tweetView`, `postFromGraphql`, `postFromSyndication`, `extractPosts` · imports `src/shared/util.js`
- `README.md` (127 lines): Pluck – Instagram Reels & Twitter Video Downloader
- `STORE_LISTING.md` (112 lines): Chrome Web Store listing (copy and paste)
- `src/shared/parsers/linkedin.js` (96 lines): Parser for LinkedIn video data. · defines `assetIdFromUrl`, `streamsFrom`, `thumbFrom`, `extractPosts`, `parseDataSources` · imports `src/shared/util.js`
- `src/content/ui.js` (246 lines): The floating download button, its menu and the small toast messages. · defines `ensure`, `setRate`, `showAt`, `setLabel`, `setState`, `hide`, `isVisible`, `containsPoint`
- `src/background/downloads.js` (269 lines): Download manager for the background worker. · defines `loadTracked`, `persistTracked`, `addHistory`, `isAllowedMediaUrl`, `filenameFor`, `makeEntry`, `shortPath`, `notifyTab`
- `src/page/hook.js` (198 lines): Runs in the page's own JavaScript world at document_start. · defines `fiberOf`, `collect`, `isRelevantUrl`, `hasMarker`, `emit`
- `src/content/bulk/collect.js` (160 lines): Bulk download: find everything on a profile, story or highlight. · defines `detect`, `select`, `matching`, `walkStories`, `collect`, `lc`, `report`
- `src/options/options.js` (176 lines) · defines `flashSaved`, `preview`, `loadSettings`, `formatBytes`, `renderHistory`, `loadHistory`, `loadDeleteLog`, `$`
- `src/content/sites/common.js` (175 lines): Helpers shared by the site adapters. · defines `findIdNear`, `bestImgSrc`, `directVideoSrc`, `isOpaque`, `openDialog`, `mediaAtPoint`, `probe`, `bestProbedVideo`
- `src/welcome/welcome.css` (72 lines)
- `src/content/bulk/automation.js` (172 lines): Small, careful page-automation helpers used by the bulk tools. · defines `waitFor`, `realClick`, `pointerClick`, `buttonByText`, `pressEscape`, `autoScroll`, `createSignal`, `sleep`
- `src/content/sites/linkedin.js` (150 lines): LinkedIn adapter: feed videos and images. · defines `postContainer`, `urnOf`, `authorOf`, `pageUrn`, `contextFor`, `pageContext`, `fromStore`, `fallback`
- `src/options/options.html` (107 lines)
- `src/options/options.css` (69 lines)
- `src/content/sites/instagram.js` (153 lines): Instagram adapter: posts, reels, carousels, stories and highlights. · defines `storyFromUrl`, `postIdFromUrl`, `authorNear`, `contextFor`, `pageContext`, `igApi`, `fetchPost`, `fallback`
- `src/welcome/welcome.html` (93 lines)
- `src/content/store.js` (146 lines): In-page memory of every post Pluck has seen on this tab. · defines `keyOf`, `indexAssets`, `better`, `add`, `get`, `findByUrl`, `all`, `addReel`
- `src/content/sites/x.js` (124 lines): X (Twitter) adapter: photos at original size, videos and GIFs at the best bitrate. · defines `tweetIdOf`, `pageTweet`, `contextFor`, `pageContext`, `fallback`, `domPost`, `accepts`
- `src/background/sw.js` (121 lines): Pluck background service worker. · defines `getSettings`, `xSyndication`, `sendToActiveTab`
- `src/content/sites/threads.js` (98 lines): Threads adapter (threads.com, formerly threads.net). · defines `authorNear`, `contextFor`, `pageId`, `pageContext`, `fallback`, `domPost`, `accepts`
- `scripts/package.mjs` (59 lines): Builds the store packages from one codebase: · defines `firefoxManifest`
- `src/shared/theme.css` (51 lines)
- `scripts/build-live-bundle.mjs` (37 lines): Builds one script that can be pasted into a live page (DevTools console) · defines `strip`
- `scripts/check.mjs` (30 lines): Quick static checks: every file the manifest names exists, and every · defines `walk`
- `src/welcome/welcome.js` (7 lines)
- `src/popup/support.js` (3 lines): Where "Report a bug" emails go.
- `tests/e2e/run_e2e.py` (845 lines): End-to-end test: loads the real unpacked extension into Chrome and drives it · defines `embed_page`, `respond`, `ig_pk`, `ig_reset`, `ig_pk_known`, `ig_api`, `log_message`, `start_server`
- `docs/privacy.html` (39 lines)
- `docs/llms.txt` (17 lines): Pluck – Instagram Reels & Twitter Video Downloader
- `docs/robots.txt` (5 lines)
- `tests/unit/parsers.test.js` (193 lines) · defines `fixture` · imports `src/shared/util.js`, `src/shared/parsers/meta.js`, `src/shared/parsers/x.js`, `src/shared/parsers/linkedin.js`
- `tests/unit/bulk.test.js` (96 lines) · defines `fixture` · imports `src/shared/util.js`, `src/shared/parsers/meta.js`, `src/shared/parsers/x.js`
- `tests/unit/util.test.js` (61 lines) · imports `src/shared/util.js`
