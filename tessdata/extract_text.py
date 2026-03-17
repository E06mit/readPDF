import os
from pdf2image import convert_from_path
import pytesseract
from PIL import Image

# --- Configuration ---
BOOK_DIR = r"D:\hon\tesseract\book"   # parent folder containing zhu_book1, zhu_book2, etc.
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
TESSDATA_DIR = r"D:\hon\tesseract\tessdata"
POPPLER_PATH = r"D:\hon\tesseract\poppler-24.08.0\Library\bin"

# --- Setup ---
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
os.environ['TESSDATA_PREFIX'] = TESSDATA_DIR

# --- Loop through all zhu_book folders ---
for folder_name in os.listdir(BOOK_DIR):
    folder_path = os.path.join(BOOK_DIR, folder_name)

    # Only process directories that start with "zhu_book"
    if os.path.isdir(folder_path) and folder_name.startswith("zhu_book"):
        print(f"\n=== Processing folder: {folder_name} ===")

        # Loop through all PDFs in this folder
        for pdf_file in os.listdir(folder_path):
            if pdf_file.lower().endswith(".pdf"):
                pdf_path = os.path.join(folder_path, pdf_file)
                output_file = os.path.splitext(pdf_file)[0] + ".txt"
                output_path = os.path.join(folder_path, output_file)

                print(f"Processing {pdf_file}...")

                # Convert PDF to images
                pages = convert_from_path(pdf_path, dpi=600, poppler_path=POPPLER_PATH)

                with open(output_path, "w", encoding="utf-8") as out:
                    for i, page in enumerate(pages, start=1):
                        print(f"  OCR page {i}...")

                        # Convert to grayscale
                        gray = page.convert('L')

                        # OCR
                        config = "--psm 3 --oem 1"
                        text = pytesseract.image_to_string(gray, lang='chi_tra', config=config)

                        # Save output
                        out.write(f"\n--- Page {i} ---\n")
                        out.write(text)

                print(f"OCR complete! Text saved to {output_path}")

