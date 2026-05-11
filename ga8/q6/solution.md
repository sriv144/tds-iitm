# Question 6 - MLOps Bash Script: Deterministic Output

## Final answer to submit

Submit exactly:

```text
DIR:checkpoints|FILES:6|HASH:7e392af1
```

This is the summary line printed by the script.

## What this question is asking

This assignment asks us to write a Bash script that always produces the same output.

The script must:

1. Create a folder named `checkpoints`.
2. Create 6 empty files inside it.
3. Hash each filename.
4. Join those hashes together.
5. Hash the joined string.
6. Print one final summary line.

The important idea is that the hash is based on the filename, not the file contents.

## Ask AI answers

### Common Bash scripting patterns in MLOps

MLOps scripts often do things like:

```text
create folders
download data
train models
save checkpoints
compute hashes
print logs
fail early if something breaks
```

Common Bash patterns include:

```bash
mkdir -p output
for i in $(seq 1 10); do
  echo "$i"
done
```

and variables like:

```bash
TARGET_DIR="checkpoints"
FILE_COUNT=6
```

### What does set -e do?

`set -e` tells Bash:

```text
If any command fails, stop the script immediately.
```

This is useful in MLOps because a failed training step, missing file, or broken command should not silently continue and produce fake results.

In this script:

```bash
set -e
```

helps catch errors early.

### How do I pass arguments and use variables in Bash?

Variables are written like this:

```bash
TARGET_DIR="checkpoints"
```

and used like this:

```bash
mkdir -p "$TARGET_DIR"
```

The quotes are important. They protect values that might contain spaces.

Arguments passed to a script are available as:

```text
$1 = first argument
$2 = second argument
$@ = all arguments
```

For this assignment, fixed variables are enough because the target directory and file count are already given.

## Files created

The script is here:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q6\mlops_hash.sh
```

The generated folder is:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q6\checkpoints
```

It contains:

```text
run_1.txt
run_2.txt
run_3.txt
run_4.txt
run_5.txt
run_6.txt
```

## Script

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

## ELI15 step-by-step solution

### Step 1: Start the Bash script

The first line says this file should run with Bash:

```bash
#!/bin/bash
```

Then:

```bash
set -e
```

means stop immediately if any command fails.

### Step 2: Store the assignment values

The assignment says:

```text
target_dir = checkpoints
file_count = 6
```

So the script stores:

```bash
TARGET_DIR="checkpoints"
FILE_COUNT=6
```

It also creates an empty variable to collect hashes:

```bash
HASHES=""
```

### Step 3: Create the directory

This line creates the folder:

```bash
mkdir -p "$TARGET_DIR"
```

`-p` means:

```text
Create it if it does not exist.
Do not complain if it already exists.
```

### Step 4: Loop from 1 to 6

This line starts a loop:

```bash
for i in $(seq 1 "$FILE_COUNT"); do
```

Since `FILE_COUNT=6`, the loop runs for:

```text
1, 2, 3, 4, 5, 6
```

### Step 5: Create each filename

Inside the loop:

```bash
fname="run_${i}.txt"
```

creates filenames like:

```text
run_1.txt
run_2.txt
...
run_6.txt
```

### Step 6: Create empty files

This line creates the file:

```bash
touch "$TARGET_DIR/$fname"
```

For example:

```text
checkpoints/run_1.txt
```

### Step 7: Hash each filename

This line computes the first 8 characters of the SHA-256 hash of the filename:

```bash
h=$(echo -n "$fname" | sha256sum | cut -c1-8)
```

Important:

```bash
echo -n
```

means do not add a newline. If a newline is added, the hash changes.

### Step 8: Join all filename hashes

This line appends each 8-character hash to the growing string:

```bash
HASHES="${HASHES}${h}"
```

The order matters. It must be:

```text
run_1.txt, run_2.txt, run_3.txt, run_4.txt, run_5.txt, run_6.txt
```

### Step 9: Compute the combined hash

After the loop, the script hashes the full joined string:

```bash
COMBINED=$(echo -n "$HASHES" | sha256sum | cut -c1-8)
```

The result is:

```text
7e392af1
```

### Step 10: Print the summary line

The final line is:

```bash
echo "DIR:${TARGET_DIR}|FILES:${FILE_COUNT}|HASH:${COMBINED}"
```

It prints:

```text
DIR:checkpoints|FILES:6|HASH:7e392af1
```

## Verification

I ran:

```bash
./mlops_hash.sh
```

Output:

```text
DIR:checkpoints|FILES:6|HASH:7e392af1
```

I also verified the salt check:

```bash
echo -n "23f3001415@ds.study.iitm.ac.inmlops-bash-salt" | sha256sum | cut -c1-6
```

Output:

```text
35355b
```

This matches the assignment's hash prefix, so the SHA-256 implementation is correct.

## Common mistakes to avoid

Do not hash the full path like `checkpoints/run_1.txt`. Hash only the filename `run_1.txt`.

Do not forget `echo -n`. A newline changes the hash.

Do not create the files out of order.

Do not put spaces in the final answer.

Do not submit the salt hash. Submit the script summary line.

Do not write `FILES:06`; the expected value is `FILES:6`.
