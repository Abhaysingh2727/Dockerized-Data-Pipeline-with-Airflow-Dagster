import os
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

load_dotenv()

conn = None
try:
    conn = psycopg2.connect(
        host=os.getenv('POSTGRES_HOST', 'postgres'),
        port=int(os.getenv('POSTGRES_PORT', 5432)),
        dbname=os.getenv('POSTGRES_DB', 'stocks_db'),
        user=os.getenv('POSTGRES_USER', 'pguser'),
        password=os.getenv('POSTGRES_PASSWORD', 'pgpassword'),
    )
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS stock_prices (
        id SERIAL PRIMARY KEY,
        symbol TEXT NOT NULL,
        fetched_at TIMESTAMP WITHOUT TIME ZONE NOT NULL,
        open NUMERIC,
        high NUMERIC,
        low NUMERIC,
        close NUMERIC,
        volume BIGINT,
        source TEXT,
        raw_json JSONB
    );
    """)
    conn.commit()
    cur.close()
    print("Table 'stock_prices' ensured.")
except Exception as e:
    print('Error initializing DB:', e)
finally:
    if conn:
        conn.close()
