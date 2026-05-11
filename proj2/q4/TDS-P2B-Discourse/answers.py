"""
answers.py
==========
Reads the locally cached Discourse data (produced by scraper.py) and answers
all 50 tasks, writing the results to answers.json.

Run:  python answers.py
"""

import json
from datetime import datetime, timezone
from pathlib import Path
from collections import defaultdict

# ── Paths ──────────────────────────────────────────────────────────────────────
SCRIPT_DIR = Path(__file__).parent
DATA_DIR = SCRIPT_DIR / "data"

# ── Category slug mapping ──────────────────────────────────────────────────────
CAT = {
    "System Commands":                          "sc-kb",
    "Programming in Python":                    "python-kb",
    "Machine Learning Practices":               "mlp-kb",
    "Statistics for Data Science II":           "stats2-kb",
    "Machine Learning Techniques":              "mlt-kb",
    "Database Management Systems":              "dbms-kb",
    "Tools in Data Science":                    "tds-kb",
    "Modern Application Development I":         "mad1-kb",
    "Mathematics for Data Science II":          "maths2-kb",
    "Programming Concepts using Java":          "java-kb",
    "Machine Learning Foundations":             "mlf-kb",
    "Programming, Data Structures and Algorithms": "pdsa-kb",
    "Modern Application Development II":        "mad2-kb",
    "English II":                               "english2-kb",
}


# ── Helper functions ───────────────────────────────────────────────────────────

def parse_dt(dt_str: str) -> datetime:
    """Parse ISO-8601 datetime string into UTC datetime."""
    dt_str = dt_str.rstrip("Z")
    if "." in dt_str:
        dt_str = dt_str[:26]  # truncate microseconds if too long
    try:
        dt = datetime.fromisoformat(dt_str)
    except ValueError:
        dt = datetime.strptime(dt_str[:19], "%Y-%m-%dT%H:%M:%S")
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def make_date(year: int, month: int, day: int, end: bool = False) -> datetime:
    """Create a UTC date boundary (start of day or end of day 23:59:59)."""
    if end:
        return datetime(year, month, day, 23, 59, 59, tzinfo=timezone.utc)
    return datetime(year, month, day, 0, 0, 0, tzinfo=timezone.utc)


def get_likes(post: dict) -> int:
    """Extract like count (action id=2) from a post's actions_summary."""
    for action in post.get("actions_summary", []):
        if action.get("id") == 2:
            return action.get("count", 0)
    return 0


def load_topics_meta(cat_slug: str) -> list[dict]:
    meta_file = DATA_DIR / cat_slug / "topics_meta.json"
    if not meta_file.exists():
        print(f"WARNING: No meta file for {cat_slug}")
        return []
    with open(meta_file, "r", encoding="utf-8") as f:
        return json.load(f)


def load_posts(cat_slug: str, topic_id: int) -> list[dict]:
    topic_file = DATA_DIR / cat_slug / "topics" / f"{topic_id}.json"
    if not topic_file.exists():
        return []
    with open(topic_file, "r", encoding="utf-8") as f:
        return json.load(f)


def get_topic_created_at(topic: dict) -> datetime:
    """Return topic's created_at as aware datetime."""
    return parse_dt(topic["created_at"])


def topic_in_range(topic: dict, start: datetime, end: datetime) -> bool:
    dt = get_topic_created_at(topic)
    return start <= dt <= end


# ── Task-type helpers ──────────────────────────────────────────────────────────

def accepted_post_id(cat_name: str, topic_title: str) -> str:
    """Return the post ID of the accepted answer in the named topic."""
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    # Find matching topic (case-insensitive title match)
    candidates = [t for t in topics if t.get("title", "").strip().lower() == topic_title.strip().lower()]
    if not candidates:
        # fuzzy: try contains
        candidates = [t for t in topics if topic_title.strip().lower() in t.get("title", "").strip().lower()]

    for topic in candidates:
        posts = load_posts(slug, topic["id"])
        for post in posts:
            if post.get("accepted_answer"):
                return str(post["id"])

    return "NOT_FOUND"


