# Quick Start Guide

Get the To-Do List app running in 5 minutes.

## Prerequisites
- Node.js 18+ installed
- Python 3.9+ installed
- Supabase account created

## 1. Get Supabase Credentials (2 minutes)

1. Go to https://supabase.com and create a project
2. Go to Settings > API
3. Copy these values:
   - Project URL
   - anon public key
   - service_role key
4. Go to Settings > API > JWT Settings
5. Copy JWT Secret

## 2. Start Backend (1 minute)

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `backend/.env`:
```
SUPABASE_URL=your_url_here
SUPABASE_SERVICE_ROLE_KEY=your_key_here
SUPABASE_JWT_SECRET=your_secret_here
```

```bash
python main.py
```

Keep this terminal running.

## 3. Start Frontend (1 minute)

Open a NEW terminal:

```bash
npm install
cp .env.example .env
```

Edit `.env`:
```
VITE_SUPABASE_URL=your_url_here
VITE_SUPABASE_ANON_KEY=your_anon_key_here
VITE_API_URL=http://localhost:8000
```

```bash
npm run dev
```

## 4. Test It (1 minute)

1. Open http://localhost:5173
2. Click "Sign up"
3. Create account (any email format, 6+ char password)
4. Create your first task
5. Open another tab to see real-time sync

Done! You now have a fully functional To-Do app with real-time sync.

## Troubleshooting

**"Module not found"**: Make sure venv is activated for backend

**"Cannot find module"**: Run `npm install` again

**Auth not working**: Double-check all 5 environment variables

**CORS error**: Ensure backend is running on port 8000

## What's Next?

- See README.md for full documentation
- See SETUP.md for detailed setup instructions
- See PROJECT_SUMMARY.md for architecture overview
