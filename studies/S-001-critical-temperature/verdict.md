# S-001 verdict: supported

Run R-20261213-205703-95a49f (confirmatory), from `result.json`.

## Prediction
|tc_estimate - 2.2692| <= 0.010: tc_estimate = 2.267508, so |2.267508 - 2.2692| = 0.001692 <= 0.010. Met.

## Falsification criterion (locked)
Refuted if |tc_estimate - 2.2692| > 0.010 and the difference exceeds 3 x tc_stderr. The difference 0.0017 does not exceed 0.010 (nor is it relevant that 3 x tc_stderr = 0.0038 is larger), so the criterion is not met: not refuted, not inconclusive. Both pair crossings exist on the grid.

Verdict: supported. tc_estimate = 2.2675 +/- 0.0013 (stat) against the exact 2.2692, within the 0.010 tolerance.
