from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import json
import urllib.request
import time
from pydantic import BaseModel

app = FastAPI(title="Verdex AI - Environmental Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PATHWAY_INTERNAL_API = "http://localhost:8001"

class ChatRequest(BaseModel):
    message: str

def fetch_pathway(endpoint):
    try:
        with urllib.request.urlopen(f"{PATHWAY_INTERNAL_API}/{endpoint}") as response:
            return json.loads(response.read().decode())
    except:
        return []

@app.get("/metrics")
def get_metrics():
    return fetch_pathway("metrics")

@app.get("/alerts")
def get_alerts():
    return fetch_pathway("alerts")

@app.get("/optimization")
def get_optimization():
    return {
        "recommendations": [
            {"title": "HVAC Load Balancing", "desc": "Current energy surge detected. Shifting load could reduce carbon by 12%.", "impact": "High"},
            {"title": "Renewable Transition", "desc": "Solar output peaking. Recommend switching to local solar storage.", "impact": "Medium"}
        ]
    }

@app.post("/chat")
def ai_chat(req: ChatRequest):
    context = fetch_pathway("ai_context")
    latest = context[-1]['doc'] if context else "Live environment monitoring active."
    
    msg = req.message.lower()
    if "carbon" in msg or "spike" in msg:
        return {"reply": f"Live Analytics: {latest}. Recent energy surges detected. Recommend HVAC load balancing."}
    return {"reply": f"Verdex Intelligence: {latest}. How can I assist with your sustainability goals?"}

@app.get("/esg-report")
def get_esg_data():
    return {
        "organization": "Verdex Demo Corp",
        "date": time.strftime("%Y-%m-%d"),
        "scope1": 450.2, "scope2": 890.5, "scope3": 1200.8,
        "status": "In Compliance",
        "trends": "Projected -15% reduction by year-end."
    }

if __name__ == "__main__":
    print("🚀 Verdex AI - Production Bridge on 8890")
    uvicorn.run(app, host="127.0.0.1", port=8890)
