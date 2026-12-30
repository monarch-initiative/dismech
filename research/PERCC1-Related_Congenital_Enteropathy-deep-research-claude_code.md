---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:15.077924'
end_time: '2026-12-08T21:43:11.902912'
duration_seconds: 356.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PERCC1-Related Congenital Enteropathy
  mondo_id: MONDO:0032857
  category: Mendelian
  causal_genes: PERCC1
  omim_id: OMIM:618662
  synonyms: DIAR11; Intractable Diarrhea of Infancy Syndrome; IDIS; PERCC1-associated
    congenital enteropathy; PERCC1-associated enteropathy; PERCC1-associated congenital
    diarrhea and enteropathy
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
  models_used:
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 3
  num_turns: 14
  total_cost_usd: 1.2099603550000002
  session_id: 68773fcd-8eac-45a4-95e6-c9684faf322f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 108
  retrieval_calls: 106
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:31217582
  relevance_assessed: 19
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 45
  labels_matching: 45
  not_configured: 1
  not_configured_terms:
  - OMIM:618662
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PERCC1-Related Congenital Enteropathy
- **MONDO ID:** MONDO:0032857 (if available)
- **Causal gene(s):** PERCC1
- **OMIM:** OMIM:618662
- **Synonyms:** DIAR11; Intractable Diarrhea of Infancy Syndrome; IDIS; PERCC1-associated congenital enteropathy; PERCC1-associated enteropathy; PERCC1-associated congenital diarrhea and enteropathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PERCC1-Related Congenital Enteropathy** covering all of the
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

I'm researching PERCC1-related enteropathy. I've found the main papers and am now pulling abstract details and ontology IDs.

# PERCC1-Related Congenital Enteropathy (DIAR11): Research Report

**How I scoped this:** This report covers the disease with MONDO:0032857 (diarrhea 11, malabsorptive, congenital) and OMIM:618662. Its causal gene is **PERCC1** (proline and glutamate rich with coiled coil 1; HGNC:52293; 16p13.3). The disease is caused by biallelic loss of PERCC1. This happens either through deletions of the nearby non-coding "intestine-critical region" (ICR), which controls PERCC1, or through truncating variants in PERCC1 itself.

**Sources and access limits:** The evidence comes from PubMed and Europe PMC records and full texts, and from EBI OLS ontology lookups. All of it was retrieved during this session.
- PMC and PubMed record pages and the Orphanet site blocked automated access. Abstracts were therefore read through the Europe PMC API, and some content is paraphrased rather than quoted verbatim.
- I read about the first 40,000 characters of the 2019 Nature full text verbatim. The detailed clinical and methods sections were not read verbatim, so claims about them are marked as unverified.
- Quotes are short exact excerpts from abstracts or full text.

---

## 1. Disease Information

**Overview.** DIAR11 is an autosomal recessive congenital diarrhea and enteropathy (CODE). Intractable, mostly watery, malabsorptive or secretory diarrhea begins in the first weeks of life. Patients usually depend on parenteral nutrition (PN) for many years.
- The 2019 discovery paper (Oz-Levi et al., *Nature* 2019; PMID 31217582) states: "deletions of a sequence on human chromosome 16 that we term the intestine-critical region (ICR) cause intractable congenital diarrhoea in infants".
- The ICR is a developmental gut enhancer next to a previously unannotated gene, PERCC1, which is lost in ICR-deleted gut. Percc1 knockout mice reproduce the disease.
- The underlying cell defect is a failure of enteroendocrine cell (EEC) development and function. Di Chio et al. 2026 (PMID 42890435) write: "PERCC1-associated enteropathy is a rare monogenic congenital diarrhea due to defective enteroendocrine cells (EECs)".

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0032857 (diarrhea 11, malabsorptive, congenital). Equivalent cross-references: OMIM:618662, UMLS C5231449, MedGen 1684754. The record has no definition text and no Orphanet cross-reference (OLS lookup). |
| Parent concept | MONDO:0000824 (congenital diarrhea) |
| OMIM | 618662 (phenotype). The PERCC1 gene entry is 618656, per the CISMeF mirror of OMIM ([CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_618662)). |
| Gene | HGNC:52293 (PERCC1); Entrez 105371045; Ensembl ENSG00000284395 |
| GTR / MedGen | C5231449 ([GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C5231449)) |
| LOVD | Disease #06320 ([LOVD](https://databases.lovd.nl/shared/diseases/06320)) |
| Orphanet | No ORPHA code found. The Orphanet site was blocked, and an OLS ORDO search returned nothing. |
| ICD-10/ICD-11, MeSH | No disease-specific code was found. Not verified. |

