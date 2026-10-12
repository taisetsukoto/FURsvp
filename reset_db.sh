#!/bin/bash
# Drop and recreate the PostgreSQL database, then apply all migrations.
# This deletes all data.
#
# Prefers the Docker Compose `db` service. Use the host cluster only if
# Compose is not running.

set -euo pipefail

DB_NAME="${DB_NAME:-fursvp}"
DB_USER="${DB_USER:-fursvp}"

compose() {
  if [ -x ./compose.sh ]; then
    ./compose.sh "$@"
  else
    docker compose "$@"
  fi
}

compose_service_running() {
  compose ps --status running --services 2>/dev/null | grep -qx "$1"
}

reset_docker() {
  echo "Using Docker Compose database service 'db'..."
  compose exec -T db psql -U "$DB_USER" -d postgres -v ON_ERROR_STOP=1 <<SQL
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE datname = '${DB_NAME}' AND pid <> pg_backend_pid();
DROP DATABASE IF EXISTS ${DB_NAME};
CREATE DATABASE ${DB_NAME} OWNER ${DB_USER};
SQL

  echo "Running migrations in the web container..."
  compose exec -T web python manage.py migrate
  compose exec -T web python manage.py createcachetable
}

nuke_docker_volume() {
  echo "Recreating the Docker Postgres volume (empty cluster)..."
  compose stop web || true
  compose rm -fs db || true
  volume="$(compose config --volumes 2>/dev/null | grep postgres_data | head -n 1 || true)"
  project="$(compose config --format json 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin).get('name',''))" 2>/dev/null || true)"
  if [ -n "${project:-}" ] && [ -n "${volume:-}" ]; then
    docker volume rm -f "${project}_${volume}" 2>/dev/null || true
  fi
  compose up -d db --wait
  compose run --rm --no-deps web python manage.py migrate
  compose run --rm --no-deps web python manage.py createcachetable
  compose up -d web
}

if compose_service_running db; then
  if ! reset_docker; then
    echo "Drop inside the running container failed; recreating the volume."
    nuke_docker_volume
  fi
elif command -v docker >/dev/null 2>&1 && [ -f docker-compose.yml ]; then
  echo "Compose db is not running. Starting it, then wiping the volume."
  compose up -d db --wait
  nuke_docker_volume
else
  echo "Docker Compose db service not found. Start it with:"
  echo "  ./compose.sh up -d db web"
  echo "Then rerun ./reset_db.sh"
  exit 1
fi

echo "Database rebuilt. Create an admin with:"
echo "  ./compose.sh exec web python manage.py createsuperuser"
