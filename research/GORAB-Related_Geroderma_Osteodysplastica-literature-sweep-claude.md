---
provider: claude
model: claude-opus-5
harness: dismech curation-thread literature sweep (targeted PubMed E-utilities searches)
cached: false
generated: '2027-01-01T05:00:00Z'
template_variables:
  disease_name: GORAB-Related Geroderma Osteodysplastica
  mondo_id: MONDO:0009271
  category: Mendelian
verification:
  searches_run: 4
  primary_papers_found: 16
  new_references_added: 17
note: >
  Provenance record for the curation of MONDO:0009271 (claim issue 22832). The
  deep-research providers cannot be run from this curation environment (the
  claude_code provider is not signed in and no other provider credentials are
  available), so this is a targeted PubMed sweep; the user chose this route on
  2026-12-30. Every identifier below was read from PubMed, HGNC or OLS in the
  step it was written. The authoritative, snippet-validated evidence is in
  kb/disorders/GORAB-Related_Geroderma_Osteodysplastica.yaml. Do not import claims from
  this file without re-verifying the snippet against the cached source.
---

# GORAB-related geroderma osteodysplastica: literature sweep

**MONDO:** MONDO:0009271 | **OMIM:** 231070 | **ORPHA:** 2078 | **Gene:** GORAB (hgnc:25676)

## The entry's name

The entry is named **GORAB-Related Geroderma Osteodysplastica**, which is not
the stub's label and not MONDO's label either.

Read from OLS on 2027-01-01, MONDO:0009271's label is *geroderma
osteodysplasticum*, and `GORAB-related geroderma osteodysplastica` is one of
its `hasExactSynonym` values, attributed to ClinGen
(`clinicalgenome.org/affiliation/40135`). The entry-naming rule asks for
`<GENE>-Related <Phenotype>` for a single-gene Mendelian entry whenever that
name is established, and names a MONDO EXACT synonym and a
ClinGen-attributed MONDO synonym as two separate ways of establishing it; this
name is both. GORAB is the only known cause of the disease (PMID:19681135
calls GORAB deficiency "the only known cause of GO"), so the dyadic name is as
specific as the entry.

The other spellings go into `synonyms`: *geroderma osteodysplasticum* (the
MONDO label), *geroderma osteodysplastica* (Orphanet's title for ORPHA:2078
and the stub's label), *gerodermia osteodysplastica* (the commonest spelling
in the literature, and the one PMID:18997784 uses), *Walt Disney dwarfism*
(a MONDO synonym, also used in PMID:41869872) and the abbreviation *GO*. The
literature uses the first three interchangeably, sometimes within one paper.

## Searches

Run against PubMed E-utilities (`esearch`, relevance sort) on 2027-01-01. The
count is the number of hits that day.

| Query | Hits | Used for |
|---|---|---|
| geroderma osteodysplastica | 40 | The clinical corpus: the 2026 narrative review (PMID:41457302), the Saudi adult pair (PMID:42490798), the Japanese proband (PMID:28807865), the Iranian cutis-laxa discrimination series (PMID:28294978) |
| gerodermia osteodysplastica | 26 | The same disease under the other spelling; no paper unique to it |
| GORAB | 143 | The mechanism corpus: COPI scaffolding (PMID:30631079), the mouse conditional series (PMID:29561836), the TGF-beta/Nox4/senescence rescue (PMID:39234801), bone biomechanics (PMID:29108851), the dermal knockout (PMID:41869872), the goat allele (PMID:43252656) |
| SCYL1BP1 | 14 | The gene's former symbol: the discovery paper (PMID:18997784) and the Saudi missense families (PMID:19681135) |

Four queries were enough because the disease has one gene and a small
literature; the gene query returns the whole mechanistic corpus, and the two
disease spellings return the same clinical papers.

**No GeneReviews chapter exists.** Checked against the committed Bookshelf
index (`cache/bookshelf/genereviews.csv`), which carries chapters for five
other cutis laxa genes (ATP6V0A2, FBLN5, EFEMP2, LTBP4, ELN) and none for
GORAB or for this disease. StatPearls has a general *Cutis Laxa* article
(PMID:30422539), which is not a baseline.

## What the gene is

HGNC, read 2027-01-01: **hgnc:25676**, symbol **GORAB**, name *golgin, RAB6
interacting*, previous symbol **SCYL1BP1**, aliases FLJ11752, NTKL-BP1 and GO,
UniProt Q5T7V8, location 1q24.2. Papers before about 2010 call the gene
SCYL1BP1; it is the same gene.

## The causal chain the literature supports

