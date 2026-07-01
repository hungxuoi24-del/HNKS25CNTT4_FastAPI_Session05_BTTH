from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, BeforeValidator
from typing import Annotated, Optional

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class CreateStudent(BaseModel):
    code: Annotated[str, BeforeValidator(lambda s: s.upper() if isinstance(s, str) else s)]
    name: Annotated[str, BeforeValidator(lambda s: s.title() if isinstance(s, str) else s)]
    email: str = Field(min_length=1)
    age: int = Field(ge=0, lt=120)

# THÊM HỌC VIÊN 
@app.post("/students", status_code=201)
def create_student(student: CreateStudent):
    new_id = max([s["id"] for s in students], default=0) + 1
    for s in students:
        if s["code"] == student.code:
            raise HTTPException(status_code=409, detail="Mã sinh viên đã tồn tại!")

    new_student = {
        "id": new_id,
        **student.model_dump()
    }

    students.append(new_student)
    return {
        "message": "Thêm học viên mới thành công",
        "data": new_student
    }
     
# LẤY DANH SÁCH HỌC VIÊN
@app.get("/students")
def get_students():
    return{
        "message": "Danh sách học viên",
        "data": [s for s in students]
    }

# LẤY CHI TIẾT HỌC VIÊN
@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return{
                "message": f"Đã tìm thấy sinh viên có id:{s['id'id']}",
                "data": s
            }

    raise HTTPException(status_code=404, detail="ID không tồn tại!")

# CẬP NHẬT HỌC VIÊN
@app.put("/students/{student_id}",status_code=200)
def update_student(student_id: int, student_update: CreateStudent):
    student = next((s for s in students if s["id"] == student_id), None)

    if student is None:
        raise HTTPException(status_code=404, detail="ID không tồn tại!")
    
    for s in students:
        if s["code"] == student_update.code and s["id"] != student_id:
            raise HTTPException(status_code=409, detail="Mã học viên đã tồn tại")

    student.update(student_update.model_dump())      
    return {
        "message": "Cập nhật thành công",
        "data": student
    }

# XÓA HCOJ VIÊN
@app.delete("/students/{student_id}",status_code=200)
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return{
                "message": "Xóa học viên thành công!"
            }

    raise HTTPException(status_code=404, detail="ID không tồn tại")

# TIM KIẾM VÀ LỌC
@app.get("/students/search")
def filter_students(
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None
):
    filtered_student = students

    if keyword:
        final_keyword = keyword.lower()
        filtered_student = [s for s in filtered_student if final_keyword in s["name"].lower() or final_keyword in s["code"].lower() or final_keyword in s["email"].lower()]

    if min_age is not None:
        if min_age < 0:
            min_age = 0
        filtered_student = [s for s in filtered_student if s["age"] >= min_age]
    
    if max_age is not None:
        if max_age < 0:
            max_age = 0
        filtered_student = [s for s in filtered_student if s["age"] <= max_age]

    return {
        "message": "Danh sách sau khi lọc",
        "data": filtered_student
    }