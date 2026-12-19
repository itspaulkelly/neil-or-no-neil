#!/usr/bin/env python3
"""Resize unoptimised photos/videos for the game.

Put originals in   originals/neil/   and   originals/noneil/
Run:               python3 optimize-media.py
Results go to      media/neil/  and  media/noneil/   (then media-list.js is rebuilt)

Photos  -> JPEG, longest side 1600px, auto-rotated, ~300-500KB   (needs: pip install pillow pillow-heif)
Videos  -> MP4 H.264, max 720p, AAC audio, web-optimised         (needs: ffmpeg)
Already-processed files are skipped; use --force to redo everything.
"""
import subprocess, shutil, sys, pathlib
from PIL import Image, ImageOps
try:
    import pillow_heif; pillow_heif.register_heif_opener()   # iPhone .heic photos
except ImportError:
    print("(tip: pip install pillow-heif to support iPhone .heic photos)")

root = pathlib.Path(__file__).parent
PHOTO = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic", ".heif", ".tif", ".tiff", ".bmp"}
VIDEO = {".mp4", ".mov", ".m4v", ".webm", ".avi", ".mkv", ".3gp"}
MAX_SIDE, QUALITY = 1600, 82
force = "--force" in sys.argv
ffmpeg = shutil.which("ffmpeg")

def photo(src, dst):
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
        if im.mode not in ("RGB", "L"):
            bg = Image.new("RGB", im.size, (0, 0, 0)); bg.paste(im.convert("RGBA"), mask=im.convert("RGBA").split()[-1]); im = bg
        im.convert("RGB").save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)

def video(src, dst):
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(src),
        "-vf", "scale='min(1280,iw)':'min(720,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2",
        "-c:v", "libx264", "-crf", "26", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)], check=True)

done = skipped = 0
for kind in ("neil", "noneil"):
    sd, dd = root / "originals" / kind, root / "media" / kind
    if not sd.is_dir(): continue
    dd.mkdir(parents=True, exist_ok=True)
    for f in sorted(sd.iterdir()):
        ext = f.suffix.lower()
        if ext in PHOTO: dst, fn = dd / (f.stem + ".jpg"), photo
        elif ext in VIDEO:
            if not ffmpeg: print(f"skip {f.name}: ffmpeg not installed"); continue
            dst, fn = dd / (f.stem + ".mp4"), video
        else: continue
        if dst.exists() and not force: skipped += 1; continue
        try:
            fn(f, dst); done += 1
            print(f"{f.name}: {f.stat().st_size//1024}KB -> {dst.name} {dst.stat().st_size//1024}KB")
        except Exception as e:
            print(f"FAILED {f.name}: {e}")
print(f"{done} processed, {skipped} already done")
subprocess.run([sys.executable, str(root / "build-media-list.py")], check=True)
