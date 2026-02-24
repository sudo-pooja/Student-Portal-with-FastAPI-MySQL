# Getting Started

This guide covers local setup and running the Student Portal API.

## Prerequisites

- Python 3.10+
- `pip`

## 1) Clone repository

### Windows (PowerShell)

```powershell
git clone <YOUR_REPOSITORY_URL>
cd Python-API
```

### macOS/Linux

```bash
git clone <YOUR_REPOSITORY_URL>
cd Python-API
```

## 2) Create and activate virtual environment

### Windows (PowerShell)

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

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3) Install dependencies

```bash
pip install -r requirements.txt
```

## 4) Optional database configuration

Create a `.env` file in the project root only if you want a DB other than SQLite:

```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/student_db
```

If `.env` is not provided, SQLite is used automatically.

## 5) Run the server

```bash
uvicorn app.main:app --reload
```

Open:

- App UI: `http://127.0.0.1:8000/`
- API Docs: `http://127.0.0.1:8000/docs`
