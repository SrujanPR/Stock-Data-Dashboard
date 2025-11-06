import sqlite3

DB_NAME = "stocks.db"

def _conn():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stock_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            price REAL NOT NULL,
            date TEXT NOT NULL,
            UNIQUE(symbol, date)
        )
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_symbol_date ON stock_data(symbol, date)")
    conn.commit()
    conn.close()

def insert_stock(symbol: str, date: str, price: float):
    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO stock_data(symbol, price, date)
        VALUES (?, ?, ?)
    """, (symbol.upper(), float(price), date))
    conn.commit()
    conn.close()

def get_stock_data(symbol: str):
    """Return [(price, date), ...] ordered by date ASC."""
    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT price, date
        FROM stock_data
        WHERE symbol = ?
        ORDER BY date ASC
    """, (symbol.upper(),))
    rows = cur.fetchall()
    conn.close()
    return rows

def get_all_symbols():
    conn = _conn()
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT symbol FROM stock_data ORDER BY symbol ASC")
    rows = [r[0] for r in cur.fetchall()]
    conn.close()
    return rows

def get_all_rows():
    """Return list of dicts: [{'symbol':..., 'date':..., 'price':...}, ...] ordered by symbol/date."""
    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT symbol, date, price
        FROM stock_data
        ORDER BY symbol ASC, date ASC
    """)
    data = [{"symbol": s, "date": d, "price": p} for (s, d, p) in cur.fetchall()]
    conn.close()
    return data
