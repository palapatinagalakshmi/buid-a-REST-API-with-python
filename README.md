# Task Manager REST API (FastAPI + SQLite + JWT)

A clean, production-style REST API that supports **CRUD for Tasks**, **User registration & JWT login**, filtering/search, and **automatic Swagger UI** docs.

- **Framework**: FastAPI (with OpenAPI/Swagger at `/docs`, ReDoc at `/redoc`)
- **DB**: SQLite by default; supports PostgreSQL/MySQL via `DATABASE_URL`
- **ORM**: SQLAlchemy 2.x
- **Auth**: OAuth2 + JWT (access token) with password hashing
- **Extras**: CORS, pagination, filters, Postman collection, Dockerfile, simple tests.

> Perfect for portfolio submissions and quick deployment.

---

## 1) Project Structure

```
durabasu_fastapi_task/
├─ app/
│  ├─ __init__.py
│  ├─ main.py
│  ├─ config.py
│  ├─ database.py
│  ├─ models.py
│  ├─ schemas.py
│  ├─ auth.py
│  └─ deps.py
├─ tests/
│  └─ test_main.py
├─ postman_collection.json
├─ requirements.txt
├─ Dockerfile
├─ docker-compose.yml
├─ .env.example
└─ README.md
```

---

## 2) Quickstart (Local)

### Prereqs
- Python 3.11+
- (Optional) `uv` or `pipx` for sandboxed tooling

### Setup
```bash
git clone <your-repo-url> durabasu_fastapi_task
cd durabasu_fastapi_task

# create a virtual env
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

pip install -r requirements.txt

# Configure environment (copy sample)
cp .env.example .env
# (optional) edit .env to set SECRET_KEY, DB URL, etc.
```

### Run
```bash
uvicorn app.main:app --reload
```

Now open:  
- Swagger UI: http://127.0.0.1:8000/docs  
- ReDoc: http://127.0.0.1:8000/redoc

> Tables are created automatically on startup. Default DB is local `app.db` (SQLite).

---

## 3) Trying the API (cURL)

### Register a user
```bash
curl -X POST http://127.0.0.1:8000/auth/register -H "Content-Type: application/json" -d '{
  "email":"demo@example.com", "password":"Passw0rd!"
}'
```

### Login (get JWT)
```bash
curl -X POST http://127.0.0.1:8000/auth/token -H "Content-Type: application/x-www-form-urlencoded" -d "username=demo@example.com&password=Passw0rd!"
```
Copy the `access_token` from the response.

### Create a task
```bash
TOKEN="paste_token_here"
curl -X POST http://127.0.0.1:8000/tasks -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{
  "title":"Learn FastAPI",
  "description":"Build a CRUD API",
  "status":"todo",
  "due_date":"2030-01-01"
}'
```

### List tasks with filters & pagination
```bash
curl -H "Authorization: Bearer $TOKEN" "http://127.0.0.1:8000/tasks?status=todo&search=fastapi&limit=10&offset=0"
```

### Update a task
```bash
curl -X PUT http://127.0.0.1:8000/tasks/1 -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{
  "title":"Learn FastAPI Deeply",
  "description":"CRUD + Filters + Auth",
  "status":"in_progress",
  "due_date":"2030-02-01"
}'
```

### Delete a task
```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1 -H "Authorization: Bearer $TOKEN"
```

---

## 4) Environment Variables

Create `.env` (see `.env.example`):

```
SECRET_KEY=change_me_to_a_long_random_string
ACCESS_TOKEN_EXPIRE_MINUTES=60
DATABASE_URL=sqlite:///./app.db
```

- To use PostgreSQL: `DATABASE_URL=postgresql+psycopg2://user:password@host:5432/dbname`
- To use MySQL: `DATABASE_URL=mysql+pymysql://user:password@host:3306/dbname`

> Install extra drivers if you switch DB backends (e.g. `psycopg2-binary`, `pymysql`).

---

## 5) Docker (Optional)

### Build & Run
```bash
docker build -t task-api .
docker run -p 8000:8000 --env-file .env task-api
```
Open http://127.0.0.1:8000/docs

### docker-compose (with app only)
```bash
docker compose up --build
```

> For Postgres, add a DB service in `docker-compose.yml`, set `DATABASE_URL`, and install the driver.

---

## 6) Tests
```bash
pytest -q
```

---

## 7) API Docs

- **Swagger UI** at `/docs` (auto-generated from OpenAPI)
- **ReDoc** at `/redoc`
- **Postman** collection included: `postman_collection.json`

---

## 8) Notes

- All task endpoints require a valid JWT. Each user can only access their own tasks.
- Proper error codes: `401` (unauthorized), `403` (forbidden), `404` (not found), `422` (validation), etc.
- Input validation via Pydantic schemas.
- Clean code structure with separate models/schemas/crud/auth/deps.

Good luck with your submission! 🚀
