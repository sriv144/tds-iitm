# Question 2: GCP Gemini API Math Puzzle

## Final submission

```text
2,4,fe042771a9740f
```

## ELI15 step-by-step solution

1. Get a Gemini API key.

   Open [Google AI Studio API keys](https://aistudio.google.com/app/apikey), sign in, and create or view an API key. Google says Gemini API keys can be created and managed from the Google AI Studio API Keys page.

2. Store the key safely.

   Do not paste the key into GitHub or into public code. Put it in an environment variable called `GEMINI_API_KEY`.

   In PowerShell:

   ```powershell
   $env:GEMINI_API_KEY = "YOUR_API_KEY_HERE"
   ```

3. Ask Gemini to solve the puzzle and return JSON.

   The puzzle is:

   ```text
   Start with 3, multiply by 8, subtract 6, then divide by 9
   ```

   To make the step count stable, ask for exactly four steps:

   - starting value
   - multiplication
   - subtraction
   - division

4. Solve the math.

   ```text
   Start with 3
   3 * 8 = 24
   24 - 6 = 18
   18 / 9 = 2
   ```

   So the final answer is:

   ```text
   2
   ```

5. Count the JSON steps.

   The JSON `steps` array has 4 items, so:

   ```text
   steps_count = 4
   ```

6. Build the verification input.

   The assignment says to use:

   ```text
   sha256(your_email + ":" + answer + ":" + steps_count)[:14]
   ```

   Your email prefix is:

   ```text
   23f3001415@ds.study.iitm.ac.in
   ```

   So the exact text being hashed is:

   ```text
   23f3001415@ds.study.iitm.ac.in:2:4
   ```

7. Compute the hash.

   The first 14 lowercase hex characters are:

   ```text
   fe042771a9740f
   ```

8. Submit the comma-separated answer.

   ```text
   2,4,fe042771a9740f
   ```

## Reproducible script

I added `solve_gemini.py` in this folder.

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run with Gemini after setting your API key:

```powershell
python solve_gemini.py
```

Run without an API key to verify the deterministic math and hash:

```powershell
python solve_gemini.py --offline
```

## Ask AI notes

- Google AI Studio is Google's web tool for trying Gemini models and creating Gemini API keys. The official Gemini docs say API keys are created and managed from the Google AI Studio API Keys page.
- To make Gemini return JSON, use structured output: set the response MIME type to `application/json` and provide a JSON schema. The official docs say this makes the model generate a syntactically valid JSON string matching the schema.
- In general, Flash models are for faster and cheaper tasks, while Pro models are for harder reasoning or more complex prompts. For this small arithmetic puzzle, Flash is enough.

Sources:

- Google AI Studio API key docs: https://ai.google.dev/gemini-api/docs/api-key
- Gemini structured output docs: https://ai.google.dev/gemini-api/docs/structured-output
