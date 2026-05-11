"""
scraper_parallel.py
===================
Parallel version of scraper.py.
Uses ThreadPoolExecutor to fetch 20-30 topics at once instead of one by one.

Phase 1 : All 14 categories → collect solved topic list (sequential per category,
          all 14 run concurrently).
Phase 2 : All discovered topics → fetch full post data (25 workers, global
          semaphore keeps total in-flight requests ≤ MAX_WORKERS).

Run:  python scraper_parallel.py
"""

import json
import time
import threading
import random
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

BASE_URL = "https://discourse.onlinedegree.iitm.ac.in"

# ── Authentication ──────────────────────────────────────────────────────────────

DISCOURSE_SESSION = "..."
DISCOURSE_T = "..."

_COOKIE = f"_forum_session={DISCOURSE_SESSION}; _t={DISCOURSE_T}"

HEADERS = {
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0 (compatible; TDS-Scraper-Parallel/1.0)",
    "Cookie": _COOKIE,
}

# ── Tuning ──────────────────────────────────────────────────────────────────────
MAX_WORKERS = 25          # concurrent topic-fetch threads
MAX_RETRIES = 5
BASE_BACKOFF = 3          # seconds (exponential + jitter)

# ── Paths ───────────────────────────────────────────────────────────────────────
SCRIPT_DIR = Path(__file__).parent
DATA_DIR = SCRIPT_DIR / "data"

# ── Categories ──────────────────────────────────────────────────────────────────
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

# ── Thread-safe print ───────────────────────────────────────────────────────────
_print_lock = threading.Lock()

def tprint(*args, **kwargs):
    with _print_lock:
        print(*args, **kwargs)


# ── HTTP helper ─────────────────────────────────────────────────────────────────

def get_json(url: str, params: dict = None, session: requests.Session = None) -> dict | None:
    """GET with exponential back-off + jitter. Thread-safe."""
    requester = session or requests
    for attempt in range(MAX_RETRIES):
        try:
            resp = requester.get(url, headers=HEADERS, params=params, timeout=30)
            if resp.status_code == 200:
                return resp.json()
            if resp.status_code == 429:
                wait = BASE_BACKOFF * (2 ** attempt) + random.uniform(0, 2)
                tprint(f"  [429] rate-limited → sleeping {wait:.1f}s  ({url})")
                time.sleep(wait)
                continue
            tprint(f"  [HTTP {resp.status_code}] {url}")
            return None
        except requests.RequestException as exc:
            wait = BASE_BACKOFF * (attempt + 1)
            tprint(f"  [ERR] {exc} — retry {attempt+1}/{MAX_RETRIES} in {wait}s")
            time.sleep(wait)
    return None


# ── Phase 1: topic list per category (sequential pagination, parallel across cats) ──

def fetch_topic_list_for_category(cat_slug: str) -> list[dict]:
    """Collect all solved topic stubs for one category (sequential pages)."""
    meta_file = DATA_DIR / cat_slug / "topics_meta.json"
    if meta_file.exists():
        tprint(f"  [{cat_slug}] ✓ topic list already cached ({meta_file})")
        with open(meta_file, "r", encoding="utf-8") as f:
            return json.load(f)

    topics: list[dict] = []
    page = 0
    with requests.Session() as sess:
        while True:
            data = get_json(
                f"{BASE_URL}/filter.json",
                params={"q": f"category:{cat_slug} status:solved", "page": page},
                session=sess,
            )
            if not data:
                tprint(f"  [{cat_slug}] ✗ page {page} failed/empty — stopping")
                break
            batch = data.get("topic_list", {}).get("topics", [])
            if not batch:
                tprint(f"  [{cat_slug}] ✓ no more topics at page {page}")
                break
            topics.extend(batch)
            tprint(f"  [{cat_slug}] page {page}: +{len(batch)} (total {len(topics)})")
            page += 1
            time.sleep(0.3)   # light courtesy delay per page within one thread

    (DATA_DIR / cat_slug / "topics").mkdir(parents=True, exist_ok=True)
    with open(meta_file, "w", encoding="utf-8") as f:
        json.dump(topics, f, indent=2)
    tprint(f"  [{cat_slug}] saved {len(topics)} topics → {meta_file}")
    return topics


