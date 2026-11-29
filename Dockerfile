FROM python:latest

WORKDIR /app
COPY . .
RUN pip install -r requirements.txt

HEALTHCHECK CMD curl -f http://localhost:8080/health || exit 1

CMD uvicorn app.main:app --host 0.0.0.0 --port 8080
