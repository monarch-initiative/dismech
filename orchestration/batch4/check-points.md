# Batch 4 check points

One block per entry. Each lists what the session that curated the entry raised about it. They are leads for the checking session to verify, not conclusions. Read only the block for your issue.

Orphanet rule for every entry (added 2026-12-23): do not run `just fetch-reference ORPHA:...` or any Orphanet rebuild, and do not add, cite or commit a new references_cache/ORPHA_*.md file. Upstream published a release (2026-12-14) that the repository's Orphanet parser does not read: a rebuilt record loses its definition, epidemiology and phenotype sections. This replaces any line below that says to try an ORPHA fetch. Orphanet records already in references_cache/ on main may still be cited. In your report, say whether an Orphanet record exists for the disease (from the OLS ordo search) and that it was not cited for this reason.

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

## Issue 22923

- Name: the entry uses the MONDO label title-cased, "PURA-Related Severe Neonatal Hypotonia-Seizures-Encephalopathy Syndrome Due To A Point Mutation", and lists "PURA syndrome" as the first synonym. The curating session's reason: MONDO attaches "PURA syndrome" to both this term and its parent, and papers often use it to include 5q31.3 deletions, so it would be broader than this entry. The GeneReviews chapter is titled "PURA-Related Neurodevelopmental Disorders" (PMID:28448108). Apply item 12 of the brief and the scope rule in the entry-naming skill, and decide which name the entry should carry.
- Scope: intragenic sequence variants only. The 5q31.3 deletion form is a differential and has its own stub, which must stay untouched. The entry notes that the MONDO label's "point mutation" is narrower than the variant classes that cause the disease; check that is worded as a fact for curators and that nothing was filed upstream.
- GeneReviews: the chapter is tagged and used. Item 1 of the brief applies in full: list every feature the chapter counts and check each is in the entry or left out with a reason. Check each frequency band against a stated count (the curating session mentions nystagmus at 14% and short stature).
- Mechanism: haploinsufficiency is written as proposed. The edges from the brain-development node to the three core phenotypes are described as general gene-to-disease causation with `directness: INDIRECT`; a dominant-negative hypothesis is in a KNOWLEDGE_GAP. Apply item 6 of the brief to each edge: does a source propose it, and does the evidence cover both ends? 24 of 27 phenotypes have no causal edge.
- The PURA node binds GO:0003697 (single-stranded DNA binding), added for the gene-activity-grounding gate. Check it says what the source says.
- Genetics: variants are almost always de novo, with rare parental mosaicism. Check how mosaicism is recorded; the somatic-mosaicism skill says parental mosaicism must not be encoded as a mosaic disorder.
- Statements to check against their sources: the intragenic form making up about 93% of PURA-related disorders; epilepsy that is often drug-resistant; most individuals being non-verbal.
- ClinGen: the cached PURA record is Definitive, autosomal dominant, filed under MONDO:0100038 (complex neurodevelopmental disorder), so it is described in gene notes and `gene_disease_validity` is left empty. Check this against the CLAUDE.md rule on which ClinGen records count.
- Orphanet: the curating session found ORPHA:438216 (cross-referenced from the MONDO term) but could not cache it, so it is not cited. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:438216` once and report the result.
- The deep-research report's own validation found four of its six quotes unsupported, and it offered a prevalence figure taken from Wikipedia; the curating session says none of this is in the entry.

## Issue 22924

- Deep research: the branch carries the report research/CHAMP1-Related_Neurodevelopmental_Disorder-deep-research-claude_code.md but no .citations.md sidecar; the run recorded `citation_count: 0`. Do not create one; say in your report whether `just check-unsuccessful-research` and `just preflight-dr` accept the report as it is. `just preflight-dr` returned WARN; the curating session says the "rival genes" were database tokens (NCBI, CDC, GO, GTR) and CHAMP1 has 70 mentions. Re-run it and report whether that holds.
- Name: "CHAMP1-Related Neurodevelopmental Disorder", which the curating session found as a MONDO exact synonym. The current MONDO label is "neurodevelopmental disorder with hypotonia, impaired language, and dysmorphic features" (NEDHILD), and the older numbered label (intellectual disability, autosomal dominant 40) is a synonym; both are kept as synonyms. Confirm the MONDO record and apply item 12 of the brief.
- Scope: the 13q34 whole-gene deletion form and a rare missense form with epilepsy are described as context and not modelled as subtypes.
- The main cohort paper is Garrity 2021 (PMID:34021018; 14 new patients, 32 pooled). The curating session says every feature at 10% or more is in the entry. Verify that, and check each frequency band against a count the quoted text states, including which denominator (14 or 32) it uses.
- Several snippets are table rows (the table-sign-cells gate compared five). Re-copy each from the cached reference cell by cell.
- Leukaemia is recorded as VERY_RARE with the authors' caveat that it may be somatic or unrelated. Check the band against the stated count and that the caveat is visible.
- 21 of 28 phenotypes have no causal edge; the mechanism chain covers chromosome segregation, neural-progenitor division and a homologous-recombination arm, with a KNOWLEDGE_GAP for the rest. No `functional_impact_category` is set because haploinsufficiency versus a dominant-negative or gain-of-function effect is unresolved.
- ClinGen: the cached CHAMP1 record is Definitive, autosomal dominant, filed under MONDO:0100038 (a panel grouping term), so it is described in gene notes and `gene_disease_validity` is left empty. Check this against the CLAUDE.md rule on which ClinGen records count.
- Orphanet: the curating session found ORPHA:692193 but it is not cited. Check the entry says nothing false about Orphanet; try `just fetch-reference ORPHA:692193` once and report the result.
- Treatment: symptomatic antiseizure medication only; check a cited source reports it for this disease. The mouse gene is bound as MGI:1196398.
- Negative-existence claim to re-run: no GeneReviews chapter.

## Issue 22925

- GeneReviews: this entry has a chapter, "HIST1H1E Syndrome" (PMID:33270410), tagged and used. Item 1 of the brief applies in full: list every feature the chapter counts and check each is in the entry or left out with a reason.
- Name: the entry keeps the MONDO label and OMIM title, "Rahman Syndrome", and lists the GeneReviews title, which uses the gene's former symbol, as a synonym. Apply item 12 of the brief and decide which name the entry-naming skill calls for.
- Deep research: the branch carries the report research/Rahman_Syndrome-deep-research-claude_code.md but no .citations.md sidecar; the run recorded `citation_count: 0`. Do not create one; say in your report whether `just check-unsuccessful-research` and `just preflight-dr` accept the report as it is.
- The cardiac phenotype carries a REFUTE item from a 2025 reanalysis (PMID:40241305). Apply item 10 of the brief: a REFUTE item on a phenotype exports as a "NOT" annotation.
- Overgrowth is modelled as variable and not defining, because cohorts disagree. Check each statement against its source, and that the disease is kept apart from Tatton-Brown-Rahman syndrome (DNMT3A), which appears as a differential.
- 23 of 25 phenotypes have no causal edge; the route from the chromatin defect to individual features is a KNOWLEDGE_GAP. No `functional_impact_category` is set; the curating session says the sources describe an aberrant function and not a clean loss of function or dominant-negative effect.
- Mechanism chain to check step by step against its sources: C-terminal frameshift, escape from nonsense-mediated decay because the gene has no introns, a stable protein with reduced charge, disrupted chromatin compaction, genome-wide hypomethylation and accelerated senescence.
- Hypothyroidism is bound to HP:0000821; the deep-research report had suggested the narrower HP:0000851 (congenital hypothyroidism). Check which the source supports.
- ClinGen: the cached H1-4 record is Definitive, autosomal dominant, filed against MONDO:0000508 (syndromic intellectual disability), so it is described in gene notes and `gene_disease_validity` is left empty. Check this against the CLAUDE.md rule on which ClinGen records count.
- Orphanet: the curating session found ORPHA:642763, could not cache it, and says it recorded it in notes as a lead. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:642763` once and report the result.
- Treatments are supportive only, and diagnosis includes a methylation episignature. Check a cited source reports each for this disease. No animal models are recorded.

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

