# Batch 4 check points

One block per entry. Each lists what the session that curated the entry raised about it. They are leads for the checking session to verify, not conclusions. Read only the block for your issue.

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
