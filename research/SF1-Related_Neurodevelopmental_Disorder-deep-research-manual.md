---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-26T20:30:00Z'
end_time: '2026-12-26T21:15:00Z'
duration_seconds: 2700.0
citation_count: 2
notes: >
  Manual literature review from PubMed and PMC, carried out because the
  just research-disorder providers are not used for this work. Both cited
  records were retrieved through the PubMed E-utilities and confirmed to exist
  before use, and every quoted passage was checked against the cached
  reference text. No automated research provider was involved.
---

## Question

Provide a mechanistically focused, disease-level review of SF1-related
neurodevelopmental disorder suitable for dismech curation: whether the
gene-disease relationship is established, the molecular mechanism, phenotypes
with their denominators, and diagnosis.

## Method

Searches were run against PubMed with the E-utilities on 2026-12-26:

- `SF1[tiab] AND (spliceosomopathy[tiab] OR "neurodevelopmental"[tiab]) AND ("splicing factor 1"[tiab] OR SF1[Title])` — 2 records
- a 60-day journal sweep of the target journals with the open-access filter,
  which first surfaced the 2026 familial report

SF1 is a short symbol that collides with unrelated text, so the knowledge base
was checked for an existing entry by listing `kb/disorders` and `kb/groupings`
for the disease words and by grepping the gene symbol as a whole word. No entry,
no stub and no open pull request touched it.

## Output

# SF1-Related Neurodevelopmental Disorder: Mechanistic Summary

## Is the gene-disease relationship established?

Yes, by one cohort. A 2025 Am J Hum Genet study assembled 15 probands from 13
genetic centres through GeneMatcher, all with heterozygous SF1 variants absent
from gnomAD controls, and added functional work in neural progenitor cells
(PMID:40987292). Its own conclusion is that the findings "establish SF1
dysfunction as an additional spliceosomopathy contributing to neurodevelopmental
disorders".

A 2026 Orphanet J Rare Dis report adds the first familial transmission, in three
affected members of one Czech family, and describes itself as expanding the
variant spectrum rather than as establishing the relationship (PMID:43087039);
it refers to the 2025 work as having "recently been suggested" the gene as a
cause. The entry therefore rests on the 2025 cohort for the gene-disease claim
and uses the 2026 family for the inheritance and mechanism nuance it adds.

There is no MONDO class for this disorder. A search of MONDO through the EBI OLS
for both "SF1-related neurodevelopmental disorder" and "splicing factor 1
neurodevelopmental" returned no matching class, so `disease_term` is omitted and
the omission is explained in the entry's notes, following the pattern other
dismech entries use for gene-disease pairs that MONDO has not yet named.

## Mechanism

SF1 "recognises and binds the intronic branchpoint consensus sequence near the
acceptor splice site, thereby forming the E complex and facilitating U2 snRNP
binding" (PMID:43087039), and the cohort paper describes it as "a core component
of pre-mRNA processing, facilitating early spliceosome assembly at the 3' splice
site and regulating alternative splicing" (PMID:40987292).

The mechanism recorded is loss of function, supported by three strands:

1. The variant spectrum includes six truncating changes among fifteen
   (PMID:40987292).
2. SF1 is predicted intolerant to loss of function (pLI = 1, LOEUF = 0.18);
   these are predictions, graded computational in the entry.
3. Depleting SF1 in neural progenitor cells "alters gene expression and
   alternative splicing programs, particularly in genes involved in neuronal
   differentiation, synaptic transmission, and axonal guidance"
   (PMID:40987292).

One finding does not fit a simple null model and is recorded as a knowledge gap
rather than as mechanism: the familial variant lies in the last exon, and
functional analysis "confirmed that this alteration does not trigger
nonsense-mediated decay (NMD), and aberrant transcripts with premature
termination codons are preserved" (PMID:43087039). Whether it acts by reduced
dose or through a truncated protein has not been assayed.

## Phenotypes and their denominators

All counts come from the cohort of 15, except the psychiatric diagnoses, whose
denominator is the subgroup aged three years or older. The cohort was referred
for developmental disorders, so its rates are not population estimates.

- Developmental delay in the first years of life: all 15, but global in only
  seven; seven others had normal gross motor milestones with language delay, and
  one regressed before slowing.
- Delayed speech: most individuals, with all eventually reaching some oral
  communication and older individuals still struggling with complete sentences.
- Autism spectrum disorder: 9, the most common diagnosis in the older subgroup.
- Mild or moderate intellectual developmental disorder: 7.
- Attention deficit hyperactivity disorder: 5.
- Behavioural difficulties: 13 of 15, mostly in those already diagnosed with
  autism or attention deficit hyperactivity disorder, so this largely overlaps
  the two rows above rather than adding independent cases.
- Seizures: 3 of 15, of whom two had single seizures and one an ongoing focal
  epilepsy with continuous spikes and waves during slow sleep.
- Mild facial features in all 15, most often a high or broad forehead (5),
  low-set or rotated ears (4) and epicanthic folds (4). No route from the
  splicing defect to craniofacial development has been proposed, and the
  cohort's own quote counts features rather than supporting a causal step, so
  these phenotypes are recorded without a pathograph edge.
- Limb-extremity anomalies in 10 of 15, within which brachydactyly of hands,
  feet or both (5) and nail hypoplasia of fingers, toes or both (5) are the
  commonest. Both reports describe the limb pattern as variable, and the
  reported family's own limb findings are narrow fingers, valgus instability of
  the elbows and pes planovalgus rather than these.
- Postnatal growth retardation in 5 of 15, two of whom had growth hormone
  therapy. Neonatal measurements were normal apart from two infants small for
  gestational age. The authors advise close growth monitoring to judge whether
  early growth hormone therapy is needed, which is why growth belongs to the
  disorder rather than being incidental. The familial report notes tall stature
  in its proband; its discussion places this in her alone and not in her sister
  or mother, while its own Table 2 labels the sister tall too, and its authors
  say they cannot rule tall stature out as an independent trait of that family.
  It is a caveat on this feature, not a finding against the cohort count.
- Ocular abnormality with visual impairment in 6 of 15, and in all three
  members of the reported family, which calls the findings too variable between
  individuals to characterise further. Strabismus specifically in 3 of 15, and
  in all three family members.
- Atrial septal defect in 2 of 15, the only cardiac finding reported. The
  familial report gives the same figure as a congenital heart defect in 2 of 15.
- Dental abnormality in 5 of 15 and skin abnormality in 4 of 15, both counted
  by the familial report from the same cohort and neither characterised
  further; neither was present in its own three members. Whether the skin count
  overlaps the nail hypoplasia count cannot be told from either paper, since
  the per-individual table is in a supplement not read here.
- Cryptorchidism in 2 individuals. The cohort holds eight males and seven
  females, so the denominator here is the eight males.

These physical features were missing from the first version of this report and
of the entry. They come from the same results section the report already drew
the facial features from.

## Diagnosis

Exome sequencing in 12 probands and genome sequencing in 3 (PMID:40987292).
No treatment evidence exists for this disorder, so the entry has no treatments
section.

## Left for a separate change

SF1 is not yet a member of the Spliceosomopathies grouping entry. Adding it
there would pull that entry into CI scope and is better done on its own.
