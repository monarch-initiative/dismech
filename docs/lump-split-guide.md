# Lump or split? Deciding what kind of entry a concept becomes

Before you curate a disease concept, decide what kind of record it should be:

- its own `Disease` entry,
- a subtype inside another entry,
- a stage or phase of another entry,
- a `Grouping` of other entries,
- a mechanism module, or
- nothing at all (out of scope).

This page sends you to the rule that decides it. The rules themselves are
recorded in the [design decisions register](explanation/design-decisions.md),
and where this page and the register differ, the register wins. In the
[curation stub queue](curation-stubs.md) this decision is recorded as a stub's
`entry_type`.

## The general rule

From [design decisions §3](explanation/design-decisions.md#3-knowledge-representation-principles):

- Closely related variants of one diagnosis are `has_subtypes` within one entry.
- A concept gets its own entry only when it has a distinct MONDO identity **and**
  a substantially independent mechanism. Otherwise prefer a subtype.
- A **mechanism** that recurs across diseases is a module in `kb/modules/`,
  which entries `conforms_to`. A module is never an entry.
- A **union** of diseases the field names separately is a `Grouping` in
  `kb/groupings/`. It lists its members explicitly and has no pathophysiology
  of its own.
- A set of modules forming a named framework is a `ModuleCollection`, not a
  Grouping.
- A concept too abstract to carry a mechanism is out of scope: record it as an
  `OUT_OF_SCOPE` stub, with the reason in `notes`.

The test every entry must pass: **every pathophysiology node must be true of
every case the entry covers.** If a node has to be written vaguely to cover two
groups of patients with different mechanisms, the entry is at the wrong level.

The general rule was written with Mendelian disease in mind. Three kinds of
disease have their own, more specific ladder.

## Cancers: the granularity ladder (§3a)

[Design decisions §3a](explanation/design-decisions.md#3a-cancer-granularity-ladder-2026-08-28);
the working detail is in the [cancer curation SOP](cancer-curation-sop.md).

- **The default entry is the histologic entity** (PDAC, SCLC, DLBCL), or the
  entity WHO or ICC defines molecularly (IDH-wildtype glioblastoma,
  NPM1-mutant AML).
- **Biomarker or therapy strata** (EGFR-mutant NSCLC, MSI-H CRC) are subtypes.
  A stratum gets its own entry only with at least two stratum-specific
  pathophysiology nodes **and** a distinct first-line therapy or diagnostic
  pathway.
- **Stage and metastasis are never entries.** They go in `stages:`.
- **Pathways and hallmarks are never entries.** They are modules.
- **Germline predisposition syndromes** (Lynch, Li-Fraumeni) follow the general
  rule, separate from the cancers they predispose to.

An entry whose pathograph yields more than one cell of origin is a prompt to
revisit the decision ([§3d](explanation/design-decisions.md#3d-cell-of-origin-is-derived-from-the-pathograph-not-stored-in-a-slot-2026-09-02),
[cancer cell of origin](cancer-cell-of-origin.md)).

## Infections: the granularity ladder (§3e)

[Design decisions §3e](explanation/design-decisions.md#3e-infectious-disease-granularity-ladder-2026-09-16).

- **The default entry is the named clinical entity**: the pathogen–syndrome pair
  the field names, diagnoses and treats as one thing (cholera, Legionnaires'
  disease, Pontiac fever). It is neither the organism alone nor the organ
  syndrome alone.
- An organ syndrome caused by unrelated organisms (meningitis), or a union of
  separately named diseases (the treponematoses), is a `Grouping`.
- **Below the entry, the default is to lump.** A species, serovar or pathotype
  becomes a subtype only when a source documents that it differs from its
  siblings in presentation, diagnosis, treatment, prognosis, transmission or
  geography. That a taxonomy gives it a name is not a reason.
- A stratum gets its own entry only when it differs on **two** of: transmission
  or vector, reservoir, tempo, organ systems, first-line therapy. The parent
  keeps a pointer subtype with `curated_in`.
- **A phase of an infection is never an entry**, and the entry must list its
  phases in `progression:`. A post-infectious immune sequela is its own entry.
- When you decide to lump on purpose, record it in `review_notes` starting
  `Deliberately lumped.` so the next curator knows somebody checked.

`just check-granularity` reports each entry against these rules.

## Injuries: where most of the mechanism is (§3f)

[Design decisions §3f](explanation/design-decisions.md#3f-injury-and-trauma-granularity-2026-10-01).

- If the injury is a one-off trigger and the disease then runs on its own
  mechanism, curate the **sequela** (post-traumatic epilepsy) and record the
  injury as an environmental trigger.
- If the tissue's response to the injury is what is managed and treated
  (traumatic brain injury, spinal cord injury), curate the **injury**, with its
  phases in `progression:`.
- Injury severity and co-occurring lesion types are not subtypes.

## Life stages are not entries (§19)

[Design decisions §19](explanation/design-decisions.md#19-natural-menopause-and-perimenopause-are-a-life-stage-not-an-entry-2026-11-14).
Natural menopause and perimenopause are not entries. The biology of the
transition is a module, and the disorders of the transition (vasomotor
symptoms, genitourinary syndrome of menopause) are entries.

## Other domain guides

- [Psychiatric / neurodevelopmental curation SOP](psychiatric-curation-sop.md):
  one entry per diagnostic concept. Presentations such as ADHD's
  inattentive and combined types are subtypes.
- [Disease groupings](https://github.com/monarch-initiative/dismech/blob/main/.claude/skills/curate-grouping/SKILL.md):
  how to build a `Grouping` once you have decided on one.

## After deciding: naming and anchoring

- **Name the entry for exactly what it covers**
  ([§18](explanation/design-decisions.md#18-entry-names-match-entry-scope-single-gene-entries-use-established-gene-related-names-2026-10-29)).
  If a patient could have the named condition without the entry's defining
  cause, the name is too broad. Use an established `<GENE>-Related <Phenotype>`
  name for a single-gene entry where one exists.
- **When an entry is narrower than any MONDO class**, anchor to the broader
  class and record it in `mappings.mondo_mappings` as `skos:broadMatch`. The
  entry is the subject of the mapping, so a broader parent is `broadMatch`.
  Never reuse a parent term as if it were an exact match.