## Issue 22927

- Completeness is the main issue. The entry binds six phenotypes. Hypotonia (which is in the disease name), seizures, microcephaly, feeding difficulty and brain-MRI findings are described in notes only, because the curating session could quote them from no accessible text: the cohort paper (PMID:34314705) was cached as an abstract, and it reports that the PMC full text was refused. Try `just fetch-reference PMID:34314705 --force` once. If full text arrives, bind what it counts. If it does not, keep the features out of the phenotype list, check the notes state only what a cited source says, consider a `full_text_request` on the relevant evidence item (see CLAUDE.md), and say plainly in your report and draft description that the phenotype list is incomplete and why.
- Name: the MONDO label title-cased, which equals the OMIM 619556 title; IDDHISD is the only synonym (from PMID:41311105).
- Only three references are cited (PMID:34314705, 41311105, 41013606). Check each is about TNPO2 patients or TNPO2 models.
- Two phenotypes are bound to coarse terms (dysmorphic facies, ophthalmologic abnormality). Check each carries a `coarse_binding_basis` that fits, and that the abstract really gives no finer feature.
- Mechanism: transportin-2 nuclear import altered in a dosage-sensitive, domain-dependent way, with both loss and gain reported as harmful; no `functional_impact_category` is set. The edges from neuronal dysfunction to the cognitive and speech features are inferred from Drosophila (`directness: INDIRECT`).
- Models are Drosophila and C. elegans, with three model-mechanism links; genes are bound in the FB and WB namespaces. Check each binding with `just check-gene-namespaces-online <ENTRY>`.
- The deep-research report says its own phenotype counts and variant table came from a generated summary of a web page, and one quote it attributed to PMID:34314705 failed its validation. Nothing from those may be in the entry.
- Orphanet: MONDO:0859197 has no Orphanet cross-reference. The curating session noticed ORDO:371364 (hypotonia-speech impairment-severe cognitive delay syndrome) as a possible match and did not cite it. Check the entry does not equate the two.
- Negative-existence claims to re-run: no ClinGen record for TNPO2; no GeneReviews chapter.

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

