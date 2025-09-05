import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os
from pathlib import Path
from typing import Optional
from PyPDF2 import PdfReader

class OCRService:
    def __init__(self):
        # Configure pytesseract
        # Try to find Tesseract automatically, fallback to common Windows paths
        try:
            import subprocess
            result = subprocess.run(['tesseract', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print("Tesseract found in PATH")
            else:
                raise FileNotFoundError
        except (FileNotFoundError, subprocess.SubprocessError):
            # Try common Windows installation paths
            common_paths = [
                r'C:\Program Files\Tesseract-OCR\tesseract.exe',
                r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
                r'C:\Users\Shubham Gupta\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
            ]
            for path in common_paths:
                if os.path.exists(path):
                    pytesseract.pytesseract.tesseract_cmd = path
                    print(f"Tesseract found at: {path}")
                    break
            else:
                print("Warning: Tesseract not found. OCR features may not work properly.")

        # Configure for better OCR results
        self.custom_config = r'--oem 3 --psm 6'

    def process_image(self, image_path: str) -> Optional[str]:
        """
        Extract text from an image file using OCR
        """
        try:
            # Open image
            image = Image.open(image_path)

            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')

            # Extract text
            text = pytesseract.image_to_string(image, config=self.custom_config)

            return text.strip() if text else None

        except Exception as e:
            print(f"Error processing image {image_path}: {e}")
            return None

    def extract_text_from_pdf_direct(self, pdf_path: str) -> Optional[str]:
        """
        Extract text directly from PDF using PyPDF2
        """
        try:
            reader = PdfReader(pdf_path)
            extracted_text = []

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text.strip():
                    extracted_text.append(page_text.strip())

            # Combine all pages
            full_text = "\n\n".join(extracted_text)

            return full_text if full_text else None

        except Exception as e:
            print(f"Error extracting text directly from PDF {pdf_path}: {e}")
            return None

    def process_pdf(self, pdf_path: str) -> Optional[str]:
        """
        Extract text from a PDF file.
        First tries direct text extraction, then falls back to OCR if no text is found.
        """
        try:
            # First, try to extract text directly from PDF
            print("Attempting direct text extraction from PDF...")
            direct_text = self.extract_text_from_pdf_direct(pdf_path)

            if direct_text and len(direct_text.strip()) > 10:  # Check if we got meaningful text
                print("Direct text extraction successful")
                return direct_text

            print("Direct text extraction failed or returned insufficient text, falling back to OCR...")

            # Fallback to OCR: Convert PDF pages to images and then OCR
            pages = convert_from_path(pdf_path, dpi=300)

            extracted_text = []

            for page_num, page in enumerate(pages):
                try:
                    # Convert PIL image to RGB if necessary
                    if page.mode != 'RGB':
                        page = page.convert('RGB')

                    # Extract text from page
                    page_text = pytesseract.image_to_string(page, config=self.custom_config)

                    if page_text.strip():
                        extracted_text.append(page_text.strip())

                except Exception as e:
                    print(f"Error processing page {page_num + 1}: {e}")
                    continue

            # Combine all pages
            full_text = "\n\n".join(extracted_text)

            return full_text if full_text else None

        except Exception as e:
            print(f"Error processing PDF {pdf_path}: {e}")
            return None

    def process_image_bytes(self, image_bytes: bytes) -> Optional[str]:
        """
        Extract text from image bytes directly
        """
        try:
            # Create PIL Image from bytes
            from io import BytesIO
            image = Image.open(BytesIO(image_bytes))

            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')

            # Extract text
            text = pytesseract.image_to_string(image, config=self.custom_config)

            return text.strip() if text else None

        except Exception as e:
            print(f"Error processing image bytes: {e}")
            return None