1. **Biallelic loss of function in GORAB.** PMID:18997784 studied thirteen
   families. Linkage in four unrelated Mennonite pedigrees from Germany,
   Mexico and Canada (twelve affected) gave a founder haplotype at 1q24 and a
   homozygous nonsense allele, p.Glu123X, in every affected member of all
   four. Nine further patients carried eight other alleles, which the paper
   itemises as "five nonsense mutations, two frameshift mutations, one splice
   site mutation, and one mutation of the deduced methionine start codon" —
   that list is nine items beside a count of eight, so cite the list or the
   count, not both as one number. In every patient fibroblast available the
   protein was completely absent while mRNA quantities were unchanged,
   including the start-codon case, which is loss of function through protein
   loss rather than transcript loss.
2. **The protein is a trans-Golgi peripheral membrane protein.** PMID:18997784
   localised it to the Golgi and found, by yeast two-hybrid against a library
   of Rab, ARF and Arl small G-proteins, a specific interaction with Rab6 that
   pull-down confirmed and that depends on Rab6's activation state — which is
   what makes it a golgin. PMID:26000619 showed
   it colocalises best with trans-Golgi markers, binds ARF5-GTP as well, and
   that both GTPases bind the same internal IGRAB domain. Two patient missense
   alleles fall in that domain: p.Ala220Pro loses the Golgi entirely and binds
   neither GTPase, p.Ser175Phe moves to vesicular structures and loses ARF5
   selectively.
3. **It scaffolds COPI at the trans-Golgi.** PMID:30631079 identified GORAB as
   a COPI component: it forms stable trans-Golgi domains that recruit COPI
   through the COPI-binding protein Scyl1, pathogenic alleles perturb either
   the Scyl1 interaction or domain assembly, and its loss impairs COPI-mediated
   retrieval of trans-Golgi enzymes.
4. **Enzyme retrieval failure becomes a glycosylation defect.** PMID:30631079
   reports a deficit in glycosylation of secretory cargo in cells and in skin
   tissue. PMID:29561836 measured it: reduced dermatan sulfate in skin and
   cartilage of Gorab null mice, strongly reduced total glycosaminoglycan and
   dermatan sulfate fraction in Gorab-Prx1 bone, reduced glycanation of
   biglycan and decorin, and decorin accumulating in the Golgi of
   GORAB-deficient fibroblasts.

   **Is it a CDG?** Both mechanism papers say yes, in their own words.
   PMID:29561836 notes that the GAG-attachment disorders are "readily
   classified as CDGs since they affect enzymes involved in GAG synthesis"
   while GO is not, and concludes that its data "suggest that GO might be
   regarded as a CDG". PMID:30631079 goes further and proposes GO be included
   among the type II CDGs, the glycan-processing group that also holds the COG
   complex disorders, and it measures an N-glycan defect to say so:
   N-glycomics of fibroblasts from GO donors shows a reduction in complex
   terminally sialylated glycans, corroborated by SNA lectin staining and by
   metabolic labelling with a sialic acid precursor, and the same analysis of
   skin from the *Gorab* knockout mouse shows "a striking reduction in complex
   N-glycans". PMID:29561836 measures the proteoglycan arm instead, and
   PMID:30631079 expects the O-linked arm to be affected as well.
   **A normal patient serum result is also in print**: PMID:18997784 reports,
   in one clause crediting an earlier study, that serum transferrin
   glycosylation was analysed in GO patients with no abnormality detected. It
   names no assay, no cohort size and no data, and PMID:28294978 says from the
   other side that biochemical analysis cannot be used to identify GO cases.
   So the two patient-level readouts disagree by specimen: a normal serum
   screen against abnormal patient fibroblasts. That mismatch, not an absence
   of measurement, is what the proposed classification turns on, and it is
   what the entry's knowledge gap should record. (Corrected at review rounds 8
   and 9: the first version of this report said no cached source reported a
   patient transferrin result, and the round-8 version still said neither
   paper claims an N-glycosylation defect. Both are refuted by the cached text
   of papers this entry cites throughout -- the transferrin clause at line 82
   of PMID:18997784, and the N-glycomics results section at line 94 of
   PMID:30631079.)
5. **Undermodified proteoglycans disorganise the collagen matrix.**
   PMID:29561836 found disorganised collagen fibrils in null mouse skin, in
   Gorab-Prx1 bone, and in a bone biopsy from a patient.
6. **The disorganised matrix over-activates TGF-beta, and that is extrinsic.**
   PMID:29561836 found elevated TGF-beta activation in Gorab-Prx1 bone with
   enhanced downstream signalling, reproduced in patient-derived fibroblasts.
   PMID:39234801 then showed with an inducible knockout that the TGF-beta
   dysregulation is **not cell-intrinsic** to GORAB loss but a consequence of
   the disorganised matrix — a distinction worth curating, because it places
   the step outside the cell.
