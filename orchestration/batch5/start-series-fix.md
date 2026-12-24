# Start here: series pull request (repair and review answer)

You are finishing one pull request in the dismech knowledge base (this repository, monarch-initiative/dismech). It was opened in early December 2026 by another session, it curates a series or a grouping and so changes several files, and its branch is the one you have checked out. An orchestrating session launched you.

Your session prompt gives PR (the pull request number), BRANCH, DR_MODEL, ORCHESTRATOR (the session to report to) and a SITUATION line saying what blocked the pull request when you were launched. The situation line is a starting point, not a fact: read the pull request's state yourself.

Read two more files from the same fetch, in this order, each of them whole:

git show FETCH_HEAD:orchestration/batch5/review-fix-brief.md
git show FETCH_HEAD:orchestration/batch5/series-fix-brief.md

The first is the brief every review-fix session follows; it was written for a pull request that adds one entry. The second says what is different for a pull request like this one, and it wins wherever the two disagree. Do not check out, merge or commit that branch. If you cannot read both files after a few tries, send a message saying so to ORCHESTRATOR and stop. Change nothing without them.

Before you start, confirm you are on the pull request's branch and that it is current: `git fetch origin <BRANCH>`, `git status` and `git log --oneline -1 origin/<BRANCH>`. If the branch you have is not BRANCH, report that and stop. If your checkout is behind the branch on GitHub (a stale clone: GitHub's head contains your commit and you have committed nothing), fast-forward it first with `git merge --ff-only origin/<BRANCH>`; the pull request's head commit is the one you work from.

Rules that hold whatever else you read (the briefs repeat them):
- Never dismiss a review, approve, merge, close or reopen the pull request, or change its labels, assignees or reviewers. Do not ask for a review: your push starts the next one.
- One push, and only if something needs fixing. Everything you change goes into it. Do not push while a review is running.
- Push only this branch. Do not create other branches, and never amend, rebase or force-push. Merge main once, at the start, as the series brief says.
- Post exactly one comment on the pull request, after the push. Nothing else on GitHub apart from a correction of the pull-request description where the briefs call for one.
- Run a deep-research recipe only where the series brief allows it. Never edit or write a research report or its sidecar by hand.
- Change only files this pull request already changes, plus the files the series brief lists. Do not add entries, and do not edit entries, groupings or modules the pull request does not already touch.
- Do not fetch, rebuild or add any Orphanet (ORPHA) reference file.
- Do not file or prepare anything for MONDO or any other upstream ontology.
- Name no model and mention nobody with an @ sign in anything you write to the repository or to GitHub, apart from attribution lines your own harness requires.
- When you finish, or if you stop early for any reason, send exactly one report to ORCHESTRATOR with the send_message tool, as the briefs describe.
