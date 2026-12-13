"""Known-answer tests for the S-002 estimators (wls_slope, bootstrap_slope)."""

import importlib.util
from pathlib import Path

import numpy as np

_spec = importlib.util.spec_from_file_location(
    "s002_run", Path(__file__).resolve().parents[1] / "studies/S-002-mean-field-scaling/run.py"
)
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)

L = [8, 12, 16, 24, 32]


def test_wls_slope_exact_power_law():
    m = 0.9 * np.array(L, dtype=float) ** -0.125
    assert abs(run.wls_slope(L, m, 0.01 * m) - (-0.125)) < 1e-12


def test_bootstrap_recovers_known_slope_within_interval_and_coverage():
    true, hits, n_rep = -0.125, 0, 40
    for rep in range(n_rep):
        rng = np.random.default_rng(1000 + rep)
        mean = 0.9 * np.array(L, dtype=float) ** true
        a = mean * (1 + 0.02 * rng.standard_normal((8, len(L))))
        slope = run.fit(a, L)
        lo, hi = run.bootstrap_slope(a, L, 400, 0)
        assert lo < slope < hi
        hits += lo <= true <= hi
    assert hits >= 0.85 * n_rep  # nominal 95 %; 8 seeds, percentile bootstrap is a little narrow


def test_interval_excludes_wrong_slope():
    rng = np.random.default_rng(5)
    a = 0.9 * np.array(L, dtype=float) ** -0.125 * (1 + 0.02 * rng.standard_normal((8, len(L))))
    lo, hi = run.bootstrap_slope(a, L, 500, 0)
    assert hi < -0.05 and lo > -0.2 and not (lo <= -1.0 <= hi)
