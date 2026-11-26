# ActionIQ
**An Agentic AI-Based Intelligent Email Management and Task Automation System**

A full-stack academic prototype that analyzes emails, extracts tasks and deadline references, prioritizes actions, drafts replies, and tracks task completion.

## Run on Windows

### Backend (PowerShell)
```powershell
cd ActionIQ\backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000 | Docs: http://127.0.0.1:8000/docs

If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Frontend (second terminal)
```powershell
cd ActionIQ\frontend
npm install
npm run dev
```
Open http://localhost:5173

## Gemini (optional)
Create an API key in Google AI Studio and add it to `backend/.env`:
`GEMINI_API_KEY=your_key`
The app uses a demo analyzer when no key is configured. Never put API keys in frontend code or commit `.env`.

## Database
SQLite is used by default for easy setup. PostgreSQL is supported with:
`DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/actioniq`

## Integrations
The project documents Gmail API, Google Calendar API, and Google OAuth 2.0 as planned integration points. Live Google account access requires your own Google Cloud project, OAuth credentials, enabled APIs, and an implemented/tested authorization flow. This submission prototype uses sample emails and does not send emails or create calendar events.

## Included
React/Vite frontend, FastAPI backend, SQLAlchemy models, Gemini service, LangGraph workflow adapter, sample inbox, task tracker, reply drafts, activity logs, synopsis, and test cases.