## Issue 22930

- Name: the entry is named "MAST1-Related Mega-Corpus-Callosum Syndrome", following literature use (for example the title of PMID:37758169); the MONDO and OMIM label (mega-corpus-callosum syndrome with cerebellar hypoplasia and cortical malformations) and MCCCHCM are kept as synonyms. Apply item 12 of the brief: count title use with an E-utilities search and decide whether the name is established; if it is not, rename as the brief describes.
- About 14 reported individuals; the founding cohort has six (PMID:30449657). Frequencies come from Yi 2024, pooled across the wider MAST1 spectrum, and the curating session says the descriptions flag this. Check each band against a stated count and that the pooled denominator is visible.
- 2 of 17 phenotypes have a causal edge; the rest, including cortical malformation, are attached to a KNOWLEDGE_GAP.
- Mechanism: a dominant-negative effect depleting MAST1, MAST2 and MAST3 is described as established for the in-frame DUF1908 deletions (mouse-modelled); for the recurrent G517S missense variant the mechanism is described as less certain. Check each claim is attributed to its source, and the statement that the effect is independent of the PI3K/AKT/mTOR pathway.
- Treatment: recombinant growth hormone for short stature is the only one recorded. Check the source reports it for a patient with this disease and what outcome it states.
- Left out on purpose: microcephaly and autism from the wider MAST1 spectrum, as not part of the mega-corpus-callosum presentation. Check the sources support that scope.
- The entry notes that the MONDO label is narrower than the phenotype (cerebellar hypoplasia is not obligate). Check it is worded as a fact for curators and that nothing was filed upstream.
- Negative-existence claims to re-run: no ClinGen record for MAST1; no Orphanet disorder; no GeneReviews chapter.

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

## Issue 22934

- Name: the entry is named "DRAM2-Related Cone-Rod Dystrophy". The curating session found "DRAM2 cone-rod dystrophy" as a MONDO exact synonym; the MONDO label (cone-rod dystrophy 21) is kept as a synonym. Apply item 12 of the brief: decide whether the "-Related" form itself is established or was coined from the synonym, and rename if the skill calls for it.
- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session calls it benign: DRAM2 has 68 mentions and OMIM 616502 is present; "CORD21" is the disease abbreviation and OMIM 613360 is the gene's own number. Re-run it and report whether that holds.
- The main source is a 25-patient review (PMID:35806404); the curating session says every feature at 10% or more is in the entry. Verify that and check each frequency band against a stated count.
- DRAM2's molecular function is described as unknown or disputed, so no molecular-function term is bound and the gene is not attached to a pathophysiology node. Check the sources support that, and report what `just check-gene-activity-grounding` and `just subtype-usage-audit <ENTRY>` print.
- The mechanism (adaptor-protein trafficking and lysosomal enzymes CTSD, PPT1 and NPC2) comes from the full text of PMID:38964324 and rests mainly on patient iPSC-derived retinal cells. Check the cached reference holds that text and each quote is graded IN_VITRO.
- Two mouse knockout models disagree (mild degeneration versus none) and neither reproduces the visual loss. Check how each link is typed, that a failing model has `limitations` and evidence, and the mouse gene bindings.
- No treatments are recorded; immunosuppression given to one patient for a mistaken diagnosis of autoimmune retinopathy was excluded.
- Genotype and severity: non-null alleles are said to give milder, later-onset disease. Check the source states this.
- For the orchestrator, not for you to act on: the curating session says kb/groupings/Cone_and_Cone-Rod_Dystrophies.yaml already names this disease as a gap. Do not edit the grouping; say in your report whether the entry meets its membership criteria.
- Negative-existence claims to re-run: no ClinGen record for DRAM2; no Orphanet disorder specific to this locus (only the generic ORPHA:1872); no GeneReviews chapter.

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

## Issue 22937

