---
project: "reimburser"
tags: ["code-map"]
files: 91
raw_tokens: 92187
---

# Reimburser: code map

Project card: [[reimburser]]. The most important files first. Reading all 91 files would cost about 92187 tokens; this page lets an AI open only the ones it needs.

- `android/app/src/main/java/in/reimburser/capture/App.kt` (34 lines): Runs when the app process starts: sets up the notification channel and · defines `App`
- `package.json` (34 lines)
- `tsconfig.json` (35 lines)
- `lib/types.ts` (142 lines) · defines `PaymentMethodType`, `PaymentMethod`, `ExpenseStatus`, `Expense`, `ReimbursementStatus`, `Reimbursement`, `Creator`, `PublicSupport`
- `components/ReimburseModal.tsx` (548 lines) · defines `ReimburseModal`, `copy`, `pickProof`, `markPaid`
- `lib/merchants.ts` (209 lines) · defines `resolveMerchant`, `logoUrl`, `MerchantInfo`
- `README.md` (97 lines): Reimburser — MVP
- `components/dashboard/ExpenseManager.tsx` (643 lines) · defines `ExpenseManager`, `TemplateChip`, `ExpenseRow`, `IconBtn`, `Modal`, `AddExpenseModal`, `onPhotoPicked`, `EditExpenseModal`
- `components/MerchantLogo.tsx` (60 lines) · defines `MerchantLogo`
- `components/Reveal.tsx` (47 lines): Fades + lifts children in when they scroll into view (once). · defines `Reveal`
- `lib/store.ts` (302 lines): Lazy init so `next build` doesn't crash before DATABASE_URL is provisioned. · defines `sql`, `uid`, `getCreatorByUsername`, `getCreatorByAuthId`, `getCreatorById`, `getCreatorByDeviceKey`, `getCreatorByMobileToken`, `listCreators` · imports `lib/types.ts`
- `components/dashboard/SettingsPanel.tsx` (544 lines) · defines `SettingsPanel`, `copyLink`, `UsernameForm`, `AddMethodForm`, `ProfileCard`, `handleRemovePhoto`, `PrefRow`, `Toggle`
- `next.config.ts` (46 lines)
- `auth.ts` (34 lines): JWT sessions, no database adapter: the creators table is our only user · defines `Session`
- `app/actions.ts` (543 lines) · defines `revalidateAll`, `requireCreator`, `addExpense`, `useTemplate`, `deleteTemplate`, `setExpenseStatus`, `updateExpense`, `deleteExpense`
- `components/PublicExpenseCard.tsx` (210 lines) · defines `PublicExpenseCard` · imports `components/MerchantLogo.tsx`, `components/ui.tsx`, `components/ReimburseModal.tsx`
- `eslint.config.mjs` (19 lines)
- `AGENTS.md` (6 lines)
- `postcss.config.mjs` (8 lines)
- `CLAUDE.md` (2 lines)
- `components/Leaderboard.tsx` (103 lines) · defines `topFor`, `Leaderboard`, `LeaderboardEntry`, `Period`
- `app/page.tsx` (296 lines) · defines `Landing`
- `app/globals.css` (159 lines)
- `components/ExpenseFeed.tsx` (86 lines) · defines `dayLabel`, `ExpenseFeed` · imports `components/PublicExpenseCard.tsx`, `components/Reveal.tsx`
- `components/ui.tsx` (57 lines) · defines `Card`, `ProgressBar`, `StatusPill`, `StatusBadge`
- `components/auth/OAuthButtons.tsx` (51 lines) · defines `GoogleIcon`, `XIcon`, `OAuthButtons`
- `components/auth/OnboardingWizard.tsx` (292 lines) · defines `OnboardingWizard`, `isComplete`, `setField`
- `components/dashboard/ReimbursementList.tsx` (286 lines) · defines `ReimbursementList`, `ProofImage`, `GiftCode`, `Row`, `filtered`, `RTab`
- `app/[username]/page.tsx` (231 lines) · defines `PublicPage`
- `components/dashboard/DashboardNav.tsx` (214 lines) · defines `DashboardNav`, `sharePage`, `badgeCount`
- `scripts/db-setup.mjs` (176 lines): One-time database setup: creates the schema and seeds the /riya demo page · defines `hoursAgo`, `mk`
- `lib/bank-alert.ts` (184 lines): Turns a raw bank/UPI debit alert into a clean, human-readable expense — · defines `upiAppLogo`, `classifyRecipient`, `parseBankAlert`, `titleCase`, `formatInr`, `ParsedAlert`, `Recipient` · imports `lib/merchants.ts`
- `components/FeedbackForm.tsx` (203 lines) · defines `emailOwner`, `FeedbackForm`, `onShotPicked`, `handleSubmit`
- `lib/payments.ts` (184 lines) · defines `composeMethod`, `giftCodeWarning`, `pendingAllowance`, `minContribution`, `approxUsd`, `upiDeepLink`, `PaymentField` · imports `lib/types.ts`
- `app/dashboard/page.tsx` (157 lines) · defines `Overview`
- `app/terms/page.tsx` (122 lines) · defines `Terms`
- `app/privacy/page.tsx` (109 lines) · defines `Privacy`
- `components/dashboard/InstallAppCard.tsx` (112 lines) · defines `InstallAppCard`, `onPrompt`, `onInstalled`, `BeforeInstallPromptEvent`
- `app/auth/actions.ts` (109 lines) · defines `logout`, `completeOnboarding`, `AuthState`
- `components/HeroPreview.tsx` (85 lines): Static, pixel-real mock of the product for the landing hero — same visual · defines `HeroPreview` · imports `components/MerchantLogo.tsx`, `components/Reveal.tsx`
- `app/dashboard/admin/page.tsx` (102 lines) · defines `AdminStats`, `signedUpSince`
- `components/auth/AuthScreen.tsx` (104 lines) · defines `AuthScreen` · imports `components/auth/OAuthButtons.tsx`
- `app/api/device/expenses/route.ts` (89 lines) · defines `POST`
- `android/app/src/main/java/in/reimburser/capture/PairActivity.kt` (77 lines): Catches reimburser://pair?key=… from the site's "Connect this phone" page. · defines `PairActivity`
- `app/refunds/page.tsx` (71 lines) · defines `Refunds`
- `components/dashboard/MonthChart.tsx` (84 lines) · defines `MonthChart`, `MonthPoint`
- `android/app/src/main/java/in/reimburser/capture/BankAlertListener.kt` (65 lines): Watches incoming notifications for bank/UPI debit alerts and forwards · defines `BankAlertListener`
- `app/api/mobile/expenses/route.ts` (84 lines) · defines `GET`, `POST`
- `components/ConnectPhone.tsx` (69 lines): One-tap: generate a capture key and hand it to the native app via the · defines `ConnectPhone`, `connect`
- `lib/ai.ts` (83 lines): AI description generator. · defines `daypartOf`, `generateDescription`, `Ctx`
- `app/about/page.tsx` (63 lines) · defines `About`, `for`
- `components/Faq.tsx` (75 lines) · defines `Faq`, `FaqItem`
- `lib/mobile-auth.ts` (66 lines): Verifies a Google ID token (from native Sign-In) and returns its claims. · defines `verifyGoogleIdToken`, `issueMobileToken`, `creatorFromBearer`, `loginWithGoogle`
- `components/Logo.tsx` (83 lines): Receipt + heart inside a progress arc — the product in one mark. · defines `LogoMark`, `Logo`
- `android/app/src/main/java/in/reimburser/capture/Notifications.kt` (58 lines): The "N payments to review" notification — its count also drives the app's · defines `Notifications`, `createChannel`, `showPending`
- `components/PublicPageTabs.tsx` (72 lines) · defines `PublicPageTabs` · imports `components/ExpenseFeed.tsx`, `components/Leaderboard.tsx`
- `app/pricing/page.tsx` (54 lines) · defines `Pricing`
- `app/api/mobile/expenses/[id]/route.ts` (61 lines) · defines `PATCH`, `DELETE`
- `components/LegalPage.tsx` (50 lines): Shared shell for the legal/compliance pages (/terms, /privacy, /refunds, · defines `LegalPage`
- `android/app/src/main/java/in/reimburser/capture/TransactionParser.kt` (49 lines): Parses Indian bank/UPI debit alerts out of notification text. · defines `TransactionParser`, `ParsedTxn`, `parse`
