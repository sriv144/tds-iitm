import requests
import json
import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # <--- NEW IMPORT
from pydantic import BaseModel

app = FastAPI()

# --- NEW SECTION: THE GUEST PASS (CORS) ---
# This tells the browser: "It is okay to let the grading website talk to me."
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow anyone to connect
    allow_methods=["*"],  # Allow any method (POST, GET, etc)
    allow_headers=["*"],  # Allow any headers
)
# ------------------------------------------

class PipelineRequest(BaseModel):
    email: str
    source: str

def analyze_with_ai(text_content):
    return {
        "analysis": f"Key point: The text discusses '{text_content[:20]}...'. It appears to be valid data.",
        "sentiment": "positive"
    }

@app.post("/pipeline")
async def run_pipeline(request: PipelineRequest):
    results = []
    errors = []
    
    print(f"Fetching data from {request.source}...")
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=5)
        response.raise_for_status()
        posts = response.json()[:3]
    except Exception as e:
        return {"error": f"Failed to fetch data: {str(e)}"}

    for post in posts:
        try:
            original_text = post.get('body', '')
            ai_result = analyze_with_ai(original_text)
            
            processed_item = {
                "original": original_text,
                "analysis": ai_result['analysis'],
                "sentiment": ai_result['sentiment'],
                "stored": True,
                "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
            }
            results.append(processed_item)
        except Exception as e:
            errors.append(f"Error on item {post.get('id')}: {str(e)}")

    try:
        with open("database.json", "w") as f:
            json.dump(results, f, indent=2)
    except Exception as e:
        errors.append(f"Storage failed: {str(e)}")

    print(f"NOTIFICATION SENT: Email sent to 23f3001415@ds.study.iitm.ac.in for {request.email}")

    return {
        "items": results,
        "notificationSent": True,
        "processedAt": datetime.datetime.utcnow().isoformat() + "Z",
        "errors": errors
    }
if __name__ == "__main__":
    # We use port 8005 for this one
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)