- Name: the MONDO label title-cased, "Autosomal Dominant Nonsyndromic Hearing Loss 5"; DFNA5 is kept as a synonym.
- ClinGen: the entry records a Definitive classification from the Hearing Loss expert panel, filed under the generic term MONDO:0019497 with autosomal dominant inheritance. CLAUDE.md allows this only when the entry maps that generic term in `mappings.mondo_mappings` with `skos:broadMatch` and binds the same mode of inheritance. Confirm both, that the quoted row is the GSDME row, and that `just check-gene-validity` and `just list-gene-validity <ENTRY>` agree.
- Mechanism: every pathogenic variant is said to cause skipping of exon 8, giving a truncated gasdermin E that has lost its autoinhibition and kills hair cells. This is recorded as a germline gain of function. Check the "all variants" wording against what the sources state, and that the gain-of-function typing is the sources' own.
- Knockout mice hear normally; the mouse gene is bound as MGI:1889850. Check how that model's link is typed and that it is cited for what it shows.
- The steps from cell death to spiral-ganglion loss and to the audiometric pattern rest largely on mouse and cell work (MODEL_ORGANISM or IN_VITRO, `directness: INDIRECT`), with one human temporal-bone report (Nadol 2015) for hair-cell and ganglion loss.
- Treatments: cochlear implantation (from Nadol 2015) and experimental disulfiram and dimethyl fumarate (Xiao 2024). Check the first is reported for this disease, and that the experimental record is clearly preclinical with the right `evidence_source`. Hearing aids were left out for lack of a DFNA5-specific source.
- Only progressive sensorineural hearing loss has a causal edge; the high-frequency, bilateral and postlingual facets do not.
- GSDME's role in cancer was left out as out of scope.
- The deep-research report said most of its abstract content was paraphrased, and three of its citations were unresolved; the curating session says none was used.
- For the orchestrator, not for you to act on: the curating session says the entry fits the Autosomal_Dominant_Nonsyndromic_Hearing_Loss grouping but is not listed there. Do not edit the grouping; say in your report whether you agree.
- Negative-existence claims to re-run: no Orphanet disorder specific to this locus; no GeneReviews chapter specific to it.

## Issue 22938

- Scope and subtypes: MONDO:0010987 covers both the DFNB8 and DFNB10 loci, which MONDO lists as narrow synonyms, so the entry is one disease with DFNB8 (childhood-onset, progressive) and DFNB10 (congenital, profound) under `has_subtypes`. Confirm the MONDO record, that every `subtype:` reference resolves, and that the features differing between the two are stratified. The curating session says the DFNB10 source is abstract-only.
- Name: the MONDO label title-cased, "Autosomal Recessive Nonsyndromic Hearing Loss 8"; DFNB8, DFNB10 and NRSD8 are kept as synonyms.
- ClinGen: the entry records a Definitive classification from the Hearing Loss expert panel, filed under the generic term MONDO:0019497 with autosomal recessive inheritance. CLAUDE.md allows this only when the entry maps that generic term in `mappings.mondo_mappings` with `skos:broadMatch` and binds the same mode of inheritance. Confirm both, that the quoted row is the TMPRSS3 row, and that `just check-gene-validity` and `just list-gene-validity <ENTRY>` agree.
- Mechanism: loss of the protease's autocatalytic activation, hair-cell apoptosis at the onset of hearing with reduced BK channels, and spiral-ganglion dysfunction. Which cochlear substrate matters (ENaC, BK channels or proneurotrophins) is recorded as a KNOWLEDGE_GAP, and the ENaC account as proposed and contested. Check each step is attributed to its source and graded by the evidence the quote describes.
- The mouse shows vestibular involvement that patients do not; the entry carries a HUMAN_MODEL_MISMATCH discussion.
- Treatments: cochlear implantation, bound to the surgical action with the device as a qualifier, and genetic counselling. Run `just check-qualifier-terms-online <ENTRY>` for the qualifier terms. Check the implantation outcome statement ("mostly good") against its source. AAV gene therapy in mice is recorded under animal models, not as a treatment.
- Prevalence: a "1-12% of genetic hearing loss" contribution is recorded with `measure_type: UNKNOWN`. Check that typing and the source; a share of cases is not a population prevalence.
- Three nodes conform to the sensorineural_hair_cell_loss module; run `just check-conformance-content <ENTRY>` and report what it prints.
- Variants include a beta-satellite insertion; check its description against the source.
- Negative-existence claims to re-run: no Orphanet disorder for TMPRSS3 hearing loss; no GeneReviews chapter specific to this locus (only the general "Genetic Hearing Loss Overview", PMID:20301607).

## Issue 22939

