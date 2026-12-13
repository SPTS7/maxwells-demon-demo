"""S-002 exploratory pilot (never confirmatory). Seeds 100 and above.

Measures: wall time per chain, tau_int of |m| (blocking.py), sd of per-chain <|m|> over seeds,
and a pilot slope. Output printed; numbers are recorded in study.md.
Run from the demo root: uv run python studies/S-002-mean-field-scaling/pilot.py
"""

import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "library"))
import ising  # noqa: E402

BLOCKING = ROOT / ".claude/skills/uncertainty/scripts/blocking.py"
SIZES = [8, 12, 16, 24, 32]
T = ising.TC_EXACT

# 1. wall time and tau_int, one long chain per size, seed 100
for L in SIZES:
    t0 = time.perf_counter()
    m = ising.simulate(L, T, 1000, 20000, 100)["m"]
    wall = time.perf_counter() - t0
    out = subprocess.run(
        [sys.executable, str(BLOCKING)], input=json.dumps({"x": np.abs(m).tolist()}),
        capture_output=True, text=True,
    ).stdout
    r = json.loads(out)
    print(f"L={L} wall(21000 upd)={wall:.2f}s tau_int(|m|)={r.get('tau_int')} +/- {r.get('tau_int_err')} plateau={r.get('plateau')}", flush=True)

# 2. variance over seeds (100..115) at n_meas = 4000, and pilot slope
n_meas = 4000
seeds = list(range(100, 116))
am = np.empty((len(seeds), len(SIZES)))
t0 = time.perf_counter()
for i, s in enumerate(seeds):
    for j, L in enumerate(SIZES):
        am[i, j] = np.mean(np.abs(ising.simulate(L, T, 500, n_meas, s)["m"]))
print(f"16 seeds x 5 sizes, n_meas={n_meas}: {time.perf_counter() - t0:.1f}s sequential")
print("mean <|m|>:", am.mean(0))
print("sd over seeds:", am.std(0, ddof=1))
print("relative sd per seed:", am.std(0, ddof=1) / am.mean(0))
x = np.log(SIZES)
for sub in (slice(None), slice(1, None)):
    xs = x[sub]
    slopes = []
    rng = np.random.default_rng(0)
    for _ in range(1000):
        d = rng.integers(0, len(seeds), len(seeds))
        slopes.append(np.polyfit(xs, np.log(am[d].mean(0))[sub], 1)[0])
    s0 = np.polyfit(xs, np.log(am.mean(0))[sub], 1)[0]
    print(f"slope (sizes {np.exp(xs).astype(int).tolist()}): {s0:.4f}, boot sd {np.std(slopes, ddof=1):.4f}")
