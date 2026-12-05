"""
Data for the two-panel map: every pitcher placed by the four numbers (src/07_four_numbers.py).

  arm panel    x = 腕側の横, y = 腕側の縦     (inches per pitch thrown)
  glove panel  x = グラブ側の横, y = グラブ側の縦

Also written, to read a point without going back to the data: how much of each side the
pitcher throws and the side's mean position (the four numbers = usage × mean position),
his labelled pitch mix for reference, and his nearest pitchers in the four numbers.

The four numbers come from fourparts.py: arm side / glove side is decided per peak (found
without labels in src/05_peaks.py), and the vertical part counts movement up as well as down, so a
submariner's rising slider is counted (it used to fall outside both sides).

The four numbers themselves are computed by src/07 (imported here); this file only writes
the page data: explore/web/four_data.js (explore/web/four.html).

Usage:  python explore/src/24_four_map_data.py
"""
import sys, os, json, importlib.util
import numpy as np, pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
from paths import ROOT, X_WEB   # explore/src/paths.py
spec = importlib.util.spec_from_file_location("m07", os.path.join(ROOT, "src", "07_four_numbers.py"))
m07 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m07)                           # raw, F (the four numbers), info, kind, mix; prints its summary
raw, F, info, kind, mix = m07.raw, m07.F, m07.info, m07.kind, m07.mix

X = F[["ah", "av", "gh", "gv"]].values
D = np.linalg.norm(X[:, None] - X[None], axis=2)

out = []
pids = list(F.index)
for i, p in enumerate(pids):
    r = F.loc[p]
    m = mix[p]
    out.append({"id": int(p), "name": info.loc[p, "name"], "hand": info.loc[p, "hand"], "ref": kind[p],
                "v": [round(float(x), 2) for x in X[i]],
                "use": [round(float(r.au), 3), round(float(r.gu), 3), round(float(r.ou), 3),
                        round(float((raw[raw.pitcher == p].pitch_type == "FF").mean()), 3)],
                "mean": [None if pd.isna(x) else round(float(x), 1) for x in (r.amx, r.amz, r.gmx, r.gmz)],
                "mix": [[t, round(float(s), 3)] for t, s in m[m >= .02].items()],
                "nn": [[int(j), round(float(D[i, j]), 2)] for j in np.argsort(D[i])[1:9]]})
path = os.path.join(X_WEB, "four_data.js")
with open(path, "w", encoding="utf-8") as f:
    f.write("window.FOUR=" + json.dumps({"pitchers": out}, ensure_ascii=False, separators=(",", ":")) + ";")
print("%d投手  wrote %s (%.0f KB)" % (len(out), path, os.path.getsize(path) / 1024))
print(F[["ah", "av", "gh", "gv"]].describe().round(2).to_string())
