# Question 5: Docker Multi-stage Build

## Final submission

```text
0.9649,3283c3767f2c,124
```

## ELI15 step-by-step solution

1. Create `compute.py`.

   This Python file trains a machine learning model and prints two lines:

   - `Accuracy: ...`
   - `Verify: ...`

2. Use the assignment's unique parameters.

   ```text
   n_estimators = 70
   random_state = 21
   test_size = 0.2
   ```

3. Load the breast cancer dataset.

   The dataset comes built into scikit-learn, so we do not need to download a separate CSV file.

4. Split the data into training and testing parts.

   `train_test_split(..., test_size=0.2, random_state=21)` means 80% of the data is used for training and 20% is used for testing. The `random_state` makes the split repeatable.

5. Train the model.

   The model is:

   ```python
   GradientBoostingClassifier(n_estimators=70, random_state=21)
   ```

6. Print the accuracy.

   The model gets this accuracy on the test data:

   ```text
   Accuracy: 0.9649
   ```

7. Compute the verification hash.

   The exact hash input is:

   ```text
   n70:r21:acc0.964912
   ```

   The first 12 characters of the SHA-256 hash are:

   ```text
   3283c3767f2c
   ```

8. Use a multi-stage Dockerfile.

   The first stage installs scikit-learn, runs `compute.py`, and saves the result in `output.txt`.

   The second stage starts from a fresh `python:3.11-slim` image and copies only `output.txt` from the builder stage.

   This keeps the final image small because the final image does not include the scikit-learn package or build-time files.

9. Build and run the image.

   ```bash
   docker build -t mlops-verify .
   docker run --rm mlops-verify
   docker images mlops-verify --format "{{.Size}}"
   ```

10. Submit three comma-separated values.

   Format:

   ```text
   accuracy_4dp,verify_12char,image_size_mb
   ```

   Final answer:

   ```text
   0.9649,3283c3767f2c,124
   ```

## Ask AI notes

- A multi-stage Docker build uses more than one `FROM` line. One stage can do heavy work, such as installing dependencies and training the model. A later stage can copy only the final needed file.
- A builder stage is used for setup, dependencies, compilation, training, or generation. A runtime stage is the final image that actually runs when someone starts the container.
- `COPY --from=builder /app/output.txt .` means "copy only `/app/output.txt` from the stage named `builder` into the current stage."
