"""S-002: finite-size scaling of <|m|> at T = TC_EXACT; slope of log<|m|> against log L.

Reads DEMON_PARAMS (yaml), writes absm.csv and result.json into DEMON_RUN_DIR.
"""

import csv
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "library"))
import ising  # noqa: E402


def _one_seed(args) -> list[tuple[int, int, float]]:
    params, seed = args
    rows = []
    for L in params["L"]:
        m = ising.simulate(L, ising.TC_EXACT, params["n_therm"], params["n_meas"], seed)["m"]
        rows.append((L, seed, float(np.mean(np.abs(m)))))
    return rows


def measure(params: dict) -> list[tuple[int, int, float]]:
    """Chain mean of |m| for every (L, seed): rows (L, seed, abs_m). Seeds run in parallel; the
    result does not depend on the number of workers."""
    jobs = [(params, s) for s in params["seeds"]]
    with ProcessPoolExecutor(max_workers=min(len(jobs), os.cpu_count() or 1, 8)) as pool:
        return [row for rows in pool.map(_one_seed, jobs) for row in rows]


def point_stats(a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """a[seed, L]: mean over seeds and its standard error (sd over seeds / sqrt(n_seeds))."""
    return a.mean(axis=0), a.std(axis=0, ddof=1) / np.sqrt(a.shape[0])


def wls_slope(L, abs_m, stderr) -> float:
    """Slope of log(abs_m) against log(L), weighted least squares; the error of log(abs_m) is
    stderr / abs_m (first order), weights are its inverse square."""
    x = np.log(np.asarray(L, dtype=float))
    y = np.log(np.asarray(abs_m, dtype=float))
    w = (np.asarray(abs_m, dtype=float) / np.asarray(stderr, dtype=float)) ** 2
    xm, ym = np.average(x, weights=w), np.average(y, weights=w)
    return float(np.sum(w * (x - xm) * (y - ym)) / np.sum(w * (x - xm) ** 2))


def fit(a: np.ndarray, L) -> float:
    m, se = point_stats(a)
    return wls_slope(L, m, se)


def bootstrap_slope(a: np.ndarray, L, n_boot: int, seed: int, level: float = 0.95) -> tuple[float, float]:
    """Percentile interval of the slope; whole seeds (rows of a) are resampled with replacement
    and the whole pipeline (seed mean, standard errors, weighted fit) is repeated."""
    rng = np.random.default_rng(seed)
    n = a.shape[0]
    slopes = [fit(a[rng.integers(0, n, size=n)], L) for _ in range(n_boot)]
    lo, hi = np.quantile(slopes, [(1 - level) / 2, (1 + level) / 2])
    return float(lo), float(hi)


def analyse(rows, params: dict) -> dict:
    sizes = sorted(params["L"])
    seeds = sorted(params["seeds"])
    a = np.empty((len(seeds), len(sizes)))
    for L, seed, val in rows:
        a[seeds.index(seed), sizes.index(L)] = val
    m, se = point_stats(a)
    lo, hi = bootstrap_slope(a, sizes, params["n_boot"], params["bootstrap_seed"])
    # sensitivity to finite-size corrections (not part of the verdict): drop L = 8
    a2, s2 = a[:, 1:], sizes[1:]
    lo2, hi2 = bootstrap_slope(a2, s2, params["n_boot"], params["bootstrap_seed"])
    return {
        "slope": fit(a, sizes),
        "slope_ci_low": lo,
        "slope_ci_high": hi,
        "slope_halfwidth": (hi - lo) / 2,
        "points": [{"L": L, "abs_m": float(x), "stderr": float(e)} for L, x, e in zip(sizes, m, se)],
        "n_seeds": len(seeds),
        "sensitivity_without_smallest_L": {
            "sizes": s2, "slope": fit(a2, s2), "slope_ci_low": lo2, "slope_ci_high": hi2,
        },
    }


def main() -> None:
    params = yaml.safe_load(Path(os.environ["DEMON_PARAMS"]).read_text())
    out = Path(os.environ["DEMON_RUN_DIR"])
    rows = measure(params)
    with open(out / "absm.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["L", "seed", "abs_m"])
        w.writerows((L, seed, repr(v)) for L, seed, v in rows)
    (out / "result.json").write_text(json.dumps(analyse(rows, params), indent=2) + "\n")


if __name__ == "__main__":
    main()
