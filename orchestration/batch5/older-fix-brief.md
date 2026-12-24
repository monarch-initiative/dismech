# Older pull requests: what differs from the review-fix brief

Read `review-fix-brief.md` first. Everything in it applies, except where this file says otherwise. Step numbers below are that brief's.

## The situation

This pull request was opened on 9 or 10 December 2026. Its entry was curated from PubMed alone, because the environment used that day could not run a deep-research report. The automated reviewer read the entry, in most cases found nothing it required to be changed, and still did not approve: its policy requires at least one deep-research report for a new entry. It left the exception to a maintainer, who has not answered, and the pull request has waited since. Sibling pull requests from the same days were merged once a report had been added to each.

Your job is to make this pull request approvable in one push: bring the branch up to date with main, produce the report, compare the entry with the report and with its own sources, answer the latest review, and bring the entry up to the repository's rules as they are today. The next review reads the whole entry again under today's checklist, which asks for more than the review of 9 December did.

## A. The review you answer (replaces the fourth stop condition)

The latest review by ai4c-reviewer[bot] may be a comment review (state COMMENTED) and not a request for changes. That is expected here, and it is the review you answer. Stop only if the latest review is an approval, or if it was made on a commit other than the current head. The other stop conditions hold.

- Its blocking point is the missing deep-research report (sections C to E below). If it requires anything else, that is a required finding too.
- Its suggestions are handled as step 6 says: take each one that is right, decline the others with a reason.
- Where the pull request's author said in a comment that something would be done in a later push, do it in this push after verifying it against its source, or say in your comment why you did not.

## B. Merge main first (replaces step 9; do this before any other work)

The branch is two weeks behind main, and main's schema, tools and gates have changed. Everything below runs on the merged tree.

