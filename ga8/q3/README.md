# FastAPI Iris Classifier

This app trains a `DecisionTreeClassifier` on scikit-learn's iris dataset and exposes:

- `GET /health`
- `GET /predict?sl=X&sw=X&pl=X&pw=X`

Run locally:

```powershell
python -m pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

Unique assignment sample:

```text
/predict?sl=6.6&sw=4.3&pl=1.9&pw=1.9
```
