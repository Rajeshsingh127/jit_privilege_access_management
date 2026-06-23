# JIT Privileged Access Management (PAM)

A FastAPI backend for **Just-In-Time privileged access**: users request access to protected resources, admins approve or reject those requests, and security-sensitive actions are recorded in audit logs.

Built as a hands-on backend project with layered architecture, PostgreSQL, JWT auth, and role-based access control.

---

## Features

- **FastAPI** with layered architecture: routers → services → repositories → models/schemas
- **PostgreSQL** with SQLAlchemy ORM
- **Alembic** database migrations
- **JWT authentication** (python-jose)
- **Password hashing** with bcrypt / passlib
- **Role-based access control** (`USER` and `ADMIN`)
- **Protected APIs** via FastAPI dependencies
- **Access request workflow**: users request access to resources; admins approve or reject
- **Audit logs** for approve/reject actions
- **pytest** smoke tests for auth and RBAC behavior

---

## Architecture

```
Client (HTTP)
     │
     ▼
┌─────────────┐
│  API layer  │  app/api/          — routes, request/response wiring
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Services   │  app/services/     — business rules (approve, reject, auth)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Repositories │  app/repositories/ — database queries
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Models    │  app/models/       — SQLAlchemy ORM tables
└─────────────┘

Cross-cutting:
  app/auth/     — JWT, password hashing, get_current_user, require_admin
  app/schema/   — Pydantic request/response models
  app/db/       — engine, session, get_db dependency
```

**Why this layout?** Routes stay thin, business logic lives in services, and SQL stays in repositories. That makes the codebase easier to test, extend, and explain in interviews.

---

## Access request flow

```
1. User login          POST /auth/login
        │
        ▼
2. User creates        POST /access-requests
   access request      (resource_id, reason, optional expires_at)
        │
        ▼
3. Admin reviews       GET /access-requests
        │
        ├── Approve    PUT /access-requests/{id}/approve
        │
        └── Reject     PUT /access-requests/{id}/reject
        │
        ▼
4. Audit log written   (internal — on approve/reject)
        │
        ▼
5. Admin views logs    GET /audit/
```

**Status values:** `PENDING` → `APPROVED` or `REJECTED`

---

## Tech stack

| Layer        | Technology        |
|-------------|-------------------|
| API         | FastAPI, Uvicorn  |
| ORM         | SQLAlchemy 2.x    |
| Database    | PostgreSQL        |
| Migrations  | Alembic           |
| Auth        | JWT, passlib/bcrypt |
| Validation  | Pydantic          |
| Tests       | pytest, httpx     |

---

## Project structure

```
app-jit/
├── app/
│   ├── api/              # HTTP routers
│   ├── auth/             # Security & dependencies
│   ├── db/               # Database session
│   ├── models/           # SQLAlchemy models
│   ├── repositories/     # Data access
│   ├── schema/           # Pydantic schemas
│   ├── services/         # Business logic
│   └── main.py           # FastAPI app entrypoint
├── alembic/              # Migration scripts
├── tests/                # API tests
├── scripts/              # Utility scripts (e.g. DB connection test)
├── requirements.txt
├── alembic.ini
└── .env.example
```

---

## Local setup

### Prerequisites

- Python 3.11+ (3.12 recommended)
- PostgreSQL running locally
- Git

### 1. Clone and create a virtual environment

```bash
git clone <your-repo-url>
cd app-jit

python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

```bash
cp .env.example .env   # Windows: copy .env.example .env
```

Edit `.env`:

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/jitpam
SECRET_KEY=your-long-random-secret
```

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Also ensure `sqlalchemy.url` in `alembic.ini` matches your `DATABASE_URL`.

### 4. Create the database

In PostgreSQL:

```sql
CREATE DATABASE jitpam;
```

### 5. Run migrations

```bash
alembic upgrade head
```

### 6. Create users (admin + regular user)

User creation is **admin-only** after the first admin exists. For a fresh database, insert an initial admin directly in SQL (one-time bootstrap), or temporarily use your DB tool:

