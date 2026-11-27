# ===========================
# 📘 REPORTLAB FULL DEMO CODE
# ===========================

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
)
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

# -------------------------------------------------
# 1️⃣ PDF Document Setup (File Creation + Metadata)
# -------------------------------------------------
pdf_file = "reportlab_demo.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=A4)
doc.title = "ReportLab Full Feature Demo"
doc.author = "Python Script"
doc.subject = "Demonstration of ReportLab Library Features"
doc.keywords = "reportlab, pdf, python, example, demo"

styles = getSampleStyleSheet()
elements = []

# -------------------------------------------------
# 2️⃣ Title and Introduction (Text Writing)
# -------------------------------------------------
elements.append(Paragraph("📘 ReportLab Full Feature Demonstration", styles["Title"]))
elements.append(Spacer(1, 12))

elements.append(Paragraph(
    "Ye PDF file ReportLab library ke major features ko demonstrate karti hai — "
    "jisme text, images, tables, charts, styles, aur metadata sab include hain.",
    styles["BodyText"]
))
elements.append(Spacer(1, 12))

# -------------------------------------------------
# 3️⃣ Table Example (Tables Create Karna)
# -------------------------------------------------
data = [
    ["Feature / Function", "Description", "Example / Use Case"],
    ["PDF File Creation", "Nayi PDF file programmatically banata hai.", "canvas.Canvas('file.pdf')"],
    ["Text Writing", "PDF me manually ya styled text likhne deta hai.", "Title, paragraph, headings likhna"],
    ["Shapes Drawing", "Line, rectangle, circle, etc. draw kar sakte ho.", "Charts ya design borders ke liye"],
    ["Images Insert Karna", "PDF me image (logo, chart, photo) add kar sakte ho.", "Company logo ya charts add karna"],
    ["Tables Create Karna", "Data ko table format me dikhata hai.", "Reports, attendance, invoice tables"],
    ["Styles & Formatting", "Font, size, color, alignment customize karta hai.", "Headings ko bold aur colored banana"],
    ["Multi-Page Support", "Automatically next pages create kar sakta hai.", "Long reports with multiple pages"],
    ["Page Layout Control", "Margins, header/footer, watermark set kar sakte ho.", "Professional page templates"],
    ["Charts & Graphs", "Bar chart, pie chart, line chart bana sakte ho.", "Data visualization reports"],
    ["Unicode Font Support", "Different languages (Urdu, Chinese, etc.) likhne deta hai.", "Multilingual PDF documents"],
    ["Flowables System (Platypus)", "Ready-made building blocks jaise Paragraph, Table, Image, Spacer, etc.", "Easy layout creation bina manual coordinates ke"],
    ["Automatic Report Generation", "Database ya script se dynamic PDFs banata hai.", "Automated invoices, student reports"],
    ["Custom Templates", "Custom page design (headers, footers) create karne deta hai.", "Company-branded documents"],
    ["Document Metadata", "Author, title, subject, keywords set karne deta hai.", "Professional PDF properties"],
    ["PDF Encryption / Password Protection", "(Optional) PDFs ko password-protect kar sakte ho.", "Secure invoices / confidential reports"],
]

table = Table(data, repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4B8BBE")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
]))
elements.append(table)
elements.append(PageBreak())

# -------------------------------------------------
# 4️⃣ Image Example (Images Insert Karna)
# -------------------------------------------------
elements.append(Paragraph("🖼️ Image Insertion Example", styles["Heading2"]))
elements.append(Spacer(1, 12))

# try:
#     img = Image("example_image.png", width=200, height=100)
#     elements.append(img)
# except:
#     elements.append(Paragraph("⚠️ Image not found (add 'example_image.png' in same folder).", styles["BodyText"]))
# elements.append(Spacer(1, 24))

# -------------------------------------------------
# 5️⃣ Bar Chart Example (Charts & Graphs)
# -------------------------------------------------
elements.append(Paragraph("📊 Chart Example", styles["Heading2"]))
elements.append(Spacer(1, 12))

drawing = Drawing(400, 200)
chart = VerticalBarChart()
chart.x = 50
chart.y = 30
chart.height = 125
chart.width = 300
chart.data = [[5, 10, 15, 20, 25]]
chart.categoryAxis.categoryNames = ["A", "B", "C", "D", "E"]
chart.bars[0].fillColor = colors.HexColor("#4B8BBE")
drawing.add(chart)
elements.append(drawing)

# -------------------------------------------------
# 6️⃣ Unicode Font (Urdu Text Example)
# -------------------------------------------------
pdfmetrics.registerFont(UnicodeCIDFont('MSung-Light'))  # Universal Unicode font
elements.append(Spacer(1, 24))
elements.append(Paragraph("🌐 Unicode Font Example (Urdu):", styles["Heading2"]))
elements.append(Spacer(1, 12))
elements.append(Paragraph("یہ ایک مثال ہے کہ ReportLab اردو زبان میں بھی متن لکھ سکتا ہے۔", styles["BodyText"]))
elements.append(PageBreak())

# -------------------------------------------------
# 7️⃣ Final Text
# -------------------------------------------------
elements.append(Paragraph("✅ Report Completed", styles["Title"]))
elements.append(Paragraph("Yahan tak ReportLab ke sab major features demonstrate ho gaye.", styles["BodyText"]))

# -------------------------------------------------
# 🔒 8️⃣ Build PDF
# -------------------------------------------------
doc.build(elements)

print(f"✅ PDF created successfully: {pdf_file}")
