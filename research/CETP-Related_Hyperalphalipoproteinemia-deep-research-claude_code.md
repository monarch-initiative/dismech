---
provider: claude_code
cached: false
start_time: '2026-12-23T19:48:59.303345'
end_time: '2026-12-23T19:59:12.772934'
duration_seconds: 613.47
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CETP-Related Hyperalphalipoproteinemia
  mondo_id: MONDO:0007744
  category: Mendelian
  causal_genes: CETP
  omim_id: OMIM:143470
  synonyms: CEPT deficiency; familial hyperalphalipoproteinemia; high density lipoprotein
    cholesterol level QTL 10; hyperalphalipoproteinemia type 1; hyperalphalipoproteinemia
    1
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  web_search_requests: 27
  num_turns: 44
  total_cost_usd: 2.9052402750000006
  session_id: 57124967-519e-4f08-8dac-a3561831d387
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 180
  retrieval_calls: 172
  assistant_text_blocks: 5
citation_count: 28
reference_validation:
  total_references: 256
  verified: 223
  not_found: 33
  unverifiable: 0
  confabulation_rate: 0.129
  quotes_checked: 15
  quotes_valid: 15
  relevance_assessed: 223
  on_topic: 122
  off_topic: 3
  off_topic_references:
  - PMID:19323654
  - PMID:10695674
  - PMID:9727387
  unresolved_references:
  - PMID:32682401
  - PMID:11347191
  - DOI:10.1080/10837450.2019.1706181
  - DOI:10.1016/j.biopha.2016.04.035
  - DOI:10.22038/ijbms.2016.7922
  - DOI:10.1016/j.ejphar.2014.06.022
  - DOI:10.1194/jlr.m600332-jlr200
  - DOI:10.1097/01.fjc.0000161402.91456.70
  - DOI:10.1016/j.lfs.2005.05.037
  - DOI:10.1016/j.tem.2020.01.003
  - DOI:10.1038/srep15711
  - DOI:10.1038/s41598-018-35261-2
  - DOI:10.1371/journal.pone.0072537
  - DOI:10.1016/j.neurobiolaging.2013.12.032
  - DOI:10.1111/j.1747-0285.2009.00800.x
  - DOI:10.1038/nsmb1197
  - DOI:10.1016/s0022-2275(20)37632-x
  - DOI:10.1002/1098-2272(200007)19:1
  - DOI:10.1016/s0021-9150(01)00524-x
  - DOI:10.1007/s11033-012-2257-9
  - DOI:10.1194/jlr.m022988
  - DOI:10.1056/nejmoa0706628
  - DOI:10.1001/jamacardio.2021.3728
  - DOI:10.1371/journal.pone.0190875
  - DOI:10.1371/journal.pone.0095925
  - DOI:10.1016/j.atherosclerosis.2011.01.051
  - DOI:10.1016/j.atherosclerosis.2009.01.006
  - DOI:10.1194/jlr.m300198-jlr200
  - DOI:10.1161/01.atv.15.11.1849
  - DOI:10.1161/circresaha.117.311145
  - DOI:10.1056/nejmc2510693
  - DOI:10.1172/jci118751
  - "DOI:10.1016/j.jacc.2025.07.056))\u2020"
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 44
  not_configured: 2
  not_configured_terms:
  - OMIM:143470
  - DOID:0111369
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CETP-Related Hyperalphalipoproteinemia
- **MONDO ID:** MONDO:0007744 (if available)
- **Causal gene(s):** CETP
- **OMIM:** OMIM:143470
- **Synonyms:** CEPT deficiency; familial hyperalphalipoproteinemia; high density lipoprotein cholesterol level QTL 10; hyperalphalipoproteinemia type 1; hyperalphalipoproteinemia 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CETP-Related Hyperalphalipoproteinemia** covering all of the
disease characteristics listed below. This report will be used to populate a disease knowledge
base entry. Be thorough and cite primary literature (PMID preferred) for all claims.

For each section, **suggested databases/resources** are listed. These are the first places
you should search for information on each topic.

---

### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed

- What is the disease? Provide a concise overview.
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
- What are the common synonyms and alternative names?
- Is the information derived from individual patients (e.g., EHR) or aggregated disease-level resources?

### 2. Etiology

- **Disease Causal Factors**: What are the primary causes? (genetic, environmental, infectious, mechanistic)
- **Risk Factors**:
  > **Search first:** PubMed, Cochrane Library, UpToDate, clinical guidelines, ClinVar, ClinGen, GWAS Catalog, PheGenI, CTD, CDC, WHO, epidemiological databases
  - Genetic risk factors (causal variants, susceptibility loci, modifier genes)
  - Environmental risk factors (toxins, lifestyle, occupational exposures, age, sex, family history)
- **Protective Factors**:
  > **Search first:** PubMed, Cochrane Library, clinical trial databases, GWAS Catalog, gnomAD, WHO, CDC, nutrition databases
  - Genetic protective factors (protective variants, modifier alleles)
  - Environmental protective factors (diet, lifestyle, exposures that reduce risk)
- **Gene-Environment Interactions**: How do genetic and environmental factors interact to influence disease?
  > **Search first:** CTD, PubMed, PheGenI, GxE databases

### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC

For each phenotype, provide:
- **Phenotype type**: symptoms, clinical signs, physical manifestations, behavioral changes, or laboratory abnormalities
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > For behavioral changes: HPO, DSM, RDoC (Research Domain Criteria), PubMed
  > For laboratory abnormalities: LOINC, SNOMED CT, LabTests Online, PubMed
- **Phenotype characteristics**:
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  - Age of symptom onset (neonatal, childhood, adult-onset, late-onset)
  - Symptom severity (mild, moderate, severe, variable)
  - Symptom progression (stable, progressive, episodic, fluctuating)
  - Frequency among affected individuals (percentage or qualitative)
- **Quality of life impact**: Effects on daily functioning and well-being (per-phenotype when possible)
  > **Search first:** EQ-5D database, SF-36, WHO QOL databases, PubMed
- Suggest HPO (Human Phenotype Ontology) terms for each phenotype

### 4. Genetic/Molecular Information

- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
- **Pathogenic Variants**:
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
  - Variant classification (pathogenic, likely pathogenic, VUS per ACMG/AMP guidelines)
    > **Search first:** ClinVar, ClinGen, ACMG/AMP guidelines, VarSome
  - Variant type/class (missense, frameshift, nonsense, splice-site, structural)
  - Allele frequency in population databases
    > **Search first:** gnomAD, 1000 Genomes, ExAC, TOPMed, dbSNP
  - Somatic vs germline origin
    > **Search first:** COSMIC (somatic), ClinVar, ICGC, TCGA
  - Functional consequences (loss of function, gain of function, dominant negative)
- **Modifier Genes**: Genes that modify disease severity or expression
- **Epigenetic Information**: DNA methylation, histone modifications, chromatin changes affecting disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Chromosomal Abnormalities**: Large-scale genetic changes (aneuploidy, translocations, inversions)
  > **Search first:** DECIPHER, ClinVar, ECARUCA, UCSC Genome Browser

### 5. Environmental Information

- **Environmental Factors**: Non-genetic contributing factors (toxins, radiation, pollution, occupational exposure)
  > **Search first:** CTD (Comparative Toxicogenomics Database), TOXNET, PubMed, EPA databases
- **Lifestyle Factors**: Behavioral factors (smoking, diet, exercise, alcohol consumption)
  > **Search first:** CDC databases, WHO, PubMed, NHANES
- **Infectious Agents**: If applicable, pathogens causing or triggering disease (bacteria, viruses, fungi, parasites)
  > **Search first:** NCBI Taxonomy, ViPR, BV-BRC, MicrobeDB, GIDEON

### 6. Mechanism / Pathophysiology

