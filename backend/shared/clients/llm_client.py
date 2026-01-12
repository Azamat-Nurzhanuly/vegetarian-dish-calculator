from backend.shared.clients.base_client import BaseClient
from backend.shared.schemas.ocr_response import OCRExtractTextResponse


class LLMServiceClient(BaseClient):
  async def start_analysis(self, texts: OCRExtractTextResponse):
    resp = await self.client.post(
      "/analyze-menu",
      json=texts.model_dump(),
    )
    resp.raise_for_status()
    return resp.json()
