from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional
from . import models, schemas

# CREATE
def create_student(db: Session, student: schemas.StudentCreate):
    new_student = models.Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

# READ (by ID)
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

# READ (all students)
def get_students(db: Session, search: Optional[str] = None, skip: int = 0, limit: int = 100):
    query = db.query(models.Student)
    if search:
        query = query.filter(
            or_(
                models.Student.name.ilike(f"%{search}%"),
                models.Student.course.ilike(f"%{search}%")
            )
        )
    return query.offset(skip).limit(limit).all()

# UPDATE
def update_student(db: Session, student_id: int, updated_data: dict):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student:
        for key, value in updated_data.items():
            setattr(student, key, value)
        db.commit()
        db.refresh(student)
    return student

# DELETE
def delete_student(db: Session, student_id: int):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student:
        db.delete(student)
        db.commit()
        return True
    return False
