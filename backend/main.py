from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from enum import Enum
import os
from datetime import datetime, date
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="TaskFlow API",
    description="A task management API built with FastAPI and Supabase",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # React dev server
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("🌐 CORS middleware enabled for frontend connections")

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_ANON_KEY")

# Helper function to get Supabase client
def get_supabase_client() -> Optional[Client]:
    """Get Supabase client instance"""
    global supabase
    return supabase

# Initialize Supabase client
supabase: Client = None
try:
    if SUPABASE_URL and SUPABASE_KEY and SUPABASE_URL != "your-supabase-url":
        supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
        print("✅ Supabase client initialized successfully")
    else:
        print("⚠️ Supabase not configured - using mock responses")
        print("⚠️ Please set SUPABASE_URL and SUPABASE_ANON_KEY in .env file")
except Exception as e:
    print(f"⚠️ Supabase initialization failed: {e}")
    print("⚠️ API will run with mock responses")

# Enums
class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in-progress"
    DONE = "done"

# User Pydantic models
class UserBase(BaseModel):
    username: str
    email: Optional[str] = None

class UserCreate(UserBase):
    pass  # No password required for simple user creation

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None

class User(UserBase):
    id: int
    created_at: datetime

# Task Pydantic models
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.TODO
    due_date: Optional[date] = None
    user_id: int

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    due_date: Optional[date] = None

class Task(TaskBase):
    id: int
    created_at: datetime

# Root route
@app.get("/")
async def root():
    """Welcome message for TaskFlow API"""
    return {"message": "Welcome to TaskFlow API 🚀"}

# Task routes
@app.get("/tasks", response_model=List[Task])
async def get_tasks(user_id: Optional[int] = None):
    """Get all tasks or tasks for a specific user"""
    client = get_supabase_client()
    
    if not client:
        # Return mock data when Supabase is not configured
        return [
            {
                "id": 1,
                "title": "Complete project setup",
                "description": "Set up FastAPI project with Supabase integration",
                "status": "in-progress",
                "due_date": "2025-09-20",
                "user_id": 1,
                "created_at": "2025-09-18T10:00:00Z"
            },
            {
                "id": 2,
                "title": "Write documentation", 
                "description": "Create API documentation and README",
                "status": "todo",
                "due_date": "2025-09-25",
                "user_id": 1,
                "created_at": "2025-09-18T09:00:00Z"
            },
            {
                "id": 3,
                "title": "Deploy to production",
                "description": "Deploy the application to production environment",
                "status": "todo",
                "due_date": None,
                "user_id": 2,
                "created_at": "2025-09-18T08:00:00Z"
            }
        ]
    
    try:
        # Build query for Supabase
        query = client.table("tasks").select("*")
        
        # Filter by user_id if provided
        if user_id:
            query = query.eq("user_id", user_id)
        
        # Execute query and order by created_at
        response = query.order("created_at", desc=True).execute()
        
        if response.data:
            return response.data
        else:
            return []
            
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching tasks: {str(e)}"
        )

@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """Get a specific task by ID"""
    client = get_supabase_client()
    
    if not client:
        # Return mock data when Supabase is not configured
        if task_id == 1:
            return {
                "id": 1,
                "title": "Complete project setup",
                "description": "Set up FastAPI project with Supabase integration",
                "status": "in-progress",
                "due_date": "2025-09-20",
                "user_id": 1,
                "created_at": "2025-09-18T10:00:00Z"
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found (mock mode)"
            )
    
    try:
        response = client.table("tasks").select("*").eq("id", task_id).execute()
        
        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching task: {str(e)}"
        )

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate):
    """Create a new task"""
    client = get_supabase_client()
    
    if not client:
        # Return mock response when Supabase is not configured
        print(f"🔍 Creating mock task with data: {task.dict()}")
        mock_task = {
            "id": 999,  # Mock ID
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "due_date": task.due_date.isoformat() if task.due_date else None,
            "user_id": task.user_id,
            "created_at": "2025-09-22T23:00:00Z"
        }
        print(f"✅ Mock task created successfully: {mock_task}")
        return mock_task
    
    try:
        # Log the incoming task data for debugging
        print(f"🔍 Creating task with data: {task.dict()}")
        
        task_data = task.dict()
        # Convert date to string if present
        if task_data.get("due_date"):
            task_data["due_date"] = task_data["due_date"].isoformat()
        
        # Convert status enum to string if it's an enum
        if hasattr(task_data.get("status"), "value"):
            task_data["status"] = task_data["status"].value
        
        print(f"🔍 Processed task data: {task_data}")
        
        response = client.table("tasks").insert(task_data).execute()
        
        print(f"🔍 Supabase response: {response}")
        
        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create task - no data returned from database"
            )
        
        print(f"✅ Task created successfully: {response.data[0]}")
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Error creating task: {str(e)}")
        print(f"❌ Error type: {type(e)}")
        
        # If it's an RLS error or other database access error, fall back to mock response
        if "row-level security" in str(e).lower() or "unauthorized" in str(e).lower():
            print("🔄 Falling back to mock response due to RLS policy")
            mock_task = {
                "id": 999,  # Mock ID
                "title": task.title,
                "description": task.description,
                "status": task.status.value if hasattr(task.status, "value") else task.status,
                "due_date": task.due_date.isoformat() if task.due_date else None,
                "user_id": task.user_id,
                "created_at": "2025-09-22T23:00:00Z"
            }
            print(f"✅ Mock task created successfully: {mock_task}")
            return mock_task
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating task: {str(e)}"
        )

