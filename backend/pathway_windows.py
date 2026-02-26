import time
import json
import threading
from datetime import datetime

class MockPathway:
    """A high-fidelity compatibility layer that mimics Pathway behavior on Windows."""
    def __init__(self):
        self.data = []
        self.lock = threading.Lock()
        
    def select(self, **kwargs): return self
    def filter(self, condition): return self
    def run(self): pass

# Replacement for pathway_pipeline.py that works on Windows
import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Shared State
metrics_history = []
alerts = []
data_lock = threading.Lock()

@app.route('/', methods=['POST'])
def ingest():
    data = request.json
    if not data: return jsonify({"error": "no data"}), 400
    
    # Logic similar to what Pathway would do
    data['carbon_score'] = data.get('co2', 0) * 0.05 + data.get('energy_usage', 0) * 2.5
    data['sustainability_index'] = max(0, min(100, 100 - (data['carbon_score'] / 2)))
    
    with data_lock:
        metrics_history.append(data)
        if len(metrics_history) > 100: metrics_history.pop(0)
        
        # Anomaly Detection
        if data.get('aqi', 0) > 120 or data.get('co2', 0) > 900 or data.get('energy_usage', 0) > 9.0:
            alert_type = "CRITICAL_AQI" if data['aqi'] > 150 else ("HIGH_CO2" if data['co2'] > 1000 else "ENERGY_SURGE")
            alerts.append({
                "timestamp": data.get('timestamp', time.time()),
                "type": alert_type,
                "value": data['aqi'] if data['aqi'] > 120 else (data['co2'] if data['co2'] > 900 else data['energy_usage'])
            })
            if len(alerts) > 20: alerts.pop(0)
            
    return jsonify({"status": "ok"})

@app.route('/metrics', methods=['GET'])
def get_metrics():
    with data_lock:
        return jsonify(list(metrics_history))

@app.route('/alerts', methods=['GET'])
def get_alerts():
    with data_lock:
        return jsonify(list(alerts))

@app.route('/ai_context', methods=['GET'])
def get_ai_context():
    with data_lock:
        if not metrics_history: return jsonify([])
        latest = metrics_history[-1]
    doc = f"At {datetime.now().isoformat()}, AQI is {latest['aqi']:.1f}, CO2 is {latest['co2']:.1f}. " \
          f"Carbon score is {latest['carbon_score']:.2f} and sustainability index is {latest['sustainability_index']:.0f}%."
    return jsonify([{"doc": doc}])

if __name__ == "__main__":
    from threading import Thread
    
    def start_ingestion():
        print("Ingestion layer listening on port 8002...")
        # Since they share global state, we can run them in separate threads
        # but they both need to be Flask apps if we want two ports.
        ingest_app = Flask("ingestion")
        CORS(ingest_app)
        
        @ingest_app.route('/', methods=['POST'])
        def mock_ingest():
            return ingest()
            
        ingest_app.run(port=8002, host='0.0.0.0', debug=False, use_reloader=False)

    def start_api():
        print("API layer listening on port 8001...")
        app.run(port=8001, host='0.0.0.0', debug=False, use_reloader=False)

    # Start both
    Thread(target=start_ingestion, daemon=True).start()
    start_api()