- Name: the entry keeps the MONDO label title-cased, "Autosomal Recessive Nonsyndromic Hearing Loss 16", and lists the GeneReviews chapter title "STRC-Related Autosomal Recessive Hearing Loss" as a synonym. The entry-naming skill treats a GeneReviews title as establishing a gene-related name. Apply item 12 of the brief and decide which name the skill calls for; the curating session chose the label to match the other numbered hearing-loss loci in the knowledge base.
- GeneReviews: this entry has a chapter (PMID:38109326), tagged and used. Item 1 of the brief applies in full: list every feature the chapter counts and check each is in the entry or left out with a reason.
- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session says STRC is mentioned 60 times and OMIM 603720 is right, and the WARN comes from the locus name "DFNB16". Re-run it and report whether that holds. The report also wrote HGNC:33915 (the STRCP1 pseudogene) beside STRC; check the entry binds STRC itself.
- ClinGen: the entry records a Definitive classification from the Hearing Loss expert panel, filed under the generic term MONDO:0019497 with autosomal recessive inheritance. CLAUDE.md allows this only when the entry maps that generic term in `mappings.mondo_mappings` with `skos:broadMatch` and binds the same mode of inheritance. Confirm both, that the quoted row is the STRC row, and that `just check-gene-validity` and `just list-gene-validity <ENTRY>` agree.
- The outer-hair-cell mechanism chain comes from mouse work (MODEL_ORGANISM, `directness: INDIRECT`). The mouse loses hearing progressively after birth and more severely than the human congenital mild-to-moderate loss; the entry records this in the model's limitations and in a HUMAN_MODEL_MISMATCH discussion. The mouse gene is bound as MGI:2153816.
- Vestibular involvement (episodic vertigo in 39% of one cohort) is described as debated; mouse balance is normal and some cohorts are negative. Check the wording and the frequency against the quoted count.
- The STRC node binds GO:0005198 (structural molecule activity).
- Left out on purpose: a high-frequency audiometric configuration, LOINC audiometry codes, cochlear implantation as a primary treatment (hearing aids are first-line), and the CATSPER2 deafness-infertility contiguous deletion, which appears only as a differential.
- Statements to check against their sources: STRC as the second most common cause after GJB2; most alleles being copy-number deletions arising through the STRCP1 pseudogene.
- Negative-existence claim to re-run: no Orphanet disorder for this locus.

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

## Issue 22943

- Name: the entry is named "CYP11A1 Deficiency", not the long MONDO label (two descriptions joined by "OR"), which is kept as a synonym. The curating session based the name on recurring literature use (PMID:39304217, PMID:39457196) and on MONDO exact synonyms such as "P450scc deficiency". Apply item 12 of the brief: count title use with an E-utilities search and decide whether the name is established; if it is not, rename as the brief describes.
- Subtypes: Classic and Non-classic are recorded under `has_subtypes`, defined from PMID:31917682. Check the source defines them, that every `subtype:` reference resolves, and that features differing between the two (genital phenotype, salt-wasting, age at onset) are stratified.
- The two main cohorts are PMID:42340003 (22 patients with the R451W variant) and PMID:30620006 (19 patients). Check every frequency band against a count the quoted sentence states, and which cohort it comes from.
- 21 phenotypes, 21 causal edges; seven laboratory-readout phenotypes have no causal edge. Two steps are sourced as proposed or inferred: the edge from testicular adrenal rest tumours to ACTH, and the two-hit cell-death mechanism. Check both are worded as such.
- Animal model: the Cyp11a1-null mouse (MGI:88582) reproduces the severe form only, with adrenal lipid accumulation where human adrenals are small; the entry records this as a limitation.
- The CYP11A1 gene sits on the enzyme-activity node; it was moved there to satisfy the gene-activity-grounding gate. Check the molecular-function term says what the source says.
- Left out on purpose: clitoromegaly and hypospadias (scattered reports without cohort counts), adrenal calcification (seen only in a secondary database), per-variant activity percentages, and Cyp11a1's roles in immune cells.
- Treatments: check each (steroid replacement and any other) is reported for this disease by a cited source.
- The entry contrasts the disease with STAR-related lipoid congenital adrenal hyperplasia (small versus enlarged adrenals). Check a cited source makes that comparison.
- Orphanet: the curating session found ORPHA:168558 and ORPHA:289548 but could not cache them, so neither is cited. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:168558` once and report the result.
- Negative-existence claims to re-run: no ClinGen record for CYP11A1; no GeneReviews chapter.

## Issue 22944

- Name: the MONDO label title-cased, "Mitochondrial Complex I Deficiency, Nuclear Type 25"; MC1DN25 and "NDUFB3-related mitochondrial disease" (from Alston 2016) are kept as synonyms.
- ClinGen: the cached NDUFB3 record is Definitive, autosomal recessive, filed against the broad term MONDO:0044970 (mitochondrial disease). The entry leaves `gene_disease_validity` empty but quotes that record as evidence. Check where the quote is attached and that the claim it supports is one the row actually makes for this entry; check against the CLAUDE.md rule on which ClinGen records count.
- Pulmonary hypertension (2 of 10 patients) is described in the progression text and not bound as a phenotype; the curating session says the only HPO match, pulmonary arterial hypertension, is narrower than the source. Re-run that HPO search with several phrasings (the dismech-terms skill names a broader term for raised pulmonary artery pressure) and bind the phenotype if a term fits the source.
- About 13 patients in four reports, nearly all with the recurrent p.Trp22Arg variant, typed PARTIAL_LOSS_OF_FUNCTION; p.Gly70* is the truncating allele. Check each frequency band against a stated count.
- The NDUFB3 node binds GO:0005198 (structural molecule activity) with DECREASED, added for the gene-activity-grounding gate. Check it says what the source says.
- The facial phenotypes have no causal edge and sit under a KNOWLEDGE_GAP; the wide range of severity for one allele is an OPEN_QUESTION discussion.
- No animal model exists; functional evidence is cellular (patient-fibroblast complementation and a knockout cell line). Check how those are recorded.
- Treatments: supportive care and growth hormone. Check a cited source reports each for this disease.
- The pathophysiology declares four module `conforms_to` links; run `just check-conformance-content <ENTRY>` and report what it prints.
- For the orchestrator, not for you to act on: the curating session says the entry meets the membership criterion of kb/groupings/Mitochondrial_Complex_I_Deficiency.yaml but is not listed there. Do not edit the grouping; say in your report whether you agree.
- Negative-existence claims to re-run: no Orphanet disorder; no GeneReviews chapter for this locus.

## Issue 22945

- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session's explanation: POLRMT is the most-mentioned gene (35 mentions) and OMIM 619743 is present; TFB2M, TFAM and TEFM appear because they are POLRMT's transcription partners. Re-run it and report whether that holds.
- Name: the MONDO label and OMIM title, "Combined Oxidative Phosphorylation Deficiency 55"; "POLRMT-Related Mitochondrial Disease" is a synonym taken from the title of PMID:40583167. Apply item 12 of the brief.
- 31 phenotypes and 70 evidence items rest on four references (PMID:33602924, 40583167, 42484376, 43080681), with about 14 patients in 12 families. Frequencies are set only from the founding cohort of eight. Check every band against a count the quoted sentence states.
- Both recessive and dominant inheritance are recorded, in two inheritance blocks. No `functional_impact_category` is set; a dominant-negative effect for p.Gly881_Lys883del is described as a proposal.
- Left out on purpose: a stroke-like episode in a patient who also carried the m.3243A>G variant, and one patient's brain malformations that the authors flag as possibly unrelated.
- PMID:43080681 reports a different presentation of biallelic POLRMT variants (congenital sideroblastic anaemia). The entry mentions it without curating it. Check that what this paper is cited for in the entry is about this disease.
- Statement to check against its source: mitochondrial DNA copy number is normal, which separates the mechanism from POLG disease.
- Two mouse models are linked; check each gene binding and what each model shows. No treatments are recorded (none reported).
- The pathophysiology conforms to `primary_oxphos_deficiency#OXPHOS Complex Deficiency`.
- For the orchestrator, not for you to act on: the curating session says the entry belongs in kb/groupings/Combined_Oxidative_Phosphorylation_Deficiencies.yaml. Do not edit the grouping; say in your report whether you agree.
- Negative-existence claims to re-run: no ClinGen record for POLRMT; no Orphanet disorder; no GeneReviews chapter.

