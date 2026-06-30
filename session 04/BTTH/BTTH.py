from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

# API 1: Lấy danh sách khóa học
@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

# API 2: Lọc khóa học bằng Query Parameters
@app.get("/courses/search")
def search_course(mode: str = None, category: str = None):
    filtered_course = courses

    if mode:
        filtered_course = [c for c in courses if c["mode"].lower() == mode.lower()]

    if category:
        filtered_course = [c for c in courses if c["category"].lower() == category.lower()]

    if not filtered_course:
        return {
            "message": "Không tìm thấy khóa học" 
        } 
    
    return filtered_course

# API 3: Lấy chi tiết khóa học bằng Path Parameters
@app.get("/courses/{course_id}")
def detail_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": c
            }

    return {
        "message": "Không tìm thấy khóa học"
    }


