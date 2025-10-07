# backend/ocr_utils.py
import io
from typing import Optional
from PIL import Image
import pytesseract
try:
    import fitz  
except Exception:
    fitz = None

def extract_text_from_file(file_bytes: bytes, filename: str) -> str:
    """
    Extract text from PDF/DOCX/TXT.
    
    """
    name = filename.lower()
    if name.endswith('.pdf') and fitz:
        doc = fitz.open(stream=file_bytes, filetype='pdf')
        full_text = []
        for page in doc:
            text = page.get_text().strip()
            if text:
                full_text.append(text)
            else:
                pix = page.get_pixmap()
                img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                ocr_text = pytesseract.image_to_string(img)
                full_text.append(ocr_text)
        return "\n".join(full_text)
    else:
        # try decode for text-like files
        try:
            return file_bytes.decode('utf-8')
        except Exception:
            # attempt OCR on file bytes (if it's an image)
            try:
                img = Image.open(io.BytesIO(file_bytes))
                return pytesseract.image_to_string(img)
            except Exception:
                return ""
