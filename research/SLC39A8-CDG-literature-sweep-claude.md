---
provider: claude
model: claude-opus-5-6
harness: dismech curation-thread literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2026-12-30T19:55:00Z'
template_variables:
  disease_name: SLC39A8-CDG
  mondo_id: MONDO:0014746
  category: Mendelian
verification:
  searches_run: 13
  primary_papers_found: 24
  new_references_added: 25
note: >
  Provenance record for the curation of MONDO:0014746 (claim dismech#23141). No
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

# SLC39A8-CDG (ZIP8 deficiency, CDG-IIn) — literature sweep

Searches were run against PubMed E-utilities (esearch/esummary) on 2026-12-30, plus
Orphanet (ORPHA:468699, via the committed structured source), the committed
Bookshelf index, GEO and ClinicalTrials.gov.

## Searches

| Query | Hits | Used for |
|---|---|---|
| `SLC39A8 congenital disorder of glycosylation` | 23 | the disease itself, glycosylation mechanism |
| `SLC39A8 deficiency manganese` | 33 | cohorts, case reports, transport biology |
| `ZIP8 manganese transporter deficiency human` | 12 | transporter function and localisation |
| `SLC39A8-CDG` | 7 | the entries indexed under the disease name |
| `SLC39A8 galactose therapy` | 4 | the two supplementation routes |
| `Slc39a8 knockout mouse manganese` | 12 | the animal models |
| `SLC39A8 cerebellar atrophy dwarfism` | 1 | the first clinical description |
| `SLC39A8 epilepsy intellectual disability` | 1 | the GeneReviews chapter |
| `SLC39A8 A391T` | 13 | the common variant: one row for the allele, none of the GWAS literature (see below) |
| `manganese transporter SLC39A14 SLC30A10 SLC39A8` | 19 | the three inherited manganese disorders together |
| `SLC39A8[book] genereviews` | 0 | see below; the chapter is found by name, not by this query |
| GEO `"SLC39A8 deficiency" OR "SLC39A8-CDG" OR "ZIP8 deficiency"` | 2 | both datasets curated |
| ClinicalTrials.gov `SLC39A8` | 4 | none specific to this disease |

## What the sweep established

**Gene and allelic architecture.** Biallelic variants in *SLC39A8* (hgnc:20862),
encoding the divalent metal-ion transporter ZIP8, cause the disease. Two papers
reported it simultaneously in 2015: a type II CDG with dysglycosylation and
undetectable blood manganese in one child plus a second CDG case
(PMID:26637979), and an autosomal-recessive intellectual disability with
cerebellar atrophy in six Hutterite individuals and an unrelated Egyptian sibpair
(PMID:26637978). The largest cohort to date curated 31 individuals and found two
recurrent/founder alleles — c.112G>C p.(Gly38Arg) in Hutterite and non-founder
individuals, c.610G>T p.(Gly204Cys) in individuals of South American ancestry —
and no genotype-phenotype correlation (PMID:43101988). Further variants are
reported with functional work: p.Cys113Ser in the Leigh-like sibpair
(PMID:27995398), p.Phe203Ser and p.Gly38Arg with N-glycome analysis
(PMID:32852845), p.Gly350Arg and p.Ser44Trp in two Italian siblings
(PMID:34246313), p.Phe206Ile in transmembrane domain 3 (PMID:42484988), and
p.Asn369Thr in a Leigh-like infant (PMID:43036732).

**Molecular mechanism.** ZIP8 imports manganese across the plasma membrane; in
the liver it sits on the hepatocyte canalicular membrane and reclaims manganese
from bile, which is how it sets whole-body manganese (PMID:28481222). Every
disease-associated mutant tested failed to reach the cell surface, was retained
in the endoplasmic reticulum, and lost manganese-uptake activity
(PMID:29453449); the p.Phe206Ile mutant retains about half of wild-type uptake
with reduced membrane localisation (PMID:42484988). Manganese deficiency then
disables manganese-dependent enzymes. Two are load-bearing for the phenotype:
Golgi beta-1,4-galactosyltransferase, whose failure gives the type II
glycosylation defect (PMID:26637979; PMID:28481222), and mitochondrial
superoxide dismutase MnSOD/SOD2, whose failure raises oxidative stress and is
the proposed route to the Leigh-like presentation (PMID:29453449;
PMID:27995398). Arginase activity falls in knockout liver and kidney
(PMID:28481222).

**Glycosylation phenotype.** The defect is hypogalactosylation of N-glycans.
Serum transferrin isoelectric focusing — the diagnostic gold standard — can be
normal in affected patients, while mass spectrometry of the N-glycome shows the
asialo-agalactosylated precursor A2G1S1 increased and bisected structures
decreased; heterozygous carriers show the same changes more mildly
(PMID:32852845). A second series found variable transferrin results and a
spontaneous improvement of the transferrin N-glycome during the disease course
(PMID:34246313).

**Brain manganese and the animal models.** Inducible global and liver-specific
knockouts have low manganese in blood and multiple organs and defective protein
N-glycosylation (PMID:28481222). Crossing an inducible global knockout onto an
*Slc39a14* knockout background showed brain manganese loading markedly
decreased despite systemic hypermanganesemia, and radiotracer work localised the
requirement to brain microvessels rather than choroid plexus, i.e. uptake across
the blood-brain barrier (PMID:37482277). A neuron-specific knockout has low
cerebellar manganese, morphological defects and abnormal Purkinje-cell dendritic
arborisation, reduced neurogenesis and increased apoptosis in the external
granular layer, motor dysfunction, and a blunted transcriptional response to
cAMP signalling (PMID:39435657).

**Clinical picture.** Orphanet gives profound intellectual disability, severe
hypotonia, profound global developmental delay, hypomanganesemia, abnormal zinc
homeostasis and a type II transferrin profile as very frequent, with seizures,
cerebellar and cerebral atrophy, strabismus, short stature, failure to thrive,
poor head control, inability to walk and visual fixation instability frequent
(ORPHA:468699, 41 annotated features). The GeneReviews chapter describes the
range as mild-to-profound developmental delay with dystonia, spasticity,
epilepsy, cortical blindness, strabismus and sensorineural hearing impairment,
and names decreased whole-blood manganese, elevated urinary xanthine and altered
glycosylation as the suggestive laboratory findings (PMID:37023243). The 31-case
cohort widened the spectrum from a profound Leigh-like presentation to isolated
ataxia (PMID:43101988). Blood manganese is low to undetectable and urine
manganese elevated, indicating renal wasting (PMID:26637978; PMID:34246313);
zinc is variably low in blood and raised in urine (PMID:26637978).

**Treatment.** Both routes correct glycosylation. Oral galactose normalises
transferrin glycosylation (PMID:26637979), and galactose with uridine improved
the transferrin isoform pattern within 14 days in the Leigh-like sibpair
(PMID:27995398). High-dose manganese sulfate at 15 and 20 mg/kg/day resolved
every measured enzyme dysfunction and gave considerable clinical improvement in
motor ability and hearing in two patients, with MRI monitoring for manganese
toxicity (PMID:28749473). In the cohort, 16 of 31 were treated with manganese,
most achieving biochemical normalisation and many clinical improvement, most
strikingly one treated presymptomatically (PMID:43101988). GeneReviews states
the order — titrate manganese first, then add galactose — and lists fever,
hepatotoxic drugs and drugs contraindicated in mitochondriopathies as agents to
avoid (PMID:37023243).

## Not found, or found and not used

- **A GeneReviews chapter exists and is the phenotype baseline.** PMID:37023243
  (NBK590152) is in the committed Bookshelf index. Note the query
  `SLC39A8[book] genereviews` returns 0 — `genereviews[book]` is the correct
  field syntax, and the chapter is also found by searching its name. The cached
  record is `abstract_only` with `full_text_declined: bookshelf_archive_not_configured`,
  so only the chapter's own summary paragraphs can be quoted; the phenotype rows
  therefore come from Orphanet's table and the cohorts, with the chapter cited
  for the clinical range, the diagnostic triad and the management order.
- **The common-variant literature for A391T (rs13107325) is deliberately not
  curated as this disease.** A391T is a GWAS risk allele for schizophrenia,
  Crohn's disease, scoliosis and decreased serum manganese (PMID:32753748;
  PMID:33139556; PMID:40963256). Those are risk-factor claims about a
  population, not statements about this recessive disorder, and the design
  decisions' granularity rules keep susceptibility alleles out of a Mendelian
  entry's causal rows, so none of those three papers is cited in the entry.
  **The allele itself does get a variant row**, which is a change from this
  record's first draft: PMID:34246313 reports a homozygous A391T patient whose
  clinical, neuroradiological and glycosylation picture the authors read as
  consistent with SLC39A8-CDG, which puts the allele in the disorder's allelic
  spectrum whatever its frequency. The row carries no `clinical_significance`,
  since no source classifies it, and its description states the 4% allele
  frequency, the carrier dysglycosylation, and the authors' own postulate that
  modifier genes decide whether a homozygote is affected.
