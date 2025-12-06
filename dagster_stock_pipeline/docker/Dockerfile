FROM python:3.10-slim

WORKDIR /opt/pipeline

# system deps for psycopg2
RUN apt-get update && apt-get install -y build-essential libpq-dev gcc curl && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./pipeline /opt/pipeline
WORKDIR /opt/pipeline

# make entrypoint executable
RUN chmod +x /opt/pipeline/entrypoint.sh

EXPOSE 3000
CMD ["/bin/bash", "/opt/pipeline/entrypoint.sh"]
