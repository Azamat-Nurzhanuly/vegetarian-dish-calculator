FROM python:3.11-slim
WORKDIR /app

COPY backend/shared/requirements.txt ./backend/shared/requirements.txt
COPY backend/llm_service/requirements.txt ./backend/llm_service/requirements.txt

RUN pip install --no-cache-dir \
    -r ./backend/shared/requirements.txt \
    -r ./backend/llm_service/requirements.txt

RUN python -m spacy download en_core_web_sm

COPY backend/shared/ ./backend/shared/
COPY backend/llm_service/ ./backend/llm_service/

ENV PYTHONPATH=/app

CMD ["uvicorn", "backend.llm_service.main:app", "--host", "0.0.0.0", "--port", "8000"]
