"""
scraper.py
==========
Fetches all solved topics from the IIT Madras BS Degree Discourse forum for 14
course knowledge-base categories, then fetches every post in every topic and
caches everything locally under discourse_tasks_q4/data/.

Run:  python scraper.py
"""

import json
import os
import time
from pathlib import Path

import requests

BASE_URL = "https://discourse.onlinedegree.iitm.ac.in"

# ── Authentication ─────────────────────────────────────────────────────────────
# Paste your Discourse cookie values below.
# copy _forum_session and _t
DISCOURSE_SESSION = "..."
DISCOURSE_T       = "..."   

# Build cookie string — remove _t line if you don't have that cookie
_COOKIE = f"_forum_session={DISCOURSE_SESSION}; _t={DISCOURSE_T}"

HEADERS = {
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0 (compatible; TDS-Scraper/1.0)",
    "Cookie": _COOKIE,
}

# 14 course categories
CATEGORIES = {
    "sc-kb":       "System Commands",
    "python-kb":   "Programming in Python",
    "mlp-kb":      "Machine Learning Practices",
    "stats2-kb":   "Statistics for Data Science II",
    "mlt-kb":      "Machine Learning Techniques",
    "dbms-kb":     "Database Management Systems",
    "tds-kb":      "Tools in Data Science",
    "mad1-kb":     "Modern Application Development I",
    "maths2-kb":   "Mathematics for Data Science II",
    "java-kb":     "Programming Concepts using Java",
    "mlf-kb":      "Machine Learning Foundations",
    "pdsa-kb":     "Programming, Data Structures and Algorithms",
    "mad2-kb":     "Modern Application Development II",
    "english2-kb": "English II",
}

SCRIPT_DIR = Path(__file__).parent
DATA_DIR = SCRIPT_DIR / "data"

SLEEP_BETWEEN_REQUESTS = 0.6   # seconds
MAX_RETRIES = 5
RETRY_BACKOFF = 10             # seconds (doubled on each retry)


def get_json(url: str, params: dict = None) -> dict | None:
    """GET url with retry logic, returning parsed JSON or None on failure."""
    for attempt in range(MAX_RETRIES):
        try:
            resp = requests.get(url, headers=HEADERS, params=params, timeout=30)
            if resp.status_code == 429:
                wait = RETRY_BACKOFF * (attempt + 1)
                print(f"  Rate-limited (429). Sleeping {wait}s …")
                time.sleep(wait)
                continue
            if resp.status_code == 200:
                return resp.json()
            print(f"  HTTP {resp.status_code} for {url}")
            return None
        except requests.RequestException as exc:
            print(f"  Request error: {exc}. Retry {attempt+1}/{MAX_RETRIES}")
            time.sleep(RETRY_BACKOFF)
    return None


def fetch_solved_topics_for_category(cat_slug: str) -> list[dict]:
    """Paginate /filter.json to collect all solved topics for a category."""
    topics = []
    page = 0
    while True:
        url = f"{BASE_URL}/filter.json"
        params = {"q": f"category:{cat_slug} status:solved", "page": page}
        data = get_json(url, params=params)
        time.sleep(SLEEP_BETWEEN_REQUESTS)

        if not data:
            print(f"    Empty / error on page {page}, stopping.")
            break

        batch = data.get("topic_list", {}).get("topics", [])
        if not batch:
            print(f"    No topics on page {page}. Done.")
            break

        topics.extend(batch)
        print(f"    Page {page}: +{len(batch)} topics (total {len(topics)})")
        page += 1

    return topics


def fetch_all_posts_for_topic(topic_id: int) -> list[dict]:
    """Fetch all posts for a topic, paginating through post pages."""
    posts = []
    page = 1
    while True:
        url = f"{BASE_URL}/t/{topic_id}.json"
        data = get_json(url, params={"page": page})
        time.sleep(SLEEP_BETWEEN_REQUESTS)

        if not data:
            break

        post_stream = data.get("post_stream", {})
        batch = post_stream.get("posts", [])
        if not batch:
            break

        posts.extend(batch)

        # Check if there are more pages
        stream_ids = post_stream.get("stream", [])
        fetched_ids = {p["id"] for p in posts}
        remaining = [sid for sid in stream_ids if sid not in fetched_ids]

        if not remaining:
            break

        # Discourse may return partial results; use /t/<id>/posts.json for extras
        # But the simplest approach: if all stream IDs covered, done.
        page += 1
        if page > 50:  # safety cap
            break

    return posts


def scrape_category(cat_slug: str):
    """Scrape one category: fetch topic list and all posts."""
    cat_dir = DATA_DIR / cat_slug
    topics_dir = cat_dir / "topics"
    topics_dir.mkdir(parents=True, exist_ok=True)

    meta_file = cat_dir / "topics_meta.json"

    # ── 1. Fetch topic list (skip if already cached) ──────────────────────
    if meta_file.exists():
        print(f"  [{cat_slug}] Loading cached topic list …")
        with open(meta_file, "r", encoding="utf-8") as f:
            topics_meta = json.load(f)
    else:
        print(f"  [{cat_slug}] Fetching solved topic list …")
        topics_meta = fetch_solved_topics_for_category(cat_slug)
        with open(meta_file, "w", encoding="utf-8") as f:
            json.dump(topics_meta, f, indent=2)
        print(f"  [{cat_slug}] Saved {len(topics_meta)} topics to {meta_file}")

    # ── 2. Fetch posts for each topic ─────────────────────────────────────
    for i, topic in enumerate(topics_meta):
        topic_id = topic["id"]
        topic_file = topics_dir / f"{topic_id}.json"

        if topic_file.exists():
            continue  # already cached

        print(f"    [{cat_slug}] ({i+1}/{len(topics_meta)}) Fetching topic {topic_id} …")
        posts = fetch_all_posts_for_topic(topic_id)
        with open(topic_file, "w", encoding="utf-8") as f:
            json.dump(posts, f, indent=2)

    print(f"  [{cat_slug}] Done. {len(topics_meta)} topics cached.\n")


def main():
    print("=== Discourse Scraper ===")
    print(f"Output directory: {DATA_DIR}\n")

    for cat_slug in CATEGORIES:
        print(f"Category: {cat_slug}")
        scrape_category(cat_slug)

    print("All categories scraped successfully!")


if __name__ == "__main__":
    main()
