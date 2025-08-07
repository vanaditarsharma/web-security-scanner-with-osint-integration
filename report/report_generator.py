from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_report(filename, target, findings):
    path = os.path.join("output/reports", f"{filename}.pdf")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    c = canvas.Canvas(path, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "Web Vulnerability Scan Report")
    c.setFont("Helvetica", 12)
    c.drawString(100, 730, f"Target: {target}")

    y = 700
    for category, items in findings.items():
        c.setFont("Helvetica-Bold", 14)
        c.drawString(100, y, category)
        y -= 20
        c.setFont("Helvetica", 12)
        for item in items:
            c.drawString(120, y, f"- {item}")
            y -= 15
            if y < 50:
                c.showPage()
                y = 750

    c.save()
    return path
