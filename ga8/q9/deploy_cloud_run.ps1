param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectId,

    [string]$Region = "us-central1",
    [string]$ServiceName = "compute-service"
)

$ErrorActionPreference = "Stop"

$image = "gcr.io/$ProjectId/${ServiceName}:v1"

gcloud config set project $ProjectId
gcloud services enable run.googleapis.com containerregistry.googleapis.com cloudbuild.googleapis.com

docker build -t $image .
docker push $image

gcloud run deploy $ServiceName `
    --image $image `
    --platform managed `
    --region $Region `
    --allow-unauthenticated `
    --port 8080
