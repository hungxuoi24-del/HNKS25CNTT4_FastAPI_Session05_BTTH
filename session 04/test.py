from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Khởi tạo CSDL giả lập chứa danh sách sinh viên
student_db = [
    {"id": 1, "name": "Nguyễn Văn A", "course": "HTML", "age": 20},
    {"id": 2, "name": "Nguyễn Văn B", "course": "CSS", "age": 25},
    {"id": 3, "name": "Nguyễn Văn B", "course": "Python", "age": 22},
]

# Khởi tạo cấu trúc dữ liệu khi thêm mới sinh viên
class studentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    course: str
    age: int = Field(..., gt=18, lt=120)

@app.get("/")
def read_root():
    return {
        "message": "Chào mừng đến FastAPI"
    }

# Thiết lập API lấy danh sách sinh viên
@app.get("/students")
def get_student():
    # Trả về dữ liệu cho phía client
    return {
        "status": 200,
        "message": "Lấy danh sách sinh viên thành công.",
        "data": student_db
    }

@app.get("/students/{student_id}")
def get_student_detail(student_id: int): 
    # 1. Tìm kiếm sinh viên đầu tiên mà khơp với id, nếu ko tìm tháy trả vè none
    student = next((s for s in student_db if s["id"] == student_id), None)
    
    # 2. Xử lý nếu ko tìm thấy
    if student is None:
        raise HTTPException(
            status_code = 404,
            detail = "Không tìm thấy sinh viên"
        )
    
    return student

# API thêm mới sinh viên
@app.post("/students")
def create_student(student: studentCreate):
    # Tìm id lớn nhất hiện tại trong danh sách và tự tăng lên 1
        new_id = max((s["id"] for s in student_db), default=0) + 1
        
        # Sử dụng kỹ thuật để tạo ra đối tượng dict chứa toàn bọ thông tin của sinh viên
        # new_student = {
        #     "id": new_id,
        #     "name": student.name,
        #     "course": student.course,
        #     "age": student.age
        # }


        # Sử dụng kỹ thuật anpack để gộp dữ liệu trong dict
        new_student = {"id": new_id, **student.dict()}

        # thêm sinh viên vào list
        student_db.append(new_student)

        # Trả về response cho phía client
        return {
             "statusCode": 201,
             "message": "Thêm mới sinh viên thành công",
             "data": new_student
        }


# inumerate()
# Lấy ra cả vị trí và giá trị của từng phần tử trong list
for index, student in enumerate(student_db):
    print (f"Vị trí: {index}, element: {student}")

# API CẬP NHẬT SINH VIÊN
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student_update:studentCreate
):
     # Sử dụng enumerate() để duyệt và lấy ra vị trí của sinh viên trong list cần cập nhật
    for index, s in enumerate(student_db):
        # Nếu tìm thấy id trùng khớp
        if s["id"] == student_id:
            # Cập nhật các trường thông tin mới từ clien gửi lên
            student_db[index].update(student_update.dict())
            # Trả về kết quả cho phía client
            return {
                "statusCode": 200,
                "message": "Cập nhật sinh viên thành công",
                "dâta": student_db[index]
            }
        
    raise HTTPException(status_code=404, detail="Không tìm thấy thông tin sinh viên")
    
# API xóa sinh viên theo Id
@app.delete("/student/{student_id}", status_code=204)
def delete_student(student_id: int):
    # Duyệt qua danh sách để tìm kiếm sinh viên theo ID
    for index, student in enumerate(student_db):
        if student["id"] == student_id:
            student_db.pop(index)
            return
    
    # Nếu ko tìm thấy ném ra lỗi 404
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy sinh viên cần xóa."
    )