**Synonyms:**
- DIAR11
- Diarrhea 11, malabsorptive, congenital
- Intractable Diarrhea (Diarrhoea) of Infancy Syndrome (IDIS)
- PERCC1-associated congenital enteropathy. This name was proposed by Marek-Yagel et al. (PMID 36076104) to cover both point mutations and regulatory deletions.
- PERCC1-related congenital enteropathy (Kerle et al., PMID 39473069)
- PERCC1-associated congenital diarrhea and enteropathy (PMID 42218606)

**Nature of the evidence:** Everything comes from individual-patient case reports and small case series (human clinical), plus mouse and iPSC organoid experiments. No registry or EHR-scale data exist.

---

## 2. Etiology

**Causal factors (genetic):** The disease is caused by biallelic loss of function of PERCC1. Three kinds of lesion are known:
1. **Homozygous or compound heterozygous non-coding deletions that remove the ICR enhancer.**
   - ΔL is 7,013 bp and ΔS is 3,101 bp; ΔS partially overlaps ΔL. The ICR itself is 1,528 bp (PMID 31217582, full text).
   - The deletions abolish PERCC1 production (Kerle et al., PMID 39473069).
2. **Truncating PERCC1 variants (nonsense or frameshift).** These are listed in Section 4.
3. **Larger homozygous 16p13.3 deletions** that include PERCC1 together with neighbouring genes such as CLCN7. This gives a combined osteopetrosis plus diarrhea phenotype (Sandal et al., PMID 39359949).

**Genetic risk factors:**
- Parental consanguinity. Examples are Patient B in PMID 36076104 (parents were first cousins) and the patient in PMID 39359949.
- Founder ancestry:
  - Iraqi-Jewish families with historical IDIS, as cited in PMID 36076104.
  - Irish ancestry for the p.Tyr130* allele.
- Maternal uniparental disomy of chromosome 16. One patient became homozygous for p.Tyr116* this way (Tran et al., PMID 42110144).

**Environmental risk factors:** None are known. The disease is fully genetic.

**Protective factors:** No genetic or environmental protective factors or modifier alleles have been reported.

**Gene-environment interactions:** None have been demonstrated. Two clinical observations are relevant:
- Diarrhea depends on oral intake. Kerle et al. note that diarrhea "may cease when giving null per os". The same was seen in Patient B (PMID 36076104) and in PMID 39359949.
- The ICR-knockout mice showed an altered gut microbiome composition (PMID 31217582). Whether this is a cause or a consequence is unknown.

---

## 3. Phenotypes

Frequencies are estimated from roughly 19–20 published patients. Di Chio 2026 calls their patient "the 19th case". The Banday 2026 review counted 16 earlier patients plus one new patient.

