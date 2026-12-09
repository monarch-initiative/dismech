# Cancer Curation SOP: MONDO/NCIT Usage and Subtype Axes

Curator-facing SOP for using MONDO and NCIT consistently across cancer entries
in dismech: disease anchors, mappings, histopathology, treatments, and subtype
schemes. Resolves [#1198](https://github.com/monarch-initiative/dismech/issues/1198)
as the cancer-specific extension of the broader MONDO-anchoring SOPs in
[#795](https://github.com/monarch-initiative/dismech/issues/795) and
[#1007](https://github.com/monarch-initiative/dismech/issues/1007).

The mechanics of cancer pathophysiology, histopathology, and biomarker curation
live in `.claude/skills/cancer-curator/SKILL.md`. **This document covers only
the modeling-decision questions that recur across oncology entries**: when to
split, when to anchor, when to ground subtypes in NCIT.

## Which level gets its own entry: follow §3a

Whether a cancer concept becomes its own entry, a subtype, a stage, a grouping or
a module is decided by the **cancer granularity ladder** in
[design decisions §3a](explanation/design-decisions.md#3a-cancer-granularity-ladder-2026-08-28).
That section is the ratified policy. This SOP does not restate it with
different wording, and where anything below seems to disagree with it, §3a wins.
The short version:

| You are looking at | It becomes | Examples |
|---|---|---|
| An organ or system pool (L1) | A lean umbrella entry or a `Grouping`, never the place mechanism content is curated | lung cancer, lymphoma |
| A histologic entity (L2) | A `Disease` entry. **This is the default for a new cancer entry** | PDAC, SCLC, DLBCL, osteosarcoma |
| An entity WHO or ICC defines molecularly (L3) | A `Disease` entry | IDH-wildtype glioblastoma, APL with PML::RARA, `Medulloblastoma_SHH_Activated` |
| A biomarker or therapy stratum (L4) | A `has_subtypes` row on its L2/L3 parent, unless it passes the promotion test below | EGFR-mutant NSCLC, MSI-H CRC, TNBC |
| A variant tier (L5) | A `has_subtypes` row inside the stratum entry, unless therapy is specific to the variant | exon 19 del vs L858R; KRAS G12C *is* a stratum |
| A stage, or metastatic disease | `stages:` on the parent plus `conforms_to` on the `invasion_and_metastasis` module. **Never an entry** | — |
| An etiologic stratum | Decided with the L4 promotion test | HPV+ oropharyngeal SCC passes; EBV-associated gastric cancer does not |
| A tissue-agnostic biomarker indication | One entry per biomarker, categorized `Tumor-Agnostic Indication` | NTRK fusion-positive cancer |
| A pathway or hallmark | A module in `kb/modules/`, never an entry | MAPK signalling, the Hanahan–Weinberg hallmarks |
| A germline predisposition syndrome | A Mendelian entry under the general rules, separate from the cancer it predisposes to | Lynch syndrome, Li-Fraumeni syndrome |

**Promoting an L4 stratum to its own entry.** It needs **both** of:

- at least two pathophysiology nodes that are not true of the sibling strata, and
- a distinct first-line therapy or diagnostic pathway.

A different therapy alone is not enough. When a stratum is promoted:

1. File a MONDO new-term request. Until it is granted, anchor `disease_term` to
   the parent's term and record that term in `mappings.mondo_mappings` with
   `mapping_predicate: skos:broadMatch` and a justification. The stratum is the
   subject of the mapping and the parent is broader, so it is `broadMatch`, not
   `narrowMatch`. Never reuse the parent term as if it were an exact match.
2. Record overlap with sibling strata that are not disjoint (FLT3 × NPM1 in
   AML, MSI-H × BRAF V600E in CRC) in `notes` and in the covering grouping's
   `differentiating_mechanisms`.
3. Add the entry to a covering `Grouping`. `Molecularly_Defined_NSCLC_Subtypes`
   is the precedent.
4. Leave a pointer subtype on the parent, with `curated_in: <file stem>`,
   instead of a second copy of the content.

**Splits the ladder already makes.** The existing worked examples sit on the
ladder like this:

- `Alveolar_Rhabdomyosarcoma` (PAX3/7::FOXO1 fusion) and
  `Embryonal_Rhabdomyosarcoma` are separate histologic and molecular entities
  (L2/L3).
- `Medulloblastoma_SHH_Activated` and `Medulloblastoma_WNT_Activated` are
  WHO-defined molecular entities (L3).
- `IDH_Mutant_Astrocytoma` and `IDH_Mutant_Oligodendroglioma` are WHO-defined
  molecular entities (L3).

**Differences that stay inside one entry** as subtype facets:

- histologic grade or pattern within the same mechanism (favourable histology
  vs anaplastic Wilms tumour: anaplasia adds TP53 loss as a modifier, not a new
  cell-of-origin program);
- an anatomic facet of the same disease (bilateral vs unilateral Wilms tumour);
- age group or laterality alone.

Stage is different: it is not a subtype either, but goes in `stages:`.

If you are still unsure, prefer one entry with several subtype axes to spreading
one mechanism graph across files.

### Say which node the disease starts at

Cell of origin is one of the clearest signals of where an entity sits on the
ladder, so record it in a form that can be checked
([design decisions §3d](explanation/design-decisions.md#3d-cell-of-origin-is-derived-from-the-pathograph-not-stored-in-a-slot-2026-09-02)). There is **no `cell_of_origin:`
slot**: put a `genetic_context` with `variant_origin: SOMATIC` on the
pathophysiology node carrying the initiating lesion, and the cell of origin
derives from that node's `cell_types`.

```yaml
- name: KRAS Oncogene Activation
  genetic_context:
    variant_origin: SOMATIC
    functional_impact_category: GAIN_OF_FUNCTION
  cell_types:
  - preferred_term: pancreatic acinar cell
    term:
      id: CL:0002064
      label: pancreatic acinar cell
```

Then read the derivation back with `just check-cancer-origin`. Deriving **more
than one** cell of origin is the signal to revisit the lump/split call: it is
usually a grouping, sometimes cell-of-origin subtypes, occasionally an unsettled
origin. See [cancer-cell-of-origin.md](cancer-cell-of-origin.md).

## `disease_term`: MONDO-first

Always anchor `disease_term` to MONDO when a `MONDO:0000001` (disease) descendant exists:

```yaml
disease_term:
  preferred_term: Wilms tumor
  term:
    id: MONDO:0006058
    label: Wilms tumor
```

- When MONDO has only a broad parent and NCIT has the precise oncology concept:
  keep MONDO as `disease_term` and add NCIT to `mappings` (see next section).
- When the entry is a promoted L4 stratum with no MONDO term of its own: anchor
  to the parent's term and record it as `skos:broadMatch`, as described above.
- When no MONDO disease term exists at all for any other reason: follow the
  [#795](https://github.com/monarch-initiative/dismech/issues/795) SOP
  (`skos:closeMatch` to the closest MONDO term + Mondo NTR).

The point is to keep one stable disease anchor type across the KB so that
downstream tools (G2P, MONDO comparators) do not have to special-case oncology.

## Disease-level `mappings`: routinely include NCIT

Cancer entries should populate **all four** mapping slots when the corresponding
ontology has a relevant term:

```yaml
mappings:
  mondo_mappings:
  - term: {id: MONDO:0006058, label: Wilms tumor}
    mapping_predicate: skos:exactMatch
    mapping_source: MONDO
  icd10cm_mappings:
  - term: {id: ICD10CM:C64.9, label: Malignant neoplasm of unspecified kidney, except renal pelvis}
    mapping_predicate: skos:closeMatch
    mapping_source: ICD-10-CM
  ncit_mappings:
  - term: {id: NCIT:C3267, label: Wilms Tumor}
    mapping_predicate: skos:exactMatch
    mapping_source: NCIT
```

NCIT mappings at the disease level are especially valuable for downstream CCDI
interoperability. Do not omit them just because MONDO is the primary anchor.

The schema slot `ncit_mappings` ranges over `NCITMapping` and accepts
disease, subtype, or disease/finding terms — use the most specific NCIT class
available.

## Subtypes: flat axes, not a lattice

Multi-dimensional cancer classification (histology × laterality × predisposition
× age) should be modeled as **flat `has_subtypes` entries with explicit
`classification` axes**, not as nested hierarchies and not as separate disease
files. Stage is the exception: it goes in `stages:`, not `has_subtypes`
(§3a).

Use `classification` to label the axis that the subtype belongs to. The Wilms
tumor entry is the canonical worked example:

| `classification` axis      | Wilms subtypes                                                  |
|----------------------------|-----------------------------------------------------------------|
| `anaplasia_status`         | Favorable Histology, Anaplastic                                 |
| `histological_pattern`     | Blastemal Predominant, Epithelial Predominant, Stromal Predominant, Mixed Cell Type |
| `laterality`               | Bilateral, Unilateral                                           |
| `predisposition_context`   | Hereditary Predisposition-Associated, Sporadic                  |
| `age_group`                | Childhood, Adult                                                |

Other axes seen across cancer entries: `molecular_driver`, `anatomic_site`,
`treatment_associated`, `mutation_class`.

When you introduce a new axis, prefer reusing an existing axis name. Axis
vocabulary is open but should converge over time. Keep axes **as close to
closed/explicit as practical** — for example, the complement of "hereditary /
predisposition-associated" is `Sporadic`, not "somatic", because hereditary
tumors still acquire somatic alterations.

## `subtype_term` and subtype `mappings`: ontology grounding only

A subtype with an NCIT or MONDO term is **ontology-grounded**, not a separate
curation target.

Use `subtype_term` when the subtype itself has a MONDO identifier (disease-level
grounding), and use `mappings.ncit_mappings` for NCIT clinical/oncology grounding.
The two slots are complementary and can both appear on the same subtype:

```yaml
# NCIT-grounded subtype (no MONDO term for this facet)
- name: Anaplastic
  classification: anaplasia_status
  mappings:
    ncit_mappings:
    - term: {id: NCIT:C6952, label: Anaplastic Kidney Wilms Tumor}
      mapping_predicate: skos:closeMatch
      mapping_source: NCIT

# MONDO-grounded subtype with an additional NCIT mapping
- name: Childhood
  classification: age_group
  subtype_term:
    preferred_term: childhood kidney Wilms tumor
    term: {id: MONDO:0024676, label: childhood kidney Wilms tumor}
  mappings:
    ncit_mappings:
    - term: {id: NCIT:C27730, label: Childhood Kidney Wilms Tumor}
      mapping_predicate: skos:closeMatch
      mapping_source: NCIT
```

- `subtype_term` and subtype-level `mappings` provide ontology grounding for
  the subtype facet within the parent disease entry.
- They do **not** imply that a separate dismech disease page exists or should
  exist for that subtype.
- Renderers should display these as outbound hyperlinks to the source ontology
  (NCIT, MONDO), not as cross-entry "Not Yet Curated" indicators.

If you find that downstream tooling treats a grounded subtype as a missing
disease entry, that is a tooling bug — fix the comparator, not the curation.

## NCIT treatment-term selection in cancer entries

Treatment terms use NCIT clinical-intervention terms (all reachable from
`NCIT:C25218`). Prefer the most specific NCIT term; pair generic action terms
with a `therapeutic_agent`, per the conventions documented in `CLAUDE.md`.

| Use case                              | Preferred ontology                       | Notes |
|---------------------------------------|------------------------------------------|-------|
| `disease_term`                        | MONDO                                    | Always MONDO-first |
| Disease-level `mappings`              | MONDO + ICD-10-CM + NCIT                 | All available |
| `histopathology.finding_term`         | NCIT (or HP for canonical patterns)      | NCIT has tumor-specific morphology terms |
| Surgical procedures                   | NCIT (most specific available)           | NCIT has tumor-specific oncologic procedures |
| Chemotherapy action                   | NCIT:C15632 (Chemotherapy)               | Generic; pair with `therapeutic_agent` |
| Radiation therapy                     | NCIT:C15313 (Radiation Therapy)          | |
| Specific drug                         | CHEBI (small molecule) or NCIT (biologic / drug class) | Use `therapeutic_agent` slot |
| Biomarkers / gene products            | NCIT (clinical biomarker) + HGNC (gene)  | `biomarker_term` / `gene_products` |
| Staging system terms                  | NCIT                                     | NCIT carries COG, SIOP, AJCC codes |

## Worked example: Wilms tumor

`kb/disorders/Wilms_Tumor.yaml` is the reference implementation of this SOP:

- `disease_term`: `MONDO:0006058` Wilms tumor (MONDO-first)
- `mappings`: `MONDO:0006058` (exactMatch) + `ICD10CM:C64.9` (closeMatch) + `NCIT:C3267` (exactMatch)
- `has_subtypes`: 12 flat subtypes across 5 axes (`anaplasia_status`, `histological_pattern`, `laterality`, `predisposition_context`, `age_group`)
- Most subtypes carry `mappings.ncit_mappings` with `skos:closeMatch` to the corresponding NCIT class — ontology-grounded, no separate page implied
- Histopathology, treatments, and biomarkers follow the table above

When in doubt about a new cancer entry, mirror Wilms tumor's structure.

## Related documents

- [Design decisions §3a](explanation/design-decisions.md#3a-cancer-granularity-ladder-2026-08-28) — the cancer granularity ladder this SOP follows
- [Lump or split?](lump-split-guide.md) — the same question for every kind of disease
- `CLAUDE.md` — repo-wide curation conventions (treatment terms, NCIT/CHEBI patterns)
- `.claude/skills/cancer-curator/SKILL.md` — mechanics of cancer pathophysiology, histopathology, and therapeutic agent curation
- `.claude/skills/disease-classification/SKILL.md` — deeper guidance on classification axes and the `classifications` block
- [#795](https://github.com/monarch-initiative/dismech/issues/795) — MONDO disposition/susceptibility anchors and `skos:closeMatch` fallback
- [#1007](https://github.com/monarch-initiative/dismech/issues/1007) — Subtype gaps between dismech and MONDO
- [#1198](https://github.com/monarch-initiative/dismech/issues/1198) — This document
