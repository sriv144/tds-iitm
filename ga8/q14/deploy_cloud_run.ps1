$ErrorActionPreference = "Stop"

$ProjectId = "gen-lang-client-0149343151"
$Region = "us-central1"
$Service = "hash-api"
$Gcloud = "$env:LOCALAPPDATA\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd"

& $Gcloud run deploy $Service `
  --source . `
  --region $Region `
  --allow-unauthenticated `
  --port 8080 `
  --project $ProjectId `
  --quiet
