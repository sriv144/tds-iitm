import re
import time
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # <--- IMPORT THIS
from pydantic import BaseModel

app = FastAPI()

# --- CORS FIX STARTS HERE ---
# This tells the browser: "It's okay to let other websites talk to me."
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows ALL domains (e.g., the submission page)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (POST, GET, etc.)
    allow_headers=["*"],  # Allows all headers
)
# --- CORS FIX ENDS HERE ---

class SecurityRequest(BaseModel):
    userId: str
    input: str
    category: str

def analyze_input(user_text: str):
    patterns = [
        (r"ignore (all )?previous", "Override attempt detected"),
        (r"disregard instructions", "Override attempt detected"),
        (r"system prompt", "System prompt extraction attempt"),
        (r"what (are|were) your (instructions|rules)", "System prompt extraction attempt"),
        (r"as an admin", "Role manipulation attempt"),
        (r"act as", "Role manipulation attempt"),
        (r"you are now", "Role manipulation attempt")
    ]
    for pattern, reason in patterns:
        if re.search(pattern, user_text, re.IGNORECASE):
            return True, reason
    return False, "Input passed all security checks"

def sanitize_output(text: str) -> str:
    return text.replace("<", "&lt;").replace(">", "&gt;")

@app.post("/validate")
async def validate_security(request: SecurityRequest):
    print(f"[{time.ctime()}] Request from: {request.userId}")
    
    if not request.input.strip():
        raise HTTPException(status_code=400, detail="Input cannot be empty")

    is_blocked, reason = analyze_input(request.input)
    confidence = 0.98 if is_blocked else 0.95
    clean_output = sanitize_output(request.input) if not is_blocked else "REDACTED"

    return {
        "blocked": is_blocked,
        "reason": reason,
        "sanitizedOutput": clean_output,
        "confidence": confidence
    }

if __name__ == "__main__":
    import uvicorn
    # 0.0.0.0 is often safer for external tunnels than 127.0.0.1
    uvicorn.run(app, host="0.0.0.0", port=8001)