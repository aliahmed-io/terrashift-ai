FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000

WORKDIR /app

# Install CPU-only PyTorch wheel first to keep image size small and builds fast
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch>=2.1.0

COPY requirements.txt .
RUN grep -v '^torch' requirements.txt > requirements.no-torch.txt \
    && pip install --no-cache-dir -r requirements.no-torch.txt \
    && rm requirements.no-torch.txt

COPY terrashift ./terrashift

EXPOSE 8000

CMD ["sh", "-c", "uvicorn terrashift.api.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
