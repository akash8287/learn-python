
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DB_PATH = r"C:\Users\hp\Desktop\Flask api\djangoapp\db.sqlite3"


def database_connection():
    connect_db = sqlite3.connect(DB_PATH)
    connect_db.row_factory = sqlite3.Row
    return connect_db

@app.route("/students", methods=["POST"])
def create_student():

    data = request.get_json()

    connect = database_connection()
    cursor = connect.cursor()

    cursor.execute(
        """
        INSERT INTO appdjango_student (name, age)
        VALUES (?, ?)
        """,
        (data["name"], data["age"])
    )

    connect.commit()

    student_id = cursor.lastrowid

    connect.close()

    return jsonify({
        "message": "Student created successfully",
        "id": student_id
    }), 201


@app.route("/students", methods=["GET"])
def get_students():

    conn = database_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appdjango_student")

    students = cursor.fetchall()

    conn.close()

    return jsonify([dict(student) for student in students])


# READ - GET SINGLE STUDENT
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):

    conn = database_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM appdjango_student WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    return jsonify(dict(student))

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):

    data = request.get_json()

    conn = database_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE appdjango_student
        SET name = ?, age = ?
        WHERE id = ?
        """,
        (data["name"], data["age"], student_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"message": "Student not found"}), 404

    conn.close()

    return jsonify({
        "message": "Student updated successfully"
    })


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    conn = database_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM appdjango_student WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"message": "Student not found"}), 404

    conn.close()

    return jsonify({
        "message": "Student deleted successfully"
    })


if __name__ == "__main__":
    app.run(debug=True, port=3000)
