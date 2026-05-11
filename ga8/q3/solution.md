# Question 3 - Deploy a FastAPI Iris Classifier

## Final answer to submit

Submit this deployed FastAPI app URL:

```text
https://q3-khaki.vercel.app
```

Verified endpoints:

```text
https://q3-khaki.vercel.app/health
```

returns:

```json
{"status":"ok"}
```

And:

```text
https://q3-khaki.vercel.app/predict?sl=6.6&sw=4.3&pl=1.9&pw=1.9
```

returns:

```json
{"prediction":0,"class_name":"setosa"}
```

## What this question is asking

This assignment asks us to build a small API.

An API is like a waiter in a restaurant. We ask it a question using a URL, and it brings back an answer as JSON.

Here, the API receives four iris flower measurements:

```text
sl = sepal length
sw = sepal width
pl = petal length
pw = petal width
```

Then it uses a Decision Tree model trained on the famous iris dataset to predict which iris class the flower belongs to.

For the assigned sample:

```text
sl=6.6, sw=4.3, pl=1.9, pw=1.9
```

the model predicts:

```text
setosa
```

## Ask AI answers

### How do I deploy a FastAPI application?

To deploy a FastAPI app, you need:

1. A Python file, usually `app.py`, containing `app = FastAPI()`.
2. A `requirements.txt` file listing packages like `fastapi`, `uvicorn`, `scikit-learn`, and `numpy`.
3. A hosting platform that can run Python web apps.

Good free or student-friendly platforms for ML APIs are:

```text
Hugging Face Spaces
Render
Vercel
```

For this assignment, I used Vercel because it gives a valid `*.vercel.app` URL accepted by the grader.

### What is the difference between uvicorn and gunicorn?

`uvicorn` is an ASGI server. It directly runs FastAPI apps.

For local development, this is enough:

```powershell
uvicorn app:app --host 0.0.0.0 --port 8000
```

`gunicorn` is a production process manager. It can run multiple worker processes and restart them if needed. For FastAPI, it is commonly used together with Uvicorn workers on traditional Linux servers.

Simple rule:

```text
Local testing or small app: uvicorn
Production VM/server: gunicorn + uvicorn workers
Serverless hosting like Vercel: platform handles the server
```

### How do I handle errors and validation in FastAPI endpoints?

FastAPI automatically validates query parameters based on type hints.

For example:

```python
async def predict(sl: float, sw: float, pl: float, pw: float):
```

means all four values must be valid numbers.

If a parameter is missing or not a number, FastAPI returns:

```text
422 Unprocessable Entity
```

Common HTTP status codes:

```text
200 = success
400 = bad request
404 = route not found
422 = validation error
500 = server error
```

For this assignment, FastAPI's built-in validation is enough.

## Files created

The app files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q3
```

Important files:

```text
app.py
requirements.txt
.python-version
api/index.py
vercel.json
```

## app.py

```python
from fastapi import FastAPI, Query
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import numpy as np


app = FastAPI(title="Iris Decision Tree Classifier")

iris = load_iris()
model = DecisionTreeClassifier(random_state=42)
model.fit(iris.data, iris.target)
class_names = ["setosa", "versicolor", "virginica"]


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/predict")
async def predict(
    sl: float = Query(..., description="Sepal length"),
    sw: float = Query(..., description="Sepal width"),
    pl: float = Query(..., description="Petal length"),
    pw: float = Query(..., description="Petal width"),
):
    features = np.array([[sl, sw, pl, pw]])
    pred = int(model.predict(features)[0])
    return {"prediction": pred, "class_name": class_names[pred]}
```

## requirements.txt

```text
fastapi
uvicorn
scikit-learn
numpy
```

## Extra Vercel files

Vercel can run FastAPI as a Python serverless function. I added this small wrapper:

```python
# api/index.py
from app import app
```

And this rewrite file:

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/api/index.py"
    }
  ]
}
```

This makes the public URLs stay exactly like the assignment wants:

```text
/health
/predict?sl=X&sw=X&pl=X&pw=X
```

instead of forcing users to call `/api/...`.

## ELI15 step-by-step solution

### Step 1: Load the iris dataset

The iris dataset is a small built-in dataset from scikit-learn.

It contains flower measurements and their correct classes:

```text
0 = setosa
1 = versicolor
2 = virginica
```

In code:

```python
iris = load_iris()
```

### Step 2: Train the Decision Tree

A Decision Tree is like a flowchart of yes/no questions.

For example, it may learn rules like:

```text
if petal length is small, predict setosa
otherwise check another measurement
```

Training code:

```python
model = DecisionTreeClassifier(random_state=42)
model.fit(iris.data, iris.target)
```

### Step 3: Create the health endpoint

The health endpoint is a quick way to check whether the app is alive.

```python
@app.get("/health")
async def health():
    return {"status": "ok"}
```

When opened, it returns:

```json
{"status":"ok"}
```

### Step 4: Create the predict endpoint

The predict endpoint accepts four query parameters:

```text
/predict?sl=6.6&sw=4.3&pl=1.9&pw=1.9
```

The code turns those values into a NumPy array:

```python
features = np.array([[sl, sw, pl, pw]])
```

Then it asks the model for a prediction:

```python
pred = int(model.predict(features)[0])
```

Finally, it returns the prediction as JSON:

```python
return {"prediction": pred, "class_name": class_names[pred]}
```

### Step 5: Run locally

From the `ga8/q3` folder:

```powershell
python -m pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

Then test:

```text
http://127.0.0.1:8000/health
http://127.0.0.1:8000/predict?sl=6.6&sw=4.3&pl=1.9&pw=1.9
```

Local verification result:

```json
{"prediction":0,"class_name":"setosa"}
```

### Step 6: Deploy to Vercel

From the `ga8/q3` folder:

```powershell
vercel deploy --prod -y
```

Vercel deployed the app to:

```text
https://q3-khaki.vercel.app
```

### Step 7: Verify the deployed API

Health check:

```powershell
Invoke-RestMethod "https://q3-khaki.vercel.app/health"
```

Prediction check:

```powershell
Invoke-RestMethod "https://q3-khaki.vercel.app/predict?sl=6.6&sw=4.3&pl=1.9&pw=1.9"
```

The deployed API returned:

```json
{"prediction":0,"class_name":"setosa"}
```

### Step 8: Submit

Submit only the deployed app URL:

```text
https://q3-khaki.vercel.app
```

## Common mistakes to avoid

Do not submit a localhost URL.

Do not submit the `/predict` URL unless the portal specifically asks for the full endpoint. The prompt asks for the deployed app URL.

Do not use path parameters like `/predict/6.6/4.3/1.9/1.9`. The assignment wants query parameters.

Do not return plain text. Return JSON with `prediction` and `class_name`.

Do not forget `scikit-learn` in `requirements.txt`.

## Verification

Public deployed URL:

```text
https://q3-khaki.vercel.app
```

Health endpoint:

```json
{"status":"ok"}
```

Unique sample endpoint:

```json
{"prediction":0,"class_name":"setosa"}
```

Sources checked:

```text
https://vercel.com/docs/frameworks/backend/fastapi
https://vercel.com/docs/functions/runtimes/python
https://vercel.com/docs/rewrites
```
