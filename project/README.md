# Full-Stack To-Do List Application

A production-ready To-Do List web application built with React, TypeScript, FastAPI, and Supabase with real-time synchronization.

## Tech Stack

### Frontend
- React 18
- TypeScript
- Vite
- Tailwind CSS
- Supabase Client
- Lucide React (Icons)

### Backend
- FastAPI (Python)
- Supabase Python Client
- JWT Authentication

### Database & Services
- Supabase (PostgreSQL)
- Supabase Authentication
- Supabase Realtime

## Features

- User authentication (signup/login) with email and password
- Create, read, update, and delete tasks
- Task properties: title, description, due date, priority, status
- Mark tasks as complete/incomplete
- Filter tasks by status and priority
- Search tasks by title and description
- Sort tasks by created date, due date, or priority
- Real-time updates across all clients
- Row Level Security for data protection
- Responsive design

## Project Structure

```
project/
├── backend/                # FastAPI backend
│   ├── main.py            # API endpoints
│   ├── auth.py            # Authentication middleware
│   ├── models.py          # Pydantic models
│   ├── requirements.txt   # Python dependencies
│   └── .env.example       # Backend environment variables template
├── src/                   # React frontend
│   ├── components/        # React components
│   │   ├── ProtectedRoute.tsx
│   │   ├── TaskForm.tsx
│   │   └── TaskItem.tsx
│   ├── context/          # React context
│   │   └── AuthContext.tsx
│   ├── lib/              # Utilities
│   │   └── supabase.ts
│   ├── pages/            # Page components
│   │   ├── Dashboard.tsx
│   │   └── Login.tsx
│   ├── services/         # API services
│   │   └── api.ts
│   ├── types/            # TypeScript types
│   │   └── task.ts
│   ├── App.tsx
│   └── main.tsx
└── .env.example          # Frontend environment variables template
```

## Prerequisites

- Node.js 18+ and npm
- Python 3.9+
- Supabase account

## Setup Instructions

### 1. Supabase Setup

1. Create a new project at [supabase.com](https://supabase.com)
2. The database migration has already been applied with the following schema:

```sql
tasks table:
- id (uuid, primary key)
- user_id (uuid, references auth.users)
- title (text, required)
- description (text)
- due_date (timestamp)
- priority (text: low/medium/high)
- status (text: pending/completed)
- created_at (timestamp)
- updated_at (timestamp)
```

3. Get your project credentials:
   - Go to Project Settings > API
   - Copy the Project URL
   - Copy the anon/public key
   - Copy the service_role key
   - Go to Project Settings > API > JWT Settings
   - Copy the JWT Secret

### 2. Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file from template:
```bash
cp .env.example .env
```

5. Update `.env` with your Supabase credentials:
```
SUPABASE_URL=your_supabase_project_url
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
SUPABASE_JWT_SECRET=your_jwt_secret
```

6. Start the FastAPI server:
```bash
python main.py
```

The API will run on `http://localhost:8000`

### 3. Frontend Setup

1. Navigate to the project root directory

2. Install dependencies:
```bash
npm install
```

3. Create `.env` file from template:
```bash
cp .env.example .env
```

4. Update `.env` with your credentials:
```
VITE_SUPABASE_URL=your_supabase_project_url
VITE_SUPABASE_ANON_KEY=your_anon_key
VITE_API_URL=http://localhost:8000
```

5. Start the development server:
```bash
npm run dev
```

The app will run on `http://localhost:5173`

## Usage

1. Open `http://localhost:5173` in your browser
2. Sign up with your email and password
3. Start creating and managing tasks
4. Open the app in multiple tabs to see real-time synchronization

## API Endpoints

### Tasks
- `GET /tasks` - Get all tasks for authenticated user
  - Query params: `status_filter`, `priority_filter`, `search`, `sort_by`
- `POST /tasks` - Create a new task
- `PUT /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task

All endpoints require JWT authentication via Bearer token.

## Security

- Row Level Security (RLS) enabled on tasks table
- Users can only access their own tasks
- JWT token validation on all API endpoints
- Password validation on signup
- Secure authentication with Supabase Auth

## Real-time Features

The application uses Supabase Realtime to sync tasks across all connected clients:
- New tasks appear instantly
- Task updates are reflected immediately
- Deleted tasks are removed in real-time

## Development

### Frontend
```bash
npm run dev       # Start dev server
npm run build     # Build for production
npm run lint      # Run ESLint
npm run typecheck # Run TypeScript checks
```

### Backend
```bash
python main.py    # Start FastAPI server
```

## Production Deployment

### Frontend
1. Build the frontend:
```bash
npm run build
```

2. Deploy the `dist` folder to your hosting service (Vercel, Netlify, etc.)

### Backend
1. Deploy to a Python hosting service (Railway, Render, Heroku, etc.)
2. Set environment variables in your hosting platform
3. Update CORS origins in `backend/main.py` to include your frontend domain

## Troubleshooting

### CORS Issues
If you encounter CORS errors, ensure the backend's CORS configuration includes your frontend URL.

### Authentication Issues
- Verify Supabase credentials in .env files
- Check that JWT_SECRET matches your Supabase project
- Ensure email confirmation is disabled in Supabase Auth settings (for development)

### Real-time Not Working
- Check that Realtime is enabled in your Supabase project
- Verify the database policies allow SELECT operations for authenticated users

## License

MIT
