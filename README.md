# Student Web App

A small web application built with Python and Flask for managing student records in the browser. Students are stored in a local JSON file, so data is kept between runs.

## Features

- View all students on a web page
- Add a student with a form
- Delete a student with a button
- Automatic saving to `students.json`

## Technologies

- Python 3
- Flask (web framework and HTML templates)
- HTML
- JSON for data storage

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

## Project Structure

```
Student-Web-App/
├── app.py              # Flask routes and data handling
├── templates/
│   └── index.html      # Page template
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── .gitignore          # Files Git should not track
```

The app creates `students.json` the first time a student is added.

## What I Learned

- Building routes and handling GET and POST requests in Flask
- Rendering HTML pages with Jinja2 templates
- Reading form data and validating it on the server
- Keeping dependencies in `requirements.txt` and using a virtual environment per project
- Reusing and extending code from an earlier command-line project

## Author

Abel Gebremeskel
