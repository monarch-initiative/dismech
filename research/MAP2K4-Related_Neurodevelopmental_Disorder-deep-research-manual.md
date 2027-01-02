---
entry: MAP2K4-Related_Neurodevelopmental_Disorder
provider: manual_pubmed_review
model: n/a
date: 2027-01-02
---

# MAP2K4-related neurodevelopmental disorder: manual literature review

This is a manual literature review, written from the source named below rather
than by the `just research-disorder` providers. The paper was verified to exist
by fetching its PubMed record, and every quotation in the entry comes out of the
reference cache through a script.

## How the disorder was found

The daily 60-day sweep of eleven journals found nothing new on 1 January, so
this batch widened the window to the 60 days before it, by PubMed entry date
(1 September to 2 November 2026). Of the 290 papers returned, 272 had never
appeared in the ledger, and ten of those report a gene-disease association for
the first time. Each candidate gene was checked against the 5,104 entries and
1,339 stubs by gene symbol and by content. MAP2K4 was one of two genuine gaps:
the symbol appears in the knowledge base only in the pancreatic ductal
adenocarcinoma entry, as a somatic event.

## Sources

| Reference | What it contributes |
| --- | --- |
| PMID:42869028 | The only report: ten individuals, nine variants de novo, the shared-feature list, and the CRISPR-edited neuron work. Abstract only in the cache. |

## What the abstract supports, and what it does not

The report is `abstract_only` in the reference cache even though its PubMed
record lists a PMC identifier, which is the usual trap: triage on the fetch
result, not the identifier. So the entry is deliberately thin.

Supported:

- Ten individuals with MAP2K4 variants, nine of them de novo, one of unknown
  inheritance.
- Shared features: developmental delay **or** intellectual disability, epilepsy,
  and variable congenital malformations most often affecting the genitourinary
  system. The "or" is why no count is claimed for delay or for intellectual
  disability, and why each row says so.
- In CRISPR-edited induced pluripotent stem cell-derived neurons made
  MAP2K4-deficient: reduced JNK pathway activation, and impaired maturation in
  the neurogenin 2 system with persistent progenitor-like cells and disrupted
  neurite morphology.
- No germline MAP2K4 disease association existed before this report, while
  somatic MAP2K4 loss is established in cancer.

Not supported, and therefore not in the entry:

- **No variant is named**, so none is recorded as a structured `variants` item
  and the gene record's `relationship_type` is `UNKNOWN` rather than
  `CAUSATIVE`. Nine de novo variants in an overlapping phenotype is strong
  genetic evidence, but with no allele readable there is nothing to check.
- **The mechanism is engineered deficiency, not a patient variant.** The neurons
  were edited to lack MAP2K4; no individual's cells were tested in what can be
  read, and a missense change in a kinase can reduce, abolish or raise activity.
  The edge from variant to reduced JNK activation is therefore `UNKNOWN`, and a
  KNOWLEDGE_GAP says why.
- **Nothing connects the cellular findings to the clinical picture.** The edge
  into developmental delay is `UNKNOWN` and carries only the authors' framing.
- **No counts, no ages at onset, no seizure types, no named malformations.** A
  CURATION_TODO lists each of these against the full text.
- **No MONDO class, no ClinGen validity record and no GeneReviews chapter**
  exist for this gene, all three checked and stated in the entry.

## Worth noting for a later run

The abstract places this disorder in a "spectrum of JNK pathway disorders".
The knowledge base has no grouping for that spectrum, though the pathway runs
through several entries, TRAF6 deficiency among them. If the full text names
the other members, a grouping entry may be worth building; an EMERGING_HYPOTHESIS
records the question rather than assuming the answer.

No `cache/hgnc` row exists for hgnc:6844. The identifier and label were
confirmed at OLS, which returns MAP2K4 with the definition "mitogen-activated
protein kinase kinase 4". The neighbouring identifiers are a pseudogene
(hgnc:43837, MAP2K4P1) and MAP2K7 (hgnc:6847), so guessing from a neighbour
would have been wrong.
