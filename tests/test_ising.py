import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "library"))

from exact import enumerate_4x4  # noqa: E402
from ising import TC_EXACT, binder, simulate, susceptibility  # noqa: E402


def test_tc_exact():
    assert abs(TC_EXACT - 2.269185314) < 1e-9


def test_deterministic():
    a = simulate(8, 2.3, 200, 500, seed=1)
    b = simulate(8, 2.3, 200, 500, seed=1)
    assert np.array_equal(a["m"], b["m"]) and np.array_equal(a["e"], b["e"])


def test_ordered_and_disordered_limits():
    assert np.abs(simulate(8, 1.0, 500, 2000, seed=2)["m"]).mean() > 0.99
    assert np.abs(simulate(16, 5.0, 500, 2000, seed=3)["m"]).mean() < 0.2


@pytest.mark.parametrize("T", [2.0, 2.5, 3.0])
def test_agrees_with_exact_4x4(T):
    exact = enumerate_4x4(T)
    runs = [simulate(4, T, 1000, 20000, seed=s) for s in range(10)]
    for key, f in (("abs_m", lambda r: np.abs(r["m"]).mean()), ("e", lambda r: r["e"].mean())):
        vals = np.array([f(r) for r in runs])
        assert abs(vals.mean() - exact[key]) < 5 * vals.std(ddof=1) / np.sqrt(len(vals))


def test_binder_limits():
    assert abs(binder(np.ones(100)) - 2 / 3) < 1e-12
    assert abs(binder(np.random.default_rng(0).normal(size=200000))) < 0.02


def test_susceptibility_closed_forms():
    assert susceptibility(np.array([1.0, -1.0, 1.0, -1.0]), 8, 2.0) == 0.0
    m = np.array([0.5, -0.5, 0.25, -0.25])  # <m^2> = 0.15625, <|m|> = 0.375
    assert abs(susceptibility(m, 4, 2.0) - 16 * (0.15625 - 0.375**2) / 2.0) < 1e-12
