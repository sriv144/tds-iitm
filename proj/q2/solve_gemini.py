import argparse
import hashlib
import json
import os
from typing import List

from pydantic import BaseModel, Field


EMAIL = "23f3001415@ds.study.iitm.ac.in"
PUZZLE = "Start with 3, multiply by 8, subtract 6, then divide by 9"


class PuzzleResult(BaseModel):
    answer: int = Field(description="The final integer answer.")
    steps: List[str] = Field(description="Exactly four short step descriptions.")


def verify_hash(answer: int, steps_count: int) -> str:
    verify_input = f"{EMAIL}:{answer}:{steps_count}"
    return hashlib.sha256(verify_input.encode()).hexdigest()[:14]


def solve_offline() -> PuzzleResult:
    return PuzzleResult(
        answer=2,
        steps=[
            "Start with 3.",
            "Multiply by 8 to get 24.",
            "Subtract 6 to get 18.",
            "Divide by 9 to get 2.",
        ],
    )


def solve_with_gemini(model_name: str) -> PuzzleResult:
    from google import genai

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    prompt = f"""
Solve this math puzzle step by step.
Puzzle: {PUZZLE}

Return JSON only.
Use exactly four steps:
1. starting value
2. multiplication
3. subtraction
4. division
"""
    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": PuzzleResult.model_json_schema(),
        },
    )
    return PuzzleResult.model_validate_json(response.text)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="Use the deterministic local solution.")
    parser.add_argument("--model", default="gemini-3-flash-preview")
    args = parser.parse_args()

    if args.offline:
        result = solve_offline()
    else:
        if not os.environ.get("GEMINI_API_KEY"):
            raise SystemExit("Set GEMINI_API_KEY first, or run with --offline.")
        result = solve_with_gemini(args.model)

    steps_count = len(result.steps)
    hash_value = verify_hash(result.answer, steps_count)
    print(json.dumps(result.model_dump(), indent=2))
    print(f"{result.answer},{steps_count},{hash_value}")


if __name__ == "__main__":
    main()
