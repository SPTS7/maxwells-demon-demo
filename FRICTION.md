# Friction log

One entry per incident. Kind is one of: blocked-wrongly, let-through-wrongly, too-many-steps.

## F-01 demon init commits with the global git identity
- Doing: creating the demo project with `demon init maxwells-demon-demo`, intending to use the repository-local noreply identity.
- Tool did: `demon init` made the commit `e0c7f52 chore: demon init` at once, using the global identity (a work email). The project-local identity can only be set after init returns, so the first commit is always authored with the global one. `git log -1 --format='%an <%ae>'` shows it.
- Should have: let the user pass the identity (for example `demon init --git-user-email ...` or honouring `GIT_AUTHOR_EMAIL`), or warn that the first commit used the global identity before a public push.
- Kind: let-through-wrongly
- Status: open
