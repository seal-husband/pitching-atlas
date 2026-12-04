"""
Multivariate curve resolution of pitch arsenals.

Chemometrics treats a set of mixture spectra as

        X (pitchers × channels)  ≈  W (pitchers × components) · H (components × channels)

with W, H ≥ 0: H holds the pure-component spectra, W the concentrations. Here

  spectrum     a pitcher's pitches as a 2-D density on the Pitch Plane (the normal carries
               1% of the variance and almost no peak separation, 14_resolution), binned
               at 1 inch and lightly smoothed, normalised to sum 1
  component    a region of the plane that recurs across pitchers -- a data-made pitch type,
               allowed to sit between the named ones
  W row        how much of each component a pitcher throws; rows sum to ~1 = usage

Two referencing schemes, as a spectroscopist would test an internal standard:

  abs   in-plane position as is (lefties mirrored)
  ref   minus the pitcher's primary fastball, so every arsenal is read from its own
        fastball -- removes arm slot and arm strength shifts, loses FF-vs-SI of the primary

Number of components K is chosen by (a) reconstruction and (b) split-half reproducibility:
each pitcher's pitches are split by alternate pitch, the two halves are resolved
separately, and components are matched by cosine similarity.

Usage:  python explore/src/16_mcr.py
"""
from __future__ import annotations
import sys, os
import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter
from scipy.optimize import linear_sum_assignment
from sklearn.decomposition import NMF
sys.stdout.reconfigure(encoding="utf-8")
from paths import OUTPUT, X_OUT   # explore/src/paths.py

YEAR = 2026
KS = list(range(2, 17))
SMOOTH = 1.0                      # bins (= inches)


def load():
    """Every pitch on the Pitch Plane (u, w; ur, wr from the primary fastball; half), from src/04."""
    return pd.read_parquet(os.path.join(OUTPUT, "pitches_pp_%d.parquet" % YEAR))


def grid_for(d, a, b):
    lo = np.floor(np.quantile(d[[a, b]].values, .001, axis=0)) - 2
    hi = np.ceil(np.quantile(d[[a, b]].values, .999, axis=0)) + 2
    return [np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1)]


def spectra(d, a, b, edges, mask=None):
    P, rows = [], []
    for pid, g in d.groupby("pitcher"):
        if mask is not None:
            g = g[mask.loc[g.index]]
        h, _, _ = np.histogram2d(g[a], g[b], bins=edges)
        h = gaussian_filter(h, SMOOTH)
        P.append((h / h.sum()).ravel()); rows.append(pid)
    return np.array(P), np.array(rows)


def resolve(X, k):
    m = NMF(k, init="nndsvda", solver="mu", beta_loss="frobenius", max_iter=800, tol=1e-5, random_state=0)
    W = m.fit_transform(X); H = m.components_
    s = H.sum(1, keepdims=True); H = H / s; W = W * s.T          # H rows sum to 1; W = usage
    return W, H


def match(Ha, Hb):
    Na = Ha / np.linalg.norm(Ha, axis=1, keepdims=True)
    Nb = Hb / np.linalg.norm(Hb, axis=1, keepdims=True)
    C = Na @ Nb.T
    i, j = linear_sum_assignment(-C)
    return C[i, j]


def main():
    d = load()
    print("%d年 %d投手 / %d球" % (YEAR, d.pitcher.nunique(), len(d)))
    out = {}
    for tag, a, b in (("abs", "u", "w"), ("ref", "ur", "wr")):
        edges = grid_for(d, a, b)
        X, pids = spectra(d, a, b, edges)
        XA, _ = spectra(d, a, b, edges, d.half.eq(0))
        XB, _ = spectra(d, a, b, edges, d.half.eq(1))
        tot = ((X - X.mean(0)) ** 2).sum()
        print("\n■ %s  格子 %d×%d" % ("PP上の絶対位置" if tag == "abs" else "自分の速球を原点", len(edges[0]) - 1, len(edges[1]) - 1))
        print("   %3s %9s %11s %11s %11s" % ("K", "説明率", "再現 平均", "再現 最小", "使用率合計"))
        res = []
        for k in KS:
            W, H = resolve(X, k)
            ev = 1 - ((X - W @ H) ** 2).sum() / tot
            _, Ha = resolve(XA, k); _, Hb = resolve(XB, k)
            sim = match(Ha, Hb)
            res.append((k, ev, sim.mean(), sim.min()))
            print("   %3d %8.1f%% %11.3f %11.3f %11.2f" % (k, 100 * ev, sim.mean(), sim.min(), np.median(W.sum(1))))
        out[tag] = dict(edges=edges, X=X, pids=pids, res=np.array(res))
    np.savez(os.path.join(X_OUT, "mcr_scan_%d.npz" % YEAR),
             **{"%s_%s" % (t, k): v for t, o in out.items() for k, v in
                (("res", o["res"]), ("pids", o["pids"]), ("e0", o["edges"][0]), ("e1", o["edges"][1]))})


if __name__ == "__main__":
    main()
