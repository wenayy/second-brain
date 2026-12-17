---
project: "chatty-draft1"
tags: ["code-map"]
files: 46
raw_tokens: 15523
---

# Full Stack Realtime Chat App ✨: code map

Project card: [[chatty-draft1]]. The most important files first. Reading all 46 files would cost about 15523 tokens; this page lets an AI open only the ones it needs.

- `frontend/src/App.jsx` (53 lines) · defines `App` · imports `frontend/src/components/Navbar.jsx`, `frontend/src/pages/HomePage.jsx`, `frontend/src/pages/SignUpPage.jsx`, `frontend/src/pages/LoginPage.jsx`, `frontend/src/pages/SettingsPage.jsx`, `frontend/src/pages/ProfilePage.jsx`
- `frontend/src/constants/index.js` (35 lines)
- `frontend/src/index.css` (4 lines)
- `frontend/src/store/useAuthStore.js` (106 lines) · imports `frontend/src/lib/axios.js`
- `frontend/src/store/useChatStore.js` (69 lines) · imports `frontend/src/lib/axios.js`, `frontend/src/store/useAuthStore.js`
- `backend/src/index.js` (43 lines) · imports `backend/src/lib/db.js`, `backend/src/routes/auth.route.js`, `backend/src/routes/message.route.js`, `backend/src/lib/socket.js`
- `frontend/index.html` (14 lines)
- `frontend/src/main.jsx` (15 lines) · imports `frontend/src/index.css`, `frontend/src/App.jsx`
- `package.json` (14 lines)
- `backend/src/models/user.model.js` (30 lines)
- `frontend/package.json` (39 lines)
- `backend/package.json` (29 lines)
- `backend/src/lib/socket.js` (38 lines) · defines `getReceiverSocketId`
- `backend/src/middleware/auth.middleware.js` (32 lines) · defines `protectRoute` · imports `backend/src/models/user.model.js`
- `frontend/src/components/AuthImagePattern.jsx` (23 lines) · defines `AuthImagePattern`
- `backend/src/lib/db.js` (11 lines) · defines `connectDB`
- `backend/src/lib/cloudinary.js` (14 lines)
- `frontend/src/store/useThemeStore.js` (10 lines)
- `frontend/src/lib/axios.js` (7 lines)
- `README.md` (41 lines): ✨ Full Stack Realtime Chat App ✨
- `frontend/src/pages/SignUpPage.jsx` (155 lines) · defines `SignUpPage`, `validateForm`, `handleSubmit` · imports `frontend/src/store/useAuthStore.js`, `frontend/src/components/AuthImagePattern.jsx`
- `frontend/src/pages/SettingsPage.jsx` (117 lines) · defines `SettingsPage` · imports `frontend/src/constants/index.js`, `frontend/src/store/useThemeStore.js`
- `frontend/src/pages/LoginPage.jsx` (120 lines) · defines `LoginPage`, `handleSubmit` · imports `frontend/src/store/useAuthStore.js`, `frontend/src/components/AuthImagePattern.jsx`
- `frontend/src/pages/ProfilePage.jsx` (105 lines) · defines `ProfilePage`, `handleImageUpload` · imports `frontend/src/store/useAuthStore.js`
- `backend/src/controllers/auth.controller.js` (119 lines) · defines `signup`, `login`, `logout`, `updateProfile`, `checkAuth` · imports `backend/src/lib/utils.js`, `backend/src/models/user.model.js`, `backend/src/lib/cloudinary.js`
- `frontend/src/components/Sidebar.jsx` (88 lines) · defines `Sidebar` · imports `frontend/src/store/useChatStore.js`, `frontend/src/store/useAuthStore.js`, `frontend/src/components/skeletons/SidebarSkeleton.jsx`
- `frontend/src/components/MessageInput.jsx` (110 lines) · defines `MessageInput`, `handleImageChange`, `removeImage`, `handleSendMessage` · imports `frontend/src/store/useChatStore.js`
- `frontend/src/components/ChatContainer.jsx` (93 lines) · defines `ChatContainer` · imports `frontend/src/store/useChatStore.js`, `frontend/src/components/ChatHeader.jsx`, `frontend/src/components/MessageInput.jsx`, `frontend/src/components/skeletons/MessageSkeleton.jsx`, `frontend/src/store/useAuthStore.js`, `frontend/src/lib/utils.js`
- `backend/src/controllers/message.controller.js` (71 lines) · defines `getUsersForSidebar`, `getMessages`, `sendMessage` · imports `backend/src/models/user.model.js`, `backend/src/models/message.model.js`, `backend/src/lib/cloudinary.js`, `backend/src/lib/socket.js`
- `frontend/src/components/Navbar.jsx` (56 lines) · defines `Navbar` · imports `frontend/src/store/useAuthStore.js`
- `frontend/src/components/skeletons/SidebarSkeleton.jsx` (42 lines) · defines `SidebarSkeleton`
- `frontend/src/components/ChatHeader.jsx` (38 lines) · defines `ChatHeader` · imports `frontend/src/store/useAuthStore.js`, `frontend/src/store/useChatStore.js`
- `frontend/src/components/NoChatSelected.jsx` (30 lines) · defines `NoChatSelected`
- `frontend/src/components/skeletons/MessageSkeleton.jsx` (29 lines) · defines `MessageSkeleton`
- `frontend/src/pages/HomePage.jsx` (25 lines) · defines `HomePage` · imports `frontend/src/store/useChatStore.js`, `frontend/src/components/Sidebar.jsx`, `frontend/src/components/NoChatSelected.jsx`, `frontend/src/components/ChatContainer.jsx`
- `backend/src/models/message.model.js` (28 lines)
- `backend/src/lib/utils.js` (17 lines) · defines `generateToken`
- `backend/src/routes/auth.route.js` (16 lines) · imports `backend/src/controllers/auth.controller.js`, `backend/src/middleware/auth.middleware.js`
- `backend/src/routes/message.route.js` (13 lines) · imports `backend/src/middleware/auth.middleware.js`, `backend/src/controllers/message.controller.js`
- `frontend/src/lib/utils.js` (8 lines) · defines `formatMessageTime`
- `backend/src/seeds/user.seed.js` (116 lines) · defines `seedDatabase` · imports `backend/src/lib/db.js`, `backend/src/models/user.model.js`
- `frontend/eslint.config.js` (37 lines)
- `frontend/tailwind.config.js` (47 lines): @type {import('tailwindcss').Config}
- `frontend/README.md` (9 lines): React + Vite
- `frontend/vite.config.js` (8 lines): https://vite.dev/config/
- `frontend/postcss.config.js` (7 lines)
