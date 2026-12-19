# Full-Text Requests

About two thirds of the references cached in `references_cache/` are abstracts
only. When a claim needs someone with the full text to check it, record that on
the evidence item as a `full_text_request`, and `just full-text-requests` routes
it to whoever can answer it. The slot and the states are shared with every Mech
built from the mechmaker template ([mechmaker#122](https://github.com/monarch-initiative/mechmaker/issues/122)).

## Recording a request

```yaml
evidence:
- reference: PMID:17426088
  reference_title: Endocrine abnormalities in patients with Fanconi anemia.
  supports: SUPPORT
  snippet: "..."
  explanation: ...
  full_text_request:
    reason: CHECK_FIGURES_TABLES     # or VERIFY_SNIPPET_IN_CONTEXT, FIND_SUPPORT
    note: The per-gene breakdown of growth hormone deficiency is in Table 2.
    requested_by: claude-code         # optional: a GitHub login or agent name
    claims_to_check:                  # optional: specific claims to check
    - Growth hormone deficiency affects about half of the children in the NCI cohort.
    - The deficiency is reported for FANCA and FANCC alike.
```

| `reason` | Use when |
|---|---|
| `VERIFY_SNIPPET_IN_CONTEXT` | the snippet is from the abstract, and someone should read it in context to confirm it says what the claim needs |
| `FIND_SUPPORT` | the abstract does not support the claim, and the full text probably does |
| `CHECK_FIGURES_TABLES` | the claim rests on a figure or table |

`claims_to_check` lists specific claims that the person with the full text
should check against it, one per entry. Each is a target for an excerpt.
`just full-text-requests` prints them under the request, the rendered page
lists them, and tier 3 passes them to claimstore. There, each claim goes on the
curation worklist as its own excerpt target.

`status` is `OPEN` (the default; leave it out) or `UNOBTAINABLE`, which marks a
request no one can fill so the target stops retrying it. There is no `RESOLVED`
value.

**Availability is never stored.** Whether the full text is cached, open access,
or licensed is read from the reference's linkml-reference-validator cache entry
(`content_type`, `full_text_attempted`, `full_text_declined`, `oa_status`,
`license`) each time it is needed. Writing it into the entry would copy cache
state that changes on every refetch. The rendered disorder and module pages show
it as a badge on each evidence item, for example `abstract only · green OA` or
`full text · gold OA · CC-BY`, and show the request beneath the snippet.

**A request is resolved when its snippet validates** against cached full text or
exactly matches a signed excerpt. That is worked out, never recorded; remove the
request once it is reported resolved. A signed excerpt resolves any request,
because a curator wrote it in claimstore for this claim against the full text.
Public full text in `references_cache/` resolves only a
`VERIFY_SNIPPET_IN_CONTEXT` request: a cached full text also contains the
abstract, so an abstract snippet validating there says nothing about a table or
about support the abstract lacked. A `FIND_SUPPORT` or `CHECK_FIGURES_TABLES`
request on a reference with cached full text stays `read` until someone reads
the full text, updates the snippet, and removes the request. `just validate` and
`just validate-disorders` print each changed file's requests and say which are
resolved. The check is advisory and never fails validation.

## States

| State | Meaning | What to do |
|---|---|---|
| `resolved` | the snippet matches a signed excerpt, or (for `VERIFY_SNIPPET_IN_CONTEXT`) validates against cached full text | remove the request |
| `read` | full text is cached, and the request still needs someone to read it | read the cached full text; fix the snippet; remove the request |
| `refetch` | open access, or never tried by the public fetch and not known to be closed, and no full text cached | tier 1 fetches it again |
| `needs access` | closed or unknown | tiers 2 and 3 |
| `not cached` | the reference is not in `references_cache/` | `just fetch-reference <ID>` |
| `unobtainable` | marked so | nothing; not retried |

## `just full-text-requests`

```bash
just full-text-requests                    # every tier the caller can run
just full-text-requests --dry-run          # what each tier would do; changes nothing
just full-text-requests --deposit          # also run tier 3
just full-text-requests kb/disorders/X.yaml --check   # states only
```

It collects every request under `kb/`, joins each with its cache entry (OA
status, licence, DOI, year, journal), then runs the tiers the caller has access
to, and ends by listing each tier it skipped and why.

1. **Anyone.** List and triage. For each `refetch` request, re-run the public
   full-text fetch, since the fetcher may simply have missed it the first time.
   Open-access full text lands in `references_cache/` as usual; commit it.
2. **claimstore read access.** claimstore is the private
   `monarch-initiative/claimstore` repository that holds full texts and verified
   fair-use excerpts (design decisions §6d). The target looks for a clone at
   `$CLAIMSTORE_DIR`, `../claimstore`, `~/repos/claimstore` or
   `tmp/claimstore`; failing that, if `gh` can read the repository, it makes a
   shallow clone in `tmp/claimstore`. It then runs `just sync-signed-excerpts`,
   so signed excerpts that answer a request arrive in `signed_excerpts/`, and
   marks each request whose reference claimstore already holds in full.
3. **claimstore write access plus a full-text source**, only with `--deposit`.
   The full-text source is a Zotero library (`$ZOTERO_DIR` or `~/Zotero`); a
   PDF obtained through institutional access is added to Zotero first. The
   claimstore clone must be clean and fast-forward to its upstream, or the
   tier is skipped with the reason. The target writes the open requests (reference id, claim, snippet, reason, note,
   `claims_to_check`, target file) to `tmp/` and runs claimstore's `just ingest-requests` on them.
   That deposits each PDF and its Markdown into claimstore. For a
   `VERIFY_SNIPPET_IN_CONTEXT` request whose snippet is found in the full text,
   it adds the snippet as an excerpt carrying the request's claim. Everything
   else goes to a worklist for a curator: `FIND_SUPPORT` and
   `CHECK_FIGURES_TABLES` requests (an abstract snippet turning up in the full
   text answers neither), each `claims_to_check` entry, and any snippet that
   starts mid-sentence, since `tests/test_signed_excerpts.py` rejects an
   excerpt that does not begin a sentence or clause. The target then runs claimstore's
   `just validate`, commits and pushes claimstore, syncs the signed excerpts
   back, and opens a dismech pull request from a fresh worktree off
   `origin/main`, so the caller's checkout is never switched. Only the
   `signed_excerpts/` files the sync changed are copied into it.

Tier 3 is opt-in because it pushes to claimstore and opens a pull request. A
machine with Zotero can run it on a schedule; it is the same target, not
separate machinery.

**Full texts never enter this repository.** Tier 3 commits only
`signed_excerpts/`, whose fair-use caps are checked in claimstore and by
`tests/test_signed_excerpts.py`.

## Requests in the worklist

claimstore writes an excerpt by itself only for a `VERIFY_SNIPPET_IN_CONTEXT`
request whose snippet is in the full text. The rest go on the worklist with the
reason. A curator with claimstore access reads the full text,
writes an excerpt for the claim in `claimstore/excerpts/<REF>.yaml` (and the
identical `signed_excerpts/<REF>.yaml`), starting it at the beginning of a
sentence or clause and avoiding words split across PDF line breaks, runs
`just validate` there, and then `just full-text-requests` here picks it up. The
curator then changes the entry's snippet to the excerpt text, which resolves the
request, and removes the request.

## Migration notes

The slot is new and optional, so no existing entry changes. `claims_to_check`
was added to the shared contract after the first version of the slot. A request
written without it stays valid, and a request that names its claims in `note`
can move them into `claims_to_check`, one claim per entry. The field name and
shape match the mechmaker template and ai-gene-review.
