# Expense Tracker

A backend API for tracking personal expenses, built with FastAPI, PostgreSQL, and SQLAlchemy. Includes JWT-based authentication, with all transaction data scoped to the authenticated user.

## Features

- User registration and login with hashed passwords (bcrypt via passlib)
- JWT-based authentication (`python-jose`)
- Full CRUD for transactions (create, read, update, delete)
- Transactions are scoped per user — users can only view, edit, or delete their own data
- Category management (create, read)
- Auto-generated interactive API docs via Swagger (`/docs`)

## Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Auth:** JWT (python-jose), password hashing via passlib (bcrypt)
- **Validation:** Pydantic

## Project Structure

```
expense-tracker/
├── app/
│   ├── main.py           # API routes
│   ├── models.py          # SQLAlchemy models (User, Category, Transaction)
│   ├── schemas.py          # Pydantic schemas (request/response shapes)
│   ├── database.py          # DB connection, session handling
│   ├── auth.py            # Password hashing, JWT creation/verification
│   └── create_tables.py      # Script to create tables from models
├── .env.example           # Template for required environment variables
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Clone the repo:
   ```bash
   git clone <repo-url>
   cd expense-tracker
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\Activate.ps1   # Windows
   source venv/bin/activate     # Mac/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a PostgreSQL database (e.g. `expense_tracker`).

5. Copy `.env.example` to `.env` and fill in your actual values:
   ```
   DATABASE_URL=postgresql://postgres:your_password@localhost:5432/expense_tracker
   SECRET_KEY=your_generated_secret_key
   ```
   Generate a secret key with:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

6. Create the database tables:
   ```bash
   cd app
   python create_tables.py
   ```

7. Run the server:
   ```bash
   uvicorn main:app --reload
   ```

8. Open `http://127.0.0.1:8000/docs` for interactive API docs.

## API Overview

| Method | Endpoint | Auth required | Description |
|---|---|---|---|
| POST | `/register` | No | Create a new user |
| POST | `/login` | No | Log in, returns a JWT |
| POST | `/categories` | No | Create a category |
| GET | `/categories` | No | List all categories |
| POST | `/transactions` | Yes | Create a transaction (attached to logged-in user) |
| GET | `/transactions` | Yes | List the logged-in user's transactions |
| PUT | `/transactions/{id}` | Yes | Update a transaction (must be owned by the user) |
| DELETE | `/transactions/{id}` | Yes | Delete a transaction (must be owned by the user) |

To use authenticated endpoints via `/docs`, click **Authorize** and log in with your registered email/password.

## Design Notes

- **Categories are global**, not user-specific — this is intentional. Categories act as shared reference data (e.g. "Food", "Transport") rather than personal data, so all users draw from the same list.
- **Transaction ownership is fully server-enforced.** The `user_id` on a transaction is never taken from client input — it's derived from the authenticated user's JWT, both on creation and when checking permission to update/delete.

## Roadmap

- Frontend (vanilla JS) for interacting with the API
- Spending analytics / charts by category and time period
