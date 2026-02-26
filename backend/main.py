import uvicorn
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests
import subprocess
import sys
import time
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Verdex AI - Environmental Intelligence API")

# Enable CORS for React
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

@app.get("/metrics")
async def get_metrics():
    try:
        response = requests.get(f"{PATHWAY_INTERNAL_API}/metrics")
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=503, detail="Pathway service unavailable")

@app.get("/alerts")
async def get_alerts():
    try:
        response = requests.get(f"{PATHWAY_INTERNAL_API}/alerts")
        return response.json()
    except Exception as e:
        return []

@app.post("/chat")
async def ai_chat(req: ChatRequest):
    try:
        # 1. Fetch live context from Pathway
        context_res = requests.get(f"{PATHWAY_INTERNAL_API}/ai_context")
        context_data = context_res.json()
        latest_context = context_data[-1]['doc'] if context_data else "No live context available."
        
        # 2. Logic for RAG-style response (simulated for Hackathon without OpenAI key)
        # In production, this would hit an LLM with the context above.
        msg = req.message.lower()
        if "carbon" in msg or "spike" in msg:
            return {"reply": f"Analysis based on live data: {latest_context}. Recent carbon spikes are linked to high energy usage (detecting surge). Recommendations: Shift HVAC loads."}
        elif "aqi" in msg or "air" in msg:
            return {"reply": f"Current Air Quality analysis: {latest_context}. Air quality is within safe thresholds but trending higher."}
        else:
            return {"reply": f"Verdex AI Assistant: {latest_context}. How can I help you optimize your sustainability strategy today?"}
    except Exception as e:
        return {"reply": "I'm having trouble connecting to the live intelligence layer right now. Please check service status."}

@app.get("/esg-report")
async def get_esg_data():
    # Summarized data for the frontend to build the PDF
    return {
        "organization": "Verdex Demo Corp",
        "date": time.strftime("%Y-%m-%d"),
        "scope1": 450.2,
        "scope2": 890.5,
        "scope3": 1200.8,
        "status": "In Compliance",
        "trends": "Projected -15% reduction by year-end based on current optimization."
    }

@app.get("/optimization")
async def get_optimization():
    # In a real scenario, this would compute recommendations based on Pathway data.
    return {
        "recommendations": [
            {"title": "HVAC Load Balancing", "desc": "Current energy surge detected in Zone B. Shifting load to off-peak could reduce carbon by 12%.", "impact": "High"},
            {"title": "Renewable Transition", "desc": "Solar output is peaking. Recommend switching primary grid to local solar storage for the next 4 hours.", "impact": "Medium"}
        ]
    }

def start_services():
    print("🚀 Starting Professional Verdex AI Stack...")
    
    # Detect platform for Pathway
    import platform
    pathway_script = "pathway_windows.py" if platform.system() == "Windows" else "pathway_pipeline.py"
    
    # Start Pathway (or Compatibility Layer) in background
    pipeline_proc = subprocess.Popen([sys.executable, pathway_script])
    print(f"Pathway engine ({pathway_script}) started.")
    
    # Start Stream Generator in background
    # Note: On Windows mock, we redirect generator to port 8001 root
    generator_env = os.environ.copy()
    if platform.system() == "Windows":
        # We'll tell the generator to use 8001 if the mock combines them
        pass 

    generator_proc = subprocess.Popen([sys.executable, "stream_generator.py"])
    print("Data stream initialized.")
    
    # Start FastAPI
    uvicorn.run(app, host="0.0.0.0", port=8080)

if __name__ == "__main__":
    start_services()
