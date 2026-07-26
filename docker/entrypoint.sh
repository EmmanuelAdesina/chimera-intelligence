#!/bin/bash
set -e

echo "[entrypoint] Chimera platform starting..."

if [[ "$1" == "uvicorn"* ]]; then
    echo "[entrypoint] API mode"
    echo "[entrypoint] Waiting for PostgreSQL..."
    until pg_isready -h "${POSTGRES_HOST:-db}" -p "${POSTGRES_PORT:-5432}" -U "${POSTGRES_USER:-chimera}"; do
        sleep 1
    done
    echo "[entrypoint] PostgreSQL ready. Running migrations..."
    alembic upgrade head
    echo "[entrypoint] Migrations complete."
fi

if [[ "$1" == "celery"* ]]; then
    echo "[entrypoint] Worker mode"
    echo "[entrypoint] Waiting for Redis..."
    until redis-cli -h "${REDIS_HOST:-redis}" -p "${REDIS_PORT:-6379}" ping | grep -q PONG; do
        sleep 1
    done
    echo "[entrypoint] Redis ready."
fi

echo "[entrypoint] Executing: $@"
exec "$@"
