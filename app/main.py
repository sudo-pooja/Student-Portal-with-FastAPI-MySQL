from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import Optional

from app.database import engine, Base, SessionLocal
from app import models, crud, schemas
from app.routes import student   
app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def dashboard(request: Request, db: Session = Depends(get_db), q: Optional[str] = None):
    students = crud.get_students(db, search=q)
    return templates.TemplateResponse("index.html", {"request": request, "students": students})

@app.get("/students/{student_id}", response_class=HTMLResponse, include_in_schema=False)
def view_student(student_id: int, request: Request, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)
    if not student:
        return HTMLResponse(content="Student not found", status_code=404)
    return templates.TemplateResponse("student_profile.html", {"request": request, "student": student})

@app.get("/students/{student_id}/edit", response_class=HTMLResponse, include_in_schema=False)
def edit_student_form(student_id: int, request: Request, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)
    if not student:
        return HTMLResponse(content="Student not found", status_code=404)
    return templates.TemplateResponse("edit_student.html", {"request": request, "student": student})

@app.post("/students/{student_id}/edit", response_class=HTMLResponse, include_in_schema=False)
def update_student(
    student_id: int,
    request: Request,
    name: str = Form(...),
    age: int = Form(...),
    course: str = Form(...),
    db: Session = Depends(get_db)
):
    updated = crud.update_student(db, student_id, {
        "name": name,
        "age": age,
        "course": course
    })
    if not updated:
        return HTMLResponse(content="Student not found", status_code=404)
    return RedirectResponse(url=f"/students/{student_id}", status_code=303)

@app.post("/students/{student_id}/delete", include_in_schema=False)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    crud.delete_student(db, student_id)
    return RedirectResponse(url="/", status_code=303)

@app.post("/students/form", response_class=HTMLResponse, include_in_schema=False)
def create_student_form(
    request: Request,
    name: str = Form(...),
    age: int = Form(...),
    course: str = Form(...),
    db: Session = Depends(get_db)
):
    student_data = schemas.StudentCreate(
        name=name,
        age=age,
        course=course
    )
    student = crud.create_student(db, student_data)
    return templates.TemplateResponse("student_card.html", {"request": request, "student": student})

# Include API routes (JSON endpoints)
app.include_router(student.router)
