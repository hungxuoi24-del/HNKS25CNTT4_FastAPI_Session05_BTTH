from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nam"},
    {"id": 2, "name": "An"},
    {"id": 3, "name": "Binh"}
]

@app.get("/students")
def get_students():
    return students