import asyncio
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# 1. CORS (So the browser can talk to us)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. The Input Model
class StreamRequest(BaseModel):
    prompt: str
    stream: bool = True

# 3. The "Fake LLM" Generator
# This function yields data piece by piece instead of returning it all at once
async def fake_llm_generator():
    # The essay to stream (ensuring >880 chars)
    essay = (
        "Education reform is a critical imperative for the modern era. "
        "The traditional industrial-age model of schooling, focused on rote memorization and compliance, "
        "is increasingly obsolete in a world driven by innovation and rapid technological change. "
        "To prepare students for the future, we must shift towards personalized learning ecosystems "
        "that value critical thinking over standardized test scores. "
        "Research indicates that students in project-based learning environments outperform their peers "
        "in problem-solving skills by significant margins. "
        "Furthermore, integrating digital literacy is not just about adding tablets to classrooms, "
        "but about teaching students to navigate information ethically. "
        "We must also elevate the teaching profession, providing educators with the autonomy and "
        "resources to act as mentors rather than lecturers. "
        "By fostering creativity, collaboration, and emotional intelligence, we can create an "
        "education system that empowers every child to thrive in the 21st century. "
        "This transformation requires commitment from policymakers, educators, and communities alike."
    )

    # Split text into chunks of 3 words to simulate "thinking"
    words = essay.split(" ")
    chunk_size = 3
    
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size]) + " "
        
        # Create the specific OpenAI-style JSON format
        response_data = {
            "choices": [
                {
                    "delta": {"content": chunk}
                }
            ]
        }
        
        # Format as Server-Sent Event (SSE)
        # It must look like: "data: {...json...}\n\n"
        yield f"data: {json.dumps(response_data)}\n\n"
        
        # Wait a tiny bit to simulate generation speed (approx 30-50ms)
        await asyncio.sleep(0.05)

    # Send the "Done" signal
    yield "data: [DONE]\n\n"

# 4. The Endpoint
@app.post("/chat/completions")  # Standard OpenAI path, but any path works
async def stream_response(request: StreamRequest):
    return StreamingResponse(
        fake_llm_generator(), 
        media_type="text/event-stream"
    )

# Run the server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)