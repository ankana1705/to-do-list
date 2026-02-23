# Quick Setup Guide

Follow these steps to get the To-Do List application running locally.

## Step 1: Supabase Configuration

1. Create a Supabase account at https://supabase.com
2. Create a new project
3. Wait for the project to finish setting up
4. The database schema has already been created automatically
5. Collect your credentials:

   **From Project Settings > API:**
   - Project URL (e.g., https://xxxxx.supabase.co)
   - anon/public key (starts with eyJ...)
   - service_role key (starts with eyJ...)

   **From Project Settings > API > JWT Settings:**
   - JWT Secret (long random string)

## Step 2: Backend Configuration

1. Open a terminal and navigate to the backend folder:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   # On macOS/Linux:
   python3 -m venv venv
   source venv/bin/activate

   # On Windows:
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create `.env` file:
   ```bash
   cp .env.example .env
   ```

5. Edit `backend/.env` and add your Supabase credentials:
   ```
   SUPABASE_URL=https://xxxxx.supabase.co
   SUPABASE_SERVICE_ROLE_KEY=eyJhbG...
   SUPABASE_JWT_SECRET=your-jwt-secret-here
   ```

6. Start the backend server:
   ```bash
   python main.py
   ```

   You should see:
   ```
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

   Keep this terminal open and running.

## Step 3: Frontend Configuration

1. Open a NEW terminal (keep backend running) and navigate to the project root

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Create `.env` file:
   ```bash
   cp .env.example .env
   ```

4. Edit `.env` and add your Supabase credentials:
   ```
   VITE_SUPABASE_URL=https://xxxxx.supabase.co
   VITE_SUPABASE_ANON_KEY=eyJhbG...
   VITE_API_URL=http://localhost:8000
   ```

5. Start the frontend development server:
   ```bash
   npm run dev
   ```

   You should see:
   ```
   VITE ready in XXX ms
   ➜  Local:   http://localhost:5173/
   ```

## Step 4: Test the Application

1. Open http://localhost:5173 in your browser

2. Click "Sign up" and create an account with:
   - Email: test@example.com
   - Password: password123 (or any password 6+ characters)

3. After signing up, you'll be automatically logged in

4. Create your first task:
   - Title: "Test Task"
   - Description: "This is a test"
   - Priority: Medium
   - Click "Create Task"

5. Test real-time sync:
   - Open http://localhost:5173 in a second browser tab
   - Log in with the same credentials
   - Create/edit/delete a task in one tab
   - Watch it update instantly in the other tab

## Common Issues

### "Module not found" error (Backend)
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

### "Cannot find module" error (Frontend)
- Delete `node_modules` folder
- Run `npm install` again

### Authentication not working
- Double-check all environment variables
- Ensure you copied the full keys (they're very long)
- Verify JWT_SECRET is from JWT Settings, not the anon key

### CORS errors
- Ensure backend is running on port 8000
- Check that VITE_API_URL in frontend .env is http://localhost:8000

### Tasks not showing
- Check browser console for errors
- Verify you're logged in (email shown in header)
- Check that backend terminal shows no errors

## Environment Variables Checklist

### Backend (.env in backend/ folder):
- [ ] SUPABASE_URL
- [ ] SUPABASE_SERVICE_ROLE_KEY
- [ ] SUPABASE_JWT_SECRET

### Frontend (.env in root folder):
- [ ] VITE_SUPABASE_URL
- [ ] VITE_SUPABASE_ANON_KEY
- [ ] VITE_API_URL

## Next Steps

Once everything is working:
- Explore filtering and sorting features
- Test the search functionality
- Try editing and deleting tasks
- Experiment with different priority levels
- Set due dates for tasks

## Support

If you encounter issues:
1. Check that both backend and frontend servers are running
2. Look for errors in both terminal windows
3. Check the browser console (F12) for frontend errors
4. Verify all environment variables are set correctly
