# Question 10 - GCP Cloud Functions: HTTP Triggered Text Processor

## Final answer to submit

Submit this deployed Cloud Functions URL:

```text
https://us-central1-gen-lang-client-0149343151.cloudfunctions.net/text-processor
```

Verified response for body `{"text":"registry-container-mlops-endpoint-pipeline"}`:

```json
{"char_count":38,"sha256":"89e40a2b265679c1","uppercase":"REGISTRY-CONTAINER-MLOPS-ENDPOINT-PIPELINE","verify":"13d3e3c93740","word_count":5}
```

## What this question is asking

This assignment asks us to deploy a small HTTP Cloud Function.

The function receives JSON:

```json
{"text":"registry-container-mlops-endpoint-pipeline"}
```

Then it returns:

```text
uppercase version
character count without hyphens/spaces
word count by splitting hyphens into words
short SHA-256 hash of the original text
verification hash
```

## Ask AI answers

### What are Google Cloud Functions?

Google Cloud Functions are serverless functions.

That means you write one function, deploy it, and Google runs it when an event happens.

For this assignment, the event is:

```text
an HTTP request
```

Use Cloud Functions when you have one small focused function. Use Cloud Run when you want to deploy a full containerized web service with more control over the runtime.

### How do I deploy an HTTP Cloud Function in Python?

The basic steps are:

1. Write `main.py`.
2. Add `requirements.txt`.
3. Use the `functions_framework.http` decorator.
4. Deploy with `gcloud functions deploy`.

The deployment command is:

```bash
gcloud functions deploy text-processor \
  --runtime python312 \
  --entry-point process_text \
  --trigger-http \
  --allow-unauthenticated \
  --region us-central1 \
  --source .
```

The flag `--allow-unauthenticated` is important because the grader must be able to POST to the function without logging in.

### Cloud Functions 1st gen vs 2nd gen

Cloud Functions 1st generation is the older Cloud Functions runtime.

Cloud Functions 2nd generation is built on Cloud Run and Eventarc. It has more modern infrastructure, better scaling controls, and generally more flexibility.

Simple rule:

```text
1st gen = older/simple Cloud Functions platform
2nd gen = newer platform backed by Cloud Run
```

The helper script uses `--gen2`, but the function behavior and public URL validation are the same for this assignment.

### Can I deploy the same function on AWS or Azure?

Yes. The grader accepts AWS or Azure URLs if the same HTTP behavior is implemented.

Possible equivalents:

```text
AWS Lambda + Function URL
AWS Lambda + API Gateway
Azure Functions HTTP trigger
```

The submitted URL must accept:

```text
POST JSON body with {"text":"..."}
```

and return the same fields:

```text
uppercase, char_count, word_count, sha256, verify
```

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q10
```

Important files:

```text
main.py
requirements.txt
deploy_cloud_function.ps1
solution.md
```

## main.py

```python
import hashlib

import functions_framework


@functions_framework.http
def process_text(request):
    """HTTP Cloud Function that analyzes text."""
    request_json = request.get_json(silent=True)
    if not request_json or "text" not in request_json:
        return {'error': 'Missing "text" field in JSON body'}, 400

    text = str(request_json["text"])
    uppercase = text.upper()
    char_count = len(text.replace("-", "").replace(" ", ""))
    word_count = len(text.replace("-", " ").split())
    sha = hashlib.sha256(text.encode()).hexdigest()[:16]
    verify = hashlib.sha256(
        f"upper:{uppercase}:chars:{char_count}:words:{word_count}".encode()
    ).hexdigest()[:12]

    return {
        "uppercase": uppercase,
        "char_count": char_count,
        "word_count": word_count,
        "sha256": sha,
        "verify": verify,
    }
