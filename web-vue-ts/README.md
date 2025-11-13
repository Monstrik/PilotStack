Vue 3 + TypeScript (Vite) Web App

A minimal Vite app that calls the local Python Flask API.

Prerequisites
- Node.js 18+ recommended

Setup & Run
```
npm install
npm run dev
```
- Opens at http://127.0.0.1:5173 (or the next available port if 5173 is taken).
- The UI calls the API at `VITE_API_BASE` (defaults to `http://127.0.0.1:5000`).

Configure API base
- Copy `.env.example` to `.env` and edit as needed:
```
VITE_API_BASE=http://127.0.0.1:5000
```

Build for production
```
npm run build
npm run preview
```
