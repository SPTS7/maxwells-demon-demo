---
id: RV-011
target: ising-demo
level: L2
reviewer: Simão Sá
reviewed_commit: 0e91fd00f61a8cfcf0bd27adf79bebd1052d27d2
findings:
  fatal: 0
  major: 0
  minor: 1
  nit: 0
result: passed
---

## Findings

Reviewed paper ising-demo (L2) at commit 0e91fd0: `paper.yaml`, `manuscript/main.md`, C-0001, C-0002, both `.prov.json`, both run `result.json`. Re-review after RV-010 (M-1, m-1, m-2). No FATAL or MAJOR finding.

Prior findings:
- M-1 resolved: `demon check` reports 0 errors, 0 warnings; S-001, S-002, C-0001, C-0002 are approved (commits d03719c to 73e76d4). Both claims are `measured`, not literature claims, so `checks.citation` does not apply to them.
- m-1 resolved: Result 2 now says the bootstrap interval is a small-sample, likely optimistic estimate, and the conclusion is unaffected.
- m-2 resolved: "refuted for the 2D Ising model" is in the text.

Checked:
- Numbers recomputed from outputs: tc 2.267508 +/- 0.001251 (2.2675 +/- 0.0013 J/k_B); pair crossings 2.264344 and 2.270672 (the claim's 2.2643 and 2.2707); |2.2675 - 2.2692| = 0.0017 <= 0.010; slope -0.123811, 95 % interval [-0.129447, -0.119939] (quoted -0.1238, -0.1294, -0.1199); L=8 dropped gives -0.1203 (in the claim). The gap to -1 is about 180 half-widths, so the interval could have met the criterion and did not.
- Status: no sentence exceeds its claim. Statistical-only error, tolerance-only agreement and the not-tested -1/8 comparison are stated; S-003 is labelled exploratory with no claim.
- Figures: output SHA-256 and run output hashes in both sidecars match the files on disk (result.json and csv for R-20261213-205703-95a49f and R-20261213-210247-5cc2fe); no untracked or modified files under studies.
- Method: no amendments; the L1 reviews passed (RV-006/008, RV-007/009).

### MINOR
- m-3 `manuscript/main.md` Introduction: the Onsager value 2.2692 and the exact ratio -1/8 are literature values with no `[@key]` and no verified citation. They are only context (the tested comparison uses C-0001's `tc_exact`), so nothing is overstated; add a verified citation if the paper goes to a venue.
