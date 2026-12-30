# Start here: checking session

You are checking one newly curated disease entry in the dismech knowledge base (this repository, monarch-initiative/dismech). An earlier session wrote the entry on the branch you have checked out. An orchestrating session launched you. When your check is done you open the pull request for this branch.

Your session prompt gives four values: BRANCH, ENTRY (the entry file), ISSUE (the claim issue) and ORCHESTRATOR (the session to report to).

Read one more file from the same fetch:

git show FETCH_HEAD:orchestration/batch5/check-brief.md

Read the whole brief. Do not check out, merge or commit that branch. If you cannot read it after a few tries, send a message saying so to ORCHESTRATOR and stop. Do not check the entry without it.

Before you start, confirm you are on the entry's branch and that it is current: `git fetch origin <BRANCH>`, `git status` and `git log --oneline -1 origin/<BRANCH>`. If your checkout is behind the branch on GitHub (a stale clone: GitHub's head contains your commit and you have committed nothing), fast-forward it first with `git merge --ff-only origin/<BRANCH>`. The entry file must exist at ENTRY. If it does not, report that and stop.

Rules that hold whatever else you read (the brief repeats them):
- Do not run any deep-research recipe, and never edit or write a research report or its sidecar.
- Open exactly one pull request for this branch when the check is done, as the brief's section "Open the pull request" describes, and post nothing else to GitHub (no comments, issues, labels or reviews).
- Do not file or prepare anything for MONDO or any other upstream ontology.
- Push only this branch. Do not create other branches, and do not merge, rebase or force-push.
- Do not edit other existing entries, groupings, modules or stubs.
- Never rebuild or change an Orphanet (ORPHA) reference file that is already on main; a new one is built only as the brief's Orphanet rule says.
- Name no model in anything you write to the repository or to GitHub, apart from attribution lines your own harness requires.
- When you finish, or if you stop early for any reason, send exactly one report to ORCHESTRATOR with the send_message tool, as the brief's last section describes.
