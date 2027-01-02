---
entry: SRSF3-Related_Neurodevelopmental_Disorder
provider: manual_pubmed_review
model: n/a
date: 2027-01-02
---

# SRSF3-related neurodevelopmental disorder: manual literature review

This is a manual literature review, written from the sources named below rather
than by the `just research-disorder` providers. Every paper cited was verified
to exist by fetching its PubMed record, and every quotation in the entry comes
out of the reference cache through a script, not by hand.

## How the disorder was found

The daily 60-day sweep of eleven journals found nothing new on 1 January, so
this batch widened the window: the same seven genetics and metabolic journals
over the 60 days before that window, by PubMed entry date (1 September to
2 November 2026). That returned 290 papers, of which 272 had never appeared in
the ledger, and ten of those report a gene-disease association for the first
time. Each candidate gene was then checked against the 5,104 entries and 1,339
stubs by gene symbol and by content, because a grouping entry's member list is
not a reliable index: two members that an earlier run recorded as missing,
TTC19 and UQCC2, in fact have full entries whose filenames differ from the
member names only in spelling.

SRSF3 was one of two genuine gaps with no entry and no stub. A Consensus search
on SRSF3 returned the same cohort paper as its first hit and no second cohort,
so the literature on this disorder is one paper.

## Sources

| Reference | What it contributes |
| --- | --- |
| PMID:42901169 | The only clinical report: nine individuals, six de novo variants, the phenotype table with its own HPO terms, and every functional experiment the entry cites. |

The paper's own introduction and discussion supply the background the entry
marks as such: the domain boundaries of the 164-amino-acid protein, the
requirement for SRPK2 phosphorylation of its C terminus, where YTHDC1 and NXF1
bind on the arginine/serine-rich domain, the embryonic lethality of complete
Srsf3 loss in mice, and the cell types affected by conditional Srsf3 loss.

## Mechanism as the entry records it

Six de novo variants split into three classes, and the paper's central claim is
that they do not share one mechanism.

- **All five variant proteins tested bind polyadenylated RNA less well**, from
  about 24 to about 60 per cent of wild type. This is the only defect common to
  every variant.
- **The three C-terminally truncated proteins** (p.Arg137Ilefs∗16, p.Arg149∗,
  p.Ser160Valfs∗3) lose SRPK2-mediated phosphorylation while still binding the
  kinase, are intrinsically unstable, and shuttle poorly between nucleus and
  cytosol, behaving like the non-shuttling control protein SRSF2.
- **Binding to the export machinery moves in both directions.** YTHDC1 binding
  falls to about 27 per cent for p.Arg137Ilefs∗16 and about 44 per cent for
  p.Arg149∗, is unchanged for p.Ser160Valfs∗3, and *rises* about 1.8-fold for
  p.Ser81Trp. The entry therefore annotates that node with protein binding and
  no modifier.
- **One allele, c.330_331del, triggers nonsense-mediated decay** of its own
  transcripts, yet total SRSF3 messenger RNA and protein in that individual's
  fibroblasts match controls. The authors say this argues against
  haploinsufficiency as the mechanism, at least in that cell type, and set out
  two readings: the variant is benign, or it is pathogenic by a route unlike
  the others in cells that cannot compensate. The entry records the decay and
  the compensation as a node with no downstream edge, and a CONTROVERSY
  discussion carries the question.

## What the entry deliberately does not say

- **It does not connect the molecular defects to the brain.** Every experiment
  is ectopic expression of tagged protein in HEK293T or HeLa cells, or
  fibroblasts from one individual. No neural cell, organoid or animal carries
  any of these variants. RNA sequencing of the one patient line available found
  no significant difference in alternative splicing, and the entry carries that
  negative result as REFUTE on the edges into the clinical picture, which are
  graded UNKNOWN for the same reason. **Those edges leave the RNA-binding node**,
  not a later one: reduced binding to polyadenylated RNA is the defect every
  tested variant protein shares, so an edge from any downstream node would tie
  the phenotype to the truncations alone and leave the two
  RNA-recognition-motif missense alleles, which are stable and shuttle
  normally, with no route at all.
- **It does not call the variants a loss of function as a class.** The phrase
  fits the truncations; p.Ser81Trp increases one interaction. Under ACMG and AMP
  criteria the authors classify five of the six as likely pathogenic or
  pathogenic and c.330_331del as a variant of uncertain significance, which is
  what the gene record's CAUSATIVE value rests on and what the CONTROVERSY
  discussion quotes.
- **It makes no claim about c.330_331del's pathogenicity**, because the authors
  make none.
- **It adds no frequency or prevalence**, and no treatment section: the report
  gives neither.
- **Most phenotype counts are out of eight, not nine**, because Table 1 records
  subject 4 as N/A on every row except intellectual disability, which is why
  that row is out of the seven subjects assessed. The autism figure comes from
  the results text, which counts autistic behavior in four individuals
  (subjects 2 and 7 to 9) and other behavioural features in subjects 3 and 7, so
  the row's total of five counts subject 3's short attention span.
- **No MONDO class** exists for an SRSF3-related disorder, so no disease term is
  bound, and the GeneReviews index holds no chapter under either synonym.

## Not curated

Table S4, which summarises each variant protein's functional profile, and the
supplemental figures behind the phosphorylation, localisation and speckle
quantifications are not in the cached extraction. The entry's per-variant
percentages all come from the main text. No `cache/hgnc` row exists for
hgnc:10785; the identifier and label were confirmed at OLS, which returns SRSF3
with the definition "serine and arginine rich splicing factor 3".
