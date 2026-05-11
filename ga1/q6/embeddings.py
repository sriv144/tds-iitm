import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load a tiny, fast model designed for semantic similarity
model = SentenceTransformer('all-MiniLM-L6-v2')

def embed(text: str) -> np.ndarray:
    # This actually converts text to a semantic vector!
    # "Hello" and "Hi" will now have similar vectors.
    embedding = model.encode(text)
    return embedding.reshape(1, -1)

def similarity(vec1, vec2):
    return cosine_similarity(vec1, vec2)[0][0]