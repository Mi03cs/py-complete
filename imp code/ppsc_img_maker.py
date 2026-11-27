import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

from PIL import Image, ImageOps


# ============================================================
# PASSPORT PHOTO RESIZER
# ============================================================

# Required photograph dimensions
WIDTH_CM = 3.5
HEIGHT_CM = 4.5

# Print resolution
DPI = 300

# Maximum allowed file size
MAX_FILE_SIZE_KB = 60

# Output filename
OUTPUT_NAME = "ready_img.jpg"


# ============================================================
# Convert CM to Pixels
# ============================================================

def cm_to_pixels(cm, dpi):
    return round((cm / 2.54) * dpi)


TARGET_WIDTH = cm_to_pixels(WIDTH_CM, DPI)
TARGET_HEIGHT = cm_to_pixels(HEIGHT_CM, DPI)


# ============================================================
# Crop Image to 3.5 : 4.5 Ratio
# ============================================================

def crop_to_required_ratio(image):

    target_ratio = WIDTH_CM / HEIGHT_CM
    current_ratio = image.width / image.height

    if current_ratio > target_ratio:

        # Image is too wide
        new_width = round(image.height * target_ratio)

        left = (image.width - new_width) // 2
        right = left + new_width

        image = image.crop(
            (left, 0, right, image.height)
        )

    elif current_ratio < target_ratio:

        # Image is too tall
        new_height = round(image.width / target_ratio)

        top = (image.height - new_height) // 2
        bottom = top + new_height

        image = image.crop(
            (0, top, image.width, bottom)
        )

    return image


# ============================================================
# Resize Image
# ============================================================

def resize_image(image):

    return image.resize(
        (TARGET_WIDTH, TARGET_HEIGHT),
        Image.Resampling.LANCZOS
    )


# ============================================================
# Save JPG Below 60 KB
# ============================================================

def save_under_60kb(image, output_path):

    max_bytes = MAX_FILE_SIZE_KB * 1024

    image = image.convert("RGB")

    # Try different JPEG qualities
    for quality in range(95, 10, -1):

        image.save(
            output_path,
            format="JPEG",
            quality=quality,
            optimize=True,
            progressive=False,
            dpi=(DPI, DPI)
        )

        file_size = os.path.getsize(output_path)

        if file_size <= max_bytes:

            return quality, file_size

    raise ValueError(
        "Unable to reduce the image below 60 KB."
    )


# ============================================================
# Process Selected Photo
# ============================================================

def process_photo(input_file):

    input_path = Path(input_file)

    # Same folder as selected image
    output_folder = input_path.parent

    # Output path
    output_path = output_folder / OUTPUT_NAME

    # Open image
    image = Image.open(input_path)

    # Correct phone-camera orientation
    image = ImageOps.exif_transpose(image)

    # Crop to required ratio
    image = crop_to_required_ratio(image)

    # Resize to exact dimensions
    image = resize_image(image)

    # Save below 60 KB
    quality, file_size = save_under_60kb(
        image,
        output_path
    )

    return output_path, quality, file_size


# ============================================================
# Browse / Select Photo
# ============================================================

def browse_photo():

    file_path = filedialog.askopenfilename(

        title="Select Photograph",

        filetypes=[
            (
                "Image Files",
                "*.jpg *.jpeg *.png *.webp *.bmp *.tif *.tiff"
            ),
            ("JPG Files", "*.jpg *.jpeg"),
            ("PNG Files", "*.png"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:

        output_path, quality, file_size = process_photo(
            file_path
        )

        messagebox.showinfo(
            "Success",
            f"Photo created successfully!\n\n"
            f"Output File:\n"
            f"{output_path}\n\n"
            f"Size: {file_size / 1024:.2f} KB\n"
            f"JPEG Quality: {quality}\n\n"
            f"Dimensions:\n"
            f"{WIDTH_CM} cm × {HEIGHT_CM} cm\n"
            f"{TARGET_WIDTH} × {TARGET_HEIGHT} pixels\n"
            f"{DPI} DPI"
        )

    except Exception as error:

        messagebox.showerror(
            "Error",
            f"Unable to process the photograph.\n\n"
            f"Error:\n{error}"
        )


# ============================================================
# GUI
# ============================================================

root = tk.Tk()

root.title("Passport Photo Resizer")

root.geometry("520x330")

root.resizable(False, False)


# ------------------------------------------------------------
# Main Heading
# ------------------------------------------------------------

title_label = tk.Label(
    root,
    text="Passport Photo Resizer",
    font=("Segoe UI", 20, "bold")
)

title_label.pack(pady=(35, 10))


# ------------------------------------------------------------
# Requirements
# ------------------------------------------------------------

requirements = tk.Label(
    root,
    text=(
        "Required Size: 3.5 cm × 4.5 cm\n"
        "Resolution: 300 DPI\n"
        "Format: JPG\n"
        "Maximum File Size: 60 KB"
    ),
    font=("Segoe UI", 11),
    justify="center"
)

requirements.pack(pady=10)


# ------------------------------------------------------------
# Browse Button
# ------------------------------------------------------------

browse_button = tk.Button(
    root,
    text="Browse / Select Photo",
    command=browse_photo,
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    cursor="hand2"
)

browse_button.pack(pady=25)


# ------------------------------------------------------------
# Output Information
# ------------------------------------------------------------

output_label = tk.Label(
    root,
    text="Output: ready_img.jpg\n"
         "Saved automatically in the selected photo's folder",
    font=("Segoe UI", 9),
    justify="center"
)

output_label.pack()


# ------------------------------------------------------------
# Start Application
# ------------------------------------------------------------

root.mainloop()