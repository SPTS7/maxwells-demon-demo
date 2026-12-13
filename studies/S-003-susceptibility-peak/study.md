# S-003 susceptibility-peak

Question: Q-03

Why: a look-around at where the susceptibility chi(T) peaks for L in {8, 16, 32}, before any
confirmatory study of Q-03.

Design: Wolff-updated Ising chain per (L, T) on a grid of T around T_c = 2.26919, seeds 200 and
up. chi = L^2 (<m^2> - <|m|>^2) / T per spin. The peak is the grid temperature with the largest
chi, refined by a parabola through the three points around it.

Status: exploratory and never locked. It can never back a `measured` claim.