1. `git fetch origin main`, then `git merge origin/main`. If git cannot find a common ancestor, run `git fetch --deepen=300 origin <BRANCH>` and try again, then `git fetch --unshallow origin` once if it still cannot.
2. Conflicts you may resolve:
   - a generated cache file (`cache/**/*.csv`): keep every row from both sides (where both sides added the same CURIE, keep main's row); never take one side whole;
   - this entry's own stub under `stubs/`, changed on main and deleted here: keep it deleted (`git rm`);
   - a `references_cache/*.md` file that both sides added: keep main's copy (`git checkout --theirs <file>`).
   Any other conflict (the entry, a history record, anything under `src/`, `tests/`, `conf/` or `research/`): run `git merge --abort`, change nothing, and report.
3. After resolving: `just normalize-cache`, `just check-cache-order`, `just check-term-cache-integrity`, then commit the merge with git's default message. Then run `just count-verified-snippets <entry>`: a quote that no longer matches, because main's copy of a reference differs from the one this branch had, is corrected later by copying it again from the cached text.
4. Look for a duplicate: search `kb/disorders/` and `kb/groupings/` on the merged tree for this entry's MONDO identifier and its gene. If another entry now has the same `disease_term`, or lists this disease as a subtype with its own content, stop and report: a person decides.

## C. The name comes before the report

The report's file name follows the entry's file name. Apply point 12 of the check brief (`git show FETCH_HEAD:orchestration/batch5/check-brief.md`, section "What to check") now. If the name must change, make the rename first, as that point describes, so that the entry, its history directory and the report all carry the final name.

## D. The deep-research report (replaces "Do not run any deep-research recipe")

Produce exactly one report, with the repository's own recipe and the claude_code provider, pinned to the model your session prompt names (DR_MODEL). Use no other provider and no other model.

just research-disorder claude_code <Name> --model <DR_MODEL>

`<Name>` is the entry's file name without `.yaml`.

- It starts a separate research run and usually takes 5 to 15 minutes. Start it in the background as soon as sections B and C are done, work on section F meanwhile, and do not start a second copy while one runs.
- Exit code 0: the report is `research/<Name>-deep-research-claude_code.md`, with a `.citations.md` sidecar and sometimes an `_artifacts` folder. Run `just check-unsuccessful-research`, then `just preflight-dr research/<Name>-deep-research-claude_code.md <MONDO>`. PASS: use the report. WARN or SKIP: check by hand that the report is about this gene, the right OMIM number and this disease's names before you use it. FAIL: it is about another disease; delete it and count the run as failed.
- Exit code 4, or `answer_status: unsuccessful` in the report: the run produced no usable report. Delete the report, its sidecar and any artifacts folder, and run the recipe once more. Two attempts at most.
- If both attempts fail, do not push. Commit your other work on the branch so that it is not lost, leave it unpushed, post nothing, and report what the recipe printed (the report's "Incomplete report:" line, or the error). The pull request cannot be approved without the report, so a push without it would only cost a review.
- Never edit the report or its sidecar. They are committed exactly as generated. A warning that NCBI asks for a contact email is harmless; do not set an email address anywhere.
- The report is a list of leads, not evidence. Never cite it. Never take a PMID, CURIE, label, number or quotation from it without checking the primary source in the same step. Read its `reference_validation` and `term_validation` results first, and use nothing they list as unresolved or not found.

## E. Compare the entry with the report

Walk the reviewer's Content-Completeness Checklist (`.claude/skills/dismech-pr-review/SKILL.md`) against the report, one dimension at a time: phenotypes, subtypes, pathophysiology, treatments, genetics and variants, biomarkers and diagnostics, references, overall. Fill every gap that is central to the disease, quotable from a cached primary source and straightforward to model. Leave out the rest, and say why in the history record. Where the report contradicts the entry, read the source and correct whichever is wrong.

## F. The source check this entry never had

Newer entries are checked against their sources by a second session before a pull request is opened. This one was not. Apply the check brief's section "What to check" (points 1 to 11) and the lists near its top to the whole entry, once, and correct what you find. Ignore that brief's instructions about opening a pull request, its history-record wording and its report format: this file and the review-fix brief govern those. This is in addition to step 7.

## G. Statements about the missing report

Once the report exists, any sentence saying that the entry has no deep-research report, or that an exception was asked for, is false. Remove such sentences from the entry (`notes`, `review_notes`) and from the pull-request description. Leave the earlier history records as they are: they describe the sessions as they ran.

## H. Today's gates (adds to step 11)

Run every gate step 11 lists, on the merged tree, and also `just check-unsuccessful-research`, `just list-disconnected-phenotypes <entry>` and `just list-background-citations <entry>`. The entry was written before several of these rules existed (every causal edge needs its own evidence item, a coarse phenotype binding needs a stated basis, and others), so expect findings, and correct each one the entry causes from its sources. Never edit a `tests/*_baseline.txt` file to admit a finding.

## I. Record, commit, description, comment (adds to steps 10 and 12 to 15)

- History record: one EDIT record, as step 10 says, with `--summary "Add deep-research report and address review: <Name>"`. Its details also record the recipe (the command and provider, without its `--model` value), the report's file name, the `preflight-dr` result, what the report added and what it got wrong, the result for each of the checklist's eight dimensions, what you left out and why, and which merge conflicts you resolved.
- Before staging, delete every `references_cache/` file added on this branch that the final entry does not cite, including files the research run's reference validation fetched (re-derive the cited list from the YAML right before), and run `just count-verified-snippets <entry>` again.
- Stage by explicit path: the entry, its history record, the report, its `.citations.md` sidecar and its `_artifacts` folder if one was produced, the `references_cache/*.md` files the entry cites, and the `cache/**/*.csv` changes validation produced. Nothing else under `research/`.
- Commit subject: `Add deep-research report and address review of <Name>`. The branch then carries two new commits: the merge of main and this one.
- The pull-request description is replaced in this round in every case (step 13), because it says there is no report. Keep its structure, its `Closes #...` line and its closing attribution lines. Say which report was added and correct every count.
- The comment (step 15) opens with a section `**Deep-research report**`: the report's file name, the `preflight-dr` result, what the comparison added to the entry, and what it left out and why. The other sections follow as step 15 describes; under `**Also corrected**` give what sections F and H found.

## J. Report back (adds to the brief's last section)

Also say: whether the report was committed and the `preflight-dr` result; which merge conflicts you resolved, if any; and how many corrections the source check (section F) and today's gates (section H) led to.
