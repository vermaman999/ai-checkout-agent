from fastapi import FastAPI
from typing import List
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

def classify_seller(seller):
    if seller["days_since_last_active"] > 7 and seller["shipments"] == 0:
        return "churn_risk"
    elif seller["days_since_signup"] < 3 and seller["shipments"] == 0:
        return "activation_needed"
    elif seller["shipments"] > 50:
        return "upsell_candidate"
    return "normal"

def get_ai_action(seller, category):
    prompt = f"""
    Seller data: {seller}
    Category: {category}

    Give:
    1. Reason (why this category)
    2. Action (what should business do)

    Keep it short.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

@app.post("/analyze")
def analyze(sellers: List[dict]):
    result = []

    for seller in sellers:
        category = classify_seller(seller)
        ai_output = get_ai_action(seller, category)

        result.append({
            "seller_id": seller["seller_id"],
            "category": category,
            "ai_insight": ai_output
        })

    return result