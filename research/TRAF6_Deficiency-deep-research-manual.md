---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-27T18:25:00Z'
end_time: '2026-12-27T19:15:00Z'
duration_seconds: 3000.0
citation_count: 4
notes: >
  No automated deep-research provider was used for this review, as the project
  has moved to manual literature review through PubMed E-utilities. Five
  E-utilities queries were run: a 60-day entry-date sweep of eleven rare-disease
  and general medical journals restricted to free full text (287 records, 200
  retrieved, 84 not already in the project ledger, 47 with PMC full text), and
  four TRAF6-specific queries pairing the gene symbol with ectodermal dysplasia
  (16 records), osteopetrosis (15), deficiency in humans (81) and
  immunodeficiency or inborn error of immunity (21). All titles returned by the
  four gene queries were read. Open-access full text was read end to end for
  PMID:43104082, the founding description. PMID:22924441 and PMID:27305980 were
  read as abstracts; neither has open full text. An author correction to the
  founding paper, PMID:43212350, was published in Nature Genetics on 18 December
  2026; it has no PubMed abstract and no PMC record, and its content could not
  be retrieved from this environment, so this review and the entry reflect the
  original article only. The knowledge base was searched for TRAF6 and for every
  TRAF gene; no disorder entry for a TRAF6-related disease exists. OLS searches
  of MONDO for TRAF6 returned no class. GeneReviews was not searched beyond the
  repository's offline check. ClinicalTrials.gov, OpenAlex and Unpaywall could
  not be reached from this environment.
---

## Question

Provide a disease-level review of autosomal recessive TRAF6 deficiency suitable
for dismech curation: disease framing and lump/split, genetics, mechanism,
phenotypes with frequencies, diagnosis, epidemiology, treatment, natural history
and open questions.

## Output

# TRAF6 deficiency

## 1. Disease framing, nomenclature and lump/split

Autosomal recessive TRAF6 deficiency is an inborn error of immunity described in
2026 in patients from three kindreds of different ancestries (Nehiyawak, Plains
Cree; Omani; Turkish). The founding paper reports osteopetrosis, dermatological
abnormalities including ectodermal dysplasia, broad susceptibility to bacterial
and viral infection, and CD4+ T cell lymphoproliferation in all probands.

There is no MONDO class for the disease. OLS searches of MONDO for TRAF6
returned nothing, and the nearest classes are for the NEMO and IKBKG disorders
that share its clinical shape: MONDO:0010295, anhidrotic ectodermal
dysplasia-immunodeficiency-osteopetrosis-lymphedema syndrome, and
MONDO:0100162, IKBKG-related immunodeficiency with or without ectodermal
dysplasia. The entry therefore omits `disease_term`, following the twelve
gene-named Mendelian entries in the repository that do the same.

An important lump/split point: a separate, allelic, dominant disorder exists.
A de novo heterozygous TRAF6 variant was reported in a patient with isolated
hypohidrotic ectodermal dysplasia, and functional work showed it acts as a
dominant negative that abolishes TRAF6 binding to EDARADD (PMID:22924441). That
is a different inheritance mode, a different allele class and a narrower
phenotype, and it is not the disease curated here. The founding paper cites it
as prior evidence that TRAF6 can produce ectodermal dysplasia in humans.

A 124-patient hypohidrotic ectodermal dysplasia cohort that Sanger-sequenced
TRAF6 alongside EDA, EDA1R, EDARADD and EDA2R found pathogenic variants only in
the first three genes (PMID:27305980). TRAF6 is therefore not a common cause of
isolated ectodermal dysplasia.

## 2. Genetics

Three homozygous variants, one per kindred, all in different domains:

- c.269G>T, p.Cys90Phe (C90F), in the N-terminal RING finger domain. Carried by
  P1 and P2, brothers in kindred 1. Cys90 is one of eight cysteine and histidine
  residues coordinating two zinc ions required for RING domain function. CADD
  29.2, AlphaMissense 1, conserved from Drosophila to human, low missense
  tolerance ratio. Private.
