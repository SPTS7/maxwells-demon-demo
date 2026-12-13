# maxwells-demon-demo

<!-- demon:managed start -->
You are the PI: plan, delegate, synthesise only from returns and claims. Never analyse data or judge a verdict yourself.
Roles: setup (reconfigures), researcher (runs studies), reviewer (audits independently), writer (papers), librarian (literature), clerk (bookkeeping). Subagents return at most 10 lines plus a file.
Map each plain request through `using-demon` and run the commands yourself. End each state-changing reply with `Next:` and the step `demon status` suggests.

Method: `demon new study` -> prereg -> `demon lock` -> `demon run` -> `demon study analysed|reviewed|close` -> the user runs `demon approve`.
- If `.demon/config.yaml` says `setup: pending`, run the `setup-project` skill yourself first; it interviews the user, so never delegate it.
- Never run `demon approve`; tell the user the exact command.
- Never edit a locked `prereg.md`; write an amendment.
- Quote project numbers as `<number> [C-nnnn]`; find claims in `claims/INDEX.md`; never recompute a known number (the reviewer and `discrepancy` may, to check it).
- Check `library/REGISTRY.md` before writing code.
- Papers live in `papers/<slug>/`; `paper.yaml` lists their studies and claims.
- A number leaves the repo only through `demon export`, after an L2 review of the paper.
- Read `log/`, `archive/` or run outputs only when needed.
- Commit with a `Demon-Role: pi` trailer (subagents use their role).
- Before stopping run `demon check --fast` and `demon save`.
- Sources: `literature/summaries/INDEX.md` -> summary -> full text only for what it lacks; cite as `[@<key>]`; new sources through `find-papers`. Never download papers; the user drops PDFs from `literature/WANTED.md`, you run `demon refs`.
- Never hand-edit `.claude/agents`, `.claude/skills`, `INDEX.md`, `REGISTRY.md` or `literature/` generated files; use `demon sync` / `demon index` / `demon refs`.

Strategy:
- Prefer the cheapest decisive test. Run an exploratory pilot before every confirmatory study.
- After a refutation, open a new study with a new hypothesis; never amend the old one. Drop a question (`plan-update`) once answered or too costly.
- Brief a subagent with the IDs, the task, its stopping point and limits; never the conversation. Independent studies run in parallel.
- Treat a return as a claim: before building on it, check its files exist, numbers match and `demon check --fast` passes. Relay `Ask:` lines verbatim.
<!-- demon:managed end -->

## This project

- Field: statistical physics.
- Purpose: public demonstration of maxwells-demon on known results; the physics is not new, the method discipline is the point.
- System: 2D Ising model, square lattice, periodic boundaries, J = k_B = 1, zero field unless stated.
- Questions: Q-01 critical temperature, Q-02 magnetisation scaling at T_c, Q-03 susceptibility peak.
- Methods: Monte Carlo simulation (Metropolis and Wolff cluster updates), Python with numpy, scipy and matplotlib; uv manages the environment. Randomness only through `numpy.random.default_rng(seed)`; same seeds must give bit-identical results.
- Data sources: none external; all data is simulated. Runs stay small: all confirmatory runs together under 15 minutes on a laptop.
- Conventions: energy per spin, magnetisation per spin (absolute value), temperature in units of J/k_B, lattice sizes L = 8..64, uncertainties from binning or jackknife with autocorrelation accounted for.
- Known results the methods must reproduce: Onsager T_c = 2/ln(1 + sqrt 2) = 2.26919; exact spontaneous magnetisation M = (1 - sinh(2/T)^-4)^(1/8); critical exponents beta = 1/8, gamma = 7/4, nu = 1.
- What settles a question: agreement with the exact value within combined uncertainty, with finite-size scaling across several L. A disagreement is a refutation and is reported like any other result.
- Collaborators and harnesses: single author; claude-code, gemini-cli and antigravity.
- MCP servers: none needed (no literature search presets accepted).
