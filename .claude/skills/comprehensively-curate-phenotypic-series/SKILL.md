---
name: comprehensively-curate-phenotypic-series
description: Use when asked to curate or review one dismech series by name, usually a series assigned by `just partition-entries --by dismech-series`. A series is a disorder entry with subtypes, or a grouping that is not a thematic cross-cut. Covers aligning the series with its OMIM phenotypic series, making sure every member disorder has an entry, completing each member's phenotypes, and checking subtype assignments, then opening PRs. Takes one argument, the series name.
---

# comprehensively-curate-phenotypic-series

Bring one dismech **series** up to date as a unit. The only input is the
series name, exactly as it appears in a `just partition-entries --by
dismech-series` series list (for example `Osteogenesis Imperfecta` or
`Bardet-Biedl Syndrome`).

A series is one of:

- a **disorder entry with two or more `has_subtypes` rows**
  (`kb/disorders/<Slug>.yaml`, matched on its `name`), together with any other
  entries those rows point at (`curated_in`, a shared MONDO term, or a
  matching name); or
- a **grouping** in `kb/groupings/` that does not cross-cut another grouping,
  together with every member entry, including members of groupings nested in
  it.

A row in the series list can read `A + B`. That means the two series share an
entry and were assigned together. Curate them both, in one session or one
after the other.

## When to use

- "Curate the series Osteogenesis Imperfecta"
- `/comprehensively-curate-phenotypic-series Glycogen Storage Diseases`
- A participant working through the series list they were assigned

Skip when:

- The target is a single disorder with no subtypes. Use `/curate <name>`.
- The task is to create or redesign a grouping's criteria. Use
  `curate-grouping`. This skill uses that one, but its scope is the members.

## Inputs

- **Series name** (required). If it matches neither a disorder `name` nor a
  grouping `name`, stop and say so. Do not guess at a near match: two entries
  can differ only by a subtype qualifier.

```bash
rg -l "^name: <Series Name>$" kb/disorders kb/groupings
```

## Workflow

Work in a worktree on a branch of your own (see CLAUDE.md, *Use worktrees*).
Use a fresh session per series. A large series can take several PRs (see
step 6).

### 1. Inventory the series

List what dismech already holds:

- For a **disorder series**: the entry, each `has_subtypes` row (name,
  `subtype_term`, `genes`, `curated_in`), and every entry the rows point at.
- For a **grouping series**: expand members, including nested groupings
  (`just check-groupings kb/groupings/<Slug>.yaml` evaluates and prints each member), and note any
  subtyped member entries inside it.

Write the inventory as a table (member, MONDO ID, gene(s), dismech location:
own entry, subtype row, or missing). Every later step works from it.

### 2. Align with OMIM

Find the matching OMIM phenotypic series, if one exists:

```bash
uv run runoak -i sqlite:obo:omim search "l~<series keyword>"     # candidate OMIMPS:nnnnnn
uv run runoak -i sqlite:obo:omim info OMIMPS:<n>
uv run runoak -i sqlite:obo:omim descendants -p i OMIMPS:<n>     # the series' OMIM members
```

The first `sqlite:obo:omim` call downloads the OMIM build (about 44 MB
compressed, 244 MB unpacked), so expect a pause. In that build the OMIM
members of a series are linked to it by `rdfs:subClassOf`, so `descendants
-p i` lists them. If it returns nothing for a series that `info` resolves,
check the series page on omim.org before concluding the series has no
members. An empty result is a fact about the build, not about the series.

Also check the series' MONDO term for an `skos:exactMatch` to an `OMIMPS:`
identifier. Then compare members both ways:

- **OMIM member with no dismech counterpart.** This goes to step 3.
- **dismech member absent from the OMIM series.** It may be a non-OMIM
  disease (acquired, somatic, or not yet in OMIM), a broader or narrower
  concept, or a misplaced member. Decide which, and say why in the PR.
- **No phenotypic series at all.** This is a valid answer. Record it, along
  with the queries you ran, in the PR body. Do not force a mapping.

When a series matches, record it in `mappings.omimps_mappings` on the entry or
grouping. Use the canonical OMIM series label and choose the predicate after
comparing scope (`skos:exactMatch` for the same family, `skos:relatedMatch`
when equating would overstate it). Write a `mapping_justification` that names
the OMIM members you compared against. CLAUDE.md, *Disease Groupings → OMIM
phenotypic series*, sets the rules. `OMIMPS:n` and `OMIM:n` are different
records.

### 3. Every member disorder has an entry

For each member that is missing:

1. Check it is not curated under another name (`rg` the MONDO ID and the
   label across `kb/`) and that nobody has claimed it (`just fetch-claims`,
   then `just next-unclaimed` or a search of open `claim` issues).
2. Decide where it belongs:
   - **Its own entry**, curated with `/curate <name>` (the
     `initiate-new-disorder-creation` skill). Claim it first with a `claim`
     issue (`claim-disease`).
   - **A `has_subtypes` row** on the series entry, when it does not earn a
     separate entry (CLAUDE.md, *Subtype Naming Conventions*, and the
     granularity rules for cancer and infectious disease).
   - **A pointer subtype**: when a member has its own entry *and* belongs
     under the series entry, add a subtype row with `curated_in: <file stem>`.
3. For a grouping series, add new entries to `members` and run
   `just check-groupings`. A qualifying entry that is not listed is invisible
   to that gate, so compare the member list against the inventory by hand.

### 4. Complete each member's phenotypes

