from typing import Set

from backend.shared import AppSettings


class Settings(AppSettings):
  APP_NAME: str = "ocr-service"
  OCR_IMAGE_EXTENSIONS: Set[str] = {".jpg", ".jpeg", ".png"}
  OCR_PDF_EXTENSIONS: Set[str] = {".pdf"}

  OCR_LANG: str = "eng"
  OCR_PSM: int = 6
  OCR_OEM: int = 3
  OCR_DPI: int = 300

  class Config:
    env_file = ".env"
    case_sensitive = False


settings = Settings()
