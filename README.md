# Student Management DevOps

A university DevOps assignment implementing a Student Management System with Python and Flask (`v1.0`).

## Features

- Create, view, update, and delete student records
- Server-rendered HTML interface with Bootstrap-inspired styling
- Server-side validation for required fields and unique roll numbers
- Configurable `DATABASE_URL` (PostgreSQL via `psycopg2-binary` or local SQLite fallback)
- Health check endpoint at `GET /health`

## Local Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and adjust values as needed.
4. Run the application:
   ```powershell
   python run.py
   ```
