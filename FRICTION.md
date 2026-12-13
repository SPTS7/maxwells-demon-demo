# Friction log

One entry per incident. Kind is one of: blocked-wrongly, let-through-wrongly, too-many-steps.

## F-01 demon init commits with the global git identity
- Doing: creating the demo project with `demon init maxwells-demon-demo`, intending to use the repository-local noreply identity.
- Tool did: `demon init` made the commit `e0c7f52 chore: demon init` at once, using the global identity (a work email). The project-local identity can only be set after init returns, so the first commit is always authored with the global one. `git log -1 --format='%an <%ae>'` shows it.
- Should have: let the user pass the identity (for example `demon init --git-user-email ...` or honouring `GIT_AUTHOR_EMAIL`), or warn that the first commit used the global identity before a public push.
- Kind: let-through-wrongly
- Status: open

## F-02 lock accepts a preregistration with no number
- Doing: testing the gate on S-001: every `prereg.md` section filled with the single word `tbd`, then `demon lock S-001`.
- Tool did: printed `0 errors, 0 warnings`, then `locked S-001: 31db918...` and exited 0 (commit `31db918 lock: preregister S-001`). No section had a number, a tolerance or a criterion that could fail.
- Should have: refuse to lock when the Predictions section has no number, or the Falsification criterion names no threshold (even a crude check: at least one digit in each of those two sections).
- Kind: let-through-wrongly
- Status: open

## F-03 a missing role trailer is a warning that only a history rewrite clears
- Doing: committing the Ising library and the S-001 prereg with a blank line between `Demon-Role:` and `Co-Authored-By:` (or without `Demon-Role:`).
- Tool did: `demon check` warned `role-trailer : 3 commits change the record without a Demon-Role trailer`. Git reads only the last paragraph as trailers, so `Demon-Role:` above a blank line is not seen. The warning names past commits; the only way to clear it was to rewrite those (unpushed) commits' messages.
- Should have: say in the commit guidance (AGENTS.md, `using-demon`) that all trailers go in one block at the end; and let a later commit acknowledge a past one (or warn once per commit range), so a pushed slip is not a warning forever.
- Kind: too-many-steps
- Status: open

## F-04 the claim skill does not say that a claim's `refuted` is not a study's `refuted`
- Doing: recording C-0002 from S-002, whose verdict is `refuted` (mean-field slope -1 excluded), and then quoting it in the ising-demo manuscript.
- Tool did: I set the claim's status to `refuted` because its study's verdict was refuted. `demon check --fast` then reported `numbers` errors "claim C-0002 is refuted" for every tagged number, and the full check added `paper-claims`: "C-0002 is refuted", so the pre-commit hook rejected the manuscript. Fix: re-record the claim as `measured` (the observed slope) and re-review it. The cause is that the `claim` skill never explains that a claim's status `refuted` means the claim's own statement is false, unlike a study verdict `refuted`, which means the hypothesis failed; the mapping was natural to get wrong.
- Should have: the `claim` skill and the `demon new claim` help say so (a refuted hypothesis is recorded as a `measured` claim of what was observed), and `demon check` could warn when a claim marked `refuted` is the evidence of a closed study.
- Kind: too-many-steps
- Status: open

## F-05 the reviewer role asks for a verified citation on every cited claim
- Doing: L2 review of the paper.
- Tool did: the reviewer role's "`checks.citation` is `verified` for every cited claim" led RV-010 to block the paper because two measured claims had empty `checks`, though the code requires verified citations only for literature claims.
- Should have: role text matching the code.
- Kind: blocked-wrongly
- Status: fixed in 0c1f72c

## F-06 a number spelled in words passes the untagged-number check
- Doing: adding a methodological note to the manuscript.
- Tool did: a decimal gave an untagged-number warning; the same value written in words passed with no warning.
- Should have: nothing obvious at a reasonable cost (a regex cannot read spelled numbers); the reviewer's L2 pass is the backstop.
- Kind: let-through-wrongly
- Status: open

## F-07 reproducing a run is a manual procedure
- Doing: checking that a clean clone reproduces S-001 and S-002 from their seeds.
- Tool did: no command for it. It took about six steps: clone, `uv sync`, set a git identity, `demon run <study> --no-cache -- <cmd>` per study (which records and commits a new confirmatory run in the clone), then compare the `outputs` hashes in two `metadata.json` files by hand. Both studies reproduced bit for bit.
- Should have: `demon run --verify <run_id>`: rerun the recorded command at the recorded commit without recording anything, and report per output file whether the hash matches.
- Kind: too-many-steps
- Status: open
