import json
from pathlib import Path
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
fixture = json.loads((Path(__file__).parents[2] / "data" / "demo.json").read_text())

def payload():
    offer = fixture["offers"][0]
    return {"price": offer["price"], "cap": offer["cap"], "visits": offer["visits"], "redemption_pct": offer["redemptionPct"], "incremental_pct": offer["incrementalPct"], "average_check": fixture["baseline"]["averageCheck"], "food_cost_pct": fixture["baseline"]["foodCostPct"]}

def test_health(): assert client.get("/health").json() == {"status":"ok"}
def test_models_shared_demo_fixture():
    response = client.post("/model", json=payload())
    assert response.status_code == 200
    assert response.json()["risk"] == "healthy"
    assert response.json()["expected_profit"] > 0
def test_rejects_invalid_redemption():
    body = payload(); body["redemption_pct"] = 110
    assert client.post("/model", json=body).status_code == 422
def test_rejects_zero_cap():
    body = payload(); body["cap"] = 0
    assert client.post("/model", json=body).status_code == 422
