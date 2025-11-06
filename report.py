import io
import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, Table, TableStyle
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.utils import ImageReader

from database import get_all_symbols, get_stock_data
from analytics import calculate_stats

def _sparkline_image(prices):
    """Return a PNG bytes buffer for a tiny sparkline chart."""
    if not prices:
        return None
    fig = plt.figure(figsize=(3, 0.8), dpi=200)  # small, crisp
    ax = fig.add_subplot(111)
    ax.plot(prices, linewidth=1.5)
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    img_buf = io.BytesIO()
    plt.tight_layout(pad=0.2)
    fig.savefig(img_buf, format="png", bbox_inches="tight")
    plt.close(fig)
    img_buf.seek(0)
    return img_buf

def build_pdf_report():
    """Generate PDF containing a section per symbol with stats + sparkline."""
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    width, height = A4
    styles = getSampleStyleSheet()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # Title page
    c.setFillColor(colors.HexColor("#111827"))
    c.rect(0, 0, width, height, fill=1, stroke=0)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(2.5*cm, height - 3.5*cm, "Stock Analytics Report")
    c.setFont("Helvetica", 12)
    c.drawString(2.5*cm, height - 4.5*cm, f"Generated: {now}")
    c.drawString(2.5*cm, height - 5.1*cm, "Includes per-symbol statistics and price history sparklines.")

    c.setFont("Helvetica-Oblique", 9)
    c.setFillColor(colors.HexColor("#cbd5e1"))
    c.drawRightString(width - 1.5*cm, 1.5*cm, "Powered by Flask • yfinance • reportlab")

    c.showPage()

    symbols = get_all_symbols()
    if not symbols:
        c.setFont("Helvetica", 12)
        c.drawString(2*cm, height - 3*cm, "No data in database.")
        c.showPage()
        c.save()
        buf.seek(0)
        return buf, "stocks_report.pdf", "application/pdf"

    for sym in symbols:
        # Header
        c.setFillColor(colors.HexColor("#0f172a"))
        c.rect(0, 0, width, height, fill=1, stroke=0)

        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(2*cm, height - 2.5*cm, f"Symbol: {sym}")

        # Stats table
        stats = calculate_stats(sym)
        if stats:
            data = [
                ["Latest", f"{stats['latest']}"],
                ["Average", f"{stats['average']}"],
                ["Min", f"{stats['min']}"],
                ["Max", f"{stats['max']}"],
                ["Trend", f"{stats['trend']}"],
                ["% Change", f"{stats['percent_change']}%"],
            ]
        else:
            data = [["Info", "No data"]]

        tbl = Table(data, colWidths=[4*cm, 10*cm])
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#111827")),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
            ("BACKGROUND", (0,1), (-1,-1), colors.HexColor("#1f2937")),
            ("TEXTCOLOR", (0,1), (-1,-1), colors.HexColor("#e5e7eb")),
            ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#374151")),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.HexColor("#1f2937"), colors.HexColor("#111827")]),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("RIGHTPADDING", (0,0), (-1,-1), 8),
            ("TOPPADDING", (0,0), (-1,-1), 6),
            ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ]))
        w, h = tbl.wrapOn(c, width-4*cm, height-10*cm)
        tbl.drawOn(c, 2*cm, height - 3.5*cm - h)

        # Sparkline (last 60 points)
        hist = get_stock_data(sym)  # [(price, date), ...] ASC
        prices = [p for (p, _) in hist][-60:] if hist else []
        spark = _sparkline_image(prices)
        spark = _sparkline_image(prices)
        if spark:
            img = ImageReader(spark)  # wrap BytesIO for PDF
            c.drawImage(img, 2*cm, height - 3.5*cm - h - 4.2*cm, width=10*cm, height=2.6*cm, mask='auto')

        # Footer
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.HexColor("#cbd5e1"))
        c.drawRightString(width - 1.5*cm, 1.5*cm, f"Generated on {now}")

        c.showPage()

    c.save()
    buf.seek(0)
    return buf, "stocks_report.pdf", "application/pdf"
