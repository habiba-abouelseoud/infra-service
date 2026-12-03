"""Orders API: accepts orders and charges them through the payment provider."""
import requests
from fastapi import FastAPI
from pydantic import BaseModel

from app.settings import settings

app = FastAPI(title=settings.service_name)


class Order(BaseModel):
    order_id: str
    amount: float


@app.post("/orders")
def create_order(order: Order):
    response = requests.post(settings.payment_url, json=order.model_dump())
    response.raise_for_status()
    return {"order_id": order.order_id, "status": "paid"}

@app.get("/health")
def health_check():
    return {"status": "ok"}