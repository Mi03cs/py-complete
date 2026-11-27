# ============================================================
# 📘 Complete openpyxl Example
# Creates Excel file and performs all actions automatically
# ============================================================

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.drawing.image import Image

# ------------------------------------------------------------
# 1️⃣ Create a new Excel Workbook
# ------------------------------------------------------------
wb = Workbook()
sheet = wb.active
sheet.title = "Sales Report"

# ------------------------------------------------------------
# 2️⃣ Write Data to Excel
# ------------------------------------------------------------
sheet.append(["Product", "Quantity", "Price", "Total"])

data = [
    ["Apple", 10, 50],
    ["Banana", 20, 30],
    ["Mango", 15, 40],
    ["Grapes", 12, 45],
    ["Orange", 25, 35]
]

for row in data:
    sheet.append(row)

# ------------------------------------------------------------
# 3️⃣ Add Formula for Total Column
# ------------------------------------------------------------
for row in range(2, len(data) + 2):
    sheet[f"D{row}"] = f"=B{row}*C{row}"

# ------------------------------------------------------------
# 4️⃣ Apply Formatting (Header & Borders)
# ------------------------------------------------------------
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
thin_border = Border(left=Side(style="thin"), right=Side(style="thin"),
                     top=Side(style="thin"), bottom=Side(style="thin"))

for cell in sheet[1]:
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")

for row in sheet.iter_rows(min_row=1, max_row=6, min_col=1, max_col=4):
    for cell in row:
        cell.border = thin_border
        cell.alignment = Alignment(horizontal="center", vertical="center")

# ------------------------------------------------------------
# 5️⃣ Create a Bar Chart (Product vs Quantity)
# ------------------------------------------------------------
chart = BarChart()
chart.title = "Product Quantity"
chart.x_axis.title = "Products"
chart.y_axis.title = "Quantity Sold"

values = Reference(sheet, min_col=2, min_row=1, max_row=len(data)+1)
categories = Reference(sheet, min_col=1, min_row=2, max_row=len(data)+1)

chart.add_data(values, titles_from_data=True)
chart.set_categories(categories)

sheet.add_chart(chart, "F2")

# ------------------------------------------------------------
# 6️⃣ Insert an Image (if available)
# ------------------------------------------------------------
try:
    img = Image("logo.png")  # keep 'logo.png' in same folder
    img.width = 120
    img.height = 60
    sheet.add_image(img, "A9")
except FileNotFoundError:
    print("⚠️ No 'logo.png' found, skipping image insertion.")

# ------------------------------------------------------------
# 7️⃣ Save Excel File
# ------------------------------------------------------------
file_name = "OpenPyXL_Automation.xlsx"
wb.save(file_name)
print(f"✅ Excel file '{file_name}' created successfully!")

# ------------------------------------------------------------
# 8️⃣ Read Back the Data (Verification)
# ------------------------------------------------------------
wb2 = load_workbook(file_name)
sheet2 = wb2["Sales Report"]

print("\n📊 Data inside Excel:")
for row in sheet2.iter_rows(values_only=True):
    print(row)