def accepted_post_id_by_id(cat_name: str, topic_id: int) -> str:
    """Return the accepted answer post ID given a topic id directly."""
    slug = CAT[cat_name]
    posts = load_posts(slug, topic_id)
    for post in posts:
        if post.get("accepted_answer"):
            return str(post["id"])
    return "NOT_FOUND"


def find_topic(cat_name: str, title: str, poster: str = None, year: int = None,
               month: int = None, day: int = None) -> dict | None:
    """Find a specific topic by title (and optionally poster/date)."""
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    title_lower = title.strip().lower()
    candidates = [t for t in topics if t.get("title", "").strip().lower() == title_lower]

    if not candidates:
        candidates = [t for t in topics if title_lower in t.get("title", "").strip().lower()]

    if not candidates:
        return None

    if len(candidates) == 1:
        return candidates[0]

    # If multiple matches, filter further by poster
    if poster:
        filtered = [t for t in candidates if t.get("last_poster_username", "").lower() == poster.lower()
                    or t.get("posters", [{}])[0].get("user_id") is not None]
        # Also check original poster (first poster in posters list is usually the OP)
        if filtered:
            candidates = filtered

    # Filter by year/month/day if supplied
    if year:
        dt_candidates = []
        for t in candidates:
            dt = get_topic_created_at(t)
            if dt.year == year:
                if month and dt.month != month:
                    continue
                if day and dt.day != day:
                    continue
                dt_candidates.append(t)
        if dt_candidates:
            return dt_candidates[0]

    return candidates[0]


def reply_count_compound(cat_name: str, topic_title: str, cutoff: datetime = None) -> str:
    """Return '<reply_count>-<latest_reply_post_id>'."""
    topic = find_topic(cat_name, topic_title)
    if not topic:
        return "NOT_FOUND"

    slug = CAT[cat_name]
    posts = load_posts(slug, topic["id"])

    if cutoff is None:
        cutoff = datetime(2026, 12, 31, 23, 59, 59, tzinfo=timezone.utc)

    # Replies = post_number > 1, created before cutoff
    replies = [p for p in posts if p.get("post_number", 1) > 1 and parse_dt(p["created_at"]) <= cutoff]

    if not replies:
        return f"0-{posts[0]['id'] if posts else 0}"

    reply_count = len(replies)
    latest = max(replies, key=lambda p: parse_dt(p["created_at"]))
    return f"{reply_count}-{latest['id']}"


def _build_userid_map(slug: str) -> dict:
    """Build {user_id: username} from all cached post files for a category."""
    uid_map: dict[int, str] = {}
    topics_dir = DATA_DIR / slug / "topics"
    if not topics_dir.exists():
        return uid_map
    for fpath in topics_dir.glob("*.json"):
        try:
            posts = json.loads(fpath.read_text(encoding="utf-8"))
            for p in posts:
                uid = p.get("user_id") or p.get("id")
                uname = p.get("username", "")
                if uid and uname:
                    uid_map[uid] = uname
        except Exception:
            pass
    return uid_map


def unique_creators(cat_name: str, start: datetime, end: datetime) -> str:
    """Count unique OP usernames among topics created in [start, end].
    Falls back to a user_id→username map for topics whose post file is missing.
    """
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    # Build user_id → username map upfront for fallback
    uid_map = _build_userid_map(slug)

    users = set()
    for topic in topics:
        if not topic_in_range(topic, start, end):
            continue

        posts = load_posts(slug, topic["id"])
        op = next((p["username"] for p in posts if p.get("post_number") == 1), None)

        if not op:
            # Fallback: find OP's user_id from posters list (description = 'Original Poster')
            for poster in topic.get("posters", []):
                if "original poster" in poster.get("description", "").lower():
                    uid = poster.get("user_id")
                    if uid and uid in uid_map:
                        op = uid_map[uid]
                    break

        if op:
            users.add(op.lower())

    return str(len(users))


def tag_count(cat_name: str, tag: str, start: datetime, end: datetime) -> str:
    """Count solved topics tagged with 'tag' created in [start, end]."""
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    count = 0
    for topic in topics:
        if not topic_in_range(topic, start, end):
            continue
        raw_tags = topic.get("tags", [])
        tags = [
            (t["name"] if isinstance(t, dict) else t).lower()
            for t in raw_tags
        ]
        if tag.lower() in tags:
            count += 1

    return str(count)


