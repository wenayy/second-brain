---
project: "buy1minute"
tags: ["code-map"]
files: 109
raw_tokens: 95319
---

# vinext-starter: code map

Project card: [[buy1minute]]. The most important files first. Reading all 109 files would cost about 95319 tokens; this page lets an AI open only the ones it needs.

- `db/index.ts` (14 lines) · defines `getDb` · imports `db/schema.ts`
- `app/lib/seed-data.ts` (75 lines): Demo brands use real domains so the auto-fetched favicon renders in previews. · defines `rand`, `getMinuteState` · imports `app/lib/pricing.ts`, `app/lib/time.ts`, `app/lib/types.ts`
- `redesign/app/lib/security.ts` (184 lines): Security & defensive validation utilities for Buy1Minute. · defines `validateAndNormalizeUrl`, `isBlockedSSRFHost`, `sanitizeText`, `validateSocialHandle`, `validateEmail`, `computeVisitorHash`
- `redesign/app/lib/seed-data.ts` (47 lines) · defines `getMinuteState` · imports `redesign/app/lib/pricing.ts`, `redesign/app/lib/time.ts`, `redesign/app/lib/types.ts`
- `app/lib/live-db.ts` (69 lines) · defines `getDatabaseMinute`, `getDatabaseOwners`, `databaseBinding`, `Database` · imports `app/lib/types.ts`
- `redesign/app/lib/pricing.ts` (56 lines) · defines `getPricingRule`, `getCheckoutTotal`, `formatPrice`, `parseDollarAmountToCents` · imports `redesign/app/lib/types.ts`
- `vite.config.ts` (70 lines)
- `app/lib/pricing.ts` (54 lines) · defines `getPricingRule`, `getCheckoutTotal`, `formatPrice`, `parseDollarAmountToCents` · imports `app/lib/types.ts`
- `redesign/app/lib/time.ts` (69 lines) · defines `minuteIndexFromDate`, `minuteIndexToTime`, `minuteIndexToSlug`, `parseMinuteSlug`, `timeAgo`, `formatLocalTime`, `formatUtcDetailed`
- `redesign/app/components/SiteHeader.tsx` (50 lines) · defines `SiteHeader`
- `redesign/worker/index.ts` (51 lines): Cloudflare Worker entry point for the vinext-starter template. · defines `Env`, `ExecutionContext`
- `worker/index.ts` (51 lines): Cloudflare Worker entry point for the vinext-starter template. · defines `Env`, `ExecutionContext`
- `app/lib/time.ts` (60 lines) · defines `minuteIndexFromDate`, `minuteIndexToTime`, `minuteIndexToSlug`, `parseMinuteSlug`, `timeAgo`, `formatLocalTime`
- `package.json` (50 lines)
- `redesign/app/components/BrandIcon.tsx` (53 lines) · defines `BrandIcon`, `BrandIconProps` · imports `redesign/app/lib/favicon.ts`
- `app/components/BrandIcon.tsx` (46 lines): Renders a brand favicon fetched from its website URL, walking a list of · defines `BrandIcon` · imports `app/lib/favicon.ts`
- `redesign/app/lib/types.ts` (48 lines) · defines `PricingType`, `PricingRule`, `Product`, `OwnedMinute`, `MinuteState`, `ReportPayload`
- `app/lib/types.ts` (42 lines) · defines `PricingType`, `PricingRule`, `Product`, `OwnedMinute`, `MinuteState`
- `redesign/app/components/SiteFooter.tsx` (23 lines) · defines `SiteFooter`
- `tsconfig.json` (30 lines)
- `app/components/SiteHeader.tsx` (16 lines) · defines `SiteHeader`
- `redesign/db/index.ts` (14 lines) · defines `getDb` · imports `redesign/db/schema.ts`
- `app/components/SiteFooter.tsx` (13 lines) · defines `SiteFooter`
- `app/globals.css` (519 lines)
- `app/lib/favicon.ts` (89 lines): Resolve a brand's favicon straight from the website URL the owner entered. · defines `origin`, `displayHost`, `faviconSources`, `faviconUrl`, `hslToHex`, `readableTextColor`, `colorFromString`, `channel`
- `redesign/app/lib/favicon.ts` (55 lines): Resolves safe, high-resolution favicon URLs for a brand website. · defines `getSafeOrigin`, `displayHost`, `faviconSources`, `readableTextColor` · imports `redesign/app/lib/security.ts`
- `redesign/vite.config.ts` (70 lines)
- `redesign/package.json` (48 lines)
- `redesign/tsconfig.json` (28 lines)
- `redesign/app/lib/live-db.ts` (80 lines) · defines `getDatabaseMinute`, `databaseBinding`, `Database` · imports `redesign/app/lib/types.ts`, `redesign/app/lib/security.ts`
- `redesign/app/lib/categories.ts` (34 lines) · defines `CategoryOption`
- `app/lib/categories.ts` (5 lines)
- `redesign/app/components/LiveHomepage.tsx` (434 lines) · defines `sendEvent`, `LiveHomepage`, `tick` · imports `redesign/app/components/LogoMark.tsx`, `redesign/app/components/ProductVisual.tsx`, `redesign/app/components/SiteHeader.tsx`, `redesign/app/components/SiteFooter.tsx`, `redesign/app/lib/pricing.ts`, `redesign/app/lib/seed-data.ts`
- `app/components/LiveHomepage.tsx` (347 lines) · defines `sendEvent`, `LiveHomepage`, `ClockRail`, `OwnedTakeover`, `FeaturedTakeover`, `UpcomingMinutes`, `HomeLeaderboard`, `tick` · imports `app/components/LogoMark.tsx`, `app/components/ProductVisual.tsx`, `app/components/SiteHeader.tsx`, `app/lib/pricing.ts`, `app/lib/seed-data.ts`, `app/lib/time.ts`
- `redesign/app/globals.css` (724 lines)
- `app/components/LogoMark.tsx` (42 lines): Brand favicon on the shared theme chip, with initials fallback. · defines `LogoMark`, `move`, `reset` · imports `app/components/BrandIcon.tsx`, `app/lib/types.ts`
- `redesign/app/components/LogoMark.tsx` (21 lines) · defines `LogoMark` · imports `redesign/app/components/BrandIcon.tsx`, `redesign/app/lib/types.ts`
- `README.md` (101 lines): vinext-starter
- `redesign/app/components/BuyConfigurator.tsx` (215 lines) · defines `BuyConfigurator`, `nudgeBid`, `beginCheckout` · imports `redesign/app/lib/pricing.ts`, `redesign/app/lib/time.ts`
- `eslint.config.mjs` (42 lines)
- `cloudflare-env.d.ts` (33 lines) · defines `D1PreparedStatement`, `D1Database`, `Fetcher`, `R2Bucket`
- `redesign/app/components/SetupForm.tsx` (233 lines) · defines `SetupForm`, `updateField`, `FormState` · imports `redesign/app/components/BrandIcon.tsx`, `redesign/app/lib/favicon.ts`, `redesign/app/lib/time.ts`, `redesign/app/lib/categories.ts`
- `next-env.d.ts` (6 lines): NOTE: This file should not be edited
- `drizzle.config.ts` (8 lines)
- `next.config.ts` (8 lines)
- `postcss.config.mjs` (8 lines)
- `redesign/app/components/LeaderboardTable.tsx` (176 lines) · defines `LeaderboardTable`, `SortKey` · imports `redesign/app/components/BrandIcon.tsx`, `redesign/app/lib/favicon.ts`, `redesign/app/lib/pricing.ts`, `redesign/app/lib/time.ts`, `redesign/app/lib/types.ts`, `redesign/app/lib/categories.ts`
- `app/components/ExploreGrid.tsx` (144 lines) · defines `ExploreGrid`, `HourRow`, `tick`, `Filter` · imports `app/components/BrandIcon.tsx`, `app/lib/pricing.ts`, `app/lib/seed-data.ts`, `app/lib/time.ts`, `app/lib/types.ts`
- `app/components/SetupForm.tsx` (100 lines) · defines `SetupForm`, `updateField`, `FormState` · imports `app/components/BrandIcon.tsx`, `app/lib/favicon.ts`, `app/lib/time.ts`, `app/lib/categories.ts`
- `redesign/app/components/ExploreGrid.tsx` (148 lines) · defines `ExploreGrid`, `tick`, `Filter` · imports `redesign/app/components/BrandIcon.tsx`, `redesign/app/lib/pricing.ts`, `redesign/app/lib/seed-data.ts`, `redesign/app/lib/time.ts`, `redesign/app/lib/types.ts`
- `redesign/db/schema.ts` (131 lines)
- `app/components/BuyConfigurator.tsx` (110 lines) · defines `BuyConfigurator`, `nudgeBid`, `beginCheckout` · imports `app/lib/pricing.ts`, `app/lib/time.ts`
- `db/schema.ts` (115 lines)
- `app/components/LeaderboardTable.tsx` (108 lines) · defines `LeaderboardTable`, `SortKey` · imports `app/components/BrandIcon.tsx`, `app/lib/favicon.ts`, `app/lib/pricing.ts`, `app/lib/time.ts`, `app/lib/types.ts`, `app/lib/categories.ts`
- `app/lib/dodo.ts` (100 lines) · defines `apiBase`, `fetchDodo`, `isDynamicProduct`, `getOrCreateDynamicProduct`, `dodoCheckoutBase`, `DodoEnvironment`, `DodoProduct`
- `redesign/app/lib/dodo.ts` (100 lines) · defines `apiBase`, `fetchDodo`, `isDynamicProduct`, `getOrCreateDynamicProduct`, `dodoCheckoutBase`, `DodoEnvironment`, `DodoProduct`
- `redesign/app/components/ProductVisual.tsx` (73 lines) · defines `ProductVisual` · imports `redesign/app/lib/types.ts`, `redesign/app/components/BrandIcon.tsx`
- `app/components/ProductVisual.tsx` (27 lines) · defines `ProductVisual` · imports `app/lib/types.ts`, `app/components/BrandIcon.tsx`
- `app/components/MinuteCountdown.tsx` (26 lines) · defines `MinuteCountdown`, `tick` · imports `app/lib/time.ts`
- `redesign/app/api/checkout/route.ts` (208 lines) · defines `validSingleMinuteSelection`, `planCheckout`, `POST`, `CheckoutPlan` · imports `redesign/app/lib/dodo.ts`, `redesign/app/lib/pricing.ts`, `redesign/app/lib/seed-data.ts`, `redesign/app/lib/live-db.ts`, `redesign/app/lib/time.ts`, `redesign/app/lib/security.ts`
