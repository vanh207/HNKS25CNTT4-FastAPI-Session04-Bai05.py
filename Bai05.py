from fastapi import FastAPI
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, EmailStr
import random
import string

app = FastAPI()

class Phone_have_char(Exception):
    pass 

@app.exception_handler(Phone_have_char)
async def phone_have_the_char(request:Request, exc:Phone_have_char):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Số điện thoại phải tất cả là số !"
        }
    )
    

class Student(BaseModel):
    full_name: str = Field(..., min_length=3, description="Nhập họ tên của học sinh")
    email: EmailStr
    age: int = Field(..., gt=14, lt=61, description="Nhập tuổi của học sinh")
    phone: str = Field(..., min_length=10, max_length=10)
    course: str = Field(default="Pythỏn")
    note: str = Field(..., max_length=200)


students: list[dict[str, int|str]] = [
    {
        "id": "SV9223",
        "full_name": "Nguyen Van A",
        "email": "Nva@gamil.com",
        "age": 18,
        "phone": "0987654321",
        "course": "Sikibidi",
        "note": "Muốn ăn gà rán"
    }
]

def create_random_code() -> str:
    characters = string.ascii_uppercase + string.digits
    code = "SV"+"".join(random.choices(characters, k =4))
    return code

@app.post("/students/register")
def register_student(student: Student):
    if not student.phone.isdigit():
        raise Phone_have_char()
    student.full_name = student.full_name.strip().title()
    student.course = student.course.title()
    while True:
        code = create_random_code()
        if not any(stu["id"]== code for stu in students):
            break 
    data: dict[str, str|int]= {
        "id": code,
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "phone": student.phone,
        "course": student.course,
        "note": student.note,
    }
    
    students.append(data)
    return {
        "detail": "Thêm học sinh thành công !"
    }
    