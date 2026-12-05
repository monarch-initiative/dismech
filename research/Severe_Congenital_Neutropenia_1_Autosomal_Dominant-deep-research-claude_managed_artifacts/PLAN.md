# PLAN — Severe Congenital Neutropenia 1, Autosomal Dominant (ELANE)

## Interpretation
Target: MONDO:0042490 / OMIM:202700, "Neutropenia, severe congenital, 1, autosomal dominant" (SCN1), caused by heterozygous
(usually de novo or dominantly inherited) pathogenic variants in **ELANE** (neutrophil elastase; HGNC:3309; OMIM *130130; chr19p13.3).
Not to be confused with SCN2 (GFI1), SCN3 (HAX1, Kostmann), SCN4 (G6PC3) etc., nor with cyclic neutropenia (OMIM 162800) — which is
allelic (also ELANE) and will be covered only as part of the ELANE-related neutropenia spectrum / differential diagnosis.
Where literature reports on "SCN" in general (mixed genotypes), the report will say so and give ELANE-specific figures when available.
The report follows the 15-section template given in the request and is intended to populate a knowledge-base entry
(HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO term suggestions; PMIDs with verbatim abstract quotes).

## Sub-questions and likely sources
1. **Disease definition & identifiers** — overview, OMIM/Orphanet/ICD-10 (D70.0)/ICD-11/MeSH/MONDO IDs, synonyms (Kostmann-type, ELANE-related neutropenia).
   Sources: OMIM 202700, Orphanet ORPHA:42738, MONDO, MeSH, GeneReviews "ELANE-Related Neutropenia", NORD.
2. **ELANE gene & pathogenic variant spectrum** — gene/protein facts, variant classes (missense, splice, frameshift, nonsense, start-loss),
   hotspots, ClinVar classification, gnomAD frequencies, genotype–phenotype (SCN vs cyclic; G214R, C151Y high risk), modifier genes, germline vs somatic.
   Sources: Horwitz 1999/2000 (Nat Genet, Blood), Dale 2000, Makaryan 2015 mutation spectrum review, Germeshausen 2013, ClinVar, gnomAD, UniProt P08246.
3. **Molecular mechanism / pathophysiology** — misfolding/UPR/ER stress (Köllner 2006, Grenda 2007), mislocalization (AP3), alternative translation
   initiation (Tidwell 2014), apoptosis of promyelocytes, SLPI, G-CSF/LEF1, NAMPT, omics/single-cell studies.
   Sources: PubMed primary studies, reviews (Skokowa 2017 Nat Rev Dis Primers), iPSC studies (Nayak 2015, Nasri 2020).
4. **Clinical phenotype** — infections (omphalitis, cellulitis, pneumonia, abscesses), oral ulcers/periodontitis, monocytosis, eosinophilia,
   osteopenia, age of onset, frequencies, QoL.
   Sources: registry cohorts (SCNIR, French Severe Chronic Neutropenia Registry), GeneReviews, HPO annotations, case series.
5. **Epidemiology, inheritance & population genetics** — prevalence/incidence, share of SCN due to ELANE across populations, de novo rate,
   parental mosaicism, penetrance/expressivity, sex ratio, geography.
   Sources: French registry (Donadieu), Scandinavian/Swedish/Israeli/Japanese/Chinese cohorts, Orphanet.
6. **Diagnostics** — ANC criteria, bone marrow promyelocyte maturation arrest, serial counts to exclude cycling, genetic testing (panels/WES), differential
   diagnosis (cyclic neutropenia, autoimmune/benign ethnic neutropenia, HAX1, G6PC3, WAS etc.), prenatal testing, guidelines.
   Sources: GeneReviews, European guidelines (Fioredda 2023 Lancet Haematol / AJH), Dale reviews.
7. **Prognosis: leukemic transformation & mortality** — cumulative MDS/AML incidence, G-CSF dose relation, acquired CSF3R and RUNX1 mutations,
   sepsis mortality, survival.
   Sources: Rosenberg 2006/2008/2010 (Blood, BJH), Germeshausen 2007, Skokowa 2014 (Blood, RUNX1), Donadieu 2005/2017.
8. **Treatment (standard)** — G-CSF (filgrastim/pegfilgrastim/lenograstim) doses, response rates, poor responders, adverse effects (osteoporosis,
   splenomegaly), HSCT indications and outcomes, supportive/dental care.
   Sources: SCNIR reports (Dale 2003), Fioredda 2015/2016 HSCT (EBMT), Connelly 2012, guidelines.
9. **Experimental / emerging therapies** — neutrophil elastase inhibitors (sivelestat, alvelestat/MK0339), CRISPR/gene editing of ELANE,
   NAMPT/NAD, clinical trials (NCT IDs).
   Sources: Makaryan 2017 JCI, Nasri 2020 (Blood) CRISPR, Rao 2021, ClinicalTrials.gov.
10. **Prevention & genetic counseling** — genetic counseling, prenatal/PGT, infection prophylaxis, vaccines, screening of relatives, oral hygiene.
    Sources: GeneReviews, guidelines, case reports of PGT.
11. **Animal & cellular models, other species** — Elane knock-out/knock-in mice (V72M; Grenda 2007), zebrafish, iPSC and CD34+ models, orthologs (mouse Elane, NCBI Gene IDs),
    canine cyclic neutropenia (gray collie, AP3B1 — different gene), OMIA.
    Sources: MGI, ZFIN, OMIA, PubMed primary model papers.

## Retrieval plan
One retriever per sub-question (11); evidence files + findings cards under citations/. A follow-up run for thin areas.
## Writing plan
~5 writers covering the 15 template sections; I write the introduction and Open Questions; references built by script.
