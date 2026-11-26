from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Passcraft Profit Model", version="0.1.0")

class PassInputs(BaseModel):
    price: float = Field(gt=0, le=1000)
    cap: int = Field(gt=0, le=10000)
    visits: int = Field(gt=0, le=52)
    redemption_pct: float = Field(ge=0, le=100)
    incremental_pct: float = Field(ge=0, le=100)
    average_check: float = Field(gt=0, le=1000)
    food_cost_pct: float = Field(ge=0, le=100)

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/model")
def model_pass(i: PassInputs):
    redemptions = i.cap * i.visits * i.redemption_pct / 100
    revenue = i.cap * i.price
    service_cost = redemptions * i.average_check * i.food_cost_pct / 100
    incremental_spend = redemptions * i.average_check * i.incremental_pct / 100
    profit = revenue + incremental_spend - service_cost
    per_pass = profit / i.cap
    risk = "loss" if profit < 0 else "watch" if per_pass < i.price * .3 else "healthy"
    return {"pass_revenue": round(revenue, 2), "expected_redemptions": round(redemptions, 2), "service_cost": round(service_cost, 2), "incremental_spend": round(incremental_spend, 2), "expected_profit": round(profit, 2), "profit_per_pass": round(per_pass, 2), "risk": risk}
