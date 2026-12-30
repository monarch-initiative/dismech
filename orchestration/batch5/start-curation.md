# Start here: curation session

You are curating one disease into the dismech knowledge base (this repository, monarch-initiative/dismech). An orchestrating session launched you. After you finish, a separate session checks the entry against its sources and opens the pull request.

Your session prompt gives four values: ISSUE (your claim issue), BRANCH, DR_MODEL (the model the deep-research recipe is pinned to) and ORCHESTRATOR (the session to report to).

Read two more files from the same fetch:

git show FETCH_HEAD:orchestration/batch5/curation-brief.md
git show FETCH_HEAD:orchestration/batch5/assignments.md

Read the whole brief, and in the assignments file the block headed "Issue <your ISSUE number>" (ignore the other blocks). Do not check out, merge or commit that branch. If you cannot read both files after a few tries, send a message saying so to ORCHESTRATOR and stop. Do not curate without them.

Rules that hold whatever else you read (the brief repeats them):
- Create your branch from the current origin/main, as section 1 of the brief says, before you change anything.
- Do not open a pull request and do not post anything to GitHub (no comments, issues or reviews).
- Do not file or prepare anything for MONDO or any other upstream ontology.
- Push only your branch. Do not create other branches, and do not merge or rebase.
- Do not edit other existing entries, groupings, modules or stubs.
- Never rebuild or change an Orphanet (ORPHA) reference file that is already on main; a new one is built only as the brief's Orphanet rule says.
- Name no model in anything you write to the repository, apart from attribution lines your own harness requires. The deep-research report's own generated frontmatter is exempt.
- When you finish, or if you stop early for any reason, send exactly one report to ORCHESTRATOR with the send_message tool, as section 9 of the brief describes.
