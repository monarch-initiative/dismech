---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T13:12:08Z'
end_time: '2026-12-17T13:24:00Z'
duration_seconds: 712.0
citation_count: 34
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  literature search: PubMed E-utilities searches (HINT1 AND neuropathy;
  "HINT1-related"; "HINT1 neuropathy"; "axonal neuropathy with
  neuromyotonia"; "neuromyotonia and axonal neuropathy"; HINT1 AND
  genereviews[book]; neuromyotonia AND genereviews[book]; Gamstorp; HINT1 AND
  treatment terms), PubMed metadata retrieval, and reading of the abstracts
  and open-access PMC full texts held in references_cache. The MONDO term was
  read through EBI OLS and the HINT1 gene record through NCBI Gene. The start
  time is the earliest timestamp recorded for this session's reading; the
  first PubMed searches ran a few minutes before it. ClinicalTrials.gov was
  not searched; no trial of any agent in this disease is mentioned in the
  literature read. Every PMID cited below was retrieved during this session.
---

## Question

Provide a disease-level review of the autosomal recessive axonal neuropathy
with neuromyotonia caused by biallelic HINT1 variants (NMAN, ARAN-NM,
OMIM:137200, MONDO:0007646 "Gamstorp-Wohlfart syndrome") suitable for dismech
curation: disease framing and lump/split, naming, genetics, mechanism,
histopathology, phenotypes with frequencies, subtypes, diagnosis and
biomarkers, epidemiology, treatments and trials, natural history.

## Output

# HINT1-Related Axonal Neuropathy with Neuromyotonia (NMAN)

## 1. Disease framing, nomenclature and lump/split

- MONDO:0007646 is labelled "Gamstorp-Wohlfart syndrome". Its definition (EBI
  OLS, read 2026-12-17) describes a slowly progressive axonal, motor greater
  than sensory polyneuropathy combined with neuromyotonia and neuromyotonic or
  myokymic discharges on needle EMG. Its exact synonyms are "neuromyotonia and
  axonal neuropathy, autosomal recessive", NMAN, ARAN-NM, ARCMT2-NM and
  "autosomal recessive Charcot-Marie-Tooth disease type 2 with neuromyotonia";
  xrefs include OMIM:137200, Orphanet:324442 and DOID:0050526. MONDO records
  HINT1 as the causal gene. The MONDO term is therefore the HINT1 disease.
- The disease was defined in 2012 when eight HINT1 mutations were found in 33
  families; the authors concluded that loss of functional HINT1 "results in a
  distinct phenotype of autosomal recessive axonal neuropathy with
  neuromyotonia" (PMID:22961002). Later reports use "autosomal recessive axonal
  neuropathy with neuromyotonia" (ARAN-NM; PMID:24131582, PMID:26760849,
  PMID:30006059, PMID:35767146, PMID:42891789), "NMAN" (PMID:35882622,
  PMID:36242072, PMID:33663550), "HINT1 neuropathy" (PMID:28007994,
  PMID:33663550, PMID:36242072, PMID:36873433) and "HINT1-related neuropathy"
  or "HINT1-related axonal neuropathy with neuromyotonia" (PMID:26194197,
  PMID:27428488, PMID:34694653, PMID:35501818,
  PMID:39596683).
- Scope of the gene-less name: neuromyotonia with an inherited axonal
  neuropathy is not exclusive to HINT1. Two unrelated men with late-onset,
  predominantly motor axonal neuropathy with neuromyotonia carried a dominant
  MPZ p.Asp35Asn variant (PMID:40009145). A name without the gene would
  therefore also cover non-HINT1 patients.