# ── Phase 2: fetch posts for one topic ─────────────────────────────────────────

def fetch_topic_posts(cat_slug: str, topic_id: int, session: requests.Session) -> list[dict]:
    """Fetch ALL posts for a topic, paging through post_stream."""
    posts: list[dict] = []
    page = 1
    while True:
        data = get_json(f"{BASE_URL}/t/{topic_id}.json", params={"page": page}, session=session)
        if not data:
            break
        post_stream = data.get("post_stream", {})
        batch = post_stream.get("posts", [])
        if not batch:
            break
        posts.extend(batch)

        # Are all stream IDs covered?
        stream_ids = set(post_stream.get("stream", []))
        fetched_ids = {p["id"] for p in posts}
        if not (stream_ids - fetched_ids):
            break
        page += 1
        if page > 50:
            break
    return posts


def fetch_and_save_topic(cat_slug: str, topic_id: int) -> str:
    """Worker function: fetch + save one topic. Returns a status string."""
    topic_file = DATA_DIR / cat_slug / "topics" / f"{topic_id}.json"
    if topic_file.exists():
        return f"[{cat_slug}/{topic_id}] already cached — skip"

    with requests.Session() as sess:
        posts = fetch_topic_posts(cat_slug, topic_id, sess)

    with open(topic_file, "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2)

    return f"[{cat_slug}/{topic_id}] saved {len(posts)} posts"


# ── Orchestrator ────────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print("  Discourse Parallel Scraper")
    print(f"  Workers: {MAX_WORKERS}  |  Output: {DATA_DIR}")
    print("=" * 60)

    # ── Phase 1: collect topic lists for all 14 categories in parallel ──────
    print("\n[Phase 1] Collecting solved topic lists (all categories in parallel) …\n")
    all_topics: dict[str, list[dict]] = {}   # cat_slug → topic list

    with ThreadPoolExecutor(max_workers=14) as pool:
        futures = {pool.submit(fetch_topic_list_for_category, slug): slug
                   for slug in CATEGORIES}
        for fut in as_completed(futures):
            slug = futures[fut]
            try:
                all_topics[slug] = fut.result()
            except Exception as exc:
                tprint(f"  [{slug}] ERROR in Phase 1: {exc}")
                all_topics[slug] = []

    total_topics = sum(len(v) for v in all_topics.values())
    print(f"\n[Phase 1] Done — {total_topics} solved topics across {len(CATEGORIES)} categories.\n")

    # ── Phase 2: fetch every topic's posts in parallel ───────────────────────
    print(f"[Phase 2] Fetching post data ({MAX_WORKERS} workers) …\n")

    # Build a flat work list, skipping already-cached topics
    work: list[tuple[str, int]] = []
    for slug, topics in all_topics.items():
        for t in topics:
            topic_id = t["id"]
            topic_file = DATA_DIR / slug / "topics" / f"{topic_id}.json"
            if not topic_file.exists():
                work.append((slug, topic_id))

    tprint(f"  {len(work)} topics to fetch (already-cached topics skipped).")

    done = 0
    errors = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(fetch_and_save_topic, slug, tid): (slug, tid)
                   for slug, tid in work}
        for fut in as_completed(futures):
            slug, tid = futures[fut]
            done += 1
            try:
                msg = fut.result()
                if done % 50 == 0 or done == len(work):
                    tprint(f"  [{done}/{len(work)}] {msg}")
            except Exception as exc:
                errors += 1
                tprint(f"  [{done}/{len(work)}] ERROR [{slug}/{tid}]: {exc}")

    print(f"\n[Phase 2] Done — {done} topics processed, {errors} errors.\n")
    print("All done! Run  python answers.py  to compute the 50 answers.")


if __name__ == "__main__":
    main()
