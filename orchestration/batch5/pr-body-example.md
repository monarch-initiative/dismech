<!-- Example of a pull-request description for a checked entry. Copy the structure and the tone, not the content. -->

Autosomal recessive nonsyndromic hearing loss 49 (DFNB49) is a bilateral sensorineural hearing loss caused by loss-of-function variants in both copies of MARVELD2. MARVELD2 encodes tricellulin, the protein of the tight junctions where three epithelial cells of the inner ear meet. Without it those junctions fail, the ionic environment around the cochlear hair cells changes, and the hair cells degenerate. The disease has been reported in Pakistani, Central European Roma, Iranian, Han Chinese and Ghanaian families; the splice variant c.1331+2T>C is a founder allele shared by Roma and Pakistani families.

This PR adds the entry together with its deep-research report. The entry was curated from PubMed and then checked against its cited sources in a separate pass. That check made four corrections, listed below; one removes an error that came from the deep-research report.

Closes #<ISSUE>

## Name and scope
The entry is named after the MONDO:0012420 label. The numbered locus name refers to the single MARVELD2 locus, so it is no broader than the entry. No gene-related name is established; DFNB49 and the MONDO exact synonym "MARVELD2 autosomal recessive nonsyndromic deafness" are kept as synonyms.

## What the entry contains
- 6 pathophysiology nodes with 7 causal edges: biallelic loss-of-function variant, loss of tricellulin from tricellular tight junctions, junction disruption, altered paracellular ion permeability, hair cell degeneration, sensorineural hearing loss. The cochlear steps come from mouse and cell work and are marked as inferred for patients; the permeability step is written as proposed.
- 4 phenotypes: bilateral sensorineural hearing loss, profound loss, prelingual onset and postlingual onset (one Ghanaian family). The absence of vestibular symptoms is stated in prose with a supporting quote.
- One causal gene (MARVELD2), autosomal recessive, with the variant spectrum described in prose, and the ClinGen Hearing Loss expert panel's Definitive classification quoted from its cached record.
- 2 mouse models (a knock-in and a knockout), 4 treatments (cochlear implantation, early language access and habilitation, genetic counselling, audiological surveillance), 1 diagnostic entry, 1 differential diagnosis (GJB2-related hearing loss), 2 prevalence records and 2 discussions (the gap between mouse and human findings; variability in severity and onset).
- 14 cited references: 12 papers, the ClinGen record and the GeneReviews "Genetic Hearing Loss Overview", which is cited by its Bookshelf URL. 46 of 46 evidence quotes verify against the cached sources.

## Deep research
The branch includes `research/Autosomal_Recessive_Nonsyndromic_Hearing_Loss_49-deep-research-claude_code.md` and its citations sidecar, produced with the repository's `claude_code` deep-research recipe. The entry was compared with the report one completeness dimension at a time and with the primary papers. Two errors in the report were found:

- The report says the tricellulin knockout mouse (PMID:26677943) loses hearing through a reduced endocochlear potential. The paper reports an essentially normal potential and a local change in the ionic environment. The entry follows the paper; the first pass had already caught this.
- The report lists p.Arg497* as a human Pakistani allele. It is the mouse knock-in allele. This one had reached the entry and is corrected below.

`just check-unsuccessful-research` passes. `just preflight-dr`, which checks that a report is about the right disease, returns WARN. MARVELD2 is the most-mentioned gene and the OMIM number (610153) matches; the heuristic counts DFNB49, the disease's own locus name, and tokens such as NCIT and CDC as competing genes.

## Corrections from the source check
- p.Arg497* was listed among human alleles in two places. Every primary source uses it only for the mouse knock-in; the corresponding human nonsense allele is p.Arg500* (c.1498C>T). It was removed from the human lists and remains on the mouse model.
- The MARVELD2 node bound GO:0005515 (protein binding). It now binds GO:0097110 (scaffold protein binding), because the source describes tricellulin's partner ZO-1 as a scaffolding protein.
- "Several missense variants of uncertain significance in East Asian cohorts" was narrowed to the two that the cited paper documents, in Han Chinese families (c.1325A>G, c.782G>A).
- The GeneReviews overview (PMID:20301607) is now tagged as GeneReviews in the references block, which `check-genereviews` had flagged.

## Caveats for reviewers
- The four treatments are general management of genetic hearing loss taken from the GeneReviews overview, not reports specific to this locus. They are labelled as such. A maintainer may want to decide whether that is enough to keep them.
- No human inner-ear histology exists; every cochlear step is inferred from mouse models.
- The prevalence records are the gene's share of cases within deaf cohorts, not population prevalence.
- Left out: "progressive" as a phenotype (progression is not consistently measured, and one family is explicitly non-progressive), and two further case reports that add nothing new.
- No Orphanet disorder and no GeneReviews chapter specific to this locus were found.

## Validation
`just validate-disorders` passes (46 of 46 quotes), as do the per-entry gates, including `check-gene-validity` and the online gene-namespace check for the mouse gene. The branch has a CREATE and an EDIT `history/` record.

<attribution lines from your harness go here>
