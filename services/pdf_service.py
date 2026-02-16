from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.platypus import Table
import os

def generate_pdf(nama, sekolah, jalur):
    file_path = f"bukti_{nama}.pdf"
    doc = SimpleDocTemplate(file_path)
    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("BUKTI PENDAFTARAN SPMB", styles["Heading1"]))
    elements.append(Spacer(1, 12))

    data = [
        ["Nama", nama],
        ["Sekolah", sekolah],
        ["Jalur", jalur]
    ]

    table = Table(data)
    elements.append(table)

    doc.build(elements)

    return file_path
