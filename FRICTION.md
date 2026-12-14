# Friction log

This log lists what the Ising demo found wrong with maxwells-demon while it was built: refusals that were unreasonable, mistakes the tool let through, and tasks that took too many commands. Entries F-01 to F-10 were all fixed in maxwells-demon 0.3.0; the short commit after each status is the fix in the `maxwells-demon` repository (F-07 and F-10 were re-checked in this demo). F-11 was found while verifying the 0.3.0 fixes and was fixed in 0.3.1.

One entry per incident. Kind is one of: blocked-wrongly, let-through-wrongly, too-many-steps.

## F-01 demon init commits with the global git identity
- Doing: creating the demo project with `demon init maxwells-demon-demo`, intending to use the repository-local noreply identity.
- Tool did: `demon init` made the commit `e0c7f52 chore: demon init` at once, using the global identity (a work email). The project-local identity can only be set after init returns, so the first commit is always authored with the global one. `git log -1 --format='%an <%ae>'` shows it.
- Should have: let the user pass the identity (for example `demon init --git-user-email ...` or honouring `GIT_AUTHOR_EMAIL`), or warn that the first commit used the global identity before a public push.
- Kind: let-through-wrongly
- Status: fixed in maxwells-demon 0.3.0 (6262522)

## F-02 lock accepts a preregistration with no number
- Doing: testing the gate on S-001: every `prereg.md` section filled with the single word `tbd`, then `demon lock S-001`.
- Tool did: printed `0 errors, 0 warnings`, then `locked S-001: 31db918...` and exited 0 (commit `31db918 lock: preregister S-001`). No section had a number, a tolerance or a criterion that could fail.
- Should have: refuse to lock when the Predictions section has no number, or the Falsification criterion names no threshold (even a crude check: at least one digit in each of those two sections).
- Kind: let-through-wrongly
- Status: fixed in maxwells-demon 0.3.0 (98e990b)

## F-03 a missing role trailer is a warning that only a history rewrite clears
- Doing: committing the Ising library and the S-001 prereg with a blank line between `Demon-Role:` and `Co-Authored-By:` (or without `Demon-Role:`).
- Tool did: `demon check` warned `role-trailer : 3 commits change the record without a Demon-Role trailer`. Git reads only the last paragraph as trailers, so `Demon-Role:` above a blank line is not seen. The warning names past commits; the only way to clear it was to rewrite those (unpushed) commits' messages.
- Should have: say in the commit guidance (AGENTS.md, `using-demon`) that all trailers go in one block at the end; and let a later commit acknowledge a past one (or warn once per commit range), so a pushed slip is not a warning forever.
- Kind: too-many-steps
- Status: fixed in maxwells-demon 0.3.0 (c85b9b5)

## F-04 the claim skill does not say that a claim's `refuted` is not a study's `refuted`
- Doing: recording C-0002 from S-002, whose verdict is `refuted` (mean-field slope -1 excluded), and then quoting it in the ising-demo manuscript.
- Tool did: I set the claim's status to `refuted` because its study's verdict was refuted. `demon check --fast` then reported `numbers` errors "claim C-0002 is refuted" for every tagged number, and the full check added `paper-claims`: "C-0002 is refuted", so the pre-commit hook rejected the manuscript. Fix: re-record the claim as `measured` (the observed slope) and re-review it. The cause is that the `claim` skill never explains that a claim's status `refuted` means the claim's own statement is false, unlike a study verdict `refuted`, which means the hypothesis failed; the mapping was natural to get wrong.
- Should have: the `claim` skill and the `demon new claim` help say so (a refuted hypothesis is recorded as a `measured` claim of what was observed), and `demon check` could warn when a claim marked `refuted` is the evidence of a closed study.
- Kind: too-many-steps
- Status: fixed in maxwells-demon 0.3.0 (d9174d6)

## F-05 the reviewer role asks for a verified citation on every cited claim
- Doing: L2 review of the paper.
- Tool did: the reviewer role's "`checks.citation` is `verified` for every cited claim" led RV-010 to block the paper because two measured claims had empty `checks`, though the code requires verified citations only for literature claims.
- Should have: role text matching the code.
- Kind: blocked-wrongly
- Status: fixed in maxwells-demon 0.3.0 (0c1f72c)

## F-06 a number spelled in words passes the untagged-number check
- Doing: adding a methodological note to the manuscript.
- Tool did: a decimal gave an untagged-number warning; the same value written in words passed with no warning.
- Should have: nothing obvious at a reasonable cost (a regex cannot read spelled numbers); the reviewer's L2 pass is the backstop.
- Kind: let-through-wrongly
- Status: fixed in maxwells-demon 0.3.0 (27b96e9)

## F-07 reproducing a run is a manual procedure
- Doing: checking that a clean clone reproduces S-001 and S-002 from their seeds.
- Tool did: no command for it. It took about six steps: clone, `uv sync`, set a git identity, `demon run <study> --no-cache -- <cmd>` per study (which records and commits a new confirmatory run in the clone), then compare the `outputs` hashes in two `metadata.json` files by hand. Both studies reproduced bit for bit.
- Should have: `demon run --verify <run_id>`: rerun the recorded command at the recorded commit without recording anything, and report per output file whether the hash matches.
- Kind: too-many-steps
- Status: fixed in maxwells-demon 0.3.0 (db88b56)
- Verified in the demo: `demon run --verify` reported `reproduces: 2/2 outputs identical` for both R-20261213-205703-95a49f and R-20261213-210247-5cc2fe (under 0.3.1 from any checkout; see F-11).

