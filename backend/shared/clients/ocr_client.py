from typing import List

from fastapi import UploadFile

from backend.shared.clients.base_client import BaseClient
from backend.shared.schemas.ocr_response import OCRExtractTextResponse


class OCRServiceClient(BaseClient):
  async def extract_text(self, files: List[UploadFile]):
    multipart_files = []

    for file in files:
      content = await file.read()
      multipart_files.append(
        (
          "files",
          (
            file.filename,
            content,
            file.content_type,
          ),
        )
      )

    resp = await self.client.post(
      "/extract-text",
      files=multipart_files,
    )
    resp.raise_for_status()
    return OCRExtractTextResponse(**resp.json())
