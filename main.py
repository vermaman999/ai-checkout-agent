
from fastapi import FastAPI
from typing import List

app = FastAPI()

def classify_seller(seller):
    if seller["days_since_last_active"] > 7 and seller["shipments"] == 0:
        return "churn_risk"
    elif seller["days_since_signup"] < 3 and seller["shipments"] == 0:
        return "activation_needed"
    elif seller["shipments"] > 50:
        return "upsell_candidate"
    return "normal"

@app.post("/analyze")
def analyze(sellers: List[dict]):
    result = []
    
    for seller in sellers:
        category = classify_seller(seller)
        result.append({
            "seller_id": seller["seller_id"],
            "category": category
        })
    
    return result