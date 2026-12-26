---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-22T16:40:41Z'
end_time: '2026-12-22T16:53:53Z'
duration_seconds: 793.0
citation_count: 17
notes: >
  No automated deep-research provider was available in this environment, so this
  review was compiled by direct PubMed literature search. E-utilities queries
  combined IGFBP7 with macroaneurysm, retinal artery and pulmonary stenosis
  terms (8 records), the disease names FRAM and RAMSVPS (12 records), and
  macroaneurysm with familial, child, beading or supravalvular terms (32
  records). Further queries covered IGFBP7 or angiomodulin with knockout,
  vascular, retinal, smooth muscle, aneurysm and VEGF terms. All records that
  concern this disease were read. The gene discovery paper (PMID:21835307) and
  five case reports (PMID:30094394, PMID:33814820, PMID:35464689,
  PMID:35514799, PMID:35299703) were read in open-access full text. The
  zebrafish paper (PMID:19542015), the mouse knockout paper (PMID:28619711) and
  the reply on BRAF (PMID:20510919) were read in part. The largest series
  (PMID:31730227), the first description (PMID:12441727), the Emirati series
  (PMID:34519236) and the remaining papers were read as abstracts only.
  GeneReviews has no chapter for this disease or gene. ClinicalTrials.gov
  could not be reached from this environment. Embase and conference abstracts
  were not searched.
---

## Question

Provide a disease-level review of retinal arterial macroaneurysm with
supravalvular pulmonic stenosis (RAMSVPS; familial retinal arterial
macroaneurysm, FRAM; MONDO:0013640; OMIM 614224; Orphanet 284247) suitable for
dismech curation: disease framing and naming, genetics, mechanism, phenotypes
with frequencies, diagnosis, epidemiology, treatment, natural history and open
questions.

## Output

# Retinal arterial macroaneurysm with supravalvular pulmonic stenosis

## 1. Disease framing, nomenclature and lump/split

The disease was described in 2002 in seven children from three Saudi families
and named familial retinal arterial macroaneurysms [PMID:12441727]. The 2011
gene paper added supravalvular pulmonic stenosis and recessive inheritance
[PMID:21835307], and the later series uses the name RAMSVPS [PMID:31730227].
Both names are still in use. All tested patients carry the same homozygous
variant, so there is no basis for subtypes. It is one disease with an eye, a
heart and a wider arterial component.

A 2013 review lists it among eye diseases reported so far only from the Arabian
Peninsula [PMID:23846189].

## 2. Genetics

- **Gene.** IGFBP7 (hgnc:5476), chromosome 4.
- **Variant.** Homozygous c.830-1G>A, at the splice acceptor site before exon 5.
  Linkage gave a LOD score of 11.4 for the first five families combined, and the
  variant segregated in all eight families [PMID:21835307].
- **Founder effect.** Carriers of the variant share a 351 kb haplotype
  [PMID:21835307]. The same variant was found in an Emirati family
  [PMID:34519236].
- **Carriers.** One of 300 Saudi controls was heterozygous [PMID:21835307].
- No other pathogenic IGFBP7 variant was found in this search.
- No ClinGen record for IGFBP7 is cached.

## 3. Mechanism

1. The variant abolishes normal splicing. Transcription runs into intron 4 and
   is predicted to replace the last five amino acids with two others
   [PMID:21835307].
2. The protein is present in patient lymphoblasts, slightly above control
   levels. The authors infer loss of function; they do not measure it
   [PMID:21835307].
3. BRAF and phosphorylated ERK are raised in lymphoblasts from three patients in
   one family [PMID:21835307]. In melanoma cells with activated BRAF, adding
   IGFBP7 lowers active ERK [PMID:18267069]. Independently, hepatocytes,
   macrophages and embryonic fibroblasts from mice without Igfbp7 have raised
   ERK activity with no introduced BRAF mutation. Those authors attribute it to
   IGF-1 signalling, which is a possible alternative route [PMID:28619711].
   Another group disputed that BRAF induces IGFBP7 and that BRAF-driven
   senescence needs it [PMID:20478260], and the first group repeated those
   findings [PMID:20510919]. That dispute runs in the reverse direction and does
   not test whether IGFBP7 restrains ERK.
4. In adult mouse retina, Igfbp7 surrounds the larger, muscle-covered vessels.
   This led to the proposal that a weak arterial wall causes the aneurysms
   [PMID:21835307]. No histology of affected arteries has been published.
5. Zebrafish with reduced angiomodulin (IGFBP7) have disordered vessel sprouting
   and remodelling [PMID:19542015]. The gene paper links this to the outflow
   narrowing.

No source connects raised ERK signalling to a weak arterial wall.