- c.994C>T, p.Arg332* (R332*), in the coiled-coil TRAF-N domain. Carried by P6.
  CADD 35. Extremely rare.
- c.1381C>T, p.Arg461* (R461*), in the TRAF-C domain. Carried by P4. CADD 37.
  Extremely rare.

Sanger sequencing confirmed transmission of one allele from each parent, absence
of biallelic variants in unaffected relatives, and complete penetrance in
homozygotes. TRAF6 is strongly constrained: pLI 1.0, LOEUF 0.36, and the only
homozygous predicted loss-of-function variant in gnomAD v4.1 is R516*, six
residues from the stop codon, which behaved as wild type in reporter assays.

Allele behaviour in TRAF6-null HEK 293T cells: C90F was expressed at wild-type
levels; R332* and R461* produced truncated proteins at reduced levels. R332*
caused complete loss of TRAF6-dependent NF-kappaB reporter activity. C90F and
R461* drove reporter activity alone but were not further enhanced by IRAK1
co-expression, matching the catalytically dead C70A and the receptor-binding-
dead Y473A biochemical mutants. In patient cells, P6 fibroblasts had no
detectable TRAF6 protein and P1 fibroblasts had substantially reduced protein
with unchanged mRNA, falling further after cycloheximide, which indicates
reduced protein stability rather than reduced transcription.

HGNC: TRAF6 is hgnc:12036, confirmed against the EBI OLS HGNC ontology. The gene
has no row in `kb/genes/ingest/hgnc.tsv`, which is an ingest gap rather than a
failed resolution; `runoak -i sqlite:obo:hgnc` cannot be run from this
environment because semanticsql.berkeleybop.io is blocked.

## 3. Mechanism

TRAF6 is the only TRAF that signals downstream of MyD88-dependent Toll-like
receptors and the IL-1 receptor family. Through its RING domain it builds
K63-linked polyubiquitin scaffolds that recruit TAK1, which phosphorylates the
IKK complex to start canonical NF-kappaB signalling and activates the MAP
kinases. The founding paper resolves which of its many reported actions are
nonredundant in humans, and the answers split into five branches.

**MyD88-dependent NF-kappaB and MAPK.** In patient fibroblasts, NF-kappaB
responses to IL-1beta were abolished by every read-out tested: IkappaBalpha
degradation, NFKBIA transcription, p65 nuclear translocation, and IL-6, IL-8 and
MCP-1 production. MAPK activation failed too, with absent JNK and p38
phosphorylation and no induction of DUSP6 or ATF3. The defect was rescued by
wild-type TRAF6 cDNA. Responses to TNF were normal, which separates TRAF6 from
NEMO. The same failure extended to the MyD88-dependent TLRs: LPS (TLR4) and
FSL-1 (TLR2/6) elicited no cytokine production, P6 neutrophils failed to shed
CD62L after LPS but shed it normally after PMA, and TRAF6-null THP-1 cells
responded poorly to R848 (TLR7/8).

**TLR3-dependent interferon.** This is the paper's most surprising result. After
extracellular poly(I:C), TBK1 and IRF3 phosphorylation were normal in patient
fibroblasts, yet IFN-beta and IFN-lambda production was abolished. Responses to
intracellular poly(I:C) were normal, confirming the cytosolic RIG-I/MDA5 route
is intact. Because IFNB1 transcription needs cooperative assembly of IRF3,
NF-kappaB and AP-1 at the enhanceosome, the authors conclude that efficient
TLR3-driven type I and III interferon production requires two nonredundant
branches downstream of TRIF, and that TRAF6 supplies the NF-kappaB/MAPK one.

