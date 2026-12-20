#!/usr/bin/env python3
"""Resize unoptimised photos/videos for the game, in two sizes.

Put originals in   originals/neil/   and   originals/noneil/
Run:               python3 optimize-media.py
Results:
    media/neil/x.jpg          LARGE  (desktop)  photos: up to 2000px, quality 88 | videos: up to 1080p
    media/neil/small/x.jpg    SMALL  (phones)   photos: up to  900px, quality 76 | videos: up to  480p
(same for media/noneil/). Then media-list.js is rebuilt. The game picks the size by screen width.

Needs: pip install pillow pillow-heif   (heif = iPhone .heic photos)  and ffmpeg (videos).
Already-processed files are skipped; use --force to redo everything.
Images are never enlarged: a small original gives the same file in both sizes.
"""
import subprocess, shutil, sys, pathlib
try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("""
Pillow is not installed. One-time setup (a virtual environment is safest on a Mac):

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip      # an old pip tries to compile Pillow and fails
    pip install pillow
    pip install pillow-heif                  # optional: only for iPhone .heic photos

(For videos also: brew install ffmpeg)  Then run this script again.
""")
try:
    import pillow_heif; pillow_heif.register_heif_opener()
except ImportError:
    print("(tip: pip install pillow-heif to support iPhone .heic photos)")

root = pathlib.Path(__file__).parent
PHOTO = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic", ".heif", ".tif", ".tiff", ".bmp"}
VIDEO = {".mp4", ".mov", ".m4v", ".webm", ".avi", ".mkv", ".3gp"}
SIZES = {  # name: (photo max side, jpeg quality, video max height, video crf)
    "large": (2000, 88, 1080, 24),
    "small": (900, 76, 480, 28),
}
force = "--force" in sys.argv
ffmpeg = shutil.which("ffmpeg")

def photo(src, dst, side, q):
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        im.thumbnail((side, side), Image.LANCZOS)          # shrink only, never enlarge
        if im.mode not in ("RGB", "L"):
            rgba = im.convert("RGBA"); bg = Image.new("RGB", im.size, (0, 0, 0)); bg.paste(rgba, mask=rgba.split()[-1]); im = bg
        im.convert("RGB").save(dst, "JPEG", quality=q, optimize=True, progressive=True)

def video(src, dst, h, crf):
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(src),
        "-vf", f"scale=-2:'min(ih,{h})'",
        "-c:v", "libx264", "-crf", str(crf), "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)], check=True)

done = skipped = 0
for kind in ("neil", "noneil"):
    sd = root / "originals" / kind
    if not sd.is_dir(): continue
    for f in sorted(sd.iterdir()):
        ext = f.suffix.lower()
        if ext in PHOTO: out_ext, kindfn = ".jpg", "photo"
        elif ext in VIDEO:
            if not ffmpeg: print(f"skip {f.name}: ffmpeg not installed"); continue
            out_ext, kindfn = ".mp4", "video"
        else: continue
        for size, (side, q, vh, crf) in SIZES.items():
            dd = root / "media" / kind / ("small" if size == "small" else "")
            dd.mkdir(parents=True, exist_ok=True)
            dst = dd / (f.stem + out_ext)
            if dst.exists() and not force: skipped += 1; continue
            try:
                photo(f, dst, side, q) if kindfn == "photo" else video(f, dst, vh, crf)
                done += 1
                print(f"{f.name} -> {size}/{dst.name}  {dst.stat().st_size//1024}KB")
            except Exception as e:
                print(f"FAILED {f.name} ({size}): {e}")
print(f"{done} files written, {skipped} already done")
subprocess.run([sys.executable, str(root / "build-media-list.py")], check=True)