| Phenotype | HPO term | Type | Onset | Frequency / notes | Sources |
|---|---|---|---|---|---|
| Congenital intractable diarrhea, chronic | HP:0002028 (Chronic diarrhea); HP:0002014 (Diarrhea) | Symptom | Neonatal. Median onset 9.5 days (range 1–21) | About 100%. Severe and lifelong in most patients. | PMID 41577959 |
| Watery or secretory diarrhea | HP:0005208 (Secretory diarrhea) | Sign | Neonatal | Common. Kerle: "congenital secretory hypernatremic diarrhea". Some patients have osmotic diarrhea instead (stool pH 4.0, osmotic gap 169 mOsm/kg in PMID 42110144). | PMID 39473069, 42110144 |
| Malabsorption | HP:0002024 (Malabsorption) | Sign / lab | Neonatal | Core feature (OMIM via MedGen; GeneCards/UniProt) | [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5231449/index.html) |
| Hypernatremic dehydration | HP:0004906 (Hypernatremic dehydration); HP:0001944 (Dehydration) | Sign / lab | 2–3 weeks | Seen in both Irish probands and in the Kerle family | PMID 36076104, 39473069 |
| Metabolic acidosis | HP:0001942 (Metabolic acidosis) | Lab | Neonatal | Reported in the Kerle proband | PMID 39473069 |
| Failure to thrive | HP:0001508 (Failure to thrive) | Sign | Infancy | Frequent without PN | PMID 39473069, 42110144 |
| Dependence on parenteral nutrition | HP:0033994 (Dependency on parenteral nutrition) | Clinical | Infancy | Nearly universal. Lasts "throughout childhood and often in adolescence". In the Banday review, 6 patients had stopped PN at a median of 8 years. | PMID 39473069, 41577959 |
| Steatorrhea | HP:0002570 (Steatorrhea) | Sign / lab | Childhood | Patient A: fecal fat 298 g/day | PMID 36076104 |
| Low gastrin that does not rise after a meal | HP:0500166 (Abnormal circulating gastrin concentration) | Lab | — | Found in every patient tested. Proposed as a diagnostic clue. | PMID 36076104, 39473069, 42890435 |
| Low GLP-1 and GLP-2 | No specific HPO term found | Lab | — | One patient tested (GLP-1 about 1.8 pmol/L) | PMID 42890435 |
| Reduced G cells / abnormal enteroendocrine cell distribution | No specific HPO term found | Biopsy | — | Gastrin immunostaining "markedly reduced". Chromogranin A and synaptophysin may stay normal or even be increased. | PMID 42890435, 36076104, 42218606 |
| Villous atrophy (nonspecific) | HP:0011473 (Villous atrophy) | Biopsy | — | Histology is often normal or shows nonspecific villous atrophy | PMID 39473069 |
| Hepatic steatosis (related to PN) | HP:0001397 (Hepatic steatosis) | Complication | Childhood | Seen in both Irish patients | PMID 36076104, 39473069 |
| Hyperphagia | HP:0002591 (Polyphagia) | Behaviour | Childhood | Patient A | PMID 36076104 |
| Exocrine pancreatic insufficiency | No HPO term was looked up for this | Lab | Infancy | One patient (c.337del); proposed as an extension of the phenotype | PMID 42218606 |
| Osteopetrosis, thrombocytopenia | HP:0011002 (Osteopetrosis) | Contiguous-gene effect | Infancy | Only with deletions that also remove CLCN7 | PMID 39359949 |

**Cognition:** Patients are cognitively normal (Patients A and B, PMID 36076104). Growth can be normal on PN; Patient B's adult height was 179.1 cm, at the 75th centile.

**Quality of life:** No formal EQ-5D, SF-36 or PedsQL data exist. The main burdens are:
- Home PN, given 1–7 nights per week
- Central-line septicemia (Kerle)
- Frequent stools
- Needle phobia during teduglutide treatment (PMID 42890435)

**Inheritance and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0003623 (Neonatal onset).

---

## 4. Genetic and Molecular Information

**Gene:**
- PERCC1, HGNC:52293, 16p13.3, OMIM 618656.
- The 897-bp open reading frame is "predicted to encode a protein that is Proline and glutamate (E) Rich and contains an N-terminal Coiled Coil domain" (PMID 31217582).
- It is strongly conserved across vertebrates (human vs mouse dN/dS = 0.17).
- Bioinformatic analysis places PERCC1 in the YAP/TAZ/FAM181 family of transcriptional co-regulators. It is predicted to bind TEAD transcription factors (Sanchez-Pulido et al., PMID 36699391).

**Annotation problem:** "PERCC1 was not originally annotated in the older human reference sequence GRCh37 and is so far in gnomAD only annotated in the GRCh38 reference sequence" (Kerle, PMID 39473069). Many exome kits also cover the gene poorly.

**Known pathogenic alleles** (transcript NM_001365310.2 where given):

