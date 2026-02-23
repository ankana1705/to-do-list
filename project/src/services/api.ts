import { Task, TaskCreate, TaskUpdate } from '../types/task';
import { supabase } from '../lib/supabase';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

async function getAuthHeaders() {
  const { data } = await supabase.auth.getSession();
  const token = data.session?.access_token;

  return {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${token}`,
  };
}

export async function getTasks(
  statusFilter?: string,
  priorityFilter?: string,
  search?: string,
  sortBy?: string
): Promise<Task[]> {
  const headers = await getAuthHeaders();
  const params = new URLSearchParams();

  if (statusFilter) params.append('status_filter', statusFilter);
  if (priorityFilter) params.append('priority_filter', priorityFilter);
  if (search) params.append('search', search);
  if (sortBy) params.append('sort_by', sortBy);

  const response = await fetch(`${API_URL}/tasks?${params.toString()}`, {
    headers,
  });

  if (!response.ok) {
    throw new Error('Failed to fetch tasks');
  }

  return response.json();
}

export async function createTask(task: TaskCreate): Promise<Task> {
  const headers = await getAuthHeaders();

  const response = await fetch(`${API_URL}/tasks`, {
    method: 'POST',
    headers,
    body: JSON.stringify(task),
  });

  if (!response.ok) {
    throw new Error('Failed to create task');
  }

  return response.json();
}

export async function updateTask(
  taskId: string,
  updates: TaskUpdate
): Promise<Task> {
  const headers = await getAuthHeaders();

  const response = await fetch(`${API_URL}/tasks/${taskId}`, {
    method: 'PUT',
    headers,
    body: JSON.stringify(updates),
  });

  if (!response.ok) {
    throw new Error('Failed to update task');
  }

  return response.json();
}

export async function deleteTask(taskId: string): Promise<void> {
  const headers = await getAuthHeaders();

  const response = await fetch(`${API_URL}/tasks/${taskId}`, {
    method: 'DELETE',
    headers,
  });

  if (!response.ok) {
    throw new Error('Failed to delete task');
  }
}
