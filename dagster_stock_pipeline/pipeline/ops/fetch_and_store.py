from dagster import op
import os, requests, datetime, json
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import Json

load_dotenv()

@op
def fetch_and_store_op():
    """Fetch stock data from Alpha Vantage and store into Postgres."""
    API_KEY = os.getenv('ALPHA_VANTAGE_API_KEY')
    symbol = os.getenv('STOCK_SYMBOL', 'IBM')
    host = os.getenv('POSTGRES_HOST', 'postgres')
    port = int(os.getenv('POSTGRES_PORT', 5432))
    db = os.getenv('POSTGRES_DB', 'stocks_db')
    user = os.getenv('POSTGRES_USER', 'pguser')
    pwd = os.getenv('POSTGRES_PASSWORD', 'pgpassword')

    if not API_KEY or API_KEY == 'YOUR_ALPHA_VANTAGE_KEY_HERE':
        raise Exception('ALPHA_VANTAGE_API_KEY environment variable not set. Please set it in .env or docker-compose environment.')

    # Choose daily adjusted API (free)
    url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY_ADJUSTED&symbol={symbol}&outputsize=compact&apikey={API_KEY}'
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        raise Exception(f'Error fetching data from API: {e}')

    # Basic error handling for API errors / rate limiting
    if 'Error Message' in data:
        raise Exception('API returned error: ' + str(data.get('Error Message')))
    if 'Note' in data:
        # Typically rate limit message from Alpha Vantage
        raise Exception('API rate limit / note: ' + str(data.get('Note')))

    ts = data.get('Time Series (Daily)')
    if not ts:
        raise Exception('Unexpected API response structure: missing Time Series (Daily)')

    # get latest date entry
    latest_date = sorted(ts.keys())[-1]
    latest = ts[latest_date]
    fetched_at = datetime.datetime.strptime(latest_date, '%Y-%m-%d')

    open_p = latest.get('1. open')
    high_p = latest.get('2. high')
    low_p = latest.get('3. low')
    close_p = latest.get('4. close')
    volume = latest.get('6. volume') or latest.get('5. volume')

    # convert to numeric with safe fallback
    def to_num(x):
        try:
            return float(x)
        except Exception:
            return None

    open_n = to_num(open_p)
    high_n = to_num(high_p)
    low_n = to_num(low_p)
    close_n = to_num(close_p)
    vol_n = None
    try:
        vol_n = int(volume) if volume is not None else None
    except:
        vol_n = None

    # Insert into Postgres
    conn = None
    try:
        conn = psycopg2.connect(host=host, port=port, dbname=db, user=user, password=pwd)
        cur = conn.cursor()
        insert_sql = """
        INSERT INTO stock_prices (symbol, fetched_at, open, high, low, close, volume, source, raw_json)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT DO NOTHING;
        """
        cur.execute(insert_sql, (
            symbol,
            fetched_at,
            open_n,
            high_n,
            low_n,
            close_n,
            vol_n,
            'alphavantage',
            Json(data)
        ))
        conn.commit()
        cur.close()
        print(f'Inserted data for {symbol} at {latest_date}')
    except Exception as e:
        # robust error handling
        print('DB error or insert failed:', e)
        raise
    finally:
        if conn:
            conn.close()