| Allele | Type | Zygosity and population | Allele frequency | Source |
|---|---|---|---|---|
| ICR ΔL (7,013 bp) | Non-coding enhancer deletion | Homozygous, or compound heterozygous with ΔS; Israeli/Iraqi-Jewish families | Not found in controls | PMID 31217582 |
| ICR ΔS (3,101 bp) | Non-coding enhancer deletion | Homozygous; Israel; Austrian family (3 patients) | — | PMID 31217582, 39473069 |
| c.390C>G p.(Tyr130*) | Nonsense | Homozygous in 2 Irish boys; compound heterozygous in a girl of Irish/Ashkenazi ancestry (ClinVar VCV003255349) | gnomAD v3: 12/152,240 alleles (0.00007), no homozygotes, 11 European | PMID 36076104, 42890435 |
| c.492del p.(Ser164Argfs*33) | Frameshift | Compound heterozygous with p.Tyr130* | Absent from gnomAD v4 and TOPMed | PMID 42890435 |
| c.348C>G p.(Tyr116*) | Nonsense | Homozygous through maternal UPD16 | — | PMID 42110144 |
| c.188C>G p.(Ser63*) | Nonsense (stop-gain) | Biallelic | — | PMID 41577959 |
| c.337del (exon 2) | Frameshift | Homozygous | — | PMID 42218606 |
| hg19 chr16:1,476,688–1,516,085 (about 39 kb) | Contiguous-gene deletion (C16orf91, CCDC154, PERCC1, CLCN7) | Homozygous; consanguineous family | — | PMID 39359949 |

**Variant classification:** The published papers do not give formal ACMG classes. Marek-Yagel calls p.Tyr130* "disease-causing", and it has a ClinVar record (VCV003255349). I did not retrieve the ClinVar classifications.

**Mechanism:** All lesions cause loss of function, either by removing the enhancer (so PERCC1 is not expressed) or by truncating the protein. Every germline case is biallelic. No somatic involvement has been described.

**Modifier genes, epigenetics:** None reported. The ICR is a cis-regulatory element, and its deletion is a "regulatory" lesion rather than an epigenetic one.

**Chromosomal abnormalities:**
- Maternal UPD16 can unmask a recessive allele (PMID 42110144).
- Homozygous 16p13.3 microdeletions can include PERCC1 (PMID 39359949).

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes. Oral or enteral feeding brings on the diarrhea, and fasting reduces it (PMID 39473069, 36076104, 39359949). This reflects the nutrient-handling defect, not an outside cause. Infections such as central-line sepsis are complications of treatment, not causes.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. **Biallelic loss of the ICR enhancer, or truncating PERCC1 variants** → PERCC1 is not expressed, or no functional protein is made, in developing gut endocrine progenitors.
   - Demonstrated in mouse: "a previously unannotated open reading frame (Percc1) flanks the ICR, and its expression is lost in ICR-deleted gut" (PMID 31217582).
2. **Loss of PERCC1** → enteroendocrine cell (EEC) specification or differentiation fails.
   - In mice, Percc1 is enriched in EEC-lineage cells (p = 2.9e-20) and co-expressed with Neurog3 and Sox4. PERCC1-mCherry cells were "largely Gastrin-expressing G-cells" in the antrum (PMID 31217582).
   - The molecular step is **inferred**: PERCC1 is predicted to act as a TEAD-binding co-regulator of transcription (PMID 36699391, bioinformatic only).
3. **Failed EEC differentiation** → fewer EECs.
   - iPSC-derived intestinal organoids from a ΔL/ΔL patient had "a severe reduction in the number of EECs", with lower CHGA and SYP by day 42 (PMID 31217582; human in vitro).
   - **Branch:** in patient biopsies the picture is uneven by EEC subtype. Gastrin-producing G cells are markedly reduced, while overall chromogranin A and synaptophysin staining can be preserved or even increased (PMID 42890435, 36076104). This suggests a defect specific to certain EEC subtypes or to hormone production, not a complete loss of EECs.
4. **EEC deficit** → gut peptide hormones fall.
   - In mice, 7 of the 100 most downregulated genes encode EEC hormones, including gastrin (Gast), somatostatin (Sst) and ghrelin (Ghrl) (PMID 31217582).
   - In patients, gastrin is low and does not rise after a meal, and GLP-1 and GLP-2 are low (PMID 36076104, 42890435).
5. **Hormone deficiency, especially of the intestinotrophic GLP-2** → absorption of nutrients, water and electrolytes is impaired.
   - This step is **inferred**. Support comes from the dramatic response to the GLP-2 analogue teduglutide (PMID 38710080, 42110144, 42890435).
6. **Malabsorption** → diarrhea when fed (watery or secretory, sometimes osmotic), with hypernatremic dehydration, acidosis, steatorrhea and failure to thrive.
7. **Clinical outcome** → long-term intestinal failure that needs PN. PN in turn leads to complications such as liver steatosis and line sepsis.

