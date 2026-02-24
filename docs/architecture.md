# Architecture

## Overview

The application follows a layered FastAPI architecture:

- **Presentation layer**
  - Server-rendered pages using Jinja2 templates in `app/templates/`
  - Static assets (CSS) in `app/static/`
- **API layer**
  - Route handlers in `app/routes/student.py`
  - Main app wiring in `app/main.py`
- **Business/data access layer**
  - CRUD operations in `app/crud.py`
  - Data validation/serialization in `app/schemas.py`
- **Persistence layer**
  - SQLAlchemy models in `app/models.py`
  - Engine/session setup in `app/database.py`
  - Backed by SQLite by default (`student.db`) or `DATABASE_URL` from `.env`

## Component Responsibilities

- `app/main.py`
  - Initializes FastAPI app
  - Mounts static files
  - Includes student routes
  - Creates tables on startup
- `app/routes/student.py`
  - Handles UI + API HTTP requests for student features
- `app/crud.py`
  - Encapsulates database operations (create, read, update, delete, search)
- `app/models.py`
  - Defines database schema through SQLAlchemy models
- `app/schemas.py`
  - Defines request/response schemas via Pydantic
- `app/database.py`
  - Creates SQLAlchemy engine, session local, and base metadata

## High-Level Diagram (Logical)

```mermaid
flowchart TD
    A[Browser / API Client] --> B[FastAPI Routes<br/>student]
    B --> C[CRUD Layer]
    C --> D[SQLAlchemy Models + Session]
    D --> E[Database<br/>SQLite / MySQL / Other]
```
