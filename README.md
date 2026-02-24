# Student Portal API (FastAPI)

This project is a Student Management application built with FastAPI.

It provides:

- A server-rendered web UI (Jinja2 templates) to register, view, edit, search, and delete students.
- A REST API for student CRUD operations.
- SQLAlchemy ORM with configurable database connection.

By default, the app runs with SQLite (`student.db`) if no database environment variable is provided.

## Documentation

- [Getting Started](docs/getting-started.md)
- [API Reference](docs/api-reference.md)
- [Usage Guide](docs/usage-guide.md)
- [Architecture](docs/architecture.md)
- [Data Flow](docs/data-flow.md)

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

## Quick Start

See [Getting Started](docs/getting-started.md).

## API

See [API Reference](docs/api-reference.md).

## Usage

See [Usage Guide](docs/usage-guide.md).