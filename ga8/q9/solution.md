# Question 9 - GCP Cloud Run: Deploy a Compute Service

## Final answer to submit

Submit this deployed Cloud Run URL:

```text
https://compute-service-671844435143.us-central1.run.app
```

Verified `/health` response:

```json
{"status":"ok"}
```

Verified `/compute` response for body `{"a":14,"b":2}`:

```json
{"sum":16,"product":28,"verify":"cee7894898"}
```

## What this question is asking

This assignment asks us to deploy a small containerized API.

The API must have:

```text
GET /health
POST /compute
```

For your unique values:

```text
A = 14
B = 2
```

the API should calculate:

```text
sum = 14 + 2 = 16
product = 14 * 2 = 28
```

Then it should compute this verification hash:

```text
sha256("sum:16:product:28") first 10 characters
```

The result is:

```text
cee7894898
```

## Ask AI answers

### What is GCP Cloud Run?

Cloud Run is Google Cloud's serverless container platform.

Traditional VM deployment means you create and manage a server yourself. You think about the operating system, patches, scaling, and keeping it running.

Cloud Run is different. You give Google a container image, and Cloud Run runs it for you. It can scale down when idle and scale up when requests arrive.

In simple words:

```text
VM = you manage the server
Cloud Run = you provide the container, Google manages the running platform
```

### How do I deploy a containerized app to Cloud Run?

The usual flow is:

1. Write the app.
2. Write a Dockerfile.
3. Build the Docker image.
4. Push the image to Google Container Registry or Artifact Registry.
5. Run `gcloud run deploy`.

The key command is:

```bash
gcloud run deploy compute-service \
  --image IMAGE_URL \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8080
```

`--allow-unauthenticated` matters because the grader must be able to call your URL without logging in.

### What are Cloud Run free tier limits?

Cloud Run has an always-free allowance, but the exact quotas can change over time and can depend on region and CPU allocation.

For this assignment, usage is tiny:

```text
one small container
a few HTTP requests
no database
no GPU
```

To stay within free-tier style usage:

```text
use a small container
keep min instances at 0
do not send high traffic
delete the service after grading if you do not need it
```

### Can I deploy the same API on AWS or Azure?

Yes. The grader says AWS and Azure URLs are also accepted if the same endpoints work.

Examples:

```text
AWS App Runner
AWS Elastic Beanstalk
Azure Container Apps
Azure App Service for Containers
```

The submitted URL must be the public base URL of the service, and these must work:

```text
GET /health
POST /compute
```

For this workspace, AWS CLI exists but has an invalid token, and Azure CLI is not installed, so neither fallback was deployable yet.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q9
```

Important files:

```text
main.py
requirements.txt
Dockerfile
deploy_cloud_run.ps1
solution.md
```

## main.py

```python
import hashlib

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Cloud Run Compute Service")


class ComputeRequest(BaseModel):
    a: int
    b: int


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/compute")
async def compute(req: ComputeRequest):
    s = req.a + req.b
    p = req.a * req.b
    v = hashlib.sha256(f"sum:{s}:product:{p}".encode()).hexdigest()[:10]
    return {"sum": s, "product": p, "verify": v}
```

## requirements.txt

```text
fastapi
uvicorn[standard]
```

## Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

Cloud Run expects the container to listen on the configured port. Here, the app listens on:

```text
8080
```

## ELI15 step-by-step solution

### Step 1: Create the API

The API has a health endpoint:

```python
@app.get("/health")
async def health():
    return {"status": "ok"}
```

This is used to check whether the service is alive.

### Step 2: Create the compute endpoint

The request body looks like:

```json
{"a":14,"b":2}
```

FastAPI reads it using:

```python
class ComputeRequest(BaseModel):
    a: int
    b: int
```

### Step 3: Calculate sum and product

For:

```text
a = 14
b = 2
```

the code calculates:

```python
s = req.a + req.b
p = req.a * req.b
```

So:

```text
sum = 16
product = 28
```

### Step 4: Calculate the verify hash

The hash input is:

```text
sum:16:product:28
```

The code is:

```python
v = hashlib.sha256(f"sum:{s}:product:{p}".encode()).hexdigest()[:10]
```

The first 10 characters are:

```text
cee7894898
```

### Step 5: Run locally

From the `ga8/q9` folder:

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8080
```

