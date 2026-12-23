# Batch 4 check points

One block per entry. Each lists what the session that curated the entry raised about it. They are leads for the checking session to verify, not conclusions. Read only the block for your issue.

## Issue 22922

- Name: the entry is named "CLCN4-Related Neurodevelopmental Disorder" after the GeneReviews chapter title (PMID:34928551). The MONDO label (intellectual disability, X-linked 49) and Raynaud-Claes syndrome are kept as synonyms.
- GeneReviews: this entry has a chapter, tagged and used. Item 1 of the brief applies in full: list every feature the chapter counts and check each is in the entry or left out with a reason, and do the same for the main cohort paper (Palmer 2023).
- 29 phenotypes; only global developmental delay and intellectual disability have a causal edge, through a dendritic-branching route shown in mouse neurons and written as proposed. The other 27, including seizures and behavioural features, are attached to a KNOWLEDGE_GAP.
- No `functional_impact_category` on the lesion node, because the cited work reports both loss of function and a toxic gain of function.
- Inheritance and sex: hemizygous males are affected; heterozygous females range from unaffected to as severe as males (de novo cases). Check the inheritance block and every statement about carrier females against a quoted source.
- ClinGen: the cached CLCN4 record is Definitive but filed against MONDO:0019181 (non-syndromic X-linked intellectual disability), which is not this entry's disease term, so it is described in the gene notes and `gene_disease_validity` is left empty. Check this against the CLAUDE.md rule on which ClinGen records count for an entry.
- Orphanet: the curating session found ORPHA:485350 but could not cache it, so it is not cited. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:485350` once and report the result.
- No differential diagnoses are recorded; the curating session found no source comparing the disease with a named condition. Check the GeneReviews chapter's differential section before accepting that.
- Five treatments, six variants, three diagnosis items and one animal model: check each treatment is reported for this disease by a cited source.
- The deep-research report's validation listed five unresolved identifiers and four unsupported quotes; the curating session says none was used.

## Issue 22926

- Name: the entry keeps the MONDO and OMIM label, "Intellectual Developmental Disorder With Or Without Epilepsy Or Cerebellar Ataxia" (IDDECA), and lists "RORA-related neurodevelopmental disorder" and "RORA-neurodevelopmental disorder" as synonyms taken from two recent papers (Talarico 2025, Unsel-Bolat 2026). Apply item 12 of the brief: count title use of the gene-related name with an E-utilities search and decide which name the entry-naming skill calls for.
- Two molecular routes are described: haploinsufficiency (truncating variants, ligand-binding-domain missense variants, deletions) and a dominant-negative effect (DNA-binding-domain missense variants), with different clinical weighting. Check that this is worded as the authors state it and that every genotype-phenotype statement has a quoted source.
- The step from cortical hyperexcitability to myoclonus, and the valproate response, come from one adult case; they are modelled as proposed (`mechanism_confidence: HYPOTHETICAL`). Check the valproate treatment is described as a single-case report and typed accordingly.
- The mechanism of the cognitive, autism and epilepsy features is recorded as a KNOWLEDGE_GAP.
- The two RORA mechanism nodes bind GO:0004879 and GO:0003700; these were added after the gene-activity-grounding gate flagged the nodes.
- Animal models are the staggerer mouse and a zebrafish model (MGI and ZFIN cache rows were added). Check each model's gene binding and that the cited papers are about Rora.
- Left out on purpose: hypotonia (the curating session found no quotable source) and gnomAD constraint figures. Check the main cohort papers (PMID:29656859 and PMID:39707840) for hypotonia and any other feature they count before accepting the omission.
- The RORA autism-candidate and aromatase literature and a CYP39A1 angle from the deep-research report were treated as out of scope.
- The deep-research report gave unresolved DOI and PMC forms for the Guissart paper and one unsupported Guissart quote; the entry cites the PMID with its own quotes.
- References cited: PMID:29656859, 39707840, 42438296, 41387281 and 14687547 (a mouse paper on Purkinje cells and Shh).
- Negative-existence claims to re-run: no ClinGen record for RORA; no Orphanet disorder; no GeneReviews chapter.

## Issue 22929

- Deep research: `just preflight-dr` returned WARN, not PASS, for research/Suleiman-El-Hattab_Syndrome-deep-research-claude_code.md. The curating session's explanation: TASP1 is the most-mentioned gene and the OMIM number (618950) matches; KMT2A and KMT2D appear because they are taspase 1's substrates, and ACTB and ACTG1 because Baraitser-Winter syndrome is a differential. Re-run it, read the WARN yourself and report whether that explanation holds.
- The report's own reference validation marked DOI:10.1101/gad.1449406 unresolved and one quote attributed to PMID:31209944 unsupported. The curating session says it took no quotes from the report.
- Name: the eponym "Suleiman-El-Hattab Syndrome", which is the MONDO label and the OMIM title; SULEHS is kept as a synonym.
- Scope: one heterozygous de novo TASP1 case (p.Val343Met, PMID:31350873) with a different, more severe presentation is excluded from this recessive disease and mentioned only in the genetic notes.
- 31 phenotypes from fewer than 10 published patients, mostly from abstracts; the curating session says counts are per paper and not summed. Check every frequency band against a count the quoted sentence states.
- Only microcephaly has a causal edge from the mechanism (1 of 29 phenotype nodes connected); the link from mechanism to the human features is described as proposed and model-based (mouse, zebrafish, patient-cell omics) and carried as a KNOWLEDGE_GAP.
- Animal-model genes are bound as MGI:1923062 (mouse) and ZFIN:ZDB-GENE-070424-242 (zebrafish).
- No treatments are recorded (none reported). Haematological cytopenias were left out because the only mention is a background sentence in a mouse paper.
- The diagnosis section includes a DNA-methylation episignature; check its source reports it for this disease.
- Grouping statement to check against its source: the disease is described as a histone-modification disorder alongside Wiedemann-Steiner and Kabuki syndromes.
- PMID:41831070's abstract prints the OMIM number as 618674; the entry uses 618950.
- Negative-existence claims to re-run: no ClinGen record for TASP1; no Orphanet disorder; no GeneReviews chapter.

## Issue 22931

- Name: the entry is named "Cerebellofaciodental Syndrome" (a MONDO synonym and the OMIM 616202 title), not the MONDO label "cerebellar-facial-dental syndrome", which is kept as a synonym with CFDS. Apply item 12 of the brief and decide which name the entry-naming skill calls for.
- 36 phenotypes from about 15 published patients (case reports and small sibships). Only laryngomalacia has a frequency (3 of 6, FREQUENT). Check that band against the quoted count, that no other phenotype implies a frequency, and that single-case findings are worded as such.
- The main sources are Borck 2015 and Jee 2017; later case reports add hearing and inner-ear findings, cataract, basilar invagination and prenatal skeletal findings. Walk each paper's feature list against the entry.
- Mechanism: reduced RNA polymerase III transcription is demonstrated (yeast, ChIP, in-vitro work); the step to reduced tRNA supply and impaired translation, and from there to the affected tissues, is the authors' proposal and is marked HYPOTHETICAL with a KNOWLEDGE_GAP. 32 of 36 phenotypes have no causal edge.
- Animal models: zebrafish brf1b (ZFIN:ZDB-GENE-030131-6248), linked to the cerebellar findings, and a mouse Brf1 knockout (MGI:1919558, PMID:30858608) with a gut and liver phenotype, included as low-fidelity support for the translation step with typed divergences. Check that mouse link claims no more than the paper shows.
- Treatment: one record, rehabilitation typed NO_EFFECT from a single case. Check the source reports it as given and not helping, and that the link carries its own evidence.
- Left out on purpose: Leber congenital amaurosis in Borck family 3 (a separate RDH12 variant), features seen only in MedGen, and hedged single-case findings.
- Orphanet: the curating session found ORPHA:444072 but could not cache it, so it is not cited, and says the entry notes this. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:444072` once and report the result.
- The deep-research report missed case reports from 2021, 2024 and 2025 that the entry cites, and gave no per-phenotype frequencies.
- Negative-existence claims to re-run: no ClinGen record for BRF1; no GeneReviews chapter.