## Issue 22946

- Deep research: the branch carries the report research/GCGR-Related_Hyperglucagonemia-deep-research-claude_code.md but no .citations.md sidecar; the run recorded `citation_count: 0`. Do not create one; say in your report whether `just check-unsuccessful-research` and `just preflight-dr` accept the report as it is. `just preflight-dr` returned WARN; the curating session says GCGR has 42 mentions and OMIM 619290 matches, and MEN1 (11 mentions) appears as a differential and as a proposed somatic second hit. Re-run it and report whether that holds.
- Name: the MONDO label title-cased, "GCGR-Related Hyperglucagonemia" (MONDO:0018582); Mahvash disease, MVAH, GCHN and glucagon cell adenomatosis are kept as synonyms. Confirm the MONDO label and check a cited source uses each synonym.
- Scope: a germline recessive disorder; the pancreatic neuroendocrine tumours are recorded as phenotypes and complications, not as a separate cancer entry. A somatic MEN1 second hit is described as proposed. If any node carries a somatic `genetic_context`, read the cancer cell-of-origin section of CLAUDE.md and report what `just check-cancer-origin <ENTRY>` prints.
- Whether carriers of one variant are affected is recorded as a KNOWLEDGE_GAP, not as a subtype or a second inheritance mode.
- Three mechanism steps are written as proposals: the amino-acid trophic drive on alpha cells, the loss of feedback, and the MEN1 second hit. Check each is worded and graded as its source states; the mechanism of hypoglycaemia in patients is described as uncertain.
- Raised amino acids are bound to the generic HP:0003112; the curating session says HPO has no term for the glucogenic-amino-acid pattern. Re-run that search with several phrasings, and check whether the binding needs a `coarse_binding_basis`.
- Seven clinical phenotypes (abdominal pain, pancreatitis, pancreatic cysts, diarrhoea, diabetes, hypercalcaemia, portal hypertension) have no causal edge. Check each is reported in patients with this disease, and how often.
- Treatments: octreotide, pancreatectomy, liver transplantation and diet. Check each is reported for this disease by a cited source. Sunitinib, everolimus and peptide receptor radionuclide therapy were left out because the sources say benefit is not established; apply item 7 of the brief if a source reports any of them as tried and failing.
- Fewer than 20 published cases; check every frequency band against a stated count. The mouse gene is bound as MGI:99572.
- Orphanet: the curating session found ORPHA:438274 and did not cite it. Follow the Orphanet rule in the brief; check the entry says nothing false about Orphanet and carries no note about hosts or tools.
- Negative-existence claims to re-run: no ClinGen record for GCGR; no GeneReviews chapter.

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

