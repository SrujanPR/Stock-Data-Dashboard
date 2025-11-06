import io
import json
import csv
import pandas as pd
from database import get_all_rows

def export_all_json():
    data = get_all_rows()
    buf = io.BytesIO()
    # write utf-8 JSON bytes
    payload = json.dumps({"data": data}, indent=2).encode("utf-8")
    buf.write(payload)
    buf.seek(0)
    filename = "stocks_export_all.json"
    mimetype = "application/json"
    return buf, filename, mimetype

def export_all_csv():
    data = get_all_rows()
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=["symbol", "date", "price"])
    writer.writeheader()
    for row in data:
        writer.writerow(row)
    byte_buf = io.BytesIO(buf.getvalue().encode("utf-8"))
    byte_buf.seek(0)
    filename = "stocks_export_all.csv"
    mimetype = "text/csv"
    return byte_buf, filename, mimetype

def export_all_excel():
    data = get_all_rows()
    df = pd.DataFrame(data, columns=["symbol", "date", "price"])
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="stocks")
    buf.seek(0)
    filename = "stocks_export_all.xlsx"
    mimetype = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    return buf, filename, mimetype
