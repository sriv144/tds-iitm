# Q4 - Discourse Knowledge Base Analysis

## Submit This JSON

```json
{
  "task1": "3-709929",
  "task2": "3-722999",
  "task3": "16-684917",
  "task4": "664554",
  "task5": "5-627022",
  "task6": "708368",
  "task7": "sayan",
  "task8": "sayan",
  "task9": "3-593403",
  "task10": "sayan",
  "task11": "598919",
  "task12": "694815",
  "task13": "Gurkirat",
  "task14": "601308",
  "task15": "659594",
  "task16": "163",
  "task17": "615738",
  "task18": "7-652332",
  "task19": "364",
  "task20": "181",
  "task21": "23f2003824",
  "task22": "3-712507",
  "task23": "313",
  "task24": "7-651847",
  "task25": "689745",
  "task26": "697756",
  "task27": "42",
  "task28": "630109",
  "task29": "3-627438",
  "task30": "20",
  "task31": "5-628852",
  "task32": "755793",
  "task33": "669275",
  "task34": "61-713021",
  "task35": "737339",
  "task36": "710563",
  "task37": "22f3000877",
  "task38": "689736",
  "task39": "629089",
  "task40": "4-740494",
  "task41": "751487",
  "task42": "4-582151",
  "task43": "8-176791",
  "task44": "643240",
  "task45": "3-700260",
  "task46": "SahuUtkarsh03",
  "task47": "7-625435",
  "task48": "23",
  "task49": "3-621280",
  "task50": "teza"
}
```

Verified with the assignment backend: **50/50 correct, 12.00/12.00**.

## ELI15 Steps

1. Think of Discourse as a forum with a hidden spreadsheet behind it. Every topic and post can be downloaded as JSON.
2. The assignment only counts **solved topics**, so first collect solved topic metadata for each course category.
3. For each topic, collect all posts. Each post has useful fields like `id`, `username`, `created_at`, `post_number`, `accepted_answer`, and `actions_summary`.
4. For date-window questions, compare the `created_at` date against the start and end dates in the prompt.
5. For reply-count questions, ignore the original post where `post_number == 1`, then count replies and take the newest reply post ID.
6. For accepted-answer questions, find the post where `accepted_answer` is true and return its `id`.
7. For like totals, read `actions_summary`; the like action has `id == 2`.
8. For top-user questions, group posts by username, add counts or likes, and return the username with the largest total.
9. For tag questions, check the topic `tags` list and count matching topics.
10. Finally, put all answers into one JSON object with keys `task1` through `task50`.

## Files

- Solver: `scripts/solve_q4.py`
- Parsed task list: `parsed_tasks.json`
- Final answer payload: `answers.json`
- Verification response: `backendVerify_response.json`

Run from this folder:

```powershell
python .\scripts\solve_q4.py
```