Test health:

```powershell
Invoke-RestMethod "http://127.0.0.1:8080/health"
```

Result:

```json
{"status":"ok"}
```

Test compute:

```powershell
Invoke-RestMethod "http://127.0.0.1:8080/compute" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"a":14,"b":2}'
```

Result:

```json
{"sum":16,"product":28,"verify":"cee7894898"}
```

### Step 6: Build and test Docker locally

Build:

```powershell
docker build -t compute-service-ga8-q9 .
```

Run:

```powershell
docker run --rm -p 8080:8080 compute-service-ga8-q9
```

Test:

```powershell
Invoke-RestMethod "http://127.0.0.1:8080/compute" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"a":14,"b":2}'
```

Docker result:

```json
{"sum":16,"product":28,"verify":"cee7894898"}
```

### Step 7: Install and log in to Google Cloud CLI

Install Google Cloud CLI from:

```text
https://cloud.google.com/sdk/docs/install
```

Then run:

```powershell
gcloud init
gcloud auth login
```

Select or create a Google Cloud project with billing enabled.

### Step 8: Deploy to Cloud Run

Use the helper script:

```powershell
.\deploy_cloud_run.ps1 -ProjectId "YOUR_GCP_PROJECT_ID"
```

The script does:

```powershell
gcloud config set project YOUR_GCP_PROJECT_ID
gcloud services enable run.googleapis.com containerregistry.googleapis.com cloudbuild.googleapis.com
docker build -t gcr.io/YOUR_GCP_PROJECT_ID/compute-service:v1 .
docker push gcr.io/YOUR_GCP_PROJECT_ID/compute-service:v1
gcloud run deploy compute-service --image gcr.io/YOUR_GCP_PROJECT_ID/compute-service:v1 --platform managed --region us-central1 --allow-unauthenticated --port 8080
```

At the end, Cloud Run prints a service URL like:

```text
https://compute-service-671844435143.us-central1.run.app
```

### Step 9: Verify the deployed URL

Replace `YOUR_CLOUD_RUN_URL` with the URL printed by Cloud Run:

```powershell
Invoke-RestMethod "YOUR_CLOUD_RUN_URL/health"
```

Expected:

```json
{"status":"ok"}
```

Then:

```powershell
Invoke-RestMethod "YOUR_CLOUD_RUN_URL/compute" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"a":14,"b":2}'
```

Expected:

```json
{"sum":16,"product":28,"verify":"cee7894898"}
```

### Step 10: Submit

Submit only the public deployment base URL:

```text
https://compute-service-671844435143.us-central1.run.app
```

Do not submit `/health` or `/compute`. The grader will add those paths itself.

## Current status

Completed:

```text
FastAPI app created
Dockerfile created
Local /health verified
Local /compute verified
Docker image built
Docker /health verified
Docker /compute verified
Deployment helper script created
Cloud Run service deployed
Public /health endpoint verified
Public /compute endpoint verified
```

## Common mistakes to avoid

Do not deploy a service that requires authentication. Use `--allow-unauthenticated`.

Do not listen on the wrong port. This app uses port `8080`.

Do not submit localhost.

Do not submit the Docker image name. Submit the public service URL.

Do not forget to test both `/health` and `/compute`.

Do not change `A=14` and `B=2` when testing.

## Verification

Local verification:

```json
{"status":"ok"}
{"sum":16,"product":28,"verify":"cee7894898"}
```

Docker verification:

```json
{"status":"ok"}
{"sum":16,"product":28,"verify":"cee7894898"}
```

Cloud Run verification:

```json
{"status":"ok"}
{"sum":16,"product":28,"verify":"cee7894898"}
```

Sources checked:

```text
https://cloud.google.com/run/docs/deploying
https://cloud.google.com/sdk/gcloud/reference/run/deploy
https://cloud.google.com/run/pricing
https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run
```
