---
id: RV-012
target: ising-demo
level: L2
reviewer: Simão Sá
reviewed_commit: 7bf4152b31fc2fee07bd82b23d7b8914264031df
findings:
  fatal: 0
  major: 0
  minor: 2
  nit: 0
result: passed
---

## Findings

Reviewed paper ising-demo (L2) at commit 7bf4152: `paper.yaml`, `manuscript/main.md`, C-0001, C-0002, both `.prov.json`, `result.json` of R-20261213-205703-95a49f and R-20261213-210247-5cc2fe, prereg falsification criteria and verdicts of S-001/S-002. No FATAL or MAJOR finding. Changes since RV-011 are two lines in `main.md` (equation label, table reference).

Checked:
- `demon check`: 0 errors, 0 warnings. No amendments; criteria locked. The second S-001 run (R-20261213-205707-95a49f) is a cache hit of the cited run, same outputs.
- Recomputed from outputs: tc 2.267508 +/- 0.001251 J/k_B (quoted 2.2675 +/- 0.0013); |2.2675 - 2.2692| = 0.0017 <= 0.010; slope -0.123811, 95 % interval [-0.129447, -0.119939], half-width 0.00475 (quoted -0.1238, -0.1294, -0.1199); L=8 dropped -0.1203. All match the claims, with units and conditions (8 seeds, L <= 32, T_c exact).
- The criteria could have failed: S-001 tolerance 0.010 against an estimate 0.0017 away, with pair crossings 0.0063 apart; S-002 gap to -1 is about 180 half-widths, and h = 0.00475 <= 0.1.
- No sentence exceeds its claim: statistical-only error, tolerance-only agreement and the untested -1/8 comparison are all stated; S-003 is labelled exploratory with no claim.
- Figures: output SHA-256 of binder.pdf and scaling.pdf and the run output hashes in both sidecars match the files on disk.

### MINOR
- m-1 `manuscript/main.md` Introduction: Onsager 2.2692 and the exact ratio -1/8 are literature values with no `[@key]` or verified citation (carried over from RV-011 m-3). Context only; add a verified citation before a venue submission.
- m-2 `manuscript/main.md` Result 2: "a t-interval over the per-seed slopes is somewhat wider" is not backed by a claim or output in the repo. It does not affect the conclusion; cite a computation or drop the clause.
