# Question 1: Collaborative Token Exchange

## ELI15 Step-by-Step

Think of this question like a sticker collection game.

Each student gets exactly one real sticker code from the website.
You get marks by collecting as many different real sticker codes as possible.
If you collect 500 different real codes, you get full marks.

Here is the beginner-friendly plan:

1. Open the assignment page in your browser.
2. Find the 10-character token shown on the page.
3. Copy your token and save it safely.
4. Share your token with classmates.
5. Ask them to send you their tokens too.
6. Put every token you receive into one list.
7. Remove duplicates.
8. Keep only valid-looking 10-character tokens.
9. Submit the final cleaned list in plain text, one token per line.

## What You Should Be Careful About

- Do not submit the same token twice.
- Do not add spaces before or after tokens.
- Do not mix explanation text with the tokens.
- Your own token must also be included.
- The grader accepts plain text, comma-separated values, a JSON array, or `{"tokens":[...]}`, but one token per line is the safest and easiest format.

## Best Submission Format

Use this format:

```text
TOKEN00001
TOKEN00002
TOKEN00003
```

One token on each line is the cleanest option for the autograder.

## Honest Limitation

This question cannot be fully completed from the prompt text alone because the actual token is rendered by the assignment server in HTML, and the final answer depends on the real tokens you collect from classmates.

So the real work for this question is:

1. Copy your own token from the webpage.
2. Collect as many unique classmate tokens as you can.
3. Paste the cleaned final list into `submission_tokens.txt`.
4. Submit that file contents to the grader.

## Final Answer To Submit

Submit the contents of `submission_tokens.txt` after you replace the placeholder token list with your real collected tokens.
