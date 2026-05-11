# Question 12 - GCP Cloud Run: Deploy an ML Classifier

## Final answer to submit

Submit this deployed Cloud Run URL:

```text
https://iris-classifier-671844435143.us-central1.run.app
```

Verified `/health` response:

```json
{"status":"ok","model":"iris-classifier"}
```

Verified `/info` response:

```json
{"model_type":"DecisionTreeClassifier","random_state":42,"dataset":"iris","classes":["setosa","versicolor","virginica"]}
```

Verified seeded `/predict` response for `sl=5.2&sw=2.8&pl=6.3&pw=2.2`:

```json
{"prediction":2,"class_name":"virginica","confidence":1.0}
```

## What this question is asking

This assignment asks us to deploy a machine learning API on Cloud Run.

The API trains a Decision Tree on the built-in iris dataset and exposes:

```text
GET /health
GET /info
GET /predict?sl=X&sw=X&pl=X&pw=X
```

For the seeded sample:

```text
sl = 5.2
sw = 2.8
pl = 6.3
pw = 2.2
```

the expected class is:

```text
virginica
```

## Ask AI answers

### How do I push a Docker image for Cloud Run?

The usual way is to build a container image, push it to Google Artifact Registry, and deploy it to Cloud Run.

For this solution, I used Cloud Run source deploy:

```bash
gcloud run deploy iris-classifier --source .
```

That lets Google Cloud Build build the Dockerfile and deploy it.

### What memory should I use for ML inference?

This iris model is tiny, so `512Mi` is plenty.

Larger models need more memory because the model must be loaded into RAM before it can answer requests.

### How do I handle model loading and cold starts?

The app trains the model once when the Python module starts:

```python
iris = load_iris()
model = DecisionTreeClassifier(random_state=42)
model.fit(iris.data, iris.target)
```

That means each container loads the model during startup, then reuses it for later requests.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q12
```

Important files:

```text
app.py
requirements.txt
Dockerfile
deploy_cloud_run.ps1
solution.md
```

## ELI15 step-by-step solution

### Step 1: Create the API

The FastAPI app has 3 endpoints.

`/health` proves the app is alive.

`/info` explains the model.

`/predict` accepts four flower measurements and returns the predicted class.

### Step 2: Train the model

The iris dataset has 3 classes:

```text
setosa
versicolor
virginica
```

The code trains:

```text
DecisionTreeClassifier(random_state=42)
```

Using `random_state=42` makes the model deterministic.

### Step 3: Containerize the app

The Dockerfile starts from Python 3.11, installs dependencies, copies `app.py`, and starts Uvicorn on port `8080`.

Cloud Run needs the app to listen on:

```text
0.0.0.0:8080
```

### Step 4: Deploy to Cloud Run

I deployed with:

```powershell
.\deploy_cloud_run.ps1
```

The important deploy flags are:

```text
--allow-unauthenticated
--port 8080
--memory 512Mi
```

`--allow-unauthenticated` is required because the grader must access the URL publicly.

### Step 5: Verify the deployed API

I tested:

```bash
curl https://iris-classifier-671844435143.us-central1.run.app/health
curl https://iris-classifier-671844435143.us-central1.run.app/info
curl "https://iris-classifier-671844435143.us-central1.run.app/predict?sl=5.2&sw=2.8&pl=6.3&pw=2.2"
```

The prediction was:

```text
virginica
```

So the deployed URL is ready to submit.
