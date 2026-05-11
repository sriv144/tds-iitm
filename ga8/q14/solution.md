# Question 14 - GCP Cloud Run: Hash Verification API

## Final answer to submit

Submit this deployed Cloud Run URL:

```text
https://hash-api-671844435143.us-central1.run.app
```

Verified `/health` response:

```json
{"status":"ok","service":"hash-api"}
```

Verified `/hash` response for body `{"text":"alpha-train","salt":"7826"}`:

```json
{"sha256":"ab0b7d85a1bc732d","salted_sha256":"bee4fc71e921d285","reversed":"niart-ahpla","length":11}
```

## What this question is asking

This assignment asks us to deploy a Cloud Run API that hashes text.

The service must have:

```text
GET /health
POST /hash
```

The seeded input is:

```text
text = alpha-train
salt = 7826
```

## Ask AI answers

### What is SHA-256?

SHA-256 is a cryptographic hash function.

It turns input text into a fixed-looking hex string. If the input changes even a little, the output changes a lot.

That makes it useful for verification.

### How does FastAPI read JSON POST bodies?

FastAPI can use a Pydantic model:

```python
class HashRequest(BaseModel):
    text: str
    salt: str
```

Then the endpoint receives:

```python
async def compute_hash(req: HashRequest):
```

### What is salting?

A salt is extra data added before hashing.

For this assignment, the salted hash uses:

```text
alpha-train:7826
```

This creates a different hash than hashing only `alpha-train`.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q14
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

The app has:

```text
/health
/hash
```

`/hash` accepts JSON like:

```json
{"text":"alpha-train","salt":"7826"}
```

### Step 2: Compute the normal hash

The app computes:

```text
sha256("alpha-train")[:16]
```

The result is:

```text
ab0b7d85a1bc732d
```

### Step 3: Compute the salted hash

The app computes:

```text
sha256("alpha-train:7826")[:16]
```

The result is:

```text
bee4fc71e921d285
```

### Step 4: Reverse and count the text

The reverse of:

```text
alpha-train
```

is:

```text
niart-ahpla
```

The length is:

```text
11
```

### Step 5: Deploy and verify

I deployed with:

```powershell
.\deploy_cloud_run.ps1
```

Then I tested:

```bash
curl https://hash-api-671844435143.us-central1.run.app/health
curl -X POST https://hash-api-671844435143.us-central1.run.app/hash \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"alpha-train\",\"salt\":\"7826\"}"
```

The deployed API returned every expected field.

So the deployed URL is ready to submit.