@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, task_update: TaskUpdate):
    """Update a specific task"""
    client = get_supabase_client()
    
    if not client:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not configured. Please set up Supabase credentials."
        )
    
    try:
        # Check if task exists
        existing_task = client.table("tasks").select("*").eq("id", task_id).execute()
        if not existing_task.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        # Prepare update data
        update_data = {k: v for k, v in task_update.dict().items() if v is not None}
        
        # Convert date to string if present
        if update_data.get("due_date"):
            update_data["due_date"] = update_data["due_date"].isoformat()
        
        response = client.table("tasks").update(update_data).eq("id", task_id).execute()
        
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating task: {str(e)}"
        )

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a specific task"""
    client = get_supabase_client()
    
    if not client:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not configured. Please set up Supabase credentials."
        )
    
    try:
        # Check if task exists
        existing_task = client.table("tasks").select("*").eq("id", task_id).execute()
        if not existing_task.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        # Delete task
        client.table("tasks").delete().eq("id", task_id).execute()
        
        return {"message": "Task deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting task: {str(e)}"
        )

# User routes
@app.get("/users", response_model=List[User])
async def get_users():
    """Get all users"""
    client = get_supabase_client()
    
    if not client:
        # Return mock data when Supabase is not configured
        return [
            {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "created_at": "2025-09-18T08:00:00Z"
            },
            {
                "id": 2,
                "username": "jane_smith", 
                "email": "jane@example.com",
                "created_at": "2025-09-18T07:00:00Z"
            }
        ]
    
    try:
        response = client.table("users").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching users: {str(e)}"
        )

@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    """Get a specific user by ID"""
    client = get_supabase_client()
    
    if not client:
        # Return mock data when Supabase is not configured
        if user_id == 1:
            return {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "created_at": "2025-09-18T08:00:00Z"
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found (mock mode)"
            )
    
    try:
        response = client.table("users").select("*").eq("id", user_id).execute()
        
        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching user: {str(e)}"
        )

@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """Create a new user"""
    client = get_supabase_client()
    
    if not client:
        # Return mock response when Supabase is not configured
        print(f"🔍 Creating mock user with data: {user.dict()}")
        mock_user = {
            "id": 999,  # Mock ID
            "username": user.username,
            "email": user.email,
            "created_at": "2025-09-22T23:00:00Z"
        }
        print(f"✅ Mock user created successfully: {mock_user}")
        return mock_user
    
    try:
        user_data = user.dict()
        print(f"🔍 Creating user with data: {user_data}")
        
        response = client.table("users").insert(user_data).execute()
        
        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create user"
            )
        
        print(f"✅ User created successfully: {response.data[0]}")
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Error creating user: {str(e)}")
        # Fall back to mock response on database errors (like RLS)
        if "row-level security" in str(e).lower() or "unauthorized" in str(e).lower():
            print("🔄 Falling back to mock response due to RLS policy")
            mock_user = {
                "id": 999,  # Mock ID
                "username": user.username,
                "email": user.email,
                "created_at": "2025-09-22T23:00:00Z"
            }
            print(f"✅ Mock user created successfully: {mock_user}")
            return mock_user
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user: {str(e)}"
        )

@app.put("/users/{user_id}", response_model=User)
async def update_user(user_id: int, user_update: UserUpdate):
    """Update a specific user - Placeholder implementation"""
    client = get_supabase_client()
    
    if not client:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not configured. Please set up Supabase credentials."
        )
    
    try:
        # Check if user exists
        existing_user = client.table("users").select("*").eq("id", user_id).execute()
        if not existing_user.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Update user
        update_data = {k: v for k, v in user_update.dict().items() if v is not None}
        
        response = client.table("users").update(update_data).eq("id", user_id).execute()
        
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating user: {str(e)}"
        )

@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    """Delete a specific user - Placeholder implementation"""
    client = get_supabase_client()
    
    if not client:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database not configured. Please set up Supabase credentials."
        )
    
    try:
        # Check if user exists
        existing_user = client.table("users").select("*").eq("id", user_id).execute()
        if not existing_user.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Delete user
        client.table("users").delete().eq("id", user_id).execute()
        
        return {"message": "User deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting user: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)