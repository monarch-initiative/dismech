# Series pull requests: what differs from the review-fix brief

Read `review-fix-brief.md` first. Everything in it applies, except where this file says otherwise. Step numbers below are that brief's. Where that brief says "the entry", read "every file this pull request changes".

## The situation

This pull request was opened between 3 and 7 December 2026 by another session. It curates an OMIM phenotypic series or a grouping, so it changes several disorder entries, and often a grouping, reference caches and term caches. It has not merged. The reason differs from one pull request to the next, and your SITUATION line names the one seen at launch: a review that asks for changes, a failing test, a rejection by the merge queue, a conflict with main, or nothing visible at all.

Your job is to leave the pull request approvable and mergeable with one push: the branch merged with main, the latest review's required findings answered, the tests passing under today's gates, and whatever made the merge queue reject it corrected. If you find that nothing in the pull request needs fixing, push nothing and report that.

## A. What you may change (replaces the scope rule in "Ground rules")

- The files this pull request already changes. List them once main is merged: `git diff --name-only origin/main...HEAD`.
- For those files: history records for the entries you change, `references_cache/` files they cite (through `just fetch-reference` only), and the cache rows validation produces.
- A deep-research report, only as section E allows.
- Nothing else. A finding that asks for a change to a file outside the pull request is answered in your comment as outside this pull request (step 8). Do not add an entry, and do not edit a `tests/*_baseline.txt` file to admit a finding.

## B. Which review you answer (replaces the fourth stop condition)

Read every review, every comment and the check runs of the head commit before deciding. Comments by the repository's repair agent (`ai4c-agent[bot]`, signed "PR Shepherd") are worth reading closely: they say what it changed, why it stopped, and why the merge queue rejected a pull request.

- The latest review by ai4c-reviewer[bot] requests changes on the current head: answer it, as the brief describes.
- It approves the current head, and a test fails or the merge queue rejected the pull request: there is no finding to answer. Find and fix the failure (section D). Your push will drop the approval, so change no more than the fix needs.
- It approves the current head, the checks pass and nothing in the comments explains why it has not merged: do the merge of section C in your working tree, run section D's checks on the result, and see whether anything fails. If something this pull request causes fails, fix it and push. If nothing fails, push nothing: reset your working tree, post no comment, and report what you checked.
- It was made on an earlier commit, because someone pushed afterwards: read what was pushed since and the comment that explains it. Check each finding of that review against the tree as it is now. Answer the ones that are still open, and say in your comment which ones the later push had already answered.

The other stop conditions hold. One addition: if the branch on GitHub moves while you work (the repair agent or a maintainer may push to it), do not push over it or merge it away. Stop, leave your work committed locally, and report.

## C. Merge main first (replaces step 9; do this before any other work)

The branch is weeks behind main, and main's schema, tools and gates have changed. Everything else runs on the merged tree.

