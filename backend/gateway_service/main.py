from typing import List

from fastapi import FastAPI, UploadFile, File, Depends
from langsmith import traceable

from backend.gateway_service.dependencies import get_ocr_client, get_llm_client
from backend.shared.clients.llm_client import LLMServiceClient
from backend.shared.clients.ocr_client import OCRServiceClient
from backend.shared.schemas.ocr_response import OCRExtractTextResponse

app = FastAPI()


@traceable
@app.post("/process-menu")
async def process_menu(
  files: List[UploadFile] = File(...),
  ocr_client: OCRServiceClient = Depends(get_ocr_client),
  llm_client: LLMServiceClient = Depends(get_llm_client)
):
  ocr: OCRExtractTextResponse = await ocr_client.extract_text(files)
  analysis = await llm_client.start_analysis(ocr)
  return analysis


if __name__ == "__main__":
  import uvicorn

  uvicorn.run(app, host="localhost", port=8000)