7. **TGF-beta drives Nox4, superoxide, DNA damage and senescence.**
   PMID:39234801: elevated Nox4 in mutant mice and in patient fibroblasts,
   mitochondrial superoxide overproduction, oxidative stress detectable in
   wild-type bystander cells as well as null cells, accumulating DNA damage and
   raised senescence markers. The same axis follows TALEN knockout of gorab in
   zebrafish, so it is conserved.
8. **Osteoblast lineage failure, not osteoclast excess.** PMID:29561836
   inactivated Gorab in mesenchymal progenitors (Prx1-cre), pre-osteoblasts
   (Runx2-cre) and late osteoblasts/osteocytes (Dmp1-cre): all three reduced
   trabecular density, but only the first two gave thin porous cortical bone
   and spontaneous fractures, which places the primary defect in early
   osteoblast differentiation.
9. **Bone that is both undermineralised and mechanically weak.**
   PMID:29108851 measured Gorab-Prx1 tibiae: decreased cortical area, thickness
   and moments of inertia, a 34% fall in mineral-to-matrix ratio with a 27%
   rise in acid phosphate suggesting delayed mineralisation, roughly twice the
   tissue-level strain under the same load, and 46% less whole-bone strength,
   55% less stiffness and 61% less work-to-fracture.

## Counted frequencies beat annotation bands

PMID:28294978's Table 2 counts the published cases of this disorder feature by
feature, against the two cutis laxa syndromes it is compared with: aged
appearance 49/53 (92%), osteopenia 50/52 (96%), fractures 39/53 (74%), joint
hyperextensibility 45/46 (98%), congenital hip dislocation 36/53 (68%),
wrinkled skin 53/53 (100%), hernia 1/43 (2%). Orphanet scores a prematurely
aged appearance as occasional (29-5%), which this count contradicts outright,
and scores hernia as occasional where the count is 2%. Where a counted
frequency exists it should be preferred to the annotation band, and the band
should be kept beside it as the figure it contradicts.

Two rows of that table are worth knowing before curating the phenotype
section. Wormian bones are counted in 15 of 36 published patients (42%), a
figure nothing in Orphanet's annotation carries, and the same review counts
them in 20 of 32 cutis laxa type 2B patients and calls them highly specific
for that disorder, so they are common here and do not discriminate. Stature
runs the other way: Orphanet scores severe short stature very frequent, while
this review counts postnatal growth delay in 8 of 52 (15%), says stature is
affected less often here than in the two cutis laxa syndromes, and saw short
stature in 3 of its own 4 patients; the 2026 report of two Saudi adults
(PMID:42490798) adds tall stature instead of short stature to the atypical
presentations that delay diagnosis. Growth delay and severe short stature are different
HPO concepts, so the count qualifies the band rather than replacing it.

The same table is not internally consistent for every feature. Its flat-feet
row scores 1 of the authors' own 4 patients with this disorder and nothing in
the published cases, while the paper's text says every patient it saw, across
all three cutis laxa syndromes, had flat feet, and that the frequency has
never been reported. Where a paper's table and its prose disagree, both go in
the entry, labelled as what they are.

## Rescue, and what it is evidence for

PMID:39234801 is the one study that intervenes. In Gorab-Prx1 mice the
TGF-beta neutralising antibody 1D11 rescued trabecular bone loss; the
antioxidant N-acetylcysteine ameliorated the osteoporosis; and germline
inactivation of Cdkn2a rescued it as well, normalising colony formation and
the bone-marrow stromal subpopulations. None of this has been tried in a
patient. It is `MODEL_ORGANISM` evidence for the mechanism and a hypothesis
about treatment, and must not be curated as a human treatment.

**The rescue is of one bone compartment only, and that is the single most
important qualification in this corpus.** Cortical thickness and cortical
osteocyte numbers did not respond to any of the three interventions. The
authors say so explicitly — the cortical phenotype "is not caused by TGF-beta
overactivation at the investigated age of 8-12 weeks" — while adding that an
earlier developmental role is not excluded, since phospho-Smad2 is raised in
that compartment at four weeks. They read the cortical phenotype instead as a
consequence of the disorganised matrix itself. A chain drawn from TGF-beta
through Nox4 and senescence to "bone fragility" as one thing would therefore
assert something this paper disproves: trabecular loss and cortical thinning
have to be separate nodes, with the senescence arm reaching only the first.

**The human side of the axis is better attested than a first reading
suggests.** Patients' own fibroblasts carry every step: raised p-SMAD2 and
TGF-beta responsive genes (PMID:29561836), raised Nox4 and mitochondrial
superoxide reversible with a receptor inhibitor, more 53BP1 foci, raised
senescence-associated beta-galactosidase and reduced BrdU labelling
(PMID:39234801). PMID:29561836 also reports a bone biopsy from a nine-year-old
patient, with reduced trabecular bone volume, accumulated osteoid, raised
osteoblast and osteocyte numbers and disorganised collagen. What is untested
in patients is narrower than "no human data": it is the bone marrow stromal
compartment, which has never been sampled, and the interventions.

