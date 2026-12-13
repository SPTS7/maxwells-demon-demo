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
