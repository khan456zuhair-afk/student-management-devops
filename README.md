# Student Management DevOps

A university DevOps assignment implementing a Student Management System with Python and Flask (`v1.1`).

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
   Then open `http://127.0.0.1:5000` in your browser (health check available at `http://127.0.0.1:5000/health`).

## Running Tests and Linting

1. Install development dependencies (includes `pytest` and `flake8`):
   ```powershell
   pip install -r requirements-dev.txt
   ```
2. Run the test suite (uses an isolated in-memory SQLite database):
   ```powershell
   pytest -v
   ```
3. Run code style checks:
   ```powershell
   flake8
   ```

## Running with Docker

### Single Container (SQLite)

```powershell
docker build -t student-management:1.1 .
docker run -d --name sms-single -p 8080:5000 -e DATABASE_URL=sqlite:////tmp/students.db student-management:1.1
```

Check health at `http://localhost:8080/health`, and remove the container with `docker rm -f sms-single`.

### Docker Compose (Flask + PostgreSQL)

1. Copy `.env.example` to `.env` and replace the placeholder `SECRET_KEY` and `POSTGRES_*` values.
2. Start the stack:
   ```powershell
   docker compose up -d --build
   ```
3. Access the app at `http://localhost:5000` and health check at `http://localhost:5000/health`.
4. View status/logs with `docker compose ps` and `docker compose logs web`.

## Deploying Locally with Ansible (WSL Ubuntu)

1. Open WSL Ubuntu from PowerShell:
   ```powershell
   wsl -d Ubuntu
   ```
2. Install Ansible inside WSL Ubuntu if not already installed:
   ```bash
   sudo apt update && sudo apt install -y ansible
   ```
3. Change into the `ansible` directory (quote the path because of spaces and `#`) and verify syntax:
   ```bash
   cd "/mnt/c/Users/dkat/Desktop/devops assi#2/student-management-devops/ansible"
   ansible-playbook -i inventory.ini playbook.yml --syntax-check
   ```
4. Run the playbook (first run installs prerequisites and deploys to `~/sms-deploy`; second run confirms idempotency):
   ```bash
   ansible-playbook -i inventory.ini playbook.yml --ask-become-pass
   ansible-playbook -i inventory.ini playbook.yml --ask-become-pass
   ```
5. Verify the deployment:
   ```bash
   ls -la ~/sms-deploy
   ```



