FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates ./templates
COPY static ./static

RUN useradd -r -m -u 1001 web02 \
    && mkdir -p /data \
    && chown web02:web02 /data

USER web02

EXPOSE 8002

CMD ["python", "app.py"]
