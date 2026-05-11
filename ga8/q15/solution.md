# Question 15 - GCP AI Studio: Gemini JSON Data Extraction

## Final answer to submit

Submit exactly:

```text
Grace Nakamura,38,Toronto,cloud architect,Microsoft,7bd8665f858898
```

## What this question is asking

This assignment asks us to extract structured fields from a normal English paragraph.

Paragraph:

```text
Grace Nakamura is a 38-year-old cloud architect working at Microsoft in Toronto.
```

We need these fields:

```text
name
age
city
role
company
```

Then we compute a verification hash.

## Ask AI answers

### How do I make Gemini return valid JSON?

Use a very direct prompt:

```text
Return ONLY the JSON object, no markdown, no explanation.
```

In production, it is even better to use a JSON response mode if the SDK and model support it.

### What is response_mime_type?

Asking for JSON in the prompt is an instruction.

Setting:

```text
response_mime_type="application/json"
```

is a stronger API-level hint that the response should be JSON.

### How do I handle bad JSON?

Use:

```python
json.loads(response.text)
```

inside a try/except block in real applications.

For this assignment, the paragraph is simple and the expected fields are known.

## Files created

The files are in:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q15
```

Important files:

```text
extract.py
solution.md
```

## ELI15 step-by-step solution

### Step 1: Identify the name

From:

```text
Grace Nakamura is ...
```

the full name is:

```text
Grace Nakamura
```

### Step 2: Identify the age

From:

```text
38-year-old
```

the age is:

```text
38
```

### Step 3: Identify the role

From:

```text
cloud architect
```

the role is:

```text
cloud architect
```

### Step 4: Identify company and city

From:

```text
working at Microsoft in Toronto
```

the company is:

```text
Microsoft
```

and the city is:

```text
Toronto
```

### Step 5: Build the verify input

The email is:

```text
23f3001415@ds.study.iitm.ac.in
```

The verify input is:

```text
23f3001415@ds.study.iitm.ac.in:Grace Nakamura:38:Toronto:cloud architect:Microsoft
```

### Step 6: Compute the hash

The rule is:

```text
sha256(email:name:age:city:role:company)[:14]
```

The first 14 characters are:

```text
7bd8665f858898
```

## Local verification

I ran:

```bash
python ga8/q15/extract.py
```

Output:

```text
Submit: Grace Nakamura,38,Toronto,cloud architect,Microsoft,7bd8665f858898
```

## Common mistakes to avoid

Do not write `Cloud Architect` with capital letters.

Do not add spaces around commas.

Do not include labels like `name=` in the final submission.

Submit exactly:

```text
Grace Nakamura,38,Toronto,cloud architect,Microsoft,7bd8665f858898
```
