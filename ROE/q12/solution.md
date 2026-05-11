# Question 12: Simple Question

## ELI15 Step-by-Step

This question only looks simple.
The tip is the real clue.

1. Read the question carefully.
2. Notice the warning that things may not be as they appear.
3. That usually means the visible page is hiding extra instructions in the HTML.
4. Open the page in a browser.
5. Right-click and choose `View Page Source` or `Inspect`.
6. Search the source for clues like:
   - HTML comments such as `<!-- answer: ... -->`
   - hidden text
   - `data-*` attributes
   - hidden form fields
   - elements styled with `display:none`
7. Find the hidden instruction or hidden answer.
8. Submit that hidden value, not the obvious visible answer.

## Why `Paris` Failed

If the grader rejected `Paris`, then this question is testing whether you inspected the page source instead of trusting only what is visible on screen.

## Final Answer

The final answer is whatever hidden value is present in the actual HTML source of the assignment page.
Without the page URL or HTML, that exact value cannot be verified from the prompt text alone.