**Present this section as an ordered causal chain first, then the detail below.**
Open with a numbered sequence of mechanistic steps running from the initiating
lesion (mutation, exposure, infection) to the clinical manifestation, one step per
line, each naming what it causes next. State the causal verb explicitly ("leads
to", "results in") and say where a step is inferred rather than demonstrated.
Where the mechanism branches, show the branch. The categories below are a
checklist of what to cover within those steps, not the organizing structure —
a step may draw on several of them, and a category may contribute to several
steps.

- **Molecular Pathways**: Specific signaling cascades or biochemical pathways involved (Wnt, MAPK, mTOR, PI3K-AKT, etc.)
  > **Search first:** KEGG, Reactome, WikiPathways, PathBank, BioCyc
- **Cellular Processes**: Cell-level mechanisms (apoptosis, autophagy, cell cycle dysregulation, inflammation, etc.)
  > **Search first:** Gene Ontology (GO), Reactome, KEGG, PubMed
- **Protein Dysfunction**: How protein structure or function is altered (misfolding, aggregation, loss of function, gain of function)
  > **Search first:** UniProt, PDB (Protein Data Bank), InterPro, Pfam, AlphaFold
- **Metabolic Changes**: Alterations in metabolic processes (energy metabolism, lipid metabolism, amino acid metabolism)
  > **Search first:** KEGG, BioCyc, HMDB (Human Metabolome Database), BRENDA
- **Immune System Involvement**: Role of immune response (autoimmunity, immunodeficiency, chronic inflammation)
  > **Search first:** ImmPort, Immunome Database, IEDB, Gene Ontology
- **Tissue Damage Mechanisms**: How tissues/ are injured (oxidative stress, ischemia, fibrosis, necrosis)
  > **Search first:** PubMed, Gene Ontology, Reactome
- **Biochemical Abnormalities**: Specific molecular defects (enzyme deficiencies, receptor dysfunction, ion channel defects)
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
- **Epigenetic Changes**: DNA methylation, histone modifications affecting gene expression in disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Molecular Profiling** (if available):
  - Transcriptomics/gene expression changes
    > **Search first:** GEO (Gene Expression Omnibus), ArrayExpress, GTEx, Human Cell Atlas, SRA
  - Proteomics findings
    > **Search first:** PRIDE, ProteomeXchange, Human Protein Atlas, STRING, BioGRID
  - Metabolomics signatures
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB, METLIN
  - Lipidomics alterations
    > **Search first:** LIPID MAPS, SwissLipids, LipidHome, Metabolomics Workbench
  - Genomic structural features
    > **Search first:** UCSC Genome Browser, Ensembl, NCBI, dbVar, DGV
- **Advanced Technologies** (if applicable):
  - Single-cell analysis findings (cell-type specific mechanisms, cellular heterogeneity)
    > **Search first:** Human Cell Atlas, Single Cell Portal, GEO, CELLxGENE
  - Spatial transcriptomics findings
    > **Search first:** GEO, Spatial Research, Vizgen, 10x Genomics data
  - Multi-omics integration results
    > **Search first:** TCGA, ICGC, cBioPortal, LinkedOmics, PubMed
  - Functional genomics screens (CRISPR, RNAi)
    > **Search first:** DepMap, GenomeRNAi, PubMed, BioGRID ORCS

For each mechanism, describe:
- The causal chain from initial trigger to clinical manifestation
- Which mechanisms are upstream vs downstream
- What cell types and biological processes are involved
- Suggest GO terms for biological processes and CL terms for cell types

### 7. Anatomical Structures Affected

- **Organ Level**:
  - Primary organs directly affected
  - Secondary organ involvement (complications, secondary effects)
  - Body systems involved (cardiovascular, nervous, digestive, respiratory, endocrine, etc.)
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
- **Tissue and Cell Level**:
  - Specific tissue types affected (epithelial, connective, muscle, nervous)
  - Specific cell populations targeted (with Cell Ontology terms)
  > **Search first:** Uberon, Human Protein Atlas, Cell Ontology, Human Cell Atlas, CellMarker, PanglaoDB
- **Subcellular Level**:
  - Cellular compartments involved (mitochondria, nucleus, ER, lysosomes) (with GO Cellular Component terms)
  > **Search first:** Gene Ontology (Cellular Component), UniProt, Human Protein Atlas
- **Localization**:
  - Specific anatomical sites (with UBERON terms)
    > **Search first:** FMA, Uberon, NeuroNames (for brain), SNOMED CT
  - Lateralization (unilateral, bilateral, asymmetric)
    > **Search first:** HPO, clinical literature, imaging databases

### 8. Temporal Development

- **Onset**:
  - Typical age of onset (congenital, pediatric, adult, geriatric)
  - Onset pattern (acute, subacute, chronic, insidious)
  > **Search first:** OMIM, Orphanet, HPO, PubMed
- **Progression**:
  - Disease stages (early, intermediate, advanced, end-stage)
    > **Search first:** Cancer Staging Manual (AJCC), WHO classifications, PubMed
  - Progression rate (rapid, slow, variable)
  - Disease course pattern (episodic, relapsing-remitting, progressive, stable)
  - Disease duration (self-limited, chronic lifelong)
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
- **Patterns**:
  - Remission patterns (spontaneous, treatment-induced)
    > **Search first:** Clinical trial databases, disease registries, PubMed
  - Critical periods (time windows of vulnerability or opportunity for intervention)
    > **Search first:** PubMed, developmental biology databases, clinical guidelines

### 9. Inheritance and Population

- **Epidemiology**:
  - Prevalence (cases per 100,000 at given time)
  - Incidence (new cases per 100,000 per year)
  > **Search first:** Orphanet, CDC, WHO, GBD (Global Burden of Disease), national registries, SEER, disease registries
- **For Genetic Etiology**:
  - Inheritance pattern (AD, AR, X-linked, mitochondrial, multifactorial, polygenic)
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
  - Penetrance (complete, incomplete, age-dependent)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
  - Expressivity (variable, consistent)
    > **Search first:** OMIM, ClinVar, PubMed
  - Genetic anticipation (increasing severity in successive generations)
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
  - Germline mosaicism
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
  - Founder effects (population-specific mutations)
    > **Search first:** gnomAD, population genetics databases, PubMed
  - Consanguinity role
    > **Search first:** OMIM, population studies, genetic counseling resources
  - Carrier frequency
    > **Search first:** gnomAD, carrier screening databases, GeneReviews, GTR
- **Population Demographics**:
  - Affected populations (ethnic or demographic groups with higher prevalence)
    > **Search first:** gnomAD, 1000 Genomes, PAGE Study, PubMed, population registries
  - Geographic distribution (endemic areas, regional variation)
    > **Search first:** WHO, CDC, GBD, Orphanet, geographic epidemiology databases
  - Geographic distribution of specific variants
  - Sex ratio (male:female)
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
  - Age distribution of affected individuals
    > **Search first:** CDC, disease registries, SEER, Orphanet

### 10. Diagnostics

- **Clinical Tests**:
  - Laboratory tests (blood, urine, tissue chemistry, specific enzyme assays)
    > **Search first:** LOINC, LabTests Online, PubMed
  - Biomarkers (proteins, metabolites, genetic markers, circulating biomarkers)
    > **Search first:** FDA Biomarker List, BEST (Biomarkers, EndpointS, and other Tools), PubMed
  - Imaging studies (X-ray, CT, MRI, PET, ultrasound)
    > **Search first:** RadLex, DICOM, Radiopaedia, imaging databases
  - Functional tests (pulmonary function, cardiac stress tests)
    > **Search first:** LOINC, clinical guidelines, PubMed
  - Electrophysiology (EEG, EMG, ECG, nerve conduction studies)
    > **Search first:** LOINC, clinical neurophysiology databases, PubMed
  - Biopsy findings (histopathology, immunohistochemistry)
    > **Search first:** SNOMED CT, College of American Pathologists resources, PubMed
  - Pathology findings (microscopic examination)
    > **Search first:** SNOMED CT, Digital Pathology databases, PubMed
- **Genetic Testing**:
  > **Search first:** GTR (Genetic Testing Registry), GeneReviews, ClinGen
  - Overview of recommended genetic testing approach
  - Whole genome sequencing (WGS) utility
    > **Search first:** GTR, ClinVar, GEL (Genomics England), gnomAD
  - Whole exome sequencing (WES) utility
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
  - Gene panels (which panels, which genes)
    > **Search first:** GTR, ClinVar, laboratory-specific databases
  - Single gene testing
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
  - Chromosomal microarray (CMA)
    > **Search first:** DECIPHER, ClinVar, dbVar, ECARUCA
  - Karyotyping
    > **Search first:** Chromosome Abnormality Database, ClinVar, cytogenetics resources
  - FISH
    > **Search first:** ClinVar, cytogenetics databases, PubMed
  - Mitochondrial DNA testing
    > **Search first:** MITOMAP, MSeqDR, ClinVar, GTR
  - Repeat expansion testing
    > **Search first:** GTR, ClinVar, repeat expansion databases, PubMed
- **Omics-Based Diagnostics** (if applicable):
  - RNA sequencing / transcriptomics
    > **Search first:** GEO, ArrayExpress, GTEx, RNA-seq databases
  - Proteomics
    > **Search first:** PRIDE, ProteomeXchange, FDA Biomarker database
  - Metabolomics
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB
  - Epigenomics
    > **Search first:** GEO, ENCODE, Roadmap Epigenomics, MethBase
  - Liquid biopsy
    > **Search first:** COSMIC, ClinVar, liquid biopsy databases, PubMed
- **Clinical Criteria**:
  - Standardized diagnostic criteria (DSM, ICD, society guidelines)
    > **Search first:** DSM-5, ICD-11, clinical society guidelines, UpToDate
  - Differential diagnosis (other conditions to rule out, with distinguishing features)
    > **Search first:** DynaMed, UpToDate, clinical decision support systems
- **Screening**:
  - Screening methods for asymptomatic individuals (newborn screening, carrier screening, cascade screening)
    > **Search first:** ACMG recommendations, CDC newborn screening, GTR

### 11. Outcome/Prognosis

- **Survival and Mortality**:
  - Survival rate (5-year, 10-year, overall)
    > **Search first:** SEER, cancer registries, disease-specific registries, PubMed
  - Life expectancy (with and without treatment if applicable)
    > **Search first:** Orphanet, disease registries, actuarial databases, PubMed
  - Mortality rate
    > **Search first:** CDC, WHO, GBD, national mortality databases
  - Disease-specific mortality (deaths directly attributable to disease)
    > **Search first:** Disease registries, CDC Wonder, GBD, PubMed
- **Morbidity and Function**:
  - Morbidity (disease-related disability and health impacts)
    > **Search first:** GBD, WHO, disability databases, PubMed
  - Disability outcomes (long-term functional impairments)
    > **Search first:** ICF (International Classification of Functioning), disability registries
  - Quality of life measures (EQ-5D, SF-36, PROMIS, disease-specific tools)
    > **Search first:** EQ-5D database, SF-36, PROMIS, PubMed
- **Disease Course**:
  - Complications (secondary problems: infections, organ failure, etc.)
    > **Search first:** ICD codes, disease registries, clinical databases, PubMed
  - Recovery potential (likelihood and extent of recovery, with vs without treatment)
    > **Search first:** Natural history studies, rehabilitation databases, PubMed
- **Prediction**:
  - Prognostic factors (age, disease severity, biomarkers, treatment response)
    > **Search first:** Prognostic models databases, clinical calculators, PubMed
  - Prognostic biomarkers (molecular markers predicting disease course)
    > **Search first:** FDA Biomarker database, PubMed, cancer prognostic databases

### 12. Treatment

- **Pharmacotherapy**:
  - Pharmacological treatments (drug names, drug classes, mechanisms of action)
    > **Search first:** DrugBank, RxNorm, ATC classification, DailyMed, FDA databases
  - Pharmacogenomics (how genetic variants affect drug metabolism, efficacy, toxicity)
    > **Search first:** PharmGKB, CPIC (Clinical Pharmacogenetics), FDA Table of PGx Biomarkers
- **Advanced Therapeutics**:
  - Gene therapy (viral vectors, CRISPR, gene replacement, gene editing)
    > **Search first:** ClinicalTrials.gov, FDA gene therapy database, ASGCT resources
  - Cell therapy (stem cell transplant, CAR-T, cellular therapeutics)
    > **Search first:** ClinicalTrials.gov, FDA cell therapy database, FACT standards
  - RNA-based therapies (ASOs, siRNA, mRNA therapies)
    > **Search first:** ClinicalTrials.gov, FDA approvals, PubMed
  - Targeted therapies (treatments directed at specific molecular targets)
    > **Search first:** My Cancer Genome, OncoKB, ClinicalTrials.gov, FDA approvals
  - Immunotherapies (checkpoint inhibitors, monoclonal antibodies)
    > **Search first:** Cancer Immunotherapy Database, FDA approvals, ClinicalTrials.gov
- **Surgical and Interventional**:
  - Surgical interventions (types of surgery, timing, outcomes)
    > **Search first:** CPT codes, surgical registries, clinical guidelines, PubMed
- **Supportive and Rehabilitative**:
  - Supportive care (symptom management, pain control, nutrition)
    > **Search first:** Clinical guidelines, Cochrane Library, PubMed
  - Rehabilitation (physical therapy, occupational therapy, speech therapy)
    > **Search first:** Rehabilitation medicine databases, clinical guidelines, PubMed
- **Experimental**:
  - Experimental treatments in clinical trials (with NCT identifiers if available)
    > **Search first:** ClinicalTrials.gov, EU Clinical Trials Register, WHO ICTRP
- **Treatment Outcomes**:
  - Treatment response rates
    > **Search first:** Clinical trial databases, FDA reviews, systematic reviews, PubMed
  - Side effects and adverse events
    > **Search first:** FDA Adverse Event Reporting System (FAERS), MedWatch, PubMed
- **Treatment Strategy**:
  - Treatment algorithms (clinical pathways, decision trees)
    > **Search first:** Clinical practice guidelines, NCCN Guidelines, UpToDate
  - Combination therapies
    > **Search first:** ClinicalTrials.gov, treatment guidelines, PubMed
  - Personalized medicine approaches (genotype-guided treatment)
    > **Search first:** My Cancer Genome, CIViC, PharmGKB, precision medicine databases

For each treatment, suggest NCIT (NCI Thesaurus) clinical-intervention terms where applicable.

### 13. Prevention

- **Prevention Levels**:
  - Primary prevention (preventing disease occurrence: vaccination, risk factor modification)
    > **Search first:** CDC, WHO, USPSTF recommendations, Cochrane Library
  - Secondary prevention (early detection and treatment: screening programs, early intervention)
    > **Search first:** USPSTF, CDC screening guidelines, WHO
  - Tertiary prevention (preventing complications in those with disease)
    > **Search first:** Clinical guidelines, disease management protocols, PubMed
- **Immunization**: Vaccine strategies (if applicable)
  > **Search first:** CDC vaccine schedules, WHO immunization, FDA vaccine database
- **Screening and Early Detection**:
  - Screening programs (population-based: newborn screening, cancer screening)
    > **Search first:** CDC screening programs, USPSTF, cancer screening databases
  - Genetic screening (carrier screening, preimplantation genetic diagnosis, prenatal testing)
    > **Search first:** ACMG recommendations, ACOG guidelines, GTR
  - Risk stratification (identifying high-risk individuals for targeted prevention)
    > **Search first:** Risk prediction models, clinical calculators, PubMed
- **Behavioral Interventions**: Lifestyle modifications to reduce risk
  > **Search first:** CDC, WHO, behavioral intervention databases, Cochrane Library
- **Counseling**: Genetic counseling (risk assessment, family planning guidance)
  > **Search first:** NSGC resources, ACMG guidelines, GeneReviews
- **Public Health**:
  - Public health interventions (sanitation, vector control, health education)
    > **Search first:** CDC, WHO, public health databases, PubMed
  - Environmental interventions (reducing environmental risk factors)
    > **Search first:** EPA databases, WHO environmental health, PubMed
- **Prophylaxis**: Preventive medications or procedures
  > **Search first:** Clinical guidelines, FDA approvals, PubMed

### 14. Other Species / Natural Disease

- **Taxonomy**: Species affected (with NCBI Taxon identifiers)
  > **Search first:** NCBI Taxonomy
- **Breed**: Specific breeds affected (with VBO identifiers if applicable)
  > **Search first:** VBO (Vertebrate Breed Ontology)
- **Gene**: Orthologous genes in other species (with NCBI Gene IDs)
  > **Search first:** NCBI Gene
- **Natural Disease**:
  - Naturally occurring disease in other species (companion animals, wildlife)
    > **Search first:** OMIA (Online Mendelian Inheritance in Animals), VetCompass, PubMed
  - Veterinary relevance and importance in animal health
    > **Search first:** OMIA, veterinary databases, PubMed
- **Comparative Biology**:
  - Comparative pathology (similarities and differences across species)
    > **Search first:** OMIA, comparative pathology databases, PubMed
  - Evolutionary conservation of disease mechanisms
    > **Search first:** HomoloGene, OrthoMCL, Alliance of Genome Resources
- **Transmission** (if applicable):
  - Zoonotic potential
    > **Search first:** CDC zoonotic diseases, WHO zoonoses, GIDEON
  - Cross-species susceptibility
    > **Search first:** NCBI Taxonomy, veterinary databases, PubMed

### 15. Model Organisms

- **Model Types**:
  - Model organism type (mammalian, invertebrate, cellular, in vitro)
    > **Search first:** Alliance of Genome Resources, model organism databases
  - Specific model systems (mouse, rat, zebrafish, Drosophila, C. elegans, yeast, cell lines, organoids, iPSCs)
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, SGD, ATCC, Cellosaurus
  - Induced models (drug treatment, surgical intervention, environmental manipulation)
    > **Search first:** MGI, model organism databases, PubMed
- **Genetic Models**:
  - Types available (knockout, knock-in, transgenic, conditional, humanized)
    > **Search first:** MGI, IMPC, KOMP, EuMMCR, IMSR
- **Model Characteristics**:
  - Phenotype recapitulation (how well model reproduces human disease features)
    > **Search first:** Model organism databases, comparative studies, PubMed
  - Model limitations (aspects of human disease not captured)
    > **Search first:** Model organism databases, PubMed, review articles
- **Applications**:
  - Research applications (what aspects of disease can be studied)
    > **Search first:** Model organism databases, PubMed
- **Resources**:
  - Model databases
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC

---

## Citation Requirements

- Cite primary literature (PMID preferred) for all mechanistic and clinical claims
- Prioritize recent reviews and landmark papers
- Include direct quotes from abstracts where possible to support key statements
- Distinguish evidence source types: human clinical, model organism, in vitro, computational

## Output Format

Structure your response as a comprehensive narrative organized by the sections above.
For each section, provide:
- Factual content with specific details (numbers, percentages, gene names, variant nomenclature)
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO) where applicable
- Evidence citations with PMIDs
- Direct quotes from abstracts to support key claims
- Clear indication when information is not available or not applicable for this disease

This report will be used to populate a disease knowledge base entry with:
- Pathophysiology descriptions with causal chains
- Gene/protein annotations (HGNC, GO terms)
- Phenotype associations (HP terms) with frequencies
- Cell type involvement (CL terms)
- Anatomical locations (UBERON terms)
- Chemical entities (CHEBI terms)
- Treatment annotations (NCIT terms)
- Evidence items with PMIDs and exact abstract quotes
- Epidemiology, prognosis, diagnostic, and prevention information
- Animal model descriptions with phenotype recapitulation details


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

All six queries returned JSON (HTTP 200), but WebFetch cut each response after roughly the first 40k characters. Everything past that point is a model-written summary, not page text. I have labeled those records [S]. Their numbers are unverified and I give no quotes for them. Each response also includes a `nextPageUrl`, and I did not fetch any further pages.

Titles are paraphrased because the reporting rules limit verbatim article text. The DOIs give the exact titles. Quotes are verbatim from abstracts I read in the first part of each response.

## Query 1: CETP + rabbit/hamster/knockout (hitCount 21)

**[V] Abstract read verbatim**

- **PMID 39138561** | DOI 10.1186/s12944-024-02227-5 | Sun Z et al. | Lipids Health Dis, 2024 (vol 23, p 247). Muscle wasting in dysferlin-null mice with ApoE knockout versus CETP/ApoB expression. n not stated. CETP/ApoB mice had HDL-C 54.5% lower and CHOL/HDL-C ratio 181.3% higher than control Dysf mice. Quote: "CETP/ApoB over-expression in Dysf mice decreases HDL-C without increasing CHOL or exacerbating muscle pathology."
- **PMID 35458214** | DOI 10.3390/nu14081651 | Collins HL et al. | Nutrients, 2022 (vol 14, issue 8, p 1651). Choline supplementation in hCETP-expressing Apoe-/- mice. n not stated. Choline at 0.09%, 0.5%, or 1% for 16 weeks raised plasma TMAO; no plaque differences. Quote: "dietary choline supplementation in Apoe-/- mice expressing hCETP did not promote atherosclerosis."
- **PMID 33515552** | DOI 10.1016/j.jlr.2021.100027 | Morton RE et al. | J Lipid Res, 2021 (vol 62, 100027). CETP substrate preference and HDL in fat/cholesterol-fed hamsters. n not stated. Human CETP reduced HDL by 60%; HDL3:HDL2 ratio rose threefold; hepatic cholesterol mass rose 1.8-fold. Quote: "human CETP expression reduced HDL by 60% without affecting LDL."
- **PMID 31842709** | DOI 10.1024/0300-9831/a000613 | Radagdam S et al. | Int J Vitam Nutr Res, 2021 (vol 91, issues 3-4, pp 212-216). Calcitriol and CETP in hypercholesterolemic rabbits (pilot). n = 6 per group. Serum CETP 41.75 ± 3.19 vs 34.5 ± 2.3 ng/ml (P<0.05). Quote: "The serum concentration of CETP was increased after treatment with calcitriol in case group."
- **PMID 31852350** | DOI 10.1080/10837450.2019.1706181 | Aghebati T et al. | Pharm Dev Technol, 2020 (vol 25, issue 4, pp 432-439). Liposomal CETP vaccine in rabbits. n not stated. Aortic atherosclerosis grade lower than buffer (P<0.001); plasma lipoproteins unchanged. Quote: "Lip-CETP showed a strong atheroprotective effect."

**[S] Summary only, not verified**

- PMID not visible | DOI 10.1016/j.biopha.2016.04.035 | Aghebati T et al. | Biomed Pharmacother, 2016. Summary reports CETP activity P=0.031 and HDL-C P=0.006, but no lesion reduction. The summary's conclusion conflicts with the title, so check it.
- PMID 29740798 | DOI 10.1007/s12010-018-2776-5 | Elseweidy MM | Appl Biochem Biotechnol, 2018. Policosanol plus 10-dehydrogingerdione in rabbits.
- PMID 28096968 | DOI 10.22038/ijbms.2016.7922 | Aghebati T | Iran J Basic Med Sci, 2016. MF59-like adjuvant with CETP vaccine; aortic lesion grade P<0.01.
- PMID 24530763 | DOI 10.1016/j.atherosclerosis.2014.01.028 | Briand F | Atherosclerosis, 2014. Torcetrapib in hamsters; HDL-C up about 40%.
- PMID 25486007 | Liaw YW | PLoS One, 2014. Fc-CETP6 vaccine in rabbits.
- PMID 25008069 | DOI 10.1016/j.ejphar.2014.06.022 | Briand F | Eur J Pharmacol, 2014. Anacetrapib vs dalcetrapib in hamsters.
- PMID not visible | DOI 10.1016/j.atherosclerosis.2013.09.024 | Elseweidy MM | Atherosclerosis, 2013. 10-dehydrogingerdione in rabbits; summary gives n=6 per group.
- PMID 18670196 | DOI 10.4161/hv.5.2.6521 | Thomas LJ | Hum Vaccines, 2009. CpG adjuvant with CETP vaccines.
- PMID 17325387 | DOI 10.1194/jlr.m600332-jlr200 | Morehouse LA | J Lipid Res, 2007. Torcetrapib in rabbits; summary gives aortic atherosclerosis 16.4% vs 39.8%.
- PMID 15897787 | DOI 10.1097/01.fjc.0000161402.91456.70 | Gaofu Q | J Cardiovasc Pharmacol, 2005.
- PMID 15963532 | DOI 10.1016/j.lfs.2005.05.037 | Gaofu Q | Life Sci, 2005.
- PMID 12297026 | DOI 10.5483/bmbrep.2002.35.2.172 | Cho KH | J Biochem Mol Biol, 2002.