def top_liked_user(cat_name: str, start: datetime, end: datetime) -> str:
    """Username with the most total likes across all posts in topics in [start, end]."""
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    likes_per_user: dict[str, int] = defaultdict(int)
    for topic in topics:
        if not topic_in_range(topic, start, end):
            continue
        posts = load_posts(slug, topic["id"])
        for post in posts:
            uname = post.get("username", "")
            likes_per_user[uname] += get_likes(post)

    if not likes_per_user:
        return "NOT_FOUND"

    top = max(likes_per_user, key=lambda u: likes_per_user[u])
    return top


def aggregate_likes(cat_name: str, start: datetime, end: datetime) -> str:
    """Total likes on posts whose own created_at falls in [start, end],
    across ALL solved topics in the category.
    """
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    total = 0
    for topic in topics:
        posts = load_posts(slug, topic["id"])
        for post in posts:
            if start <= parse_dt(post["created_at"]) <= end:
                total += get_likes(post)

    return str(total)


def total_posts(cat_name: str, start: datetime, end: datetime) -> str:
    """Total posts whose own created_at falls in [start, end],
    across ALL solved topics in the category.
    """
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    count = 0
    for topic in topics:
        posts = load_posts(slug, topic["id"])
        for post in posts:
            if start <= parse_dt(post["created_at"]) <= end:
                count += 1

    return str(count)


def top_answer_author(cat_name: str, start: datetime, end: datetime) -> str:
    """Username with the most accepted answers in topics created in [start, end]."""
    slug = CAT[cat_name]
    topics = load_topics_meta(slug)

    counts: dict[str, int] = defaultdict(int)
    for topic in topics:
        if not topic_in_range(topic, start, end):
            continue
        posts = load_posts(slug, topic["id"])
        for post in posts:
            if post.get("accepted_answer"):
                counts[post.get("username", "")] += 1

    if not counts:
        return "NOT_FOUND"

    return max(counts, key=lambda u: counts[u])


# ── Main: compute all 50 answers ───────────────────────────────────────────────

