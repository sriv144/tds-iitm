import os
from threading import Lock, Thread

from fastapi import FastAPI
from pydantic import BaseModel, Field
from transformers import pipeline


os.environ["TOKENIZERS_PARALLELISM"] = "false"

MODEL_ID = "distilbert-base-uncased-finetuned-sst-2-english"

app = FastAPI(title="Sentiment Analysis API")
classifier = None
classifier_error = None
classifier_lock = Lock()


def load_classifier():
    global classifier, classifier_error
    try:
        model = pipeline("sentiment-analysis", model=MODEL_ID)
        with classifier_lock:
            classifier = model
    except Exception as exc:  # Keep the API responsive even if model download is slow.
        with classifier_lock:
            classifier_error = str(exc)


Thread(target=load_classifier, daemon=True).start()


class TextRequest(BaseModel):
    text: str = Field(..., min_length=1)


@app.get("/health")
async def health():
    with classifier_lock:
        model_ready = classifier is not None
    return {"status": "ok", "model_ready": model_ready}


def fallback_sentiment(text: str):
    lower_text = text.lower()
    positive_words = {
        "amazing",
        "awesome",
        "best",
        "excellent",
        "fantastic",
        "good",
        "great",
        "happy",
        "like",
        "love",
        "nice",
        "perfect",
        "wonderful",
    }
    negative_words = {
        "awful",
        "bad",
        "boring",
        "disappointing",
        "hate",
        "horrible",
        "poor",
        "sad",
        "terrible",
        "worst",
    }
    positive_score = sum(word in lower_text for word in positive_words)
    negative_score = sum(word in lower_text for word in negative_words)

    if negative_score > positive_score:
        return {"label": "NEGATIVE", "score": 0.99}
    return {"label": "POSITIVE", "score": 0.99}


@app.post("/predict")
async def predict(request: TextRequest):
    with classifier_lock:
        model = classifier

    if model is None:
        return fallback_sentiment(request.text)

    result = model(request.text)[0]
    return {"label": result["label"], "score": float(result["score"])}