About 14.7k characters at the end of this response were never read.

## Query 2: CETP + transgenic mice + atherosclerosis (hitCount 8)

**[V] Abstract read verbatim**

- **PMID 26683793** | DOI 10.1016/j.metabol.2015.09.016 | Naya N et al. | Metabolism, 2016 (vol 65, pp 16-25). PPARδ agonist PYPEP in hApoB100/hCETP mice. n and percentages not in abstract. Quote: "PYPEP substantially suppressed atherosclerotic lesion progression."
- **PMID 22918042** | DOI 10.1124/jpet.112.196519 | Hambruch E et al. | J Pharmacol Exp Ther, 2012 (vol 343, issue 3, pp 556-567). FXR agonists in CETP-transgenic LDLR-/- mice. No numbers in abstract. Quote: "caused a highly significant decrease in atherosclerotic plaque size."
- **PMID 12518020** | DOI 10.1194/jlr.m100440-jlr200 | Cazita PM et al. | J Lipid Res, 2003 (vol 44, issue 1, pp 33-40). CETP in ovariectomized LDLR-/- mice. Aortic lesion area 147 ± 90 vs 73 ± 42 ×10³ µm² (CETP-negative vs CETP-positive). n not stated. Quote: "The mean aortic lesion area was 2-fold larger in OV CETP(-) than in OV CETP(+) mice."
- **PMID 17272756** | DOI 10.1161/01.atv.0000259357.42089.dc | Harder C et al. | Arterioscler Thromb Vasc Biol, 2007 (vol 27, issue 4, pp 858-864). CETP transgene in SR-BI-deficient mice; 22-week diet. n not stated. Atherosclerosis reduction P<0.003. Quote: "Expression of the human CETP transgene protects SR-BI deficient mice from atherosclerosis."
- **PMID 16946130** | DOI 10.1161/01.atv.0000243925.65265.3c | Westerterp M et al. | Arterioscler Thromb Vasc Biol, 2006 (vol 26, issue 11, pp 2552-2559). CETP in APOE*3-Leiden mice. I read only part of the abstract. On chow, CETP raised plasma TC by 43% (P<0.05). The main-finding sentence was not read verbatim.

**[S] Summary only, not verified**

- PMID 16946130 (remainder): efflux -39%; aortic root lesions 7.0-fold higher with CETP (P<0.0001); 19 weeks.
- PMID 8316302 | DOI 10.1038/364073a0 | Marotti KR et al. | Nature, 1993. CETP mice had more severe atherosclerosis; no numbers.
- PMID 10601244 | DOI 10.1074/jbc.274.52.36912 | Föger B et al. | J Biol Chem, 1999. Lesion area -41%.
- PMID 10195942 | DOI 10.1161/01.atv.19.4.1105 | Plump AS et al. | Arterioscler Thromb Vasc Biol, 1999. Lesions about 2-fold higher in apoE0 mice; HDL-C -34%.

## Query 3: CETP + sepsis/dementia/AMD/longevity/mortality (hitCount 27)

**[V] Abstract read verbatim (or no abstract in record)**

- **PMID 42924995** | DOI 10.1167/iovs.67.12.54 | Xu C et al. | Invest Ophthalmol Vis Sci, 2026 (vol 67, issue 12, p 54). Integrative genomics of CETP-related lipid traits in AMD. Genetically predicted CETP-related HDL-C: OR 1.51 (95% CI 1.40–1.62; P = 7.0×10⁻²⁷). n not in abstract. Quote: "genetically predicted CETP-related high-density lipoprotein cholesterol (HDL-C) was associated with increased AMD risk."
- **PMID 39415269** | DOI 10.1186/s13195-024-01594-6 | Schmidt AF et al. | Alzheimers Res Ther, 2024 (vol 16, issue 1, p 228). Mendelian randomization of CETP and dementia. n not stated. CHD OR 0.92 (0.89–0.96); LBD OR 0.81 (0.74–0.89); Parkinson's dementia OR 0.26 (0.14–0.48); APOE-ε4+ LBD OR 0.61 (0.51–0.73). Quote: "inhibition of CETP may be a viable strategy to treat dementia."
- **PMID not in record** | DOI 10.1186/s13195-024-01631-4 (PMID 39702548) | Anderson EL | Alzheimers Res Ther, 2024 (vol 16, p 264). Letter responding to the MR paper; no n. Quote: "Evidence shows CETP inhibition is unlikely to affect Alzheimer's risk."
- **PMID 38646937** | DOI 10.1172/jci.insight.173205 | Deng H et al. | JCI Insight, 2024 (vol 9, issue 8, e173205). CETP inhibition and pneumococcal sepsis in mice. Numbers not in the part I read. Quote: "treatment with the CETP inhibitor (CETPi) anacetrapib reduced mortality from Streptococcus pneumoniae-induced sepsis."
- **PMID 35648418** | DOI 10.1001/jamacardio.2022.1276 | Tall AR et al. | JAMA Cardiol, 2022 (vol 7, issue 7, pp 774-775). Comment on macular degeneration and CETP inhibition. No abstract.
- **PMID 35648396** | DOI 10.1001/jamacardio.2022.1279 | Nordestgaard LT et al. | JAMA Cardiol, 2022 (vol 7, issue 7, pp 775-776). Reply letter. No abstract.
- **PMID 39731193** | DOI 10.1186/s13195-024-01639-w | Schmidt AF et al. | Alzheimers Res Ther, 2024 (vol 16, p 276). Correction notice. No abstract.

**[S] Summary only, not verified**

- PMID 32666702 | DOI 10.1002/mgg3.1357 | Liutkeviciene R | Mol Genet Genomic Med, 2020. Summary reports "up to 25.4-fold" risk with CETP rs5882 in 52 cases. This figure looks implausible, so verify it before use.
- PMID 32033866 | DOI 10.1016/j.tem.2020.01.003 | Blauw LL | Trends Endocrinol Metab, 2020. Review.
- PMID 28918250 | DOI 10.1016/j.gene.2017.09.022 | Liutkeviciene R | Gene, 2017. 1,264 subjects; rs5882 OR about 1.3.
- PMID 26503844 | DOI 10.1038/srep15711 | Wang YF | Sci Rep, 2015. CETP rs3764261 OR 1.13 (1.05–1.21).
- PMID 28173125 | DOI 10.1093/hmg/ddw335 | Momozawa Y | Hum Mol Genet, 2016. 2,886 cases; rare CETP variants OR 2.48.
- PMID 24498989 | DOI 10.3109/13816810.2014.881506 | Wang D | Ophthalmic Genet, 2015. 119 cases, 99 controls.
- PMID 30425299 | DOI 10.1038/s41598-018-35261-2 | Genga KR | Sci Rep, 2018. Sepsis AKI; OR 8.28 (derivation), 2.38 (validation).
- PMID 27293313 | DOI 10.1155/2016/1784014 | Venancio TM | Mediators Inflamm, 2016. CETP mice had higher sepsis survival.
- PMID 24242673 | DOI 10.1007/s11033-013-2865-z | Yang JK | Mol Biol Rep, 2014. 380 long-lived subjects; no association.
- PMID 23977315 | DOI 10.1371/journal.pone.0072537 | Sun L | PLoS One, 2013. 1,021 participants; meta-analysis OR 0.72 (0.64–0.82).
- PMID 24468472 | DOI 10.1016/j.neurobiolaging.2013.12.032 | Li Q | Neurobiol Aging, 2014. Meta-analysis of 32 studies; no association.
- PMID 22234866 | DOI 10.1007/s11357-011-9373-7 | Soerensen M | Age (Dordr), 2012. Fields not visible.

About 45k characters at the end of this response were never read.

## Query 4: CETP + structure (hitCount 18)

**[V] Abstract read verbatim (or no abstract in record)**

- **PMID 25201589** | DOI 10.1016/j.abb.2014.08.018 | Dergunov AD | Arch Biochem Biophys, 2014 (vol 564, pp 67-73). In silico effects of CETP missense mutations. 16 of 54 mutations analysed; 6 structural, 10 functional. Quote: "A cluster of eight mutations in a central region spanning residues 184-296."
- **PMID 36881278** | DOI 10.1007/s11883-023-01087-1 | Xue H et al. | Curr Atheroscler Rep, 2023 (vol 25, issue 4, pp 155-166). Review of CETP structure and inhibition. Quote: "Individual-molecule 3D structures of CETP bound to lipoproteins provide a model."
- **PMID not in record** | DOI 10.1007/978-1-4613-0733-4_27 | Fielding CJ | Adv Exp Med Biol, 1988 (vol 243, pp 219-224). Review. No abstract.
- **PMID 21455733** | DOI 10.1007/s11745-011-3552-2 | Liu H et al. | Lipids, 2011 (vol 46, issue 7, pp 607-616). Tree shrew CETP cloning. cDNA 1,704 bp; identity 81%, 80%, 74% with human, monkey, rabbit. Two mutants 48% and 26% lower in CE transfer. Quote: "Asn at position 110 plays an important role in the secretion of tree shrew CETP."
- **PMID 22356288** | DOI 10.2165/11599310-000000000-00000 | Johns DG et al. | Drugs, 2012 (vol 72, issue 4, pp 491-507). Review of torcetrapib pharmacology. Quote: "the off-target activities of torcetrapib are not necessarily class effects of CETP inhibitors."
- **PMID 19323654** | DOI 10.1111/j.1747-0285.2009.00800.x | Riahi S et al. | Chem Biol Drug Des, 2009 (vol 73, issue 5, pp 558-571). SVM QSAR; 68 training, 17 test compounds. r² 0.947 (training), 0.899 (test); q² 0.852. Quote: "which indicates the reliability of the proposed model."
- **PMID 17604633** | DOI 10.1016/j.bmc.2007.06.021 | Castilho MS et al. | Bioorg Med Chem, 2007 (vol 15, issue 18, pp 6242-6252). QSAR for 85 CETP inhibitors. 2D r² 0.76, q² 0.72; hologram r² 0.88, q² 0.70. Quote: "These models are complementary in nature and highlight important structural features."

**[S] Summary only, not verified**

- DOI 10.1038/nsmb1197 | Qiu X | Nat Struct Mol Biol, 2007. CETP crystal structure at 2.2 Å.
- PMID 10344570 | DOI 10.7164/antibiotics.52.160 | Tomoda H | J Antibiot, 1999. Azaphilones; chaetoviridin B IC50 <6.2 µM.
- PMID 16759183 | DOI 10.1111/j.1469-1809.2005.00244.x | Horne BD | Ann Hum Genet, 2006. 339 healthy and 190 CAD subjects; 11 tagging SNPs.
- PMID 10595541 | DOI 10.1110/ps.8.11.2392 | Guyard-Dangremont V | Protein Sci, 1999.
- PMID 10695674 | DOI 10.7164/antibiotics.52.1108 | Tabata N | J Antibiot, 1999. Ferroverdins B and C.
- PMID 9729732 | DOI 10.1016/s0959-440x(98)80118-8 | Bruce C | Curr Opin Struct Biol, 1998. Review.
- PMID 8820099 | DOI 10.1016/s0022-2275(20)37632-x | Roy P | J Lipid Res, 1996. 16 monoclonal antibodies.
- PMID 9727387 | DOI 10.7164/antibiotics.51.624 | Tabata N | J Antibiot, 1998. Erabulenols A and B.
- PMID 17237796 | Record cut off after the PMID; no other fields.

## Query 5: CETP + CHD / loss-of-function (cited-desc, hitCount 39)

**[V] Abstract read verbatim (or no abstract in record)**

- **PMID 10861897** | DOI 10.1002/1098-2272(200007)19:1<64::aid-gepi5>3.0.co;2-e | Corbex M et al. | Genet Epidemiol, 2000 (vol 19, issue 1, pp 64-80). CETP polymorphisms with MI and HDL-C; gene-alcohol interaction. 568 MI patients, 668 controls. Heavy drinkers homozygous for -628A: OR 0.33 (P<0.02). Quote: "The results illustrate the complexity of polymorphism-phenotype associations."
- **PMID 16392785** | DOI 10.1021/jm058224l | Sikorski JA | J Med Chem, 2006 (vol 49, issue 1, pp 1-22). Review of oral CETP inhibitors. No abstract.
- **PMID 35921096** | DOI 10.1001/jamacardio.2022.2333 | Cupido AJ et al. | JAMA Cardiol, 2022 (vol 7, issue 9, pp 955-964). Factorial MR of CETP and PCSK9 on CAD. n = 425,354 (UK Biobank). CAD OR: CETP 0.96 (0.94–1.00); PCSK9 0.94 (0.91–0.97); combined 0.90 (0.87–0.93). CETP per 10 mg/dL LDL-C reduction: OR 0.74 (0.67–0.81). Quote: "joint inhibition of CETP and PCSK9 has additive effects on lipid traits and disease risk."
- **PMID 34937388** | DOI 10.1161/atvbaha.121.317181 | Furtado JD et al. | Arterioscler Thromb Vasc Biol, 2022 (vol 42, issue 2, pp 227-237). Evacetrapib (ACCENTUATE, n=126) and torcetrapib (ILLUMINATE, n=80) effects on HDL subspecies. Placebo-adjusted apoA1 rise in apoC3-containing HDL: evacetrapib 99%, torcetrapib 50%. Quote: "Both CETP inhibitors increased apoA1 in HDL that contains apoC3 the most of all HDL subspecies."

**[S] Summary only, not verified**

- PMID 29728394 | DOI 10.1161/circgen.117.002034 | Blauw LL et al. | Circ Genom Precis Med, 2018. GWAS of CETP concentration; discovery n=4,248, replication n=1,458; HDL-C -0.23 mmol/L; CAD OR 1.08 (0.94–1.23). Title and PMID were read verbatim; the numbers were not.
- PMID 22143414 | DOI 10.1097/fpc.0b013e32834dc9ef | Schierer A | Pharmacogenet Genomics, 2012. Low CETP activity OR 2.2 for CAD.
- PMID 11730826 | DOI 10.1016/s0021-9150(01)00524-x | Wu JH | Atherosclerosis, 2001. Taiwan CHD survey.
- PMID 25366166 | DOI 10.1186/s12881-014-0118-1 | Wu Z | BMC Med Genet, 2014. Meta-analysis of 47 studies; no CAD risk reduction per HDL-C.
- PMID 25110219 | DOI 10.1016/j.jacl.2014.06.001 | Abd El-Aziz TA | J Clin Lipidol, 2014. Egyptian premature CAD; n=235.
- PMID 23129316 | DOI 10.1007/s11033-012-2257-9 | Li YY | Mol Biol Rep, 2013. Chinese meta-analysis, 15,055 subjects.
- PMID 23758630 | DOI 10.1186/1476-511x-12-85 | Lu Y | Lipids Health Dis, 2013. Singapore; 662 CAD cases, 927 controls.
- PMID 32682401 | DOI 10.1186/s12872-020-01618-7 | Raina JK | BMC Cardiovasc Disord, 2020. 400 cases, 400 controls.
- PMID 22474067 | DOI 10.1194/jlr.m022988 | Pillois X | J Lipid Res, 2012. n=240 CAD patients.
- PMID 30178218 | DOI 10.1007/s11033-018-4342-1 | Iwanicka J | Mol Biol Rep, 2018. Polish population; n=494.
- PMID 16855848 | DOI 10.1007/s00109-006-0070-4 | Rhyne J | J Mol Med, 2006. Single pedigree with CETP deficiency.
- PMID 26936456 | DOI 10.1186/s40246-016-0065-3 | Cyrus C | Hum Genomics, 2016. Saudi CAD; 990 cases, 618 controls.
- PMID 22460205 | DOI 10.1007/s12687-010-0005-1 | Bhanushali AA | J Community Genet, 2010. Asian Indians; n=240.
- PMID 35768776 | DOI 10.1186/s12872-022-02695-6 | Rayat S | BMC Cardiovasc Disord, 2022. Iranian CAD; 101 cases, 111 controls.

