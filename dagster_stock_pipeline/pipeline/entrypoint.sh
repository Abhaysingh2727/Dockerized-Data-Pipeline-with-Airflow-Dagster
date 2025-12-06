#!/usr/bin/env bash
# Start dagit and dagster-daemon. Simple launcher for demo use.
echo "Waiting for Postgres to be ready..."
# wait for postgres
until pg_isready -h ${POSTGRES_HOST:-postgres} -p ${POSTGRES_PORT:-5432} -U ${POSTGRES_USER:-pguser}; do
  echo "Postgres not ready - sleeping 2s"
  sleep 2
done
echo "Postgres is ready. Initializing database table if necessary..."
python /opt/pipeline/db_init.py
# start dagit (UI) in background
dagit -h 0.0.0.0 -p 3000 &
# start dagster-daemon to run schedules
dagster-daemon run &
# keep container alive by tailing logs (simple)
tail -f /dev/null
