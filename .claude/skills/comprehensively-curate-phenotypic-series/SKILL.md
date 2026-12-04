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
- Targeted edits are requested and the user is not explicit about "comprehensive"
- The task is to create or redesign a grouping's criteria. Use
  `curate-grouping`. This skill uses that one, but its scope is the members.

## Inputs

- **Series name or OMIM phenotypic series** (required). Either a dismech
  series (a disorder or grouping `name`), or an OMIM phenotypic series given as
  `OMIMPS:nnnnnn` or `<OMIM label> (OMIMPS:nnnnnn)`. An OMIM series may have no
  dismech entry or grouping yet; the series context says which entries and
  groupings model it, and if none does, deciding between a grouping and a
  disorder entry (below) is the first job. A dismech series name that matches
  neither a disorder `name` nor a grouping `name`: stop and say so. Do not
  guess at a near match: two entries can differ only by a subtype qualifier.

```bash
rg -l "^name: <Series Name>$" kb/disorders kb/groupings
```

The prompt may already include the series' members and which have dismech
entries; use that instead of querying.

## Preliminary mapping of items

If the prompt does not include a list of the members of the series, run `just series-context "<Series Name>"` (or `just series-context OMIMPS:<n>`) first: it prints every OMIM member of the series with its gene and MONDO class, and the dismech entry covering it, offline.
A gene cell of `-` means Mondo's OMIM ingest records no causal gene for that member, not that none is known.
The Status column separates members covered in the series, members with an entry elsewhere in `kb/disorders/` (link or list that entry; do not create a duplicate), and members with no entry anywhere.

To query OMIM directly:

```bash
uv run runoak -i sqlite:obo:omim search "l~<series keyword>"     # candidate OMIMPS:nnnnnn
uv run runoak -i sqlite:obo:omim info OMIMPS:<n>
uv run runoak -i sqlite:obo:omim descendants -p i OMIMPS:<n>     # the series' OMIM members
```

The first `sqlite:obo:omim` call downloads the OMIM build (about 44 MB
compressed, about 240 MB unpacked). An empty `descendants` result is a fact
about that build, not about OMIM: check the series page on omim.org before
concluding a series has no members.

"No OMIM phenotypic series" is a valid answer. Record the queries you ran in
the PR body, and do not force a mapping onto a series that does not fit.

Check existing dismech disorder entries to see if a disorder is mapped to a OMIMPS or an OMIM entry.
(mappings)

You can also check for consistency with mondo mappings using `ols:mondo`

## Decide what should be represented as a disorder vs a grouping

Typically this decision will be made for you - if the OMIM IDs are mapped to existing dismech disorders,
then the OMIMPS should be modeled as a grouping (individual OMIM entries have distinct mechanisms).

The alternative is that the OMIMPS corresponds to a disorder entry (e.g Bardet Biedl)

## Procedure for when the OMIMPS is a grouping

1. Create an entry in kb/groupings, if none exists
2. Create entries for each OMIM entry as a kb/disorder, if none exist

For both the grouping AND disorders, curate comprehensively

for the grouping:

- create inclusion/exclusion criteria where possible. Infer the rationale for grouping. Test the criteria programmatically
  with `just check-groupings kb/groupings/<Slug>.yaml`. That check only sees listed members: an entry that
  satisfies the criteria but is missing from `members` is invisible to it, so compare the qualifying entries
  against `members` by hand.
- ensure there is a mapping entry to the OMIMPS in `mappings.omimps_mappings`, following *Disease Groupings →
  OMIM phenotypic series* in CLAUDE.md: choose `skos:exactMatch` or `skos:relatedMatch` after comparing the
  series' scope and members with the grouping's, and write a `mapping_justification` naming the members you
  compared. `OMIMPS:<n>` is the series; `OMIM:<n>` is an individual member record and is not interchangeable.

For the entries:

- do individual research on each entry
- comprehensively curate phenotypes
- try and ensure phenotypes are connected in the pathograph, record knowledge gaps where this is unknown
- curate medical actions and biomarkers

For each member that is missing:

1. Check it is not curated under another name (`rg` the MONDO ID and the
   label across `kb/`) and that nobody has claimed it (`just fetch-claims`,
   then `just next-unclaimed` or a search of open `claim` issues).
2. Use the `/curate` skill

## Procedure for when the OMIMPS is a disorder

- ensure all OMIM/MONDO subtypes are represented in `has_subtypes`
- when a member already has its own entry, its row is a pointer subtype carrying
  `curated_in: <file stem>` (design decisions §3a; see CLAUDE.md)
- search for phenotypes associated at the disorder level AND at the individual entry level
- when making phenotype associations, qualify with the subtype where possible
    - a phenotype with evidence for a specific subtype gets that subtype: `subtype:`, or `subtypes:` when
      several subtypes are each affected. Values are `has_subtypes[].name`
    - a phenotype true of the series as a whole is left unscoped
    - if a source reports a phenotype for the series without saying which subtype, leave it unscoped, say so
      in the `description`, and quote the source. Do not list candidate subtypes in `subtypes`: that asserts
      all of them
    - if there is evidence for a specific gene, record it in a `phenotype_contexts` entry whose
      `genetic_context.genes` names the gene (HGNC-bound), with that context's own `evidence`
- curate medical actions and biomarkers in the same way


## Tips for phenotypes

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

### Finding the literature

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

## Check subtype assignments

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

## Validate and open PRs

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
