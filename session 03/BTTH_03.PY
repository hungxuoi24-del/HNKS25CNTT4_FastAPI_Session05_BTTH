from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True
    }
]

# API 1: Thống kê số lượng sách 
@app.get("/books/statistics")
def get_statistics():
    total_book = len(books)

    available_books = len([b for b in books if b["is_available"] == True])
    borrowed_books = total_book - available_books

    return{
        "total_books": total_book,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

# API 2: Lấy danh sách thể loại sách
@app.get("/books/categories")
def get_category():
    categories = list(set([b["category"] for b in books]))
    return {
        "categories": categories
    }

# API 3: Lấy sách mới nhất
@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {
            "message": "No books available"
        }
    
    latest_book = books[0]

    for b in books:
        if b["year"] > latest_book["year"]:
            latest_book = b
    
    return latest_book
