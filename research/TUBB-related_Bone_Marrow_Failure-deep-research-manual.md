---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-27T18:00:00Z'
end_time: '2026-12-27T19:15:00Z'
duration_seconds: 4500.0
citation_count: 2
notes: >
  Compiled by direct PubMed literature search, with no automated deep-research
  provider. Seven E-utilities queries were run: a 60-day entry-date sweep of
  eleven rare-disease and general medical journals restricted to free full text,
  which returned the 2026 report; and six TUBB-specific queries pairing the gene
  symbol with Asp249Val or D249V, with macrothrombocytopenia, with bone marrow
  failure and thrombocytopenia, with ectodermal dysplasia, with osteopetrosis,
  and with immunodeficiency. All titles returned by the gene queries were read.
  Open-access full text was read end to end for both cited papers,
  PMID:43015893 and PMID:36207145. The knowledge base was searched for TUBB by
  filename, by gene symbol across every file, and in stubs; for entries
  mentioning both TUBB and thrombocytopenia; and for citations of both PMIDs.
  OLS searches of MONDO for TUBB with macrothrombocytopenia, with
  thrombocytopenia and for bone marrow failure with macrothrombocytopenia
  returned no class for this entity. GeneReviews was not searched beyond the
  repository's offline check, which reports no chapter. ClinicalTrials.gov,
  OpenAlex and Unpaywall could not be reached from this environment.
---

## Question

Provide a disease-level review of TUBB-related bone marrow failure suitable for
dismech curation: disease framing and lump/split, genetics, mechanism,
phenotypes with frequencies, diagnosis, epidemiology, treatment, natural history
and open questions.

## Output

# TUBB-related bone marrow failure

## 1. Disease framing, nomenclature and lump/split

Two patients, reported separately in 2023 (PMID:36207145) and 2026
(PMID:43015893), each carry a de novo heterozygous TUBB variant and each have
marrow failure with neurological findings. The 2026 authors group the two
alleles on the strength of their similar haematological phenotype and because
they re-tested the 2023 allele and found overlapping molecular behaviour, and
this entry follows that grouping.

The lump/split decision that matters is against `TUBB_TUBB5-related_Microcephaly`,
which is the same gene and already in the repository. That entry is bound to
MONDO:0014341 complex cortical dysplasia with other brain malformations 6, is
built around de novo missense alleles and embryonic neurogenesis and cortical
size, and carries no haematological phenotype: a grep of that file for
thrombocytopenia or platelet returns nothing. Three things argue for splitting
rather than adding these patients to it. One of the two alleles is a frameshift,
not a missense. The 2023 authors state that haematopoietic abnormalities were
not previously reported in the published TUBB patients, and confirmed normal
blood counts in a patient at their own institution carrying p.Arg309Gly. And
those authors propose that the position of the variant is what decides whether
there is a haematological phenotype.

A fourth argument was claimed in the first draft of this review and is wrong:
that neither patient here is reported with microcephaly. The 2023 patient's head
circumference was below the third percentile at eight years, alongside height
and weight, and his own authors call his neurological findings consistent with
TUBB-related cortical dysplasia, the disease the other entry is bound to. He
overlaps both. The 2026 patient has no reported head circumference measurement
either way, so his case is silent rather than negative. The split therefore
rests on the haematological phenotype alone, not on any neurological
difference. The repository's own pattern supports the split too: tubulinopathies
are curated by gene and phenotype, with separate entries for TUBB1-related
macrothrombocytopenia, TUBB2A/TUBB2B cortical malformation, TUBB3 tubulinopathy,
TUBB4A neurologic disorder and TUBB8 oocyte maturation defect.

There is no MONDO class. The nearest are MONDO:0800047 macrothrombocytopenia,
isolated, 1, autosomal dominant, and MONDO:1012895 thrombocytopenia,
TUBB1-related, dog, neither of which is this entity, so `disease_term` is
omitted.

## 2. Genetics

One de novo heterozygous allele per patient, neither in population databases,
both found by trio sequencing after a negative inherited-bone-marrow-failure
workup.

- c.628dup, p.Ile210AsnfsTer40 (NM_178014.4), exon 4 frameshift. Produces a
  249-residue protein: wild-type for the first 209 residues, then an aberrant
  40-residue tail, with a stop at 250. Loses the C-terminal domain and nearly
  all the intermediate domain. The 2026 patient.
