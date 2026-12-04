from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app= FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Student(BaseModel):
    id:int
    name: str
    age: int
    grade: str
students = [
    Student(id=1, name="John Doe", age=20, grade="A"),
    Student(id=2, name="Jane Smith", age=22, grade="B"),
]
@app.get("/students")
def get_students():
    return students
@app.post("/students")
def create_student(new_student: Student):
    students.append(new_student)
    return new_student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for i, student in enumerate(students):
        if student.id == student_id:
            students[i] = updated_student
            return updated_student
    return {"error": "Student not found"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i, student in enumerate(students):
        if student.id == student_id:
            del students[i]
            return {"message": "Student deleted successfully"}
    return {"error": "Student not found"}
