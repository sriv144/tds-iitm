from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from sentence_transformers import SentenceTransformer, util

app = FastAPI()

# 1. CORS Setup (Crucial for the grader to reach you)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. LOAD THE STRONGER MODEL
# We are switching from 'all-MiniLM-L6-v2' to 'all-mpnet-base-v2'
# This model is larger and smarter, reducing ranking errors.
print("Loading smarter model (mpnet)... this may take a moment...")
model = SentenceTransformer('all-mpnet-base-v2')

# 3. DATA MODELS
class SimilarityRequest(BaseModel):
    docs: List[str]
    query: str

# 4. THE ENDPOINT
@app.post("/similarity")
async def compute_similarity(request: SimilarityRequest):
    # Encode Query
    query_embedding = model.encode(request.query, convert_to_tensor=True)
    
    # Encode Documents
    doc_embeddings = model.encode(request.docs, convert_to_tensor=True)
    
    # Calculate Similarity Scores
    scores = util.cos_sim(query_embedding, doc_embeddings)[0]

    # Create results list
    results = []
    for i, score in enumerate(scores):
        results.append({
            "score": float(score),
            "text": request.docs[i]
        })
    
    # Sort by score descending (Highest match first)
    results.sort(key=lambda x: x["score"], reverse=True)
    
    # Extract just the top 3 text content strings
    top_3_matches = [item["text"] for item in results[:3]]
    
    return {
        "matches": top_3_matches
    }

if __name__ == "__main__":
    import uvicorn
    # Use 0.0.0.0 to ensure ngrok can forward correctly
    uvicorn.run(app, host="0.0.0.0", port=8004)
