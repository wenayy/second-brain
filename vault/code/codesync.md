---
project: "codesync"
tags: ["code-map"]
files: 67
raw_tokens: 34241
---

# CodeSync: code map

Project card: [[codesync]]. The most important files first. Reading all 67 files would cost about 34241 tokens; this page lets an AI open only the ones it needs.

- `convex/_generated/api.js` (23 lines): Generated `api` utility.
- `convex/_generated/server.js` (90 lines): Generated utilities for implementing server-side Convex query and mutation functions.
- `src/constants/index.ts` (191 lines) · defines `CodeQuestion`, `QuickActionType`
- `src/components/ui/button.tsx` (58 lines) · defines `ButtonProps`
- `src/components/ui/card.tsx` (77 lines)
- `package.json` (49 lines)
- `tsconfig.json` (27 lines)
- `next.config.mjs` (5 lines): @type {import('next').NextConfig}
- `convex/tsconfig.json` (26 lines)
- `src/components/ui/select.tsx` (160 lines)
- `src/components/ui/dialog.tsx` (123 lines) · defines `DialogHeader`, `DialogFooter`
- `src/components/ui/resizable.tsx` (46 lines) · defines `ResizablePanelGroup`, `ResizableHandle`
- `src/components/ui/scroll-area.tsx` (49 lines)
- `src/components/ui/badge.tsx` (37 lines) · defines `Badge`, `BadgeProps`
- `src/app/(root)/schedule/InterviewScheduleUI.tsx` (310 lines) · defines `InterviewScheduleUI`, `scheduleMeeting`, `addInterviewer`, `removeInterviewer` · imports `convex/_generated/api.js`
- `tailwind.config.ts` (64 lines)
- `README.md` (34 lines)
- `postcss.config.mjs` (9 lines): @type {import('postcss-load-config').Config}
- `src/components/CodeEditor.tsx` (190 lines) · defines `CodeEditor`, `handleQuestionChange`, `handleLanguageChange` · imports `src/components/ui/resizable.tsx`, `src/components/ui/scroll-area.tsx`, `src/components/ui/select.tsx`, `src/components/ui/card.tsx`
- `src/components/ui/dropdown-menu.tsx` (202 lines) · defines `DropdownMenuShortcut`
- `src/app/globals.css` (80 lines)
- `src/components/ui/avatar.tsx` (51 lines)
- `src/components/EndCallButton.tsx` (50 lines) · defines `EndCallButton`, `endCall` · imports `convex/_generated/api.js`, `src/components/ui/button.tsx`
- `src/components/ModeToggle.tsx` (35 lines) · defines `ModeToggle`
- `src/components/ui/switch.tsx` (30 lines)
- `src/components/ui/input.tsx` (23 lines)
- `src/components/ui/label.tsx` (27 lines)
- `src/components/ui/textarea.tsx` (23 lines)
- `src/components/DasboardBtn.tsx` (23 lines) · defines `DasboardBtn` · imports `src/components/ui/button.tsx`
- `src/components/LoaderUI.tsx` (12 lines) · defines `LoaderUI`
- `src/components/CommentDialog.tsx` (165 lines) · defines `CommentDialog`, `handleSubmit`, `renderStars` · imports `convex/_generated/api.js`, `src/components/ui/dialog.tsx`, `src/components/ui/button.tsx`, `src/components/ui/badge.tsx`, `src/components/ui/scroll-area.tsx`, `src/components/ui/avatar.tsx`
- `src/app/(admin)/dashboard/page.tsx` (128 lines) · defines `DashboardPage`, `handleStatusUpdate`, `Interview` · imports `convex/_generated/api.js`
- `convex/_generated/server.d.ts` (143 lines): Generated utilities for implementing server-side Convex query and mutation functions. · defines `QueryCtx`, `MutationCtx`, `ActionCtx`, `DatabaseReader`, `DatabaseWriter`
- `src/components/MeetingSetup.tsx` (133 lines) · defines `MeetingSetup`, `handleJoin` · imports `src/components/ui/card.tsx`, `src/components/ui/switch.tsx`, `src/components/ui/button.tsx`
- `src/components/MeetingRoom.tsx` (105 lines) · defines `MeetingRoom` · imports `src/components/ui/resizable.tsx`, `src/components/ui/dropdown-menu.tsx`, `src/components/ui/button.tsx`, `src/components/EndCallButton.tsx`, `src/components/CodeEditor.tsx`
- `src/app/(root)/(home)/page.tsx` (102 lines) · defines `Home`, `handleQuickAction` · imports `convex/_generated/api.js`
- `src/components/ui/calendar.tsx` (77 lines) · defines `Calendar`, `CalendarProps`
- `src/lib/utils.ts` (94 lines) · defines `cn`, `groupInterviews`, `getCandidateInfo`, `getInterviewerInfo`, `calculateRecordingDuration`, `getMeetingStatus`, `Interview`, `User`
- `src/components/RecordingCard.tsx` (71 lines) · defines `RecordingCard`, `handleCopyLink` · imports `src/components/ui/card.tsx`, `src/components/ui/button.tsx`
- `convex/README.md` (91 lines): Welcome to your Convex functions directory!
- `convex/http.ts` (71 lines) · imports `convex/_generated/server.js`, `convex/_generated/api.js`
- `src/app/(root)/recordings/page.tsx` (61 lines) · defines `RecordingsPage`, `fetchRecordings`
- `src/components/MeetingCard.tsx` (60 lines) · defines `MeetingCard`, `Interview` · imports `src/components/ui/card.tsx`, `src/components/ui/badge.tsx`, `src/components/ui/button.tsx`
- `convex/interviews.ts` (71 lines) · imports `convex/_generated/server.js`
- `src/components/MeetingModal.tsx` (61 lines) · defines `MeetingModal`, `handleStart`, `MeetingModalProps` · imports `src/components/ui/dialog.tsx`, `src/components/ui/input.tsx`, `src/components/ui/button.tsx`
- `convex/_generated/dataModel.d.ts` (61 lines): Generated data model types. · defines `TableNames`, `Doc`, `Id`, `DataModel`
- `src/app/layout.tsx` (59 lines) · defines `RootLayout` · imports `src/app/globals.css`
- `src/components/ActionCard.tsx` (45 lines): some weird tw bug, but this is how it works · defines `ActionCard` · imports `src/components/ui/card.tsx`
- `src/hooks/useGetCalls.ts` (55 lines) · defines `useGetCalls`, `loadCalls`
- `src/app/(root)/meeting/[id]/page.tsx` (42 lines) · defines `MeetingPage`
- `convex/users.ts` (48 lines) · imports `convex/_generated/server.js`
- `src/components/providers/StreamClientProvider.tsx` (35 lines) · defines `StreamVideoProvider` · imports `src/components/LoaderUI.tsx`
- `src/hooks/useMeetingActions.ts` (42 lines) · defines `useMeetingActions`, `createInstantMeeting`, `joinMeeting`
- `src/components/Navbar.tsx` (35 lines) · defines `Navbar` · imports `src/components/ModeToggle.tsx`, `src/components/DasboardBtn.tsx`
- `convex/schema.ts` (33 lines)
- `convex/_generated/api.d.ts` (43 lines): Generated `api` utility.
- `convex/comments.ts` (36 lines): add a new comment · imports `convex/_generated/server.js`
- `src/hooks/useGetCallById.ts` (33 lines) · defines `useGetCallById`, `getCall`
- `src/components/providers/ConvexClerkProvider.tsx` (20 lines) · defines `ConvexClerkProvider`
- `src/components/UserInfo.tsx` (21 lines) · defines `UserInfo`, `User`
