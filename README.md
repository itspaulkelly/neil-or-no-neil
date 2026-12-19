# Neil or No Neil

A *Deal or No Deal*-style party game for Neil's 50th birthday, built for phones.
Pick a box, open the rest to reveal photos/videos, and answer the Banker with **"Neil!"** (deal) or **"No Neil!"** (no deal).

## Run it
Open `index.html` in a browser (or host the folder on any static host, e.g. GitHub Pages). Keep `index.html`, `config.js` and `media/` together.

## Add Neil's photos and videos
1. Drop files into `media/` (jpg/png/gif/webp, mp4/webm/mov).
2. Edit `config.js` — one line per box: `neil: true|false`, `media`, `caption`, optional `points`.
3. Missing media falls back to a placeholder card.
