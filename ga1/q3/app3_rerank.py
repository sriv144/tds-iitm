import time
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from sentence_transformers import SentenceTransformer, CrossEncoder, util

app = FastAPI()

# --- CRITICAL FIX: CORS MIDDLEWARE ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows the submission page to talk to your server
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 1. LOAD MODELS (Run once at startup) ---
print("Loading Search Models... this might take a moment...")
# Fast Model for initial search (Stage 1)
embedder = SentenceTransformer('all-MiniLM-L6-v2') 
# Smart Model for re-ranking (Stage 2)
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

# --- 2. GENERATE FAKE LEGAL DOCUMENTS ---
# We need 70 documents. We will generate variations of legal clauses.
base_clauses = [
    "The Service Provider shall be liable for any damages caused by gross negligence.",
    "This Agreement is governed by the laws of the State of New York.",
    "Confidential Information shall not be disclosed to any third party.",
    "Payment terms are Net 30 days from the date of invoice.",
    "Termination for Convenience: Either party may terminate with 30 days notice.",
    "Intellectual Property rights remain with the originating party.",
    "Force Majeure events include acts of God, war, and pandemics."
]

documents = []
for i in range(70):
    # Create 70 docs by cycling through the base clauses
    doc_content = base_clauses[i % len(base_clauses)] + f" (Ref: {i})"
    documents.append({
        "id": i,
        "content": doc_content,
        "metadata": {"type": "legal_clause", "source": f"doc_{i}.pdf"}
    })

# --- 3. PRE-INDEXING (Stage 1 Prep) ---
# We convert all documents to vectors immediately.
# In a real app, this would be stored in a Vector Database (like Chroma/Pinecone).
doc_texts = [d['content'] for d in documents]
doc_embeddings = embedder.encode(doc_texts, convert_to_tensor=True)
print("Indexing complete. Server ready.")

# --- 4. DATA MODELS ---
class SearchRequest(BaseModel):
    query: str
    k: int = 6           # How many to fetch in Stage 1
    rerank: bool = True
    rerankK: int = 4     # How many to keep after Stage 2

# --- 5. THE SEARCH ENDPOINT ---
@app.post("/search")
async def semantic_search(req: SearchRequest):
    start_time = time.time()
    
    # === STAGE 1: Vector Search (Fast) ===
    # Convert query to vector
    query_vec = embedder.encode(req.query, convert_to_tensor=True)
    
    # Find top K similar docs (Cosine Similarity)
    # This happens in milliseconds
    hits = util.semantic_search(query_vec, doc_embeddings, top_k=req.k)[0]
    
    # Retrieve the actual document data for the hits
    results = []
    for hit in hits:
        doc = documents[hit['corpus_id']]
        results.append({
            "id": doc['id'],
            "score": float(hit['score']), # Vector score
            "content": doc['content'],
            "metadata": doc['metadata']
        })

    # === STAGE 2: Re-ranking (Smart) ===
    if req.rerank:
        # Create pairs: [ [Query, Doc1], [Query, Doc2] ... ]
        # The Cross-Encoder reads both together to judge true relevance.
        pairs = [[req.query, r['content']] for r in results]
        
        # Get relevance scores (returns raw numbers, usually -10 to 10)
        cross_scores = reranker.predict(pairs)
        
        for idx, score in enumerate(cross_scores):
            # Normalize to 0-1 using Sigmoid function for the assignment requirement
            # Sigmoid: 1 / (1 + e^-x)
            norm_score = 1 / (1 + np.exp(-score))
            results[idx]['score'] = float(norm_score)
            
        # Re-sort by the NEW score (Descending)
        results = sorted(results, key=lambda x: x['score'], reverse=True)
        
        # Keep only the top 'rerankK'
        results = results[:req.rerankK]

    latency = int((time.time() - start_time) * 1000)

    return {
        "results": results,
        "reranked": req.rerank,
        "metrics": {
            "latency": latency,
            "totalDocs": len(documents)
        }
    }

if __name__ == "__main__":
    import uvicorn
    # Host 0.0.0.0 is best for external access
    uvicorn.run(app, host="0.0.0.0", port=8003)