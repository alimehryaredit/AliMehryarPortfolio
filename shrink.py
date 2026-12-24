import os, shutil
from PIL import Image, ImageOps

if not os.path.exists("assets_backup"):
    shutil.copytree("assets", "assets_backup")

for root, _, files in os.walk("assets"):
    for f in files:
        p = os.path.join(root, f)
        if not f.lower().endswith((".jpg", ".jpeg")) or os.path.getsize(p) <= 300 * 1024:
            continue
        width = 800 if "work" in root.split(os.sep) else 900 if "-mobile" in f else 1920
        img = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        img.thumbnail((width, 10000))
        img.save(p, "JPEG", quality=80, optimize=True, progressive=True)
        print(f, os.path.getsize(p) // 1024, "KB")