## Issue 22948

- Name: the entry is named "LACC1-Related Juvenile Arthritis". The papers the curating session cites for it (PMID:33718577, PMID:43199064) use "LACC1-associated juvenile arthritis"; the MONDO and OMIM label is "juvenile arthritis due to defect in LACC1". Apply item 12 of the brief: decide whether the "-Related" form itself is established or was coined, and rename if the skill calls for it.
- Deep research: the branch carries the report research/LACC1-Related_Juvenile_Arthritis-deep-research-claude_code.md but no .citations.md sidecar; the run recorded `citation_count: 0`. Do not create one; say in your report whether `just check-unsuccessful-research` and `just preflight-dr` accept the report as it is. `just preflight-dr` returned WARN; the curating session says the flagged second gene, FAMIN, is an alias of LACC1. Re-run it and report whether that holds.
- The disease is deliberately not split by clinical arthritis category (systemic, polyarticular, oligoarticular, enthesitis-related), because the same variants give each presentation. Check a source supports that.
- The main source is a pooled review of 43 patients (Al-Mayouf); the curating session says every feature at 10% or more is in the entry. Verify that and check each frequency band against a stated count.
- Mechanism: the effector pathway from macrophage LACC1 loss to arthritis is unsettled, and the cited groups disagree (inflammasome and reactive oxygen species; autophagy and metabolism; nitric-oxide synthase and polyamines; IL-17 in mice; IL-6 and type I interferon in patients). It is carried as a KNOWLEDGE_GAP. Most mechanism nodes rest on cell, mouse or common-variant work. Apply item 4 of the brief with care: studies of the common LACC1 variants linked to Crohn disease or leprosy are not studies of this disease, so check what each is cited for and how it is graded.
- Treatments: methotrexate, corticosteroids, tocilizumab and a JAK inhibitor. Check each is reported for LACC1 patients. The entry says disease is often refractory to standard therapy; apply item 7 of the brief to any treatment a source reports as failing.
- 10 of 15 phenotypes have no causal edge.
- Notes name two papers (PMID:29717096, PMID:31811059) as leads because their cached records have no quotable abstract. Apply item 9 of the brief to those notes.
- The mouse gene is bound as MGI:2445077.
- Negative-existence claims to re-run: no ClinGen record for LACC1; no Orphanet disorder specific to LACC1 (the curating session says the broad systemic juvenile idiopathic arthritis record ORPHA:85414 lists the gene); no GeneReviews chapter.

## Issue 22949

- Name: the MONDO label, written "Spondyloepimetaphyseal Dysplasia with Multiple Dislocations" with a lower-case "with", and the entry file uses the same casing. Other entries in this batch title-case every word. Apply the casing rule in the entry-naming skill; if the name or file must change, follow the rename steps in item 12 of the brief. Synonyms include SEMDJL2 and the leptodactylic and Hall type names.
- Inheritance: autosomal dominant with a rarer recessive form, modelled as inheritance blocks and not as subtypes. No `functional_impact_category` is set on the lesion node, because the dominant alleles are described as keeping the motor active past anaphase onset and the recessive allele as reducing its activity. Check each statement against its source (the anaphase mechanism comes from PMID:35730929).
- 29 phenotypes; 19 secondary radiographic, airway and neurological features have no causal edge. There are 11 downstream edges and 5 sequela edges; check every edge of both kinds carries its own evidence.
- The route to joint laxity and dislocations (reduced sulfated proteoglycan) is described as proposed and carried as a KNOWLEDGE_GAP.
- Orphanet: the curating session found ORPHA:93360, could not cache it, and says it recorded it under `external_assertions` without citing it. Check that slot is used correctly and the record asserts nothing a cached source does not support; try `just fetch-reference ORPHA:93360` once and report the result.
- Left out on purpose: PMID:30358852 on modifiers in the Afrikaner population, which the curating session says concerns the recessive Beighton type and not this disease. Check that reading.
- The mouse gene is bound as MGI:109233.
- Treatments: check each is reported for this disease by a cited source, and that the airway complications the entry lists have a source.
- Negative-existence claims to re-run: no ClinGen record for KIF22; no GeneReviews chapter.

## Issue 22950

