# Chasqui

Reliable webhook delivery and event relay engine built with FastAPI, MySQL 8.0, and Redis.

## What it does
- Accepts events with `Idempotency-Key`, fans out deliveries atomically, and returns `202 Accepted`.
- Delivers asynchronously via a custom `FOR UPDATE SKIP LOCKED` worker pool with lease recovery, exponential backoff, DLQ replay, SSRF checks, HMAC-SHA256 signing, and Redis circuit breakers.
- Exposes `/health/live`, `/health/ready`, and `/health/fleet` for API Health Monitor (AHM).

## Stack
Python 3.12+ · FastAPI · SQLAlchemy 2.0 (async) · Alembic · MySQL 8.0 · Redis · Docker

## Run
```bash
cp .env.example .env
alembic upgrade head
uvicorn chasqui.main:create_app --factory --reload
```

Design notes live in [`docs/decisions.md`](docs/decisions.md).