# API Reference

Base path: `/api/students`

## Endpoints

- `POST /api/students/` → Create student
- `GET /api/students/` → List students (`skip`, `limit` query params)
- `GET /api/students/{student_id}` → Get one student
- `PUT /api/students/{student_id}` → Update student
- `DELETE /api/students/{student_id}` → Delete student

## Notes

- Responses are JSON.
- Validation is handled by Pydantic schemas.
