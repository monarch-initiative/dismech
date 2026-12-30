---
provider: claude
model: claude-opus-5-6
harness: dismech curation-thread literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2026-12-30T17:30:00Z'
template_variables:
  disease_name: Leukoencephalopathy with Calcifications and Cysts
  mondo_id: MONDO:0013803
  category: Mendelian
verification:
  searches_run: 12
  primary_papers_found: 24
  new_references_added: 24
note: >
  Provenance record for the curation of MONDO:0013803 (claim dismech#23140). No
  deep-research provider could be run from this curation environment: the
  claude_code provider reports that Claude Code is not signed in inside the
  container, and no other provider credentials are configured. The person
  directing this curation asked for the curating agent to run its own literature
  sweep and commit it as the research record, which is this file. That route is
  not yet written into the repository's own rules, which still require a
  provider-generated deep-research report; dismech#24211 asks the maintainers to
  decide, and is open. Every reference listed here was fetched into
  references_cache/ with `just fetch-reference` and every snippet used in the
  entry was copied from the cached body.
---

# Leukoencephalopathy with calcifications and cysts (LCC, Labrune syndrome) — literature sweep

Searches were run against PubMed E-utilities (esearch/esummary) on 2026-12-30, plus
Orphanet (ORPHA:542310, via the committed structured source), ClinicalTrials.gov,
WHO ICTRP, GEO and the committed Bookshelf index.

## Searches

| Query | Hits | Used for |
|---|---|---|
| `SNORD118` | 54 | gene discovery, variant spectrum, U8 biology |
| `leukoencephalopathy AND calcifications AND cysts` | 170 | cohorts, case series, neurosurgical series |
| `Labrune syndrome` | 46 | eponymous reports, reviews |
| `U8 snoRNA` | 67 | U8 processing, rRNA maturation, p53 |
| `leukoencephalopathy calcifications cysts AND bevacizumab` | 13 | all published bevacizumab-treated cases |
| `SNORD118 AND zebrafish` | 2 | the only animal model |
| `SNORD118 AND mouse model` | 3 | confirmed no mammalian model exists |
| `leukoencephalopathy calcifications cysts AND (neuropathology OR biopsy)` | 3 | autopsy and biopsy histopathology |
| `leukoencephalopathy calcifications cysts AND (seizures OR epilepsy)` | 4 | seizure phenotype |
| `leukoencephalopathy calcifications cysts AND neurosurgery` | 28 | surgical outcome, recurrence |
| `leukoencephalopathy calcifications cysts AND blood-brain barrier` | 3 | barrier-failure mechanism |
| `leukoencephalopathy calcifications cysts AND GeneReviews` | 0 | see below |

## What the sweep established

**Gene and allelic architecture.** Biallelic variants in *SNORD118*, the
non-protein-coding gene for the box C/D snoRNA U8, cause LCC (PMID:27571260,
40 patients from 33 families). The 64-patient/56-family follow-up cohort
(PMID:33029936) found 52 of 56 families compound heterozygous, 49 of 56 carrying
a variant at one of seven nucleotides of the 5'–3' extension interaction, and no
genotype–phenotype correlation; the usual architecture is one severe and one
milder allele, the milder one typically affecting 3' end processing of
precursor-U8. A review states the rule explicitly: a complete loss-of-function
variant must be paired with a hypomorphic one (PMID:37761957). Variant effects on
duplex stability were modelled computationally (PMID:33879794).

**Molecular mechanism.** U8 is required for the cleavages that produce mature
5.8S and 28S rRNA of the large ribosomal subunit (PMID:35389826; PMID:20404093).
Patient fibroblasts show reduced U8 level (PMID:27571260) and defective rRNA
processing; mutant zebrafish show disturbed rRNA biogenesis, tp53 activation and
defective CNS development, and p53 inactivation partially rescues angiogenic
sprouting (PMID:32359472; PMID:35389826). U8 depletion triggers a p53-dependent
response through uL5/uL18 (PMID:27517747). Patient fibroblasts proliferate poorly
and senesce more than controls, without increased apoptosis, DNA-damage foci or
telomere disturbance (PMID:27571260).

**Vascular and tissue pathology.** The striking pathological feature is an
angiomatous-like small-vessel microangiopathy with gliosis and Rosenthal fibre
deposition (PMID:27571260). Autopsy shows a diffuse destructive vasculopathy with
secondary ischaemic lesions and mineralisation, myelin and axon loss, multifocal
cystic degeneration and astrogliosis (PMID:32988269); biopsy shows telangiectatic
vessels, fibrinoid necrosis and haemosiderin (PMID:42953105). Spatial proteomics
of four patient brains against four controls found VEGFR1/2 and downstream
PKC and Ras–MEK–ERK signalling consistently upregulated, with vascular remodelling
the primary site of proliferation and the leukoencephalopathy driven by ribosomal
dysfunction (PMID:42725622). Blood–brain barrier disruption with protein-rich
leakage is the mechanism proposed for progressive cyst enlargement
(PMID:42804799; PMID:31447356).

**Clinical picture.** Onset ranges from 3 weeks to 67 years, with eight of 64
patients presenting after 40 and ten dead at report (PMID:33029936); the earliest
genotyped onset is 10 days (PMID:34220662). In 67 paediatric-onset patients
seizures occurred in nearly half, developmental delay and motor disorders in
about a quarter each, and raised intracranial pressure in five (PMID:37761957).
An earlier series of 15 found motor abnormalities in 14 and cognitive
abnormalities in 13, with normal myelination in unaffected areas and no cerebral
atrophy in any patient (PMID:24407470). One 69-year-old had cysts of liver,
pancreas and kidneys, the only systemic case (PMID:32400930). LCC is routinely
misdiagnosed — as neurocysticercosis and as Fahr disease or multiple sclerosis in
two NIH Undiagnosed Diseases Program adults, in whom *SNORD118* was not covered by
exome sequencing, and cysts may be absent (PMID:41311457); other reports confirm
exome missing the gene (PMID:36660574).

**Treatment.** Management is symptomatic: surgical resection for the mass effect
of large cysts, antiepileptic and anti-spasticity drugs, physiotherapy and
psychotropics (PMID:41311457); there are no approved treatments (PMID:37761957).
A neurosurgical review of 37 operated patients found surgery the only option for
controlling mass effect, with almost half needing further approaches
(PMID:38968992); recurrence is around 50% (PMID:41623704), and stereotactic
aspiration with an Ommaya reservoir is used for deep lesions (PMID:32789548;
PMID:36237624). Bevacizumab has been given in a handful of cases: the first an
18-year-old with reduced cyst volume and white-matter lesion burden
(PMID:28424147), a 10-year-old who deteriorated after stopping and improved again
on a second cycle (PMID:37799282), and a 53-year-old whose MMSE rose from 7 to 17
over 12 months (PMID:36237624, registered as ICTRP:ChiCTR2000041205). A homozygous
n.8G>C patient did not respond (PMID:37799282). The counter-observation is
decisive for interpretation: one patient improved markedly while waiting for
bevacizumab, and the authors note the improvement would have been attributed to
the drug had it been started when requested (PMID:39173493). Axitinib gave a
sustained response over 35 months in one adult, chosen from the proteomic
VEGFR finding (PMID:42725622).

## Not found, or found and not used

- **No GeneReviews chapter.** `just check-genereviews` against the committed
  Bookshelf index (snapshot 2026-09-10; 958 GeneReviews chapters) reports
  `GeneReviews NO_CHAPTER=1` for this entry, and the PubMed
  `genereviews[book]` query returns nothing. The mandatory phenotype baseline is
  therefore Orphanet's HPO annotation table (ORPHA:542310) plus the published
  cohorts, and this is recorded in the entry's `notes`.
- **No mouse model.** `SNORD118 AND mouse model` returns three papers, none of
  which is a mammalian model of LCC; the U8 review states that no mouse model
  exists (PMID:35389826). The zebrafish *u8* mutant is the only animal model.
- **No disease-relevant dataset.** GEO `SNORD118 OR Labrune OR LCC` returns 15
  series, all about something else (an AML RNA–chromatin study that knocks down
  *SNORD118* in MV4-11 cells, craniosynostosis). No `datasets:` block was
  written rather than citing an unrelated accession.
- **No trial on ClinicalTrials.gov.** Only leukodystrophy registries and
  biorepositories (NCT03047369, NCT02699190, NCT01793168, NCT04880356) mention
  the phenotype. The one interventional registration is ChiCTR2000041205 on the
  WHO ICTRP, cached as `ICTRP_ChiCTR2000041205.md`, which is the registration
  behind PMID:36237624.
- **PMID:29984895** (blood–brain barrier permeability in Labrune syndrome) caches
  with `Content type: unavailable` and an empty body, so nothing in it can be
  quoted. The barrier claim is sourced from PMID:42804799 and PMID:31447356
  instead.
- **PMID:38989370** reports a *SNORD118*-negative Labrune phenotype and
  **PMID:25034270** a dominantly inherited LCC-like family without *CTC1*. Both
  are genetically unresolved entities, so neither is used as evidence about this
  disease; they are cited together on the `SNORD118-negative LCC-like phenotype`
  differential diagnosis, which was added in review round 1 after the reviewer
  pointed out that the entry cited neither.
- **Five references were cached and initially cited nowhere** (PMID 20404093,
  25034270, 33879794, 38989370, 41623704). All five are now cited, after review
  round 1: the Ddx51 study (20404093) and the PARIS2 structurome study
  (33879794) on the U8 and rRNA-maturation nodes, the surgical case and review
  (41623704) on the cyst-decompression treatment, and the two phenocopy reports
  on the new differential diagnosis above.
- **No ontology term** was found for cerebral microhaemorrhage (HPO), for
  maturation of 5.8S rRNA or box C/D snoRNA 3' end processing (GO), or for cyst
  aspiration or drainage as a clinical action (NCIT). Those claims are carried by
  broader terms with the specificity in `preferred_term`, as the ontology-term
  contract allows.
- **Orphadata pin drift.** The `ORPHA_542310.md` record was built from the
  current Orphadata release (2026-12-14) rather than the manifest pin
  (2026-06-23), and the rebuild warns accordingly. The manifest was deliberately
  not repinned from this curation PR.
