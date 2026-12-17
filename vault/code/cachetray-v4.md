---
project: "cachetray-v4"
tags: ["code-map"]
files: 83
raw_tokens: 206803
---

# cachetray_v4: code map

Project card: [[cachetray-v4]]. The most important files first. Reading all 83 files would cost about 206803 tokens; this page lets an AI open only the ones it needs.

- `popup.css` (2621 lines): ::before,
- `popup.js` (2224 lines) · defines `getImageObjectUrl`, `generateThumb`, `revokeImgCache`, `applyCollectionState`, `imgDbDeleteIfUnreferenced`, `isLightTheme`, `linkDisplayName`, `saveData`
- `transfer-worker/src/index.js` (484 lines) · defines `newPairCode`, `normalizePairCode`, `cors`, `bodyJson`, `authenticate`, `pairingCount`, `canUsePhone`, `pairedMacs` · imports `transfer-worker/src/plans.js`, `transfer-worker/src/billing.js`
- `background.js` (716 lines) · defines `seedDemoData`, `loadData`, `saveData`, `compressImageDataUrl`, `imageNameFromTab`, `enqueueSave`, `addStoredNote`, `ensureOffscreenDocument`
- `cachetraywebsite/index.html` (3378 lines)
- `popup.html` (268 lines)
- `mobile/src/App.js` (200 lines) · defines `App`, `login`, `save`, `addClip`, `logout` · imports `mobile/src/firebase.js`, `mobile/src/cachetrayStore.js`, `mobile/src/model.js`, `mobile/src/config.js`
- `cachetraywebsite/blog/index.html` (113 lines)
- `manifest.json` (71 lines)
- `mobile/index.js` (5 lines) · imports `mobile/src/App.js`
- `content-script.js` (990 lines) · defines `onFocusIn`, `normalizeClipboardText`, `toComparisonKey`, `imageQuickHash`, `syncLastStoredFromQuicknotesValue`, `loadLastStored`, `showCaptureToast`, `sendCopiedText`
- `qr-code.js` (4 lines)
- `mobile/package.json` (24 lines)
- `transfer-worker/package.json` (20 lines)
- `cloud-sync.js` (217 lines): exported CacheTrayCloud · defines `configured`, `randomId`, `byteLength`, `sanitizeForCloud`, `hasSyncableContent`, `chooseSyncDirection`, `mergeCloudWithLocalImages`, `authBase`
- `transfer-ui.js` (293 lines): exported CacheTrayTransferUI · defines `error`, `close`, `call`, `refresh`, `refreshState`, `displayQr`, `showQr`, `showPendingQrOrStart`
- `transfer-worker/src/billing.js` (182 lines) · defines `dodo`, `verifyWebhook`, `effectiveDevice`, `billingSummary`, `applySubscription`, `webhook`, `checkout`, `portal` · imports `transfer-worker/src/plans.js`
- `cachetraywebsite/received.js` (736 lines) · defines `setSection`, `setTabCount`, `updatePairingStatus`, `connectionUnavailable`, `renderConnections`, `showError`, `notify`, `updatePairCode`
- `mobile/src/model.js` (39 lines) · defines `addTextClip`, `deleteClip`, `emptyState`
- `shared.js` (339 lines): CacheTray – Shared utilities · defines `openImageDb`, `imgDbStore`, `imgDbGet`, `imgDbGetRetry`, `imgDbDelete`, `imgDbDeleteIfUnreferenced`, `normalizeStoredData`, `looksLikeUrl`
- `transfer-controller.js` (260 lines): exported CacheTrayTransfer · defines `serialized`, `configured`, `api`, `devices`, `senderIdentity`, `saveSender`, `accountStatus`, `pair`
- `billing-ui.js` (153 lines) · defines `call`, `render`, `load`, `open`, `action`, `byId`, `close`
- `sidebar.html` (170 lines)
- `collection-store.js` (155 lines): Shared collection patches. Only the background worker commits collection metadata. · defines `normalize`, `fields`, `changed`, `mapWorkspaces`, `diff`, `applyFields`, `apply`, `Client`
- `transfer-worker/src/plans.js` (40 lines) · defines `limits`, `selectClips`, `imageUsage`, `reserveImage`, `positive`
- `offscreen.js` (183 lines) · defines `blobToDataUrl`, `imageHash`, `textHash`, `inferTextFromHtml`, `execCommandPasteRead`, `readClipboardPayload`, `readClipboardPayloadLocked`, `pollClipboard`
- `README.md` (113 lines)
- `cloud-controller.js` (143 lines): exported CacheTrayCloudController · defines `getStored`, `setStatus`, `getAuth`, `validAuth`, `deviceId`, `status`, `launchGoogleSignIn`, `signIn`
- `mobile/src/firebase.js` (30 lines) · imports `mobile/src/config.js`
- `mobile/src/config.js` (26 lines): These are public application identifiers, not secrets. Use the same Firebase
- `cloud-ui.js` (98 lines) · defines `message`, `relativeTime`, `setHidden`, `render`, `refresh`, `run`, `byId`
- `image-health.js` (57 lines) · defines `mb`
- `injected.js` (98 lines) · defines `isDoubleClickCapture`, `blobToBase64`, `postToContentScript`
- `generate-icons.html` (58 lines)
- `image-health.html` (29 lines)
- `SHARE_PACKAGE_README.txt` (16 lines)
- `firebase-config.js` (19 lines): CacheTray cloud-sync configuration.
- `sidebar.css` (32 lines): Sidebar panel overrides — applied on top of popup.css
- `cachetraywebsite/privacy.html` (317 lines)
- `offscreen.html` (12 lines)
- `transfer-config.js` (3 lines): Set this to the deployed transfer Worker URL. No R2 credentials belong in the extension.
- `QR_CODE_LICENSE.txt` (4 lines)
- `theme-boot.js` (6 lines)
- `cachetraywebsite/blog/clipboard-manager-ai-workflows.html` (220 lines)
- `cachetraywebsite/blog/send-code-snippets-to-ai.html` (213 lines)
- `cachetraywebsite/received.css` (154 lines)
- `cachetraywebsite/blog/best-ai-clipboard-extension.html` (220 lines)
- `cachetraywebsite/blog/collect-research-links-for-claude.html` (187 lines)
- `cachetraywebsite/blog/send-screenshots-to-chatgpt.html` (173 lines)
- `mobile/src/cachetrayStore.js` (37 lines) · defines `loadCachedState`, `watchCloudState`, `writeCloudState`, `cacheKey` · imports `mobile/src/firebase.js`, `mobile/src/model.js`
- `cachetraywebsite/received.html` (71 lines)
- `scripts/package-extension.cjs` (40 lines)
- `cachetraywebsite/support.html` (32 lines)
- `scripts/prepare-pages.cjs` (21 lines) · defines `copy`
- `cachetraywebsite/sw.js` (18 lines)
- `cachetraywebsite/billing-return.html` (8 lines)
- `cachetraywebsite/404.html` (3 lines)
- `cachetraywebsite/transfer-config.js` (3 lines): Same deployed Worker URL as the extension's transfer-config.js.
- `cachetraywebsite/robots.txt` (5 lines)
- `transfer-worker/tools/qr-entry.js` (4 lines)
