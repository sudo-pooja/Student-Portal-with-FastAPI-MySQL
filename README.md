# Student Portal API (FastAPI)

This project is a Student Management application built with FastAPI.

It provides:
- A server-rendered web UI (Jinja2 templates) to register, view, edit, search, and delete students.
- A REST API for student CRUD operations.
- SQLAlchemy ORM with configurable database connection.

By default, the app runs with SQLite (`student.db`) if no database environment variable is provided.

## Tech Stack

- Python 3.10+
- FastAPI + Uvicorn
- SQLAlchemy
- Jinja2 templates + static CSS
- Pydantic validation

## Features

- Create, read, update, and delete students
- Search students by name or course (dashboard)
- Web pages for dashboard, profile, and edit
- JSON API endpoints for integrations/automation

## API Endpoints

Base path: `/api/students`

- `POST /api/students/` → create student
- `GET /api/students/` → list students (`skip`, `limit` query params)
- `GET /api/students/{student_id}` → get one student
- `PUT /api/students/{student_id}` → update student
- `DELETE /api/students/{student_id}` → delete student

## Clone and Run (Windows)

### 1) Clone repository

```powershell
git clone <YOUR_REPOSITORY_URL>
cd Python-API
```

### 2) Create and activate virtual environment

```powershell
py -m venv venv
venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Then activate again:

```powershell
venv\Scripts\Activate.ps1
```

### 3) Install dependencies

```powershell
pip install -r requirements.txt
```

### 4) (Optional) Configure database via `.env`

Create a `.env` file in the project root only if you want a DB other than SQLite:

```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/student_db
```

If `.env` is not provided, SQLite is used automatically.

### 5) Run server

```powershell
uvicorn app.main:app --reload
```

Open:
- App UI: `http://127.0.0.1:8000/`
- API Docs: `http://127.0.0.1:8000/docs`

## Clone and Run (macOS)

### 1) Clone repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Python-API
```

### 2) Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) (Optional) Configure database via `.env`

Create a `.env` file in the project root only if you want a DB other than SQLite:

```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/student_db
```

If `.env` is not provided, SQLite is used automatically.

### 5) Run server

```bash
uvicorn app.main:app --reload
```

Open:
- App UI: `http://127.0.0.1:8000/`
- API Docs: `http://127.0.0.1:8000/docs`

## Quick Usage

1. Open the dashboard in browser.
2. Register students from the form.
3. Use search to filter by name/course.
4. Open profile, edit, or delete as needed.

## Notes

- Tables are created automatically on app startup.
- Default DB: SQLite file `student.db` in project root.
- To switch DB engine, set `DATABASE_URL` in `.env`.