- **No clinical trial names this disease.** ClinicalTrials.gov `SLC39A8`
  returns four studies: a von Willebrand genetic-background study, a ZIP8
  alcohol-behaviour study, an N-acetylglucosamine trial in Crohn's disease, and
  NCT04199000, a CDG natural-history study whose single registered condition is
  congenital disorders of glycosylation generally. None names SLC39A8-CDG, so no
  `clinical_trials` row was written; a row would assert that a trial targets
  this disorder.
- **Both GEO datasets are mouse.** GSE217704 is the RNA-seq behind
  PMID:39435657 and GSE111080 profiles the *Slc39a8*(neo/neo) hypomorph across
  seven tissues. Both are curated with mouse gene identifiers, as the
  model-organism gene rule requires. No human patient dataset is deposited.
- **No ontology term** was found for manganese-dependent galactosyltransferase
  activity as distinct from galactosyltransferase activity (GO), or for
  manganese supplementation as a clinical action (NCIT: the nearest is
  nutritional support). Those claims are carried by broader terms with the
  specificity in `preferred_term`, as the ontology-term contract allows.
- **Orphadata pin drift.** The `ORPHA_468699.md` record was built from the
  current Orphadata release (2026-12-14) rather than the manifest pin
  (2026-06-23), and the rebuild warns accordingly. The manifest was deliberately
  not repinned from this curation PR.