For each member entry, and each subtype that carries its own phenotypes:

- Start from the GeneReviews chapter when one exists
  (`just check-genereviews kb/disorders/<Slug>.yaml`), then OMIM's clinical
  synopsis and Orphanet (`just d2p-audit "<Disease name>"` lists
  source-backed phenotypes the entry lacks).
- Add the missing phenotypes, each with an exact-quote snippet from a cached
  reference (`dismech-references`) and a verified HP binding
  (`dismech-terms`). Bind the most specific term the source supports; a
  coarse binding needs a `coarse_binding_basis`.
- Phenotypes that differ by subtype get a `subtype:` value naming the
  `has_subtypes[].name`.
- Wire phenotypes to the mechanism that produces them where the literature
  says so (`just list-disconnected-phenotypes kb/disorders/<Slug>.yaml`).
  Never add an edge just to clear a report.

#### Finding the literature

Search in layers, broadest authority first. Each layer is a PubMed query
(E-utilities `esearch`, or the PubMed web search); the only thing you fill in
is the series name, its MeSH heading, and its members' disease names.

1. **GeneReviews.** Search the Bookshelf collection with the `[book]` field
   (`genereviews[book]`); `GeneReviews[TI]` matches nothing:

   ```
   genereviews[book] AND <disease name>[ti]
   ```

   Offline, `just check-genereviews kb/disorders/<Slug>.yaml` reports the
   chapters the committed index already knows for an entry.

2. **The series as a family**, anchored on its MeSH heading:

   ```
   "<Series MeSH heading>"[MeSH] AND ("Phenotype"[MeSH] OR "natural history"[tiab]
     OR "clinical features"[tiab] OR "clinical manifestations"[tiab])
   ```

   Add `AND (review[pt] OR guideline[pt])` for an overview first. Add
   `OR <stem>*[tiab]` inside the MeSH clause (for example `mucopolysaccharidos*`)
   to catch recent papers that are not MeSH-indexed yet.

3. **Per member or subtype**, pairing its MeSH heading or disease names with
   one specific phenotype (`"<subtype heading>"[MeSH] AND "hearing loss"[tiab]`).
   Aim for a quotable sentence that states the finding, not a paper about it.
   For frequencies, look for natural-history cohorts and registry reports.

4. **Orphanet** as a structured source: its HPO-coded phenotype rows carry a
   frequency band and can be quoted directly (`ORPHA:<code>`, see
   *Structured-Database Reference Sources* in CLAUDE.md).

**Do not search a bare gene symbol in `[tiab]`.** Many symbols are ordinary
abbreviations: `IDS` also means infectious diseases and infant-directed
speech. Search the disease names, the MeSH heading, or the full gene or enzyme
name (`"iduronate 2-sulfatase"[tiab]`) instead.

**Rate limit.** Without an API key NCBI allows 3 requests a second. Pause one
to two seconds between calls and retry after a pause on HTTP 429. If
`NCBI_API_KEY` is set, pass it as `api_key=` (10 requests a second).

**Bringing a paper in.** Cache each reference you cite with
`just fetch-reference <ID>` (abstract by default; add `--force` for full text
when the phenotype table is only in the body), quote from the cached file, and
check the entry with `just count-verified-snippets kb/disorders/<Slug>.yaml`.
A PubMed search result is a lead: the snippet comes from the cached reference.

### 5. Check subtype assignments

On the series entry, and on every subtyped member:

- **Right parent.** Each subtype belongs under this entry, not under a
  sibling or a broader entry. Check the subtype's MONDO term's parents.
- **No strays.** Each row names a real stratum of this disease. Remove or
  move rows for a different disease, a susceptibility locus (record a
  refuted or disputed locus as a `genetic:` row graded `DISPUTED` or
  `REFUTED`, never as a subtype), or a phenotype.
- **None missing.** Every OMIM member and every MONDO child of the series
  term is either a subtype row, a pointer subtype, or deliberately excluded
  with a reason.
- **Wired in.** `just subtype-usage-audit kb/disorders/<Slug>.yaml --format list`
  shows subtypes that no `subtype:` field references and subtype genes that
  never reach the pathograph. Fix the ones where the literature supports a
  subtype-specific claim.

### 6. Validate and open PRs

Use one PR per new disorder entry (the usual curation PR, closing its claim
issue). Put changes to existing entries or the grouping in one PR per series,
or a few if the diff gets large. For every changed file:

```bash
just validate kb/disorders/<Slug>.yaml
just count-verified-snippets kb/disorders/<Slug>.yaml
just validate-terms kb/disorders/<Slug>.yaml
just validate-grouping-batch kb/groupings/<Slug>.yaml        # if a grouping changed
just validate-disorders <every changed disorder file>          # once, before the PR
```

Add a `history/` record per changed entry (`just new-history ...`). Write the
PR body with the `github-communication` skill. Include the series name, the
OMIM alignment result (series ID, or "no phenotypic series" with the queries
run), members added, subtypes moved or removed, and anything left undone and
why. Then follow the review rules in CLAUDE.md (*Answer a review in one push*,
*Never dismiss a review*).

## What not to do

- Do not create a grouping just to mirror an OMIM series. A grouping is for
  independently curated diseases that belong together.
- Do not copy OMIM's or MONDO's member list without checking it. Both
  sometimes classify by presentation rather than mechanism. Report a
  disagreement upstream (`ontology_changes/`) rather than bending the entry
  to match.
- Do not put anyone's name in a commit, PR, issue, or file.
