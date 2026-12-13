"""Exact thermal averages of the 4x4 periodic Ising lattice by enumeration of all 2^16 states."""

import numpy as np


def enumerate_4x4(T: float) -> dict[str, float]:
    """Exact <|m|>, <e>, <m^2>, <m^4> per site at temperature T over all 65,536 states."""
    L = 4
    n = L * L
    bits = (np.arange(2**n)[:, None] >> np.arange(n)) & 1
    g = (2 * bits - 1).reshape(-1, L, L).astype(np.int64)
    energy = -(g * np.roll(g, 1, axis=1)).sum(axis=(1, 2)) - (g * np.roll(g, 1, axis=2)).sum(axis=(1, 2))
    m = g.sum(axis=(1, 2)) / n
    w = np.exp(-(energy - energy.min()) / T)
    w /= w.sum()
    return {
        "abs_m": float(w @ np.abs(m)),
        "e": float(w @ energy) / n,
        "m2": float(w @ m**2),
        "m4": float(w @ m**4),
    }
