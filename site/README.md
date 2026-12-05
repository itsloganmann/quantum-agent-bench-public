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