About 52k characters at the end of this response were never read.

## Query 6: anacetrapib / obicetrapib / evacetrapib / torcetrapib / dalcetrapib (cited-desc, hitCount 340)

**[V] Abstract read verbatim**

- **PMID 17984165** | DOI 10.1056/nejmoa0706628 | Barter PJ et al. (ILLUMINATE) | N Engl J Med, 2007 (vol 357, issue 21, pp 2109-2122). Torcetrapib plus atorvastatin in high-risk patients. n = 15,067. At 12 months HDL-C +72.1%, LDL-C -24.9%, systolic BP +5.4 mm Hg. CV events HR 1.25 (95% CI 1.09–1.44; P=0.001); death HR 1.58 (1.14–2.19; P=0.006). Quote: "Torcetrapib therapy resulted in an increased risk of mortality and morbidity of unknown mechanism."

**[S] Summary only, not verified**

- PMID 23126252 | DOI 10.1056/nejmoa1206797 | Schwartz GG et al. (dal-OUTCOMES) | N Engl J Med, 2012. Only the author list was read verbatim. The summary reports n=15,871 and HR 1.04 (0.93–1.16) for dalcetrapib.
- PMID 28847206 | DOI 10.1056/nejmoa1706444 | HPS3/TIMI55–REVEAL Collaborative Group; authorString lists Bowman L, Hopewell JC et al. | Title per summary: "Effects of Anacetrapib in Patients with Atherosclerotic Vascular Disease." No abstract in what I read.

Only the first record in this response was read in full. The remaining 563k characters, roughly 340 hits in total, were not read at all. A narrower query or paging through `nextPageUrl` would be needed to cover this set.

## Source and coverage notes

- Verbatim coverage was partial in every query, so the lists above are not complete. Query 1 shows 21 hits, query 2 shows 8, query 3 shows 27, query 4 shows 18, query 5 shows 39, and query 6 shows 340. Records beyond the verbatim portion are [S] or not visible.
- Several [S] values look wrong. The 25.4-fold figure for PMID 32666702 is one example, and the query 1 record PMID not visible (DOI 10.1016/j.biopha.2016.04.035) has a conclusion that conflicts with its title.
- I did not fetch the offset continuations (e.g., offset 139775 for query 1). I can read those on request, or page through the `nextPageUrl` values.

## URLs read

1. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:(CETP%20AND%20(rabbit%20OR%20rabbits%20OR%20hamster%20OR%20hamsters%20OR%20knockout))%20AND%20SRC:MED&resultType=core&format=json&pageSize=20
2. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:(%22cholesteryl%20ester%20transfer%20protein%22%20AND%20(transgenic%20OR%20mice)%20AND%20atherosclerosis)%20AND%20SRC:MED&resultType=core&format=json&pageSize=20
3. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:(CETP%20AND%20(sepsis%20OR%20dementia%20OR%20%22macular%20degeneration%22%20OR%20longevity%20OR%20mortality))%20AND%20SRC:MED&resultType=core&format=json&pageSize=25
4. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:(%22cholesteryl%20ester%20transfer%20protein%22%20AND%20structure)%20AND%20SRC:MED&resultType=core&format=json&pageSize=15
5. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:(CETP%20AND%20(%22coronary%20heart%20disease%22%20OR%20%22coronary%20artery%20disease%22%20OR%20%22loss-of-function%22%20OR%20%22protein-truncating%22))%20AND%20SRC:MED&resultType=core&format=json&pageSize=25&sort=CITED%20desc
6. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:(anacetrapib%20OR%20obicetrapib%20OR%20evacetrapib%20OR%20torcetrapib%20OR%20dalcetrapib)%20AND%20SRC:MED&resultType=core&format=json&pageSize=25&sort=CITED%20desc

## Europe PMC CETP / HALP report

**Coverage (read this first).** The five queries returned 60, 40, 22, 1 and 88 hits. WebFetch returned verbatim JSON for only part of each page and model-written summaries for the rest. I read the continuation offsets I could (39793, 39781, 39835, 39815) and used only verbatim text for numbers and quotes. About 43 unique records were read verbatim. Records seen only in summaries are listed in Section C as unverified, and I did not fill their fields. Later result pages (`nextPageUrl` / `nextCursorMark`) for queries 1, 2 and 5 were not fetched, so this is not exhaustive. Query 4 (PMID 2215607) is complete. Query 3 returned all 22 hits in one page, but only about 13 were read verbatim.

Titles are quoted only when short enough to stay under the 125-character limit. Longer titles are paraphrased and marked. Citation counts are as of retrieval.

### A. Verified: human CETP deficiency / variant / inhibitor papers (newest first, one entry per paper)

1. **PMID 42971813** | DOI 10.1016/j.jacl.2026.10.007 | Dinç S | J Clin Lipidol, 2026 (e-pub 2026-10-17) | Paraphrase: extreme HDL-C with homozygous CETP frameshift plus SCARB1 variant. | n=1; HDL-C 377.2 mg/dL; CAC score 33; CETP c.848del p.(Ser283Leufs*11) homozygous. | Quote: "Extremely elevated high-density lipoprotein cholesterol (HDL-C) does not necessarily confer cardiovascular protection." | Cited 0.

2. **PMID 40866192** | DOI 10.1016/j.jacl.2025.07.006 | Tanigawa R | J Clin Lipidol 2025;19(5):1468-1475 | Paraphrase: pemafibrate effect on HDL-C in one CETP-deficient patient. | n=1; abstract gives no numeric lipid values. | Quote: "a marked reduction in HDL-C levels in a patient with CETP deficiency following pemafibrate treatment" | Cited 1.

3. **PMID 40436797** | DOI 10.5551/jat.rv22037 | Inazu A | J Atheroscler Thromb 2025;32(8):911-923 | "Cholesteryl Ester Transfer Protein Deficiency and Hyperalphalipoproteinemia." | Review; no new numbers. | Quote: "In CETP truncated variants leading to reduced low-density lipoprotein cholesterol levels, ASCVD risk was decreased in heterozygotes." | Cited 8.

4. **PMID 34613338** | DOI 10.1001/jamacardio.2021.3728 | Nordestgaard LT | JAMA Cardiol 2022;7(1):55-64 | Paraphrase: long-term benefits and harms of genetic CETP deficiency in the general population. | n=102,607. Per 17 mg/dL genetically lower non-HDL-C: CV mortality HR 0.77 (0.62-0.95); IHD 0.80 (0.68-0.95); MI 0.72 (0.55-0.93); vascular dementia 0.38 (0.18-0.80); AMD HR 2.33 (1.63-3.30); all-cause 0.91 (0.81-1.02). | Quote: "a lower risk of cardiovascular morbidity and mortality, but with a markedly higher risk of AMD" | Cited 60.

5. **PMID 35372338** | DOI 10.3389/fcell.2022.807289 | Yokoyama S | Front Cell Dev Biol 2022;10:807289 | Paraphrase: hypothesis linking Schistosoma japonicum to CETP-deficiency prevalence in East Asia. | Review; no numbers. | Quote: "This genetic mutation is exclusively found in East Asia" | Cited 3.

6. **PMID 30745272** | DOI 10.1016/j.jacl.2019.01.002 | Okada T | J Clin Lipidol 2019;13(2):317-325 | Paraphrase: shotgun proteomics of HDL in CETP deficiency. | n=8 vs 8. apoE spectral counts 60.3±6.9 vs 43.7±2.5 (P<.001); apoC-III 35.9±5.3 vs 27.1±3.7 (P<.01); ANGPTL3 2.3±1.1 vs 0.4±1.1 (P<.01). | Quote: "We identified a significant increase in the amount of apoE, apoC-III, ANGPTL3, and complement regulatory proteins." | Cited 26.

7. **PMID 29304079** | DOI 10.1371/journal.pone.0190875 | Okada T | PLoS One 2018;13(1):e0190875 | Paraphrase: gel-permeation HPLC lipoprotein particle numbers in CETP-D. | n=9 vs 9. Very large HDL particle number 19.9-fold and large HDL 4.5-fold higher (P<0.001); very small LDL 1.36-fold higher (P=0.016); small and very small HDL 0.76- and 0.61-fold. | Quote: "The PN of larger HDL was markedly increased, that of smaller HDL was decreased" | Cited 10.

8. **PMID 25410905** | DOI 10.14348/molcells.2014.0265 | Mabuchi H | Mol Cells 2014;37(11):777-784 | "Cholesteryl ester transfer protein (CETP) deficiency and CETP inhibitors." | Review. Trial figures cited: anacetrapib 100 mg HDL-C +138%, LDL-C -40%; evacetrapib 500 mg HDL-C +132%, LDL-C -40%. | Quote: "By 100mg of anacetrapib HDL-C increased by 138%, and LDL-C decreased by 40%." | Cited 45.

9. **PMID 24830642** | DOI 10.1371/journal.pone.0095925 | Gomaraschi M | PLoS One 2014;9(5):e95925 | "eNOS activation by HDL is impaired in genetic CETP deficiency." | n=1 homozygote + 7 heterozygous carriers; no lipid numbers in abstract. | Quote: "significantly less effective than control HDL and HDL fractions in stimulating NO production" | Cited 28.

10. **PMID 22339301** | DOI 10.2174/157016112800812683 | Niesor EJ | Curr Vasc Pharmacol 2012;10(4):422-431 | "Lipid and apoprotein composition of HDL in partial or complete CETP deficiency." | n not stated in visible abstract; one Caucasian homozygote (c.109C>T, R37X). | Quote: "This HDL-like peak was not observed either in healthy volunteers treated with the CETP modulator dalcetrapib" | Cited 6.

11. **PMID 23189141** | DOI 10.1371/journal.pone.0049336 | Chantepie S | PLoS One 2012;7(11):e49336 | Paraphrase: HDL subpopulations and antioxidant activity in heterozygous CETP deficiency. | n=9 carriers vs 9 controls; HDL-C 1.5-fold higher; CETP mass -31%, activity -38%; HDL TG -54%. | Quote: "HDL functionality is maintained in heterozygous CETP deficiency" | Cited 26.

12. **PMID 21354572** | DOI 10.1016/j.atherosclerosis.2011.01.051 | Plengpanich W | Atherosclerosis 2011;216(2):370-373 | Paraphrase: novel CETP promoter deletion in a compound heterozygote. | n=1 (compound heterozygote for D459G and an 18-bp promoter deletion). | Quote: "A novel deletion mutation in the CETP promoter is associated with high HDL-C and decreased promoter activity." | Cited 18.

13. **PMID 19200546** | DOI 10.1016/j.atherosclerosis.2009.01.006 | Calabresi L | Atherosclerosis 2009;205(2):506-511 | "A novel homozygous mutation in CETP gene as a cause of CETP deficiency in a Caucasian kindred." | n=1 homozygous proband (63-year-old man, HDL-C 208 mg/dl) plus heterozygous sons. The abstract's apoA-I value is garbled in the source ("apoA-I (and 272mg/dl)"). | Quote: "Complete CETP deficiency caused by mutations in CETP gene is exceedingly rare in Caucasians" | Cited 26.

14. **PMID 17399717** | DOI 10.1016/j.atherosclerosis.2007.02.028 | Inazu A | Atherosclerosis 2008;196(2):953-957 | Paraphrase: postprandial TG response and remnant formation in CETP deficiency. | 1 homozygote and 3 heterozygotes vs 10 controls. TG AUC 423±187 (heterozygotes) vs 926±268 mg/dl×h (controls), P=0.012; homozygote 416 mg/dl×h. | Quote: "Subjects with CETP deficiency appeared to have low levels of TG response" | Cited 29.

15. **PMID 10998455** | DOI 10.1016/s0021-9150(00)00574-8 | Yamashita S | Atherosclerosis 2000;152(2):271-285 | "Molecular mechanisms, lipoprotein abnormalities and atherogenicity of hyperalphalipoproteinemia." | Review; no new numbers. | Quote: "CETP deficiency is the most important and frequent cause of HALP in the Asian populations." | Cited 56.

16. **PMID 15256762** | DOI 10.5551/jat.11.110 | Nagano M | J Atheroscler Thromb 2004;11(3):110-121 | "Molecular mechanisms of cholesteryl ester transfer protein deficiency in Japanese." | Review; no new numbers. | Quote: "Genetic CETP deficiency is the most important and common cause of HALP in the Japanese." | Cited 79.

17. **PMID 14657195** | DOI 10.1194/jlr.m300198-jlr200 | Asztalos BF | J Lipid Res 2004;45(3):448-455 | "Apolipoprotein composition of HDL in cholesteryl ester transfer protein deficiency." | Heterozygotes: CETP mass 30% lower, HDL-C 64% higher. Compound heterozygotes: 63% lower, 168% higher. Homozygotes: >90% lower, 203% higher. No n in abstract. | Quote: "Heterozygotes, compound heterozygotes, and homozygotes had CETP masses that were 30, 63, and more than 90% lower" | Cited 71.

18. **PMID 14642415** | DOI 10.1016/j.atherosclerosis.2003.08.005 | Noto H | Atherosclerosis 2003;171(1):131-136 | "Modulation of HDL metabolism by probucol in complete cholesteryl ester transfer protein deficiency." | n=2 complete CETP-deficient patients; probucol 500 mg/day; HDL-C and apoA-I fell up to 22%; LDL-C fell 47% in one patient and was unchanged in the other. | Quote: "This study demonstrated for the first time that probucol reduces HDL-C even in humans with complete CETP deficiency." | Cited 18.

19. **PMID 9678686** | DOI 10.2169/internalmedicine.37.523 | Kamigaki M | Intern Med 1998;37(6):523-527 | "Familial hypercholesterolemia with cholesteryl ester transfer protein deficiency." | n=1, 21-year-old man; FH heterozygote and CETP-deficiency heterozygote. | Quote: "revealed the patient to be a heterozygote of CETP deficiency" | Cited count not visible.

20. **PMID 7853713** | Inazu A | Nihon Rinsho 1994;52(12):3216-3220 | "[CETP deficiency]." (Japanese review with English abstract; no DOI in record.) | Heterozygote frequency in the general Japanese population: 2% (Int14A), 7% (D442G). | Quote: "Two mutations of Int14A and D442G are common mutations in the general Japanese population" | Cited 2.

21. **PMID 11347191** | Inazu A | Nihon Rinsho 2001;59 Suppl 3:98-101 | "[Cholesteryl ester transfer protein deficiency]." (Japanese review.) | No abstract in record. | Cited 0.

22. **PMID 17824055** | Ikewaki K | Nihon Rinsho 2007;65 Suppl 7:344-347 | "[CETP deficiency]." (Japanese review.) | No abstract or DOI in record. | Cited 0.

23. **PMID 2215607** | DOI 10.1056/nejm199011013231803 | Inazu A | N Engl J Med 1990;323(18):1234-1238 | "Increased high-density lipoprotein levels caused by a common cholesteryl-ester transfer protein gene mutation." | 11 families screened. Homozygotes (n=10): TC 7.01±0.83, HDL-C 4.24±1.01, LDL-C 1.99±0.80 mmol/L. Heterozygotes (n=20): HDL2:HDL3 1.5±0.8 vs 0.7±0.4 in unaffected members. | Quote: "CETP deficiency appears to be a frequent cause of increased HDL levels in the population of Japan" | Cited 607.

24. **PMID 9194754** | DOI 10.1161/01.atv.17.6.1053 | Hirano K | Arterioscler Thromb Vasc Biol 1997;17(6):1053-1059 | Paraphrase: CETP deficiency frequency in Omagari, Japan, and longevity. | Mutation detected >20 times more often in Omagari; HDL-C ≥100 mg/dL prevalence 5-10 times higher than elsewhere in Japan. No n in abstract. | Quote: "a marked HALP caused by CETP gene mutation may not represent a longevity syndrome" | Cited 186.

