#!/usr/bin/env python3
"""Scan media/neil and media/noneil and write media-list.js for the game.
Run from the project folder after adding or removing photos/videos:
    python3 build-media-list.py
"""
import json, pathlib
EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".mp4", ".webm", ".mov", ".m4v"}
root = pathlib.Path(__file__).parent
def scan(folder):
    d = root / "media" / folder
    return sorted(f"media/{folder}/{p.name}" for p in d.glob("*") if p.suffix.lower() in EXT) if d.is_dir() else []
data = {"neil": scan("neil"), "noneil": scan("noneil")}
(root / "media-list.js").write_text("window.MEDIA_LIST = " + json.dumps(data, indent=2) + ";\n")
print(f"{len(data['neil'])} Neil files, {len(data['noneil'])} No Neil files -> media-list.js")
