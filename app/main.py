from fastapi import FastAPI, UploadFile, File
from app.pdfparser import extract_text
from app.ocr import extract_text_ocr
from app.keyword_extractor import extract_keywords
from app.utils import is_valid_text

app = FastAPI(
    title="Resume Parser Service",
    description="PDF Resume Parsing + OCR + Keyword Extraction",
    version="1.0.0"
)

@app.post("/parse-resume")
async def parse_resume(file: UploadFile = File(...)):
    pdf_bytes = await file.read()

    # Step 1: Try PDF parser
    text = extract_text(pdf_bytes)

    # Step 2: OCR fallback
    if not is_valid_text(text):
        text = extract_text_ocr(pdf_bytes)

    # Step 3: Validate
    if not is_valid_text(text):
        return {
            "status": "invalid",
            "reason": "Unable to extract readable content"
        }

    # Step 4: Extract keywords
    keywords = extract_keywords(text)

    return {
        "status": "valid",
        "text": text,
        "keywords": keywords
    }
