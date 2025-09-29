## Kavach Backend (FastAPI)

Production-ready backend for an end-to-end encrypted messaging app.

### Stack
- FastAPI, SQLAlchemy, Alembic
- PostgreSQL (prod), SQLite (tests)
- JWT (access + refresh), Argon2 password hashing
- Rate limiting via SlowAPI + Redis
- Signal Protocol key handling via libsignal-protocol-python

### Quick Start (Docker)
1. Copy env: `cp .env.example .env` and edit values.
2. Build and run: `docker-compose up --build`.
3. Apply migrations inside the `api` container:
   - `docker exec -it kavach_api bash -lc "alembic upgrade head"`
4. Open docs: `http://localhost:8000/docs`.

### Local Dev
- Create virtualenv, install `requirements.txt`.
- Set `DATABASE_URL` and `REDIS_URL` in `.env`.
- Run `alembic upgrade head` then `uvicorn app.main:app --reload`.

### Authentication
- Use `Authorization: Bearer <access_token>` header for protected routes.
- Refresh token via `POST /auth/refresh` with body `refresh_token` string.

### Encryption Model
- Clients generate and manage sessions using Signal Protocol.
- Server stores only public key bundles and ciphertext. No plaintext ever stored.

### Security
- HTTPS enforced when `ENV=production`.
- Rate limiting configured via `RATE_LIMIT` and Redis.
- Passwords hashed using Argon2 (fallback bcrypt supported by Passlib context).

### Testing
- Uses SQLite at `TEST_DATABASE_URL` when `ENV=test`.

### Postman
- Import `postman/Kavach.postman_collection.json`.
- For protected routes, add `Authorization: Bearer <token>`.

