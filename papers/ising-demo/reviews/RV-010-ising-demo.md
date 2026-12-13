---
id: RV-010
target: ising-demo
level: L2
reviewer: Simão Sá
reviewed_commit: 004e152ba3e4e5003356b5681644b2cbac22f457
findings:
  fatal: 0
  major: 1
  minor: 2
  nit: 0
result: blocked
---

## Findings

Reviewed paper ising-demo (L2) at commit 004e152: `paper.yaml`, `manuscript/main.md`, claims C-0001 and C-0002, both figure sidecars, the S-001 and S-002 preregs, verdicts, analyses and `result.json` files. No FATAL finding.

Checked and found sound:
- Numbers: every quoted value matches the claim and the run output (tc 2.267508 +/- 0.001251, rounds to 2.2675 +/- 0.0013; pair crossings 2.2643 and 2.2707; |diff| 0.0017 <= 0.010; slope -0.123811, interval [-0.129447, -0.119939]). Units (J/k_B, dimensionless) and "statistical only, 8 seeds" are stated.
- Status: no sentence exceeds its claim. The text says "agreement within tolerance", not a determination to 0.0013; the -1/8 comparison is flagged as not the tested hypothesis; S-003 is labelled exploratory and supports no claim.
- Figures: output and script SHA-256 and run output hashes in both `.prov.json` match the files now on disk; the run commits match `metadata.json` (clean tree). The binder figure shows the crossing band and exact Tc as described.
- Method: criteria unchanged since lock, no amendments (per the L1 reviews RV-006/008 and RV-007/009; the second S-001 run R-20261213-205707-95a49f is a recorded cache hit with identical bytes).

### MAJOR
- M-1 `claims/C-0001.md`, `claims/C-0002.md` (frontmatter): `checks: {}` on both, so `checks.citation` is not `verified`; the paper cites both claims and the L2 rule requires it. Also `demon check` reports 8 errors: both claims and both closed studies are pending `demon approve`, so the manuscript quotes pending claims (`pending-use`, `paper-claims`). Fix: run the citation check on each claim, then the user runs `demon approve` on S-001, S-002, C-0001, C-0002 (RV-008 and RV-009 passed at L1 for the current commit), then re-review.

### MINOR
- m-1 `manuscript/main.md` Result 2: the bootstrap half-width 0.0048 is probably optimistic at 8 seeds (per-seed slopes spread about 0.0085, giving about +/- 0.007 by a t-interval; RV-009). The text says "rests on 8 seeds"; consider saying the half-width is a small-sample lower estimate. Conclusion unaffected (gap to -1 is about 180 half-widths).
- m-2 `manuscript/main.md` Result 2: "the mean-field hypothesis is refuted" is stated for the 2D Ising model at L <= 32 with L = 8 to 32 fit; add "for the 2D Ising model" explicitly (the claim itself says "excludes the value -1").