**Pathways and processes:**

| Process | GO term | Status |
|---|---|---|
| Enteroendocrine cell differentiation | GO:0035883 (enteroendocrine cell differentiation) | Supported |
| Hormone secretion | GO:0046879 (hormone secretion) | Supported |
| Regulation of transcription | GO:0006355 (regulation of DNA-templated transcription) | Predicted |
| Transcription coregulator activity | GO:0003712 (transcription coregulator activity) | Predicted |
| Endocrine pancreas development | GO:0031018 (endocrine pancreas development) | See below |

**Pancreatic islets:** Percc1 is also expressed in the developing pancreas (PMID 31217582). In human beta cells, an MNX1–PERCC1–HHEX axis controls somatostatin expression: "We discovered a novel MNX1-PERCC1-HHEX regulatory axis in human beta cells" (Kobaisi et al., PMID 41359175; EndoC-βH1 cells in vitro). No clinical islet phenotype has been reported.

**Immune involvement:** None established. One patient had T-cell lymphopenia (PMID 42110144), and its relationship to the disease is unclear.

**Molecular profiling:**
- Mouse gut transcriptomics showed reduced EEC hormone genes (PMID 31217582).
- Single-cell mouse data placed Percc1 in EEC progenitors.
- No human proteomic or metabolomic studies have been done.

**Cell types:**

| Cell type | CL term |
|---|---|
| Enteroendocrine cell | CL:0000164 (enteroendocrine cell) |
| Type L (GLP-1/2-producing) cell | CL:0002279 (type L enteroendocrine cell) |
| Type D (somatostatin) cell | CL:0000502 (type D enteroendocrine cell) |
| Pancreatic D cell | CL:0000173 (pancreatic D cell) |
| Beta cell (in vitro axis) | CL:0000169 (type B pancreatic cell) |
| Enterocytes (downstream effect) | CL:0019033 (enterocyte) |

G cells: no CL term was found by search.

---

## 7. Anatomical Structures Affected

**Primary organs:**
- Small intestine: UBERON:0002108 (small intestine), UBERON:0002114 (duodenum)
- Stomach antrum and pylorus, where G cells sit: UBERON:0000945 (stomach), UBERON:0001166 (pylorus)
- Tissue: UBERON:0001242 (intestinal mucosa), UBERON:0001277 (intestinal epithelium)

**Secondary involvement:**
- Liver, from PN-associated steatosis: UBERON:0002107 (liver)
- Exocrine pancreas, in one report (PMID 42218606)
- Bone marrow and bone, only with contiguous CLCN7 deletions

**Body systems:** Digestive and enteroendocrine.

**Subcellular:** Predicted nuclear co-regulator activity, GO:0005634 (nucleus). This is inferred from the YAP/TAZ homology (PMID 36699391) and has not been shown experimentally.

**Lateralization:** Not applicable.

---

## 8. Temporal Development

- **Onset:** Neonatal (1–21 days; median 9.5 days, PMID 41577959). Onset is acute once feeding begins.
- **Course:** Chronic and lifelong intestinal failure. Over years, some patients tolerate more enteral feeding.
  - In the Banday review, 6 of 17 patients had come off PN at a median of 8 years (PMID 41577959).
  - Patient B was down to 1 night of PN per week at 19 years (PMID 36076104).
- **Remission:** Partial improvement happens spontaneously with age. Treatment-induced enteral autonomy has been achieved with teduglutide:
  - At 14 years 7 months (Stenke 2024)
  - At 28 months (Tran 2026)
- **Critical period:** PERCC1 is expressed mainly during fetal and early development; it is "expressed only in the earlier developmental stage" (PMID 36076104). The newborn period is when dehydration and hypernatremia are dangerous, so early diagnosis matters.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (HP:0000007), as reported in PMID 31217582 and OMIM.
- **Penetrance:** Appears complete for biallelic null alleles. Heterozygous parents are unaffected (PMID 36076104).
- **Expressivity:** Variable. PN needs range from full dependence to weaning. One patient had pancreatic insufficiency.
- **Anticipation and germline mosaicism:** Not reported.
- **Prevalence:** Ultra-rare. Counts of published patients vary between papers:

