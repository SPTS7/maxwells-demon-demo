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
- [`FRICTION.md`](FRICTION.md): what this demo found wrong with the tool (refusals that were unreasonable, mistakes it let through, steps that took too many commands), with the status of each entry (open or fixed). It lists 11 entries: 10 found while building the demo and fixed in maxwells-demon 0.3.0, and F-11, found while verifying those fixes and fixed in 0.3.1. None is open.
- [`paper/ising-demo.pdf`](paper/ising-demo.pdf): the paper, built from the LaTeX draft of `demon export` (4 pages), so it can be read without LaTeX.

## Reproduce

1. Clone the repository and enter it.
2. `uv sync`
3. `uv tool install "git+https://github.com/SPTS7/maxwells-demon@v0.4.0"`
4. `demon check` (expect no errors).
5. Check that each confirmatory run reproduces (each is re-run at its own commit in a temporary worktree, so this works from a fresh clone):
   `demon run --verify R-20261213-205703-95a49f`
   `demon run --verify R-20261213-210247-5cc2fe`
   Each prints `reproduces: 2/2 outputs identical` and records nothing.
6. Figures reproduce byte for byte: `demon figure ising-demo` twice gives identical PDFs.

Fallback without `--verify`: rerun a study with `demon run S-001 --no-cache -- uv run python studies/S-001-critical-temperature/run.py` (same for S-002) and compare the output hashes in the two `metadata.json` files; this records a new run and needs a git identity.

Optional tools: `latexmk` builds the PDF from the LaTeX draft that `demon export` writes (`cd latex && latexmk -pdf main.tex`); `pdftotext` is used for literature matching and this demo does not need it.
