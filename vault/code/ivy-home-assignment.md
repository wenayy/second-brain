---
project: "ivy-home-assignment"
tags: ["code-map"]
files: 33
raw_tokens: 30400
---

# Ivy Lens: code map

Project card: [[ivy-home-assignment]]. The most important files first. Reading all 33 files would cost about 30400 tokens; this page lets an AI open only the ones it needs.

- `lib/client-api.js` (73 lines) · defines `readStoredSession`, `storeSession`, `clearStoredSession`, `refreshSession`, `apiFetch`, `apiJson`, `request`
- `package.json` (23 lines)
- `next.config.mjs` (8 lines): @type {import('next').NextConfig}
- `lib/data-rules.js` (37 lines) · defines `listingCarpetAreaSqft`, `listingSuperAreaSqft`, `projectPriceInr`, `rentalDepositInr`, `canonicalPropertyName`, `numericListingSequence`
- `lib/format.js` (22 lines) · defines `formatInr`, `formatNumber`, `titleCase`, `formatDate`
- `components/catalog-view.jsx` (112 lines) · defines `CatalogView`, `apply`, `reset` · imports `lib/client-api.js`, `lib/format.js`, `components/catalog-card.jsx`
- `AUDIT_AND_REASONING.md` (213 lines): Ivy Homes challenge: audit, reasoning, and implementation notes
- `components/catalog-card.jsx` (78 lines) · defines `CardVisual`, `ListingCard`, `RentalCard`, `ProjectCard` · imports `lib/format.js`, `components/save-button.jsx`
- `lib/server-data.js` (141 lines) · defines `upstreamPage`, `fetchAll`, `getCollection`, `median`, `invalidListing`, `normalizeListings`, `normalizeRentals`, `normalizeProjects` · imports `lib/data-rules.js`
- `components/save-button.jsx` (55 lines) · defines `SaveButton`, `toggle` · imports `lib/client-api.js`
- `components/session-context.jsx` (56 lines) · defines `SessionProvider`, `useSession` · imports `lib/client-api.js`
- `README.md` (69 lines): Ivy Lens
- `AGENTS.md` (10 lines)
- `postcss.config.mjs` (6 lines)
- `CLAUDE.md` (2 lines)
- `scripts/analyze-data.mjs` (405 lines) · defines `median`, `relativeDifference`, `samePhysicalProperty` · imports `lib/data-rules.js`
- `components/app-shell.jsx` (73 lines) · defines `Shell`, `AppShell` · imports `components/session-context.jsx`
- `app/globals.css` (48 lines)
- `app/(workspace)/listings/[id]/page.jsx` (79 lines) · defines `ListingDetailPage` · imports `lib/client-api.js`, `lib/data-rules.js`, `lib/format.js`, `components/save-button.jsx`
- `app/(workspace)/insights/page.jsx` (42 lines) · defines `InsightsPage` · imports `lib/client-api.js`, `lib/format.js`
- `app/login/page.jsx` (89 lines) · defines `LoginForm`, `submit`, `LoginPage` · imports `components/session-context.jsx`
- `scripts/probe-api.mjs` (117 lines) · defines `call`, `collectionSummary`
- `app/api/catalog/route.js` (85 lines) · defines `compare`, `GET` · imports `lib/server-data.js`
- `app/api/ivy/[...path]/route.js` (97 lines) · defines `clientIp`, `verifyTurnstile`, `proxy`
- `app/api/insights/route.js` (57 lines) · defines `median`, `GET` · imports `lib/server-data.js`
- `app/(workspace)/saved/page.jsx` (36 lines) · defines `SavedPage`, `load` · imports `lib/client-api.js`, `lib/data-rules.js`, `components/catalog-card.jsx`
- `scripts/fetch-data.mjs` (73 lines) · defines `request`, `fetchCollection`
- `app/layout.js` (16 lines) · defines `RootLayout` · imports `app/globals.css`
- `app/(workspace)/listings/page.jsx` (5 lines) · defines `ListingsPage` · imports `components/catalog-view.jsx`
- `app/(workspace)/projects/page.jsx` (4 lines) · defines `ProjectsPage` · imports `components/catalog-view.jsx`
- `app/(workspace)/rentals/page.jsx` (5 lines) · defines `RentalsPage` · imports `components/catalog-view.jsx`
- `app/(workspace)/layout.js` (7 lines) · defines `WorkspaceLayout` · imports `components/app-shell.jsx`
- `app/page.js` (7 lines) · defines `Home`
