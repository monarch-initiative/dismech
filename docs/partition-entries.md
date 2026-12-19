# Partitioning entries among curators

`just partition-entries` splits KB disorder entries among N participants (or
any set of labels) for a review or curation sweep. Related entries stay
together: the unit of assignment is a *group*, and a group is never split
between two participants.

```bash
just partition-entries --people 12 -o tmp/assignments.tsv          # participant-1..participant-12
just partition-entries --people tmp/team.txt --by omim-ps --seed 3 \
    -o tmp/assignments.tsv --summary tmp/assignments-summary.txt
```

`--people` takes a count (generic labels `participant-1..participant-N`), a
file with one label per line (blank lines and `#` comments ignored), or a
comma-separated list. Keep a file of real names out of the repository: `tmp/`
is gitignored.

## Output

The TSV has one row per entry: `person`, `group_id`, `group_label`,
`entry_name`, `weight` (the weight of the whole group). The summary, printed to
stderr and optionally written with `--summary`, gives each participant's group
count, entry count and total weight, and the spread between the heaviest and
lightest load.

## Grouping criteria (`--by`)

### `omim-ps` (default)

One group per OMIM phenotypic series (`OMIMPS:nnnnnn`). An entry is tied to a
series when

- the entry, or one of its `has_subtypes`, carries the series in
  `mappings.omimps_mappings` (any `mapping_predicate`, including
  `skos:relatedMatch`, since the question here is "who should look at this
  entry with the series", not whether the two are the same concept); or
- a grouping in `kb/groupings/` carrying the series in its `omimps_mappings`
  lists the entry as a member, directly or through a nested grouping.

If an entry is tied to two series, the two series and all their entries are
merged into one group (its `group_id` joins the series IDs with `+`), so nothing
is split.

**Entries with no series are excluded** from the partition. The summary reports
how many there are, and `--unassigned PATH` writes their names, one per line. Most of the KB is in this state, because series mappings
have only been recorded for a small part of the corpus.

### `dismech-series`

Uses dismech's own structure in place of OMIM. A **series** is a dismech entry
that groups others:

- a disorder entry with **at least two** `has_subtypes` rows. An entry with
  one subtype or none is not a series. Or
- a grouping in `kb/groupings/` with at least two disease members that
  **cross-cuts no other grouping**: every grouping it shares a member with is
  one it is nested in, or one nested in it. Most groupings are thematic
  cross-cuts (by mechanism, gene family or phenotype), and treating those as
  unsplittable units merges most of the grouped KB into one block. So
  `Lysosomal Storage Disorders`, which overlaps `Leukodystrophies`, is not a
  series, but `Mucopolysaccharidoses`, nested inside it and overlapping nothing
  else, is.

An entry belongs to the **top-most** series above it. The path upward follows
grouping membership (nested groupings included) and subtype rows that point
at another entry (`curated_in`, a `subtype_term` equal to that entry's
`disease_term`, or, for a row with no `subtype_term`, a subtype `name` equal to
its `name`). So a nested grouping
or a subtyped disorder inside a series grouping stays with that grouping. When
one entry sits under two top-most series, the two are assigned together and
the group is labelled `A + B`.

Entries under no series are excluded and counted, as with `omim-ps`.

#### Mendelian and thematic series (`--thematic`)

Not every dismech series is a set of single-gene disorders. A grouping such as
`Immune Checkpoint-Responsive Cancers` groups common cancers by treatment
response, and a subtyped entry such as `Brucellosis` stratifies an infection.
Neither is what an OMIM phenotypic series is, and the series curation skill
does not fit them. Each series is therefore classified
(`dismech.series_context.classify_series`):

- **Mendelian** when it has an OMIM phenotypic series: an `omimps_mappings`
  term on the series itself, or a MONDO id naming the series (its
  `disease_term`, or an `exactMatch` MONDO mapping) that Mondo maps
  `exactMatch` to an `OMIMPS:` id.
- Otherwise **Mendelian** when more than half of its disorder entries record a
  single-gene cause: a Mendelian mode of inheritance (a term from
  `MENDELIAN_INHERITANCE`, or, for an inheritance block with no term, a name
  such as "Autosomal dominant" or "X-linked"), a causative gene of germline or
  de novo origin, or a ClinGen/GenCC gene-disease validity tier of
  `SUPPORTIVE` or stronger (`LIMITED`, `DISPUTED`, `REFUTED` and
  `NO_KNOWN_DISEASE_RELATIONSHIP` do not count). A tie (one of two entries)
  is not a majority, so it comes out thematic.
- Otherwise **thematic**.

Somatic mosaicism, imprinting and "typically de novo" count as single-gene
modes; polygenic, sporadic and non-Mendelian do not. Chromosomal disorders
(47,XYY, Cri-du-Chat) record no Mendelian mode and come out thematic, which is
right for this purpose even though they are genetic.

`--thematic exclude` (the default) leaves thematic series out of the
partition; `--thematic include` keeps them. Excluding a thematic series does
not drop the Mendelian series nested inside it: an entry under a thematic
series is keyed to the top-most Mendelian series beneath it
(`Polycystic Kidney Disease` inside the thematic `Chronic Kidney Disease`
grouping is offered on its own), and is left out only when there is none. Either way the thematic series are
written with their reason and entry count to `--thematic-out`, which defaults
to `<series-dir>/_thematic-series.tsv`, and the summary reports how many there
are, so nothing drops out silently. The option has no effect with `--by
omim-ps`, where every group is a phenotypic series.

The weight counts disorder entries only: the series entry plus every disorder
entry under it. A grouping file names its series but is not counted, since
the curation work is in the member entries.

`--series-dir DIR` writes one `<participant>.txt` per participant, listing
the series names assigned to them (heaviest first), one per line. Each name is
what the [`comprehensively-curate-phenotypic-series`](https://github.com/monarch-initiative/dismech/blob/main/.claude/skills/comprehensively-curate-phenotypic-series/SKILL.md)
skill takes as its argument:

```bash
just partition-entries --people 12 --by dismech-series \
    --series-dir tmp/series -o tmp/assignments.tsv
```

### `omimps`: one unit per OMIM phenotypic series

The unit is an OMIM phenotypic series itself, taken from
`cache/omimps/series_members.tsv`, **including series with no dismech entry at
all**. Every series in the file is one unit, so nothing is excluded and no
series is split. The default weight is `omim-members`, the number of OMIM
members in the series, since that is the curation work; a unit's `entries` are
the disorder entries modelling the series (often none).

A dismech entry or grouping *models* a series when it, or one of its subtype
rows, carries the series in `omimps_mappings`, or when its own MONDO id
(`disease_term` or an `exactMatch` mapping) is `exactMatch` to the series in
Mondo. The series list names each series as `<OMIM label> (OMIMPS:nnnnnn)`.

```bash
just partition-entries --people tmp/team.txt --by omimps \
    --series-dir tmp/omimps --links -o tmp/assignments.tsv
```

With `--links` it also writes `<series-dir>/_sheet.tsv`, one row per series:
`name` (the participant), `omimps`, `series` (the OMIM label),
`omim_members`, `covered`, `existing_elsewhere`, `truly_missing` (the three
member states below), `prompt` and `url`. The multi-line prompt is quoted, so
the file imports into a spreadsheet as one row per series.

A very large series (developmental and epileptic encephalopathy, retinitis
pigmentosa, spastic paraplegia, each with around a hundred members) stays one
unit, so it can make up most of one participant's load.

### Series context (`just series-context`)

`just series-context "<Series name>"` prints the table a curator starts
from: every OMIM member of the series' phenotypic series, with OMIM id, title,
causal gene(s), MONDO class and the dismech entry or subtype row that covers
it (or `no dismech entry yet`), followed by the dismech entries and subtype
rows matching no OMIM member. Each member gets one of three states:

- **in series**: a series entry or subtype row covers it;
- **entry elsewhere**: no series item covers it, but an entry or subtype row
  elsewhere in `kb/disorders/` names its MONDO class (as `disease_term`,
  `subtype_term`, or an `exactMatch`, `narrowMatch` or `broadMatch` MONDO
  mapping, which is shown). For a grouping this is the list of entries to add
  to `members`;
- **no entry**: nothing in `kb/disorders/` names it.

A line above the table gives the count of each.

The argument can also be an OMIM phenotypic series: an `OMIMPS:` id, its OMIM
label, or the `<label> (OMIMPS:nnnnnn)` form a `--by omimps` list uses. The
report then names the dismech entries and groupings modelling the series (or
says there are none), and a member is *in series* when an entry or subtype row
at or below one of those covers it. An `OMIMPS:` id is always read as the OMIM
series; a bare name is looked up as a dismech series first and as an OMIM label
second. Within the series, a member is matched on MONDO ids (an entry's
`disease_term`, a subtype row's `subtype_term`, and `exactMatch` or
`narrowMatch` MONDO mappings on either). When no MONDO id matches, it falls
back to the member's causal gene against a subtype row's `genes` (or, for an
entry with no subtype rows, its causative `genetic` rows), and marks the cell
`(gene match)`.

It is offline. The OMIM side comes from `cache/omimps/series_members.tsv`,
one row per member of every OMIM phenotypic series: membership and titles from
Mondo's ingest of OMIM (`sqlite:obo:omim`, `mondo/sources/omim.owl`, where a
member is `rdfs:subClassOf` its series), gene symbols from the Mondo build. No
OMIM API key is involved. Rebuild it after a Mondo release with

```bash
just fetch-ontology-dbs omim mondo
just build-omimps-series-members
```

and commit the result. The file header records both build versions.

The OMIM side is only as current as Mondo's OMIM ingest, which can lag the
Mondo release by months (the committed file records both dates). A phenotypic
series OMIM added since then is absent, and a series whose root MONDO class is
not `exactMatch` to its `OMIMPS:` id is not found through Mondo. Record an
`omimps_mappings` on the series entry in that case. A member shown with gene
`-` has no causal gene (`RO:0004003`) in Mondo's ingest, which does not mean
no gene is known, and such a row can never take the gene-match fallback.

### Session links (`--links`)

Add `--links` (with `--series-dir`) to write, next to each `<participant>.txt`,
a `<participant>.links.md` with one Markdown list item per series. Each item
links to a Claude Code on the web session that opens this repository with the
first message already filled in:

```
https://claude.ai/code?repositories=monarch-initiative/dismech&prompt=<encoded prompt>
```

where the prompt, URL-encoded, names the skill and the series. With `--by
dismech-series` or `--by omimps` it also carries the series context, so the
session can start without running anything (with `--by omimps` the prompt says
"on the OMIM phenotypic series: <label> (OMIMPS:nnnnnn)" and the command is
`just series-context "OMIMPS:nnnnnn"`):

```
Use the comprehensively-curate-phenotypic-series skill on the series: <Series name>. Its series context, the output of `just series-context "<Series name>"` when this link was made, is below; rerun that command if you need the current state.

<series context>
```

The context is fitted to `--max-link-length` (default 8,000 characters of
URL), trying three forms in turn and keeping the first that fits
(`dismech.series_context.fit_link`):

1. **full**: the whole `just series-context` table;
2. **compact**: OMIM id, title, and the dismech entry or `none` per member,
   then the dismech items matching no member;
3. **truncated**: the compact table cut to as many rows as fit, ending with
   `N more rows not shown: run just series-context "<Series name>" for the rest`.

If not even the header fits, the link carries the plain prompt that tells the
agent to run `just series-context`. The cap is well under what browsers
accept; it is there because some link shorteners, chat clients and proxies cut
long URLs off. Each series' form and link length is written to
`<series-dir>/_links.tsv`, and the summary reports how many links took each
form and the spread of lengths. The table in a link is a snapshot from when the
links were written; the prompt says so.

With `--by omim-ps` the prompt carries no table, only the instruction to run
`just series-context`.

`repositories` and `prompt` are the documented pre-fill parameters
([Claude Code on the web quickstart, "Pre-fill sessions"](https://code.claude.com/docs/en/web-quickstart.md)).
No `environment` parameter is set, so each session uses the participant's
default cloud environment. The prompt is filled into the input box, where the
participant can review it before sending.

```bash
just partition-entries --people tmp/team.txt --by dismech-series \
    --series-dir tmp/series --links -o tmp/assignments.tsv
```

## Weights (`--weight`)

`entries` (default): the number of entries in the group.

`omim-members` (default for `--by omimps`): the number of OMIM members in the
series.

## Balancing

Groups are sorted heaviest first and each is given to the participant with the
lightest current load (greedy longest-processing-time). Ties between groups of
equal weight, and between participants with equal load, are broken by a
shuffle seeded with `--seed`, so a given seed always gives the same result.
One very large group can dominate a participant's load; the spread line shows
when that has happened.

## Adding a criterion or weight

Both are registries in `src/dismech/partition.py`:

- `CRITERIA` maps a name to a factory that takes the loaded corpus (`KB`:
  disorder entries plus groupings) and returns a function from an entry to its
  group keys. An entry may have several keys; returning none excludes it.
- `WEIGHTS` maps a name to a function from a group (`Unit`) to a number.

Register a new one there; the partitioner and CLI need no change.
