from fastapi import FastAPI

app = FastAPI()

# Danh sách dữ liệu giả định đề bài cho
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# Định nghĩa endpoint GET /students/active theo yêu cầu
@app.get("/students/active")
def get_active_students():
    # Sử dụng list comprehension để lọc ra những sinh viên có status là 'active'
    active_students = [s for s in students if s["status"] == "active"]
    
    # Ràng buộc & Bẫy dữ liệu: Nếu không có sinh viên nào 'active'
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # Kết quả mong đợi khi có dữ liệu
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }