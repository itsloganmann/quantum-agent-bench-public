# Quantum Agent Bench site

Serve the checked-in files with no build step.

```sh
uv run python -m http.server 8000 --directory site
```

The results page summarizes the current score matrix. The interactive tables cover earlier studies. Rebuild the tables and task cards from the public snapshots.

```sh
uv run python site/build_tracks.py
uv run python site/build_registry.py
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

## AI Olympics preview

The AI Olympics link opens `/ai-olympics/`. Serve the whole site directory.
The viewer reads static JSON files. It needs no service, keys or build step.
All 40 games use scripted players. The model names are display labels.
Keep these simulations separate from the QAB results and leaderboard.

Check both themes, open a replay, share a round, reload the shared link
and return to Quantum Agent Bench. Check a phone and desktop before deployment.
