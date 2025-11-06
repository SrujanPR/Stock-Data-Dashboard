# Stock Data Dashboard

---

## Project Description

A fast, clean stock analytics dashboard. Enter one or many tickers, fetch historical data asynchronously, store it in SQLite, analyze, change, plot interactive charts, and export everything to JSON/CSV/Excel or a polished PDF report.

This project is designed to be dead-simple to run on any machine, with a nice minimalistic UI, async fetching, and one-click exports.

---

## What It Does?

**Input:** You type symbols like TSLA, AAPL, MSFT.
**Async fetch:** The backend pulls 6 months of daily history per symbol (concurrently) using yfinance.
**Store:** Each (symbol, date, close) point gets saved in SQLite.
**Analyze:** For each symbol, the app computes max, min, average, latest, trend, % change since oldest.
**Visualize:** The frontend renders an interactive Chart.js line chart per symbol.
**Export:**
- **JSON:** All data in one JSON file
- **CSV:** All data in one CSV file
- **Excel:** All data in one .xlsx workbook
- **PDF:** A professional portrait PDF report with per-symbol stats and sparklines

**Extensible:** Clear code organization so you can add indicators, alerts, auth, or different data providers later.

---

## Tech Stack

**Backend:** Python, Flask
**Async:** asyncio with asyncio.to_thread() to parallelize yfinance calls
**Data:** SQLite (file: stocks.db)
**Market Data:** yfinance (no API key required)
**Frontend:** HTML, CSS, Script.js, Chart.js
**Exports:**
- JSON/CSV via stdlib
- Excel via openpyxl
- PDF via ReportLab (+ tiny matplotlib sparkline)
  
**Analytics:** Python statistics, simple computations over historical series

---

## Features

- Enter multiple tickers at once (comma-separated)
- Concurrent fetching of historical data
- Persistent DB with unique (symbol, date) constraint (safe to re-fetch)
- Per-symbol analytics (max, min, average, latest, trend, % change)
- Interactive charts
- One-click exports: JSON / CSV / Excel
- One-click PDF report (portrait, clean styling, per-symbol sparkline)

---

## Setup Instructions

### 1️⃣ Clone the repository:
   ```bash
   git clone https://github.com/SrujanPR/Stock-Data-Dashboard.git
   cd Stock-Data-Dashboard
   ```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the App:

run the flask app using the command:
```bash
python app.py
```

### 4️⃣ Access the Web App

Open your browser and go to this URL: (http://127.0.0.1:5000)
The webapp will open and you can use this

### 5️⃣ Use it

- Enter: TSLA, AAPL, MSFT or any other Stocks Keyword
- Click Fetch Data
- Scroll to see cards + charts
- Use Export/Report buttons at the bottom

---

## 📸 Demo Screenshot

![alt text](Screenshot1.png)

---

## 💡 Future Imporvements

- **Indicators:** SMA/EMA/RSI/MACD overlays on charts
- **Custom periods:** 1mo / 3mo / 1y / 5y / YTD / max
- **Comparisons:** Plot multiple symbols on the same chart
- **Auth + Profiles:** Save favorite watchlists
- **Alerts:** Email/Telegram when price crosses threshold or MA crossover
- **Scheduler:** Background refresh every N hours (APScheduler or Celery + Redis)
- **Alternative data providers:** Polygon, Finnhub, TwelveData (API keys), Alpha Vantage (premium time-series)
- **Deployment:** Dockerfile + docker-compose, or one-click on Render/Railway/Fly.io
- **Testing:** Pytest for routes and analytics correctness
- **Accessibility & i18n:** Better keyboard nav, translation

---

## 📜 License

This project is licensed under the MIT License.

---

## 📢 Credits

- Built by SRUJAN PR 🧠
- Feel free to reach out for collaborations, ideas, or improvements.

---

## ⭐ Star this repo if it helped you!

---