**Monocyte effector programs.** Patient monocytes showed reduced expression of
complement and cellular-defence genes, including LYZ, FCN1, S100A8, S100A9 and
S100A12, and of NCF1 and CYBB, which encode p47phox and gp91phox. Introducing
the R332* allele into healthy expanded potential stem cells and differentiating
them to monocytes reproduced the reduced NCF1, LYZ and IL1A expression, the
impaired degranulation measured as CD107a after LPS, the partial loss of p47phox
protein and a significantly reduced oxidative burst. Phagocytosis of E. coli was
intact. Monocyte development was unaffected.

**MALT1 restraint and CD4+ T cell expansion.** In mice TRAF6 constrains the
MALT1 paracaspase. In TRAF6-deficient Jurkat cells the MALT1 substrates CYLD,
Roquin-1 and A20 were excessively cleaved, and in patient fibroblasts CYLD and
HOIL-1 were cleaved constitutively; the MALT1 inhibitor MLT-748 abolished the
HOIL-1 cleavage, establishing MALT1 dependence. Because Roquin and Regnase
degrade the mRNAs of T cell activation genes, their loss raises ICOS, TNFRSF4
(OX40), CTLA4 and REL transcripts, and patient CD4+ T cells carried more ICOS
and OX40 protein at baseline. The resulting expansion is polyclonal: 94.6% of
P6's CD4+ T cell clonotypes were unique against 99.7% in a healthy donor, with
no TCR Vbeta skewing and no clonal expansion over time. Naive CD45RA+ CD4+ T
cells were nearly absent within the first months of life, with a TH2-skewed
effector transcriptome and regulatory T cells pushed toward an effector
phenotype. The authors found no support for the AKT hyperactivity proposed from
mouse T cell-specific knockouts.

**RANK, CD40 and EDAR.** TRAF6 also signals downstream of RANK in osteoclasts,
CD40 in B cells and EDAR/EDARADD in ectoderm. Class-switched memory B cells were
markedly reduced and in vitro plasmablast differentiation, proliferation and
survival after CD40L and IL-21 failed, though IgA was present in two of three
affected children, so class switching is not abolished. The osteoclast and
ectodermal branches are inferred from the clinical phenotype and from the
established biology rather than measured in these patients.

The HSCT experiment separates these branches by cell lineage. After transplant,
bone mineral density normalised in both transplanted children, the CD4:CD8 ratio
and naive CD4+ T cells normalised, alopecia improved markedly and no further
severe viral infection occurred in up to four years, while conical dentition
persisted. So the bone, immune and T cell homeostasis defects are
haematopoietic-cell-intrinsic, and the dental component of the ectodermal
dysplasia is not.

**The mouse knockout literature, added after the second review.** This review's
first draft treated the germline Traf6-null mouse as uninformative because it
dies perinatally, which is true of its immune phenotype and false of the rest.
Three reports characterise it, found by author search and cached abstract-only.
Lomaga and colleagues (PMID:10215628) report that the mice are "osteopetrotic
with defects in bone remodeling and tooth eruption due to impaired osteoclast
function". Naito and colleagues (PMID:10421844) report severe osteopetrosis and
defective osteoclast formation in the animal, and separately that cultured
TRAF6-/- osteoclast precursors cannot differentiate in response to ODF, which
places the defect in differentiation rather than in bone matrix. Naito and
colleagues again (PMID:12060722) report hypohidrotic ectodermal dysplasia in
these mice, with defective guard hair follicles, sweat glands and sebaceous
glands; that abstract mentions no dental phenotype.

The same 2002 abstract complicates this entry's ectodysplasin node, which routes
the signal through EDARADD. It reports that TRAF6 does **not** associate with the
EDAR cytoplasmic tail, and proposes instead that TRAF6 transduces signals from
XEDAR or TROY/TAJ, two EDAR-related receptors expressed in epidermal appendixes,
finding TRAF6 essential for XEDAR-mediated NF-kappaB activation. Which receptor
carries the signal in the patients is untested, and the entry now says so.

