"""
Run every exploration script in order and log what each prints.

Needs the main pipeline's results first (plane_YYYY.npz from src/01, the peaks from src/04-05,
the four numbers from src/07): run `python run_all.py` at the top before this.

Stops at the first script that fails. Output goes to output/explore/run_all.log.

Usage:  python explore/run_all.py            # everything
        python explore/run_all.py 16 17      # only these, in the order given
"""
import os, sys, subprocess, time

X_ROOT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(X_ROOT)
STEPS = [
    ["01_vector_space.py"], ["02_origin_and_metric.py"], ["03_sphere.py"], ["04_viz_data.py"],
    ["05_plane.py"], ["06_flat_arsenal.py"], ["07_what_the_plane_is.py"],
    ["09_what_savant_loses.py"], ["10_pitcher_cards_data.py"], ["11_vs_savant.py"],
    ["12_spin_rate_route.py"], ["14_resolution.py"],
    ["15_spectra_figure.py", "Glasnow, Tyler", "Sale, Chris", "Misiorowski, Jacob"],
    ["16_mcr.py"], ["17_mcr_components.py", "abs", "8"], ["17_mcr_components.py", "ref", "10"],
    ["20_glove_fan.py"], ["21_ff_reference.py"], ["22_two_fans.py"], ["23_four_numbers.py"],
    ["24_four_map_data.py"], ["25_projection.py"],
]
NEEDS = ["plane_2026.npz", "pitches_pp_2026.parquet", "peaks_2026.parquet", "peak_assign_2026.parquet"]


def main():
    missing = [f for f in NEEDS if not os.path.exists(os.path.join(ROOT, "output", f))]
    if missing:
        sys.exit("先に python run_all.py（本線）を実行してください。見つからない: %s" % ", ".join(missing))
    only = sys.argv[1:]
    steps = [s for s in STEPS if not only or s[0][:2] in only]
    out = os.path.join(ROOT, "output", "explore")
    os.makedirs(out, exist_ok=True)
    log = open(os.path.join(out, "run_all.log"), "w", encoding="utf-8")
    env = dict(os.environ, PYTHONIOENCODING="utf-8", LOKY_MAX_CPU_COUNT=os.environ.get("LOKY_MAX_CPU_COUNT", "4"))
    t_all = time.time()
    for step in steps:
        t = time.time()
        head = "===== %s" % " ".join(step)
        print(head, flush=True); log.write(head + "\n"); log.flush()
        r = subprocess.run([sys.executable, os.path.join("src", step[0])] + step[1:], cwd=X_ROOT, env=env,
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