| Source | Count given |
|---|---|
| Kerle 2025 | 14 known patients |
| Banday 2026 | 17 (16 earlier plus 1 new) |
| Di Chio 2026 | "19th case" |
| Tran 2026 | "only 11 reports" |

  No incidence or prevalence figures exist.
- **Founder effects:**
  - ICR deletions are found in families "of common ethnogeographic origin" recruited in Israel (PMID 31217582). Historically, IDIS was described mainly in Iraqi-Jewish families (cited in PMID 36076104).
  - p.Tyr130* is a probable Irish founder allele, found in 3 patients of Irish ancestry (PMID 36076104, 42890435).
  - Other reports come from Austria (ΔS), Turkey (PMID 42218606, 39359949), India (PMID 41577959) and the USA.
- **Carrier frequency:** I did not retrieve one for the ICR deletions. For p.Tyr130*, the gnomAD allele frequency of 0.00007 implies a heterozygote frequency of about 1 in 7,000 overall, with most carriers European. This is a derived estimate.
- **Consanguinity:** Present in several families.
- **Sex ratio:** Both sexes are affected, consistent with autosomal inheritance. The published patients include males and females.

---

## 10. Diagnostics

**Clinical and laboratory work-up:**
- **Stool:** Stool sodium and osmolality to classify secretory versus osmotic diarrhea. Results vary; Patient A had stool sodium of 9 mmol/L. Fecal fat and fecal elastase (normal in the Irish patients).
- **Serum gastrin, fasting and after a meal:** Low and unresponsive to meals. This is a key clue and has prompted targeted PERCC1 testing (PMID 36076104, 42890435).
- **GLP-1 and GLP-2:** Low (PMID 42890435).
- **Exclusion tests:** Sweat chloride, metabolic and mitochondrial studies; all were normal in PMID 36076104.

**Biopsy:**
- Routine H&E is often normal or shows nonspecific villous atrophy.
- Gastrin immunohistochemistry in the antrum shows markedly reduced G cells (PMID 42890435).
- Chromogranin A and synaptophysin may be preserved or increased, so a normal CgA stain does not exclude the disease.
- One report found an abnormal location of EECs (PMID 42218606).

**Genetic testing:**
- **Standard exome sequencing often misses the diagnosis.** The ICR is non-coding, PERCC1 is missing from GRCh37 and early gnomAD builds, and exome kits cover it poorly (PMID 39473069, 36076104). Exome was negative in the Irish and Toronto patients.
- **Recommended approach:**
  1. Analyse PERCC1 on GRCh38.
  2. Run targeted PCR or Sanger sequencing for ΔL and ΔS and the PERCC1 coding exons.
  3. Use whole-genome sequencing to detect both deletions and point variants.
  - In the Tran case, genome sequencing found p.Tyr116* (PMID 42110144).
- **SNP microarray or CMA:** Can show runs of homozygosity or UPD16 (PMID 42110144) and large 16p13.3 deletions (PMID 39359949).
- **Not relevant:** mtDNA testing, repeat-expansion testing, karyotype and FISH.
- **Useful testing codes:** NCIT:C101295 (Whole Exome Sequencing), NCIT:C101294 (Whole Genome Sequencing), NCIT:C19641 (Dideoxy Chain Termination DNA Sequencing).

**Differential diagnosis:** The retrieved papers do not discuss the differential in detail. Tran et al. initially suspected congenital sucrase-isomaltase deficiency. Other CODE disorders, including other EEC disorders, should be considered; this is general context rather than something drawn from the retrieved sources.

**Screening:** No newborn screening exists. Carrier or cascade testing in families is possible once the familial variants are known.

---

## 11. Outcome and Prognosis

- **Mortality:** No deaths were reported in the retrieved series (Kerle 2025 reports none). Mouse models show high lethality without rescue (PMID 31217582). Survival depends on PN.
- **Morbidity:**
  - PN dependence through childhood and often adolescence
  - PN-associated liver steatosis
  - Central-line sepsis (PMID 39473069)
  - Eosinophilic esophagitis while on teduglutide, in one patient (PMID 42890435)
- **Long-term outcome:** Growth and cognition can be normal (PMID 36076104).
  - Gradual weaning from PN is common: 6 of 17 patients had stopped PN at a median of 8 years (PMID 41577959).
  - Teduglutide can bring patients to enteral autonomy (see Section 12).
