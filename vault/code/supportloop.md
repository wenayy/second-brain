---
project: "supportloop"
tags: ["code-map"]
files: 98
raw_tokens: 87681
---

# supportloop: code map

Project card: [[supportloop]]. The most important files first. Reading all 98 files would cost about 87681 tokens; this page lets an AI open only the ones it needs.

- `backend/server.py` (133 lines): Load env before other imports · defines `lifespan`, `global_exception_handler`, `root`
- `frontend/src/index.css` (117 lines): Import Outfit (headings) and Manrope (body) fonts
- `frontend/src/App.js` (91 lines): App.js - Main Router for DrainLoop · defines `AppRouter`, `App`
- `frontend/src/App.css` (82 lines): ============================================================
- `frontend/src/index.js` (12 lines)
- `frontend/package.json` (93 lines)
- `backend/requirements.txt` (124 lines)
- `frontend/src/pages/Dashboard.js` (1114 lines): Dashboard - Creator's main control panel · defines `Dashboard`, `StatCard`, `fetchWithRefresh`, `handleCreateDrain`, `handleDeleteDrain`, `handleCopyLink`, `fallbackCopy`, `handleWithdraw`
- `backend_test.py` (491 lines): DrainLoop Backend API Testing Suite · defines `log_test`, `make_request`, `test_health_check`, `test_admin_login`, `test_auth_me`, `test_user_registration`, `test_auth_logout`, `test_auth_refresh`
- `frontend/public/index.html` (104 lines)
- `auth_testing.md` (30 lines): Auth Testing Playbook
- `README.md` (2 lines): Here are your Instructions
- `frontend/plugins/health-check/health-endpoints.js` (214 lines): health-endpoints.js · defines `setupHealthEndpoints`, `formatBytes`, `formatDuration`
- `frontend/src/pages/AdminPage.js` (454 lines): AdminPage - Platform admin dashboard for managing withdrawals · defines `AdminPage`, `StatCard`, `handleComplete`, `handleReject`, `copyAddress`, `handleLogout`
- `frontend/src/pages/SessionPage.js` (400 lines): SessionPage - The core payment loop experience · defines `SessionPage`, `handlePay`, `handleStop`
- `frontend/plugins/health-check/webpack-health-plugin.js` (121 lines): webpack-health-plugin.js · defines `WebpackHealthPlugin`
- `frontend/src/pages/LandingPage.js` (310 lines): LandingPage - Authentication page with login/register · defines `LandingPage`, `handleLogin`, `handleRegister`, `handleGoogleLogin`
- `frontend/src/pages/DrainPage.js` (224 lines): DrainPage - Public drain entry page · defines `DrainPage`, `fetchTemplate`, `handleStartSession`
- `backend/routes/auth.py` (208 lines): Auth Routes - Registration, Login, Logout, Token Refresh, Google OAuth · defines `register`, `login`, `logout`, `get_me`, `refresh_token_endpoint`, `process_google_session`
- `frontend/src/components/ui/menubar.jsx` (199 lines) · defines `MenubarMenu`, `MenubarGroup`, `MenubarPortal`, `MenubarRadioGroup`, `MenubarSub`, `MenubarShortcut`
- `frontend/src/components/ui/dropdown-menu.jsx` (157 lines) · defines `DropdownMenuShortcut`
- `frontend/src/components/ui/context-menu.jsx` (157 lines) · defines `ContextMenuShortcut`
- `backend/routes/webhooks.py` (149 lines): Webhook Routes - Suby.fi webhook handler with proper signature verification · defines `handle_suby_webhook`
- `backend/routes/drains.py` (149 lines): Drain Template Routes - CRUD for drain templates · defines `create_drain_template`, `list_drain_templates`, `get_drain_template`, `delete_drain_template`
- `backend/utils/webhook_verification.py` (137 lines): Suby.fi Webhook Signature Verification · defines `verify_webhook_signature`
- `frontend/src/components/ui/carousel.jsx` (194 lines) · defines `useCarousel`
- `frontend/src/components/ui/select.jsx` (120 lines)
- `backend/routes/payments.py` (116 lines): Payment Routes - Payment creation via Suby.fi · defines `create_payment`
- `frontend/src/components/ui/navigation-menu.jsx` (105 lines)
- `frontend/src/contexts/AuthContext.js` (157 lines): AuthContext - Global authentication state management · defines `formatApiError`, `AuthProvider`, `useAuth`, `login`, `register`, `logout`, `processGoogleSession`
- `frontend/src/components/ui/command.jsx` (117 lines) · defines `CommandDialog`, `CommandShortcut`
- `backend/utils/auth_helpers.py` (115 lines): DrainLoop Auth Utilities · defines `hash_password`, `verify_password`, `create_access_token`, `create_refresh_token`, `get_current_user`, `require_admin`
- `memory/PRD.md` (76 lines): DrainLoop - Product Requirements Document
- `frontend/src/components/ui/toast.jsx` (86 lines)
- `backend/routes/admin.py` (99 lines): Admin Routes - Platform management (admin-only) · defines `admin_list_withdrawals`, `admin_update_withdrawal`, `admin_stats`
- `frontend/src/components/ui/sheet.jsx` (109 lines) · defines `SheetHeader`, `SheetFooter`
- `frontend/src/components/ui/alert-dialog.jsx` (98 lines) · defines `AlertDialogHeader`, `AlertDialogFooter`
- `frontend/README.md` (71 lines): Getting Started with Create React App
- `frontend/src/components/ui/dialog.jsx` (95 lines) · defines `DialogHeader`, `DialogFooter`
- `frontend/src/components/ui/form.jsx` (134 lines) · defines `FormField`, `useFormField`
- `frontend/src/hooks/use-toast.js` (156 lines): Inspired by react-hot-toast library · defines `genId`, `dispatch`, `toast`, `useToast`, `addToRemoveQueue`, `reducer`, `update`, `dismiss`
- `frontend/craco.config.js` (101 lines): craco.config.js · imports `frontend/plugins/health-check/webpack-health-plugin.js`, `frontend/plugins/health-check/health-endpoints.js`
- `frontend/src/components/ui/calendar.jsx` (72 lines) · defines `Calendar`
- `backend/routes/sessions.py` (79 lines): Session Routes - Payment session management (public endpoints) · defines `create_session`, `get_session`, `stop_session`
- `frontend/src/components/ui/drawer.jsx` (91 lines) · defines `Drawer`, `DrawerHeader`, `DrawerFooter`
- `backend/routes/balance.py` (78 lines): Balance & Ledger Routes - Creator financial data · defines `get_balance`, `get_ledger`, `get_dashboard_stats`
- `frontend/src/components/ui/pagination.jsx` (101 lines) · defines `Pagination`, `PaginationLink`, `PaginationPrevious`, `PaginationNext`, `PaginationEllipsis`
- `frontend/src/components/ui/breadcrumb.jsx` (93 lines) · defines `BreadcrumbSeparator`, `BreadcrumbEllipsis`
- `backend/routes/withdrawals.py` (70 lines): Withdrawal Routes - Creator withdrawal requests · defines `create_withdrawal`, `list_withdrawals`
- `frontend/src/components/ui/table.jsx` (87 lines)
- `frontend/tailwind.config.js` (82 lines): @type {import('tailwindcss').Config}
- `frontend/src/pages/AuthCallback.js` (64 lines): AuthCallback - Processes Google OAuth redirect · defines `AuthCallback`, `processSession`
- `frontend/src/components/ui/input-otp.jsx` (54 lines)
- `frontend/src/components/ui/button.jsx` (49 lines)
- `frontend/src/components/ui/accordion.jsx` (42 lines)
- `frontend/src/components/ui/resizable.jsx` (41 lines) · defines `ResizablePanelGroup`, `ResizableHandle`
- `frontend/src/components/ui/tabs.jsx` (42 lines)
- `frontend/src/components/ui/card.jsx` (51 lines)
- `frontend/src/components/ui/scroll-area.jsx` (39 lines)
- `frontend/src/components/ui/alert.jsx` (48 lines)
