from paddleocr import PaddleOCR
from utils import extract_invoice_fields

ocr = PaddleOCR(use_angle_cls=True, lang='en')

def process_ocr(image_path):
    result = ocr.ocr(image_path)

    extracted_text = []

    for line in result:
        for word in line:
            extracted_text.append(word[1][0])

    full_text = " ".join(extracted_text)

    # ✅ IMPORTANT: add this
    structured_data = extract_invoice_fields(full_text)

    return {
        "raw_text": full_text,
        "structured_data": structured_data   # 🔥 THIS WAS MISSING
    }