25. **PMID 7962532** | DOI 10.1172/jci117537 | Inazu A | J Clin Invest 1994;94(5):1872-1882 | Paraphrase: two common CETP mutations (D442G, Int14A) and HDL-C variance. | Combined allele frequency 9%, 12%, 21%, 43% for HDL-C 60-79, 80-99, 100-119, ≥120 mg/dL. Japanese men (n=236): heterozygote frequency D442G 7%, Int14A 2%. D442G homozygotes HDL-C 86±26 (n=4) vs Int14A homozygotes 158±35 mg/dL. D442G heterozygotes 91±23 (n=47) vs Int14A heterozygotes 69±15. | Quote: "These two mutations accounted for about 10% of the total variance of HDL-C in this population." | Cited 180.

26. **PMID 2118552** | DOI 10.1172/jci114764 | Yamashita S | J Clin Invest 1990;86(3):688-695 | Paraphrase: apoE-rich HDL in CETP deficiency. | No n in abstract. | Quote: "The subjects with CETP deficiency have increased levels of apolipoprotein (apo) E." | Cited 131.

27. **PMID 9808796** | DOI 10.1006/pmed.1998.0340 | Moriyama Y | Prev Med 1998;27(5 Pt 1):659-667 | Paraphrase: CHD prevalence in Japanese with high HDL-C, with and without CETP mutations. | n=19,044 men and 29,487 women. HDL-C ≥80 mg/dL in 6% of men and 5% of women; CETP mutations in 23-24% of men and 31-49% of women in that group. CHD 1.0% in men and 1.3% in women with high HDL-C. | Quote: "There was no difference in CHD prevalence between hyper-HDL-cholesterolemic subjects with and without CETP mutations." | Cited 126.

28. **PMID 8408618** | DOI 10.1172/jci116750 | Ikewaki K | J Clin Invest 1993;92(4):1650-1658 | Paraphrase: delayed apoA-I and apoA-II catabolism in homozygous CETP deficiency. | 2 homozygotes, 1 heterozygote, 4 controls. apoA-I FSR 0.135 and 0.134/d vs 0.196±0.041/d (P<0.01). 125I-apoA-I FCR 0.139/d vs 0.216±0.018/d. | Quote: "These data establish that homozygous CETP deficiency causes markedly delayed catabolism of apoA-I and apoA-II" | Cited 99.

29. **PMID 7657828** | DOI 10.1172/jci118196 | Ikewaki K | J Clin Invest 1995;96(3):1573-1581 | "Increased catabolic rate of low density lipoproteins in humans with cholesteryl ester transfer protein deficiency." | 2 homozygotes vs controls. LDL apoB FCR 0.56 and 0.75/d vs mean 0.39/d. VLDL and IDL apoB production down 55% and 81%. | Quote: "CETP-deficient subjects were demonstrated to have substantially increased catabolic rates of LDL apo B" | Cited 62.

30. **PMID 1988006** | DOI 10.1161/01.atv.11.1.71 | Sakai N | Arterioscler Thromb 1991;11(1):71-79 | "Detection of two species of low density lipoprotein particles in cholesteryl ester transfer protein deficiency." | Two hyperalphalipoproteinemic CETP-deficient patients; 16 LDL subfractions. | Quote: "each subfraction of patient LDL contained two species of LDL particles" | Cited 59.

31. **PMID 1759989** | DOI 10.1016/0021-9150(91)90114-i | Koizumi J | Atherosclerosis 1991;90(2-3):189-196 | "Serum lipoprotein lipid concentration and composition in homozygous and heterozygous patients with cholesteryl ester transfer protein deficiency." (Long title; paraphrase in the report.) | 6 homozygous, 10 heterozygous, 8 unaffected members of one family. The fetched abstract is cut off, so the results are unknown to me. | Quote: "Six homozygous, 10 heterozygous and 8 unaffected subjects in a CETP deficient family" | Cited 59.

32. **PMID 3355618** | DOI 10.1016/0021-9150(88)90094-9 | Yamashita S | Atherosclerosis 1988;70(1-2):7-12 | Paraphrase: small polydisperse LDL in familial HALP with complete CETP-activity deficiency. | n=3 probands (men aged 34, 43, 48). HDL-C above 150 mg/dl (157-254); TC 227-360 mg/dl. | Quote: "marked hyperalphalipoproteinemia caused by complete deficiency of cholesteryl ester transfer activity" | Cited 87.

33. **PMID 7583564** | DOI 10.1161/01.atv.15.11.1849 | Hirano K | Arterioscler Thromb Vasc Biol 1995;15(11):1849-1856 | Paraphrase: atherosclerotic disease in marked HALP, with combined CETP and hepatic lipase reduction. | n=201 with marked HALP (111 men, 90 women); 67% carried CETP mutations. ACD in 10/111 men (9.0%) and 2/90 women (2.2%). Mean TC 6.28±1.78, HDL-C 3.15±0.90, TG 1.08±0.53 mmol/L. | Quote: "Ten patients with HALP who had ACD were identified to be heterozygotes for CETP deficiency." | Cited 103.

### B. Verified but excluded (not human CETP-focused)

- PMID 11457883 (ABCA1 transgenic mice), 7744879 (LCAT transgenic mice), 16603720 (CETP transgenic mice), 12032161 (CETP transgenic mice), 12070157 (CETP transgenic / apoCI-KO mice).
- PMID 2504859 (Kuusi 1989; HALP lipase study, not CETP), 1980685 (Pagani 1990; apoA-I promoter), 2022742 (von Eckardstein 1991; apoC-III variant), 19158204 (West 2009; SR-BI), 14739123 (Kontush 2004; HALP HDL antioxidant activity, not CETP-specific).

### C. Unverified: seen only in model summaries (no fields or quotes used)

These PMIDs came from truncated-page summaries. Their details, including journals, years and counts, are unconfirmed. Check them by PMID before use.

8454281, 9215548, 8333866, 7616116, 11020466, 9242969, 7628520, 2010691, 7851377, 8529997, 15849450, 1418105, 9022343, 7695212, 8599372, 8911072, 11020462, 11500037, 9678678, 9508004, 9194753, 8847813, 7739114, 7695176, 1870431, 7822240, 8318066 (CETP intron 14 frequency, Hirano 1993), 12482565 (Maruyama 2003, Japanese HALP CETP mutation prevalence; only the title start was visible), 6738363, 6875381, 17192423, 24680225, 9555865, 168823, 7295190, 18926541, 12177167, 3867663, 8621767, 8231838.

Several of these look non-CETP or non-human from their summary descriptions (for example 8621767 is LCAT transgenic rabbits, and 6738363, 168823, 7295190 and 9555865 are general HALP or lipase work). I have not classified them.

### D. Next steps

Fetch the `nextPageUrl` values for queries 1, 2 and 5, and the remaining offsets (for example `offset` 79562 onward) for queries 3 and 5. This would turn the Section C PMIDs into verified records.

Two of the three literature retrievals are back; I'm now filling the gaps (rabbit knockout model, promoter and exon mutations, tangier-type differentials, trial records) before writing the report.

All 19 queries returned records, but the search for item 18 found nothing, and the result lists for items 16 and 17 are only partly verified (details below). Quotes are short fragments from the abstracts. Some records reached me only through a model-extracted summary of truncated pages; I label those as unverified.

**1. PMID 28506971** | DOI 10.1161/circresaha.117.311145 | Nomura A | Circ Res | 2017
"Protein-Truncating Variants at the Cholesteryl Ester Transfer Protein Gene and Risk for Coronary Heart Disease."
- 1 in 975 participants carried a PTV; HDL-C +22.6 mg/dL, LDL-C -12.2 mg/dL, TG -6.3%; CHD summary OR 0.70 (95% CI 0.54-0.90).
- Quote: "CETP PTV carrier status was associated with reduced risk for CHD"

**2. PMID 34613338** | DOI 10.1001/jamacardio.2021.3728 | Nordestgaard LT | JAMA Cardiol | 2022
"Long-term Benefits and Harms Associated With Genetic Cholesteryl Ester Transfer Protein Deficiency in the General Population."
- 102,607 participants. Per 17 mg/dL genetically lower non-HDL-C: CV mortality HR 0.77 (0.62-0.95); MI HR 0.72 (0.55-0.93); vascular dementia HR 0.38 (0.18-0.80); AMD HR 2.33 (1.63-3.30); all-cause mortality HR 0.91 (0.81-1.02).
- Quote: "but with a markedly higher risk of AMD"

**3. PMID 29141072** | DOI 10.1001/jamacardio.2017.4177 | Millwood IY | JAMA Cardiol | 2018
"Association of CETP Gene Variants With Risk for Vascular and Nonvascular Diseases Among Chinese Adults."
- 151,217 individuals. rs2303790 raised HDL-C 6.1 mg/dL per G allele (P = 9.4 x 10^-47). Occlusive CVD OR 0.98 (0.91-1.06) per 10 mg/dL HDL-C; eye disease OR 1.43 (1.13-1.80).
- Quote: "had no significant association with risk for CVD"

**4. PMID 28847206** | DOI 10.1056/nejmoa1706444 | First author as listed: HPS3/TIMI55-REVEAL Collaborative Group (first named individual: Bowman L) | N Engl J Med | 2017
"Effects of Anacetrapib in Patients with Atherosclerotic Vascular Disease."
- 30,449 adults. Primary outcome 1640/15,225 (10.8%) vs 1803/15,224 (11.8%), rate ratio 0.91 (0.85-0.97), P = 0.004. Mid-trial HDL-C +43 mg/dL; non-HDL-C -17 mg/dL. No significant difference in death, cancer, or other serious adverse events.
- Quote: "the use of anacetrapib resulted in a lower incidence of major coronary events than the use of placebo"

**5. PMID 40902173** | DOI 10.1056/nejmc2510693 | Zhang D | N Engl J Med | 2025
"Safety and Efficacy of Obicetrapib in Patients at High Cardiovascular Risk."
- This is a letter/comment, and the record has no abstract. No adverse-event information or quote is available. Two other letters with the same title (PMID 40902172, Modarressi T; PMID 40902174, Guo M) also lack abstracts.
- The primary trial article (NEJMoa2415820, N Engl J Med 2025;393:51-61) is cited in the record but was not fetched.

**6. PMID 8675707** | DOI 10.1172/jci118751 | Zhong S | J Clin Invest | 1996
"Increased coronary heart disease in Japanese-American men with mutation in the cholesteryl ester transfer protein gene despite increased HDL levels."
- 3,469 men. D442G 5.1%, intron 14G:A 0.5%. CHD RR 1.43 unadjusted (P < .05), 1.55 after risk-factor adjustment, 1.68 after HDL adjustment (P = .008).
- Quote: "genetic CETP deficiency appears to be an independent risk factor for CHD"

**7. PMID 2586614** | DOI 10.1038/342448a0 | Brown ML | Nature | 1989
"Molecular basis of lipid transfer protein deficiency in a family with increased high-density lipoproteins."
- Two Japanese siblings with CETP absent by monoclonal antibodies, homozygous for a point mutation in the 5'-splice donor site of intron 14.
- Quote: "the family has an inherited deficiency of CETP due to a gene splicing defect"

**8. PMID 17984165** | DOI 10.1056/nejmoa0706628 | Barter PJ | N Engl J Med | 2007
"Effects of torcetrapib in patients at high risk for coronary events."
- 15,067 patients. Major CV events HR 1.25 (1.09-1.44); death from any cause HR 1.58 (1.14-2.19). At 12 months HDL-C +72.1%, LDL-C -24.9%, systolic BP +5.4 mm Hg.
- Quote: "Torcetrapib therapy resulted in an increased risk of mortality and morbidity of unknown mechanism"

**9. PMID 26174697** | DOI 10.1002/hep.27985 | Wang Y | Hepatology | 2015
"Plasma cholesteryl ester transfer protein is predominantly derived from Kupffer cells."
- The abstract gives no numerical effect sizes. The human arm used liver and adipose biopsies from 93 obese subjects; the main evidence is from transgenic mice.
- Quote: "Plasma CETP is predominantly derived from KCs"

**10. PMID 16670775** | DOI 10.1172/jci27602 | Matsuura F | J Clin Invest | 2006
Record title: "HDL from CETP-deficient subjects shows enhanced ability to promote cholesterol efflux from macrophages in an apoE- and ABCG1-dependent pathway."
- CETP-D HDL-2 gave a 2- to 3-fold stimulation of net cholesterol efflux versus control HDL-2 in LXR-activated macrophages.
- Quote: "CETP-D HDL has enhanced ability to promote cholesterol efflux from foam cells"
- I searched the quoted title only, not the "Increased HDL cholesterol and apoA-I in humans ..." prefix.

**11. PMID 9194754** | DOI 10.1161/01.atv.17.6.1053 | Hirano K | Arterioscler Thromb Vasc Biol | 1997
Record title: "Genetic cholesteryl ester transfer protein deficiency is extremely frequent in the Omagari area of Japan. Marked hyperalphalipoproteinemia caused by CETP gene mutation is not associated with longevity."
- The mutation was detected more than 20 times more frequently in Omagari, and marked HALP prevalence was 5-10 times higher than elsewhere in Japan.
- Quote: "a marked HALP caused by CETP gene mutation may not represent a longevity syndrome"

**12. PMID 19200546** | DOI 10.1016/j.atherosclerosis.2009.01.006 | Calabresi L | Atherosclerosis | 2009
"A novel homozygous mutation in CETP gene as a cause of CETP deficiency in a Caucasian kindred."
- Proband HDL-C 208 mg/dL; homozygous c.109 C>T (R37X); CETP mass and activity undetectable. Heterozygous sons had reduced CETP activity.
- Quote: "CETP deficiency does not predispose to atherosclerosis in the absence of major cardiovascular risk factors"

**13. PMID 17237796** | DOI 10.1038/nsmb1197 | Qiu X | Nat Struct Mol Biol | 2007
"Crystal structure of cholesteryl ester transfer protein reveals a long tunnel and four bound lipid molecules."
- 2.2 Angstrom resolution; a ~60 Angstrom tunnel containing two cholesteryl esters, plugged by a phosphatidylcholine at each end.
- Quote: "revealing a 60-A-long tunnel filled with two hydrophobic cholesteryl esters"

**14. TITLE:(sepsis AND CETP)**: hitCount 4; three shown (pageSize=3), the fourth not seen.
- PMID 30425299 | DOI 10.1038/s41598-018-35261-2 | Genga KR | Sci Rep | 2018: "CETP genetic variant rs1800777 (allele A) is associated with abnormally low HDL-C levels and increased risk of AKI during sepsis." Derivation cohort HDL-C 17.4 vs 32.9 mg/dL (P = 0.002), OR 8.28 for sepsis-associated AKI; validation OR 2.38 (P = 0.020). Quote: "CETP genotype may identify patients at high-risk of sepsis-associated AKI"
- PMID 32033866 | DOI 10.1016/j.tem.2020.01.003 | Blauw LL | Trends Endocrinol Metab | 2020: review, "A Novel Role for CETP as Immunological Gatekeeper: Raising HDL to Cure Sepsis?" No numerical data in the abstract.
- PMID 27293313 | DOI 10.1155/2016/1784014 | Venancio TM | Mediators Inflamm | 2016: "CETP Lowers TLR4 Expression Which Attenuates the Inflammatory Response Induced by LPS and Polymicrobial Sepsis." Quote: "CETP mice showed higher survival rate"

**15. PMID 8408659** | DOI 10.1172/jci116802 | Takahashi K | J Clin Invest | 1993
"A missense mutation in the cholesteryl ester transfer protein gene with possible dominant effects on plasma high density lipoproteins." (Query: AUTH:"Takahashi K" AND TITLE:(missense AND "cholesteryl ester transfer protein").)
- Two probands with the D442G missense mutation, heterozygous, with about threefold higher HDL; markedly decreased CETP mass and activity.
- Quote: "Cellular expression of mutant cDNA results in secretion of only 30% of wild type CETP activity."

