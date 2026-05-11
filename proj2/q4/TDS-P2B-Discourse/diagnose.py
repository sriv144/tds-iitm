"""
Deep diagnostic for the 9 wrong tasks.
Tries multiple interpretations and prints results.
"""
import json, pathlib
from datetime import datetime, timezone
from collections import defaultdict

DATA = pathlib.Path(r'd:\IITM\TDS\Project_2\discourse_tasks_q4\data')

def parse_dt(s):
    s = s.rstrip('Z')
    if '.' in s: s = s[:26]
    try: dt = datetime.fromisoformat(s)
    except: dt = datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')
    if dt.tzinfo is None: dt = dt.replace(tzinfo=timezone.utc)
    return dt

def get_likes(post):
    for a in post.get('actions_summary', []):
        if a.get('id') == 2:
            return a.get('count', 0)
    return 0

def get_tag_names(topic):
    raw = topic.get('tags', [])
    names = []
    for t in raw:
        if isinstance(t, dict):
            names.append(t.get('name','').lower())
        else:
            names.append(str(t).lower())
    return names

def load_meta(slug):
    f = DATA / slug / 'topics_meta.json'
    return json.loads(f.read_text()) if f.exists() else []

def load_posts(slug, tid):
    f = DATA / slug / 'topics' / f'{tid}.json'
    return json.loads(f.read_text()) if f.exists() else []

def dt_range(y1,m1,d1, y2,m2,d2):
    return datetime(y1,m1,d1,tzinfo=timezone.utc), datetime(y2,m2,d2,23,59,59,tzinfo=timezone.utc)

print("=" * 65)
print("DIAGNOSTIC: 9 wrong tasks")
print("=" * 65)

# ── Tasks 4, 5, 7: unique_creators sc-kb ─────────────────────────────
print("\n[Tasks 4, 5, 7] unique_creators — sc-kb")
sc_meta = load_meta('sc-kb')
ranges = {
    'task4 (Apr-Dec 2025)': dt_range(2025,4,1, 2025,12,31),
    'task5 (Jan-Dec 2025)': dt_range(2025,1,1, 2025,12,31),
    'task7 (Jul-Sep 2025)': dt_range(2025,7,1, 2025,9,30),
}
for label, (s, e) in ranges.items():
    topics_in_range = [t for t in sc_meta if s <= parse_dt(t['created_at']) <= e]
    # Approach A: load post files for OP username
    users_a = set()
    no_file = 0
    no_op = 0
    for t in topics_in_range:
        posts = load_posts('sc-kb', t['id'])
        if not posts:
            no_file += 1
            continue
        op = next((p['username'] for p in posts if p.get('post_number') == 1), None)
        if op:
            users_a.add(op.lower())
        else:
            no_op += 1

    print(f"  {label}:")
    print(f"    Topics in range: {len(topics_in_range)}")
    print(f"    Missing post files: {no_file}")
    print(f"    Topics with no post_number=1: {no_op}")
    print(f"    Approach A (load posts, get OP username): {len(users_a)}")

# ── Task 11: tag_count python-kb ──────────────────────────────────────
print("\n[Task 11] tag_count 'foundation-level' — python-kb")
py_meta = load_meta('python-kb')
s11, e11 = dt_range(2025,1,1, 2025,9,30)
topics_in_range = [t for t in py_meta if s11 <= parse_dt(t['created_at']) <= e11]
count_fl = sum(1 for t in topics_in_range if 'foundation-level' in get_tag_names(t))
print(f"  Total python-kb topics: {len(py_meta)}")
print(f"  Topics in Jan-Sep 2025: {len(topics_in_range)}")
print(f"  Tagged 'foundation-level': {count_fl}")
# Also show some sample tags
sample_tags = []
for t in topics_in_range[:5]:
    sample_tags.append((t['title'][:50], get_tag_names(t)))
print("  Sample tags from first 5 in-range topics:")
for title, tags in sample_tags:
    print(f"    {title!r}: {tags}")

# ── Tasks 23, 26: total_posts stats2-kb ──────────────────────────────
print("\n[Tasks 23, 26] total_posts — stats2-kb")
s2_meta = load_meta('stats2-kb')
for label, (s, e) in [
    ('task23 (Apr-Jun 2025)', dt_range(2025,4,1, 2025,6,30)),
    ('task26 (Jan-Apr 2026)', dt_range(2026,1,1, 2026,4,30)),
]:
    # Method A: topics created in range, count ALL their posts
    count_a = 0
    topics_in_range = [t for t in s2_meta if s <= parse_dt(t['created_at']) <= e]
    for t in topics_in_range:
        count_a += len(load_posts('stats2-kb', t['id']))

    # Method B: ALL topics, count posts whose created_at is in range
    count_b = 0
    for t in s2_meta:
        for p in load_posts('stats2-kb', t['id']):
            if s <= parse_dt(p['created_at']) <= e:
                count_b += 1

    print(f"  {label}:")
    print(f"    Topics in range: {len(topics_in_range)}")
    print(f"    Method A (topic.created_at filter, all posts): {count_a}")
    print(f"    Method B (post.created_at filter):             {count_b}")

# ── Tasks 29, 43, 44: aggregate_likes ────────────────────────────────
print("\n[Tasks 29, 43, 44] aggregate_likes")
for slug, label_s, (s, e) in [
    ('mlt-kb', 'task29 (Jul-Sep 2025)', dt_range(2025,7,1, 2025,9,30)),
    ('java-kb', 'task43 (Jul-Sep 2025)', dt_range(2025,7,1, 2025,9,30)),
    ('java-kb', 'task44 (Oct-Dec 2025)', dt_range(2025,10,1, 2025,12,31)),
]:
    meta = load_meta(slug)
    topics_in_range = [t for t in meta if s <= parse_dt(t['created_at']) <= e]

    # Method A: topic in range, sum all post likes
    likes_a = 0
    for t in topics_in_range:
        for p in load_posts(slug, t['id']):
            likes_a += get_likes(p)

    # Method B: all topics, sum likes for posts whose created_at in range
    likes_b = 0
    for t in meta:
        for p in load_posts(slug, t['id']):
            if s <= parse_dt(p['created_at']) <= e:
                likes_b += get_likes(p)

    print(f"  {label_s} ({slug}):")
    print(f"    Topics in range: {len(topics_in_range)}")
    print(f"    Method A (topic.created_at): {likes_a}")
    print(f"    Method B (post.created_at):  {likes_b}")
