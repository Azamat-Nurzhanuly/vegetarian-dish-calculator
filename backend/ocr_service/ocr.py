import os
import tempfile

from PIL import Image
from fastapi import UploadFile
from langsmith import traceable

from backend.ocr_service.config import settings
from backend.ocr_service.utils import ocr_image, ocr_pdf
from backend.shared.schemas.ocr_response import OCRFileExtractedText


@traceable
async def extract_text_from_upload(file: UploadFile) -> OCRFileExtractedText | None:
  suffix = os.path.splitext(file.filename)[1].lower()

  if suffix not in settings.OCR_IMAGE_EXTENSIONS | settings.OCR_PDF_EXTENSIONS:
    raise ValueError("Unsupported file type")

  with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
    tmp.write(await file.read())
    tmp_path = tmp.name

  try:
    if suffix in settings.OCR_IMAGE_EXTENSIONS:
      image = Image.open(tmp_path)
      return OCRFileExtractedText(filename=file.filename, text=ocr_image(image))

    if suffix in settings.OCR_PDF_EXTENSIONS:
      return OCRFileExtractedText(filename=file.filename, text=ocr_pdf(tmp_path))

  finally:
    os.remove(tmp_path)
