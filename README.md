# Neil or No Neil

A *Deal or No Deal*-style party game for Neil's 50th birthday, built for phones.
Pick a box, open the rest to reveal photos/videos, and answer the Banker with **"Neil!"** (deal) or **"No Neil!"** (no deal).

## Run it
Open `index.html` in a browser, or host the folder on any static host (e.g. GitHub Pages).

## Photo pool (randomised every game)
1. Put photos/videos of Neil in `media/neil/` (jpg/png/gif/webp, mp4/webm/mov).
2. Optional: put decoy "No Neil" pictures in `media/noneil/`. Without any, No Neil boxes get a funny caption card.
3. Run `python3 build-media-list.py` to refresh `media-list.js`.
4. In `config.js`, set `neilCount` / `noNeilCount` (default 8 + 14 = 22 boxes).

Each new game picks a fresh random subset from the pool, so a pool bigger than `neilCount` gives a different game every time.
Add optional captions in `config.js` under `captions`, keyed by file path.

Tips: keep videos short (<20s) and photos under ~1.5MB so the game stays snappy on phones.