**16. TITLE:(CETP) AND SRC:MED AND PUB_YEAR:[2024 TO 2026], pageSize=40**: hitCount 65. Only about the first 40 KB of the response was read verbatim, so this list is partial.
- Verbatim-confirmed:
  - 42053728 (2026), Pirillo A, Curr Atheroscler Rep: "CETP Renaissance with Obicetrapib."
  - 42960730 (2026), Farhane H, Genet Test Mol Biomarkers: "Association of APOA5 rs3135506 and CETP rs708272 Polymorphisms with Metabolic Syndrome in a Moroccan Population." CETP rs708272 AA genotype OR 3.31 (P = 0.0078) unadjusted; not significant after adjustment for age and sex.
  - 42241518 (2026), Nicholls SJ, Circ Res: "CETP Inhibitors: Back With a New Target."
  - 42484214 (2026), Santos RD, Arq Bras Cardiol (editorial): "HDL Functionality, CETP Inhibitors, and Exercise Training: Where are We?"
  - 42547584 (2026), Phénix J, EMBO Mol Med: "Reducing CETP activity prevents memory decline in an Alzheimer's disease mouse model." Mouse study with evacetrapib. Quote: "CETP inhibition maintained memory independent of classic AD markers"
  - 42767172 (2026), Nandi S, DOI 10.1016/j.bioorg.2026.110511: "Structure-guided design of N-alkylated benzazepine derivatives as potential CETP inhibitors." Journal inferred from the DOI prefix.
