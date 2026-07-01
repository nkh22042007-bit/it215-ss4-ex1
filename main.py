from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import re

app = FastAPI(title="Student Registration API")

student_counter = 1

class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=15, le=60)    
    phone: str 
    course: str
    note: Optional[str] = Field(default=None, max_length=200)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value):
        if not value.strip():
            raise ValueError("họ tên không được để trống!")
        return value
        
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not value.isdigit():
            raise ValueError("số điện thoại chỉ chứa số")
        
        if len(value) < 10 or len(value) > 11:
            raise ValueError("số điện thoại phải nằm trong khoảng 10 tới 11 số")
        
        return value
    
@app.post("/students/register")
def register_student(student: StudentRegister):
    global student_counter

    student_id = f"STU{student_counter:04d}"
    student_counter += 1

    return {
    "message": "Đăng ký học viên thành công",
    "student_id": student_id,
    "data": {
        "full_name": student.full_name.title(),
        "email": str(student.email).lower(),
        "age": student.age,
        "phone": student.phone,
        "course": student.course.lower(),
        "note": student.note.lower().strip() if student.note else None
    }
}