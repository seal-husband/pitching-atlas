"""
Run every script in order and log what each prints. 00 (fetching data) is not run here; see README.

The article's scripts are src/01-16. The exploration that led to them (from pitch-vectors) is
explore/src; it reads the article's outputs (output/plane_2026.npz, output/peaks_2026.parquet),
so run the article's scripts first.

Stops at the first script that fails. Output goes to output/run_all.log.

Usage:  python run_all.py                  # the article's scripts (src/)
        python run_all.py 08 15            # only these, in the order given
        python run_all.py explore          # the exploration (explore/src/)
        python run_all.py explore 16 17    # only these exploration scripts
        python run_all.py all              # both, article first
"""
import os, sys, subprocess, time

ROOT = os.path.dirname(os.path.abspath(__file__))
STEPS = [
    ["01_pitch_plane.py"], ["02_plane_height.py"], ["03_stuff_standin.py"], ["04_pitch_table.py"],
    ["05_peaks.py"], ["06_valleys.py"], ["07_four_numbers.py"], ["08_map.py"], ["09_separation.py"],
    ["10_reliability.py"], ["11_map_vs_stuff.py"], ["12_stability.py"], ["13_projection_vs_raw.py"],
    ["14_offplane_check.py"], ["15_note_figures.py"], ["16_cloud_data.py"],
]
# Exploration, in the order pitch-vectors ran it. 15 and 17 take the arguments its figures used;
# src/06_valleys.py with 0.9 draws output/figures/06_valleys_pure.png (only peaks at least 90% one type).
X = os.path.join("explore", "src")
EXPLORE = [(X, s) for s in [
    ["01_vector_space.py"], ["02_origin_and_metric.py"], ["03_sphere.py"], ["04_viz_data.py"],
    ["05_plane.py"], ["06_flat_arsenal.py"], ["07_what_the_plane_is.py"],
    ["09_what_savant_loses.py"], ["10_pitcher_cards_data.py"], ["11_vs_savant.py"],
    ["12_spin_rate_route.py"], ["14_resolution.py"],
    ["15_spectra_figure.py", "Glasnow, Tyler", "Sale, Chris", "Misiorowski, Jacob"],
    ["16_mcr.py"], ["17_mcr_components.py", "abs", "8"], ["17_mcr_components.py", "ref", "10"],
]] + [("src", ["06_valleys.py", "0.9"])] + [(X, s) for s in [
    ["20_glove_fan.py"], ["21_ff_reference.py"], ["22_two_fans.py"], ["23_four_numbers.py"],
    ["24_four_map_data.py"], ["25_projection.py"],
]]


def main():
    args = sys.argv[1:]
    mode = args.pop(0) if args and args[0] in ("explore", "all") else "article"
    steps = []
    if mode in ("article", "all"):
        steps += [("src", s) for s in STEPS if mode == "all" or not args or s[0][:2] in args]
    if mode in ("explore", "all"):
        steps += [(f, s) for f, s in EXPLORE if mode == "all" or not args or s[0][:2] in args]
    os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
    log = open(os.path.join(ROOT, "output", "run_all.log"), "w", encoding="utf-8")
    env = dict(os.environ, PYTHONIOENCODING="utf-8", LOKY_MAX_CPU_COUNT=os.environ.get("LOKY_MAX_CPU_COUNT", "4"))
    t_all = time.time()
    for folder, step in steps:
        t = time.time()
        head = "===== %s" % " ".join([os.path.join(folder, step[0])] + step[1:])
        print(head, flush=True); log.write(head + "\n"); log.flush()
        r = subprocess.run([sys.executable, os.path.join(folder, step[0])] + step[1:], cwd=ROOT, env=env,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        log.write(r.stdout)
        if r.returncode:
            log.write(r.stderr)
        msg = "      exit %d  %.0f s" % (r.returncode, time.time() - t)
        print(msg, flush=True); log.write(msg + "\n"); log.flush()
        if r.returncode:
            print(r.stderr[-2000:]); sys.exit(r.returncode)
    print("all done in %.0f s" % (time.time() - t_all))


if __name__ == "__main__":
    main()
