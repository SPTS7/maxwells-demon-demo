# S-002 mean-field-scaling

Question: Q-02. Mode: confirmatory.

## Why
Mean-field theory predicts <|m|> ~ L^(-beta/nu) with beta/nu = 1 at criticality; the exact 2D value is 1/8. Measured at the exact T_c, so no temperature fit window is needed. The hypothesis is stated as mean-field theory says it; the expected outcome is a refutation, which is the point of the study: a refuted prediction is a result like any other.

## Design
5 sizes (8, 12, 16, 24, 32) at T = TC_EXACT, 8 seeds, one Wolff chain per (L, seed). Weighted log-log fit, percentile bootstrap over seeds. All inputs are in `params.yaml`; the estimators are in `run.py` and tested in `tests/test_s002_estimators.py`.

## Pilot (exploratory, `pilot.py` in this folder, run with `uv run python studies/S-002-mean-field-scaling/pilot.py`; seeds 100 to 115, never the confirmatory seeds 0 to 7)
- Wall time, one chain of 21000 updates (1000 burn-in + 20000), seed 100: L = 8 0.84 s, 12 1.47 s, 16 2.28 s, 24 4.73 s, 32 7.89 s.
- tau_int of |m| (blocking.py, 20000 updates after 1000 burn-in, seed 100): 1.52 (L=8), 1.79 (12), 2.34 (16), 2.67 (24), 2.81 (32); error 0.06 to 0.16; all plateau true. Burn-in of 500 is more than 150 tau_int; the minimum chain length 150 (tau_int + 2 delta tau_int) is about 470 updates at L = 32.
- Per-seed sd of the chain mean <|m|> over 16 seeds, n_meas = 4000: 0.0052 (L=8), 0.0048 (12), 0.0058 (16), 0.0087 (24), 0.0080 (32); relative 0.7 % to 1.3 %. For n_meas = 2000 expect about sqrt(2) larger (1 % to 1.8 %).
- Pilot slope (16 seeds, n_meas = 4000, unweighted np.polyfit of log seed-mean on log L, bootstrap over seeds, 1000 resamples): all five sizes -0.1224 (bootstrap sd 0.0027); sizes 12 to 32 -0.1249 (sd 0.0038). Exploratory, a lead only; it is far from the mean-field prediction -1 and close to the exact 1/8, as the case study expects.
- Sizing: at n_meas = 2000 with 8 seeds the slope sd is about 0.004 to 0.005, so the 95 % half-width is about 0.01. This resolves -1 from -1/8 (0.875 apart) about 80 times over; much less would do. 8 seeds and n_meas = 2000 are kept because each chain stays well above 150 (tau_int + 2 delta tau_int) and a smaller N would save only seconds.
- Wall time of the confirmatory run: 8 seeds in parallel, n_meas = 2000, 500 burn-in: 7.6 s on a 20-core machine (smoke run with seeds 100 to 107 into a scratch directory, not recorded as a run). Sequential cost is about 50 s of CPU; four cores need under 20 s. Well inside the 4 minute budget.
- Validation of the code: the library tests check the simulation against exact enumeration; the estimators are checked against synthetic power laws with known slope (`tests/test_s002_estimators.py`).
- Exploratory numbers cannot back a `measured` claim.
