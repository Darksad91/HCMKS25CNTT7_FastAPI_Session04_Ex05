from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

students = [
    {
        "id": 1,
        "full_name": "Nguyen Van A",
        "email": "vana@example.com",
        "age": 20,
        "phone": "0987654321",
        "course": "python",
        "note": "Muon hoc lop buoi toi",
    }
]
next_id = 2


class studentSchema(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: int
    phone: str = Field(min_length=10, max_length=11)
    course: str
    note: str = Field(max_length=200)


@app.post("/students/register")
def create_students(student: studentSchema):
    global next_id
    if student.email.strip() == "":
        return {"ERROR": "EMAIL KHÔNG ĐƯỢC ĐỂ TRỐNG!"}

    if student.age < 15 or student.age > 60:
        return {"Error": "Tuổi từ 15 đến 60!"}
    is_found = True
    for items in students:
        if items["email"] == student.email:
            is_found = False
    if is_found == False:
        return {"message": "Email trùng!"}
    new_students = {
        "id": next_id,
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "phone": student.phone,
        "course": student.course,
        "note": student.note,
    }

    students.append(new_students)
    next_id += 1
    return {"Message": "Thêm thành công", "Data": students}


