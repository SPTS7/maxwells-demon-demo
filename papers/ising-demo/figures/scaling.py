"""Log-log plot of <|m|> against L at T_c, with the fitted and the mean-field slope."""
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.style.use(Path(__file__).with_name("paper.mplstyle"))
inp = json.loads(Path(os.environ["DEMON_FIGURE_INPUTS"]).read_text())
run = next(iter(inp["runs"].values()))
res = json.loads(Path(run["outputs"]["result.json"]).read_text())
slope = inp["claims"]["C-0002"]["values"]["slope"]
mf = inp["claims"]["C-0002"]["values"]["mean_field_slope"]
L = np.array([p["L"] for p in res["points"]], float)
m = np.array([p["abs_m"] for p in res["points"]])
se = np.array([p["stderr"] for p in res["points"]])
x = np.linspace(L.min(), L.max(), 50)
b = np.mean(np.log(m) - slope * np.log(L))  # intercept only; the slope is the claim's
fig, ax = plt.subplots(figsize=(3.4, 2.6))
ax.errorbar(L, m, yerr=se, fmt="o", ms=3, capsize=1.5, label=r"$\langle|m|\rangle$")
ax.plot(x, np.exp(b) * x**slope, "-", lw=0.9, label=f"fit, slope {slope:.4f}")
ax.plot(x, m[0] * (x / L[0]) ** mf, "--", lw=0.9, label=f"mean field, slope {mf:g}")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xticks(L)
ax.set_xticklabels([str(int(v)) for v in L])
ax.minorticks_off()
ax.set_xlabel("Linear size $L$ (lattice sites)")
ax.set_ylabel(r"Mean magnetisation per spin $\langle|m|\rangle$ (dimensionless)")
ax.legend(fontsize=6)
fig.tight_layout()
fig.savefig(os.environ["DEMON_FIGURE_OUT"])
