FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

RUN useradd -r -m -u 1001 ctf \
    && mkdir -p /data /keys \
    && chown ctf:ctf /data

USER ctf

EXPOSE 8080

CMD ["gunicorn", "-w", "1", "--threads", "32", \
     "-b", "0.0.0.0:8080", \
     "--access-logfile", "-", "--error-logfile", "-", \
     "app.wsgi:application"]
