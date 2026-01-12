FROM python:3.11-slim
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY backend/shared/requirements.txt ./backend/shared/requirements.txt
COPY backend/ocr_service/requirements.txt ./backend/ocr_service/requirements.txt

RUN pip install --no-cache-dir \
    -r ./backend/shared/requirements.txt \
    -r ./backend/ocr_service/requirements.txt

COPY backend/shared/ ./backend/shared/
COPY backend/ocr_service/ ./backend/ocr_service/

ENV PYTHONPATH=/app

CMD ["uvicorn", "backend.ocr_service.main:app", "--host", "0.0.0.0", "--port", "8000"]
