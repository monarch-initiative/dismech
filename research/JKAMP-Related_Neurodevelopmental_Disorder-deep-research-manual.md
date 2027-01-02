---
entry: JKAMP-Related_Neurodevelopmental_Disorder
provider: manual_pubmed_review
model: n/a
date: 2027-01-01
---

# JKAMP-related neurodevelopmental disorder: manual literature review

This is a manual literature review, run with PubMed, Consensus and a Firecrawl
research search rather than with the repository's `just research-disorder`
providers. Every paper cited below was verified to exist by fetching its
PubMed record, and every quotation in the entry comes out of the reference
cache.

## How the papers were found

The Genetics in Medicine cohort (PMID:42992451) came from the 60-day
eleven-journal sweep on 2026-12-19 and sat on the deferred list because its
full text never opened in PMC. It was re-checked on 2026-12-30 and again on
2027-01-01, both times still abstract-only, and was picked up on 2027-01-01 as
the best tier (a) candidate: a disorder with no entry in the knowledge base.

**One Consensus search changed the entry.** Searching for JKAMP, ERAD and
neurodevelopmental disorder returned, as its first result, a second and larger
cohort in the American Journal of Human Genetics (PMID:41643666) that the
journal sweep had never seen, because it was published in February 2026 and so
falls outside a 60-day window. That paper has full text in PMC, a zebrafish
model and the mechanistic work. PubMed found it only once its distinctive terms
(JKAMP and GPR37) were searched together; a query built around the gene and the
pathway returns just two old cell-biology papers, because PubMed's term
translation treats JAMP as a journal abbreviation.

The same Consensus search returned the original characterisation of the protein
under its earlier name, JAMP (PMID:18784250), and the RNF5 work that bounds its
activity (PMID:19269966), along with the SEL1L-HRD1 literature that defines the
ERAD-associated neurodevelopmental disorder group the Genetics in Medicine
abstract compares this condition to.

## What each paper contributes

| PMID | Contribution | Cache |
|---|---|---|
| 41643666 | 14 individuals from 10 families, the variants, the imaging, the zebrafish knockout and the GPR37 mechanism | full text |
| 42992451 | 10 individuals from 6 families, the cardinal features, the urogenital manifestations, the progressive course | abstract only |
| 18784250 | The protein's identification as a seven-transmembrane ER protein that links chaperones, ligases and proteasome subunits | full text |
| 19269966 | What JKAMP does at the ER membrane, and the substrates whose clearance depends on it | abstract only |

## The mechanism as the sources give it

JKAMP encodes a 311-amino-acid ER protein with seven predicted transmembrane
domains. Its function is to bring the proteasome to the ER membrane so that
misfolded membrane proteins can be degraded. That function is selective: the
earlier work found it promotes degradation of membrane-associated substrates
but not of misfolded luminal or cytosolic proteins, and in the one patient
fibroblast line available, procollagen I is still secreted on time, so general
export through the ER and Golgi is intact.

One truncating allele reaches no protein: the fibroblasts of the single
individual tested show no band for p.Arg188Ter and reduced transcript, which
the authors phrase as suggesting nonsense-mediated decay. That was shown for
that allele alone. Two of the cohort's other frameshifts, c.871dup and c.878del,
change only the last residues of the 311-amino-acid protein, where decay is
less likely, and neither they nor the two splice-site alleles were examined in
patient cells. The three missense alleles take a different route to the same
end, forming self-association aggregates instead of distributing through the
ER.

The downstream substrate the larger paper follows is GPR37, a brain-enriched
orphan G protein-coupled receptor expressed in neurons and oligodendrocytes and
a known JKAMP interactor. Without JKAMP it is stabilised, accumulates in the
ER and reaches the plasma membrane less. The zebrafish knockout loses myelin
basic protein expression while oligodendrocyte precursor markers stay
unchanged, which the authors read as a defect in myelin sheath formation
itself.

The direction of that last step does not follow from GPR37 alone, and the paper
says so in its own introduction and discussion. Deleting Gpr37 in mice gives
precocious oligodendrocyte differentiation and hypermyelination, and GPR37 is
described there as an inhibitor of late-stage oligodendrocyte differentiation
and myelination; a second mouse study found reduced myelin-associated
glycoprotein and greater vulnerability to demyelination instead. So losing
surface GPR37 by itself would predict more myelin, not the delayed myelination
seen on imaging. The authors' answer is that the sum of JKAMP's interactions
tips the balance toward hypomyelination, and that its role in myelin formation
may depend on further receptors that promote myelinating glial development.
That is reasoning rather than a measurement, so the entry marks the edge from
surface GPR37 to impaired myelination UNKNOWN and records the conflict on the
edge and in the open question.

## What the entry deliberately does not say

- **It never adds the two cohorts together.** Whether any family appears in
  both cannot be told from what can be read here: the Genetics in Medicine
  report is abstract-only, neither paper cites the other in what is readable,
  and the founder alleles differ as described. The entry gives each cohort its
  own count, and a knowledge gap records the question.
- **It does not claim GPR37 explains the phenotype.** All the GPR37 work is in
  cell lines and one individual's fibroblasts; nothing in patients or in the
  fish measures it, JKAMP has other substrates, and the mouse literature the
  paper cites points the other way on myelin.
- **It does not say that heterozygotes are unaffected.** Eight of the ten
  families are consanguineous and segregation went into the variant filtering,
  but neither report describes the carrier parents' own phenotypes.
- **No frequency or prevalence** is recorded; neither report gives one.
- **No treatment** is described in either report, so the entry has no treatment
  section.
- The **phenotype counts all come from PMID:41643666**, since that is the
  report with a per-patient table. PMID:42992451 names developmental delay,
  intellectual disability, hypotonia, seizures and urogenital manifestations as
  cardinal features of its 10 individuals and gives no counts, so no
  every-individual claim in the entry covers that cohort.

## Not curated

The three variants of PMID:42992451, the per-patient clinical picture of that
cohort, which urogenital malformations its cardinal features refer to, and what
its dystonia looked like may all be in the body of that paper, which is
abstract-only here. The supplemental case reports and Table S2 of
PMID:41643666 hold further per-individual detail that the cached extraction
does not carry.
