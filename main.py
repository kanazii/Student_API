from fastapi import FastAPI
from database import get_connection
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}



@app.get("/students")
def get_students():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    db.close()

    return students

class Student(BaseModel):
    name: str
    course: str

@app.post("/students")
def add_student(student: Student):

    db = get_connection()
    cursor = db.cursor()

    sql = "INSERT INTO students (name, course) VALUES (%s, %s)"

    values = (student.name, student.course)

    cursor.execute(sql, values)

    db.commit()

    new_id = cursor.lastrowid

    cursor.close()
    db.close()

    return {
        "message": "Student registered successfully",
        "id": new_id,
        "name": student.name,
        "course": student.course
    }