- c.746_747delACinsTA, p.Asp249Val (NM_178014), missense at a highly conserved
  residue in the 243 to 249 region that makes intraprotofilament contacts. The
  2023 patient.

The allele-position hypothesis is the 2023 authors' and rests on three
observations: none of the TUBB variants published before theirs lay in the 243
to 249 region; their own p.Arg309Gly patient had normal blood counts; and the
equivalent residue change causes macrothrombocytopenia in TUBB1 in dogs, while
an engineered change at the same residue in a C. elegans beta-tubulin homologue
disrupts microtubule assembly. The 2026 frameshift complicates it, since that
allele is not in the region and does give marrow failure, though a truncation
removing most of the protein is a different kind of lesion from a missense in a
contact surface.

TUBB is hgnc:20778, already in `cache/hgnc/terms.csv`.

## 3. Mechanism

Both alleles end with a beta-tubulin that cannot function in a microtubule, by
partly different routes.

**Protein and transcript stability.** The truncated protein runs at about 35 kDa
and is drastically reduced. Cycloheximide chase shows faster degradation,
proteasome inhibition raises the mutant far more than wild type, and the mutant
remains unstable even after combined proteasome and translation block. The
transcript is weakly but significantly reduced, in transfected cells and in the
patient's own fibroblasts. The 2026 authors re-tested p.Asp249Val and found it
also reduces stability.

**Microtubule incorporation and localisation.** The mutant is not incorporated
into microtubules, with only a minor fraction dispersed in cytoplasm, and
accumulates prominently in the nucleus. With the frameshift, alpha-tubulin
localisation and organisation are undisturbed, and the authors report no
detectable dominant-negative effect.

Whether p.Asp249Val behaves differently is in dispute, and the first draft of
this review asserted the difference as settled. The 2023 authors report that
alpha-tubulin is drawn into the nucleus alongside the mutant. The 2026 authors
re-tested the same substitution and report that it does not affect alpha-tubulin
localisation and organisation, and that neither allele exerts a dominant-negative
effect on endogenous microtubule organisation. The 2026 paper does say its
nuclear staining agrees with the 2023 report, and what it leaves undiscussed is
the alpha-tubulin difference. The assays also differ in construct and cell line,
so the conflict may be technical. The entry records both results and treats the difference as
unresolved.

**Partner binding.** Co-immunoprecipitation shows the frameshift retains
alpha-tubulin binding only partially, so heterodimer formation is impaired,
and its binding to the kinesin KIF1A is markedly reduced though not completely
abolished, which the authors read as defective microtubule-mediated transport. No transport assay was run.

**The step to blood and brain is inferred.** The cell-biology experiments in
both reports were done in HEK-293, COS-1 or HEK293T cells transfected with tagged
constructs, with one exception: the 2026 report measured transcript levels in the
patient's own fibroblasts, confirming a reduction of the mutant transcript. That
is the only assay in either paper run on a patient's cells, it measured transcript
levels rather than microtubule structure, and a fibroblast is not a blood cell.
Neither report examined a patient's megakaryocytes, progenitors,
platelets or neural tissue. What connects the molecular work to the phenotype is
a hypothesis the 2026 authors state themselves, resting on an expression
argument: TUBB, unlike the platelet-restricted TUBB1, is expressed
across haematopoietic progenitors including megakaryocyte-erythroid progenitors,
and in the developing central nervous system and skin. The entry marks those
edges indirect and says so in the nodes' own descriptions.

## 4. Phenotypes and frequencies

Two patients, so no frequency band is set on any row and each description names
which patient the finding comes from. Shared: thrombocytopenia as the dominant
cytopenia, anaemia, a hypocellular marrow, and corpus callosum abnormality. The
reduced and dysmorphic megakaryocytes are reported in the 2026 patient only; the
2023 marrow is described as showing decreased trilineage haematopoiesis. The
first draft of this review listed them as shared, which was wrong. Patient-specific: pancytopenia, growth delay,
developmental delay and mild intellectual disability in the 2023 patient;
cerebellar vermis dysplasia, pendular nystagmus, strabismus, axial hypotonia and
a lymphatic malformation in the 2026 patient.

Three differences between the two patients are worth keeping in view rather than
smoothing over. Platelet volume is normal in the 2026 patient and variably large
with occasional macrothrombocytes in the 2023 patient, so the
macrothrombocytopenia in the 2023 title does not describe both. Developmental
outcome is normal in the 2026 patient, who reached his milestones in the normal
range, and delayed in the 2023 patient, who had no speech until age 6. And the
brain findings differ, cerebellar in one and callosal with dysmorphic lateral
ventricles in the other.

