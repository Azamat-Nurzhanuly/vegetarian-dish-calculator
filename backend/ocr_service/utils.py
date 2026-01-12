from typing import List

import cv2
import numpy as np
import pytesseract
from PIL import Image
from langsmith import traceable
from pdf2image import convert_from_path

from backend.ocr_service.config import settings

OCR_CONFIG = f"--oem {settings.OCR_OEM} --psm {settings.OCR_PSM}"


def preprocess_image(pil_img: Image.Image) -> np.ndarray:
  img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2GRAY)
  img = cv2.threshold(
    img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
  )[1]
  return img


@traceable
def ocr_image(pil_img: Image.Image) -> str:
  processed = preprocess_image(pil_img)
  return pytesseract.image_to_string(
    processed,
    lang=settings.OCR_LANG,
    config=OCR_CONFIG
  )


@traceable
def ocr_pdf(pdf_path: str) -> str:
  pages: List[Image.Image] = convert_from_path(
    pdf_path,
    dpi=settings.OCR_DPI
  )

  text_pages = []
  for i, page in enumerate(pages):
    page_text = ocr_image(page)
    text_pages.append(page_text)

  return "\n\n".join(text_pages)
