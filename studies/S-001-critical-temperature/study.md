# S-001 critical-temperature

Question: Q-01. Mode: confirmatory.

## Why
Binder cumulant crossings of different L meet at T_c in the thermodynamic limit. This is the cheapest decisive test that the Wolff code and the estimator reproduce the exact T_c = 2.26919 (Onsager).

## Design
3 sizes (8, 16, 32), 15 temperatures (2.20 to 2.34), 8 seeds, one Wolff chain per (L, T, seed). Crossings by linear interpolation of the seed-averaged curves, mean over the pairs (8,16) and (16,32), bootstrap over seeds. All inputs are in `params.yaml`.

## Pilot (exploratory, plain scripts outside `demon run`; seeds 100 and above, never the confirmatory seeds 0 to 7)
- Wall time, one chain, L = 32, T = 2.27: 0.76 s for 200 + 2000 updates (0.35 ms per update); L = 16: 0.24 s; L = 8: 0.12 s. All three sizes cost about 0.52 ms per update and chain; the full run is 120 chains per size.
- tau_int (blocking.py, 20000 updates after 1000 burn-in, seed 100, T = 2.27): m^2: 1.57 (L=8), 2.15 (L=16), 2.84 (L=32); m^4: 1.44, 2.03, 2.75. All plateau true. tau_int error about 0.06 to 0.16. Burn-in of 500 updates is more than 150 tau_int.
- Variance per resampling unit (the seed), at T = 2.27, sd of U over seeds: n_meas = 6000, 8 seeds: 0.0014 (L=8), 0.0029 (L=16), 0.0045 (L=32); n_meas = 10000, 16 seeds: 0.0014, 0.0021, 0.0029.
- Per-seed crossing estimate (mean of the two pairs, one seed alone): sd 0.0070 (n_meas 4000, 8 seeds), 0.0071 (6000, 8 seeds), 0.0043 (10000, 16 seeds). sd x sqrt(n_meas) is 0.44, 0.55, 0.43; use 0.5 to be conservative.
- Sizing: delta = 1.96 sd / sqrt(8) <= 0.005 requires sd <= 0.0072. With n_meas = 8000, sd about 0.5 / sqrt(8000) = 0.0056, so the 95 % half-width is about 0.0039. The skill's N = (2 sigma_unit / delta)^2 gives 5.5 to 8 units for sigma_unit 0.0043 to 0.0071 at delta = 0.005; 8 seeds suffice at n_meas = 8000.
- Wall time of the confirmatory run: seeds run in parallel (8 processes), 45 chains (3 sizes x 15 temperatures) of 8500 updates per seed. Measured: 8 seeds in parallel, n_meas = 6000, 500 burn-in, 162 s wall on a 20-core machine; scaled to n_meas = 8000 (8500 vs 6500 updates), about 210 s. A single process would take about 8 times longer per core used, so 4 cores need about 7 minutes. The sequential estimate (0.52 ms per update summed over sizes) understates this by a factor of about 3 because parallel processes share cores and caches.
- Pilot crossing (16 seeds, n_meas = 10000, seeds 100 to 115, exploratory): tc = 2.2653 +/- 0.0011 (bootstrap stderr), pair crossings 2.2636 (8,16) and 2.2671 (16,32). 0.0039 below the exact 2.2692, inside the tolerance 0.010; consistent with a small finite-size shift. This is a lead only, never a confirmation.
- Validation of the code: the library tests (`tests/test_ising.py`) check the simulation against exact enumeration; the pilot crossing above reproduces T_c to within 0.004.
- Pilot scripts are not part of the repository; exploratory numbers cannot back a `measured` claim.
