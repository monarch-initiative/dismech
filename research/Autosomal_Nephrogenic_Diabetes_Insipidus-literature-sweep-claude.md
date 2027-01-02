---
disease: Autosomal nephrogenic diabetes insipidus (AQP2-related)
mondo_id: MONDO:0007451
claim_issue: 23143
sweep_date: '2026-12-31'
searcher: Claude Code (Opus 5), own literature sweep
provider: none (no deep-research provider runs in this container; see dismech#24211)
database: PubMed/PMC via E-utilities, plus the committed Bookshelf index
---

# Literature sweep: autosomal nephrogenic diabetes insipidus (AQP2)

## Scope decision

**This is a Disease entry with two subtypes, not a grouping and not a subtype of
the X-linked form.**

`MONDO:0007451` *diabetes insipidus, nephrogenic, autosomal* is the AQP2-related
half of hereditary nephrogenic diabetes insipidus. Its sibling, the X-linked
AVPR2 form, already has an entry (`X-Linked_Nephrogenic_Diabetes_Insipidus`),
and the two share a clinical picture, a diagnostic pathway and a treatment
regimen while having **different genes, different inheritance and different
molecular lesions**. So this is a disease of its own rather than a subtype row
on that entry.

Within it, the recessive and dominant forms are `has_subtypes` rows rather than
separate entries, because they are the same gene and the same clinical disease.
What separates them is a real, documented mechanistic difference, which is what
a subtype row is for:

- **Autosomal recessive** (about 10% of congenital NDI): biallelic variants
  spread across the six transmembrane domains and five connecting loops. The
  mutant channels are misfolded, retained in the endoplasmic reticulum,
  monomeric, and cannot heterooligomerise with wild-type AQP2.
- **Autosomal dominant** (about 1%): variants confined to the **carboxyl
  terminus**. These channels fold correctly and conduct water, but are
  mis-sorted; because they fold correctly they form heterotetramers with
  wild-type AQP2 and drag it away from the apical membrane. That is a
  dominant-negative mechanism, and it is why the mutation location predicts the
  inheritance pattern.

`AQP2-P262L` is the exception that proves the rule and is curated as such: a
C-terminal variant with the cellular phenotype of a dominant mutant, found in
two families as a compound heterozygote with a recessive allele, whose
mis-sorting is overruled by wild-type AQP2 so that carriers are asymptomatic.

**Out of scope:** acquired nephrogenic diabetes insipidus (lithium,
hypercalcaemia, obstruction), the X-linked AVPR2 form, central/neurohypophyseal
diabetes insipidus (its own entry), and the "secondary inherited" NDI that
complicates Bartter syndrome, Fanconi syndrome, distal renal tubular acidosis
and the other tubulopathies — each of those is its own disease, and the NDI is a
feature of it.

## Searches

| # | Query | Hits | Kept | Note |
|---|---|---|---|---|
| 1 | `AQP2 nephrogenic diabetes insipidus mutation` | 12 | 4 | the reviews and the cohort studies |
| 2 | `aquaporin-2 dominant nephrogenic diabetes insipidus` | 12 | 3 | found the GeneReviews chapter and the dominant mechanism |
| 3 | `autosomal recessive nephrogenic diabetes insipidus AQP2 trafficking` | 2 | 1 | |
| 4 | `aquaporin-2 endoplasmic reticulum retention misfolding nephrogenic diabetes insipidus` | 3 | 1 | PMID:12191971, the cell-biology backbone |
| 5 | `aquaporin-2 dominant negative heterotetramer basolateral missorting` | 0 | 0 | nothing; the mechanism is in the reviews instead |
| 6 | `Aqp2 mouse model nephrogenic diabetes insipidus knock-in` | 4 | 2 | the T126M knock-in and its conditional successor |
| 7 | `nephrogenic diabetes insipidus thiazide amiloride treatment` | 0 | 0 | too specific; rerun as #8 |
| 8 | `nephrogenic diabetes insipidus hydrochlorothiazide treatment children` | 8 | 2 | |
| 9 | `congenital nephrogenic diabetes insipidus hydronephrosis bladder` | 8 | 2 | the urinary-tract complication |
| 10 | `AQP2 nephrogenic diabetes insipidus cohort patients genotype` | 2 | 2 | |
| 11 | `Aqp2 knock-in mouse nephrogenic diabetes insipidus` | 0 | 0 | the hyphenless form of #6 returns nothing, which is a lesson about the index rather than about the literature |

## References read

| Reference | `content_type` | What it is, and what it is cited for |
|---|---|---|
| PMID:20301356 | abstract_only | **GeneReviews**, *Hereditary Nephrogenic Diabetes Insipidus*. The phenotype, diagnosis, management and agents-to-avoid baseline. Covers both genes; the AQP2 diagnostic criterion it states is biallelic. |
| PMID:32993088 | full_text_xml | 2020 review of AQP2 mutations and post-translational regulation. The mechanistic backbone: the recessive/dominant split, the ER-retention and heterotetramer mechanisms, the P262L exception, the 90/10/1% shares. |
| PMID:36460218 | abstract_only | 2023 review, genetic basis. Second source for the 90/10 split and for AQP2 being inherited either way. |
| PMID:27156763 | abstract_only | Bichet, 2016. Both genetic forms; perinatal testing; that most mutant proteins of both genes are ER-trapped. |
| PMID:12191971 | abstract_only | Five families, seven novel AQP2 variants, oocyte expression. Concludes ER retention is the main and possibly only cell-biologic basis of recessive missense NDI, and reports residual water permeability for A47V (40%) and T125M (25%). |
| PMID:11035038 | abstract_only | The AQP2-T126M knock-in mouse: neonatal failure to thrive, death by day 6 without fluid, low urine osmolality unresponsive to a V2 agonist, ER-retained core-glycosylated protein, collecting-duct dilatation and papillary atrophy. |
| PMID:18854434 | abstract_only | The conditional knock-in that survives to adulthood, and partial rescue of urine osmolality by the Hsp90 inhibitor 17-AAG, with no effect in AQP2-null mice. |
| PMID:25902753 | abstract_only | 25-patient NDI cohort: one female homozygous for AQP2 p.Ala86Val; the rest AVPR2. The presenting laboratory picture (Na 150 ± 10 mEq/L, plasma osmolality 311 ± 18 mOsm/kg, Z-height −1.9). |
| PMID:24337364 | abstract_only | Ten boys with NDI: urinary tract dilatation in seven, reduced or resolved on treatment in all seven, diuresis 10.5 → 4.4 ml/kg/h, and earlier treatment associated with resolution. |
| PMID:39256939 | abstract_only | A 2024 family with a novel AQP2 deletion inherited dominantly; a worked dominant case. |
| PMID:33996673 | full_text_xml | Population variants plus structural analysis in NDI. |

## What the sweep could not settle

1. **No prevalence figure for the autosomal form by itself.** The literature
   gives congenital NDI's shares (90% X-linked, ~10% recessive AQP2, ~1%
   dominant AQP2) but a share of cases is not a prevalence. Any prevalence
   record here has to be stated as a share with its denominator, not as a rate.
2. **No natural-history series of the dominant form.** It is reported as single
   families, so its course is assembled from case reports rather than measured.
3. **Whether the dominant form is milder** is asserted in places and not, as far
   as this sweep found, measured against the recessive form in one cohort.
4. **The P262L carriers' asymptomatic state** rests on the two families
   described in one paper; nothing replicates it.
5. **Nothing in this sweep reports a treatment trial.** The thiazide/amiloride/
   indomethacin regimen is supported by cohort and before-and-after data, not by
   a randomised comparison, and the entry says so.
6. **17-AAG rescue is a mouse result only.** No human study of chaperone or
   Hsp90-directed therapy in AQP2 NDI was found; the mouse link records the gap.
