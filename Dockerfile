FROM python:3.9-slim-buster

WORKDIR /app
COPY . .
RUN pip install -r requirements.txt

RUN adduser --system --group appuser
USER appuser

HEALTHCHECK CMD curl -f http://localhost:8080/health || exit 1

CMD uvicorn app.main:app --host 0.0.0.0 --port 8080
