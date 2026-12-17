---
project: "chatty"
tags: ["code-map"]
files: 31
raw_tokens: 5892
---

# chatty: code map

Project card: [[chatty]]. The most important files first. Reading all 31 files would cost about 5892 tokens; this page lets an AI open only the ones it needs.

- `frontend/src/App.jsx` (53 lines): import { axiosInstance } from "./lib/axios" · defines `App` · imports `frontend/src/components/Navbar.jsx`, `frontend/src/Pages/Homepage.jsx`, `frontend/src/Pages/Login.jsx`, `frontend/src/Pages/Profile.jsx`, `frontend/src/Pages/Signup.jsx`, `frontend/src/store/useAuthStore.js`
- `frontend/src/index.css` (3 lines)
- `backend/src/index.js` (30 lines) · imports `backend/src/routes/auth.route.js`, `backend/src/routes/message.route.js`, `backend/src/lib/db.js`
- `frontend/src/main.jsx` (16 lines) · imports `frontend/src/App.jsx`, `frontend/src/index.css`
- `frontend/index.html` (14 lines)
- `frontend/src/App.css` (1 lines)
- `frontend/package.json` (40 lines)
- `backend/package.json` (29 lines)
- `backend/src/middlewares/auth.middleware.js` (25 lines) · defines `protectRoute` · imports `backend/src/models/user.model.js`
- `backend/src/models/user.model.js` (31 lines)
- `frontend/src/store/useAuthStore.js` (38 lines) · imports `frontend/src/lib/axios.js`
- `frontend/src/lib/axios.js` (6 lines)
- `frontend/src/Pages/Signup.jsx` (168 lines) · defines `Signup`, `validate`, `handle` · imports `frontend/src/store/useAuthStore.js`, `frontend/src/components/AuthImagePatter.jsx`
- `backend/src/controllers/auth.controller.js` (129 lines) · defines `signup`, `login`, `logout`, `updateProfile`, `check` · imports `backend/src/lib/utils.js`, `backend/src/models/user.model.js`, `backend/src/middlewares/auth.middleware.js`, `backend/src/lib/cloudnary.js`
- `backend/src/controllers/message.controller.js` (69 lines) · defines `getuser`, `getMessages`, `sendmessage` · imports `backend/src/models/message.model.js`, `backend/src/models/user.model.js`
- `frontend/src/components/AuthImagePatter.jsx` (23 lines) · defines `AuthImagePattern`
- `backend/src/models/message.model.js` (26 lines)
- `backend/src/routes/auth.route.js` (16 lines) · imports `backend/src/middlewares/auth.middleware.js`, `backend/src/controllers/auth.controller.js`
- `backend/src/routes/message.route.js` (13 lines) · imports `backend/src/middlewares/auth.middleware.js`, `backend/src/controllers/message.controller.js`
- `backend/src/lib/utils.js` (19 lines) · defines `generateToken`
- `backend/src/lib/db.js` (12 lines) · defines `connectDB`
- `backend/src/lib/cloudnary.js` (11 lines)
- `frontend/src/Pages/Homepage.jsx` (9 lines) · defines `Homepage`
- `frontend/src/Pages/Profile.jsx` (9 lines) · defines `Profile`
- `frontend/src/components/Navbar.jsx` (9 lines) · defines `Navbar`
- `frontend/src/Pages/Login.jsx` (9 lines) · defines `Login`
- `frontend/README.md` (13 lines): React + Vite
- `frontend/eslint.config.js` (30 lines)
- `frontend/tailwind.config.js` (14 lines): @type {import('tailwindcss').Config}
- `frontend/vite.config.js` (8 lines): https://vite.dev/config/
- `frontend/postcss.config.js` (7 lines)
