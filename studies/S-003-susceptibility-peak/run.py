"""S-003 (exploratory): peak position of the susceptibility chi(T) for several L.

Reads DEMON_PARAMS (yaml), writes chi.csv and result.json into DEMON_RUN_DIR.
"""

import csv
import json
import os
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "library"))
import ising  # noqa: E402


def peak(T: np.ndarray, chi: np.ndarray) -> float:
    """Grid maximum refined by a parabola through it and its two neighbours."""
    i = int(np.argmax(chi))
    if i == 0 or i == len(T) - 1:
        return float(T[i])
    a, b, _ = np.polyfit(T[i - 1 : i + 2], chi[i - 1 : i + 2], 2)
    return float(-b / (2 * a)) if a < 0 else float(T[i])


def main() -> None:
    params = yaml.safe_load(Path(os.environ["DEMON_PARAMS"]).read_text())
    out = Path(os.environ["DEMON_RUN_DIR"])
    temps = np.linspace(params["T_min"], params["T_max"], params["n_T"])
    rows, peaks = [], {}
    for L in params["L"]:
        chis = []
        for k, T in enumerate(temps):
            seed = params["seed"] + 1000 * L + k
            m = ising.simulate(L, float(T), params["n_therm"], params["n_meas"], seed)["m"]
            chis.append(ising.susceptibility(m, L, float(T)))
            rows.append((L, repr(float(T)), repr(float(chis[-1])), seed))
        peaks[str(L)] = {"T_peak": peak(temps, np.array(chis)), "chi_max": float(max(chis))}
    with open(out / "chi.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["L", "T", "chi", "seed"])
        w.writerows(rows)
    (out / "result.json").write_text(json.dumps({"exploratory": True, "peaks": peaks}, indent=2) + "\n")


if __name__ == "__main__":
    main()
