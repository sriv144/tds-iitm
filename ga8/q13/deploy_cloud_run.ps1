$ErrorActionPreference = "Stop"

$ProjectId = "gen-lang-client-0149343151"
$Region = "us-central1"
$Service = "envconfig-service"
$Gcloud = "$env:LOCALAPPDATA\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd"

& $Gcloud run deploy $Service `
  --source . `
  --region $Region `
  --allow-unauthenticated `
  --port 8080 `
  --set-env-vars "THEME_COLOR=crimson,APP_MODE=staging,BUILD_NUMBER=520" `
  --project $ProjectId `
  --quiet
