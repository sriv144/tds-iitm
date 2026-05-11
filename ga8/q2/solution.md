# Question 2 - GCP Gemini API: Math Puzzle

## Final answer to submit

Submit exactly:

```text
2,4,fe042771a9740f
```

Where:

```text
answer = 2
steps_count = 4
verify_hash = fe042771a9740f
```

## What this question is asking

This assignment checks whether you can use the Gemini API to return structured data instead of a normal paragraph.

The puzzle is:

```text
Start with 3, multiply by 8, subtract 6, then divide by 9
```

Gemini should solve it and return JSON like this:

```json
{
  "answer": 2,
  "steps": [
    "Start with 3.",
    "Multiply 3 by 8 to get 24.",
    "Subtract 6 from 24 to get 18.",
    "Divide 18 by 9 to get 2."
  ]
}
```

The `"steps"` array has 4 items, so:

```text
steps_count = 4
```

## Ask AI answers

### What is Google AI Studio and how do I get a free Gemini API key?

Google AI Studio is Google's web tool for trying Gemini models and managing Gemini API keys.

To get a key:

1. Open `https://aistudio.google.com/app/apikey`.
2. Sign in with your Google account.
3. Click the button to create an API key.
4. Copy the key and store it safely.

Do not paste the API key into public code. Use an environment variable like `GEMINI_API_KEY`.

### How do I make Gemini return structured JSON instead of markdown text?

Ask for JSON in the prompt, and preferably also set the response format to JSON in the API call.

The important setting is:

```python
response_mime_type="application/json"
```

For stronger control, provide a schema saying that the output must be an object with:

```text
answer: integer
steps: array of strings
```

That way the response is easier to parse with `json.loads()`.

### What is the difference between gemini-1.5-flash and gemini-1.5-pro?

`gemini-1.5-flash` was the faster and cheaper model. It was better for simple, high-volume tasks where speed matters.

`gemini-1.5-pro` was the stronger reasoning model. It was better for harder tasks, long documents, more complex coding, and deeper analysis.

For this assignment, a Flash model is enough because the puzzle is very small. Newer models are now preferred, but the idea is the same: use Flash for quick/simple work and Pro for harder reasoning.

## ELI15 step-by-step solution

### Step 1: Understand the puzzle

The puzzle gives a starting number and three operations:

```text
Start with 3
multiply by 8
subtract 6
divide by 9
```

We must follow the operations in order.

### Step 2: Solve the math

Start with:

```text
3
```

Multiply by 8:

```text
3 * 8 = 24
```

Subtract 6:

```text
24 - 6 = 18
```

Divide by 9:

```text
18 / 9 = 2
```

So the answer is:

```text
2
```

### Step 3: Use Gemini to return JSON

Install the current Google Gen AI SDK if needed:

```powershell
pip install google-genai
```

Set your API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="paste-your-api-key-here"
```

Then run this Python script:

```python
from google import genai
import hashlib
import json

client = genai.Client()

puzzle = "Start with 3, multiply by 8, subtract 6, then divide by 9"

prompt = f"""
Solve this math puzzle step by step.
Puzzle: {puzzle}
Return only a JSON object with:
- answer: integer
- steps: list of step descriptions
Use exactly one step per operation, including the starting value.
"""

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_json_schema": {
            "type": "object",
            "properties": {
                "answer": {"type": "integer"},
                "steps": {
                    "type": "array",
                    "items": {"type": "string"}
                }
            },
            "required": ["answer", "steps"]
        }
    },
)

data = json.loads(response.text)

answer = data["answer"]
steps_count = len(data["steps"])

verify_input = f"23f3001415@ds.study.iitm.ac.in:{answer}:{steps_count}"
verify_hash = hashlib.sha256(verify_input.encode()).hexdigest()[:14]

print(f"{answer},{steps_count},{verify_hash}")
```

### Step 4: Count Gemini's steps

The JSON result used here has these 4 steps:

```text
1. Start with 3.
2. Multiply 3 by 8 to get 24.
3. Subtract 6 from 24 to get 18.
4. Divide 18 by 9 to get 2.
```

So:

```text
steps_count = 4
```

### Step 5: Compute the verify hash

The assignment says to compute:

```text
sha256(email + ":" + answer + ":" + steps_count) first 14 characters
```

The email prefix is:

```text
23f3001415@ds.study.iitm.ac.in
```

The answer is:

```text
2
```

The steps count is:

```text
4
```

So the exact hash input is:

```text
23f3001415@ds.study.iitm.ac.in:2:4
```

The SHA-256 hash starts with:

```text
fe042771a9740f
```

### Step 6: Submit

The required format is:

```text
answer,steps_count,verify_hash
```

So submit:

```text
2,4,fe042771a9740f
```

## Common mistakes to avoid

Do not submit the full JSON object. The portal wants comma-separated values.

Do not count the answer as a separate step unless it is inside the `"steps"` array.

Do not use spaces in the final submission.

Do not use a different email in the hash.

Do not expose your Gemini API key in code or screenshots.

## Verification

Local hash check:

```text
sha256("23f3001415@ds.study.iitm.ac.in:2:4")[:14] = fe042771a9740f
```

Sources checked:

```text
https://ai.google.dev/gemini-api/docs/api-key
https://ai.google.dev/gemini-api/docs/structured-output
https://ai.google.dev/gemini-api/docs/models
```
