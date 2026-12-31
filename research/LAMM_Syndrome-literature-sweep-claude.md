---
title: LAMM syndrome (FGF3-related labyrinthine aplasia, microtia and microdontia) — literature sweep
disease: LAMM Syndrome
mondo_id: MONDO:0012541
provider: claude-code
method: own PubMed/Orphanet sweep (no deep-research provider available in this environment; see dismech#24211)
start_time: 2026-12-31T12:10:00Z
---

# Scope

MONDO:0012541, OMIM:610706, ORPHA:90024 — autosomal recessive FGF3 deficiency presenting as
complete labyrinthine aplasia with type I microtia and microdontia. The entry is for the
FGF3-related syndrome only. Two neighbouring concepts are deliberately out of scope:

- **HOXA2-related bilateral microtia** (`kb/disorders/Bilateral_Microtia-Deafness-Cleft_Palate_Syndrome.yaml`),
  which already carries MONDO:0012541 as a differential diagnosis. Microtia and inner-ear
  malformation overlap; microdontia and the completeness of the labyrinthine defect separate them.
- **Auroneurodental syndrome** (`kb/disorders/Auroneurodental_Syndrome.yaml`, NAA80, MONDO:0970998),
  whose own notes already tell a reader to search by NAA80 to distinguish it from this disease.
- **Otodental syndrome**, the dominant FGF3-region phenotype of globodontia and high-frequency
  hearing loss, which arises from heterozygous 11q13 deletions removing FGF3 regulatory sequence
  rather than from biallelic coding variants. Heterozygous LAMM carriers do not have it
  (PMID:21480479).

# Sources read and cached

| Reference | What it is | Used for |
|---|---|---|
| PMID:22993869 | GeneReviews chapter, *Congenital Deafness with Labyrinthine Aplasia, Microtia, and Microdontia* | Mandatory phenotype baseline; management; genetic counselling |
| ORPHA:90024 | Orphanet record | Frequency-banded phenotype table, prevalence class, definition |
| PMID:17236138 | Tekin 2007, Am J Hum Genet — the original description, nine individuals, three Turkish families | p.S156P, p.R104X, p.V206SfsX117; complete penetrance; the otic-vesicle induction claim |
| PMID:18435799 | Tekin 2008, Clin Genet — phenotypic spectrum across 10 families | p.Leu6Pro signal-peptide allele; c.254delT; skin tags; emissary veins; the negative screen |
| PMID:21306635 | Pakistani families, variable expressivity | p.R95W hypomorph with near-normal auricles; modelling; FGF10 screened as a modifier |
| PMID:31336982 | Eight further cases, three novel variants | Milder asymmetrical phenotype; the corpus size at the time |
| PMID:21480479 | Two European compound heterozygotes | Middle-ear involvement; no otodental syndrome in carriers |
| PMID:19950373 | Laryngoscope, differential inner-ear malformation | Genotype-phenotype |
| PMID:39425091 | Three Uyghur families, p.Arg46Pro | Variant and phenotype spectrum; sparse hair |
| PMID:40762868 | Chinese compound heterozygote, p.Thr52Arg | Cholesteatoma; zebrafish mRNA injection |
| PMID:39483301 | Two siblings, auditory brainstem implant | The caudally displaced foramen of Luschka and cochlear nucleus |
| PMID:33552643 | Complete labyrinthine aplasia as a targeted-testing sign | Diagnostic route |
| PMID:36934406 | Iranian consanguineous family, frameshift | Recessive segregation |
| PMID:34719815 | Mouse *Fgf3*/*Fgf4* cis inactivation | Animal model; redundancy at otic placode induction |
| PMID:20018768 | *Fgf3* dosage and mammalian dentition | The tooth arm of the mechanism |
| PMID:39786576 | Human iPSC inner-ear organoids, FGF3 p.Arg165Gly knock-in | Non-animal model system; the donor has bilateral labyrinthine aplasia on CT and widely spaced lower incisors, read from the full text in review round 1 |
| PMID:21752681 | FOLR1 plus FGF3, both 11q13 | Two recessive 11q13 disorders in one patient; not a LAMM feature |
| PMID:25432227 | LAMM with hypophosphataemic rickets | Reported co-occurrence, mechanism not established |

# Mechanism as the sources state it

FGF3 is one of the FGFR2b ligands secreted by the hindbrain, and in mouse by the otic tissue
itself, that induce the otic placode. Correction, review round 1: this sweep first wrote
"hindbrain and periotic mesenchyme", and the mesenchyme under the placode supplies Fgf10 rather
than Fgf3 (PMID:31336982, which reports that only Fgf3/Fgf10 double mutants fail to form otic
vesicles). Biallelic loss stops inner-ear development at or before otocyst formation, which
is why the defect is *aplasia* rather than dysplasia: Tekin 2007 states that development "is
completely disturbed at a very early stage — or the otic vesicle is not induced at all". The same
ligand acts later in auricular and dental development, giving the triad. The mouse work
(PMID:34719815) shows *Fgf3* and *Fgf4* are redundantly required for otic placode induction, which
is the stated reason single *Fgf3* nulls have incompletely penetrant ear defects where the human
biallelic phenotype is fully penetrant — a species difference worth recording on the model link
rather than suppressing.

Allele strength matters: p.R95W is associated with near-normal auricles and variable inner-ear
structure, and p.Leu6Pro sits in the signal peptide and is *predicted* to impair secretion
(prediction, not measurement).

# Claims to be careful with

- **"Over 56 individuals from 13 families"** (PMID:31336982, 2019) is that paper's count of the
  literature at the time, not a current figure, and must be attributed as such.
- **The emissary vein / jugular foramen finding** was seen in most FGF3 patients *and* in
  non-syndromic Michel aplasia, and PMID:18435799 concludes a direct causative role of impaired
  FGF3 signalling is unlikely. It is not a mechanism node.
- **Cholesteatoma and sparse hair** are each one patient in one report, offered as possible
  spectrum expansions. Single observations, phrased as such.
- **The zebrafish result in PMID:40762868** is an mRNA injection producing "evident malformation";
  the report does not give a quantified otic readout, so it supports the variant's pathogenicity
  weakly and is recorded as such.
- **Rickets and cerebral folate deficiency** are each a single report. FOLR1 and FGF3 both map to
  11q13, so the folate case is two separate recessive disorders in one consanguineous family, not
  a LAMM manifestation. The rickets report asserts no mechanism.
- **Prevalence**: Orphanet gives <1/1,000,000 worldwide point prevalence; three reports state
  plainly that no prevalence has been established. Both are recorded, the second as the reason the
  first should be read as a class rather than a measurement.

# Not used

- **PMID:30433887** (*LAMM syndrome: two new patients with a novel mutation in FGF3 gene and additional
  clinical findings*) was fetched, but PubMed holds no abstract for it, so the cached record has an
  empty body and nothing in it can be quoted. It is listed here so the next curator does not spend
  the fetch again.
