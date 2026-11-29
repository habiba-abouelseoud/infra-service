# infra-service (orders-api)

Orders API run by the SRE team on Cloud Run.

| Path | Purpose |
|---|---|
| `app/` | FastAPI service: `POST /orders` charges an order via the payment provider |
| `Dockerfile` | Container image |
| `terraform/cloudrun.tf` | Cloud Run service definition |

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8080
pytest
```
