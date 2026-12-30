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

A third case is a series entry that spans more than one OMIM series, or one
series plus strata OMIM does not cover (transient, acquired, idiopathic).
Neither procedure below fits it as written; work through the next section
first.

## Question the shape of the series before curating it

The series list tells you which entries were assigned together. It does not
tell you they are modelled correctly. Before adding content, decide whether the
current split into entries, subtypes and groupings is right, and say what you
decided in the PR body even when the answer is "leave it".

### Tests to apply

1. **Is the series entry one disease?** Read its pathophysiology. If it has
   several parallel cause nodes that share nothing until a final common state,
   or a node that is not true of every subtype, it is probably a union of
   diseases. Look at the pointer subtypes too: an entry where many of the rows
   carry `curated_in` is behaving as a grouping.
2. **How many OMIM series does it span?** One entry can contain two or more
   series. Query OMIM yourself even when `just series-context` prints "No
   OMIM phenotypic series". That line (`series_omimps` in
   `src/dismech/series_context.py`) reads only the series root's top-level
   `mappings.omimps_mappings` and Mondo's exactMatch for the root's own MONDO
   ids. It does not read mappings on `has_subtypes` rows or on a grouping
   that lists the entry as a member, and it cannot know a series nobody has
   mapped yet. (`just partition-entries --by omim-ps` is a different code
   path and does read subtype and grouping mappings.) A series that fits one
   subtype is mapped on that subtype
   (`has_subtypes[].mappings.omimps_mappings`).
3. **Are sibling members treated alike?** If one member has its own entry and
   its siblings are subtype rows, ask what distinguishes it. If nothing does
   (the same kind of single-gene mechanism, its own MONDO and OMIM identity),
   the asymmetry is unfinished work, not a design.
4. **Does a subtype need promoting?** Signs: its phenotypes cannot be wired
   because the parent has no mechanism node for it; it needed its own node on
   the parent; it has features none of its siblings share.
5. **Is a disease-level stratum without a home?** A stratum with no gene and
   no entry (the genetically unexplained majority of a dysgenesis, for
   example) may exist only as a node and a subtype row. Decide whether it
   should be an entry.

Apply design decisions §3 (a separate entry needs a distinct MONDO identity
and a substantially independent mechanism), §3a and §3e where they apply, and
§18 for names.

### What to do with the answer

| Finding | Action in this pass |
|---|---|
| A member already has its own entry | Make the row a pointer (`curated_in`). Do it now. |
| An OMIM series fits a subtype, not the entry | Map it on the subtype. Do it now. |
| A member also belongs to a neighbouring series' grouping | Add a pointer row here as well, and say in its `description` which of this entry's nodes do not apply to it. Do not copy the neighbouring series' `omimps_mappings` onto the pointer row: the mapping stays on the grouping that holds the whole series. |
| Sibling members are split inconsistently | Create the missing entries through `/curate`, one PR each, or list them in the PR body as follow-up. |
| A set of promoted members needs a home | Create the grouping (`curate-grouping`) once at least two members have entries. |
| The series entry is really a grouping | Do not convert it in this pass. Write up the case and ask a maintainer. |

Converting a disease entry to a grouping, renaming an entry, or merging two
entries changes foreign keys, history and file slugs across the KB. Propose
those; do not perform them unasked.

### Record the outcome

In the PR body, under a heading "Series shape": the tests that raised a
question, what you changed, what you propose, and what you looked at and left
alone. A reviewer should be able to tell that the question was asked.

## Procedure for when the OMIMPS is a grouping

1. Create an entry in kb/groupings, if none exists
2. Create entries for each OMIM entry as a kb/disorder, if none exist

For both the grouping AND disorders, curate comprehensively. The minimum for
each member is its GeneReviews chapter, or the current clinical guideline when
there is no chapter, plus one source for every subtype-specific claim. If you
worked only from references already in `references_cache/`, that is acceptable,
but say so in the PR body and name the members whose phenotypes are still thin.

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
  with a reason. MONDO's children often include residual and single-cause
  classes (idiopathic, "due to" one exposure) that do not earn a row. List
  each excluded term and its reason in the entry's `history/` record, not in
  `notes:`.
- **Wired in.** `just subtype-usage-audit kb/disorders/<Slug>.yaml --format list`
  shows subtypes that no `subtype:` field references and subtype genes that
  never reach the pathograph. Fix the ones where the literature supports a
  subtype-specific claim. If the `list` format prints nothing for your files,
  read the summary format instead; do not take empty output as a clean result.

## Validate and open PRs

Use one PR per new disorder entry (the usual curation PR, closing its claim
issue). Put changes to existing entries or the grouping in one PR per series,
or a few if the diff gets large. For every changed file:

```bash
just validate kb/disorders/<Slug>.yaml
just count-verified-snippets kb/disorders/<Slug>.yaml
just validate-terms kb/disorders/<Slug>.yaml
just check-coarse-phenotypes kb/disorders/<Slug>.yaml        # a new organ-level HP binding needs a basis
just check-granularity kb/disorders/<Slug>.yaml              # pointer subtypes resolve and agree with their targets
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