1. `git fetch origin main`, then `git merge origin/main`. If git cannot find a common ancestor, run `git fetch --deepen=500 origin <BRANCH>` and try again, then `git fetch --unshallow origin` once if it still cannot.
2. Conflicts:
   - a generated cache file (`cache/**/*.csv`): keep every row from both sides (where both sides added the same CURIE, keep main's row); never take one side whole. Afterwards `just normalize-cache`, `just check-cache-order`, `just check-term-cache-integrity`;
   - a stub under `stubs/` that this pull request deletes and main changed: keep it deleted (`git rm`);
   - a `references_cache/*.md` file that both sides added or changed: keep main's copy (`git checkout --theirs <file>`), and later correct any quote that no longer matches it by copying the passage again from the cached text;
   - an entry, grouping or module that both sides changed. This is curation, not bookkeeping. Read both sides whole before you touch the file. Main's side is merged work by someone else: keep every fact it added, unless a cited source shows it to be wrong. Fit this pull request's changes around it. Where the two sides disagree in substance (two accounts of one mechanism, an edge one side draws and the other says it deliberately leaves out, two differently graded versions of one claim), decide from the cited sources, then make the file agree with itself: discussions, knowledge-gap text and notes must match the nodes and edges that are finally there, and every bare `target:` and every `<kind>#<name>` reference must still resolve. If the sources do not settle it, keep main's version of the disputed part, drop this pull request's conflicting change, and say so. Record each such decision, with the source that settled it, in the history record and in your comment;
   - anything under `src/`, `scripts/`, `tests/`, `conf/` or `.github/`, or a history record: run `git merge --abort`, change nothing, and report.
3. Commit the merge with git's default message.
4. Look for duplicates the merge may have created: an entry on main with the same `disease_term` as one this pull request adds, or two rows of the same name in one file (`just check-shared-disease-terms`, `just check-name-collisions`, `just check-duplicate-keys <file>`). If main now holds its own entry for a disease this pull request adds, stop and report: a person decides.

## D. Failing tests and the merge queue

- A failing check on the head commit: its check-run id is the job id. `gh api repos/monarch-initiative/dismech/actions/jobs/<id>/logs > /tmp/job.log`, then `grep -n '##\[error\]' /tmp/job.log` and read the lines above each hit. A step that says it "has timed out after 20 minutes" is the runner, not this pull request.
- A merge-queue rejection is described in the repair agent's comment. The run that failed is old and its log is probably out of reach, so do not hunt for it. Reproduce it: the queue tests the pull request merged with main, with the whole test suite, including tests a pull request's own check skips when it changes only `kb/`.
- On the merged tree, run what CI runs: every recipe of the `Run whole-repo gates` step of `.github/workflows/main.yaml` (read the step; it is the authoritative list), then `just test-kb`, and `just test-code` as well if the pull request changes anything outside `kb/`, `references_cache/`, `cache/`, `history/` and `research/`. Write each output to a log file and print one PASS or FAIL line per recipe, then read the log of each failure.
- Fix what this pull request's files cause, from the sources and under the same rules as any other change. A failure that also occurs on untouched main is not yours: leave it, and name it in your report.

## E. Deep-research reports

Run a deep-research recipe only where the latest review requires a report for a new entry of this pull request that has none. For each such entry, one at a time and never two runs at once:

just research-disorder claude_code <Name> --model <DR_MODEL>

`<Name>` is the entry's file name without `.yaml`. The rules of the curation brief's section 4a apply (`git show FETCH_HEAD:orchestration/batch5/curation-brief.md`, the section "4a. Deep research"): `just check-unsuccessful-research` and `just preflight-dr <report> <MONDO>` after each run; two attempts at most for one entry; a report is committed exactly as generated; it is a list of leads and is never cited. Then compare the entry with its report as the reviewer's Content-Completeness Checklist does, fill the gaps that are central, quotable from a cached primary source and straightforward to model, and record what you left out and why. If both attempts fail for an entry, say so in your comment and your report, quoting what the recipe printed, and carry on with the rest.

## F. Working through the findings (adds to steps 5 to 8)

- Number the findings across the whole pull request, and name the file each one concerns.
- Step 7 applies across files: for each kind of error the reviewer found in one entry, check every entry this pull request changes for the same kind.
- A grouping follows `.claude/skills/curate-grouping/SKILL.md`; a series follows `.claude/skills/comprehensively-curate-phenotypic-series/SKILL.md`. Read the one that applies before changing a grouping, a subtype list or an OMIM series mapping.

## G. Gates (adds to step 11)

Run the per-entry gates of step 11 on every disorder file you changed or that the merge touched within this pull request, in one command per gate (most take several paths). For groupings: `just validate-grouping-batch <files>` and `just check-groupings <files>`. For modules: `just validate-module-batch <files>`. Then the whole-tree gates once, and finally `just validate-disorders` once with every disorder file this pull request changes.

## H. Record, commit, description, comment (adds to steps 10 and 12 to 15)

- History: one EDIT record for each disorder or module entry whose content you changed (`just new-history --kind disorder --slug <slug> ...`, as step 10 says), each saying what changed in that entry and why. A grouping gets no history record unless `just new-history --help` lists a kind for it.
- Stage by explicit path. Commit subject: `Address review of <short name of the series or grouping>`, or `Fix failing checks of <short name>` where there was no review to answer. The branch then carries the merge of main and one commit of yours.
- Pull-request description (step 13): correct it only where it states something false or a count your changes made untrue. Keep its structure and its closing lines exactly.
- The comment (step 15) starts with one to three plain sentences saying what blocked the pull request and what you did about it. Then, as they apply: `**Merge with main**` (which files conflicted and how each disagreement was decided, with the source), `**Failing checks**` (which check, what caused it, what changed), `**Required points**`, `**Suggestions**`, `**Deep-research reports**`, `**Also corrected**`, `**Validation**`.

## I. Report back (adds to the brief's last section)

Also say: which of the cases in section B applied; which files conflicted in the merge and whether any disagreement was decided in main's favour by default; which checks failed and why; which reports were added; and, if you pushed nothing, exactly what you ran and what it showed.
