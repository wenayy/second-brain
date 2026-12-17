---
project: "doccheck"
tags: ["code-map"]
files: 26
raw_tokens: 17218
---

# DocCheck: code map

Project card: [[doccheck]]. The most important files first. Reading all 26 files would cost about 17218 tokens; this page lets an AI open only the ones it needs.

- `package.json` (44 lines)
- `tsconfig.json` (35 lines)
- `components/Dropzone.tsx` (93 lines) · defines `toPicked`, `filesFrom`, `Dropzone`, `Thumb`, `Picked`
- `README.md` (59 lines): DocCheck
- `AGENTS.md` (10 lines)
- `next.config.ts` (20 lines)
- `eslint.config.mjs` (19 lines)
- `open-next.config.ts` (4 lines)
- `app/globals.css` (96 lines)
- `lib/llm.ts` (27 lines): Each provider reads its own key: ANTHROPIC_API_KEY, OPENAI_API_KEY, DEEPSEEK_API_KEY, CUSTOM_LLM_API_KEY. · defines `model`
- `app/page.tsx` (243 lines) · defines `Home`, `removeFile`, `reset`, `check`, `trySamples`, `FadeIn`, `onEnter`, `onOver`
- `components/ReportView.tsx` (220 lines) · defines `ReportView`, `CheckList`, `Empty`, `Gauge`, `Status` · imports `components/Dropzone.tsx`
- `lib/check.ts` (136 lines) · defines `pdfAsText`, `runCheck`, `ApplicantType`, `Report`, `UploadedDoc` · imports `lib/llm.ts`
- `components/ui/tabs.tsx` (90 lines) · defines `Tabs`, `TabsList`, `TabsTrigger`, `TabsContent`
- `app/api/check/route.ts` (74 lines) · defines `rateLimited`, `sniffType`, `POST`, `ascii`, `fail`
- `components/ui/button.tsx` (67 lines) · defines `Button`
- `components/ui/accordion.tsx` (81 lines) · defines `Accordion`, `AccordionItem`, `AccordionTrigger`, `AccordionContent`
- `components/ui/card.tsx` (103 lines) · defines `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardAction`, `CardContent`, `CardFooter`
- `components/Scanner.tsx` (58 lines) · defines `Scanner` · imports `components/Dropzone.tsx`
- `components/ui/tooltip.tsx` (57 lines) · defines `TooltipProvider`, `Tooltip`, `TooltipTrigger`, `TooltipContent`
- `components/ui/badge.tsx` (49 lines) · defines `Badge`
- `components/ApplicantToggle.tsx` (37 lines) · defines `ApplicantToggle`
- `app/layout.tsx` (34 lines) · defines `RootLayout` · imports `app/globals.css`
- `components/ui/progress.tsx` (31 lines) · defines `Progress`
- `components/ui/separator.tsx` (28 lines) · defines `Separator`
- `lib/utils.ts` (2 lines)
