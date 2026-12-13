"""Binder cumulant against T for each L, with the crossing estimate marked."""
import csv
import json
import os
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.style.use(Path(__file__).with_name("paper.mplstyle"))
inp = json.loads(Path(os.environ["DEMON_FIGURE_INPUTS"]).read_text())
run = next(iter(inp["runs"].values()))
vals = inp["claims"]["C-0001"]["values"]
rows = defaultdict(list)
with open(run["outputs"]["binder.csv"]) as f:
    for r in csv.DictReader(f):
        rows[(int(r["L"]), float(r["T"]))].append(float(r["U"]))
sizes = sorted({k[0] for k in rows})
fig, ax = plt.subplots(figsize=(3.4, 2.6))
for L, mk in zip(sizes, "osD"):
    Ts = sorted(t for (l, t) in rows if l == L)
    m = np.array([np.mean(rows[(L, t)]) for t in Ts])
    se = np.array([np.std(rows[(L, t)], ddof=1) / np.sqrt(len(rows[(L, t)])) for t in Ts])
    ax.errorbar(Ts, m, yerr=se, marker=mk, ms=3, lw=0.8, capsize=1.5, label=f"$L={L}$")
ax.axvspan(vals["tc_estimate"] - vals["tc_stderr"], vals["tc_estimate"] + vals["tc_stderr"],
           color="0.8", label="crossing estimate")
ax.axvline(vals["tc_exact"], color="k", ls="--", lw=0.8, label="exact $T_c$")
ax.set_xlabel("Temperature $T$ ($J/k_B$)")
ax.set_ylabel("Binder cumulant $U$ (dimensionless)")
ax.legend(fontsize=6)
fig.tight_layout()
fig.savefig(os.environ["DEMON_FIGURE_OUT"])
