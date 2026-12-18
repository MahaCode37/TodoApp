# FastAPI TodoApp ✅

A full-stack todo web application built with FastAPI. Users can register, log in and manage their own todos, and admins have extra routes. The app has REST APIs, server-rendered pages, JWT authentication and 27 automated tests.

🚀 **Live demo:** https://codingwithmaha-deployment.onrender.com

> The demo runs on a free plan, so the first load may take up to a minute while the server wakes up.

## Features

- User registration and login with **JWT** (OAuth2 password flow)
- Passwords hashed with **bcrypt**
- Create, read, update and delete todos (REST API)
- Separate **user** and **admin** routes with role-based access control
- Request validation with **Pydantic** models
- Server-rendered pages with **Jinja2** and **Bootstrap**: login, register, todo list, add and edit todo
- Database changes managed with **Alembic** migrations (for example, adding a phone number column)
- Secret key kept out of the code with environment variables

## Tech stack

Python, FastAPI, SQLAlchemy ORM, SQLite, Alembic, Pydantic, JWT, bcrypt, Jinja2, Bootstrap, pytest, Render

## Testing

The project has **27 automated tests** written with `pytest` and FastAPI's `TestClient`. They use dependency overrides and a separate test database, including async tests.

```bash
pytest
```

## Run it locally

1. Clone the repository:
   ```bash
   git clone https://github.com/MahaCode37/TodoApp.git
   cd TodoApp
   ```
2. Create and activate a virtual environment, then install the packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project folder:
   ```
   SECRET_KEY=your_secret_key
   ```
4. Apply the database migrations:
   ```bash
   alembic upgrade head
   ```
5. Start the server:
   ```bash
   python -m uvicorn main:app --reload
   ```
6. Open http://127.0.0.1:8000 in your browser. The interactive API docs are at http://127.0.0.1:8000/docs.

## What I learned

- Building and structuring REST APIs with FastAPI
- Authentication and authorization with JWT and bcrypt
- Database design with SQLAlchemy and schema changes with Alembic
- Writing automated tests with pytest and dependency overrides
- Deploying a web app to Render and keeping secrets out of source code

## Author

Mahadevi P – [GitHub](https://github.com/MahaCode37) | [LinkedIn](https://linkedin.com/in/mahadevip)
