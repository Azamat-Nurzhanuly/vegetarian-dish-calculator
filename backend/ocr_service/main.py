from typing import List

from fastapi import FastAPI, UploadFile, File
from langsmith import traceable

from backend.ocr_service.ocr import extract_text_from_upload
from backend.shared.schemas.ocr_response import OCRExtractTextResponse

app = FastAPI()


@traceable
@app.post("/extract-text")
async def process_menu(
  files: List[UploadFile] = File(...),
):
  result: OCRExtractTextResponse = OCRExtractTextResponse(texts=[])
  for file in files:
    file_text = await extract_text_from_upload(file)
    result.texts.append(file_text)
  return result


if __name__ == "__main__":
  import uvicorn

  uvicorn.run(app, host="localhost", port=8001)
