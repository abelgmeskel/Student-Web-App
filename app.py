import json
import os
import sqlite3

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = "students.json"

DB_FILE = "students.db"


def init_db():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            major TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


init_db()


def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_students():
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


def get_connection():
    connection = sqlite3.connect(DB_FILE)
    connection.row_factory = sqlite3.Row
    return connection


def get_next_id():
    highest = 0
    for student in students:
        if student["id"] > highest:
            highest = student["id"]
    return highest + 1


@app.route("/")
def home():
    query = request.args.get("q", "").strip()
    connection = get_connection()
    if query:
        rows = connection.execute(
            "SELECT id, name, major FROM students WHERE name LIKE ? ORDER BY id",
            ("%" + query + "%",),
        ).fetchall()
    else:
        rows = connection.execute(
            "SELECT id, name, major FROM students ORDER BY id"
        ).fetchall()
    connection.close()
    return render_template("index.html", students=rows, query=query)


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"].strip()
    major = request.form["major"].strip()
    if name and major:
        connection = get_connection()
        connection.execute(
            "INSERT INTO students (name, major) VALUES (?, ?)",
            (name, major),
        )
        connection.commit()
        connection.close()
    return redirect(url_for("home"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    connection = get_connection()
    connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
    connection.commit()
    connection.close()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)