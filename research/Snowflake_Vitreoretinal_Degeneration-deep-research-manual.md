---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-22T16:00:59Z'
end_time: '2026-12-22T16:23:49Z'
citation_count: 18
notes: >
  No automated deep-research provider was available in this environment. This
  review was compiled by hand from PubMed searches run through E-utilities:
  "snowflake vitreoretinal degeneration" (24 records), a broader snowflake and
  retina search (40 records), KCNJ13 (83 records; the newest 60 listed), and
  KCNJ13 or Kir7.1 combined with R162W, snowflake or dominant (16 and 14
  records). Abstracts of the in-scope records were read. PMC full text was read
  for PMID:18179896 and PMID:42199967, and the relevant sections for
  PMID:42324408, PMID:23977131, PMID:23255580 and PMID:35096838. The 1974 first
  description (PMID:4812083) has no abstract in PubMed and is cited by title
  only, as is a short 1982 report (PMID:7171777) that is not used. A 2026 letter
  on the vitreoretinal interface (PMID:42484574) also has no abstract and is not
  used. PubMed searches of GeneReviews found no chapter for this disease.
  ClinicalTrials.gov could not be reached from this environment and was not
  searched.
---

## Question

Provide a disease-level review of snowflake vitreoretinal degeneration
(MONDO:0008663; OMIM 193230; Orphanet 91496) suitable for dismech curation:
disease framing and lump/split against the recessive KCNJ13 disease, genetics,
mechanism, phenotypes with frequencies, diagnosis, epidemiology, treatment,
natural history and open questions.

## Output

# Snowflake vitreoretinal degeneration

## 1. Disease framing, nomenclature and lump/split

Snowflake vitreoretinal degeneration (SVD) was first described in 1974 in one
American family [PMID:4812083]. It is an autosomal dominant eye disease with
fibrillar vitreous degeneration, early-onset cataract, minute crystalline
deposits in the retina and retinal detachment [PMID:18179896]. The original
family was re-examined in 2003, when linkage to COL2A1, COL11A1 and the Wagner
disease locus was excluded [PMID:14644728]. In 2004 the disease was mapped to
chromosome 2q36, which showed that it is separate from Stickler syndrome and
Wagner disease [PMID:15557460]. In 2008 a KCNJ13 variant was found
[PMID:18179896].

KCNJ13 also causes autosomal recessive Leber congenital amaurosis 16, through
biallelic loss of function [PMID:21763485]. The two diseases differ in
inheritance, severity and vitreous involvement [PMID:35096838], and are separate
terms in MONDO and OMIM. SVD is curated as its own disease.

"Snowflake degeneration" was also used for families that were never genotyped.
Seventeen of 37 members of one family were affected [PMID:6626003]. Ten patients
in four families had granular peripheral deposits that could stay stable for
years [PMID:7162796]. One report argued that the condition might be a variant of
retinitis pigmentosa [PMID:3489996]. The gene-discovery authors wrote that two
other reported families did not match the current picture of SVD
[PMID:18179896]. These reports are treated as weak evidence.

## 2. Genetics

- c.484C>T (p.Arg162Trp), heterozygous, was present in every affected member of
  the original family and absent from unaffected members and 210 controls. No
  obligate carrier was unaffected [PMID:18179896].
- The same variant was found in four affected members of a Swedish family
  [PMID:35477418] and in one 18-year-old patient [PMID:36440807].
- c.341T>C (p.Leu114Pro) was found in four unrelated families. The authors
  propose that it is likely pathogenic. All four probands carried further
  variants in other genes, and few relatives were tested [PMID:42199967].
- That paper says that three original families carry p.Arg162Trp. The discovery
  paper describes one.
- ClinGen rates KCNJ13 and autosomal dominant SVD as Moderate
  (CGGV:assertion_9cc8b502-a6f1-4b2f-a108-86fcb81707c0-2025-07-03T160000.000Z).

## 3. Mechanism

Kir7.1 is a tetrameric potassium channel in the apical membrane of the retinal
pigment epithelium (RPE).

- **Discovery study.** Rat p.Arg162Trp Kir7.1 in CHO cells gave a nonselective
  cation current, depolarized the cells and reduced their survival
  [PMID:18179896].
- **Oocytes.** The human mutant alone gave no current. Equal amounts of mutant
  and wild type gave about 17% of the wild-type current with normal selectivity,
  a dominant-negative effect [PMID:23255580].
- **CHO and HEK cells.** The human mutant was non-functional. Coexpression
  reduced the current and depolarized the cells by 24 mV [PMID:23977131].
