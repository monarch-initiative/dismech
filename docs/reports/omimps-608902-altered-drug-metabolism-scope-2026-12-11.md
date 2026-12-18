# OMIMPS:608902 (Drug metabolism, altered) — scope determination

**Date:** 2026-12-11

**Outcome:** The OMIM phenotypic series OMIMPS:608902 *Drug metabolism, altered
(select examples)* is **out of scope** for dismech. No member is curated as a Disease
entry, and the series is not modelled as a `Grouping`.

## Members

| OMIM | Pharmacogene | MONDO class | MONDO status |
|---|---|---|---|
| OMIM:608902 | CYP2D6 | MONDO:0012148 | obsolete, no successor |
| OMIM:609535 | CYP2C19 | MONDO:0012294 | obsolete, no successor |
| OMIM:618018 | CYP2C8 | — | never minted |
| OMIM:618057 | CES1 | — | never minted |
| OMIM:621426 | CYP2A6 | — | never minted |

## Rationale

Each member names an inherited *metabolic-capacity trait* of one enzyme, not a disease
with a causal chain ending in a clinical phenotype. dismech is a mechanism-first store of
disease pathophysiology (design decisions §1); a trait that modifies the clearance of
many unrelated drugs, in either direction, has no disease pathograph of its own.

MONDO made the same judgement independently: it retired the two classes it had and
assigned neither a `term replaced by` nor a `consider` successor; the other three
members were never given a MONDO class.

This is distinct from the inherited enzyme-deficiency disorders dismech does curate
(e.g. `Thiopurine_S-methyltransferase_Deficiency`,
`Dihydropyrimidine_Dehydrogenase_Deficiency`,
`Glucose-6-Phosphate_Dehydrogenase_G6PD_Deficiency`), each of which has a live MONDO
class and a clinically defining toxicity its pathograph ends in; those are collected in
the `Pharmacogenomic_Adverse_Drug_Reactions` grouping. A grouping for this series was not
created: a grouping is a union of independently curated diseases, there are no member
entries to unite, and the series-curation guidance warns against building a grouping only
to mirror an OMIM series.

## How this was checked

- `just series-context "OMIMPS:608902"` — no dismech entry or grouping maps the series;
  no member has an entry anywhere in `kb/disorders/`.
- `runoak -i sqlite:obo:omim info` on each member and the series root (titles above).
- OLS `ontology=mondo` for the two MONDO classes: both `is_obsolete: true`, labels
  prefixed "obsolete …", no replacement or consider annotation.
- `rg` across `kb/` and `stubs/` for the five OMIM IDs, two MONDO IDs, and the series ID:
  no matches.

## Not recorded as stubs

An `OUT_OF_SCOPE` stub needs a live `mondo_id`. Three members have no MONDO class, and
the two obsolete classes have no successor, so `just tidy-stubs` would sweep such a stub
as stale. This report is the durable record instead, so the concept is not re-nominated.

## In-scope neighbours (not actioned here)

Specific drug consequences a pharmacogene gates — e.g. CYP2D6 and codeine-related opioid
toxicity, or CYP2C19 and clopidogrel treatment failure — would each be an individual
Disease/toxicity entry joining `Pharmacogenomic_Adverse_Drug_Reactions`, not an
"altered-metabolism" trait entry. They are candidates, left for separate curation.