## F-08 two manuscript slips pass `demon check` and `demon export` but break the LaTeX build
- Doing: building the exported draft with `latexmk -pdf main.tex`.
- Tool did: the build stopped with `! You can't use `macro parameter character #' in math mode.` at `l.25 ...rangle}{3 \langle m^2 \rangle^2}, \quad {#` and later `LaTeX Warning: Reference `fig:binder' on page 1 undefined on input line 31.` (and `fig:scaling`, line 42). Causes in the manuscript: the equation label was written inside the display (`$$ ... \quad {#eq:binder}$$`) instead of after it (`$$ ... $$ {#eq:name}`), and the text refers to `@tbl:summary` while the table is labelled `{#tab:summary}`, so the reference stayed literal `@tbl:summary` in `main.tex`. `demon check` (latex rule, L2 review included) reported nothing and `demon export` wrote the draft without a warning.
- Should have: the `latex` rule flags a `{#eq:...}` inside `$$...$$` and an `@tbl:`/`@fig:`/`@eq:` reference with no matching label (and the `{#tab:}` versus `@tbl:` prefix pair deserves a hint).
- Kind: let-through-wrongly
- After the fix, `demon check` reported: "line 11: {#eq:binder} inside $$…$$: put the label after the closing $$, as $$…$$ {#eq:binder}" and "line 17: @tbl:summary: unsupported cross-reference prefix (use eq, fig or tab); did you mean @tab:summary?"
- Status: fixed in maxwells-demon 0.3.0 (9967b91)

## F-09 compiling the LaTeX draft in place makes the next `demon export` refuse
- Doing: running `latexmk -pdf main.tex` in `latex/` of the export, as `latex/README.md` says, then exporting again to the same folder.
- Tool did: `error: .../maxwells-demon-demo-export: latex/ differs from what demon wrote: latex/main.aux (not written by demon), latex/main.fdb_latexmk (not written by demon), latex/main.fls (not written by demon), latex/main.log (not written by demon), latex/main.out (not written by demon), latex/main.pdf (not written by demon); move or delete .../latex first`.
- Should have: ignore build products (`.aux`, `.log`, `.out`, `.fls`, `.fdb_latexmk`, `.pdf`, ...) in that check; only hand edits of `main.tex` and the other written files matter.
- Kind: too-many-steps
- Status: fixed in maxwells-demon 0.3.0 (f733d37)

## F-10 re-running `demon figure` gives different PDF bytes
- Doing: from a clean clone, `demon figure ising-demo` to check the figures reproduce.
- Tool did: both PDFs came out the same size but with different bytes (matplotlib writes the current time into the PDF's CreationDate), so the working tree went dirty, `binder.prov.json` and `scaling.prov.json` recorded new `output_sha256` values, and `demon export` then refused: `error: working tree is not clean; commit or remove changes first`. With `SOURCE_DATE_EPOCH=0` set, two runs give identical bytes. Export from the clean clone without re-running the figures works (50 files).
- Should have: `demon figure` sets `SOURCE_DATE_EPOCH` for figure scripts (for example from the commit time of the runs it reads), so a figure reproduces bit for bit like a run does.
- Kind: let-through-wrongly
- Status: fixed in maxwells-demon 0.3.0 (0a0a178)
- Verified in the demo: `demon figure ising-demo` run twice under 0.3.0 gave identical SHA-256 for binder.pdf (5dfd5c31...) and scaling.pdf (9e2058c0...); the committed PDFs were regenerated once.

## F-11 `demon run --verify` refuses in the current tree and points to a commit that lacks the run
- Doing: after `demon migrate --yes` and `demon sync` to 0.3.0, running `demon run --verify R-20261213-205703-95a49f` (and the S-002 run) in the project's main tree.
- Tool did: `error: R-20261213-205703-95a49f was made from different inputs (code, params, lock or environment); check out its commit c0a5b9c637454f59ded3efc2b8b95d2482538981 to verify it`. The tree had later tracked changes (S-003, tests, regenerated skills). Checking out c0a5b9c as advised gave `error: no recorded run R-20261213-205703-95a49f`, because the metadata records the lock commit and the run record itself is committed one commit later (c2aeb73; for S-002 950e007 then 4f04621). In a checkout of c2aeb73 / 4f04621 it worked: `reproduces: 2/2 outputs identical` for both (a few minutes each).
- Should have: say which commit holds the run record, or verify against the recorded commit's tree without a manual checkout (for example in a temporary worktree made by `demon run --verify` itself); at least do not point at a commit that cannot find the run.
- Kind: too-many-steps
- Status: fixed in maxwells-demon 0.3.1 (7d2583e)
- Verified in the demo: from the current tree under 0.3.1, `demon run --verify` checks each run out at its own commit in a temporary worktree and reported `reproduces: 2/2 outputs identical` for both runs, with no manual checkout and nothing left behind.
