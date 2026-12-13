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