- Eponym: the 1959 Gamstorp and Wohlfart report describes "a syndrome
  characterized by myokymia, myotonia, muscular wasting and increased
  perspiration" (PMID:13636890; no abstract or full text available). None of
  the HINT1 papers read here states that the original Gamstorp-Wohlfart family
  was genotyped, so whether the eponym's index family had HINT1 disease is not
  established by the sources read. A PubMed search for "Gamstorp" returns
  mostly papers on "Gamstorp disease" (hyperkalaemic periodic paralysis), a
  different eponym that is easily confused with this one. By contrast, the
  Canadian sibling pair of Hahn et al. 1991, with "Neuromyotonia in hereditary
  motor neuropathy" (PMID:1851512), was later shown to carry HINT1 mutations
  (stated in PMID:28007994).
- Lump/split: one gene, one recessive loss-of-function mechanism, a single
  clinical spectrum from motor-predominant CMT2 with neuromyotonia to pure
  distal hereditary motor neuropathy (dHMN) without neuromyotonia
  (PMID:24105373, PMID:28007994, PMID:35501818). No numbered subtypes exist. A
  single DISEASE entry is appropriate. It sits inside the axonal CMT / dHMN
  spectrum (it is listed among the three commonest ARCMT genes,
  PMID:25231362) but is not itself a grouping.

## 2. Etiology and genetics

- Gene: HINT1 (histidine triad nucleotide binding protein 1; NCBI Gene 3094;
  HGNC:4912; 5q23.3 in NCBI Gene; PMID:35882622 gives 5q31.2). Inheritance is
  autosomal recessive; patients are homozygous or compound heterozygous
  (PMID:22961002, PMID:25342199, PMID:36242072).
- Variant classes: missense variants that destabilise the dimer or remove
  catalytic activity, nonsense and frameshift alleles predicted to undergo
  nonsense-mediated decay, and variants shown to cause protein instability and
  proteasome-mediated degradation (R37P, H51R, C84R, W123*) (PMID:28007994).
  A complex rearrangement of the 5'UTR-exon 1-intron 1 region was found by
  optical genome mapping on one allele of two brothers (PMID:39596683).
  Twenty-four to 25 causal variants were known by 2021-2022 (PMID:34562060,
  PMID:36242072).
- Founder variants: c.110G>C p.Arg37Pro is the Slavic founder allele, with an
  east-west gradient across Europe and spread to the Americas
  (PMID:28007994, PMID:34562060, PMID:36242072); H112N (Italian, Turkish,
  Bulgarian, Roma) and C84R (Belgian) are further founders (PMID:28007994).
  p.Arg37Pro makes up 95% of pathogenic alleles in Czech patients
  (PMID:25342199). New regional founders: p.Glu100Gly in Lithuania
  (PMID:36242072) and p.Arg95Gln in Norway and Sweden (PMID:33663550).
- Diagnostic yield: about 10-11% of heterogeneous recessive CMT, rising to
  about 76-80% among axonal neuropathy patients with neuromyotonia
  (PMID:28007994, PMID:35882622); 9.5% of Greek recessive or sporadic axonal
  hereditary neuropathy (PMID:34694653); 1.9% of all HMSN and 9% of axonopathy
  cases in a Russian series of 1596 families (PMID:31848916); 2 of 12 dHMN
  patients in a Dutch exome series (PMID:24105373); none in 152 UK and Spanish
  patients (PMID:26194197).

## 3. Mechanism

- Normal function: HINT1 is a ubiquitous homodimeric purine phosphoramidase of
  the histidine triad superfamily, highly expressed in brain and spinal cord.
  Its His112 nucleophile is adenylylated in a double-displacement mechanism
  (PMID:23614568, PMID:28007994). It also hydrolyses aminoacyl adenylates made
  by aminoacyl-tRNA synthetases, acts as a transcriptional repressor of MITF,
  USF2 and other factors, binds GPCR and NMDA receptor complexes, and has
  zinc- and calmodulin-regulated SUMO-protease activity (PMID:28007994,
  PMID:31088288, PMID:37854629).
