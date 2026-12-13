# Two preregistered Monte Carlo tests on the 2D Ising model

## Introduction

The two-dimensional Ising model on a square lattice with periodic boundaries has an exact critical temperature, the Onsager value 2.2692 in units of $J/k_B$, and exact critical exponents. This note reports two preregistered, confirmatory Monte Carlo studies that test these known results, and one exploratory study that confirms nothing. The physics is not new; the point is that each result is tied to a preregistration, a recorded run and an independent review.

## Method

We simulate the model with $J = k_B = 1$ and zero field, using Wolff cluster updates. Every run starts from a seeded generator, so the same seeds give bit-identical results. Uncertainties come from a bootstrap over whole seeds, 8 seeds per point, repeating the whole analysis in each resample. The Binder cumulant of the magnetisation per spin $m$ is

$$U = 1 - \frac{\langle m^4 \rangle}{3 \langle m^2 \rangle^2}, \quad {#eq:binder}$$

and curves of $U(T)$ for different $L$ cross near the critical temperature. Study S-001 used lattice sizes 8, 16 and 32 on the grid $T = 2.20$ to $2.34$ in steps of 0.01, with 500 thermalisation and 8000 measurement sweeps. Study S-002 used sizes 8, 12, 16, 24 and 32 at the exact $T_c$, with 500 thermalisation and 2000 measurement sweeps.

## Result 1: the critical temperature

The crossings of the Binder curves for the pairs (8, 16) and (16, 32) average to $T_c =$ 2.2675 ± 0.0013 [C-0001] (statistical), within 0.010 [C-0001] of the exact 2.2692 for lattice sizes up to 32 (@fig:binder, @tbl:summary). The error is statistical only: the finite-size error is not estimated and is covered only by the tolerance of 0.010 [C-0001], so we claim agreement within that tolerance and not a determination to 0.0013 [C-0001].

![Binder cumulant against temperature for three lattice sizes. Error bars are standard errors over 8 seeds. The grey band is the crossing estimate and its statistical error; the dashed line is the exact $T_c$.](../figures/binder.pdf){#fig:binder}

## Result 2: the magnetisation scaling

Mean-field theory predicts $\langle|m|\rangle \propto L^{-1}$ at $T_c$, a slope of $-1$ [C-0002] on logarithmic axes. The measured slope is $-0.1238$ [C-0002], with a 95 % bootstrap interval of $-0.1294$ [C-0002] to $-0.1199$ [C-0002] (@fig:scaling). The interval excludes the mean-field value, so the mean-field hypothesis is refuted for the 2D Ising model. The slope is consistent with the exact exponent ratio $-1/8$, but that comparison was not the hypothesis under test. The interval is statistical only and rests on 8 seeds; with so few seeds the bootstrap interval is a small-sample estimate and likely somewhat optimistic (a t-interval over the per-seed slopes gives about plus or minus seven thousandths), which does not affect the conclusion.

![Mean magnetisation per spin against linear size at $T_c$, on logarithmic axes. Error bars are standard errors over 8 seeds. The solid line has the fitted slope and the dashed line the mean-field slope.](../figures/scaling.pdf){#fig:scaling}

| Study | Quantity | Result | Exact or mean-field value |
|-------|----------|--------|---------------------------|
| S-001 | $T_c$ | 2.2675 [C-0001] | 2.2692 |
| S-002 | magnetisation slope | $-0.1238$ [C-0002] | $-1$ [C-0002] |

Table: Confirmatory results with the value each was tested against. {#tab:summary}

## An exploratory study

A third study, S-003, looked at the peak of the susceptibility for three lattice sizes. It was exploratory: one chain per point, no uncertainties and no preregistered criterion. It supports no claim, and nothing in it is a result of this paper. A confirmatory study would be needed to say anything about the susceptibility.
