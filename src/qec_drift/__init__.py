"""qec-drift: agents under noise-model mismatch and drift, graded by Stim and PyMatching."""

__version__ = "0.3.1.dev0"

# Editable builds must run the current source, never a stale wheel copy.
from pathlib import Path

_source = Path(__file__).resolve().parent.parent
if _source.name == "src" and (_source.parent / "pyproject.toml").is_file():
    __path__.append(str(_source.parent / "envs"))
