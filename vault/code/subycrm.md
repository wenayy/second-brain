---
project: "subycrm"
tags: ["code-map"]
files: 193
raw_tokens: 327752
---

# subyCRM: code map

Project card: [[subycrm]]. The most important files first. Reading all 193 files would cost about 327752 tokens; this page lets an AI open only the ones it needs.

- `src/server/services/inbox.service.ts` (717 lines) · defines `parseMediaMarkdown` · imports `src/server/lib/prisma.ts`, `src/server/services/sse.service.ts`
- `src/server/index.ts` (703 lines) · defines `gracefulShutdown`, `stripHtml` · imports `src/server/lib/auth.ts`, `src/server/middlewares/error.ts`, `src/server/middlewares/auth.ts`, `src/server/routes/contact.routes.ts`, `src/server/routes/tag.routes.ts`, `src/server/routes/note.routes.ts`
- `src/server/services/beeper.service.ts` (1298 lines) · defines `getLocalApi`, `parseBeeperSender`, `profileUrl`, `stripHtml`, `mimeToExt`, `resolveQuoted`, `downloadBeeperMedia`, `run` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/services/sse.service.ts`, `src/server/lib/encryption.ts`, `src/server/services/dedup.service.ts`, `src/server/lib/cache.ts`
- `src/server/services/whatsapp.service.ts` (1485 lines): Memory cache of WhatsApp message IDs sent from this CRM instance to avoid duplicates · defines `persistAllFilesToDb`, `schedulePersist`, `flushWhatsAppSessions`, `useRobustMultiFileAuthState`, `getSession`, `loadLidMap`, `saveLidMap`, `ingestContacts` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/services/sse.service.ts`, `src/server/lib/encryption.ts`
- `src/lib/api.ts` (553 lines) · defines `apiFetch`, `pollJob`, `EnrichResult`, `AlertApi`, `InboxMessageApi`, `InboxConversationApi`, `VoiceCaptureApi`, `GmailThreadApi` · imports `src/lib/types.ts`
- `src/server/services/telegram-bot.service.ts` (431 lines): Use global to survive hot-reloads in dev (prevents 409 Conflict) · defines `getOpenAI`, `getLinkedUser`, `transcribe`, `parseIntent`, `getUserIdForChat`, `parseDueDate`, `fmtDue`, `processVoiceCapture` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/services/dedup.service.ts`
- `src/server/services/discord.service.ts` (465 lines) · defines `signState`, `verifyState`, `findContactForDiscord`, `startBot`, `syncDMHistory`, `syncGuildHistory`, `triggerImport` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/lib/encryption.ts`
- `src/server/services/ai.service.ts` (332 lines) · defines `getOpenAI`, `sanitizeType`, `sanitizeDomain`, `ALERTS_CACHE_KEY`, `getPreferredChannel`, `daysSince`, `AlertItem`, `ClassifyResult` · imports `src/server/lib/prisma.ts`, `src/server/lib/cache.ts`
- `src/server/services/telegram-personal.service.ts` (966 lines) · defines `decryptSession`, `warmEntityCache`, `resolveNumericPeer`, `getTelegramLib`, `isSessionExpired`, `clearSession`, `findContactForTelegram`, `downloadTelegramMedia` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/lib/encryption.ts`, `src/server/lib/cache.ts`
- `src/server/services/slack.service.ts` (342 lines) · defines `buildState`, `verifyState`, `slackFetch`, `startSocket` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/lib/encryption.ts`, `src/server/lib/cache.ts`
- `src/lib/mock-contacts.ts` (280 lines) · defines `defaultPlatforms`, `platformsFor`, `interactionsFor`, `notesFor`, `computeStats`, `buildBriefing`, `daysAgo` · imports `src/lib/types.ts`, `src/lib/mock-companies.ts`
- `src/lib/types.ts` (126 lines) · defines `ContactType`, `ContactDomain`, `RelationshipStrength`, `PlatformType`, `ImportJobStatus`, `ImportSource`, `Contact`, `Platform`
- `src/lib/mock-companies.ts` (446 lines) · defines `contact`, `daysAgo` · imports `src/lib/types.ts`
- `src/server/lib/queues.ts` (57 lines) · defines `QueueName` · imports `src/server/lib/redis.ts`
- `package.json` (77 lines)
- `src/server/workers/index.ts` (61 lines) · defines `startAllWorkers`, `shutdownWorkers` · imports `src/server/workers/ai-classify.worker.ts`, `src/server/workers/ai-summary.worker.ts`, `src/server/workers/ai-prep.worker.ts`, `src/server/workers/voice-capture.worker.ts`, `src/server/workers/enrich-contact.worker.ts`, `src/server/workers/sequence-tick.worker.ts`
- `src/server/lib/encryption.ts` (36 lines) · defines `getKey`, `encrypt`, `decrypt`
- `docker-compose.yml` (65 lines)
- `src/server/lib/redis.ts` (30 lines)
- `src/server/services/sse.service.ts` (41 lines): Registry of active SSE clients · defines `registerSSEClient`, `removeSSEClient`, `broadcastInboxEvent`, `SSEEvent`
- `src/server/lib/cache.ts` (37 lines) · imports `src/server/lib/redis.ts`
- `tsconfig.json` (44 lines)
- `src/server/lib/prisma.ts` (18 lines) · defines `createPrismaClient`
- `HANDOFF.html` (777 lines)
- `src/app/(dashboard)/dashboard/contacts/[id]/contact-detail-view.tsx` (1091 lines) · defines `buildTimeline`, `extractHashtags`, `renderWithHashtags`, `relativeDate`, `InlineSelect`, `ContactDetailView`, `UnifiedTimeline`, `TimelineRow`
- `src/app/(dashboard)/dashboard/inbox/inbox-view.tsx` (1418 lines): Sent messages only in local state (not persisted) · defines `fmtAgo`, `initials`, `formatSenderId`, `renderMessageBody`, `InboxView`, `uploadFile`, `handleFileUpload`, `handlePaste`
- `src/app/(dashboard)/dashboard/settings/settings-view.tsx` (1199 lines) · defines `DiscordModal`, `XCookieModal`, `LinkedInCookieModal`, `TelegramPersonalModal`, `WhatsAppModal`, `BeeperModal`, `cacheKey`, `readCache` · imports `src/app/(dashboard)/dashboard/import/import-view.tsx`
- `src/server/services/gmail.service.ts` (388 lines): gmail.modify covers read + send + label changes. gmail.readonly is a subset of this · defines `oauthClient`, `buildState`, `verifyState`, `buildAuthUrl`, `exchangeCode`, `saveTokens`, `getStatus`, `authedClient` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/lib/encryption.ts`
- `PROJECT_EXPLAINED.md` (811 lines): Suby Contacts — Full Project Explanation
- `src/server/services/enrichment.service.ts` (563 lines) · defines `getOpenAI`, `serpSearch`, `aiGuessRealName`, `aiPickBestMatch`, `enrichCompanyDetails`, `SerpCandidate`, `SerpResult`, `AIMatch` · imports `src/server/lib/prisma.ts`, `src/server/services/ai.service.ts`, `src/server/lib/cache.ts`
- `src/server/services/dedup.service.ts` (282 lines) · defines `normalizePhone`, `levenshtein`, `findSimilarContact`, `deduplicateContacts`, `splitWronglyMergedContacts`, `mergeBeepDuplicates`, `mergeContacts`, `DeduplicateResult` · imports `src/server/lib/prisma.ts`
- `src/app/(dashboard)/dashboard/contacts/contacts-view.tsx` (840 lines) · defines `relativeDate`, `ContactsView`, `handleAddSubmit`, `toggleSelect`, `toggleSelectAll`, `clearSelection`, `onKey`, `handleBulkDelete`
- `src/app/(dashboard)/dashboard/import/import-view.tsx` (418 lines) · defines `relativeDate`, `downloadSampleCsv`, `ImportView`, `loadJobs`, `pollJob`, `handleBeeperImport`, `handleTelegramImport`, `handleSlackImport`
- `railway/mautrix-linkedin/Dockerfile` (7 lines)
- `railway/mautrix-twitter/Dockerfile` (7 lines)
- `src/server/services/x.service.ts` (369 lines) · defines `twitterFetch` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`
- `src/server/services/linkedin.service.ts` (324 lines) · defines `signState`, `verifyState` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`, `src/server/lib/encryption.ts`
- `src/server/services/contact.service.ts` (369 lines) · defines `normalizePlatformId` · imports `src/server/lib/prisma.ts`
- `src/server/import/beeper.ts` (375 lines) · defines `importFromBeeper`, `getBeeperEchoId`, `decryptEncryptedMessages`, `syncLocalMessagesForContacts`, `BeeperContact` · imports `src/server/lib/prisma.ts`, `src/server/services/inbox.service.ts`
- `ARCHITECTURE.md` (435 lines): Suby Contacts — Architecture & Engineering Deep Dive
- `src/app/(dashboard)/dashboard/prep/prep-view.tsx` (543 lines) · defines `hashColor`, `startOfWeek`, `addDays`, `fmtRange`, `fmtTime`, `initials`, `eventTone`, `PrepView`
- `src/app/(dashboard)/dashboard/dashboard-view.tsx` (430 lines) · defines `fmtTime`, `initials`, `greeting`, `BriefIcon`, `SectionHead`, `DashboardView`, `TodayCallRow`, `ReachOutRow`
- `src/app/(dashboard)/dashboard/network/network-view.tsx` (508 lines) · defines `initials`, `sectorOf`, `buildAllNodes`, `buildFocusedNodes`, `NetworkView`, `Sector`, `Filter`, `Node`
- `src/app/(dashboard)/dashboard/reminders/reminders-view.tsx` (447 lines) · defines `bucketOf`, `formatDue`, `initials`, `platformLink`, `lastChannel`, `RemindersView`, `ReminderCard`, `ContactModal`
- `src/server/workers/csv-import.worker.ts` (142 lines) · defines `startCsvImportWorker`, `CsvImportJobData` · imports `src/server/lib/redis.ts`, `src/server/lib/queues.ts`, `src/server/lib/prisma.ts`
- `src/app/(dashboard)/dashboard/companies/companies-view.tsx` (357 lines) · defines `favicon`, `initials`, `relativeDate`, `CompaniesView`, `CompanyDetailPanel`, `CategoryFilter`
- `src/app/(dashboard)/dashboard/sequences/sequences-view.tsx` (305 lines) · defines `initials`, `fmtWhen`, `SequencesView`, `NewSequenceForm`, `SequenceCard`, `StepRow`, `togglePause`, `removeSeq`
- `src/app/(dashboard)/dashboard/voice/voice-view.tsx` (304 lines) · defines `fmtAgo`, `fmtDue`, `initials`, `fakeWave`, `VoiceView`, `CaptureRow`, `runSimulation`
- `src/server/lib/auth.ts` (61 lines) · imports `src/server/lib/prisma.ts`
- `src/app/globals.css` (324 lines)
- `src/app/(dashboard)/dashboard/pipeline/pipeline-view.tsx` (301 lines) · defines `initials`, `fmtVolume`, `daysSince`, `PipelineView`, `NewDealForm`, `DealCard`, `moveDeal`, `addDeal`
- `src/app/(dashboard)/dashboard/companies/[id]/company-detail-view.tsx` (215 lines) · defines `relativeDate`, `CompanyDetailView`, `applyCompany`, `handleSave`
- `src/server/routes/contact.routes.ts` (292 lines) · defines `clearCache`, `normalizePlatformId` · imports `src/server/services/contact.service.ts`, `src/server/services/enrichment.service.ts`, `src/server/lib/queues.ts`, `src/server/lib/prisma.ts`, `src/server/lib/cache.ts`
- `next.config.ts` (29 lines)
- `src/server/services/calendar.service.ts` (246 lines) · defines `oauthClient`, `buildState`, `verifyState`, `buildAuthUrl`, `exchangeCode`, `saveTokens`, `getStatus`, `authedClient` · imports `src/server/lib/prisma.ts`, `src/server/lib/encryption.ts`
- `scratch6.ts` (32 lines) · defines `run`
- `scratch9.ts` (21 lines) · defines `run`
- `scratch11.ts` (19 lines) · defines `run`
- `scratch.ts` (20 lines) · defines `run`
- `scratch14.ts` (20 lines) · defines `run`
