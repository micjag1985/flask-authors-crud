# Library Authors Manager (Full Stack CRUD App)

A full-stack web application built with **Python**, **Flask**, **SQLAlchemy**, **Jinja2**, and **JavaScript**. It allows users to view, search in real time, add, edit, and delete authors stored in a relational **SQLite** database.

## Features
- **Real-time Search:** Instant client-side filtering powered by JavaScript + backend SQL search (`GET`).
- **Full CRUD Operations:** Create (`POST`), Read (`GET`), Update (`GET/POST`), and Delete (`POST`) records with confirmation dialogs and form validation.
- **Auto-initialization:** Automatically creates the SQLite database and populates sample data on first run.

## Tech Stack
- Python 3, Flask, Flask-SQLAlchemy (SQLite)
- HTML5, CSS3, Jinja2 Templates
- Vanilla JavaScript (ES6)

## How to Run Locally
1. Clone the repository and navigate to the project folder.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0` in your browser.