- Disease alleles: loss of function. R37P, G93D and W123* destabilise the
  dimer and sharply reduce catalytic activity; H112N is dimeric but
  catalytically dead; surface mutants C84R and G89V keep activity
  (PMID:29787766). p.Glu100Gly is catalytically active but highly unstable in
  patient cells (PMID:36242072). Disease mutants show altered SUMOylase
  activity (PMID:31088288) and abnormal interactions with calmodulin, SUMO,
  the mu-opioid and NMDA receptors, RGSZ2 and the teneurin-1 intracellular
  domain (PMID:33404983).
- Link to the nerve: not established. Reviews state that the role of HINT1 in
  peripheral nerve is unknown and the disease mechanisms unexplored
  (PMID:28007994). Proposed links (ARS network shared with other CMT genes,
  partner-protein signalling in motor neurons) are hypotheses.
- Neuromyotonia physiology: in the HINT1-positive Hahn family, curare
  blockade showed nerve, not muscle, hyperexcitability, and nerve block
  suggested ectopic activity originating in proximal nerve segments
  (PMID:1851512). Ectopic impulses can arise along the whole axon including
  terminal arborisations (PMID:28007994).
- Model mismatch: Hint1 knockout mice show normal muscles, junctions, nodes,
  axon counts and myelination, and no neuromyotonia even under cold or
  potassium-channel block; the authors conclude they are not a disease model
  (PMID:24918641). Patient fibroblasts/lymphoblasts and HNT1-knockout yeast
  have been used for functional variant testing (PMID:33663550,
  PMID:36242072).

## 4. Histopathology

- Sural nerve biopsy in five patients showed axonal neuropathy even without
  clinical sensory features (PMID:28007994). In Chinese patients sural biopsy
  was normal in one and showed mild axonal neuropathy with demyelination in
  two (PMID:30001929). A tibialis anterior biopsy showed myopathic features
  with rimmed vacuoles in addition to chronic denervation in one family with
  p.I63N (PMID:36846110). Nerve ultrasound shows reduced muscle volume,
  fasciculations and fibrillations, and no structural nerve change
  (PMID:36873433).

## 5. Phenotypes with frequencies

- Onset mostly in the first decade (end of first decade in Czech patients,
  PMID:25342199; median 10 years, range 1-20, PMID:36873433; mean 7.4 years
  in a French cohort, PMID:35882622); later onset to 28 years occurs
  (PMID:28007994), and onset at 25 years is reported in one family
  (PMID:36846110).
- Axonal neuropathy: in all; motor-and-sensory in 42/64 (66%), pure motor in
  22/64 (34%) (PMID:28007994); sensorimotor 3/7 and pure motor 4/7
  (PMID:35882622). Conduction velocities near normal with reduced CMAP and
  SNAP amplitudes (PMID:28007994).
- Distal lower limb weakness with gait impairment is the initial complaint;
  foot/toe extension and flexion weakness to plegia in almost all
  (PMID:28007994, PMID:25342199). Upper limbs later (PMID:28007994,
  PMID:36873433).
- Neuromyotonia: 70-80% of patients (PMID:28007994); all but two of 21 Czech
  patients, but recognised before genetic diagnosis in only three
  (PMID:25342199); all ten patients in PMID:36873433. Neuromyotonic or
  myokymic EMG discharges are absent in about 20-30% (PMID:28007994).
- Action (grip) myotonia with delayed hand relaxation; percussion myotonia not
  typical (PMID:28007994, PMID:26760849, PMID:30001929).
- Muscle stiffness, fasciculations and cramps in hands and legs worsened by
  cold (PMID:28007994, PMID:36873433).
- Calf and intrinsic hand and foot muscle wasting almost always; finger
  flexion contractures typical (PMID:28007994).
- Diminished to absent Achilles reflexes (PMID:28007994).
- Foot deformities (pes cavus and others) in a great proportion; scoliosis in
  about one-third (PMID:28007994); feet anomalies 6/7 and scoliosis 3/7 in a
  French cohort (PMID:35882622).
- Mild distal sensory impairment can be present (PMID:28007994).
- Mild-to-moderate CK elevation in some patients (PMID:28007994,
  PMID:39596683).
