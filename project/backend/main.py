from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import os
from dotenv import load_dotenv
from supabase import create_client, Client

from models import Task, TaskCreate, TaskUpdate
from auth import get_current_user

load_dotenv()

app = FastAPI(title="Todo List API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

@app.get("/")
def read_root():
    return {"message": "Todo List API", "version": "1.0.0"}

@app.get("/tasks", response_model=List[Task])
async def get_tasks(
    status_filter: Optional[str] = None,
    priority_filter: Optional[str] = None,
    search: Optional[str] = None,
    sort_by: Optional[str] = "created_at",
    user_id: str = Depends(get_current_user)
):
    try:
        query = supabase.table("tasks").select("*").eq("user_id", user_id)

        if status_filter:
            query = query.eq("status", status_filter)

        if priority_filter:
            query = query.eq("priority", priority_filter)

        if search:
            query = query.or_(f"title.ilike.%{search}%,description.ilike.%{search}%")

        if sort_by == "due_date":
            query = query.order("due_date", desc=False)
        elif sort_by == "priority":
            priority_order = {"high": 1, "medium": 2, "low": 3}
            query = query.order("priority")
        else:
            query = query.order("created_at", desc=True)

        response = query.execute()
        return response.data

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch tasks: {str(e)}"
        )

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(
    task: TaskCreate,
    user_id: str = Depends(get_current_user)
):
    try:
        task_data = task.model_dump()
        task_data["user_id"] = user_id

        response = supabase.table("tasks").insert(task_data).execute()

        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create task"
            )

        return response.data[0]

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create task: {str(e)}"
        )

@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(
    task_id: str,
    task_update: TaskUpdate,
    user_id: str = Depends(get_current_user)
):
    try:
        existing = supabase.table("tasks").select("*").eq("id", task_id).eq("user_id", user_id).execute()

        if not existing.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        update_data = task_update.model_dump(exclude_unset=True)

        if not update_data:
            return existing.data[0]

        response = supabase.table("tasks").update(update_data).eq("id", task_id).eq("user_id", user_id).execute()

        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to update task"
            )

        return response.data[0]

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update task: {str(e)}"
        )

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: str,
    user_id: str = Depends(get_current_user)
):
    try:
        existing = supabase.table("tasks").select("*").eq("id", task_id).eq("user_id", user_id).execute()

        if not existing.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        supabase.table("tasks").delete().eq("id", task_id).eq("user_id", user_id).execute()

        return None

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete task: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
