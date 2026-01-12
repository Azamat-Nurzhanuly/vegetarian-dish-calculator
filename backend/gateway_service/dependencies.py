from backend.gateway_service.config import settings
from backend.shared.clients.llm_client import LLMServiceClient
from backend.shared.clients.ocr_client import OCRServiceClient


def get_ocr_client() -> OCRServiceClient:
  return OCRServiceClient(base_url=settings.OCR_SERVICE_URL, timeout=settings.HTTP_TIMEOUT)


def get_llm_client() -> LLMServiceClient:
  return LLMServiceClient(base_url=settings.LLM_SERVICE_URL, timeout=settings.HTTP_TIMEOUT)
