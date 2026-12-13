"""S-001: Binder-cumulant crossings of the 2D Ising model; estimate of T_c.

Reads DEMON_PARAMS (yaml), writes binder.csv and result.json into DEMON_RUN_DIR.
"""

import csv
import itertools
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "library"))
import ising  # noqa: E402


def temperatures(params: dict) -> list[float]:
    return [round(params["T_start"] + i * params["T_step"], 4) for i in range(params["n_T"])]


def _one_seed(args) -> list[tuple[int, float, int, float]]:
    params, seed = args
    rows = []
    for L, T in itertools.product(params["L"], temperatures(params)):
        m = ising.simulate(L, T, params["n_therm"], params["n_meas"], seed)["m"]
        rows.append((L, T, seed, ising.binder(m)))
    return rows


def measure(params: dict, seeds=None) -> list[tuple[int, float, int, float]]:
    """Binder cumulant U for every (L, T, seed): rows (L, T, seed, U).

    Seeds run in parallel processes; each point depends only on its own seed, so the
    result does not depend on the number of workers.
    """
    jobs = [(params, s) for s in (seeds or params["seeds"])]
    with ProcessPoolExecutor(max_workers=min(len(jobs), os.cpu_count() or 1, 8)) as pool:
        return [row for rows in pool.map(_one_seed, jobs) for row in rows]


def crossing(T: np.ndarray, u_small: np.ndarray, u_large: np.ndarray) -> float:
    """First T where u_small - u_large changes sign from negative to non-negative, by linear interpolation."""
    d = u_small - u_large
    for i in range(len(T) - 1):
        if d[i] < 0 <= d[i + 1]:
            return float(T[i] - d[i] * (T[i + 1] - T[i]) / (d[i + 1] - d[i]))
    raise ValueError("no sign change on the grid")


def estimate(curves: np.ndarray, T: np.ndarray, sizes: list[int]) -> tuple[float, list[dict]]:
    """curves[iL, iT] are seed-averaged U; mean over the pairs of neighbouring sizes."""
    crossings = []
    for a, b in zip(range(len(sizes) - 1), range(1, len(sizes))):
        crossings.append({"L1": sizes[a], "L2": sizes[b], "T": crossing(T, curves[a], curves[b])})
    return float(np.mean([c["T"] for c in crossings])), crossings


def analyse(rows, params: dict) -> dict:
    sizes = sorted(params["L"])
    T = np.array(temperatures(params))
    seeds = sorted(params["seeds"])
    u = np.empty((len(seeds), len(sizes), len(T)))
    for L, t, seed, val in rows:
        u[seeds.index(seed), sizes.index(L), int(np.argmin(abs(T - t)))] = val
    tc, crossings = estimate(u.mean(axis=0), T, sizes)
    rng = np.random.default_rng(params["bootstrap_seed"])
    boots = []
    for _ in range(params["n_boot"]):
        drawn = rng.integers(0, len(seeds), size=len(seeds))
        try:
            boots.append(estimate(u[drawn].mean(axis=0), T, sizes)[0])
        except ValueError:
            continue  # a resample without a crossing on the grid is skipped and counted below
    return {
        "tc_estimate": tc,
        "tc_stderr": float(np.std(boots, ddof=1)),
        "crossings": crossings,
        "n_seeds": len(seeds),
        "n_boot_used": len(boots),
    }


def main() -> None:
    params = yaml.safe_load(Path(os.environ["DEMON_PARAMS"]).read_text())
    out = Path(os.environ["DEMON_RUN_DIR"])
    rows = measure(params)
    with open(out / "binder.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["L", "T", "seed", "U"])
        w.writerows((L, f"{T:.2f}", seed, repr(U)) for L, T, seed, U in rows)
    (out / "result.json").write_text(json.dumps(analyse(rows, params), indent=2) + "\n")


if __name__ == "__main__":
    main()
