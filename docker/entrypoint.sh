#!/usr/bin/env bash
# Container entrypoint: apply migrations, then run whatever CMD was given.
set -euo pipefail

echo "[entrypoint] Applying database migrations..."
alembic upgrade head

echo "[entrypoint] Starting: $*"
exec "$@"
