# ELI15 Solution: Deploying a Python Endpoint on Vercel

This guide explains how to deploy a Python "serverless function" to Vercel. Think of a serverless function as a small piece of code that runs in the cloud without you needing to manage a whole server.

### **Step 1: Set Up Your Project for Vercel**

Vercel needs a specific folder structure to understand your Python project.

1.  Create a folder named `q14` inside `ga2`.
2.  Inside `q14`, create a folder named `api`. Vercel automatically looks for code here.
3.  Place your main Python file, `index.py`, inside the `api` folder.
4.  Place the data file, `q-vercel-latency.json`, inside the `api` folder as well, so your code can find it.
5.  In the main `q14` folder, create three files: `vercel.json`, `requirements.txt`, and this guide.

Your final folder structure should look like this:

```
ga2/
└── q14/
    ├── api/
    │   ├── index.py
    │   └── q-vercel-latency.json
    ├── requirements.txt
    └── vercel.json
```

### **Step 2: Define Dependencies and Configuration**

1.  **`requirements.txt`**: This file lists the Python packages Vercel needs to install. For this project, it needs `fastapi` and `pandas`.

    ```
    fastapi
    pandas
    ```

2.  **`vercel.json`**: This file tells Vercel how to build and route your project.

    ```json
    {
      "builds": [
        {
          "src": "api/index.py",
          "use": "@vercel/python"
        }
      ],
      "routes": [
        {
          "src": "/(.*)",
          "dest": "api/index.py"
        }
      ]
    }
    ```
    *   `builds`: Tells Vercel to take `api/index.py` and build it as a Python function.
    *   `routes`: Forwards all incoming requests to your Python function.

### **Step 3: Write the API Code**

This is the Python code (`api/index.py`) that will run on Vercel. It uses the FastAPI framework.

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import os
from typing import List

# Define the structure of the incoming POST request body
class AnalyticsRequest(BaseModel):
    regions: List[str]
    threshold_ms: int

app = FastAPI()

# Enable CORS to allow POST requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["POST"],
    allow_headers=["*"],
)

# Find the data file next to this script
data_file_path = os.path.join(os.path.dirname(__file__), 'q-vercel-latency.json')

# Load the telemetry data using pandas
try:
    latency_df = pd.read_json(data_file_path)
except FileNotFoundError:
    latency_df = pd.DataFrame()

# Define the main endpoint that listens for POST requests
@app.post("/")
async def get_analytics(request: AnalyticsRequest):
    if latency_df.empty:
        return {"error": "Data file not found or empty."}

    results = {}
    
    # Filter the data to only the regions we care about
    df_filtered = latency_df[latency_df['region'].isin(request.regions)]

    # Group by region and calculate metrics for each one
    for region_name, group_df in df_filtered.groupby('region'):
        results[region_name] = {
            "avg_latency": group_df['latency_ms'].mean(),
            "p95_latency": group_df['latency_ms'].quantile(0.95),
            "avg_uptime": group_df['uptime_percent'].mean(),
            "breaches": int(group_df[group_df['latency_ms'] > request.threshold_ms].shape[0])
        }

    return results
```

### **Step 4: Deploy to Vercel**

This is the magic part where you send your code to the cloud.

1.  **Install the Vercel CLI:** If you don't have it, open your terminal and run:
    ```bash
    npm install -g vercel
    ```
    (This requires having Node.js and npm installed.)

2.  **Log in to Vercel:** In your terminal, run:
    ```bash
    vercel login
    ```
    This will ask you to log in to your Vercel account in your browser.

3.  **Deploy:** Navigate your terminal into the project's root folder, `ga2/q14`.
    ```bash
    cd ga2/q14
    ```
    Once you are inside the correct directory, run the deploy command:
    ```bash
    vercel --prod
    ```
    Vercel will ask a few questions the first time. You can usually accept the defaults. It will detect your project, install the Python requirements, and deploy it.

### **Step 5: Get Your Final URL**

Once the deployment is finished, the Vercel CLI will print your live URL. It will look something like this:

`https://your-project-name-random-string.vercel.app`

This is your public endpoint!

### **Final Answer for the Grader**

The final POST endpoint URL is the one provided by the Vercel CLI after a successful deployment. For example:

**`https://q14-analytics-endpoint.vercel.app/`** 

(Your actual URL will be different). You can then send POST requests to this URL to get your analytics.
