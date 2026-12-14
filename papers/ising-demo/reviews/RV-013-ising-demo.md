---
id: RV-013
target: ising-demo
level: L2
reviewer: Simão Sá
reviewed_commit: bc160bf1396fe8cd0c61a25ff80b3ba10ab58ccf
findings:
  fatal: 0
  major: 0
  minor: 2
  nit: 0
result: passed
---

## Findings

Reviewed paper ising-demo (L2) at commit bc160bf: `paper.yaml`, `manuscript/main.md`, C-0001, C-0002, both `.prov.json`, `result.json` and outputs of R-20261213-205703-95a49f and R-20261213-210247-5cc2fe, prereg criteria and verdicts of S-001/S-002. Since RV-012 (7bf4152) the manuscript, claims and studies are unchanged (git diff empty); only the two figure PDFs and their sidecars were regenerated under 0.3.0.

Checked:
- `demon check`: 0 errors, 0 warnings.
- Recomputed from outputs: tc 2.267508 +/- 0.001251 J/k_B (quoted 2.2675 +/- 0.0013); pair crossings 2.2643 and 2.2707 (differ by 0.0063, as C-0001 states); |2.2675 - 2.2692| = 0.0017 <= 0.010; slope -0.123811, 95 % interval [-0.129447, -0.119939] (quoted -0.1238, -0.1294, -0.1199); L=8 dropped -0.1203. All match the claims, with units and conditions (8 seeds, L <= 32, exact T_c).
- The criteria could have failed: tolerance 0.010 against a crossing spread of 0.0063; the slope gap to -1 is about 180 half-widths (0.00475).
- No sentence exceeds its claim: statistical-only error, tolerance-only agreement and the untested -1/8 comparison are stated; S-003 is labelled exploratory with no claim.
- Figures: SHA-256 of binder.pdf (5dfd5c31...) and scaling.pdf (9e2058c0...) equal the sidecar output hashes; run output hashes (binder.csv, absm.csv, both result.json) equal the sidecar values.

### MINOR
- m-1 `manuscript/main.md` Introduction: Onsager 2.2692 and the exact ratio -1/8 are literature values with no `[@key]` or verified citation (carried over from RV-012 m-1). Add a verified citation before a venue submission.
- m-2 `manuscript/main.md` Result 2: "a t-interval over the per-seed slopes is somewhat wider" is not backed by a claim or output in the repo (carried over from RV-012 m-2). Cite a computation or drop the clause.
