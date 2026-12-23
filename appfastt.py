from celery_app import celery
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
import sqlite3
from celery.result import AsyncResult
from celery_app import log_information


app = FastAPI()

DB_PATH = r"C:\Users\hp\Desktop\Flask api\djangoapp\db.sqlite3"

class Student(BaseModel):
    name: str
    age: int
    
def database_connection():
    connect = sqlite3.connect(DB_PATH)
    connect.row_factory = sqlite3.Row
    return connect

@app.post("/students")
def create_student(student: Student):

    connect_db = database_connection()
    cursor = connect_db.cursor()

    cursor.execute(
        """
        INSERT INTO appdjango_student (name, age)
        VALUES (?, ?)
        """,
        (student.name, student.age)
    )

    connect_db.commit()

    student_id = cursor.lastrowid

    connect_db.close()

    return {
        "message": "Student created successfully",
        "id": student_id
    }


@app.get("/students")
def get_students():

    conn = database_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appdjango_student")

    students = cursor.fetchall()

    conn.close()

    return {
        "students": [dict(student) for student in students]
    }


@app.get("/students/{student_id}")
def get_student(student_id: int):

    connect_db = database_connection()
    cursor = connect_db.cursor()

    cursor.execute(
        "SELECT * FROM appdjango_student WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    connect_db.close()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return dict(student)

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    connect_db = database_connection()
    cursor = connect_db.cursor()

    cursor.execute(
        """
        UPDATE appdjango_student
        SET name = ?, age = ?
        WHERE id = ?
        """,
        (student.name, student.age, student_id)
    )

    connect_db.commit()

    if cursor.rowcount == 0:
        connect_db.close()
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    connect_db.close()

    return {
        "message": "Student updated successfully"
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    connect_db = database_connection()
    cursor = connect_db.cursor()

    cursor.execute(
        "DELETE FROM appdjango_student WHERE id = ?",
        (student_id,)
    )

    connect_db.commit()

    if cursor.rowcount == 0:
        connect_db.close()
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    connect_db.close()

    return {
        "message": "Student deleted successfully"
    }

@app.post("/notify/")
async def user_inform(request: Request):

    data = await request.json()
    msg = data["msg"]

    task = log_information.delay(msg)

    return {
        "message": "Information sent successfully",
        "task_id": task.id
    }