# Start here: older pull request (deep-research report and review answer)

You are finishing one pull request in the dismech knowledge base (this repository, monarch-initiative/dismech). It adds one disease entry, it was opened on 9 or 10 December 2026, and its branch is the one you have checked out. An orchestrating session launched you.

Your session prompt gives four values: PR (the pull request number), BRANCH, DR_MODEL (the model the deep-research recipe is pinned to) and ORCHESTRATOR (the session to report to).

Read two more files from the same fetch, in this order, each of them whole:

git show FETCH_HEAD:orchestration/batch5/review-fix-brief.md
git show FETCH_HEAD:orchestration/batch5/older-fix-brief.md

The first is the brief every review-fix session follows. The second says what is different for a pull request of this age, and it wins wherever the two disagree. Do not check out, merge or commit that branch. If you cannot read both files after a few tries, send a message saying so to ORCHESTRATOR and stop. Do not change the entry without them.

Before you start, confirm you are on the pull request's branch and that it is current: `git fetch origin <BRANCH>`, `git status` and `git log --oneline -1 origin/<BRANCH>`. If the branch you have is not BRANCH, report that and stop. If your checkout is behind the branch on GitHub (a stale clone: GitHub's head contains your commit and you have committed nothing), fast-forward it first with `git merge --ff-only origin/<BRANCH>`; the pull request's head commit is the one you work from.

Rules that hold whatever else you read (the briefs repeat them):
- Never dismiss a review, approve, merge, close or reopen the pull request, or change its labels, assignees or reviewers. Do not ask for a review: your push starts the next one.
- One push. Everything you change goes into it. Do not push while a review is running.
- Push only this branch. Do not create other branches, and never amend, rebase or force-push. Merge main once, at the start, as the older-pull-request brief says.
- Post exactly one comment on the pull request, after the push. Correct the pull-request description as the older-pull-request brief says. Nothing else on GitHub.
- Run the deep-research recipe that the older-pull-request brief names, and no other. Never edit or write a research report or its sidecar by hand.
- Do not edit other existing entries, groupings, modules or stubs (deleting this entry's own stub is the one exception).
- Do not fetch, rebuild, add or cite any new Orphanet (ORPHA) reference file.
- Do not file or prepare anything for MONDO or any other upstream ontology.
- Name no model and mention nobody with an @ sign in anything you write to the repository or to GitHub, apart from attribution lines your own harness requires. The deep-research report's own frontmatter is generated provenance: leave it as generated.
- When you finish, or if you stop early for any reason, send exactly one report to ORCHESTRATOR with the send_message tool, as the briefs describe.