def compute_answers() -> dict:
    answers = {}

    # ── Task 1 ────────────────────────────────────────────────────────────
    # SC: accepted post id, "Can't modify script.sh file for BPT3", 25f2005088, 2026-03-21
    answers["task1"] = accepted_post_id(
        "System Commands", "Can't modify script.sh file for BPT3")

    # ── Task 2 ────────────────────────────────────────────────────────────
    # SC: accepted post id, "SC OPPE helper commands", Uniqueorbi, 2025-12-05
    answers["task2"] = accepted_post_id(
        "System Commands", "SC OPPE helper commands")

    # ── Task 3 ────────────────────────────────────────────────────────────
    # SC: accepted post id, "Query about Re OPPE", Achyut_K_Sharma, 2025-12-06
    answers["task3"] = accepted_post_id(
        "System Commands", "Query about Re OPPE")

    # ── Task 4 ────────────────────────────────────────────────────────────
    # SC: unique creators, 2025-04-01 to 2025-12-31
    answers["task4"] = unique_creators(
        "System Commands",
        make_date(2025, 4, 1), make_date(2025, 12, 31, end=True))

    # ── Task 5 ────────────────────────────────────────────────────────────
    # SC: unique creators, 2025-01-01 to 2025-12-31
    answers["task5"] = unique_creators(
        "System Commands",
        make_date(2025, 1, 1), make_date(2025, 12, 31, end=True))

    # ── Task 6 ────────────────────────────────────────────────────────────
    # SC: reply count compound, "ET doubt - syllabus", Vigneshwar_2006, 2025-12-16
    answers["task6"] = reply_count_compound(
        "System Commands", "ET doubt - syllabus")

    # ── Task 7 ────────────────────────────────────────────────────────────
    # SC: unique creators, 2025-07-01 to 2025-09-30
    answers["task7"] = unique_creators(
        "System Commands",
        make_date(2025, 7, 1), make_date(2025, 9, 30, end=True))

    # ── Task 8 ────────────────────────────────────────────────────────────
    # SC: reply count compound, "Clarification Regarding Environment Setup for System Commands Course"
    answers["task8"] = reply_count_compound(
        "System Commands",
        "Clarification Regarding Environment Setup for System Commands Course")

    # ── Task 9 ────────────────────────────────────────────────────────────
    # SC: accepted post id, "Oppe exam link", 24f2000759, 2025-12-06
    answers["task9"] = accepted_post_id(
        "System Commands", "Oppe exam link")

    # ── Task 10 ───────────────────────────────────────────────────────────
    # SC: accepted post id, "Not able to acces VM", 21f3001312, 2025-07-18
    answers["task10"] = accepted_post_id(
        "System Commands", "Not able to acces VM")

    # ── Task 11 ───────────────────────────────────────────────────────────
    # Python: tag count, 'foundation-level', 2025-01-01 to 2025-09-30
    answers["task11"] = tag_count(
        "Programming in Python", "foundation-level",
        make_date(2025, 1, 1), make_date(2025, 9, 30, end=True))

    # ── Task 12 ───────────────────────────────────────────────────────────
    # Python: reply count compound, "OPPE-1 Exam link?"
    answers["task12"] = reply_count_compound(
        "Programming in Python", "OPPE-1 Exam link?")

    # ── Task 13 ───────────────────────────────────────────────────────────
    # Python: accepted post id, "When can i see he OPPe1 test results?"
    answers["task13"] = accepted_post_id(
        "Programming in Python", "When can i see he OPPe1 test results?")

    # ── Task 14 ───────────────────────────────────────────────────────────
    # Python: top liked user, 2025-01-01 to 2025-09-30
    answers["task14"] = top_liked_user(
        "Programming in Python",
        make_date(2025, 1, 1), make_date(2025, 9, 30, end=True))

    # ── Task 15 ───────────────────────────────────────────────────────────
    # Python: accepted post id, "How much marks will we get for passsing 3/4 public cases..."
    answers["task15"] = accepted_post_id(
        "Programming in Python",
        "How much marks will we get for passsing 3/4 public cases and failing in privates case or if i passed 1 private case in a 20 marks question?")

    # ── Task 16 ───────────────────────────────────────────────────────────
    # Python: accepted post id, "Ga2, q29"
    answers["task16"] = accepted_post_id(
        "Programming in Python", "Ga2, q29")

    # ── Task 17 ───────────────────────────────────────────────────────────
    # Python: top liked user, 2025-07-01 to 2025-09-30
    answers["task17"] = top_liked_user(
        "Programming in Python",
        make_date(2025, 7, 1), make_date(2025, 9, 30, end=True))

    # ── Task 18 ───────────────────────────────────────────────────────────
    # MLP: accepted post id, "OPPE instructions doubt"
    answers["task18"] = accepted_post_id(
        "Machine Learning Practices", "OPPE instructions doubt")

    # ── Task 19 ───────────────────────────────────────────────────────────
    # MLP: aggregate likes, 2025-04-01 to 2025-06-30
    answers["task19"] = aggregate_likes(
        "Machine Learning Practices",
        make_date(2025, 4, 1), make_date(2025, 6, 30, end=True))

    # ── Task 20 ───────────────────────────────────────────────────────────
    # MLP: reply count compound, "Oppe 1 syllabus - mlp"
    answers["task20"] = reply_count_compound(
        "Machine Learning Practices", "Oppe 1 syllabus - mlp")

    # ── Task 21 ───────────────────────────────────────────────────────────
    # MLP: accepted post id, "MLP Re OPPE"
    answers["task21"] = accepted_post_id(
        "Machine Learning Practices", "MLP Re OPPE")

    # ── Task 22 ───────────────────────────────────────────────────────────
    # MLP: reply count compound, "MLP OPPE 1 FAQs"
    answers["task22"] = reply_count_compound(
        "Machine Learning Practices", "MLP OPPE 1 FAQs")

    # ── Task 23 ───────────────────────────────────────────────────────────
    # Stats2: total posts, 2025-04-01 to 2025-06-30
    answers["task23"] = total_posts(
        "Statistics for Data Science II",
        make_date(2025, 4, 1), make_date(2025, 6, 30, end=True))

    # ── Task 24 ───────────────────────────────────────────────────────────
    # Stats2: accepted post id, "Request for Consideration of Marks for Question 12 - End Term Exam"
    answers["task24"] = accepted_post_id(
        "Statistics for Data Science II",
        "Request for Consideration of Marks for Question 12 - End Term Exam")

    # ── Task 25 ───────────────────────────────────────────────────────────
    # Stats2: accepted post id, "Change Wrong Peer Review grades on Extra Activity 2"
    answers["task25"] = accepted_post_id(
        "Statistics for Data Science II",
        "Change Wrong Peer Review grades on Extra Activity 2")

    # ── Task 26 ───────────────────────────────────────────────────────────
    # Stats2: total posts, 2026-01-01 to 2026-04-30
    answers["task26"] = total_posts(
        "Statistics for Data Science II",
        make_date(2026, 1, 1), make_date(2026, 4, 30, end=True))

    # ── Task 27 ───────────────────────────────────────────────────────────
    # MLT: reply count compound, "Week 9 Programming Assignment due date passed before GA"
    answers["task27"] = reply_count_compound(
        "Machine Learning Techniques",
        "Week 9 Programming Assignment due date passed before GA")

    # ── Task 28 ───────────────────────────────────────────────────────────
    # MLT: reply count compound, "Doubt in MLT Week 1 Programming Assignment Q5"
    answers["task28"] = reply_count_compound(
        "Machine Learning Techniques",
        "Doubt in MLT Week 1 Programming Assignment Q5")

    # ── Task 29 ───────────────────────────────────────────────────────────
    # MLT: aggregate likes, 2025-07-01 to 2025-09-30
    answers["task29"] = aggregate_likes(
        "Machine Learning Techniques",
        make_date(2025, 7, 1), make_date(2025, 9, 30, end=True))

    # ── Task 30 ───────────────────────────────────────────────────────────
    # MLT: reply count compound, "MLT Sessions"
    answers["task30"] = reply_count_compound(
        "Machine Learning Techniques", "MLT Sessions")

    # ── Task 31 ───────────────────────────────────────────────────────────
    # DBMS: accepted post id, "Dbms pyq Dec2023"
    answers["task31"] = accepted_post_id(
        "Database Management Systems", "Dbms pyq Dec2023")

    # ── Task 32 ───────────────────────────────────────────────────────────
    # DBMS: top answer author, 2025-01-01 to 2025-06-30
    answers["task32"] = top_answer_author(
        "Database Management Systems",
        make_date(2025, 1, 1), make_date(2025, 6, 30, end=True))

    # ── Task 33 ───────────────────────────────────────────────────────────
    # DBMS: accepted post id, "Doubt regarding SQL Query Graded Assignment"
    answers["task33"] = accepted_post_id(
        "Database Management Systems",
        "Doubt regarding SQL Query Graded Assignment")

    # ── Task 34 ───────────────────────────────────────────────────────────
    # TDS: accepted post id, "GA1 Question 3"
    answers["task34"] = accepted_post_id(
        "Tools in Data Science", "GA1 Question 3")

    # ── Task 35 ───────────────────────────────────────────────────────────
    # TDS: reply count compound, "GA 6 released?"
    answers["task35"] = reply_count_compound(
        "Tools in Data Science", "GA 6 released?")

    # ── Task 36 ───────────────────────────────────────────────────────────
    # TDS: tag count, 'clarification', 2025-01-01 to 2025-06-30
    answers["task36"] = tag_count(
        "Tools in Data Science", "clarification",
        make_date(2025, 1, 1), make_date(2025, 6, 30, end=True))

    # ── Task 37 ───────────────────────────────────────────────────────────
    # MAD1: reply count compound, "Clarification needed on W3 LA"
    answers["task37"] = reply_count_compound(
        "Modern Application Development I", "Clarification needed on W3 LA")

    # ── Task 38 ───────────────────────────────────────────────────────────
    # MAD1: accepted post id, "Doubt in MADI MOCK Q13"
    answers["task38"] = accepted_post_id(
        "Modern Application Development I", "Doubt in MADI MOCK Q13")

    # ── Task 39 ───────────────────────────────────────────────────────────
    # MAD1: accepted post id, "Lab Assignment - Week 3 failing cases"
    answers["task39"] = accepted_post_id(
        "Modern Application Development I",
        "Lab Assignment - Week 3 failing cases")

    # ── Task 40 ───────────────────────────────────────────────────────────
    # Maths2: reply count compound, "Doubt on an answer , related to vector space"
    answers["task40"] = reply_count_compound(
        "Mathematics for Data Science II",
        "Doubt on an answer , related to vector space")

    # ── Task 41 ───────────────────────────────────────────────────────────
    # Maths2: accepted post id, "Maths 2 2.6 Q8"
    answers["task41"] = accepted_post_id(
        "Mathematics for Data Science II", "Maths 2 2.6 Q8")

    # ── Task 42 ───────────────────────────────────────────────────────────
    # Maths2: reply count compound, "Week 2 AQ2.5: Activity Questions - Question 10"
    answers["task42"] = reply_count_compound(
        "Mathematics for Data Science II",
        "Week 2 AQ2.5: Activity Questions - Question 10")

    # ── Task 43 ───────────────────────────────────────────────────────────
    # Java: aggregate likes, 2025-07-01 to 2025-09-30
    answers["task43"] = aggregate_likes(
        "Programming Concepts using Java",
        make_date(2025, 7, 1), make_date(2025, 9, 30, end=True))

    # ── Task 44 ───────────────────────────────────────────────────────────
    # Java: aggregate likes, 2025-10-01 to 2025-12-31
    answers["task44"] = aggregate_likes(
        "Programming Concepts using Java",
        make_date(2025, 10, 1), make_date(2025, 12, 31, end=True))

    # ── Task 45 ───────────────────────────────────────────────────────────
    # MLF: accepted post id, "Errors in Answer key of MLF weekly graded assignment"
    answers["task45"] = accepted_post_id(
        "Machine Learning Foundations",
        "Errors in Answer key of MLF weekly graded assignment")

    # ── Task 46 ───────────────────────────────────────────────────────────
    # MLF: accepted post id, "MLF PYQ Question Id : 640653566409"
    answers["task46"] = accepted_post_id(
        "Machine Learning Foundations",
        "MLF PYQ Question Id : 640653566409")

    # ── Task 47 ───────────────────────────────────────────────────────────
    # PDSA: accepted post id, "Mock Quiz 1 Doubt"
    answers["task47"] = accepted_post_id(
        "Programming, Data Structures and Algorithms", "Mock Quiz 1 Doubt")

    # ── Task 48 ───────────────────────────────────────────────────────────
    # PDSA: accepted post id, "PDSA - OPPE eligibility conditions are very harsh and unreasonable"
    answers["task48"] = accepted_post_id(
        "Programming, Data Structures and Algorithms",
        "PDSA - OPPE eligibility conditions are very harsh and unreasonable")

    # ── Task 49 ───────────────────────────────────────────────────────────
    # MAD2: accepted post id, "Why can I not solve Programming Assignment?..."
    answers["task49"] = accepted_post_id(
        "Modern Application Development II",
        "Why can I not solve Programming Assignment? If I click on the box where we can type code, It is Unresponsive")

    # ── Task 50 ───────────────────────────────────────────────────────────
    # English2: reply count compound, "Week 3 AQ. 3.4 question 4"
    answers["task50"] = reply_count_compound(
        "English II", "Week 3 AQ. 3.4 question 4")

    return answers


def main():
    print("=== Computing Answers ===")
    answers = compute_answers()

    out_file = SCRIPT_DIR / "answers.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(answers, f, indent=2)

    print(f"\nAnswers written to {out_file}")
    print("\nAll 50 answers:")
    for k, v in answers.items():
        print(f"  {k}: {v}")

    not_found = [k for k, v in answers.items() if "NOT_FOUND" in str(v)]
    if not_found:
        print(f"\nWARNING: {len(not_found)} tasks returned NOT_FOUND: {not_found}")
    else:
        print("\nAll tasks answered successfully!")


if __name__ == "__main__":
    main()
