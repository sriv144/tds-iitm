# Question 5 - Docker Multi-stage Build: Verify Your Image

## Final answer to submit

Submit exactly:

```text
0.9649,3283c3767f2c,124.0
```

Where:

```text
accuracy_4dp = 0.9649
verify_12char = 3283c3767f2c
image_size_mb = 124.0
```

Docker run output:

```text
Accuracy: 0.9649
Verify: 3283c3767f2c
```

Docker image size:

```text
124MB
```

## What this question is asking

This assignment checks whether you understand Docker multi-stage builds.

The first Docker stage trains a machine learning model and writes the result to a file.

The second Docker stage keeps only that result file.

So the final image can print the answer, but it does not need to contain scikit-learn, NumPy, SciPy, or the training code dependencies.

## Ask AI answers

### What is a multi-stage Docker build?

A multi-stage Docker build uses more than one `FROM` line in a Dockerfile.

Think of it like cooking:

1. The kitchen stage has all the tools, ingredients, and mess.
2. The serving stage only gets the final dish.

In this assignment:

```text
builder stage = installs scikit-learn and trains the model
runtime stage = keeps only output.txt
```

This reduces image size because the final image does not include the heavy ML libraries used during training.

### Builder stage vs runtime stage

The builder stage is where expensive work happens.

Here, it:

```text
installs scikit-learn
runs compute.py
creates output.txt
```

The runtime stage is the final image that users run.

Here, it:

```text
copies output.txt
prints output.txt
```

The runtime stage stays small because it does not copy the full Python package environment from the builder.

### How does COPY --from work?

This line copies one file from the builder stage:

```dockerfile
COPY --from=builder /app/output.txt .
```

It means:

```text
From the stage named builder, copy /app/output.txt into the current folder of the final image.
```

Only that file is copied. The installed libraries stay behind in the builder stage.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q5
```

Important files:

```text
compute.py
Dockerfile
.dockerignore
wheelhouse/
```

I used a local `wheelhouse/` folder because the Docker-internal PyPI download repeatedly failed on the SciPy wheel. This does not change the multi-stage idea: scikit-learn is still installed only in the builder stage, and the final runtime image still contains only `output.txt`.

## compute.py

```python
import hashlib

from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split


n_estimators = 70
random_state = 21
test_size = 0.2

data = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    data.data,
    data.target,
    test_size=test_size,
    random_state=random_state,
)

clf = GradientBoostingClassifier(
    n_estimators=n_estimators,
    random_state=random_state,
)
clf.fit(X_train, y_train)

acc = clf.score(X_test, y_test)
print(f"Accuracy: {acc:.4f}")

verify_input = f"n{n_estimators}:r{random_state}:acc{acc:.6f}"
verify = hashlib.sha256(verify_input.encode()).hexdigest()[:12]
print(f"Verify: {verify}")
```

## Dockerfile

```dockerfile
# Stage 1: Build stage
FROM python:3.11-slim AS builder
WORKDIR /app
COPY wheelhouse/ /wheelhouse/
RUN pip install --no-cache-dir --no-index --find-links=/wheelhouse scikit-learn
COPY compute.py .
RUN python compute.py > output.txt

# Stage 2: Minimal runtime
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /app/output.txt .
CMD ["cat", "output.txt"]
```

If PyPI downloads work normally, the install line can also be the assignment template version:

```dockerfile
RUN pip install --no-cache-dir scikit-learn
```

## ELI15 step-by-step solution

### Step 1: Understand the model

The dataset is:

```text
breast_cancer
```

The model is:

```text
GradientBoostingClassifier
```

The unique parameters are:

```text
n_estimators = 70
random_state = 21
test_size = 0.2
```

### Step 2: Split the data

This line splits the dataset into training and testing parts:

```python
train_test_split(data.data, data.target, test_size=0.2, random_state=21)
```

Think of it like this:

```text
training data = examples used to teach the model
test data = examples used to check whether the model learned well
```

### Step 3: Train the model

This creates the model:

```python
clf = GradientBoostingClassifier(n_estimators=70, random_state=21)
```

This trains it:

```python
clf.fit(X_train, y_train)
```

### Step 4: Calculate accuracy

This line checks how many test examples the model got right:

```python
acc = clf.score(X_test, y_test)
```

The result was:

```text
0.9649
```

### Step 5: Calculate the verification hash

The code creates this exact hash input:

```text
n70:r21:acc0.964912
```

Then it computes:

```text
sha256("n70:r21:acc0.964912") first 12 characters
```

The result is:

```text
3283c3767f2c
```

### Step 6: Build the Docker image

Run from the `ga8/q5` folder:

```powershell
docker build -t mlops-verify-ga8-q5 .
```

The Dockerfile has two stages:

```text
builder stage: installs scikit-learn and runs compute.py
runtime stage: copies only output.txt
```

### Step 7: Run the Docker image

Run:

```powershell
docker run --rm mlops-verify-ga8-q5
```

Output:

```text
Accuracy: 0.9649
Verify: 3283c3767f2c
```

### Step 8: Check the image size

Run:

```powershell
docker images mlops-verify-ga8-q5 --format "{{.Size}}"
```

Output:

```text
124MB
```

For the submission, write this as:

```text
124.0
```

### Step 9: Confirm the final image is small

I checked that scikit-learn is not installed in the final image:

```powershell
docker run --rm mlops-verify-ga8-q5 python -c "import sklearn"
```

It failed with:

```text
ModuleNotFoundError: No module named 'sklearn'
```

That is good here. It proves the heavy ML dependency stayed in the builder stage and was not copied into the final runtime stage.

### Step 10: Submit

The required format is:

```text
accuracy_4dp,verify_12char,image_size_mb
```

So submit:

```text
0.9649,3283c3767f2c,124.0
```

## Common mistakes to avoid

Do not submit the full `Accuracy:` and `Verify:` text. Submit only comma-separated values.

Do not use a single-stage Dockerfile if the grader checks image size.

Do not copy the whole `/app` folder from the builder stage into the runtime stage.

Do not round the accuracy differently. Use the printed 4-decimal value.

Do not use the full SHA-256 hash. Use only the first 12 characters.

Do not include `MB` in the final submitted value. Use `124.0`, not `124MB`.

## Verification

Commands run:

```powershell
python compute.py
docker build -t mlops-verify-ga8-q5 .
docker run --rm mlops-verify-ga8-q5
docker images mlops-verify-ga8-q5 --format "{{.Size}}"
```

Verified output:

```text
Accuracy: 0.9649
Verify: 3283c3767f2c
Image size: 124MB
```
