## Hypothesis

The 2D Ising model follows mean-field scaling at criticality: at T = T_c the magnetisation per spin decays with lattice size as L^(-beta/nu) with the mean-field ratio beta/nu = 1 (beta = 1/2, nu = 1/2; J = k_B = 1, periodic square lattice, zero field).

## Measured quantity

<|m|>, the chain mean of the absolute magnetisation per spin of a Wolff cluster chain (`library/ising.py`, `simulate`), at T = `TC_EXACT` = 2/ln(1 + sqrt 2) = 2.26919, for L in {8, 12, 16, 24, 32}, with 8 independent seeds (0 to 7) per L. One chain per (L, seed); <|m|> is the mean of |m| over its `n_meas` samples after `n_therm` burn-in updates. The outputs are `absm.csv` (columns L, seed, abs_m) and `result.json` (`slope`, `slope_ci_low`, `slope_ci_high`, `points` with `L`, `abs_m`, `stderr`, and a sensitivity block).

## Predictions

<|m|> proportional to L^(-beta/nu) with beta/nu = 1.0, so the slope of log<|m|> against log L is -1.0 (dimensionless). The comparison is the fitted slope with its 95 % interval against -1.0. Basis: mean-field theory (beta = 1/2, nu = 1/2, hence beta/nu = 1); this is the hypothesis as stated, with no adjustment towards any other value. Precision: the pilot (`study.md`) gives a 95 % half-width of about 0.01 on the slope, so the test could fail either way: a slope within 0.01 of -1 would support the hypothesis, and one near the exact 2D value -1/8 refutes it. The precision is not tight, and does not need to be: -1 and -1/8 are 0.875 apart and a half-width of 0.1 would already resolve them. N is not sized to a tolerance narrower than that.

## Falsification criterion

Let h = (`slope_ci_high` - `slope_ci_low`) / 2 be the 95 % half-width of the slope interval (reported in `result.json` as `slope_halfwidth`). Refuted if the 95 % interval [`slope_ci_low`, `slope_ci_high`] of the fitted slope of log<|m|> against log L excludes -1.0 and h <= 0.1. Supported if the interval contains -1.0 and h <= 0.1 (a statistical statement: the data do not exclude mean-field scaling at this precision). Inconclusive if h > 0.1, whatever the interval contains: such an interval is too wide to count for or against the hypothesis.

## Analysis plan

Weighted least squares on the 5 log-log points (log L, log<|m|>). Point value: the mean over the 8 seeds of the chain means; its standard error is the standard deviation over seeds divided by sqrt(8); the error of log<|m|> is stderr / <|m|>, weights are its inverse square. The slope is the weighted least-squares slope over all 5 sizes (fit window fixed: L = 8 to 32). Interval: percentile bootstrap over seeds (the resampling unit; whole seeds drawn with replacement, the whole pipeline of seed mean, standard errors and weighted fit repeated per resample): 2000 resamples, bootstrap seed 0, the 2.5 % and 97.5 % quantiles of the resampled slopes. Implemented inline in `run.py` because the statistic is a weighted fit, which `bootstrap.py`'s scalar statistics do not cover; `tests/test_s002_estimators.py` checks the estimator and bootstrap on synthetic power laws with a known slope. Burn-in `n_therm` = 500 Wolff updates, chain length `n_meas` = 2000 updates per chain (pilot: tau_int of |m| at most about 3 updates at L = 32, so burn-in is more than 150 tau_int and each chain is more than 150 (tau_int + 2 delta tau_int)). Confirmatory seeds 0 to 7 are disjoint from the pilot seeds (100 and above). Random numbers only through `numpy.random.default_rng(seed)`.

Uncertainty and finite size. The interval is statistical only. Corrections to scaling at small L are a systematic effect that the interval does not contain; they are handled as follows: the fit window is fixed in advance to all five sizes for the verdict, and `result.json` also reports, as a sensitivity check that does not enter the verdict, the same fit and interval without L = 8 (sizes 12 to 32). The two slopes are reported side by side; a shift between them larger than the statistical half-width is reported as a finite-size systematic. Burn-in and the resampling scheme are the other fixed choices. With the pilot this shift is about 0.002, far from the distance of 0.875 between -1 and -1/8, so the verdict cannot depend on it.

## Stopping rules

Exactly the runs listed: 5 sizes x 8 seeds, one chain each, `n_therm` = 500 and `n_meas` = 2000 as in `params.yaml`. N follows from the pilot (`study.md`): expected 95 % half-width about 0.01 on the slope. No sizes, seeds or sweeps are added after results are seen; a longer or wider run would be a new study or a locked amendment.
