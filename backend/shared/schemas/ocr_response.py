from typing import List

from pydantic import BaseModel


class OCRFileExtractedText(BaseModel):
  filename: str
  text: str


class OCRExtractTextResponse(BaseModel):
  texts: List[OCRFileExtractedText]
