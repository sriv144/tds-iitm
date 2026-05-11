---
title: Sentiment Analysis API
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---

# Sentiment Analysis API

FastAPI app for Hugging Face Spaces.

## Endpoints

- `GET /health`
- `POST /predict`

Example:

```bash
curl -X POST "$SPACE_URL/predict" \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"I love this course.\"}"
```

Response:

```json
{"label":"POSITIVE","score":0.9998}
```
