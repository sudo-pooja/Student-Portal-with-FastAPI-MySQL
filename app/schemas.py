from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., ge=5, le=100)  
    course: str = Field(..., min_length=2, max_length=50)

class StudentOut(StudentCreate):
    id: int
    class Config:
        orm_mode = True
