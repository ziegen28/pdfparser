from pdf2image import convert_from_bytes
import pytesseract

def extract_text_ocr(pdf_bytes: bytes) -> str:
    images = convert_from_bytes(pdf_bytes)
    text = ""
    for img in images:
        text += pytesseract.image_to_string(img) + "\n"
    return text.lower().strip()
