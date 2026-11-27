# -------------------------------------------------------------
# 📊 Full Demonstration of python-pptx Library
# -------------------------------------------------------------
# Required library: python-pptx
# Install first (if not installed):
#     pip install python-pptx
# -------------------------------------------------------------

from pptx import Presentation                     # Main class to create/load PowerPoint
from pptx.util import Inches                      # Used for positioning & sizing
from pptx.chart.data import CategoryChartData     # Chart data manager class
from pptx.enum.chart import XL_CHART_TYPE         # Enum for different chart types

# -------------------------------------------------------------
# STEP 1: Create a new PowerPoint Presentation object
# -------------------------------------------------------------
prs = Presentation()

# -------------------------------------------------------------
# STEP 2: Add a Slide with Title and Subtitle Layout
# -------------------------------------------------------------
slide_layout = prs.slide_layouts[0]       # Layout[0] means Title & Subtitle
slide = prs.slides.add_slide(slide_layout)

# Add Title and Subtitle Text
slide.shapes.title.text = "python-pptx Library Demo"
slide.placeholders[1].text = "Created Automatically Using Python"

# -------------------------------------------------------------
# STEP 3: Add a Custom Text Box to a New Slide
# -------------------------------------------------------------
text_slide = prs.slides.add_slide(prs.slide_layouts[5])  # Layout[5] = Blank slide

# Position and size in Inches (x, y, width, height)
left, top, width, height = Inches(1), Inches(2), Inches(6), Inches(1)
textbox = text_slide.shapes.add_textbox(left, top, width, height)

# TextFrame holds the text inside a shape
text_frame = textbox.text_frame
text_frame.text = "This text box was added using the Shape and TextFrame classes."

# -------------------------------------------------------------
# STEP 4: Add an Image to the Same Slide
# -------------------------------------------------------------
# 📸 Make sure the image file path exists in your folder
image_path = "example.jpg"  # Replace with your image name or path

try:
    text_slide.shapes.add_picture(image_path, Inches(1), Inches(3), Inches(4), Inches(3))
except FileNotFoundError:
    text_frame.add_paragraph().text = "(Image file not found, skipping image...)"

# -------------------------------------------------------------
# STEP 5: Add a Table on a New Slide
# -------------------------------------------------------------
table_slide = prs.slides.add_slide(prs.slide_layouts[5])

# Define rows, cols, and size
rows, cols = 3, 3
left, top, width, height = Inches(1), Inches(1.5), Inches(6), Inches(1.5)
table = table_slide.shapes.add_table(rows, cols, left, top, width, height).table

# Fill header row
table.cell(0, 0).text = "Name"
table.cell(0, 1).text = "Role"
table.cell(0, 2).text = "Experience"

# Fill data rows
data = [
    ("Janson", "Developer", "2 Years"),
    ("Alex", "Designer", "3 Years")
]

for i, (name, role, exp) in enumerate(data, start=1):
    table.cell(i, 0).text = name
    table.cell(i, 1).text = role
    table.cell(i, 2).text = exp

# -------------------------------------------------------------
# STEP 6: Add a Chart to Another Slide
# -------------------------------------------------------------
chart_slide = prs.slides.add_slide(prs.slide_layouts[5])

# Prepare chart data using ChartData class
chart_data = CategoryChartData()
chart_data.categories = ["Q1", "Q2", "Q3", "Q4"]
chart_data.add_series("Sales", (150, 250, 300, 200))

# Define chart position and size
x, y, cx, cy = Inches(1), Inches(2), Inches(6), Inches(3)

# Add chart shape
chart_slide.shapes.add_chart(
    XL_CHART_TYPE.COLUMN_CLUSTERED, x, y, cx, cy, chart_data
)

# -------------------------------------------------------------
# STEP 7: Save the PowerPoint File
# -------------------------------------------------------------
prs.save("python_pptx_demo.pptx")

print("✅ Presentation created successfully: python_pptx_demo.pptx")

# -------------------------------------------------------------
# END OF SCRIPT
# -------------------------------------------------------------