```

## requirements.txt

```text
functions-framework==3.*
```

## ELI15 step-by-step solution

### Step 1: Understand the seeded text

The seeded text is:

```text
registry-container-mlops-endpoint-pipeline
```

It contains 5 hyphen-separated words:

```text
registry
container
mlops
endpoint
pipeline
```

So:

```text
word_count = 5
```

### Step 2: Convert to uppercase

The uppercase version is:

```text
REGISTRY-CONTAINER-MLOPS-ENDPOINT-PIPELINE
```

This is calculated with:

```python
uppercase = text.upper()
```

### Step 3: Count characters

The assignment says to ignore hyphens and spaces for character count.

So:

```python
char_count = len(text.replace("-", "").replace(" ", ""))
```

For this text:

```text
char_count = 38
```

### Step 4: Count words

Hyphens are treated like spaces:

```python
word_count = len(text.replace("-", " ").split())
```

For this text:

```text
word_count = 5
```

### Step 5: Compute the short SHA-256

The code hashes the original text:

```python
sha = hashlib.sha256(text.encode()).hexdigest()[:16]
```

For the seeded text:

```text
sha256 = 89e40a2b265679c1
```

### Step 6: Compute the verify hash

The verify hash input is:

```text
upper:REGISTRY-CONTAINER-MLOPS-ENDPOINT-PIPELINE:chars:38:words:5
```

The code is:

```python
verify = hashlib.sha256(
    f"upper:{uppercase}:chars:{char_count}:words:{word_count}".encode()
).hexdigest()[:12]
```

The result is:

```text
13d3e3c93740
```

### Step 7: Test locally

Install the local Functions Framework:

```powershell
python -m pip install "functions-framework==3.*"
```

Run the function locally:

```powershell
python -m functions_framework --target process_text --host 127.0.0.1 --port 8081
```

If your shell has a `DEBUG=release` environment variable, clear it first:

```powershell
$env:DEBUG=""
```

Test:

```powershell
Invoke-RestMethod "http://127.0.0.1:8081" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"text":"registry-container-mlops-endpoint-pipeline"}'
```

Local result:

```json
{"char_count":38,"sha256":"89e40a2b265679c1","uppercase":"REGISTRY-CONTAINER-MLOPS-ENDPOINT-PIPELINE","verify":"13d3e3c93740","word_count":5}
```

### Step 8: Deploy to Cloud Functions

Use the helper script:

```powershell
.\deploy_cloud_function.ps1 -ProjectId "YOUR_GCP_PROJECT_ID"
```

The script runs:

```powershell
gcloud functions deploy text-processor `
  --gen2 `
  --runtime python312 `
  --entry-point process_text `
  --trigger-http `
  --allow-unauthenticated `
  --region us-central1 `
  --source .
```

At the end, it prints the public function URL.

### Step 9: Test the deployed URL

Replace `YOUR_FUNCTION_URL` with the deployed function URL:

```powershell
Invoke-RestMethod "YOUR_FUNCTION_URL" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"text":"registry-container-mlops-endpoint-pipeline"}'
```

Expected response:

```json
{
  "uppercase": "REGISTRY-CONTAINER-MLOPS-ENDPOINT-PIPELINE",
  "char_count": 38,
  "word_count": 5,
  "sha256": "89e40a2b265679c1",
  "verify": "13d3e3c93740"
}
```

### Step 10: Submit

Submit only the public function URL:

```text
https://us-central1-gen-lang-client-0149343151.cloudfunctions.net/text-processor
```

Do not submit the JSON response. The grader will call your URL and check the response.

## Current status

Completed:

```text
Cloud Function source created
requirements.txt created
Local Functions Framework installed
Local POST request verified
Deployment helper script created
Cloud Function deployed
Public POST request verified
```

## Common mistakes to avoid

Do not deploy a function that requires authentication.

Do not submit localhost.

Do not forget the `text` field in the JSON body.

Do not count hyphens as characters.

Do not hash the uppercase text for the `sha256` field. Hash the original text.

Do not submit the response JSON. Submit the public URL.

## Verification

Seeded text:

```text
registry-container-mlops-endpoint-pipeline
```

Verified local output:

```json
{"char_count":38,"sha256":"89e40a2b265679c1","uppercase":"REGISTRY-CONTAINER-MLOPS-ENDPOINT-PIPELINE","verify":"13d3e3c93740","word_count":5}
```

Sources checked:

```text
https://cloud.google.com/functions/docs/create-deploy-http-python
https://cloud.google.com/functions/docs/concepts/version-comparison
https://cloud.google.com/functions/pricing
https://github.com/GoogleCloudPlatform/functions-framework-python
```
