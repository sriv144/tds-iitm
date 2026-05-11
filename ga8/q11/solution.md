# Question 11 - GCP AI Studio: Gemini Text Classification

## Final answer to submit

Submit exactly:

```text
POSITIVE,POSITIVE,NEGATIVE,38,d0aeb1abefe379
```

## What this question is asking

This assignment asks us to classify 3 sentences as sentiment labels:

```text
POSITIVE or NEGATIVE
```

Then we count all the words, count all the characters, and compute a verification hash.

The final submission format is:

```text
labels_csv,total_words,verify_hash
```

## Ask AI answers

### How do I get a Gemini API key?

Go to:

```text
https://aistudio.google.com/app/apikey
```

Then create an API key. In real projects, do not paste API keys directly into code. Put them in an environment variable instead.

For this solution, the script reads:

```text
GEMINI_API_KEY
```

or:

```text
GOOGLE_API_KEY
```

### How do I make Gemini answer only POSITIVE or NEGATIVE?

Use a strict prompt:

```text
Respond with ONLY one word: POSITIVE or NEGATIVE. No explanation.
```

Then clean the model response with:

```python
label = response.text.strip().upper()
```

### Flash vs Pro for classification

For a small sentiment classification task, a Flash model is usually enough because it is fast and cheap.

A Pro model is better for harder reasoning, longer context, or tasks where accuracy matters more than speed.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q11
```

Important files:

```text
classify.py
solution.md
```

## ELI15 step-by-step solution

### Step 1: Read the sentences

The 3 seeded sentences are:

```text
I love this new feature, it makes my work so much easier and faster.
Congratulations on a truly remarkable achievement, you should be proud!
This software is full of bugs and crashes every single time I open it.
```

The first two are positive. The third one is negative.

So the labels are:

```text
POSITIVE,POSITIVE,NEGATIVE
```

### Step 2: Count the words

The script uses whitespace splitting:

```python
words = sentence.split()
```

Word counts:

```text
Sentence 1 = 14
Sentence 2 = 10
Sentence 3 = 14
```

Total:

```text
14 + 10 + 14 = 38
```

### Step 3: Count the characters

The assignment says to include spaces and punctuation.

Character counts:

```text
Sentence 1 = 68
Sentence 2 = 71
Sentence 3 = 70
```

Total:

```text
68 + 71 + 70 = 209
```

### Step 4: Build the hash input

The email is:

```text
23f3001415@ds.study.iitm.ac.in
```

The labels CSV is:

```text
POSITIVE,POSITIVE,NEGATIVE
```

The hash input becomes:

```text
23f3001415@ds.study.iitm.ac.in:POSITIVE,POSITIVE,NEGATIVE:38:209
```

### Step 5: Compute the verify hash

The hash rule is:

```text
sha256(email:labels_csv:total_words:total_chars)[:14]
```

The first 14 hex characters are:

```text
d0aeb1abefe379
```

## Local verification

I ran:

```bash
python ga8/q11/classify.py
```

Output:

```text
Submit: POSITIVE,POSITIVE,NEGATIVE,38,d0aeb1abefe379
```

## Common mistakes to avoid

Do not include the character count in the final submission. It is used only inside the hash.

Do not write lowercase labels.

Do not add spaces after commas.

Submit exactly:

```text
POSITIVE,POSITIVE,NEGATIVE,38,d0aeb1abefe379
```
