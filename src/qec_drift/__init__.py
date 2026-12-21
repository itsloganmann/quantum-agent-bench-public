"""qec-drift: agents under noise-model mismatch and drift, graded by Stim and PyMatching."""

__version__ = "0.3.1.dev0"

# Hatch installs readout_drift in site-packages alongside editable src installs.
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
