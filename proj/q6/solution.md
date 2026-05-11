# Question 6: MLOps Bash Script Deterministic Output

## Final submission

```text
DIR:checkpoints|FILES:6|HASH:7e392af1
```

## ELI15 step-by-step solution

1. Create a Bash script.

   I named it `mlops_output.sh`.

2. Add the Bash header.

   ```bash
   #!/bin/bash
   ```

   This tells the computer to run the file using Bash.

3. Add `set -e`.

   ```bash
   set -e
   ```

   This means "stop the script if any command fails." It is useful in MLOps because we do not want a pipeline to keep running after something important breaks.

4. Store the assignment values in variables.

   ```bash
   TARGET_DIR="checkpoints"
   FILE_COUNT=6
   HASHES=""
   ```

   Variables make the script easier to read and change.

5. Create the directory.

   ```bash
   mkdir -p "$TARGET_DIR"
   ```

   The `-p` means "create it if it does not exist, and do not complain if it already exists."

6. Create the six files.

   The loop runs from 1 to 6 and creates:

   ```text
   run_1.txt
   run_2.txt
   run_3.txt
   run_4.txt
   run_5.txt
   run_6.txt
   ```

7. Hash each filename.

   For each filename, the script runs:

   ```bash
   echo -n "$fname" | sha256sum | cut -c1-8
   ```

   `echo -n` is important because it avoids adding a newline. A newline would change the hash.

8. Concatenate all six short hashes.

   The script appends each 8-character hash to the `HASHES` string in order.

9. Hash the concatenated string.

   ```bash
   COMBINED=$(echo -n "$HASHES" | sha256sum | cut -c1-8)
   ```

   This gives the final combined hash.

10. Print the required summary line.

   ```bash
   echo "DIR:${TARGET_DIR}|FILES:${FILE_COUNT}|HASH:${COMBINED}"
   ```

   The script prints:

   ```text
   DIR:checkpoints|FILES:6|HASH:7e392af1
   ```

## Script used

```bash
#!/bin/bash
set -e

TARGET_DIR="checkpoints"
FILE_COUNT=6
HASHES=""

mkdir -p "$TARGET_DIR"

for i in $(seq 1 "$FILE_COUNT"); do
  fname="run_${i}.txt"
  touch "$TARGET_DIR/$fname"
  h=$(echo -n "$fname" | sha256sum | cut -c1-8)
  HASHES="${HASHES}${h}"
done

COMBINED=$(echo -n "$HASHES" | sha256sum | cut -c1-8)
echo "DIR:${TARGET_DIR}|FILES:${FILE_COUNT}|HASH:${COMBINED}"
```

## Verification

I also checked the salt verification:

```bash
echo -n "23f3001415@ds.study.iitm.ac.inmlops-bash-salt" | sha256sum | cut -c1-6
```

It prints:

```text
35355b
```

## Ask AI notes

- Common MLOps Bash patterns include setting variables, creating directories, looping over files, checking command failures, and printing deterministic outputs for later pipeline steps.
- `set -e` makes Bash stop immediately when a command fails. This helps prevent bad or partial output from silently continuing through a workflow.
- Arguments and variables should be quoted, like `"$TARGET_DIR"`, so paths with spaces or special characters do not break the script.
