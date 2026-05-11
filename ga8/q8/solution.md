# Question 8 - MLOps Concepts: Hash-Verified Quiz

## Final answer to submit

Submit exactly:

```text
c,c,a
```

## What this question is asking

This is a 3-question multiple-choice quiz about MLOps and DevOps basics.

Each answer must be one lowercase letter:

```text
a, b, c, or d
```

The final submission must have exactly 3 letters separated by commas.

## Ask AI answers

### What is a CI/CD pipeline?

CI/CD means:

```text
CI = Continuous Integration
CD = Continuous Delivery or Continuous Deployment
```

In simple words, CI/CD is an automated pipeline that checks, tests, builds, and deploys code.

For ML systems, CI/CD is important because models are not just notebooks. A real ML deployment may include:

```text
training code
model files
data checks
API code
Docker images
tests
deployment workflows
monitoring
```

CI/CD helps make sure every change is tested before it reaches users.

### What is the RED method?

RED is an observability method focused on service health.

It tracks:

```text
Rate = how many requests are coming in
Errors = how many requests are failing
Duration = how long requests take
```

For an ML API, RED can help answer:

```text
Is the prediction endpoint receiving traffic?
Is it returning errors?
Is inference getting too slow?
```

### What is Infrastructure as Code?

Infrastructure as Code, or IaC, means defining infrastructure using files instead of clicking around manually in dashboards.

Examples:

```text
Dockerfile
docker-compose.yml
Terraform files
Kubernetes YAML
GitHub Actions workflow YAML
```

IaC matters for ML deployments because it makes setups reproducible. If the deployment is written in code, another person or server can recreate it more reliably.

## ELI15 step-by-step solution

### Question 1

Question:

```text
Which observability pillar tracks request rates, errors, and durations?
```

The phrase:

```text
rates, errors, durations
```

is exactly the RED method.

RED is a metrics-based monitoring method.

So the correct option is:

```text
C. Metrics (RED method)
```

Answer:

```text
c
```

### Question 2

Question:

```text
Which protocol does Prometheus use to scrape metrics?
```

Prometheus usually pulls, or scrapes, metrics from an endpoint like:

```text
/metrics
```

That endpoint is served over:

```text
HTTP or HTTPS
```

So the correct option is:

```text
C. HTTP(S)
```

Answer:

```text
c
```

### Question 3

Question:

```text
Which file defines GitHub Actions workflows?
```

GitHub Actions workflows live inside:

```text
.github/workflows/
```

and usually end in:

```text
.yml or .yaml
```

So the correct option is:

```text
A. .github/workflows/*.yml
```

Answer:

```text
a
```

## Combine the answers

The three answers in order are:

```text
1 = c
2 = c
3 = a
```

So the final submission is:

```text
c,c,a
```

## Common mistakes to avoid

Do not write full words like `metrics,http,github`.

Do not write uppercase if the portal expects lowercase.

Do not add spaces.

Do not include question numbers.

Submit only:

```text
c,c,a
```
