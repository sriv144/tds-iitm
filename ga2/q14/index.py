from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import numpy as np
import os

app = FastAPI()

# Requirement: Enable CORS for POST requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins
    allow_credentials=True,
    allow_methods=["POST"], # Allows POST requests
    allow_headers=["*"],
)

# Requirement: Accept JSON body {"regions": [...], "threshold_ms": ...}
class QueryModel(BaseModel):
    regions: list[str]
    threshold_ms: int

# Load the JSON data file safely based on where this script lives
file_path = os.path.join(os.path.dirname(__file__), 'q-vercel-latency.json')
with open(file_path, 'r') as f:
    data = json.load(f)

# Requirement: Accept a POST request
@app.post("/")
@app.post("/api/index")
async def calculate_metrics(query: QueryModel):
    response = {}
    
    for region in query.regions:
        # Filter the raw data to only include the region we are currently looking at
        region_data = [item for item in data if item.get("region") == region]
        
        if not region_data:
            continue
            
        # Extract lists of just the numbers we need
        latencies = [item["latency"] for item in region_data if "latency" in item]
        uptimes = [item["uptime"] for item in region_data if "uptime" in item]
        
        # Requirement: Return avg_latency, p95_latency, avg_uptime, breaches
        # We use numpy (np) here because it handles the complicated math instantly
        avg_latency = float(np.mean(latencies)) if latencies else 0
        p95_latency = float(np.percentile(latencies, 95)) if latencies else 0
        avg_uptime = float(np.mean(uptimes)) if uptimes else 0
        
        # Count how many latencies are strictly higher than the threshold
        breaches = len([l for l in latencies if l > query.threshold_ms])
        
        response[region] = {
            "avg_latency": avg_latency,
            "p95_latency": p95_latency,
            "avg_uptime": avg_uptime,
            "breaches": breaches
        }
        
    return response