## Issue 22935

- Name: the entry is named "Megalocornea 1, X-Linked" (the OMIM 309300 title and a MONDO exact synonym), not the MONDO label "isolated congenital megalocornea", which is kept as a synonym. The curating session judged the MONDO label too generic for a CHRDL1-defined disease. Apply item 12 of the brief and decide which name the entry-naming skill calls for.
- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session attributes it to the missing local HGNC build and to "MGC1" (the disease abbreviation) being counted as a second gene; CHRDL1 has 38 mentions and OMIM 309300 is present. Re-run it, read the WARN yourself and report whether that explanation holds.
- Mechanism: loss of the BMP antagonist ventroptin dysregulating BMP-SMAD signalling in the developing anterior segment. A Xenopus knockdown reproduces the phenotype and a mouse knockout does not. Check the mouse link is typed FAILS_TO_RECAPITULATE with `limitations` and evidence, and that how BMP dysregulation produces corneal overgrowth is written as unresolved.
- The Xenopus model has no `genes` binding (two laevis homeologs; the curating session could not verify a Xenbase ID); the mouse gene is in MGI.
- 3 of 10 phenotypes are causally connected. The secondary features (cataract, ectopia lentis, arcus, iris atrophy, pigment dispersion, shagreen) are attached to a KNOWLEDGE_GAP.
- Negative-existence claims to re-run: no sufficiently specific HPO term for corneal mosaic (shagreen) degeneration; no ClinGen record for CHRDL1; no GeneReviews chapter.
- Orphanet: the curating session found ORPHA:91489 through the MONDO cross-reference but could not cache it, so it is not cited. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:91489` once and report the result.
- Sources: Webb 2012 and Davidson 2014 come from the same research group; Han 2015 and Dudakova 2022 are independent cohorts. Left out on purpose: a brain-myelination and cognition finding (Webb), brain-MRI cysts (Dudakova) and refractive error (single probands).
- Treatment is cataract surgery only; diagnosis includes CHRDL1 testing with copy-number analysis and B-scan ultrasonography to separate the disease from primary congenital glaucoma.

## Issue 22940

- Name: the MONDO label title-cased, "Autosomal Dominant Nonsyndromic Hearing Loss 15"; DFNA15 is kept as a synonym.
- ClinGen: the entry records a Definitive classification from the Hearing Loss expert panel, filed under the generic term MONDO:0019497 with autosomal dominant inheritance. CLAUDE.md allows this only when the entry maps that generic term in `mappings.mondo_mappings` with `skos:broadMatch` and binds the same mode of inheritance. Confirm both, that the quoted row is the POU4F3 row, and that `just check-gene-validity` and `just list-gene-validity <ENTRY>` agree.
- Mechanism: whether variants act by haploinsufficiency or a dominant-negative effect is left open, and no `functional_impact_category` is set. Check the wording attributes each view to its source.
- Models: three animal models and one experimental model. The heterozygous-null mouse does not reproduce the human hearing loss and is typed FAILS_TO_RECAPITULATE; check that link has `limitations` and evidence. The mouse gene is bound as MGI:102523.
- Treatments: hearing aids, cochlear implantation, and allele-directed base editing that restored hearing in a mouse model. Check the first two are reported for this disease by a cited source, and that the base-editing record is clearly preclinical with model-organism evidence.
- The entry names STRC, GJB2 and CDC14A as modifiers; this came from the deep-research report and the curating session says it confirmed it. Check the primary source.
- 3 of 6 phenotypes have a causal edge; the frequency-specific hearing-loss facets and tinnitus do not.
- Module conformance is declared only on the hair-cell and spiral-ganglion nodes.
- GeneReviews: no chapter for this locus; only the general "Genetic Hearing Loss Overview" (PMID:20301607) exists.
- Gate behaviour to report: the curating session says `just check-gene-activity-grounding` errors when comparing against origin/main because this branch is behind main, and passes against the merge base. Run it, report exactly what it prints, and do not merge or rebase to change the result.
- Negative-existence claim to re-run: no Orphanet disorder for this locus.

## Issue 22941

- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session calls it benign: MARVELD2 is the most-mentioned gene and OMIM 610153 matches, and the heuristic counted "ABR" (auditory brainstem response) as a gene. Re-run it, read the WARN yourself and report whether that explanation holds.
- The curating session found an error in the deep-research report: it said the Kamitani knockout mouse (PMID:26677943) loses hearing through a reduced endocochlear potential, while the paper reports an essentially normal potential and a local ionic-microenvironment mechanism. Check the entry states what the paper says.
- Name: the MONDO label title-cased, "Autosomal Recessive Nonsyndromic Hearing Loss 49"; DFNB49 and the MONDO exact synonym "MARVELD2 autosomal recessive nonsyndromic deafness" are kept as synonyms.
- ClinGen: the entry records a Definitive classification from the Hearing Loss expert panel, filed under the generic term MONDO:0019497 with autosomal recessive inheritance. CLAUDE.md allows this only when the entry maps that generic term in `mappings.mondo_mappings` with `skos:broadMatch` and binds the same mode of inheritance. Confirm both, that the quoted row is the MARVELD2 row, and that `just check-gene-validity` and `just list-gene-validity <ENTRY>` agree.
- Treatments (cochlear implant, habilitation, counselling, surveillance) are general hearing-loss management taken from the GeneReviews "Genetic Hearing Loss Overview" (PMID:20301607), which is not specific to this locus. Apply item 7 of the brief: keep a treatment only where a cited source reports it for this disease, or say plainly that it is general management.
- The absence of vestibular symptoms is recorded as a negative finding. Apply item 10 of the brief: a REFUTE item on a phenotype exports as a "NOT" annotation.
- Both prelingual and postlingual onset are bound; the postlingual case is one Ghanaian family.
- All cochlear mechanism steps come from mouse work (graded MODEL_ORGANISM or IN_VITRO, `directness: INDIRECT`), and the paracellular-permeability step is written as proposed. The mouse gene is bound as MGI:2446166.
- The MARVELD2 node binds GO:0005515 (protein binding) with DECREASED, added to satisfy the gene-activity-grounding gate. Check whether that term says what the source says, or whether a more specific molecular-function term fits.
- Genetics: a founder splice variant c.1331+2T>C and two missense variants noted as of uncertain significance; about ten families in six populations.
- Negative-existence claims to re-run: no Orphanet disorder for this locus; no GeneReviews chapter specific to it.

## Issue 22942

- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session calls it a false alarm: the heuristic read the locus name "DFNB67" as a second gene, while LHFPL5 is mentioned 56 times and both OMIM numbers (610265, 609427) are right. Re-run it, read the WARN yourself and report whether that explanation holds.
- Name: the MONDO label title-cased, "Autosomal Recessive Nonsyndromic Hearing Loss 67"; DFNB67 is kept as a synonym and no gene-related name was used.
- ClinGen: the entry records a Definitive classification from the Hearing Loss expert panel, whose record is filed under the generic term MONDO:0019497 with autosomal recessive inheritance. CLAUDE.md allows this only when the entry maps that generic term in `mappings.mondo_mappings` with `skos:broadMatch` and binds the same mode of inheritance in its own `inheritance` block. Confirm both, that the quoted row is the LHFPL5 row, and that `just check-gene-validity` and `just list-gene-validity <ENTRY>` agree.
- GeneReviews: there is no chapter for this locus. The "Genetic Hearing Loss Overview" (PMID:20301607) is tagged as a reference but was not used as a phenotype baseline.
- No treatments are recorded; the curating session found no primary DFNB67 source for a specific intervention. Check the cohort papers for any reported management (hearing aids, cochlear implantation) before leaving the section empty.
- Vestibular involvement differs between cohorts (areflexia and delayed walking in the Réunion founder cohort; not reported in Pakistani cohorts) and is consistent in mouse and cat models; the entry carries a HUMAN_MODEL_MISMATCH discussion for this.
- Most mechanism evidence is from mouse and cat, graded MODEL_ORGANISM with `directness: INDIRECT`. The branch adds no MGI or NCBIGene cache rows, so check whether the animal models bind their genes and, if they do, that each is in the model's own species namespace.
- Prevalence: no rate; rarity rests on a Tunisian figure of 1 in 129 families. Check how that record is typed.
- Counts for the pull-request description: the curating session reported about 44 evidence items and 62 verified snippets. Report the real numbers.
- The deep-research report's treatment and epidemiology statements rest on non-primary sources (NICE, LOVD, CDC) and were not used; Beurg 2024 (PMID:38194445) was added from it after reading the paper.
- Negative-existence claim to re-run: no Orphanet disorder specific to DFNB67.

## Issue 22947

- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session's explanation: TAP1 is the most-mentioned gene (42 mentions) and OMIM 604571 is present; TAP2, TAPBP and B2M appear because they cause the sibling forms. Re-run it, read the WARN yourself and report whether that explanation holds.
- Name: the MONDO label title-cased, "MHC Class I Deficiency 1" (MONDO:0971006). MONDO lists no synonyms; the entry's synonyms come from OMIM and MedGen (MHC1D1, bare lymphocyte syndrome type I) and from case-report titles (TAP1 deficiency). Check a cited source uses each.
- ClinGen: the cached record for TAP1 is Definitive, autosomal recessive, filed against the parent term MONDO:0011476, so the entry describes it in notes and leaves `gene_disease_validity` empty, as the sibling entry MHC_Class_I_Deficiency_2 does. Check this against the CLAUDE.md rule on which ClinGen records count for an entry.
- Several cohort figures (bronchiectasis 56%, cutaneous ulceration 58%, raised gamma-delta T cells, reduced IgM) come from cohorts pooling TAP1, TAP2, TAPBP and B2M patients. The entry labels them as pooled and assigns no frequency bands. Check each such statement says so, and that every cited paper's patients include TAP1 cases.
- Treatments: six are recorded, including systemic immunosuppression typed EXACERBATES. Check that link carries its own evidence and that the source reports worsening in this disease.
- The rubella-persistence and EBV-control nodes are proposed mechanisms resting on one or a few cases (`directness: INDIRECT`).
- The rubella-testing diagnosis is bound to NCIT:C217458 with the specific methods in prose; the curating session says no NCIT action term exists for them. Re-run that search.
- Left out on purpose: uveitis and glaucoma (the gene-specified ocular cases were TAP2), nasal polyposis (seen only in OMIM), chronic hepatitis B (one case, "possibly related"), and nasal septum perforation, for which the curating session says there is no HPO term. Re-run that HPO search with several phrasings.
- Animal model: the Tap1 knockout mouse, gene bound as MGI:98483.
- Other negative-existence claims to re-run: no Orphanet disorder specific to TAP1 deficiency (only the grouping ORDO:34592); no GeneReviews chapter.