- **Linked subunits.** Less than a fifth of full activity is expected in
  heterozygous cells [PMID:33219695].
- **Structure.** The mutant tryptophans point into the pore and narrow it from
  7 to 2.6 angstroms [PMID:42324408].
- **p.Leu114Pro.** Coexpression in HEK293 cells reduced the current to the level
  of the mutant alone [PMID:42199967].

The steps from the channel to the eye findings are hypotheses. Authors have
proposed disturbed subretinal potassium buffering for the b-wave, reduced fluid
flow across the RPE for myopia and the liquid vitreous, and loss of barrier
integrity for the snowflakes [PMID:23977131]. Depolarization has been suggested
as the reason for the vitreous changes [PMID:35096838].

Two of these points are disputed. Another group predicts that low potassium
conductance in the RPE increases potassium and fluid absorption in the dark, the
opposite of reduced flow, and suggests that the b-wave change could be secondary
to photoreceptor defects [PMID:23255580]. Neither has been tested in SVD.

Mice that lose Kcnj13 in the RPE keep their RPE cells but lose photoreceptors
[PMID:35096838]. They model absence of the channel and not a dominant allele.

## 4. Phenotypes and frequencies

Counts from the original family [PMID:14644728]:

| Finding | Count |
|---|---|
| Fibrillar vitreous degeneration | 6/6 |
| Early-onset cataract | 5/6 |
| Peripheral retinal abnormalities | 5/6 |
| Snowflake deposits | 4/6 |
| Corneal guttae | 4/5 |
| Retinal detachment | 3/14 (1/6 of those examined) |

Other findings:

- Optic nerve head dysmorphism [PMID:18179896; PMID:18309337].
- Low scotopic b-wave in all seven patients studied, raised rod thresholds after
  the early stage, and peripheral field defects. No patient had an extinguished
  ERG [PMID:7283319].
- Macular dystrophy as the main feature in the Swedish family, with early
  cataract in two members and retinal detachment in two [PMID:35477418].
- Retinoschisis, macular hole, vitreomacular traction and high myopia in one
  patient who had no guttae or juvenile cataract [PMID:36440807].
- Retinoschisis, lattice degeneration, myopia and variable ERG changes with
  p.Leu114Pro. Two of the four probands had lamellar macular hole changes, and
  one had mild vitreomacular traction [PMID:42199967].
- Mild atrophy of the peripheral pigment epithelium, described as common
  [PMID:18309337].

## 5. Diagnosis

The peripheral crystals may be visible only with a contact lens
[PMID:18309337]. Panel-based genetic testing is advised for atypical cases
[PMID:36440807]. Orofacial, hearing and joint features of Stickler syndrome are
absent. Night blindness, posterior chorioretinal atrophy and tractional
detachment point to Wagner disease instead [PMID:14644728]. One patient with
p.Leu114Pro was first diagnosed with juvenile retinoschisis [PMID:42199967].

## 6. Epidemiology

No prevalence has been measured. Genotyped reports cover the original family, a
Swedish family, one single patient and four p.Leu114Pro families.

## 7. Treatment

No disease-specific treatment exists [PMID:42324408]. Reported management is
surgical: repair of retinal detachment [PMID:36440807], cataract surgery and
epiretinal membrane peeling [PMID:42199967]. Laser treatment of retinal breaks
was recommended in a family that was not genotyped [PMID:6626003]. Dorzolamide
and acetazolamide did not clearly improve macular schisis in one patient.
Another received topical dorzolamide for cystoid macular edema, and schisis was
still present on later OCT [PMID:42199967].

## 8. Natural history

The vitreous and optic nerve changes are regarded as congenital, and the
retinal, corneal and lens changes as progressive [PMID:18179896]. Vision usually
declines slowly. Members of the original family were diagnosed between 12 and 85
years of age [PMID:18179896].

## 9. Open questions

1. How does an RPE channel defect affect the vitreous, lens, cornea and optic
   nerve head?
2. Is p.Arg162Trp a leaky or a silent channel in the human eye? Most later work
   supports a silent, dominant-negative subunit.
3. Is Kir7.1 present in the internal limiting membrane? One study found it there
   [PMID:18179896] and another found it only in the RPE [PMID:23255580].
4. Does the channel defect reduce or increase fluid absorption across the RPE?
   One group proposes a reduction [PMID:23977131] and another predicts an
   increase in the dark [PMID:23255580].
5. Do the p.Leu114Pro families have the same disease as the original family?

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.
