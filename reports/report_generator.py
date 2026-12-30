import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def _report_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        final_report = content.get("final_report")
        if isinstance(final_report, str):
            return final_report
        raise TypeError("Dictionary content must contain a string 'final_report'")
    raise TypeError("content must be a string or a report dictionary")


def save_markdown_report(content, filename="executive_report.md"):
    os.makedirs("./data/outputs", exist_ok=True)
    path = f"./data/outputs/{filename}"
    report_text = _report_text(content)

    with open(path, "w", encoding="utf-8") as file:
        file.write(report_text)

    return path

def save_pdf_report(content, filename="executive_report.pdf"):
    os.makedirs("./data/outputs", exist_ok=True)
    path = f"./data/outputs/{filename}"
    report_text = _report_text(content)

    c = canvas.Canvas(path, pagesize=letter)
    width, height = letter

    y = height - 40

    for line in report_text.split("\n"):
        if y < 40:
            c.showPage()
            y = height - 40

        c.drawString(40, y, line[:100])
        y -= 14

    c.save()

    return path