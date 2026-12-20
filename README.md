# Neil or No Neil

A *Deal or No Deal*-style party game for Neil's 50th birthday, built for phones.
Pick a box, open the rest to reveal photos/videos, and answer the Banker with **"Neil!"** (deal) or **"No Neil!"** (no deal).

## Run it
Open `index.html` in a browser, or host the folder on any static host (e.g. GitHub Pages).

## Photo pool (randomised every game)
1. Drop your **original, unoptimised** photos/videos of Neil into `originals/neil/` (and optional decoys into `originals/noneil/`). iPhone `.heic` and `.mov` are fine.
2. Run `python3 optimize-media.py`. For every photo/video it makes **two sizes** and rebuilds `media-list.js`:
   - `media/neil/x.jpg` - large, for desktop (photos up to 2000px at quality 88, videos up to 1080p)
   - `media/neil/small/x.jpg` - small, for phones (photos up to 900px at quality 76, videos up to 480p)
   The game picks automatically by screen width (900px or narrower, or data-saver on), and falls back to the large file if a small one is missing. Images are never enlarged, so small originals give the same file in both sizes.
   One-time setup: `python3 -m venv .venv && source .venv/bin/activate && python -m pip install --upgrade pip && pip install pillow` (add `pip install pillow-heif` only for iPhone `.heic` photos) (a virtual environment avoids the "externally-managed-environment" error on Homebrew Python), and `brew install ffmpeg` for videos. Already-processed files are skipped; `--force` redoes them.
3. In `config.js`, set `neilCount` / `noNeilCount` (default 8 + 14 = 22 boxes).

Each new game picks a fresh random subset from the pool, so a pool bigger than `neilCount` gives a different game every time.
Add optional captions in `config.js` under `captions`, keyed by file path (e.g. `"media/neil/IMG_1234.jpg": "Beach Neil"`).

`originals/` is git-ignored so big files never get committed; only the optimised copies in `media/` are.
If you already have optimised files, put them straight into `media/neil/` and run `python3 build-media-list.py`.
