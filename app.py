from flask import Flask, render_template

app = Flask(__name__)

students = [
    {"id": 1, "name": "Alice Johnson", "major": "Information Systems"},
    {"id": 2, "name": "Daniel Bekele", "major": "Computer Science"},
    {"id": 3, "name": "Sara Tesfaye", "major": "Software Engineering"},
]


@app.route("/")
def home():
    return render_template("index.html", students=students)


if __name__ == "__main__":
    app.run(debug=True, port=5001)