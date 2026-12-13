# maxwells-demon-demo

A public demonstration of [maxwells-demon](https://github.com/SPTS7/maxwells-demon) (`demon`), a command-line tool that enforces preregistration, provenance and human sign-off in a research project. The science is deliberately old: the 2D Ising model on a square lattice, with known exact answers. The point is the method discipline. Every number in the paper is tied to a locked preregistration, a recorded run, an independent review and the user's approval, and `demon check` fails when any link is missing.

The project opens in Claude Code, Gemini CLI and Antigravity (all three harnesses are configured).

## What the demo shows

| Study | Question | Verdict | Result |
|-------|----------|---------|--------|
| S-001 | Q-01 critical temperature, Binder-cumulant crossings | supported | T_c = 2.2675 ± 0.0013 (statistical) against the exact 2.2692, within the preregistered 0.010 for L <= 32 (claim C-0001) |
| S-002 | Q-02 magnetisation scaling at T_c, mean-field hypothesis | refuted | slope of log<abs m> against log L = -0.1238 (95 % interval -0.1294 to -0.1199) against the mean-field -1 (claim C-0002) |
| S-003 | Q-03 susceptibility peak | exploratory | confirms nothing: one chain per point, no uncertainties, no preregistered criterion; no claim |

S-001 and S-002 are confirmatory: the prediction and the criterion that would refute it were locked before the run. S-002 shows a refutation reported like any other result. The paper `ising-demo` (about two pages, in `papers/ising-demo/`) quotes only approved claims, and its exported copy carries no claim tags.

The uncertainties are statistical only. The finite-size error of S-001 is not estimated; the claim says "within 0.010 for L <= 32" and no more.

## Where to look

- `studies/`: the three studies, each with its preregistration, run script, runs, analysis, verdict and reviews.
- `claims/INDEX.md`: the approved claims.
- `papers/ising-demo/`: manuscript, figure scripts, figures with provenance files, paper review.
- [`TAMPER.md`](TAMPER.md): deliberate attempts to cheat the rules and what `demon` said.
- [`FRICTION.md`](FRICTION.md): what this demo found wrong with the tool (refusals that were unreasonable, mistakes it let through, steps that took too many commands), with the status of each entry (open or fixed). It lists 9 entries: 3 are fixed in the tool, 6 are open.
- [`paper/ising-demo.pdf`](paper/ising-demo.pdf): the paper, built from the LaTeX draft of `demon export` (4 pages), so it can be read without LaTeX.

## Reproduce

1. Clone the repository and enter it.
2. `uv sync`
3. `uv tool install git+https://github.com/SPTS7/maxwells-demon`
4. `demon check` (expect no errors).
5. Rerun the confirmatory runs without the cache, each as the recorded command of its study:
   `demon run S-001 --no-cache -- uv run python studies/S-001-critical-temperature/run.py`
   `demon run S-002 --no-cache -- uv run python studies/S-002-mean-field-scaling/run.py`
   Each rerun records a new run in your clone and needs a git identity there.

Both reproduced bit for bit in a clean clone: the output hashes equal those of the recorded runs (F-07 in `FRICTION.md` notes this is manual today).

Optional tools: `latexmk` builds the PDF from the LaTeX draft that `demon export` writes (`cd latex && latexmk -pdf main.tex`); `pdftotext` is used for literature matching and this demo does not need it.
