FROM python:3.11-slim
WORKDIR /app

COPY backend/shared/requirements.txt ./backend/shared/requirements.txt
COPY backend/gateway_service/requirements.txt ./backend/gateway_service/requirements.txt

RUN pip install --no-cache-dir \
    -r ./backend/shared/requirements.txt \
    -r ./backend/gateway_service/requirements.txt

COPY backend/shared/ ./backend/shared/
COPY backend/gateway_service/ ./backend/gateway_service/

ENV PYTHONPATH=/app

CMD ["uvicorn", "backend.gateway_service.main:app", "--host", "0.0.0.0", "--port", "8000"]
