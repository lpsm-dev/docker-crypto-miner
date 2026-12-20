# Local checks

Install Task, Lefthook and Gitleaks on PATH. Additional tools for these hooks
include Python 3, Commitizen (`cz`). Install the Commitizen CLI with
`uv tool install commitizen==4.20.1`.

Review existing Git hooks first. Preserve personal scripts and retire any
old framework launcher before running `task hooks` in this checkout.
Run `lefthook validate` and `lefthook run pre-commit` to test the install.

`task staged` checks whitespace and secrets in the index. Lefthook adds
file checks on commit, checks the commit message and runs `task check`
before push. File linters read the working copy of staged paths.
