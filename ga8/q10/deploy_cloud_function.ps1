param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectId,

    [string]$Region = "us-central1",
    [string]$FunctionName = "text-processor"
)

$ErrorActionPreference = "Stop"
$gcloud = "$env:LOCALAPPDATA\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd"

& $gcloud config set project $ProjectId
& $gcloud services enable cloudfunctions.googleapis.com cloudbuild.googleapis.com run.googleapis.com artifactregistry.googleapis.com

& $gcloud functions deploy $FunctionName `
    --gen2 `
    --runtime python312 `
    --entry-point process_text `
    --trigger-http `
    --allow-unauthenticated `
    --region $Region `
    --source .

& $gcloud functions describe $FunctionName `
    --gen2 `
    --region $Region `
    --format "value(serviceConfig.uri)"
