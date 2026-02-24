# Data Flow

This document explains how data moves through the Student Portal API for both web pages and JSON API calls.

## 1) Create Student Flow

1. User submits form (UI) or sends `POST /api/students/` (API).
2. Route handler receives payload and validates it using Pydantic schema.
3. Route calls CRUD function in `app/crud.py`.
4. CRUD creates SQLAlchemy model instance and commits via DB session.
5. Database stores the row and returns generated data (for example, student ID).
6. Route returns:
   - Redirect/rendered page for UI flow, or
   - JSON response for API flow.

## 2) Read/List Student Flow

1. User opens dashboard/profile page or calls `GET` API endpoints.
2. Route reads query/path parameters (`skip`, `limit`, `student_id`, search text).
3. CRUD executes SQLAlchemy query.
4. Results are returned to route.
5. Route returns rendered template (UI) or JSON payload (API).

## 3) Update Student Flow

1. User submits edit form or sends `PUT /api/students/{student_id}`.
2. Route validates input schema.
3. CRUD fetches target record, applies updates, and commits transaction.
4. Updated record is returned.
5. Route responds with updated UI state or JSON data.

## 4) Delete Student Flow

1. User triggers delete from UI or sends `DELETE /api/students/{student_id}`.
2. Route calls CRUD delete function.
3. CRUD loads and removes record, then commits.
4. Route returns confirmation (UI redirect/message or API JSON).

## Session and Transaction Notes

- Each request uses a database session dependency.
- CRUD functions perform commit/refresh where needed.
- Errors (validation or missing record) are returned as appropriate HTTP responses.
