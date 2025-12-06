# Dagster Stock Pipeline (Dockerized)

    This project implements a Dockerized Dagster data pipeline that fetches stock data from Alpha Vantage and stores it into a PostgreSQL table.

    ## Features
    - Dagster job that fetches daily stock data (TIME_SERIES_DAILY_ADJUSTED) from Alpha Vantage.
    - Stores results in a PostgreSQL database table `stock_prices`.
    - Environment variables used to manage secrets and configuration (.env file).
    - Docker Compose to bring up Postgres and the Dagster service (dagit + daemon).

    ## Quick start
    1. Clone the repo (or unzip the provided project).
    2. Set your Alpha Vantage API key in `.env` (`ALPHA_VANTAGE_API_KEY`).
    3. Optionally change `STOCK_SYMBOL` to the desired ticker.
    4. Run:

```bash
docker-compose up --build
```

5. Open Dagit UI at http://localhost:3000 to view the repository, trigger the job manually, or inspect schedules.

## Notes & limitations
- Alpha Vantage free tier has strict rate limits (typically 5 requests/min and 500/day). Use cautiously and consider using a different provider for high-frequency fetches.
- The schedule in this demo is hourly. For production, run at a frequency that respects API limits or cache results.
- The pipeline creates the `stock_prices` table automatically on container start (see `db_init.py`).
