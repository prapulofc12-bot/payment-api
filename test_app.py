from app import app


def test_health():
    client = app.test_client()
    assert client.get("/health").status_code == 200


def test_pay_ok():
    client = app.test_client()
    r = client.post("/pay", json={"amount": 499})
    assert r.status_code == 200
    assert r.get_json()["status"] == "paid"


def test_pay_rejects_negative_amount():
    client = app.test_client()
    assert client.post("/pay", json={"amount": -5}).status_code == 400