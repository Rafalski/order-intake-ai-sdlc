# Change review

Prepare a small branch from the exact inspected `main` commit. Include the
regression test and implementation change in the review. Limit the change to the
processor and its tests unless a reviewer explicitly expands the scope.

Before publishing the branch, show the base SHA, changed paths, exact diff,
reproduction result and local verification result to the reviewer. Approval must
refer to that proposal; a changed diff or base requires a new review.

After publication, link the branch commit and its CI run. Report pending, failed
or successful CI accurately. A proposed fix awaits code review even when all
checks pass. Do not merge, deploy, modify Actions, change secrets or replay input
as part of preparing a fix.