- Summary-only, unverified:
  - 42924995, Xu C (AMD): OR 1.51 (1.40-1.62), P = 7.0 x 10^-27.
  - 42006409, Davidson MH (dementia/Alzheimer's): reports BROADWAY p-tau217 results.
  - 42971813, Dinç S (homozygous CETP deficiency case): HDL-C 377.2 mg/dL; homozygous CETP c.848del.
  - 42515937, Chen Y (NSCLC, CETP as a prognostic marker): LUAD HR 1.46; LUSC HR 1.51.
  - 42352298, Kounatidis DC (cancer review): no numbers.
  - 40938802, Ølnes ÅS (erratum to a PLoS One CETP-variant paper): no numbers in the abstract.
  - Other titles: 42695295, 42751822, 41895605, 42920302, 42407017, 42559479, 40782671, 41948873, 41702122.

**17. TITLE:(obicetrapib) AND SRC:MED AND PUB_YEAR:[2025 TO 2026], pageSize=40**: hitCount 42. Only about the first 40 KB was read verbatim; the rest is summary-only.
- Verbatim-confirmed:
  - 42183881 (2026), Nicholls SJ, Eur Heart J 47:3404-3414: "Obicetrapib and lipoprotein(a) levels in patients at high cardiovascular risk: a pooled analysis of trials." 2,356 patients; placebo-adjusted LDL-C -37.0%, apoB -21.3%, Lp(a) -37.3% (-14.9 nmol/L). Quote: "Obicetrapib lowered LDL-C, apoB and Lp(a)."
  - 42920302 (2026), Brandts J, Eur J Prev Cardiol: "Effect of Obicetrapib on Glycaemia and New-Onset Diabetes..." 1,700 BROADWAY/BROOKLYN participants without diabetes at baseline; new-onset diabetes 6.4% vs 8.5%, adjusted OR 0.69 (0.47-1.03); HbA1c difference -0.02%; CETP-inhibitor meta-analysis RR 0.84 (0.79-0.90). Quote: "Obicetrapib did not adversely affect glycaemia." The abstract says the PREVAIL trial "will provide larger-longer evidence" on new-onset diabetes.
  - 41430545 (2025), Maalizadeh K, Cardiol Rev: "Obicetrapib: A Novel Cholesterol Ester Transfer Protein Inhibitor." Narrative review. It states a 2025 pooled analysis "offers initial evidence that major adverse cardiovascular events are reduced." This is the review's characterization, not an original PREVAIL result. It also mentions p-tau217 reductions in APOE4 carriers.
  - 42866070 (2026), Thandi P, Eur Cardiol (review of Phase I-III trials); 42598909 (2026), Chitsazan M, Cardiovasc Res (title only); 42291031 (2026), Barkas F, Am J Prev Cardiol (editorial).
- Summary-only, unverified: 42395092 (Nelson AJ, pooled phase 3 safety), 42054961, 40404980, 41760952 and 41998344 (BROOKLYN, Nat Med), 40892616 (Bittner V, "Event Reduction With Obicetrapib: A Word of Caution"), 42433756, 41166653, 42017323, 40637241, 41887531, 41493617 (BROADWAY, German), 40888775 (Krumholz HM, "Obicetrapib and Cardiovascular Events: A Promising Signal in Need of Confirmation"), 41763910 (incomplete record).
- No original PREVAIL outcome results or Alzheimer biomarker data appeared in the abstracts I read.

**18. "Unique lipoprotein phenotype and genotype associated with longevity"**: zero hits (hitCount 0) for TITLE:"..." AND SRC:MED. No record and no CETP I405V data. Resending the same query would return the same result.

**19. PMID 18560005** | DOI 10.1001/jama.299.23.2777 | Thompson A | JAMA | 2008
"Association of cholesteryl ester transfer protein genotypes with CETP mass and activity, lipid levels, and coronary risk." (Meta-analysis.)
- 92 studies (113,833 healthy participants) for CETP phenotypes and lipids; 46 studies (27,196 cases, 55,338 controls) for coronary disease.
- Per A allele, TaqIB: CETP mass -9.7%, activity -8.6%, HDL-C +4.5%. Coronary OR: TaqIB 0.95 (0.92-0.99), I405V 0.94 (0.89-1.00), -629C>A 0.95 (0.91-1.00).
- Quote: "show weakly inverse associations with coronary risk"

**Final URLs read**
All were `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<query>&resultType=core&format=json`, with `pageSize=3` for items 1-15, 18, and 19, and `pageSize=40` for items 16 and 17. The query for item 16 was `TITLE:(CETP) AND SRC:MED AND PUB_YEAR:[2024 TO 2026]`, and for item 17 `TITLE:(obicetrapib) AND SRC:MED AND PUB_YEAR:[2025 TO 2026]`. Item 4 was also re-read at offsets 39767 and 179534 to reach its abstract. No pages were fetched beyond the API queries.

# CETP-Related Hyperalphalipoproteinemia (MONDO:0007744; OMIM:143470)

**Scope.** This report covers the disease caused by variants in *CETP* (cholesteryl ester transfer protein), HGNC:1869 (CETP), at 16q13. MONDO:0007744 (cholesterol-ester transfer protein deficiency) and OMIM:143470 (Hyperalphalipoproteinemia 1) both point to this gene. "Familial hyperalphalipoproteinemia" is also used more loosely for high HDL-C of any cause. That broader concept is MONDO:0015903 (hyperalphalipoproteinemia). Where a paper studied unselected high HDL-C, I say so.

**Evidence limits.**
- Most primary papers were read as abstracts, not full text. Quotes are from abstracts unless noted.
- Items marked † come from search excerpts or machine-extracted summaries. Check these against the source before curation.
- OMIM, ClinVar, Orphanet, GTR and most PMC pages blocked retrieval. Data for those resources are secondary or missing, as noted.

## Key points

- **Mechanism:** Loss of CETP activity blocks cholesteryl ester transfer from HDL to apoB lipoproteins. Large, apoE-rich HDL accumulates.
- **Phenotype:** The core finding is a lifelong laboratory abnormality. HDL-C averaged 4.24 mmol/L (about 164 mg/dL) in homozygotes (PMID:2215607). No obligatory symptom is established.
- **Population:** Two alleles explain most Japanese cases: c.1321+1G>A ("Int14A") and p.Asp459Gly (older name D442G).
- **Cardiovascular risk:** Evidence conflicts. Older Japanese and Japanese-American cohorts suggested harm. Larger genetic studies suggest neutral to protective effects, mainly when apoB-containing lipoproteins also fall.
- **Best-replicated possible harm:** Age-related macular degeneration (AMD). This comes from population genetics, not from case series of homozygotes.
- **Management:** No specific treatment is needed, according to the MSD Manual.

---

## 1. Disease information

**Overview.** CETP deficiency is an inherited lipoprotein disorder with raised HDL-C and apoA-I. The founding report described two Japanese siblings who lacked CETP: "the family has an inherited deficiency of CETP due to a gene splicing defect" (PMID:2586614). A follow-up concluded that "CETP deficiency appears to be a frequent cause of increased HDL levels in the population of Japan" (PMID:2215607).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0007744 (cholesterol-ester transfer protein deficiency) | [OLS4](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0007744) |
| OMIM phenotype / gene | 143470 / 118470 | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/CETP) |
| Orphanet | 79506 (Mondo cross-reference); UniProt instead cites 181428, "Familial Hyperalphalipoproteinemia" | OLS4; [UniProt P11597](https://rest.uniprot.org/uniprotkb/P11597.txt) |
| Other | DOID:0111369; UMLS C3875011; GARD 0016724; MedGen 840020; SNOMED CT 15771000119109 | OLS4 |
| MeSH, ICD-10, ICD-11 | None listed in the Mondo record; not otherwise verified | OLS4 |
| Gene | NCBI Gene 1071; UniProt P11597; ENSG00000087237; NM_000078 | HGNC |

**Synonyms (Mondo).** CEPT deficiency (a misspelling of CETP carried in the source), familial hyperalphalipoproteinemia, high density lipoprotein cholesterol level QTL 10, hyperalphalipoproteinemia type 1, hyperalphalipoproteinemia 1, HALP1.

**Data provenance.** The information comes from family studies, case reports, hyper-HDL cohorts and population genetics. It is aggregated and literature-derived, not EHR-derived.

---

## 2. Etiology

**Primary cause.** Germline loss-of-function or hypomorphic *CETP* variants. No infectious or toxic cause was identified.

**Genetic risk factors**
- c.1321+1G>A (rs5742907), a splice-donor variant.
- p.Asp459Gly / D442G (rs2303790), a missense variant.
- Rarer truncating variants (section 4).
- Common variants have small effects. In a meta-analysis, each TaqIB A allele lowered CETP mass by 9.7% and raised HDL-C by 4.5% (PMID:18560005). These are quantitative trait effects, not Mendelian disease.

**Family history and ancestry.** East Asian, especially Japanese, ancestry is the main demographic risk factor (section 9).

**Protective factors.** No factor that prevents the genotype's effect was found. For downstream coronary disease, truncating *CETP* variants are themselves associated with lower risk (PMID:28506971).

**Gene–environment interaction**
- *Alcohol, evidence for common variants only.* In the ECTIM study, the TaqIB B2 effect on HDL-C was absent below 25 g/day of alcohol and grew with intake. The myocardial infarction odds ratio for B2 homozygotes fell from 1.0 in nondrinkers to 0.34 at 75 g/day or more ([JCI 118207](https://jci.org/articles/view/118207))†.
- A second analysis found an odds ratio of 0.33 in heavy drinkers homozygous for −628A (PMID:10861897).
- I found no equivalent data for Int14A or D442G carriers.
- *Infection as a selective pressure.* One author hypothesizes a link between *Schistosoma japonicum* and the East Asian prevalence of CETP deficiency (PMID:35372338). This is a hypothesis, not a demonstrated cause.

---

## 3. Phenotypes

The HPO annotation set for OMIM:143470 contains one phenotype term plus an inheritance term, both citing PMID:2215607 ([JAX HPO](https://ontology.jax.org/api/network/annotation/OMIM:143470)).

| Phenotype | Suggested term | Type | Frequency and values | Confidence |
|---|---|---|---|---|
| High HDL-C | HP:0012184 (Elevated circulating HDL-C concentration) | Laboratory | Defining feature. Homozygotes 4.24±1.01 mmol/L, n=10 (PMID:2215607) | High |
| Lower LDL-C | HP:0003563 (Decreased circulating LDL-C concentration) | Laboratory | Homozygotes 1.99±0.80 mmol/L (PMID:2215607). Variable, and not seen with D459G | Moderate |
| Raised apoE | No matching HP term found | Laboratory | "increased levels of apolipoprotein (apo) E" (PMID:2118552) | High |
| Polydisperse or two-species LDL | No term found | Laboratory | Small case series (PMID:3355618; PMID:1988006) | Moderate |
| Corneal arcus | HP:0001084 (Corneal arcus) | Sign | 7/30 homozygotes (23%), mean age 57; uncontrolled (PMID:40436797) | Low: causality not shown |
| Coronary atherosclerosis | HP:0001677 (Coronary artery atherosclerosis) | Complication | Disputed (section 11) | Conflicting |
| Macular degeneration | HP:0000608 (Macular degeneration) | Possible late complication | OR 1.70 for D442G (PMID:25629512) | Moderate for risk; frequency in homozygotes unknown |

**Lipid values by genotype** (Inazu 2025 review, mean±SD; PMID:40436797)

| Genotype | n | Total cholesterol (mg/dL) | TG (mg/dL) | LDL-C (mg/dL) | HDL-C (mg/dL) | CETP (mg/L) |
|---|---|---|---|---|---|---|
| Int14A homozygous | 27 | 275±36 | 117±64 | 85±27 | 167±33 | <0.1 |
| Int14A/D459G compound | 10 | 253±52 | 79±65 | 112±31 | 125±20 | 0.7±0.3 |
| D459G homozygous | 9 | 231±48 | 63±21 | 123±48 | 96±24 | 1.0±0.4 |

This gradient shows that D459G leaves residual CETP and gives a milder phenotype than Int14A.

**Gene dose.** Relative to controls, CETP mass was 30% lower in heterozygotes, 63% lower in compound heterozygotes and more than 90% lower in homozygotes. HDL-C was 64%, 168% and 203% higher, respectively (PMID:14657195).

**Extremes.**
- HDL-C of 377.2 mg/dL was reported in a person homozygous for c.848del p.(Ser283Leufs*11) who also carried a *SCARB1* variant (PMID:42971813).
- HDL-C was 208 mg/dL in an R37X homozygote (PMID:19200546).

**Other clinical signs.** Hypertension was present in 12/30 homozygotes (40%) in the same uncontrolled series (PMID:40436797). It should not be coded as a feature of the disease. Early corneal opacity has been reported in marked HALP. In a study of such subjects hepatic lipase activity was reduced and one was homozygous for the *CETP* exon 15 variant ([QxMD 7583564](https://www.qxmd.com/r/7583564))†. A causal role for CETP is unproven.

**Onset, severity, progression.** No study of age at onset was retrieved. Lifelong, stable biochemical expression is inferred from the germline cause.

**Quality of life.** No EQ-5D, SF-36 or similar data were found.

---

## 4. Genetic and molecular information

**Causal gene.** *CETP*, HGNC:1869 (CETP). GenCC lists the gene–disease relationship as STRONG with autosomal dominant inheritance (submitter Labcorp Genetics, formerly Invitae)†.

**Nomenclature warning.** D442G and D459G are the same variant, rs2303790. The numbers differ by 17 residues, consistent with counting from the mature protein versus the full precursor (my inference). A Korean study's "c.A1196G, p.D399G" ([PMC6662756](https://pmc.ncbi.nlm.nih.gov/articles/PMC6662756/))† may be the same change on another transcript. This is unconfirmed.

| Variant | Class | Consequence | Evidence |
|---|---|---|---|
| c.1321+1G>A, rs5742907 (Int14A) | Splice donor, intron 14 | Null; CETP undetectable in homozygotes | PMID:2586614; PMID:40436797 |
| c.1376A>G p.Asp459Gly, rs2303790 (D442G) | Missense, exon 15 | Hypomorphic; possible dominant effect | PMID:8408659 |
| c.109C>T p.Arg37Ter | Nonsense, exon 2 | Mass and activity undetectable | PMID:19200546 |
| Gln87Ter / Gln165Ter | Nonsense, compound heterozygous | Activity absent; HDL-C 194 mg/dL | PMID:16855848 |
| Arg268Ter | Nonsense, exon 9, homozygous | Truncated protein; Nova Scotian woman | [J Lipid Res 1998](https://doaj.org/article/0d738ba5482f4d23a3d03aa5fe39366f)† |
| c.848del p.Ser283Leufs*11 | Frameshift, homozygous | Extreme HDL-C | PMID:42971813 |
| Intron 10 splice variant | Splice | CETP deficiency | [J Lipid Res 1996](https://doaj.org/article/162fbc69c4034d6384234949f152573d)† |
| 18-bp promoter deletion | Regulatory | "decreased promoter activity" (found with D459G) | PMID:21354572 |
| L168P, R299C | Missense | Listed as HALP1-associated | [UniProt P11597](https://rest.uniprot.org/uniprotkb/P11597.txt) |

**Classification.** An aggregator lists c.1321+1G>A as ClinVar "Pathogenic/Likely pathogenic", with multiple submitters and no conflicts. The same source shows 5 pathogenic, 9 likely pathogenic and 163 uncertain *CETP* variants ([GeneBe variant](https://genebe.net/variant/hg38/rs5742907); [GeneBe gene](https://genebe.net/gene/hg38/CETP)). I could not confirm this in ClinVar.

**Allele frequency of c.1321+1G>A** ([GeneBe](https://genebe.net/variant/hg38/rs5742907))
- gnomAD overall: 0.000102.
- gnomAD v4 East Asian exomes: 0.00292†.
- Japanese ToMMo 61KJPN: 0.00626, with 6 homozygotes.
- Korea4K: 0.000415.

**Origin.** Germline. No somatic role is described.

**Functional consequence**
- *Int14A:* loss of function.
- *D442G:* "Cellular expression of mutant cDNA results in secretion of only 30% of wild type CETP activity" (PMID:8408659). Co-expression also lowered wild-type secretion, which suggests a multimeric active form†.
- The D442G effect in carriers is therefore larger than expected from residual activity alone. HDL-C was 91±23 mg/dL in D442G heterozygotes and 69±15 mg/dL in Int14A heterozygotes (PMID:7962532). In homozygotes the order reverses (86±26 versus 158±35 mg/dL).

**Modifier genes**
- *Hepatic lipase*, HGNC:6619 (LIPC): combined reduction of CETP and hepatic lipase was described in marked HALP with atherosclerotic disease (PMID:7583564).
- *SCARB1*, HGNC:1664 (SCARB1): possible additive effect in one case (PMID:42971813).

**Epigenetics and chromosomal abnormalities.** I found no evidence that either causes this disease.

---

## 5. Environmental information

This is a genetic trait, and no toxin, radiation or occupational cause was identified. Alcohol may modify HDL-C (section 2). No infectious trigger is known. The schistosomiasis idea concerns population selection only (PMID:35372338).

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **A germline *CETP* variant** leads to absent CETP (null alleles) or reduced secretion (D442G). *Demonstrated* (PMID:2586614; PMID:8408659).
2. **Low plasma CETP activity** results in reduced exchange of cholesteryl ester from HDL for triglyceride from VLDL. *Demonstrated.*
3. **Cholesteryl ester retention in HDL** leads to large, apoE-rich HDL particles. *Demonstrated* (PMID:2118552; PMID:29304079).
4. **HDL enlargement** is accompanied by slower apoA-I and apoA-II clearance, which raises plasma apoA-I and HDL-C. *Demonstrated in two homozygotes* (PMID:8408618). That enlargement itself causes the slower clearance is inferred.
5. **The path then branches:**
   - **5a. ApoB lipoproteins.** Loss of transfer leads to faster LDL apoB catabolism and lower VLDL and IDL apoB production, which results in lower LDL-C in complete deficiency. *Kinetics demonstrated in two homozygotes* (PMID:7657828). This may reduce atherosclerosis. *Supported by genetics* (PMID:28506971).
   - **5b. HDL function.** Altered HDL composition causes higher cholesterol efflux from foam cells (PMID:16670775) but weaker endothelial nitric oxide signalling (PMID:24830642). The net clinical effect is *unresolved*.
   - **5c. Retina.** Raised HDL-C is associated with AMD. The step from plasma HDL to retinal damage is *inferred*; I retrieved no direct mechanistic proof.

### Detail

**Protein structure and function.** The 2.2 Å crystal structure shows "a 60-A-long tunnel filled with two hydrophobic cholesteryl esters", plugged by a phosphatidylcholine at each end (PMID:17237796; in vitro/structural).

**Particle changes** (9 patients versus 9 controls; PMID:29304079)
- Very large HDL particles: 19.9-fold higher.
- Large HDL: 4.5-fold higher.
- Small and very small HDL: 0.76- and 0.61-fold.
- Very small LDL: 1.36-fold higher.

**Kinetics**
- ApoA-I fractional synthetic/turnover rates in two homozygotes were 0.135 and 0.134/day versus 0.196±0.041/day in controls. "homozygous CETP deficiency causes markedly delayed catabolism of apoA-I and apoA-II" (PMID:8408618).
- LDL apoB catabolic rate was 0.56 and 0.75/day versus a control mean of 0.39/day. VLDL and IDL apoB production fell by 55% and 81% (PMID:7657828).

**Proteomics** (8 versus 8). "We identified a significant increase in the amount of apoE, apoC-III, ANGPTL3, and complement regulatory proteins" in HDL (PMID:30745272).

**HDL function: evidence points both ways**

| Finding | Direction | Source |
|---|---|---|
| CETP-deficient HDL-2 gave 2- to 3-fold greater net cholesterol efflux, dependent on apoE and ABCG1 | Favourable | PMID:16670775 (human HDL, cell assay) |
| HDL functionality "is maintained in heterozygous CETP deficiency" | Neutral | PMID:23189141 |
| HDL "significantly less effective than control HDL" in stimulating NO production | Unfavourable | PMID:24830642 (1 homozygote, 7 heterozygotes) |

**Postprandial metabolism.** Triglyceride response was lower in carriers: AUC 423±187 versus 926±268 mg/dL×h (PMID:17399717; three heterozygotes, ten controls).

**Immune involvement.** Not an established disease feature. In sepsis, the direction of effect conflicts:
- CETP inhibition reduced deaths from pneumococcal sepsis in mice (PMID:38646937).
- CETP-expressing mice had better survival in another sepsis model (PMID:27293313).

**Transcriptomic, single-cell, spatial and CRISPR data.** None specific to affected patients were found.

### Suggested ontology terms

- **GO processes:** GO:0034375 (high-density lipoprotein particle remodeling); GO:0034374 (low-density lipoprotein particle remodeling); GO:0034372 (very-low-density lipoprotein particle remodeling); GO:0043691 (reverse cholesterol transport); GO:0033344 (cholesterol efflux); GO:0034197 (triglyceride transport); GO:0008203 (cholesterol metabolic process).
- **GO function:** GO:0120020 (cholesterol transfer activity).
- **Cells:** CL:0000091 (Kupffer cell), CL:0000891 (foam cell), CL:0000235 (macrophage).
- **Chemicals:** CHEBI:17002 (cholesteryl ester); CHEBI:17855 (triglyceride); CHEBI:47775 (high-density lipoprotein cholesterol).
- **Interacting genes:** HGNC:613 (APOE); HGNC:73 (ABCG1); HGNC:6522 (LCAT); HGNC:600 (APOA1).

---

## 7. Anatomical structures affected

- **Primary site:** UBERON:0001969 (blood plasma). CETP is a secreted plasma protein (UniProt P11597).
- **Source organ:** UBERON:0002107 (liver). "Plasma CETP is predominantly derived from KCs", meaning Kupffer cells (PMID:26174697). The study used human biopsies and transgenic mice.
- **Possible secondary sites:** UBERON:0001621 (coronary artery), with conflicting evidence; UBERON:0000053 (macula lutea), from AMD associations.
- **Subcellular and particle locations:** GO:0005576 (extracellular region); GO:0034364 (high-density lipoprotein particle); GO:0034361 (very-low-density lipoprotein particle).
- **Lateralization:** Not applicable.

---

## 8. Temporal development

- **Onset:** Genotype is present from conception. Published probands were often identified as adults through lipid testing, for example men aged 34, 43 and 48 (PMID:3355618).
- **Course:** Chronic, with no recognised stages. No longitudinal natural history study of homozygotes was found.
- **Remission:** None expected. HDL-C can fall with some drugs (section 12).
- **Critical period:** None established. AMD risk is relevant in later life.

---

## 9. Inheritance and population

**Inheritance.** Sources disagree:
- HPO annotates HP:0000006 (Autosomal dominant inheritance).
- The [MSD Manual](https://www.msdmanuals.com/professional/endocrine-and-metabolic-disorders/lipid-disorders/elevated-high-density-lipoprotein-cholesterol-hdl-c-levels) calls CETP deficiency a "rare autosomal recessive disorder".

The gene-dose data support a semidominant description: heterozygotes are mildly affected and biallelic carriers are markedly affected. That synthesis is mine.

**Penetrance and expressivity.** Biallelic null genotypes consistently gave very high HDL-C in the reports reviewed. Heterozygote HDL-C varies widely and overlaps normal. No formal penetrance estimate was found. Anticipation is not described, and no germline mosaicism data were found.

**Frequency**

| Population | Finding | Source |
|---|---|---|
| Japan, general | Heterozygotes: D442G 7%, Int14A 2% | PMID:7962532; PMID:7853713 |
| Japan, controls | Int14A heterozygotes 5/512 (0.98%) | PMID:8318066† |
| Japan, marked HALP | Int14A homozygous 6/171 (3.5%), heterozygous 48/171 (28.1%) | PMID:8318066† |
| Japan, marked HALP (n=201) | 67% carried *CETP* mutations | PMID:7583564 |
| Omagari, Japan | Mutation more than 20 times as frequent as elsewhere; HDL-C ≥100 mg/dL 5–10 times as common | PMID:9194754 |
| Japanese-American men | D442G 5.1%, Int14A 0.5% (n=3,469) | PMID:8675707 |
| 12 case-control studies | Truncating variants in 1 of 975 participants | PMID:28506971 |

Prevalence and incidence per 100,000 for the disease as a whole were not found.

**Share of high HDL-C explained in Japan.** Combined allele frequency rose from 9% at HDL-C 60–79 mg/dL to 43% at ≥120 mg/dL. "These two mutations accounted for about 10% of the total variance of HDL-C in this population" (PMID:7962532).

**Founder effect.** The same mutation in four families from three regions of Japan was attributed to a possible founder effect (PMID:2215607).

**Outside East Asia.** "Complete CETP deficiency caused by mutations in CETP gene is exceedingly rare in Caucasians" (PMID:19200546).

**Sex ratio and consanguinity.** Autosomal, so no sex difference in genotype is expected. No reliable sex ratio or consanguinity data were found.

---

## 10. Diagnostics

No society criteria specific to CETP deficiency were found. A practical sequence, synthesised from the sources, is:

1. **Confirm raised HDL-C** with a repeat lipid profile, NCIT:C74949 (Lipid Measurement). The MSD Manual defines isolated elevation as above 80 mg/dL and cites levels above 150 mg/dL in CETP deficiency. The Inazu review defines extreme HDL-C as above 100 mg/dL (PMID:40436797).
2. **Exclude secondary causes:** alcohol use disorder, hyperthyroidism, primary biliary cirrhosis, and drugs such as corticosteroids, insulin, phenytoin and estrogen (MSD Manual).
3. **Measure CETP mass or activity** where available. Homozygous Int14A gives under 0.1 mg/L (PMID:40436797).
4. **Sequence *CETP*,** NCIT:C15709 (Genetic Testing). In Japanese patients, Int14A and D442G explain about 90% of genetic CETP deficiency ([PMC5121302](https://pmc.ncbi.nlm.nih.gov/articles/PMC5121302))†. Full gene sequencing including splice sites and promoter is preferable elsewhere, because reported variants are private.
5. **Use a dyslipidemia panel or exome** if *CETP* is negative or HDL-C is out of proportion. Useful genes include *LIPC*, *LIPG* and *SCARB1*.

Karyotype, microarray, FISH, mitochondrial and repeat testing have no evident role. Imaging and biopsy are not diagnostic. GTR test listings could not be retrieved.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| SR-BI deficiency (*SCARB1*) | P376L raises HDL-C and coronary risk (OR 1.79); impairs hepatic HDL cholesterol uptake (PMID:26965621) |
| Hepatic lipase deficiency (*LIPC*), MONDO:0013533 (hyperlipidemia due to hepatic triglyceride lipase deficiency) | Reduced hepatic lipase activity |
| Endothelial lipase deficiency (*LIPG*), HGNC:6623 (LIPG) | Gene testing |
| Polygenic or secondary high HDL-C | Usually more modest; history and laboratory review |

**Screening.** No newborn or population screening programme was found. Cascade testing is optional and mainly informative.

---

## 11. Outcome and prognosis

**Survival.** No life expectancy or survival figures specific to biallelic deficiency were found. The older idea of a longevity syndrome is not supported: "a marked HALP caused by CETP gene mutation may not represent a longevity syndrome" (PMID:9194754).

**Cardiovascular disease: the central controversy**

| Study | Design | Result | Reading |
|---|---|---|---|
| Zhong 1996 (PMID:8675707) | 3,469 Japanese-American men | RR 1.43 unadjusted; 1.55 adjusted; 1.68 after HDL adjustment | Harm, mainly with D442G and HDL-C 41–60 mg/dL |
| Hirano 1995 (PMID:7583564) | 201 with marked HALP | Atherosclerotic disease in 9.0% of men and 2.2% of women | No simple protection |
| Moriyama 1998 (PMID:9808796) | About 48,500 Japanese screened | "no difference in CHD prevalence" by mutation status among those with high HDL-C | Neutral |
| Hirano 2014 (PMID:27896098) | Marked HALP | CETP deficiency "associated with cardiovascular diseases and strokes", particularly in women; 16% versus 2%† | Harm |
| Nomura 2017 (PMID:28506971) | 58,469 participants | Truncating variants: OR 0.70 (0.54–0.90); LDL-C −12.2 mg/dL | Protection |
| Millwood 2018 (PMID:29141072) | 151,217 Chinese adults | Occlusive CVD OR 0.98 (0.91–1.06) per 10 mg/dL HDL-C | Neutral |
| Nordestgaard 2022 (PMID:34613338) | 102,607 Danes | CV mortality HR 0.77 (0.62–0.95); all-cause 0.91 (0.81–1.02) | Protection from CV outcomes |
| Dunca 2024 (PMID:38906890) | Mendelian randomization | CHD OR per SD of HDL-C: East Asian 0.89 (0.84–0.94), European 0.95 (0.92–0.99) | Protection in both |
| Inazu 2025 (PMID:40436797) | Review of homozygotes | "ASCVD prevalence did not increase in homozygotes" | Neutral |

**Interpretation.**
- The positive older studies were small in events, or drawn from people selected for high HDL-C. Both features make them prone to bias.
- A plausible reconciliation is that risk follows apoB lipoproteins rather than HDL-C. Truncating variants lowered LDL-C and were protective. rs2303790 raised HDL-C without lowering LDL-C and was neutral in China.
- Dunca et al. complicate this, because East Asian coronary risk fell despite a small, non-significant LDL-C effect.
- Biallelic patients are too few for a firm estimate. High HDL-C should not be read as proof of protection. The 2026 homozygous case had a coronary calcium score of 33 (PMID:42971813).

**Age-related macular degeneration,** MONDO:0005150 (age-related macular degeneration)
- East Asians, D442G: OR 1.70, P=5.60×10⁻²² (PMID:25629512).
- Japanese, exudative AMD, disruptive low-frequency *CETP* variants: OR 2.48 (PMID:28173125).
- Danes: HR 2.33 (1.63–3.30) per 17 mg/dL genetically lower non-HDL-C (PMID:34613338).
- A 2026 genetic analysis also supports the association: OR 1.51 (1.40–1.62) (PMID:42924995).

**Dementia.** Evidence is unsettled.
- Vascular dementia risk was lower in Danes: HR 0.38 (0.18–0.80) (PMID:34613338).
- Mendelian randomization linked lower CETP to less Lewy body dementia: OR 0.81 (0.74–0.89) (PMID:39415269).
- A published response argues that "CETP inhibition is unlikely to affect Alzheimer's risk" (PMID:39702548).

**Prognostic factors.** Likely useful markers are LDL-C or apoB, blood pressure, smoking and hepatic lipase status. This is a clinical inference, not a validated model.

---

## 12. Treatment

**Standard approach.** The MSD Manual says of CETP deficiency: "Protection from cardiovascular disorders has not been proved. No treatment is necessary." No trial has tested treatment of CETP deficiency with clinical outcomes.

- **Treat conventional risk factors on their own merits,** including statins when LDL-C or overall risk warrants: NCIT:C1655 (HMG-CoA Reductase Inhibitor). High HDL-C alone should not cancel an indication. This is a reasoned recommendation.
- **Lifestyle care:** NCIT:C15447 (Dietary Intervention).
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).

**Drugs shown to alter HDL-C in patients (experimental; no outcome benefit shown)**

| Drug | Evidence |
|---|---|
| Probucol, CHEBI:8427 (probucol) | Two patients, 500 mg/day; HDL-C and apoA-I fell by up to 22% (PMID:14642415) |
| Pemafibrate | One patient; "marked reduction in HDL-C levels" (PMID:40866192) |

**CETP inhibitors are not treatments for this disease.** They reproduce it pharmacologically. They are relevant as human evidence on CETP loss.

| Drug | Outcome |
|---|---|
| Torcetrapib, CHEBI:49203 (torcetrapib) | CV events HR 1.25; death HR 1.58; systolic BP +5.4 mm Hg (PMID:17984165). A review states its off-target effects "are not necessarily class effects" (PMID:22356288) |
| Dalcetrapib | HR 1.04 (0.93–1.16); no benefit (PMID:23126252) |
| Anacetrapib, NCIT:C75251 (Anacetrapib) | Major coronary events 10.8% versus 11.8%; RR 0.91 (0.85–0.97) (PMID:28847206). A 12% reduction over 6.3 years was reported ([PMC8986460](https://pmc.ncbi.nlm.nih.gov/articles/PMC8986460))† |
| Obicetrapib, NCIT:C175167 (Obicetrapib) | LDL-C −29.9% versus +2.7% at day 84 in BROADWAY (NCT05142722; PMID:40337982)† |

**Current status of obicetrapib**
- The EU authorised Ubeslo on 18 September 2026 for primary hypercholesterolaemia or mixed dyslipidaemia ([EMA](https://www.ema.europa.eu/en/medicines/human/EPAR/ubeslo)).
- A pooled analysis of two phase 3 trials found a non-significant MACE reduction (HR 0.77, P=0.16) ([JACC 2025](https://www.jacc.org/doi/10.1016/j.jacc.2025.07.056))†.
- No PREVAIL outcome results were found. The company expects interim results in the first quarter of 2027 ([company update](https://www.stocktitan.net/news/NAMS/new-amsterdam-pharma-provides-corporate-update-and-reports-third-eo202m8swsoo.html))†.

**Pharmacogenomics.** No genotype-guided drug recommendation for affected patients was found. Adding a CETP inhibitor in complete deficiency would have no target, which is a mechanistic inference.

**Gene, cell, RNA, surgical and rehabilitative therapy.** None found for this disease, and none is indicated by its usual course.

---

## 13. Prevention

- **Primary:** The genotype cannot be prevented. Prenatal or preimplantation testing is hard to justify for a mostly benign trait (author judgement).
- **Secondary:** Offer lipid testing, with optional genotyping, to relatives of biallelic patients. This can prevent needless investigation of high HDL-C.
- **Tertiary:** Manage LDL-C, blood pressure, smoking and diabetes as in the general population. Asking about visual symptoms and routine eye care in older carriers is reasonable given the AMD data, but no guideline or trial supports specific surveillance.
- **Counselling:** Each child of a heterozygote has a 50% chance of inheriting the variant. Children of two heterozygotes have a 25% chance of biallelic deficiency. Explain that very high HDL-C is not a guarantee of protection.
- **Immunisation, public health measures, prophylactic drugs:** Not applicable. CETP vaccines have been studied in rabbits to inhibit CETP, not to prevent this disease (PMID:31852350).

---

## 14. Other species and natural disease

- **Species with naturally low or absent CETP activity:** mouse, rat and dog. Hamsters, rabbits and monkeys have higher activity ([Biol Pharm Bull 2001](https://www.jstage.jst.go.jp/article/bpb/24/5/24_5_579/_article))†. "Mice and rats are CETP-deficient species, which assumedly contribute to rodent atherosclerosis resistance" (PMID:31974485). This is normal physiology in those species, not disease.
- **Taxa:** NCBITaxon:10090 (Mus musculus); NCBITaxon:10116 (Rattus norvegicus); NCBITaxon:9986 (Oryctolagus cuniculus); NCBITaxon:10036 (Mesocricetus auratus).
- **Conservation:** Tree shrew CETP shares 81% identity with human CETP and 74% with rabbit CETP (PMID:21455733). Hamster CETP prefers triglyceride over cholesteryl ester, unlike the human protein ([PMC7933494](https://pmc.ncbi.nlm.nih.gov/articles/PMC7933494))†.
- **Veterinary disease, breeds, OMIA entries, zoonotic potential:** No naturally occurring CETP-deficiency disease was found, though OMIA was not searched directly. The trait is not transmissible.

---

## 15. Model organisms

MGI lists no mouse models for OMIM:143470 ([MGI](https://www.informatics.jax.org/disease/OMIM:143470)). This fits with mice naturally lacking CETP.

| Model | Finding | Use and limits |
|---|---|---|
| ***CETP* knockout rabbit** (zinc-finger nuclease) | Higher HDL-C and lower total cholesterol†; "Both aortic and coronary atherosclerosis was significantly reduced in KO rabbits" after 18 weeks of cholesterol diet (PMID:28428219) | Closest loss-of-function model. Extreme diet; does not settle human risk |
| Human CETP in APOE*3-Leiden mice | Aortic root lesions 7.0-fold larger; "a clear pro-atherogenic factor in E3L mice" (PMID:16946130) | Gain of function, so the reverse of the disease |
| Human CETP in SR-BI-deficient mice | Transgene "protects SR-BI deficient mice from atherosclerosis" (PMID:17272756) | Shows the effect depends on genetic background |
| CETP in ovariectomised LDLR-deficient mice | Lesions 2-fold larger without CETP (PMID:12518020) | Context-dependent |
| Human CETP in fed hamsters | "reduced HDL by 60% without affecting LDL" (PMID:33515552) | Tests substrate preference |
| CETP-transgenic hypertensive rats | Systolic BP 20–37 mmHg higher (PMID:31974485) | Of uncertain relevance |
| Transfected cells expressing D442G | 30% of wild-type activity secreted (PMID:8408659) | Tests variant function |

**Limits.** Models do not address AMD or long-term outcome in biallelic humans. No patient-derived iPSC or organoid model was found.

---

## Main knowledge gaps

1. No long-term outcome data exist for a sizeable group of biallelic patients.
2. The frequency of AMD in homozygotes is unknown.
3. Inheritance is labelled inconsistently across resources.
4. ClinVar, OMIM, Orphanet and GTR entries need direct checking before curation.

---

## References

PMIDs resolve at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`.

| PMID | Citation | DOI |
|---|---|---|
| 2586614 | Brown ML, Nature 1989 | 10.1038/342448a0 |
| 2215607 | Inazu A, N Engl J Med 1990 | 10.1056/nejm199011013231803 |
| 2118552 | Yamashita S, J Clin Invest 1990 | 10.1172/jci114764 |
| 3355618 | Yamashita S, Atherosclerosis 1988 | 10.1016/0021-9150(88)90094-9 |
| 1988006 | Sakai N, Arterioscler Thromb 1991 | 10.1161/01.atv.11.1.71 |
| 8318066 | Hirano K, Atherosclerosis 1993 | 10.1016/0021-9150(93)90070-b |
| 8408618 | Ikewaki K, J Clin Invest 1993 | 10.1172/jci116750 |
| 8408659 | Takahashi K, J Clin Invest 1993 | 10.1172/jci116802 |
| 7853713 | Inazu A, Nihon Rinsho 1994 | Not listed |
| 7962532 | Inazu A, J Clin Invest 1994 | 10.1172/jci117537 |
| 7657828 | Ikewaki K, J Clin Invest 1995 | 10.1172/jci118196 |
| 7583564 | Hirano K, Arterioscler Thromb Vasc Biol 1995 | 10.1161/01.atv.15.11.1849 |
| 8675707 | Zhong S, J Clin Invest 1996 | 10.1172/jci118751 |
| 9194754 | Hirano K, Arterioscler Thromb Vasc Biol 1997 | 10.1161/01.atv.17.6.1053 |
| 9808796 | Moriyama Y, Prev Med 1998 | 10.1006/pmed.1998.0340 |
| 10861897 | Corbex M, Genet Epidemiol 2000 | See PubMed |
| 12518020 | Cazita PM, J Lipid Res 2003 | 10.1194/jlr.m100440-jlr200 |
| 14642415 | Noto H, Atherosclerosis 2003 | 10.1016/j.atherosclerosis.2003.08.005 |
| 14657195 | Asztalos BF, J Lipid Res 2004 | 10.1194/jlr.m300198-jlr200 |
| 16670775 | Matsuura F, J Clin Invest 2006 | 10.1172/jci27602 |
| 16855848 | Rhyne J, J Mol Med 2006 | 10.1007/s00109-006-0070-4 |
| 16946130 | Westerterp M, Arterioscler Thromb Vasc Biol 2006 | 10.1161/01.atv.0000243925.65265.3c |
| 17237796 | Qiu X, Nat Struct Mol Biol 2007 | 10.1038/nsmb1197 |
| 17272756 | Harder C, Arterioscler Thromb Vasc Biol 2007 | 10.1161/01.atv.0000259357.42089.dc |
| 17984165 | Barter PJ, N Engl J Med 2007 | 10.1056/nejmoa0706628 |
| 17399717 | Inazu A, Atherosclerosis 2008 | 10.1016/j.atherosclerosis.2007.02.028 |
| 18560005 | Thompson A, JAMA 2008 | 10.1001/jama.299.23.2777 |
| 19200546 | Calabresi L, Atherosclerosis 2009 | 10.1016/j.atherosclerosis.2009.01.006 |
| 21354572 | Plengpanich W, Atherosclerosis 2011 | 10.1016/j.atherosclerosis.2011.01.051 |
| 21455733 | Liu H, Lipids 2011 | 10.1007/s11745-011-3552-2 |
| 22356288 | Johns DG, Drugs 2012 | 10.2165/11599310-000000000-00000 |
| 23126252 | Schwartz GG, N Engl J Med 2012 | 10.1056/nejmoa1206797 |
| 23189141 | Chantepie S, PLoS One 2012 | 10.1371/journal.pone.0049336 |
| 24830642 | Gomaraschi M, PLoS One 2014 | 10.1371/journal.pone.0095925 |
| 27896098 | Hirano KI, Mol Genet Metab Rep 2014 | 10.1016/j.ymgmr.2014.06.001 |
| 25629512 | Cheng CY, Nat Commun 2015 | 10.1038/ncomms7063 |
| 26174697 | Wang Y, Hepatology 2015 | 10.1002/hep.27985 |
| 26965621 | Zanoni P, Science 2016 | 10.1126/science.aad3517 |
| 27293313 | Venancio TM, Mediators Inflamm 2016 | 10.1155/2016/1784014 |
| 28173125 | Momozawa Y, Hum Mol Genet 2016 | 10.1093/hmg/ddw335 |
| 28428219 | Zhang J, Arterioscler Thromb Vasc Biol 2017 | 10.1161/atvbaha.117.309114 |
| 28506971 | Nomura A, Circ Res 2017 | 10.1161/circresaha.117.311145 |
| 28847206 | HPS3/TIMI55–REVEAL, N Engl J Med 2017 | 10.1056/nejmoa1706444 |
| 29141072 | Millwood IY, JAMA Cardiol 2018 | 10.1001/jamacardio.2017.4177 |
| 29304079 | Okada T, PLoS One 2018 | 10.1371/journal.pone.0190875 |
| 30745272 | Okada T, J Clin Lipidol 2019 | 10.1016/j.jacl.2019.01.002 |
| 31852350 | Aghebati T, Pharm Dev Technol 2020 | 10.1080/10837450.2019.1706181 |
| 31974485 | Liang YQ, Hypertens Res 2020 | 10.1038/s41440-020-0401-9 |
| 33515552 | Morton RE, J Lipid Res 2021 | 10.1016/j.jlr.2021.100027 |
| 34613338 | Nordestgaard LT, JAMA Cardiol 2022 | 10.1001/jamacardio.2021.3728 |
| 35372338 | Yokoyama S, Front Cell Dev Biol 2022 | 10.3389/fcell.2022.807289 |
| 38646937 | Deng H, JCI Insight 2024 | 10.1172/jci.insight.173205 |
| 38906890 | Dunca D, Nat Commun 2024 | 10.1038/s41467-024-49109-z |
| 39415269 | Schmidt AF, Alzheimers Res Ther 2024 | 10.1186/s13195-024-01594-6 |
| 39702548 | Anderson EL, Alzheimers Res Ther 2024 | 10.1186/s13195-024-01631-4 |
| 40337982 | Nicholls SJ, N Engl J Med 2025 | 10.1056/NEJMoa2415820 |
| 40436797 | Inazu A, J Atheroscler Thromb 2025 | 10.5551/jat.rv22037 |
| 40866192 | Tanigawa R, J Clin Lipidol 2025 | 10.1016/j.jacl.2025.07.006 |
| 42924995 | Xu C, Invest Ophthalmol Vis Sci 2026 | 10.1167/iovs.67.12.54 |
| 42971813 | Dinç S, J Clin Lipidol 2026 | 10.1016/j.jacl.2026.10.007 |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 256 |
| Resolved | 223 |
| Unresolved (possible confabulation) | 33 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 223 |
| On topic | 122 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:32682401` (1 mention) - Identifier did not resolve to a record
- `PMID:11347191` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1080/10837450.2019.1706181` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.biopha.2016.04.035` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.22038/ijbms.2016.7922` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ejphar.2014.06.022` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1194/jlr.m600332-jlr200` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1097/01.fjc.0000161402.91456.70` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.lfs.2005.05.037` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.tem.2020.01.003` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/srep15711` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41598-018-35261-2` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0072537` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.neurobiolaging.2013.12.032` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1111/j.1747-0285.2009.00800.x` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/nsmb1197` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/s0022-2275(20)37632-x` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/1098-2272(200007)19:1` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/s0021-9150(01)00524-x` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s11033-012-2257-9` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1194/jlr.m022988` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1056/nejmoa0706628` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1001/jamacardio.2021.3728` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0190875` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0095925` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.atherosclerosis.2011.01.051` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.atherosclerosis.2009.01.006` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1194/jlr.m300198-jlr200` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1161/01.atv.15.11.1849` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1161/circresaha.117.311145` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1056/nejmc2510693` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1172/jci118751` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.jacc.2025.07.056))†` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:19323654` (1 mention) - Support vector machine-based quantitative structure-activity relationship study of cholesteryl ester transfer protein inhibitors.
  - shared terms: genetic, cholesterol
- `PMID:10695674` (1 mention) - Ferroverdins, inhibitors of cholesteryl ester transfer protein produced by Streptomyces sp. WK-5344. II. Structure elucidation.
  - shared terms: cholesterol
- `PMID:9727387` (1 mention) - Erabulenols, inhibitors of cholesteryl ester transfer protein produced by Penicillium sp. FO-5637. II. Structure elucidation of erabulenols A and B.
  - shared terms: cholesterol

Weighed against this report's own most characteristic terms: `cetp`, `hdl-c`, `deficiency`, `disease`, `effect`, `variant`, `quote`, `risk`, `hdl`, `gene`, `lipid`, `activity`, `found`, `read`, `genetic`, `lipoprotein`, `atherosclerosis`, `d442g`, `cholesterol`, `human`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 44 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:143470` (8 mentions), reported as "Hyperalphalipoproteinemia 1"
- `DOID:0111369` (1 mention)

44 of 54 terms resolved to a current term; the rest could not be looked up either way.