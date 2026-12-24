# Run from the project folder (next to index.html):  python check_assets.py
import os, re

html = open("index.html", encoding="utf-8").read()
items = re.findall(r'\["([^"]+)","\([^"]*\)",\d{4}(?:,"([^"]*)")?', html)

def exists_exact(path):  # case-sensitive, like a Linux server
    cur = "."
    for part in path.split("/"):
        if not os.path.isdir(cur) or part not in os.listdir(cur):
            return False
        cur = os.path.join(cur, part)
    return True

print("--- Missing or broken videos ---")
for title, other in items:
    if other.startswith(("yt:", "vimeo:")):
        continue
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    path = other or f"assets/work/{slug}.mp4"
    if not exists_exact(path):
        print("MISSING   ", path)
    elif os.path.getsize(path) < 2000:
        print("TOO SMALL ", path, "(Git LFS pointer or broken file?)")
    elif os.path.getsize(path) > 100 * 1024 * 1024:
        print("OVER 100MB", path)

print("--- Images over 300 KB ---")
for root, _, files in os.walk("assets"):
    for f in files:
        p = os.path.join(root, f)
        if f.lower().endswith((".jpg", ".jpeg", ".png")) and os.path.getsize(p) > 300 * 1024:
            print(f"{os.path.getsize(p) // 1024:>7} KB  {p}")