Three findings in the 2026 patient are recorded in the entry's notes rather than
as phenotype rows. A diffuse retinal hypopigmentation was seen once and serial
examination then found no further abnormality of either eye segment. Anti-platelet
glycoprotein antibodies against GPIIb/IIIa, GPIa/IIa and GPIb/IX turned positive
after initially negative results. The first draft said that report does not
interpret them, which was wrong: the authors read the intermittent positivity as
more consistent with an epiphenomenon than with a primary pathogenic driver, and
conclude the cytopenias primarily originate from an intrinsic marrow defect while
saying a concomitant immune contribution cannot be completely ruled out. A vitamin
B12 deficiency in the same patient was treated with monthly intramuscular
injections; the report gives it as a treated finding alongside the anaemia and
does not relate it to the tubulin defect.

A fourth finding, in the 2023 patient, is held in the notes for a different
reason: his report says he was born with multiple congenital anomalies and refers
to a figure for them without naming them in its text, so no term can be bound.

## 5. Diagnosis

Trio exome sequencing in both, and late in both. The 2023 patient carried a
clinical diagnosis of Fanconi anaemia from early childhood despite normal
chromosome breakage studies on lymphocytes and skin fibroblasts, and the TUBB
variant emerged only on reanalysis of an earlier exome. The 2026 patient had a
negative next-generation sequencing panel for inherited anaemia and bone marrow
failure, plus normal karyotype, FISH and chromosomal microarray on marrow, before
exome sequencing found the variant.

## 6. Epidemiology

Two patients in the literature. The 2023 report counts sixteen TUBB patients
published before it, none with a described haematological phenotype. Prevalence
is not documented.

## 7. Treatment

Supportive only, and poorly effective in both. Platelet and red cell transfusion
in both; in the 2023 patient hepatitis C was presumed to come from earlier
platelet transfusions. The 2026 patient had intravenous immunoglobulin, steroids
and eltrombopag, all unsuccessful. The 2023 patient had horse anti-thymocyte
globulin with cyclosporine for an immune-mediated component with only a transient
partial response, then eltrombopag, and at age 43 was on low-dose romiplostim
with epoetin alfa and testosterone. He was deemed a poor transplant candidate
for comorbidity and donor reasons. Nothing addresses the tubulin defect.

## 8. Natural history

Early onset in both: four months in the 2026 patient, early childhood in the
2023 patient. The 2023 patient's course included a long remission from ages 17
to 27, then deterioration after interferon alfa-2b and ribavirin for hepatitis
C, with transfusion-requiring pancytopenia persisting after the drugs were
stopped, and an acquired 6p loss-of-heterozygosity clone of 20 to 25 per cent.
The 2026 patient's platelets fell to 9,000/mm3 after influenza A at age 4.

## 9. Open questions

- Whether variant position decides the haematological phenotype. What would
  settle it is blood counts in the previously published TUBB patients, which
  have largely not been reported.
- Whether the microtubule defect holds in a haematopoietic or neural cell. It
  has not been shown in either.
- Why interferon precipitated aplasia in the 2023 patient. The authors propose
  that interferon raises tubulin transcription and so the dose of dysfunctional
  protein, which would matter clinically for any tubulinopathy and rests on one
  patient and one exposure.
- Whether the single neurodevelopment node in this entry is right, given that
  the two patients' brain findings differ and one had normal milestones.
- What the positive anti-platelet glycoprotein antibodies in the 2026 patient
  mean, given the immune-mediated component in the other patient.

## Reference Validation

Both cited PMIDs were retrieved through PubMed E-utilities in this session and
read as open full text.

- PMID:43015893, Orphanet J Rare Dis 2026, full text in PMC, read end to end.
- PMID:36207145, Br J Haematol 2023, full text in PMC, read end to end.

## Term Validation

Every HP, GO and NCIT identifier used in the entry was taken from
`cache/hp/terms.csv`, `cache/go/terms.csv` or `cache/ncit/terms.csv` with the
label compared, and hgnc:20778 TUBB was already cached. HP:0012143 abnormal
megakaryocyte morphology and HP:0100764 lymphangioma were confirmed against EBI
OLS4. A first draft used NCIT:C15280 for transfusion, taken from memory and not
in the term cache; it was replaced with the cached NCIT:C15192 blood transfusion
so that term validation does not need the ontology service, which this
environment blocks. No MONDO class was used.