- Neurodevelopmental and psychiatric features: in 6/7 French patients versus
  3/128 earlier reported (PMID:35882622); impaired mental performance in 6/10
  Polish p.Arg37Pro patients (PMID:36873433); intellectual disability in two
  brothers (PMID:39596683); CNS signs in Norwegian patients (PMID:33663550).
  Whether these belong to the disease is unsettled.

## 6. Subtypes

None defined. The phenotype spans motor-predominant CMT2 with neuromyotonia,
sensorimotor axonal neuropathy, and pure dHMN without neuromyotonia
(PMID:24105373, PMID:28007994, PMID:35501818).

## 7. Diagnosis and biomarkers

- Nerve conduction studies (axonal pattern) and needle EMG for neuromyotonic
  and myokymic discharges (PMID:28007994). Neuromyotonia is easily missed on
  history and examination (PMID:25342199, PMID:28007994).
- Molecular diagnosis by HINT1 sequencing, panels or exome sequencing
  (PMID:24105373, PMID:35767146); targeted testing for p.Arg37Pro is suggested
  for HMN/CMT2 in Czech patients (PMID:25342199).
- Differential: myotonic dystrophy and channelopathies (PMID:26182879,
  PMID:28007994), acquired (autoimmune) neuromyotonia, other axonal CMT and
  dHMN, and MPZ neuropathy with neuromyotonia (PMID:40009145).

## 8. Epidemiology

- Worldwide but concentrated in central and south-eastern Europe, Turkey and
  Russia (PMID:28007994, PMID:33663550). R37P carrier frequency 1:67-182 in
  these populations (PMID:28007994); in Russia allele frequency 0.2%, carrier
  frequency 1 in 250 and estimated incidence 1 in 234,000 (PMID:31848916).
  Reported also in China (PMID:30001929, PMID:35767146), the USA
  (PMID:26182879, PMID:36846110), Brazil (PMID:34562060), Greece
  (PMID:34694653), Norway (PMID:33663550), Lithuania (PMID:36242072) and
  Turkey (PMID:39776111).

## 9. Treatment, management and trials

- No curative treatment; physical therapy, ankle-foot orthoses or special
  shoes, and orthopaedic surgery for deformities (PMID:28007994).
- Sodium-channel blockers (phenytoin, carbamazepine) and tocainide reduce
  neuromyotonia symptoms (PMID:1851512, PMID:28007994); carbamazepine
  improved stiffness and cramps in one Chinese patient (PMID:35767146).
- No clinical trials found in the literature read.

## 10. Natural history

Slowly progressive; none of the reported patients lost ambulation before the
sixth decade (PMID:28007994), although one Chinese patient lost ambulation at
15 years (PMID:30001929). Upper limbs become involved later.

## 11. Open questions

- How loss of HINT1 causes axon degeneration and nerve hyperexcitability.
- Whether neuropsychiatric features are part of the disease.
- Whether the Gamstorp-Wohlfart index family had HINT1 disease.

## References

- PMID:22961002
- PMID:28007994
- PMID:25342199
- PMID:24105373
- PMID:24131582
- PMID:26182879
- PMID:26194197
- PMID:26760849
- PMID:29787766
- PMID:30001929
- PMID:30006059
- PMID:31848916
- PMID:33404983
- PMID:31088288
- PMID:34694653
- PMID:35767146
- PMID:35882622
- PMID:33663550
- PMID:36242072
- PMID:36873433
- PMID:39596683
- PMID:36846110
- PMID:35501818
- PMID:34562060
- PMID:24918641
- PMID:1851512
- PMID:40009145
- PMID:13636890
- PMID:42891789
- PMID:39776111
- PMID:23614568
- PMID:37854629
- PMID:27428488
- PMID:25231362

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 34 |
| On topic | 33 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:137200` (2 mentions)
- `Orphanet:324442` (1 mention)
- `DOID:0050526` (1 mention)

1 of 5 terms resolved to a current term; the rest could not be looked up either way.