**What patients actually get** is supportive and skeletal. The 2026 narrative
review (PMID:41457302) describes management as largely supportive and
interdisciplinary — orthopaedic, dental and physiotherapeutic — with
bisphosphonates and vitamin D to preserve bone density and reduce fracture
risk. Patient-level support for that: PMID:28807865, a Japanese boy on oral
bisphosphonate and vitamin D from age 11, whose bone mineral density and
fracture rate both improved; PMID:39619733, a neonate started on
bisphosphonates with a reduction in fractures; and PMID:42490798, two Saudi
adults, one on romosozumab and one on zoledronic acid with calcium and
vitamin D. These are single cases and a pair, not trials.

## Animal and non-human models

| Model | Paper | What it is for |
|---|---|---|
| Gorab-Null mouse | PMID:29561836 | Neonatally lethal, which is why the conditional lines exist; gives the skin dermatan sulfate and collagen data |
| Gorab-Prx1 (mesenchymal progenitor) | PMID:29561836, PMID:29108851, PMID:39234801 | The bone model: fractures, matrix, biomechanics, and every rescue arm |
| Gorab-Runx2, Gorab-Dmp1 | PMID:29561836 | Stage mapping of the osteoblast defect |
| Gorab x Col1a2-creERT (dermal) | PMID:41869872 | Skin ageing: P53, P21, P16 up and ECM components down, through RCHY1-dependent P53 ubiquitination and HDAC2 |
| gorab TALEN zebrafish | PMID:39234801 | Conservation of the TGF-beta-Nox4 axis |
| GORAB 7 bp deletion, Australian Miniature goats | PMID:43252656 | A naturally occurring recessive null in a second species; the goat phenotype is lethal, closer to the mouse null than to the human disease |

The Drosophila Gorab literature (centriole duplication, ciliogenesis, and a
2027 paper on the male accessory gland) is about other functions of the protein
and is not evidence about this disease.

## Differential diagnosis

PMID:28294978 compared ARCL2A (ATP6V0A2), ARCL2B (PYCR1) and GO in its own
patients and across the reported literature, and gives the discriminative
features: "Facial features specific to GO are maxillary hypoplasia and oblique
furrowing from the outer canthus to the lateral border of the supraorbital
ridge"; osteopenia severe enough to cause pathological fractures is "more
characteristic of GO" than of ARCL2B; and on cognition, "Almost all of the
patients with GO that have been reported in the literature have normal
cognition (94%)", with its literature tally giving intellectual disability in
3 of 53 reported GO patients against 78% in ARCL2A and 93% in ARCL2B. Both
comparators already have dismech entries.
PMID:21204221 argues the reverse direction — four affected members of one
family with a homozygous PYCR1 mutation whose prognathism, elongated lax face,
osteopenia and wrinkling confined to the dorsum of hands and feet read as
geroderma osteodysplasticum rather than ARCL2B — and offers the cleanest
single discriminator in the corpus: "While the patients with GORAB mutations
have severe osteopenia, the patients with PYCR1 mutations have severe mental
retardation." That is a nosological dispute to record rather than resolve. PMID:29424602 makes the
practical point that the histology of the overlapping conditions is shared and
that panel-based exome sequencing is what separates them.

Note on cognition: PMID:28294978 puts intellectual disability at 3 of 53
reported GO patients (6%), PMID:28807865's Japanese proband "did not show
retarded gross motor and cognitive development", and PMID:21204221 uses the
contrast with PYCR1 as a discriminator. Orphanet's record, by contrast, lists
developmental delay and mild intellectual deficit in its definition and scores
them in its annotation table. These are compatible — a 6% rate is neither
normal cognition in every patient nor a defining feature — but the entry
should carry the figure rather than the adjective, and attribute each reading
to its source.

## Sources cached for this sweep

PMID:18997784, PMID:19681135, PMID:26000619, PMID:28294978, PMID:28807865,
PMID:29108851, PMID:29424602, PMID:29561836, PMID:30631079, PMID:39234801,
PMID:21204221, PMID:39619733, PMID:41457302, PMID:41869872, PMID:42490798,
PMID:43252656 and ORPHA:2078. PMID:30422539 is cited above only from the
committed StatPearls index (`cache/bookshelf/statpearls.csv`, row
`30422539,NBK532944`), not from its text.

**Caveat on the Orphanet record.** `just fetch-reference ORPHA:2078` rebuilt it
from Orphadata files that differ from the pin in `data/orphadata/MANIFEST.yaml`
(release 2026-12-14 against the pinned 2026-06-23), and the rebuild said so.
The record is stamped with the release it was built from, as the tooling
intends, but it is a newer release than the other committed `ORPHA_*.md` files.
Re-pinning is a maintainer action with its own whole-corpus diff and is not
done here.
