from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

class Student(BaseModel):
    name: str
    cgpa: float
    grade: str

# In-memory student database using a dictionary
students_db: Dict[float, Student] = {}

# Create (POST): add a student with a unique ID
@app.post("/students/{student_id}", response_model=Student)
async def create_student(student_id: float, student: Student):
    if student_id in students_db:
        raise HTTPException(status_code=400, detail="Student already exists")
    students_db[student_id] = student
    return student

# Read all (GET): get all students
@app.get("/students", response_model=Dict[float, Student])
async def read_students():
    return students_db

# Read one (GET): get a student by ID
@app.get("/students/{student_id}", response_model=Student)
async def read_student(student_id: float):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    return students_db[student_id]

# Update (PUT): update student details by ID
@app.put("/students/{student_id}", response_model=Student)
async def update_student(student_id: float, student: Student):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    students_db[student_id] = student
    return student

# Delete (DELETE): remove a student by ID
@app.delete("/students/{student_id}")
async def delete_student(student_id: float):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    del students_db[student_id]
    return {"message": "Student deleted"}