- Deep research: `just preflight-dr` returned WARN, not PASS. The curating session attributes it to the missing local HGNC build and to "CLSD" (the disease abbreviation) being counted as a second gene; SEC23A has 66 mentions and OMIM 607812 matches. Re-run it and report whether that holds. The report's own reference validation recorded a confabulation rate of 0.128; report what its frontmatter lists as unresolved or unsupported, and confirm nothing from those is in the entry.
- Name: the MONDO label title-cased, "Craniolenticulosutural Dysplasia"; Boyadjiev-Jabs syndrome and CLSD are kept as synonyms.
- Frequencies come from a nine-patient genotype-phenotype table in PMID:38275611, and three features (large late-closing fontanel, hypertelorism, frontal bossing) are OBLIGATE at 9 of 9. Re-copy every table-row snippet from the cached reference cell by cell, check each band against the stated count, and check the small denominator is visible.
- Two inheritance blocks: autosomal recessive, and an autosomal dominant form whose dominant-negative mechanism rests on single families and is written as proposed. Check the wording against the sources.
- The ER-stress node is a contributory mechanism proposed in the background discussion of PMID:38275611, not shown in patient cells. Check its evidence carries the right `quote_role` and the node does not state it as fact.
- 4 of 23 phenotypes have a causal edge; the curating session found no source proposing a mechanism for the other dysmorphic features.
- Models: one zebrafish model and one patient-fibroblast model. A zebrafish line with a creb3l2 mutation was deliberately excluded; check the zebrafish model that is included carries a sec23a lesion and its gene is bound in ZFIN.
- Left out on purpose: a Lebanese case with SEC23A p.Met400Ile plus a MAN1B1 variant, which the curating session says is covered in the MAN1B1 entry. Six variants are recorded.
- No treatments are recorded (no disease-specific therapy reported). Check the case reports for cataract surgery or other management actually given.
- Two differentials (SEC24D and ARCN1 disorders): check a cited source makes each comparison and the MONDO terms match its wording.
- Orphanet: the curating session found ORDO:50814 but could not cache it, so it is not cited. Check the entry says nothing false about Orphanet and carries no note about hosts or tools; try `just fetch-reference ORPHA:50814` once and report the result.
- Negative-existence claims to re-run: no ClinGen record for SEC23A; no GeneReviews chapter.

## Issue 22951

- Deep research: `just preflight-dr` returned PASS when the report was generated (EIF4A3 31 mentions; OMIM 268305). The report has one unresolved reference, DOI:10.1111/cge.13169, which the curating session says is the paper cited in the entry as PMID:29112243; verify that identity. The report states a specific missense residue and a percentage reduction in induced neural crest cells, taken from full text the curating session could not read; confirm neither is in the entry.
- Name: the entry is named "Richieri-Costa-Pereira Syndrome", the spelling used in paper titles and by OMIM 268305. The MONDO:0009998 label is "Richieri Costa-Pereira syndrome", kept as a synonym, and the file name follows the MONDO spelling. The curating session thinks the MONDO label splits the compound surname wrongly; it filed nothing. Check the name against the entry-naming skill and say whether the entry name and the file name should differ.
- Genetics: the causal lesion is a noncoding repeat expansion in the EIF4A3 5' UTR; one atypical patient is a compound heterozygote with a missense variant. `functional_impact_category` is LOSS_OF_FUNCTION, following the wording of PMID:28334780, although the mechanism is reduced expression. Use the `noncoding-variant-impact` skill and check that the physical alteration, the expression consequence and the functional category are each recorded where that skill puts them, and that the category is what the sources support.
- A difference in severity between 14-repeat and 16-repeat alleles is recorded in the variant description as a reported hypothesis. Check the wording against its source.
- Two gates failed at first and were fixed by the curating session. Title snippets were rewritten to sentences from the abstract body: check that each rewritten snippet supports its claim. The causal gene was moved onto the node carrying its RNA helicase function to satisfy gene-activity grounding: check that this node is the right home for the gene and that the molecular function term fits.
- 6 pathophysiology nodes with 15 causal edges; 19 phenotypes, 3 with a frequency band, 9 without a causal edge. The mechanisms of the limb defects and the short stature are in a KNOWLEDGE_GAP. The neural crest and cortical neurogenesis nodes rest on zebrafish, mouse and patient-derived cell work: check `evidence_source`, `directness` and `quote_role` sentence by sentence.
- Models: zebrafish and mouse animal models, and two patient-derived cell models (neural crest cells and cortical organoids). The animal models are named only "Zebrafish" and "Mouse". Check that each has a stable descriptive name, that genes are bound in the model's own species (ZFIN, MGI) where the source identifies them, and that each link's relationship, scale and limitations match what the paper measured.
- Most clinical papers come from one Brazilian group, and counts are attributed per paper. Check that frequency bands match stated counts and that the same patients are not counted twice across papers.
- One treatment (craniofacial surgery and orthodontic care). Check that a cited source reports it for these patients.
- Two differentials, Nager acrofacial dysostosis (MONDO:0007943) and cerebrocostomandibular syndrome (MONDO:0007301), from PMID:25865758. Check that the source makes each comparison and that the MONDO terms match its wording. The existing Cerebrocostomandibular_Syndrome entry was not edited and must not be.
- Orphanet: ORDO has ORPHA:3102. It is not cached or cited. Check the entry says nothing false about Orphanet and carries no note about hosts or tools.
- Negative-existence claims to re-run: no ClinGen record for EIF4A3; no GeneReviews chapter.
