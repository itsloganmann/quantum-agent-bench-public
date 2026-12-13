# Quantum Agent Bench site

Serve the checked-in files with no build step.

```sh
python3 -m http.server 8000 --directory site
```

The site shows simulated superconducting calibration and error-correction tasks.
Its hard-tier results and examples are versioned snapshots. To rebuild the two
published study tables and the family registry from the included public inputs:

```sh
python3 site/build_tracks.py
python3 site/build_registry.py
```

Keep every site file below 600 lines. The Cloudflare Pages project uses this
directory as the static deployment output.

## Homepage and results

Keep the leaderboard and task graphs together on the homepage. Publish score
updates, audit notes and per-task comparisons in `site/results/index.html`.
Keep its topic links and section IDs stable so bookmarks continue to work.

## Blog

The static blog index lives at `site/blog/index.html`. Each article keeps its
own URL under `site/notes/`. Add the newest article first, with its real
publication date, byline, reading time and a short preview. Keep the heading,
cover and description consistent with the article. Use the existing theme key
and canary notice. Check the article, return link and source links at phone
and desktop widths. No site generator or build step is required.
