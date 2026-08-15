FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates ./templates

RUN useradd -r -m -u 1001 web03 \
    && mkdir -p /app/uploads \
    && touch /app/flag.txt \
    && chown -R web03:web03 /app/uploads \
    && chown web03:web03 /app/flag.txt

USER web03

EXPOSE 8003

CMD ["python", "app.py"]
