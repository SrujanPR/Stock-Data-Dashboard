import statistics
from database import get_stock_data

def calculate_stats(symbol: str):
    rows = get_stock_data(symbol)  # [(price, date), ...] ASC by date
    if not rows:
        return None

    prices = [p for (p, _) in rows]
    latest = prices[-1]
    oldest = prices[0]
    pct = None
    if oldest != 0:
        pct = round(((latest - oldest) / oldest) * 100, 2)

    return {
        "max": max(prices),
        "min": min(prices),
        "average": round(statistics.mean(prices), 2),
        "latest": latest,
        "percent_change": pct,
        "trend": "Up" if latest > oldest else ("Flat" if latest == oldest else "Down")
    }
