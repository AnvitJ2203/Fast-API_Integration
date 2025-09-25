from PIL import Image
import pytesseract

def extract_text(image_path: str) -> str:
    text = pytesseract.image_to_string(Image.open(image_path))
    return text
