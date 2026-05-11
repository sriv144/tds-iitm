$ErrorActionPreference = "Stop"

$ProjectId = "gen-lang-client-0149343151"
$Region = "us-central1"
$Service = "iris-classifier"
$Gcloud = "$env:LOCALAPPDATA\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd"

& $Gcloud run deploy $Service `
  --source . `
  --region $Region `
  --allow-unauthenticated `
  --port 8080 `
  --memory 512Mi `
  --project $ProjectId `
  --quiet
