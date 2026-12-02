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

### Session links (`--links`)

Add `--links` (with `--series-dir`) to write, next to each `<participant>.txt`,
a `<participant>.links.md` with one Markdown list item per series. Each item
links to a Claude Code on the web session that opens this repository with the
first message already filled in:

```
https://claude.ai/code?repositories=monarch-initiative/dismech&prompt=<encoded prompt>
```

where the prompt, URL-encoded, is

```
Use the comprehensively-curate-phenotypic-series skill on the series: <Series name>
```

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