- **Prognostic biomarkers:** None validated. PN Dependency Index has been used to track response (PMID 42890435).

---

## 12. Treatment

| Intervention | NCIT term | Evidence |
|---|---|---|
| Parenteral nutrition, often home PN | NCIT:C29484 (Total Parenteral Nutrition) | Standard of care in all series (PMID 36076104, 39473069) |
| Teduglutide (GLP-2 analogue; CHEBI:72305 (teduglutide)) | NCIT:C66582 (Teduglutide) | Three case reports (details below) |
| Gastrostomy and enteral feeds | — | Used in PMID 42110144 |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | — |

**Teduglutide case reports:**
1. **Stenke et al. 2024** (*Ann Intern Med*; PMID 38710080): "Reversal of Intestinal Failure With Teduglutide in PERCC1-Associated Enteropathy". At 0.015 mg/kg/day, PN was stopped about 1 week after starting teduglutide, after 14 years 7 months on PN (as tabulated in PMID 42110144).
2. **Tran et al. 2026** (PMID 42110144): At 0.04 mg/kg/day from 28 months of age, diarrhea improved "within 1 week". TPN was stopped "after 2 months" and gastrostomy feeds after 6 months.
3. **Di Chio et al. 2026** (PMID 42890435): Off-label from 5.5 years. "Baseline Parenteral Nutrition Dependency Index (PNDI) was 67%", which fell to 35% after 16 months. Eosinophilic esophagitis developed during treatment.

**Rationale:** Teduglutide replaces the missing EEC-derived GLP-2 (CHEBI:80271 (Glucagon-like peptide 2)) and so acts on the mechanism of the disease.

**Approaches not reported:**
- Somatostatin analogues (NCIT:C711 (Octreotide)) and intestinal transplantation (NCIT:C157887 (Intestinal Rehabilitation and Transplant)) were not reported in the retrieved PERCC1 literature.
- No gene, cell, RNA or targeted therapies have been reported.
- No clinical trials (NCT records) were found.
- Pharmacogenomics: none.

---

## 13. Prevention

- **Primary prevention:** Genetic counselling for carrier parents, who have a 25% recurrence risk. Prenatal or preimplantation testing is possible once the familial variants are known. This is standard autosomal recessive practice, not something described in PERCC1 papers.
- **Secondary prevention:** Early recognition in newborns with intractable diarrhea and hypernatremic dehydration, checking gastrin, and early genome-level testing. Several authors stress that the diagnosis is missed and delayed when exome sequencing is used (PMID 39473069, 36076104).
- **Tertiary prevention:**
  - Central-line care to prevent sepsis
  - Monitoring for PN-associated liver disease
  - A trial of teduglutide to reduce PN exposure
- **Not applicable:** Vaccines, public-health measures and environmental measures.

---

## 14. Other Species and Natural Disease

- No naturally occurring animal disease was found. OMIA was not searched successfully.
- Percc1 is conserved across vertebrates (PMID 31217582).
- The mouse (NCBITaxon:10090 (Mus musculus)) carries the orthologous Percc1 gene on chr17 (PMID 31217582).
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

All models below are from Oz-Levi et al. 2019 (PMID 31217582).

**Mouse ICR knockout (chr17 ΔICR/ΔICR; 1,512-bp deletion)**
- Pups are born at Mendelian ratios. From the first days they are smaller, with low body weight and "substantially decreased survival".
- They show digestive dysfunction, abnormal intestinal contents (20/21), altered microbiome, and loss of Percc1 expression.
- Their gut shows reduced EEC hormone transcripts (Gast, Sst, Ghrl).

**Mouse Percc1 knockout (Percc1−/−)**
- Low body weight and abnormal intestinal contents (11/12), recapitulating the human phenotype.

**Transgenic rescue**
- An ICR-driven Percc1 transgene reversed "the reduced body weight, high lethality, and intestinal dysfunction" of ICR-knockout mice. This proves that PERCC1 is the effector gene of the ICR.

**Reporter mice**
- ICR-reporter and PERCC1-mCherry lines show enhancer activity in the stomach, pancreas and duodenum at E11.5–E14.5, with expression in G cells and EEC progenitors.

