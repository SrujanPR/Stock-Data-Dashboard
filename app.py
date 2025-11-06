from flask import Flask, render_template, request, jsonify, send_file
from database import init_db, insert_stock, get_stock_data
from analytics import calculate_stats
from fetcher import fetch_history_async
from export import export_all_json, export_all_csv, export_all_excel
from report import build_pdf_report
import asyncio

app = Flask(__name__)
init_db()

@app.route("/")
def homepage():
    return render_template("index.html")

@app.route("/fetch", methods=["POST"])
def fetch_and_store():
    symbols_raw = request.form.get("symbol")
    if not symbols_raw:
        return "Symbol(s) required", 400

    symbols = [s.strip().upper() for s in symbols_raw.split(",") if s.strip()]
    if not symbols:
        return "No valid symbols", 400

    try:
        results = asyncio.run(fetch_history_async(symbols))  # [(symbol, rows), ...]
        total_inserted = 0
        for symbol, rows in results:
            for _, date, price in rows:
                insert_stock(symbol, date, price)
                total_inserted += 1

        return jsonify({
            "message": "Historical data stored",
            "symbols": symbols,
            "rows_inserted": total_inserted
        }), 200
    except Exception as e:
        print("Error during async fetch:", e)
        return jsonify({"error": str(e)}), 500

@app.route("/stats/<symbol>")
def stats(symbol):
    data = calculate_stats(symbol)
    if not data:
        return jsonify({"error": "No data found"}), 404
    return jsonify(data)

@app.route("/history/<symbol>")
def history(symbol):
    rows = get_stock_data(symbol)
    return jsonify([{"date": d, "price": p} for (p, d) in rows])

# ---------- Exports ----------
@app.route("/export/<fmt>")
def export(fmt):
    fmt = fmt.lower()
    if fmt == "json":
        buf, filename, mimetype = export_all_json()
    elif fmt == "csv":
        buf, filename, mimetype = export_all_csv()
    elif fmt == "xlsx":
        buf, filename, mimetype = export_all_excel()
    else:
        return jsonify({"error": "Unsupported format"}), 400
    return send_file(buf, as_attachment=True, download_name=filename, mimetype=mimetype)

# ---------- PDF Report ----------
@app.route("/report/pdf")
def report_pdf():
    buf, filename, mimetype = build_pdf_report()
    return send_file(buf, as_attachment=True, download_name=filename, mimetype=mimetype)

if __name__ == "__main__":
    app.run(debug=True)
