# ✅ TaskFlow – AI-Powered Task Manager

## 🔖 Project Title & Description

**TaskFlow** is a simple yet powerful task manager that helps users organize and prioritize their daily work.

- **Who it's for:** Students, professionals, and small teams who want a lightweight tool to manage tasks without being overwhelmed.
- **Why it matters:** Most task apps are bloated or expensive. TaskFlow focuses on **simplicity + AI enhancements** to make productivity frictionless.

---

## 🛠️ Tech Stack

- **Languages:**

  - Python (backend)
  - JavaScript/TypeScript (frontend)

- **Frameworks:**

  - **FastAPI** (backend REST API)
  - **React + TailwindCSS** (frontend)

- **Database:**

  - **Supabase** (PostgreSQL with built-in auth and real-time features)

- **Other Tools:**

  - Docker (containerization)
  - JWT (authentication via Supabase)
  - Pytest (testing)
  - GitHub Actions (CI/CD)

- **Deployment:**
  - Backend → Render / Railway
  - Frontend → Netlify / Vercel

---

## 🚀 Getting Started

### Backend Setup

1. **Navigate to the backend directory:**

   ```bash
   cd backend
   ```

2. **Set up environment variables:**

   ```bash
   cp .env.example .env
   # Edit .env with your Supabase credentials
   ```

3. **Install dependencies and start the server:**

   ```bash
   # Option 1: Use the startup script
   ./start.sh

   # Option 2: Manual setup
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

4. **Set up the database:**
   - Go to your Supabase project dashboard
   - Run the SQL commands from `database_schema.sql` in the SQL editor

### API Endpoints

The TaskFlow API provides the following endpoints:

#### Root

- `GET /` - Welcome message

#### Tasks

- `GET /tasks` - Get all tasks (optional: `?user_id=123`)
- `GET /tasks/{task_id}` - Get specific task
- `POST /tasks` - Create new task
- `PUT /tasks/{task_id}` - Update task
- `DELETE /tasks/{task_id}` - Delete task

#### Users

- `GET /users` - Get all users
- `GET /users/{user_id}` - Get specific user
- `POST /users` - Create new user
- `PUT /users/{user_id}` - Update user
- `DELETE /users/{user_id}` - Delete user

### API Documentation

Once the server is running, visit:

- **Interactive API docs:** http://localhost:8000/docs
- **Alternative docs:** http://localhost:8000/redoc

---

## 📁 Project Structure

```
task_manager/
├── README.md
└── backend/
    ├── main.py              # FastAPI application with all routes
    ├── requirements.txt     # Python dependencies
    ├── .env.example        # Environment variables template
    ├── database_schema.sql # Database setup SQL
    └── start.sh           # Quick startup script
```

---

## 🤖 AI Integration Strategy

### 🧱 Code or Feature Generation

- Use AI (Cursor IDE / Zed + Ollama/OpenAI) to scaffold:
  - FastAPI routes (`/tasks`, `/users`, `/auth`)
  - Database models (`User`, `Task`, `Project`)
  - React components (TaskList, TaskForm, Dashboard)

👉 Example Prompt:

> “Generate a FastAPI route to create a new task with fields: title, description, status (enum: todo, in-progress, done), and due_date. Return JSON with success or error message.”

---

### 🧪 Testing Support

- AI-assisted **Pytest unit + integration tests** for CRUD routes.
- Coverage for:
  - Task creation with validation
  - Task update and status transitions
  - Authentication checks

👉 Example Prompt:

> “Write Pytest unit tests for the `/tasks/create` endpoint ensuring invalid inputs (empty title, invalid status) are rejected with proper error codes.”

---

### 📡 Schema/API-Aware Generation

- Provide AI with **PostgreSQL schema + OpenAPI spec** to generate consistent CRUD endpoints and queries.

👉 Example Prompt:

> “Based on this schema:
>
> ```sql
> CREATE TABLE tasks (
>   id SERIAL PRIMARY KEY,
>   title VARCHAR(100) NOT NULL,
>   description TEXT,
>   status VARCHAR(20) DEFAULT 'todo',
>   due_date DATE,
>   user_id INT REFERENCES users(id)
> );
> ```
>
> Generate SQLAlchemy models and FastAPI CRUD endpoints with proper error handling.”

---

### 📑 Documentation Support

- Use AI to draft:
  - Docstrings for FastAPI routes
  - Inline comments for React components
  - Auto-generated **README sections** (features, setup steps, API docs)

👉 Example Prompt:

> “Generate OpenAPI-style documentation for the `/tasks` endpoints with request/response examples.”

---

### 🔍 In-Editor / PR Review Tooling

- **Tool:** Cursor IDE (AI-assisted coding + PR review)
- Use cases:
  - Generate commit messages: _“Summarize this diff in 1 line for a commit message.”_
  - PR review: _“Review this pull request for security issues (SQL injection, auth bypass, unvalidated inputs).”_

---

## 🗒️ Sample Prompting Strategy

- **Code Gen:** “Generate a React TaskForm component with fields: title, description, due_date, and status dropdown. Submit via POST `/tasks`.”
- **Testing:** “Generate Pytest integration tests for login + task creation flow.”
- **Docs:** “Write developer onboarding instructions for cloning the repo, running migrations, and starting the app locally.”
