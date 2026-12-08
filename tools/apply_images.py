"""Place images chosen in the phone editor into their slots before the site is built.

The editor (Pages CMS) uploads photos to docs/images/uploads/ and records which
photo belongs to which slot in wiki-images.yml. This script converts each chosen
photo to PNG, shrinks it to a sensible size, and writes it over that slot's
placeholder. It runs on GitHub during every publish; the repository itself is
not changed.
"""
import json
import os
import sys

import yaml
from PIL import Image, ImageOps

try:  # iPhone photos (HEIC)
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOADS = os.path.join(REPO, "docs", "images", "uploads")
MAX_SIDE = 1400


def find_upload(value):
    """Return the uploaded file a slot value points to, or None."""
    name = os.path.basename(str(value).strip())
    if not name:
        return None
    path = os.path.join(UPLOADS, name)
    if os.path.isfile(path):
        return path
    lower = name.lower()  # tolerate case differences
    for f in os.listdir(UPLOADS) if os.path.isdir(UPLOADS) else []:
        if f.lower() == lower:
            return os.path.join(UPLOADS, f)
    return None


def main():
    slots = json.load(open(os.path.join(REPO, "tools", "image_slots.json")))
    data_path = os.path.join(REPO, "wiki-images.yml")
    data = (yaml.safe_load(open(data_path)) or {}) if os.path.exists(data_path) else {}

    placed = missing = 0
    for group, info in slots.items():
        chosen = data.get(group) or {}
        for slot in info["slots"]:
            value = chosen.get(slot["key"])
            if not value:
                continue
            src = find_upload(value)
            label = f'{info["label"]} > {slot["label"]}'
            if not src:
                print(f"WARNING: {label}: uploaded file '{value}' not found; keeping placeholder")
                missing += 1
                continue
            try:
                im = Image.open(src)
                im = ImageOps.exif_transpose(im)  # respect phone rotation
                if im.mode not in ("RGB", "RGBA"):
                    im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
                im.thumbnail((MAX_SIDE, MAX_SIDE))
                im.save(os.path.join(REPO, slot["path"]), "PNG", optimize=True)
                placed += 1
                print(f"Placed {label}")
            except Exception as exc:  # a bad file should not stop the whole site
                print(f"WARNING: {label}: could not read '{value}' ({exc}); keeping placeholder")
                missing += 1
    print(f"Images placed: {placed}. Problems: {missing}.")


if __name__ == "__main__":
    sys.exit(main())
