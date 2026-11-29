from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint():
    assert client.get("/health").status_code == 200


def test_create_order_charges_payment():
    with patch("app.main.requests.post") as mock_post:
        mock_post.return_value = MagicMock(status_code=200)
        response = client.post("/orders", json={"order_id": "A1", "amount": 10})
    assert response.status_code == 200
    assert response.json()["status"] == "paid"


def test_payment_call_has_timeout():
    with patch("app.main.requests.post") as mock_post:
        mock_post.return_value = MagicMock(status_code=200)
        client.post("/orders", json={"order_id": "A1", "amount": 10})
    assert "timeout" in mock_post.call_args.kwargs
