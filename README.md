# Student Web App

A small web application built with Python and Flask for managing student records in the browser. Version 2 stores data in an SQLite database.

## Features

- View all students on a web page
- Add a student with a form (the database assigns the ID automatically)
- Search students by name
- Delete a student with a button
- SQL queries use parameters, which protects against SQL injection
- Templates escape user input, which protects against cross-site scripting (XSS)

## Versions

- **v2 (current):** data is stored in an SQLite database (`students.db`) and search was added.
- **v1.0:** data was stored in a JSON file. This version is kept as the `v1.0` tag in this repository.

## Technologies

- Python 3
- Flask (web framework and HTML templates)
- SQLite (built into Python through the `sqlite3` module)
- HTML

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/abelgmeskel/Student-Web-App.git
   cd Student-Web-App
   ```

2. Create and activate a virtual environment:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

4. Start the app:

   ```
   python app.py
   ```

5. Open http://127.0.0.1:5001 in your browser.

The database file `students.db` is created automatically the first time the app runs.

## Database Design

The database has one table, `students`:

| Column | Type    | Notes                                                |
| ------ | ------- | ---------------------------------------------------- |
| id     | INTEGER | Primary key, assigned automatically and never reused |
| name   | TEXT    | Required                                             |
| major  | TEXT    | Required                                             |

## Project Structure

```
Student-Web-App/
├── app.py              # Flask routes and database code
├── templates/
│   └── index.html      # Page template
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── .gitignore          # Files Git should not track
```

## What I Learned

- Connecting a Flask app to an SQLite database
- Writing `SELECT`, `INSERT`, `DELETE`, and `LIKE` queries with parameters
- Reading search terms from the address with `request.args`
- Using `GET` for reading and `POST` for changing data
- Using Git tags and branches to keep a working version while building a new one

## Author

Abel Gebremeskel
