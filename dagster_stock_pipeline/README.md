# Dockerized Dagster Stock Pipeline - Submission

    ## What you get
    - `docker-compose.yml` to bring up Postgres and Dagster (dagit + daemon).
    - A Dagster repository with a job that fetches stock data and writes to Postgres.
    - A sample `.env` to configure API key and DB credentials.
    - Detailed README with instructions.

    ## How to run
    1. Place your Alpha Vantage API key into `.env` (set `ALPHA_VANTAGE_API_KEY`).
    2. Build and run:

```
docker-compose up --build
```

3. Visit Dagit UI at http://localhost:3000. Trigger `stock_job` manually or let the hourly schedule run (dagster-daemon must be running — it's started in the container's entrypoint).

    ## Files included
- `docker-compose.yml`
- `docker/Dockerfile`
- `pipeline/` code with Dagster jobs and ops
- `.env` sample file

## To upload to GitHub
- Unzip the project and `git init` / commit and push to a GitHub repo.

If you want, I can also create a ready-to-upload GitHub repository layout or push directly (you would need to provide access).
