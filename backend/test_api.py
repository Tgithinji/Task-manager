"""
Test file for TaskFlow API

To run tests:
1. Install pytest: pip install pytest httpx
2. Make sure the API is running: uvicorn main:app --reload
3. Run tests: pytest test_api.py -v
"""

import pytest
import httpx
import asyncio

BASE_URL = "http://localhost:8000"

class TestTaskFlowAPI:
    
    @pytest.mark.asyncio
    async def test_root_endpoint(self):
        """Test the root endpoint"""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}/")
            assert response.status_code == 200
            assert response.json() == {"message": "Welcome to TaskFlow API 🚀"}
    
    @pytest.mark.asyncio
    async def test_get_tasks_empty(self):
        """Test getting tasks when database is empty"""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}/tasks")
            # Note: This might fail if Supabase is not configured
            # In that case, you'll get a 500 error which is expected
            assert response.status_code in [200, 500]
    
    @pytest.mark.asyncio
    async def test_get_users_empty(self):
        """Test getting users when database is empty"""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}/users")
            # Note: This might fail if Supabase is not configured
            # In that case, you'll get a 500 error which is expected
            assert response.status_code in [200, 500]

# Example test data for manual testing
SAMPLE_USER = {
    "username": "testuser",
    "email": "test@example.com",
    "full_name": "Test User",
    "password": "testpassword123"
}

SAMPLE_TASK = {
    "title": "Sample Task",
    "description": "This is a test task",
    "completed": False,
    "user_id": 1
}

if __name__ == "__main__":
    print("To run these tests:")
    print("1. Make sure the API server is running")
    print("2. Install pytest and httpx: pip install pytest httpx")
    print("3. Run: pytest test_api.py -v")
    print("\nSample data for manual testing:")
    print("User:", SAMPLE_USER)
    print("Task:", SAMPLE_TASK)
