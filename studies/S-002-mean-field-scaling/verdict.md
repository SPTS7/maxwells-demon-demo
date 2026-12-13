# S-002 verdict: refuted

Run R-20261213-210247-5cc2fe (confirmatory), from `result.json`.

## Prediction
Mean-field theory predicted <|m|> proportional to L^(-beta/nu) with beta/nu = 1, a slope of -1.0 for log<|m|> against log L.

## Falsification criterion (locked)
With h = (slope_ci_high - slope_ci_low) / 2: refuted if the 95 % interval excludes -1.0 and h <= 0.1; supported if it contains -1.0 and h <= 0.1; inconclusive if h > 0.1.
- h = (-0.11994 - (-0.12945)) / 2 = 0.00475 <= 0.1, so the precision condition holds.
- The interval [-0.1294, -0.1199] does not contain -1.0 (its lower end is above -0.13, 0.87 from -1.0).
- Both conditions of "refuted" are met.

Verdict: refuted. The prediction failed. The 2D Ising model does not follow mean-field scaling at criticality: the measured slope is -0.1238 (95 % interval -0.1294 to -0.1199, statistical only, 8 seeds), not -1.0. The fit without L = 8 gives -0.1203, so the result does not depend on the smallest size. The measured slope is consistent with the exact beta/nu = 1/8, but that comparison was not the hypothesis under test.
