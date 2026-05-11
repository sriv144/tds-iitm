# Question 13 - GCP Cloud Run: Environment Variable Configuration

## Final answer to submit

Submit this deployed Cloud Run URL:

```text
https://envconfig-service-671844435143.us-central1.run.app
```

Verified `/health` response:

```json
{"status":"ok"}
```

Verified `/config` response:

```json
{"theme_color":"crimson","app_mode":"staging","build_number":"520","config_hash":"642cd27289ab"}
```

## What this question is asking

This assignment asks us to deploy a Cloud Run service with environment variables.

The service must expose those variables at:

```text
GET /config
```

The seeded values are:

```text
THEME_COLOR = crimson
APP_MODE = staging
BUILD_NUMBER = 520
```

## Ask AI answers

### How do I set environment variables in Cloud Run?

Use the `--set-env-vars` flag when deploying:

```bash
gcloud run deploy envconfig-service \
  --set-env-vars THEME_COLOR=crimson,APP_MODE=staging,BUILD_NUMBER=520
```

The app can then read them using:

```python
os.environ.get("THEME_COLOR")
```

### Environment variables vs secrets

Environment variables are normal configuration values, like app mode or build number.

Secrets are sensitive values, like passwords or API keys. Secrets should be stored in Secret Manager, not typed directly into normal environment variables.

### How do I update env vars later?

You can update an existing service with:

```bash
gcloud run services update envconfig-service \
  --update-env-vars THEME_COLOR=crimson
```

For this assignment, deploying with all three variables is enough.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q13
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

The app has two endpoints:

```text
/health
/config
```

`/health` returns:

```json
{"status":"ok"}
```

`/config` reads the three environment variables and returns them.

### Step 2: Compute the config hash

The app builds this string:

```text
crimson:staging:520
```

Then it computes:

```text
sha256("crimson:staging:520")[:12]
```

The result is:

```text
642cd27289ab
```

### Step 3: Deploy with env vars

I deployed with:

```powershell
.\deploy_cloud_run.ps1
```

The key part is:

```text
--set-env-vars "THEME_COLOR=crimson,APP_MODE=staging,BUILD_NUMBER=520"
```

### Step 4: Verify the deployed API

I tested:

```bash
curl https://envconfig-service-671844435143.us-central1.run.app/health
curl https://envconfig-service-671844435143.us-central1.run.app/config
```

The `/config` endpoint returned all three correct values and the expected hash.

So the deployed URL is ready to submit.
