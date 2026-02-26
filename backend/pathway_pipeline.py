import pathway as pw
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

class EnvironmentalSchema(pw.Schema):
    timestamp: float
    aqi: float
    co2: float
    temperature: float
    humidity: float
    energy_usage: float

def run_pipeline():
    # 1. Ingest streaming data via HTTP
    data = pw.io.http.receive(
        host="0.0.0.0",
        port=8002,
        schema=EnvironmentalSchema,
        data_format="json",
    )

    # 2. Compute Real-Time Analytics
    # Carbon Score: weighted average of CO2 and Energy
    # Sustainability Index: normalized score (0-100)
    enriched_data = data.select(
        *pw.this,
        carbon_score=pw.this.co2 * 0.05 + pw.this.energy_usage * 2.5,
    )
    
    enriched_data = enriched_data.select(
        *pw.this,
        sustainability_index=pw.apply(lambda cs: max(0, min(100, 100 - (cs / 2))), pw.this.carbon_score)
    )

    # 3. Detect Anomalies (with types and levels)
    anomalies = enriched_data.filter(
        (pw.this.aqi > 120) | (pw.this.co2 > 900) | (pw.this.energy_usage > 9.0)
    ).select(
        timestamp=pw.this.timestamp,
        type=pw.apply(
            lambda a, c, e: "CRITICAL_AQI" if a > 150 else ("HIGH_CO2" if c > 1000 else "ENERGY_SURGE"), 
            pw.this.aqi, pw.this.co2, pw.this.energy_usage
        ),
        value=pw.apply(lambda a, c, e: a if a > 120 else (c if c > 900 else e), pw.this.aqi, pw.this.co2, pw.this.energy_usage)
    )

    # 4. Professional API Exposure (FastAPI typically handles this, but Pathway can serve snapshots)
    # We expose endpoints that our FastAPI 'main.py' will proxy or the frontend will hit directly.
    pw.io.http.expose(enriched_data, host="0.0.0.0", port=8001, endpoint="metrics")
    pw.io.http.expose(anomalies, host="0.0.0.0", port=8001, endpoint="alerts")

    # 5. Live Vector Store for AI Chatbot (RAG)
    # We create a table that combines metrics with reasoning text for indexing
    ai_context = enriched_data.select(
        doc=pw.apply(
            lambda a, c, cs, si: f"At {datetime.now().isoformat()}, AQI is {a:.1f}, CO2 is {c:.1f}. "
                                f"Carbon score is {cs:.2f} and sustainability index is {si:.0f}%.",
            pw.this.aqi, pw.this.co2, pw.this.carbon_score, pw.this.sustainability_index
        )
    )
    
    # In a real Hackathon scenario, we would use pw.xpacks.llm to embed and query.
    # For this build, we expose the raw AI context for our FastAPI LLM wrapper.
    pw.io.http.expose(ai_context, host="0.0.0.0", port=8001, endpoint="ai_context")

    print("Pathway Streaming Pipeline initialized on ports 8000/8001")
    pw.run()

if __name__ == "__main__":
    run_pipeline()