```sql
-- Password hash below is for "hello@123" — change in production
INSERT INTO users (username, email, hashed_pwd, role)
VALUES (
  'admin',
  'admin@example.com',
  '$2b$12$REPLACE_WITH_BCRYPT_HASH',
  'ADMIN'
);
```

Alternatively, log in as an existing admin and use `POST /users/` (see API docs).

To generate a bcrypt hash locally:

```bash
python -c "from passlib.context import CryptContext; print(CryptContext(schemes=['bcrypt']).hash('your_password'))"
```

### 7. Start the server

From the project root:

```bash
# Recommended (uses venv Python explicitly on Windows)
python -m uvicorn app.main:app --reload
```

Open:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### 8. Verify database connectivity (optional)

```bash
python scripts/test_db_connection.py
```

---

## API endpoints

All protected routes require:

```
Authorization: Bearer <token>
```

Obtain a token from `POST /auth/login`.

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `GET` | `/` | Public | Health check |
| `POST` | `/auth/login` | Public | Login; returns JWT |
| `GET` | `/users/` | Admin | List all users |
| `POST` | `/users/` | Admin | Create a user |
| `GET` | `/resources/` | User | List resources |
| `POST` | `/resources/` | User | Create a resource |
| `POST` | `/access-requests/` | User | Create access request |
| `GET` | `/access-requests/` | Admin | List all access requests |
| `GET` | `/access-requests/{id}` | Admin | Get one access request |
| `PUT` | `/access-requests/{id}/approve` | Admin | Approve request |
| `PUT` | `/access-requests/{id}/reject` | Admin | Reject request |
| `GET` | `/audit/` | Admin | List audit logs |

### Example: login

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "your_password"}'
```

Response:

```json
{
  "token": "<jwt>",
  "type": "bearer"
}
```

### Example: create access request

```bash
curl -X POST http://127.0.0.1:8000/access-requests/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"resource_id": 1, "reason": "Need DB access for incident response"}'
```

---

## Running tests

Tests are integration-style smoke tests against a running PostgreSQL database with seeded users.

1. Ensure `.env` is configured and migrations are applied.
2. Update credentials in `tests/api_test.py` if your test users differ:

```python
USER_USERNAME = "test2"      # role: USER
ADMIN_USERNAME = "test1"     # role: ADMIN
```

3. Run:

```bash
pytest
# or
pytest tests/api_test.py -v
```

Tests cover:

- Login (user and admin)
- 401 without token on protected routes
- 403 when a normal user tries to approve/reject
- Admin approve/reject (200, 400, or 404 depending on request state)

---

## Interview talking points

Use these when presenting the project:

### Why JWT?

JWTs are **stateless**: the server validates a signed token on each request without storing sessions in memory or Redis. That fits APIs and scales horizontally. Trade-off: revocation is harder than server-side sessions — acceptable for a learning project; production PAM would add refresh tokens or a denylist.

### Why RBAC?

Privileged access systems need a clear split: **regular users request access**, **admins grant or deny it**. Role checks (`USER` vs `ADMIN`) at the dependency layer keep authorization logic out of every route body and make rules easy to test.

### Why service / repository layers?

- **Repositories** isolate SQLAlchemy queries — change the DB layer without touching HTTP code.
- **Services** hold business rules (e.g. “cannot approve twice”, write audit on status change).
- **Routers** only parse HTTP and call services — easier to read and mock in tests.

This mirrors patterns used in production codebases even if the project is small.

### Why audit logs?

PAM is security-sensitive. **Who approved what, when, and for which request** must be traceable for compliance and incident review. Logging on approve/reject (not on every read) keeps noise low while capturing decisions that matter.

---

## What this project demonstrates

- Designing a REST API around a real domain (JIT access)
- Layered backend architecture
- AuthN (JWT) and AuthZ (RBAC)
- Relational modeling with migrations
- Basic automated testing of security behavior

---

## License

Personal / portfolio project. Add a license if you open-source it (e.g. MIT).

---

## Author

Built as a hands-on FastAPI backend exercise for learning and interview preparation.
