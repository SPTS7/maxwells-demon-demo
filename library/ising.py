"""2D Ising model (J = k_B = 1, periodic square lattice): Wolff cluster simulation and estimators."""

import math

import numpy as np

TC_EXACT: float = 2.0 / math.log(1.0 + math.sqrt(2.0))


def _wolff_update(s: np.ndarray, L: int, p_add: float, rng: np.random.Generator) -> None:
    """One Wolff cluster flip on the flat spin array s (modified in place)."""
    seed_site = int(rng.integers(L * L))
    spin = s[seed_site]
    s[seed_site] = -spin
    stack = [seed_site]
    while stack:
        site = stack.pop()
        x, y = divmod(site, L)
        for nb in (
            ((x + 1) % L) * L + y,
            ((x - 1) % L) * L + y,
            x * L + (y + 1) % L,
            x * L + (y - 1) % L,
        ):
            if s[nb] == spin and rng.random() < p_add:
                s[nb] = -spin
                stack.append(nb)


def simulate(L: int, T: float, n_therm: int, n_meas: int, seed: int) -> dict[str, np.ndarray]:
    """Wolff cluster Monte Carlo; returns per-site magnetisation "m" (signed) and energy "e", one per update."""
    rng = np.random.default_rng(seed)
    p_add = 1.0 - math.exp(-2.0 / T)
    s = rng.choice(np.array([-1, 1], dtype=np.int8), size=L * L)
    for _ in range(n_therm):
        _wolff_update(s, L, p_add, rng)
    m = np.empty(n_meas)
    e = np.empty(n_meas)
    n = L * L
    for i in range(n_meas):
        _wolff_update(s, L, p_add, rng)
        g = s.reshape(L, L).astype(np.int64)
        m[i] = g.sum() / n
        e[i] = -(g * np.roll(g, 1, axis=0)).sum() / n - (g * np.roll(g, 1, axis=1)).sum() / n
    return {"m": m, "e": e}


def binder(m: np.ndarray) -> float:
    """Binder cumulant 1 - <m^4> / (3 <m^2>^2)."""
    m2 = np.mean(m**2)
    return float(1.0 - np.mean(m**4) / (3.0 * m2**2))


def susceptibility(m: np.ndarray, L: int, T: float) -> float:
    """Susceptibility L^2 (<m^2> - <|m|>^2) / T."""
    return float(L * L * (np.mean(m**2) - np.mean(np.abs(m)) ** 2) / T)
