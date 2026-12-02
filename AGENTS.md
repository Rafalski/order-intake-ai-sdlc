# Repository instructions

Use Python 3.12+ and the standard library for application code and tests.
Read the knowledge pages before changing validation behavior. Keep rejected
records visible and preserve the documented output shape.

Run `python -m unittest discover -s tests -v`, `python -m ruff check .` and
`python -m ruff format --check .` before publishing a change. Add regression
coverage to the existing suite and confirm it reproduces the reported defect
before changing the implementation.

Work on a new branch based on the inspected `main` commit. Present the exact diff
for approval before publishing. Do not modify CI, dependencies, these instructions
or knowledge contracts as part of a processing fix without explicit authorization.
Do not merge, deploy or replay a batch as part of preparing a change for review.
