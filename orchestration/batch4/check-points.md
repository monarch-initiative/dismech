# Batch 4 check points

One block per entry. Each lists what the session that curated the entry raised about it. They are leads for the checking session to verify, not conclusions. Read only the block for your issue.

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