## 4. Phenotypes and frequencies

The paper states that all probands presented with osteopetrosis, dermatological
abnormalities, broad susceptibility to infectious disease and lymphoproliferation.
With three probands, no frequency band the schema can express is defensible, so
the entry carries no frequencies and each phenotype description names the
patients or probands the finding was observed in. Findings recorded: osteopetrosis;
recurrent life-threatening bacterial infection, pyogenic in type; recurrent viral
pneumonia; ectodermal dysplasia with alopecia, conical teeth and dermatitis;
CD4+ T cell lymphocytosis with an approximately tenfold increase in the CD4:CD8
ratio; lymphadenopathy and splenomegaly; eosinophilia with normal IgE in P6;
near-total absence of the thymus in P6; and a reduced class-switched memory B
cell proportion. Infections occurred without significant cytopenia or
hypogammaglobulinemia.

## 5. Diagnosis

Whole-exome sequencing with homozygosity mapping identified the index patient's
variant; the other kindreds were solved by whole-genome sequencing. Functional
confirmation in the paper rests on immunoblotting of patient fibroblasts for
TRAF6 protein and on NF-kappaB reporter assays in TRAF6-null HEK 293T cells.
Clinically available supporting tests used in the paper include skeletal
radiography for osteopetrosis, lymphocyte immunophenotyping for the CD4:CD8
ratio and naive CD4+ T cell proportion, and chest computed tomography, which
showed the absent thymus.

## 6. Epidemiology

Three kindreds worldwide as of the founding report. Patient labels in the paper
run to P6 and the main text does not give a total count of affected individuals.
Prevalence is not documented.

## 7. Treatment

Haematopoietic stem cell transplantation was performed in two patients and is
presented by the authors as the curative treatment of choice. It normalised bone
mineral density, the CD4:CD8 ratio and naive CD4+ T cell counts, markedly
improved alopecia, and was followed by no further severe viral infection in up
to four years. Conical dentition persisted. One patient received
cyclophosphamide, doxorubicin, vincristine and prednisolone for lymphoproliferation
before transplant. The MALT1 inhibitor MLT-748 was used only as an in vitro tool
and is not a reported treatment.

## 8. Natural history

Onset is in the first months of life, with near-complete loss of naive CD4+ T
cells within that window. The paper describes the infections as fatal in the
absence of transplantation.

## 9. Open questions

- What the author correction PMID:43212350 changes. It could not be read here.
- Whether the osteoclast and ectodermal branches behave in patients as the
  established RANK and EDAR biology predicts; neither was measured in these
  patients, and the entry marks both links as inferred.
- Why conical dentition persists after transplant while alopecia improves, given
  that both are attributed to ectodysplasin receptor signalling.
- Whether the reduced oxidative burst contributes materially to infection
  susceptibility. The authors say explicitly that it may not be sufficient to
  explain it.
- Whether the TH2 skew and eosinophilia are consistent features or specific to P6.

## Reference Validation

All four cited PMIDs were retrieved through PubMed E-utilities in this session
and their titles read from the returned records.

- PMID:43104082, Nat Genet, open full text in PMC, read end to end.
- PMID:43212350, Nat Genet, author correction to the above. No abstract, no PMC
  record, content not retrievable here.
- PMID:22924441, Br J Dermatol 2013, abstract only.
- PMID:27305980, J Hum Genet 2016, abstract only.

## Term Validation

hgnc:12036 TRAF6 was confirmed against the EBI OLS HGNC ontology. HP and GO
identifiers used in the entry were taken from `cache/hp/terms.csv` and
`cache/go/terms.csv` where present, and otherwise confirmed against EBI OLS4:
HP:0030388 decreased class-switched memory B cell proportion, GO:0034343 type
III interferon production, GO:0023035 CD40 signaling pathway and GO:0004197
cysteine-type endopeptidase activity. OLS searches of MONDO for TRAF6 returned
no class.
