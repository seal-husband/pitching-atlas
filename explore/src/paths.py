"""
Where things live, for the exploration scripts in explore/src/.

Everything the main pipeline defines (src/paths.py: ROOT, DATA, OUTPUT, WEB, SNAP, ...) is
re-exported unchanged, so `from paths import SNAP` means the same season files here as in src/.
src/ is also put on the import path, so `import common` and `import fourparts` find the main
modules.

What the exploration scripts write goes to their own places, apart from the main pipeline's:

  X_ROOT   explore/
  X_OUT    output/explore/            intermediate results (*.parquet, *.npz, *.csv, *.js)
  X_FIG    output/figures/explore/    figures
  X_WEB    explore/web/               pages and their data (*_data.js)

They read two results of the main pipeline from OUTPUT: plane_YYYY.npz (src/01) and
peaks_2026.parquet (src/05). Run `python run_all.py` at the top first.
"""
import os, sys, importlib.util

X_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_MAIN_SRC = os.path.join(os.path.dirname(X_ROOT), "src")

_spec = importlib.util.spec_from_file_location("_main_paths", os.path.join(_MAIN_SRC, "paths.py"))
_main = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_main)

ROOT, DATA, OUTPUT, WEB = _main.ROOT, _main.DATA, _main.OUTPUT, _main.WEB
SEASONS, SNAP, statcast_path = _main.SEASONS, _main.SNAP, _main.statcast_path

if _MAIN_SRC not in sys.path:
    sys.path.append(_MAIN_SRC)                 # after explore/src, so this file stays `paths`

X_OUT = os.path.join(OUTPUT, "explore")
X_FIG = os.path.join(OUTPUT, "figures", "explore")
X_WEB = os.path.join(X_ROOT, "web")
for _d in (X_OUT, X_FIG):
    os.makedirs(_d, exist_ok=True)
