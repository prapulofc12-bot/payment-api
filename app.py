from flask import Flask, jsonify, request

app = Flask(__name__)
VERSION = "1.0"


@app.get("/")
def home():
    return jsonify(service="payment-api", version=VERSION)


@app.get("/health")
def health():
    return jsonify(status="ok"), 200


@app.post("/pay")
def pay():
    data = request.get_json(silent=True) or {}
    amount = data.get("amount")
    if not isinstance(amount, (int, float)) or amount <= 0:
        return jsonify(error="amount must be a positive number"), 400
    return jsonify(status="paid", amount=amount, version=VERSION), 200