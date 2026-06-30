# Bước 1 Import class FastAPI từ thư viện vừa cài đặt
from fastapi import FastAPI

# Bước 2: Tạo ra 1 thức thể (íntance) của chính fast API
app = FastAPI()

# Định nghĩa đường dẫn gốc "/" bằng phương thức GET (HTTP method)

@app.get("/")
def get_rood(): 
    # Hàm trả về 1 dictionary, Fast API sẽ chuyển đổi thành dạng JSON
    return {"message": "Hello ahsdasd"}

# Định nghĩa các routing cho API chuẩn restful
# 1. GET - lấy danh sách toàn bộ sinh viên
@app.get(("/students"))
def get_students():
    print("Lấy danh sách viên viên")
    return {
        "id": 1,
        "name": "Nguyễn Văn A"
    }

# 2. POST - Tạo sinh viên mới 
@app.post("/students")
def create_student():
    print("Thêm mới sinh viên")
    return {"message": "Thêm mới thành công"}


# 3. PUT - Cập nhật toàn bộ thông tin sinh viên theo id
@app.put("/students/{student_id}")
def update_student(student_id: int):
    print(f"Cập nhật sinh viên có id là: {student_id}")

    return {"message": f"Đã cập nhật thành công cho sinh viene có id: {student_id}"}

# 4. PATCH _ Cập nhật một phần nhỏ thông tinh của sinh viên
@app.patch("/student/{student_id}")
def patch_student(student_id: int):
    print(f"Đã capajnhata 1 phần dữ liệu của sinh viên có id là: {student_id}")
    return {"message": f"Đã cập nhật thành công cho sinh viene có id: {student_id}"}


# 5. DELETE - Xóa vĩnh viễn thông tin của sinnh viên theo id
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    print(f"Xóa thành công sinh viên có id là: {student_id}")
    return {"message": f"Đã xóa thành công sinh viên có id là: {student_id}"}