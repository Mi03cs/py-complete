import os
from PIL import Image

# 🔹 Input folder
input_folder = r"E:\pdf piicd certificate"

# 🔹 Output folder (new folder named "pdf")
output_folder = os.path.join(input_folder, "pdf")

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Loop through all files in input folder
for file_name in os.listdir(input_folder):

    if file_name.lower().endswith((".jpg", ".jpeg")):

        jpg_path = os.path.join(input_folder, file_name)

        # Create PDF name
        pdf_name = os.path.splitext(file_name)[0] + ".pdf"
        pdf_path = os.path.join(output_folder, pdf_name)

        try:
            image = Image.open(jpg_path)

            # Convert to RGB (important for PDF)
            if image.mode in ("RGBA", "P"):
                image = image.convert("RGB")

            # Save as PDF
            image.save(pdf_path, "PDF", resolution=300.0)

            print(f"✅ Converted: {file_name} → {pdf_name}")

        except Exception as e:
            print(f"❌ Error processing {file_name}: {e}")

print("\n🎯 All JPG files converted successfully!")