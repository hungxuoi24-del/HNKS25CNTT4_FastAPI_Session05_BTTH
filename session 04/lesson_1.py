from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

# Định nghĩa dữ liệu đầu vào bằng cách kế thừa Basemodel cyar pydantic
class StudentCreate(BaseModel):
    # Ràng buộc độ dài tên từ 2 đến 100 ký tự
    name: str = Field(min_length = 2, max_length=100)
    age: int = Field(gt=1, lt=100, description="Độ tuổi ko hợp lệ")
    score: float 
    email: Optional[str] = None # Trường tùy chọn, mặc định giá trị là none

# Lấy danh sách sinh viên kèm theo tìm kiếm, phân trang
@app.get("/students")
def get_students(
    current_page: int,
    course: str = None, # Tham số lọc theo tên lớp, nhận kiểu dữ liệu chuỗi
    limit: int = 10, #Giới hạn số lượng bản ghi trả về, kiểu dữ liệu số nguyên
    skip: int = 0 # Bỏ qua bao nhiêu bản ghi ban đầu
):
    # Trả về kết quả dạng Json đại diện cho dữ liệu từ server trả về cho client
    return {
        "current_page": current_page,
        "course": course,
        "limit": limit,
        "skip": skip
    }

# Định nghĩa tài nguyên cho API lấy thông tin chi tiết sinh viên theo id
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return f"Id của sinh viên cần lấy là: {student_id}"

# Cách 1: Không khuyên khích - truyền dữ liệu phức tạp thông qua query parameter
# @app.post("/students")
# def create_student(
#     name: str,
#     age: int,
#     score: int
#     ):
#     # Dữ liệu hiển thị trực tiếp trên URL: /students?naem=Nam&age=20&score=10
#     return {
#         "status": "success",
#         "name": name,
#         "age": age,
#         "score": score
#     }


# Cách 2: Truyền dữ liệu bằng json body
@app.post("/Students")
def create_student(student: StudentCreate):
    # ĐỐi tượng student lúc này đã được validate và parse tự động thành dữ liệu của python
    return {
        "status": "success",
        "message": "Tạo sinh viên thành công",
        "data": student
    }


# Endpoin GET / students nhận vào các tham số Query parameter
# @app.get("/students")
# def get_students(course: Optional[str]: None, limit: int = 10, skip: int = 0):


# Endpoin thêm sinh viên 
@app.post("/students")
def create_student(student: StudentCreate):
    return {
        "message": "Thêm thành công",
        "student": student
    }








