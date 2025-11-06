import yfinance as yf
import asyncio

async def fetch_single_history(symbol: str, period="6mo"):
    try:
        ticker = yf.Ticker(symbol)
        hist = await asyncio.to_thread(ticker.history, period=period)

        if hist.empty:
            print(f"⚠️ No data for {symbol} (invalid symbol or blocked)")
            return symbol, []

        rows = [
            (symbol, idx.strftime("%Y-%m-%d"), float(row["Close"]))
            for idx, row in hist.iterrows()
        ]
        return symbol, rows

    except Exception as e:
        print(f"❌ Error fetching {symbol}: {e}")
        return symbol, []


async def fetch_history_async(symbols, period="6mo"):
    tasks = [fetch_single_history(sym, period) for sym in symbols]
    results = await asyncio.gather(*tasks)
    return results  # [(symbol, rows), ...]
