FROM python:3.11-slim
WORKDIR /app

COPY backend/shared/requirements.txt ./backend/shared/requirements.txt
COPY backend/mcp_service/requirements.txt ./backend/mcp_service/requirements.txt

RUN pip install --no-cache-dir \
    -r ./backend/shared/requirements.txt \
    -r ./backend/mcp_service/requirements.txt

COPY backend/shared/ ./backend/shared/
COPY backend/mcp_service/ ./backend/mcp_service/

ENV PYTHONPATH=/app

CMD ["python", "backend/mcp_service/server.py"]
