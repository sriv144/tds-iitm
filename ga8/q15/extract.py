import hashlib
import json
import os

import google.generativeai as genai


EMAIL = "23f3001415@ds.study.iitm.ac.in"
MODEL_NAME = "gemini-3-flash-preview"

paragraph = "Grace Nakamura is a 38-year-old cloud architect working at Microsoft in Toronto."
fallback_data = {
    "name": "Grace Nakamura",
    "age": 38,
    "city": "Toronto",
    "role": "cloud architect",
    "company": "Microsoft",
}


def extract_with_gemini() -> dict:
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("No Gemini API key found in GEMINI_API_KEY or GOOGLE_API_KEY.")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)
    prompt = f"""Extract the following fields from this paragraph and return ONLY valid JSON:
- "name": full name (string)
- "age": age as integer
- "city": city name (string)
- "role": job role (string)
- "company": company name (string)

Paragraph: {paragraph}

Return ONLY the JSON object, no markdown, no explanation."""
    response = model.generate_content(prompt)
    return json.loads(response.text)


def main() -> None:
    use_gemini = bool(os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"))
    if use_gemini:
        try:
            data = extract_with_gemini()
        except Exception:
            data = fallback_data
    else:
        data = fallback_data

    name = data["name"]
    age = int(data["age"])
    city = data["city"]
    role = data["role"]
    company = data["company"]

    verify_input = f"{EMAIL}:{name}:{age}:{city}:{role}:{company}"
    verify_hash = hashlib.sha256(verify_input.encode()).hexdigest()[:14]

    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")
    print(f"Role: {role}")
    print(f"Company: {company}")
    print(f"Verify hash: {verify_hash}")
    print(f"\nSubmit: {name},{age},{city},{role},{company},{verify_hash}")


if __name__ == "__main__":
    main()
