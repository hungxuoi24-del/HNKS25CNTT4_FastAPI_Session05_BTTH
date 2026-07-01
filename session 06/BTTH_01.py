from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, BeforeValidator
from typing import Annotated, Optional

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CreateCourse(BaseModel):
    code: Annotated[str, BeforeValidator(lambda c: c.upper() if isinstance(c, str) else c)]
    name: str = Field(min_length=1)
    duration: int = Field(gt = 0)
    fee: int = Field(ge = 0)

# THÊM KHÓA HỌC
@app.post("/courses")
def create_course(course: CreateCourse):
    new_id = max([c["id"] for c in courses], default=0) + 1
    for c in courses:
        if c["code"] == course.code:
            return {
                "message": "Mã khóa học đã tồn tại"
            }
    
    new_course = {
        "id": new_id,
        **course.dict()
    }

    courses.append(new_course)
    return{
        "statusCode": 201,
        "message": "Thêm khóa học mới thành công",
        "data": new_course
    }

# LẤY DANH SÁCH KHÓA HỌC
@app.get("/courses")
def get_courses():
    return {
        "message": "Danh sách khóa học",
        "data": [c for c in courses]
    }
    
# LẤY CHI TIẾT KHÓA HỌC
@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return {
                "message": f"Đã tìm thấy khóa học có id là: {course_id}",
                "data": c
            }
    
    raise HTTPException(status_code=404, detail="Không tìm thấy mã khóa học trong danh sách!")

# CẬP NHẬT KHÓA HỌC
@app.put("/courses/{course_id}")
def update_course(course_id:int, course_update: CreateCourse):
    for c in courses:
        if c["id"] == course_id:
            c.update(course_update.dict())
            return {
                "statusCode": 200,
                "message": "Cập nhật khóa học thành công",
                "data": c
            }
        
    raise HTTPException(status_code=404,detail="Không tìm thấy khóa học trong danh sách!")

# XÓA KHÓA HỌC
@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            courses.remove(c)
            return {
                "statusCode": 204,
                "message": "Xóa khóa học thành công",
            }
        
    raise HTTPException(status_code=404,detail="Không tìm thấy khóa học trong danh sách!")

# MỞ RỘNG API
@app.get("/courses")
def get_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[int] = None,
    max_fee: Optional[int] = None
):
    filtered_course = courses

    if keyword:
        final_keyword = keyword.lower()
        filtered_course = [c for c in filtered_course if final_keyword in c["code"].lower() or final_keyword in c["name"].lower()]

    if min_fee is not None:
        if min_fee < 0:
            min_fee = 0
        filtered_course = [c for c in filtered_course if c["fee"] >= min_fee]

    if max_fee is not None:
        if max_fee < 0:
            max_fee = 0
        filtered_course = [c for c in filtered_course if c["fee"] <= max_fee]

    return {
        "message": "Danh sách khóa học",
        "data": filtered_course
    }    
    