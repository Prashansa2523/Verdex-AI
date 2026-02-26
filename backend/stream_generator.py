import time
import random
import requests
import json

# Pathway ingestion endpoint
URL = "http://localhost:8002/"

def generate_data():
    """Generates simulated environmental data."""
    data = {
        "timestamp": time.time(),
        "aqi": random.uniform(20, 200),
        "co2": random.uniform(300, 1200),
        "temperature": random.uniform(18, 35),
        "humidity": random.uniform(30, 80),
        "energy_usage": random.uniform(1.0, 10.0),
    }
    return data

def main():
    print(f"Starting stream generator, sending data to {URL}...")
    while True:
        try:
            data = generate_data()
            response = requests.post(URL, json=data)
            if response.status_code == 200:
                print(f"Sent: {data}")
            else:
                print(f"Failed to send data: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print("Waiting for Pathway pipeline to start...")
        
        time.sleep(3)

if __name__ == "__main__":
    main()