**Human iPSC-derived intestinal organoids (ΔL/ΔL patient vs sibling control)**
- These show EEC loss by day 42. They are a platform for studying mechanism and testing therapies.

**Cell line: EndoC-βH1 human beta cells**
- Used to study the MNX1–PERCC1–HHEX regulation of somatostatin (PMID 41359175).

**Model limitations:**
- The mouse models do not capture the long-term PN-dependent course in humans or the partial improvement with age.
- Human biopsies show subtype-specific EEC findings (low G cells but preserved CgA) that are not fully resolved in the models.
- No zebrafish or invertebrate models were found.

**Resources:** I did not retrieve MGI allele identifiers.

---

## Key References

| PMID | Citation |
|---|---|
| 31217582 | Oz-Levi D, …, Pennacchio LA. Noncoding deletions reveal a gene that is critical for intestinal function. *Nature* 2019;571:107–111. doi:10.1038/s41586-019-1312-2 ([PMC7061489](https://pmc.ncbi.nlm.nih.gov/articles/PMC7061489)) |
| 36076104 | Marek-Yagel D, …, Bourke B. Nonsense mutation in the novel PERCC1 gene as a genetic cause of congenital diarrhea and enteropathy. *Hum Genet* 2023;142:691–696. doi:10.1007/s00439-022-02486-1 ([PMC10182134](https://pmc.ncbi.nlm.nih.gov/articles/PMC10182134)) |
| 36699391 | Sanchez-Pulido L, et al. PERCC1, a new member of the Yap/TAZ/FAM181 transcriptional co-regulator family. *Bioinform Adv* 2022. doi:10.1093/bioadv/vbac008 |
| 38710080 | Stenke E, …, Bourke B. Reversal of Intestinal Failure With Teduglutide in PERCC1-Associated Enteropathy: A Case Report. *Ann Intern Med* 2024;177:1141–1144. doi:10.7326/M24-0147 |
| 39359949 | Sandal S, et al. A 37-kb Deletion in 16p13.3 in an Infant with Osteopetrosis and Congenital Diarrhea Including CLCN7 and PERCC1. *Mol Syndromol* 2024;15:427–431 |
| 39473069 | Kerle LS, Karlsland Åkeson P, Müller T, Janecke AR. PERCC1-Related Congenital Enteropathy. *Clin Genet* 2025;107:115–116. doi:10.1111/cge.14638 |
| 41577959 | Banday AZ, et al. Congenital diarrhea/enteropathy due to a novel biallelic PERCC1 variant – case-based review. *J Hum Genet* 2026;71:521–524 |
| 42110144 | Tran A, Nguyen V, Huynh P. PERCC1-associated enteropathy: diagnostic challenges and enteral autonomy achieved with teduglutide. *JPGN Rep* 2026;7:266–270 |
| 42218606 | Akkelle BS, et al. Percc1-Associated Congenital Diarrhea and Enteropathy: Description of a Novel Variant. *Pediatr Dev Pathol* 2026;29:705–709 |
| 42890435 | Di Chio T, …, Avitzur Y. Novel variant and enteroendocrine hormone deficiency in PERCC1-associated enteropathy. *JPGN Rep* 2026 (ahead of print). doi:10.1002/jpr3.70259 |
| 41359175 | Kobaisi F, et al. MNX1 prevents somatostatin expression in human beta cells by repressing PERCC1. *Diabetologia* 2026;69:674–688 |

**Gaps:**
- ICR carrier frequency in Iraqi Jews
- Detailed clinical tables from the 2019 Nature paper (not read verbatim)
- An Orphanet code
- ClinVar ACMG classifications
- MGI allele identifiers
- Formal quality-of-life data

**Unresolved reference:** Marek-Yagel et al. cite a separate 2020 case attributed to "Maddirevula et al." (a deletion of a PERCC1 regulatory element). I could not locate it in Europe PMC.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 19 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:31217582`: "a previously unannotated open reading frame (Percc1) flanks the ICR, and its expression is lost in ICR-deleted gut"
  - closest text in source: "Transcriptome analysis revealed that an unannotated open reading frame (Percc1) flanks the regulatory sequence, and the expression of this gene was lost in the developing gut of mice that lacked the ICR"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 45 |
| Terms named correctly | 45 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** Autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618662` (2 mentions)

49 of 51 terms resolved to a current term; the rest could not be looked up either way.