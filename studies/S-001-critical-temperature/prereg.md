## Hypothesis

The Binder cumulant curves U_L(T) of different lattice sizes of the 2D Ising model cross at the exact critical temperature T_c = 2/ln(1 + sqrt 2) = 2.2692 (J = k_B = 1, periodic square lattice, zero field).

## Measured quantity

U_L(T) = 1 - <m^4> / (3 <m^2>^2), with m the magnetisation per spin of a Wolff cluster chain (`library/ising.py`, `simulate` and `binder`), for L in {8, 16, 32} on the grid T = 2.20, 2.21, ..., 2.34 (15 points), with 8 independent seeds (0 to 7) per (L, T) point. One chain per (L, T, seed); U is computed from its `n_meas` samples after `n_therm` burn-in updates. The outputs are `binder.csv` (columns L, T, seed, U) and `result.json` (`tc_estimate`, `tc_stderr`, `crossings`).

## Predictions

The mean crossing temperature `tc_estimate` of the two pairs (L, L') = (8, 16) and (16, 32) satisfies |tc_estimate - 2.2692| <= 0.010 (temperature units J/k_B). Basis: the exact Onsager value (derivation, `derive`); the Binder cumulant is scale invariant at T_c, so crossings approach T_c up to finite-size corrections, which the tolerance of 0.010 is set to cover. The tolerance is judged on the point estimate; the statistical half-width at 95 % is expected to be about 0.004 (pilot, `study.md`), well below tol/2 = 0.005, and the systematic error from finite size is what the tolerance absorbs.

## Falsification criterion

Refuted if |tc_estimate - 2.2692| > 0.010 and that difference also exceeds 3 x `tc_stderr`. Inconclusive if |tc_estimate - 2.2692| > 0.010 but the difference does not exceed 3 x `tc_stderr`. Supported otherwise (|tc_estimate - 2.2692| <= 0.010). If the seed-averaged curves of a pair have no negative-to-non-negative sign change of U_L - U_L' on the grid, there is no crossing and the verdict is inconclusive.

## Analysis plan

Per pair (L, L'): seed-average U_L(T) and U_L'(T) over the 8 seeds; the crossing is the first grid interval in which U_L - U_L' changes from negative to non-negative, located by linear interpolation of the difference. `tc_estimate` is the mean of the two pair crossings. `tc_stderr` is a bootstrap over seeds (the resampling unit; the `uncertainty` skill's cluster bootstrap, whole seeds drawn with replacement, applied to the whole pipeline seed-average, crossing, pair mean): 2000 resamples with bootstrap seed 0, the standard deviation of the resampled `tc_estimate`. The scheme is implemented inline in `run.py` because the statistic is a nonlinear function of the curves, which `bootstrap.py`'s scalar statistics do not cover. Burn-in `n_therm` = 500 Wolff updates, chain length `n_meas` = 8000 updates per chain (pilot: tau_int of m^2 at most about 3 updates, so burn-in is more than 150 tau_int and each chain is more than 150 (tau_int + 2 delta tau_int)). Confirmatory seeds 0 to 7 are disjoint from the pilot seeds (100 and above). Random numbers only through `numpy.random.default_rng(seed)`.

## Stopping rules

Exactly the runs listed: 3 sizes x 15 temperatures x 8 seeds, one chain each, `n_therm` = 500 and `n_meas` = 8000 as in `params.yaml`. N follows from the pilot (`study.md`): expected 95 % half-width about 0.004 on `tc_estimate`, at most tol/2 = 0.005. No points, seeds or sweeps are added after results are seen; a longer or finer run would be a new study or a locked amendment.
