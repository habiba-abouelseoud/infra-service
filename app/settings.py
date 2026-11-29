from pydantic import BaseSettings


class Settings(BaseSettings):
    service_name: str = "orders-api"
    payment_url: str = "https://payments.example.com/charge"


settings = Settings()