**Models do not reproduce the disease.** Mice without Igfbp7 are viable and
fertile, with normal organ histology at eight weeks, and three of ten had
tumours by 24 months [PMID:28619711]. Loss of Igfbp7 in endothelial cells alone
improved heart function under pressure overload [PMID:38991046].

## 4. Phenotypes and frequencies

| Finding | Frequency | Source |
|---|---|---|
| Retinal arterial beading and macroaneurysms | all of 30 | PMID:31730227 |
| Recurrent bleeding | 55% | PMID:31730227 |
| Recurrent leakage | 59% | PMID:31730227 |
| Hyaloid artery remnant | 90% | quoted in PMID:35464689 |
| Arterial narrowing or sheathing | 42% | quoted in PMID:35464689 |
| Coats-like capillary changes | 42% | quoted in PMID:35464689 |
| Any heart involvement | 18 of 23 examined | PMID:31730227 |
| Pulmonary stenosis, valvular or supravalvular | 65% of those examined | quoted in PMID:35464689 |
| Supravalvular aortic stenosis | 22% | quoted in PMID:35464689 |
| Liver involvement, usually cirrhosis | 8 patients | PMID:31730227 |
| Stroke | 2 patients | PMID:31730227 |

The later paper quotes 35% for bleeding or leakage with scarring, which does not
match the 55% in the abstract of the series. It also gives cerebral vascular
involvement in three patients, where the abstract gives one, plus stroke in two.

Findings from single patients or families include coronary aneurysm
[PMID:35464689; PMID:35514799; PMID:35299703], narrowing of the subclavian and
renal arteries [PMID:35464689], tricuspid stenosis [PMID:34519236], peripheral
retinal ischaemia [PMID:33814820] and exudative retinal detachment
[PMID:30094394].

## 5. Diagnosis

Beading and macroaneurysms along the main retinal arteries in a young person
suggest the diagnosis [PMID:34519236]. Beading can be subtle [PMID:30094394].
IGFBP7 testing confirms it. Echocardiography, abdominal ultrasound and imaging
of the head and neck are advised [PMID:33814820], and a wider cardiovascular
assessment has been advised since [PMID:35464689].

Coats disease and trauma are the usual early misdiagnoses [PMID:34519236].
Takayasu arteritis was presumed in one adult [PMID:35464689].
Facioscapulohumeral muscular dystrophy was excluded in a boy with Coats-like
changes [PMID:30094394]. Idiopathic retinal vasculitis, aneurysms and
neuroretinitis (IRVAN) can look similar, but comes with inflammation inside the
eye [PMID:35464689].

## 6. Epidemiology

No prevalence estimate exists. The 2002, 2011 and 2020 series overlap: the last
includes 22 published and 8 new patients [PMID:31730227]. Five Emirati patients
followed [PMID:34519236].

## 7. Treatment

- Laser for leaking aneurysms, often repeated [PMID:12441727; PMID:35464689].
- Vitrectomy for blood that does not clear or lies under the macula
  [PMID:33814820].
- One adult with macular edema responded to a dexamethasone implant after a poor
  response to ranibizumab and a partial response to aflibercept
  [PMID:32429784].
- Triamcinolone had little effect in two brothers [PMID:30094394].
- External drainage of subretinal fluid with cryotherapy and laser reattached the
  retina in one boy with exudative detachment [PMID:30094394].
- Twelve of 18 patients with heart involvement needed surgical correction
  [PMID:31730227].
- Coronary surgery was used in all three reported adults with coronary disease.
  One went on to a heart transplant [PMID:35514799].

## 8. Natural history

First symptoms were reported from 3 months to 19 years [PMID:12441727] and first
presentation from 1 to 34 years [PMID:31730227]. Quiet periods alternate with
new activity [PMID:30094394]. Four of 30 patients died during the largest study,
from pulmonary stenosis, cerebral haemorrhage and cardiac complications
[PMID:31730227].

## 9. Open questions

- How a small change at the end of IGFBP7 damages arteries.
- Whether raised ERK signalling is present in arteries and heart.
- Whether the liver disease is vascular, congestive or separate.
- How common coronary and other large-artery disease is.
- Whether other IGFBP7 variants cause the same disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 17 |
| On topic | 13 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:20478260` (1 mention) - IGFBP7 is not required for B-RAF-induced melanocyte senescence.
  - shared terms: igfbp7

Weighed against this report's own most characteristic terms: `patient`, `disease`, `heart`, `igfbp7`, `variant`, `arterial`, `retinal`, `stenosis`, `arterie`, `aneurysm`, `macroaneurysm`, `adult`, `coronary`, `familie`, `supravalvular`, `change`, `gene`, `serie`, `erk`, `involvement`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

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
