---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-28T22:56:20.702531'
end_time: '2026-12-28T23:04:40.187763'
duration_seconds: 499.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FOCAD-Related Severe Congenital Liver Disease
  mondo_id: MONDO:0859273
  category: Mendelian
  causal_genes: FOCAD
  omim_id: OMIM:619991
  synonyms: Severe congenital liver disease; SCOLIV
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
  - claude-opus-5-6
  web_search_requests: 6
  num_turns: 22
  total_cost_usd: 1.73056327
  session_id: e0b5894f-49f2-4940-b282-a4b151da61ff
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 169
  retrieval_calls: 167
  assistant_text_blocks: 2
citation_count: 42
reference_validation:
  total_references: 85
  verified: 85
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 12
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMC:PMC7615854
  - PMC:PMC12580608
  relevance_assessed: 85
  on_topic: 26
  off_topic: 8
  off_topic_references:
  - PMID:35120588
  - PMC:PMC13817651
  - PMC:PMC11347298
  - PMC:PMC8704137
  - PMC:PMC13677149
  - PMC:PMC11531954
  - PMC:PMC8116306
  - PMC:PMC10955378
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 91
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 64
  labels_matching: 64
  not_configured: 3
  not_configured_terms:
  - MGI:2676921
  - RGD:1311849
  - OMIM:619991
  service_unreachable: 7
  obsolescence_unchecked: 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FOCAD-Related Severe Congenital Liver Disease
- **MONDO ID:** MONDO:0859273 (if available)
- **Causal gene(s):** FOCAD
- **OMIM:** OMIM:619991
- **Synonyms:** Severe congenital liver disease; SCOLIV
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FOCAD-Related Severe Congenital Liver Disease** covering all of the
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

## (a) Europe PMC: FOCAD search (hitCount 258)

The page reports `hitCount` 258 but returned only 85 records, so about 173 hits were not retrieved. The response includes a `nextPageUrl` with a `cursorMark`. I read the page verbatim in three offset reads (0, 39892, 79784) and reached the end of the JSON. The model summary of the first read listed some extra records (for example 31473790, 41613547, 40427734) that do not appear in the verbatim text, so I left them out.

Titles are paraphrased because the source is non-preapproved and the quote limit is 125 characters. Use PMID or PMCID to look up exact titles. Some hits may match FOCAD only in the abstract or full text, not in the title.

| # | PMID | PMCID | Year | Paraphrased title |
|---|---|---|---|---|
| 1 | 43172274 | PMC13869087 | 2026 | Rare heterozygous FOCAD variant, acute liver failure (case report and review) |
| 2 | 42001523 | PMC13531002 | 2026 | TNG961, HBS1L molecular glue degrader for FOCAD-deleted cancers |
| 3 | 42398861 | none | 2026 | Focadhesin and SALL4 regulate EGFR signaling in NSCLC |
| 4 | 41608453 | PMC12836385 | 2025 | Homozygous FOCAD splice variant, infantile cirrhosis and neutropenia |
| 5 | 41101730 | none | 2025 | HBS1L as a vulnerability in 9p21-driven FOCAD-deleted cancer |
| 6 | 42992697 | PMC13817651 | 2026 | Structural themes of cereblon-recruiting degraders (review) |
| 7 | 41189834 | PMC12580608 | 2025 | FOCAD defect, rapidly progressing neonatal cirrhosis needing transplant |
| 8 | 40662096 | PMC12256164 | 2025 | Neonatal cholestasis linked to FOCAD variants |
| 9 | 41790749 | none | 2026 | Exome and clinical exome sequencing in idiopathic liver disease |
| 10 | 42214790 | PMC13471201 | 2026 | Genetic testing in liver diseases (review) |
| 11 | none (PPR979171) | none | 2025 | HBS1L and FOCAD-deleted cancer (bioRxiv preprint) |
| 12 | 42978668 | PMC13727581 | 2026 | Editorial: liver diseases, pathophysiology and treatment |
| 13 | 39910291 | PMC11864970 | 2025 | Synthetic lethality of mRNA quality control complexes in cancer |
| 14 | none (PPR1358425) | none | 2026 | Human blood methylome from embryo to ageing and cancer (preprint) |
| 15 | 39910293 | PMC11864980 | 2025 | SKI complex loss makes 9p21.3-deleted cancers PELO-dependent |
| 16 | 39235218 | none | 2024 | Synthetic lethal FOCAD and TUT7, TUT4/7 inhibitors in cancer |
| 17 | 41756674 | PMC12932537 | 2026 | 9p21.3 locus genes in colorectal cancer (review) |
| 18 | 39594676 | PMC11592484 | 2024 | Correction to the FOCAD/miR-491-5p triple-negative breast cancer paper |
| 19 | 39694570 | none | 2025 | Severe congenital liver disease from compound heterozygous FOCAD variants (Chinese-language case) |
| 20 | 42315914 | PMC13384899 | 2026 | CircFOCAD, VEGF-C maturation and lymphatic metastasis |
| 21 | 40870862 | PMC12385362 | 2025 | Exome sequencing in adults with unexplained liver disease |
| 22 | 42428224 | PMC13349402 | 2026 | Pathway enrichment from exome data, retinoblastoma and choroidal melanoma |
| 23 | 40232348 | PMC12181166 | 2025 | German longevity study, rare alleles in the mTOR pathway |
| 24 | 40178661 | PMC11968629 | 2025 | Radiotherapy-immunity lncRNA model in lung adenocarcinoma |
| 25 | 42249047 | PMC13373173 | 2026 | MORC3 represses a tandem repeat enhancer to regulate interferon |
| 26 | none (PPR935068) | none | 2024 | Vascular calcification, Alzheimer's and cognitive traits (preprint) |
| 27 | 39504611 | none | 2025 | Smoking cessation behavior based on quit attempts, gene associations |
| 28 | 36530527 | PMC9748444 | 2022 | Editorial: discovery of FOCAD as a gene in liver cirrhosis |
| 29 | 42587573 | PMC13464336 | 2026 | NGS and exome sequencing in adult-onset familial intrahepatic cholestasis |
| 30 | 42193820 | PMC13203351 | 2026 | Selection footprints in three buffalo breeds |
| 31 | 36184622 | PMC9528151 | 2022 | Ubiquitinome of human colorectal cancer |
| 32 | 39193342 | PMC11347298 | 2024 | Ferroptosis and botanical drugs in adjuvant lung cancer treatment |
| 33 | 41721097 | PMC13076867 | 2026 | NELF prevents transcriptional readthrough into replication zones |
| 34 | 39596622 | PMC11594135 | 2024 | GWAS and runs of homozygosity, reproductive traits in pig breeds |
| 35 | 39951344 | PMC12136652 | 2025 | Renal phenotype variation in Alport syndrome families |
| 36 | 35864190 | PMC7615854 | 2022 | Loss of FOCAD via the SKI pathway causes pediatric syndrome with liver cirrhosis (Nat Genet, original FOCAD disease paper) |
| 37 | 35788362 | none | 2022 | FOCAD/miR-491-5p as a tumor suppressor in gastric cancer |
| 38 | 35622075 | none | 2022 | FOCAD indel in a family with juvenile polyposis |
| 39 | 41899279 | PMC13026618 | 2026 | Tumor somatic mutations and survival with ipilimumab in melanoma |
| 40 | 34685504 | PMC8534268 | 2021 | FOCAD/miR-491-5p in triple-negative breast cancer |
| 41 | 41560375 | PMC13042878 | 2026 | Engineered exosomes targeting mutant p53 and SNRPD2 in ovarian cancer |
| 42 | 34434215 | PMC8381734 | 2021 | PRICKLE1 by FOCAD interaction in facial traits |
| 43 | 36288884 | none | 2022 | Chr9p22.1-p21.3 deletion in cancer, pan-cancer analysis |
| 44 | 40439814 | PMC12123042 | 2025 | RNA-methylated lncRNAs as prognostic biomarkers in lung adenocarcinoma |
| 45 | 35422439 | PMC9235845 | 2022 | 9p21.3 microdeletion involving CDKN2A/2B in a young patient |
| 46 | 37730964 | none | 2024 | Exosomal circKIAA1797 in gastric cancer |
| 47 | 42972604 | PMC13729280 | 2026 | Exome analysis of Indian ulcerative colitis |
| 48 | none (PPR639104) | none | 2023 | Anoikis-related lncRNA prognostic signature, lung adenocarcinoma (preprint) |
| 49 | 42816861 | PMC13628968 | 2026 | lncRNA landscape in bovine mastitis |
| 50 | 42148883 | PMC13430230 | 2026 | MTAP loss across advanced solid tumors |
| 51 | 32898818 | PMC7486457 | 2020 | NRF2 and cystine-deprivation ferroptosis via FOCAD-FAK in NSCLC |
| 52 | 37549780 | none | 2023 | PDIA3 and the vitamin D3 genomic response in skin SCC |
| 53 | 39557840 | PMC11574213 | 2024 | Nrf2 pathway and ferroptosis in lung disease (review) |
| 54 | 40822650 | PMC12350131 | 2025 | Genomic regions for bovine respiratory disease in Holstein cattle |
| 55 | 42426436 | PMC13350128 | 2026 | TRI-LC21, SMARCA4-deficient thoracic tumor cell line |
| 56 | 34948133 | PMC8704137 | 2021 | Ferroptosis in NSCLC (review) |
| 57 | none | PMC6847672 | 2019 | Conference abstract: FOCAD loss, microtubules, G2/M and glioma survival |
| 58 | 42115103 | PMC13677149 | 2026 | RNA degradation: helicases, ribosome stalling, RNA modifications (review) |
| 59 | 32449991 | none | 2020 | Candidate genes for hereditary colorectal cancer |
| 60 | 39850880 | PMC11754255 | 2024 | CCL2/CCR2 axis in inflammatory and fibrotic disease (review) |
| 61 | none (PPR372897) | none | 2021 | Transcriptome-wide association study, coronary artery disease (bioRxiv) |
| 62 | 40046620 | PMC11880698 | 2025 | Smallest 9p21.3 microdeletion with CDKN2A, plexiform neurofibromas |
| 63 | none (PPR375148) | none | 2021 | Transcriptome-wide association study, coronary artery disease (Research Square) |
| 64 | none (PPR633169) | none | 2023 | Germline HNRNPU variants and blood methylome (preprint) |
| 65 | 41698909 | PMC13021929 | 2026 | Mithramycin and EWS::FLI1 DNA binding |
| 66 | 38850527 | PMC11210241 | 2024 | Anoikis-related lncRNA prognostic signature, lung adenocarcinoma |
| 67 | 31908716 | PMC6937445 | 2019 | Genetic susceptibility in attenuated adenomatous polyposis |
| 68 | 32048998 | PMC7083229 | 2020 | Mammalian RNA decay pathways linked to translation |
| 69 | 34558837 | PMC8485884 | 2021 | Hepatitis B virus-host junction sequences in urine |
| 70 | 37469802 | PMC10353714 | 2023 | Optical genome mapping in childhood ETV6::RUNX1+ and high-hyperdiploid ALL |
| 71 | 37051377 | PMC10084838 | 2023 | circRNA ceRNA network, postoperative cognitive dysfunction in aged mice |
| 72 | 31510016 | PMC6770457 | 2019 | Oncogenic drivers in 3D culture depend on nuclear ATP synthesis by NUDT5 |
| 73 | 39180374 | PMC11531954 | 2024 | Structural variants in leukemia by optical genome mapping |
| 74 | 33864582 | PMC8116306 | 2021 | RST1 and RIPR in plant RNA quality control |
| 75 | 40015963 | PMC11892922 | 2025 | Radiotherapy outcomes, glioblastoma vs low-grade glioma |
| 76 | 39073591 | PMC12117425 | 2024 | Vitamin B5 as a dietary regulator of nociception |
| 77 | 38515565 | PMC10955378 | 2024 | Ferroptosis in lung cancer, dual role (review) |
| 78 | 37407733 | PMC10474128 | 2023 | Germline HNRNPU variants and blood methylome |
| 79 | 29031776 | none | 2018 | HACD4 haplotype as an atherosclerosis risk factor in males |
| 80 | 40237887 | PMC12003455 | 2025 | Genetics, genomics and clinical features of adenomatous polyposis (review) |
| 81 | 31814461 | none | 2019 | Familial intestinal degenerative neuropathy with chromosome 9 duplication |
| 82 | 25712196 | PMC6681464 | 2015 | Germline FOCAD deletions with polyposis and colorectal cancer |
| 83 | 34750413 | PMC8575792 | 2021 | Family-based exome sequencing in biliary atresia |
| 84 | 40149595 | PMC11940612 | 2025 | Vascular calcification, Alzheimer's and cognitive traits, causal links |
| 85 | 39932914 | PMC11848845 | 2025 | Coding genes and origin of intragenic microRNAs |

## (b) ClinVar: FOCAD[gene] AND single_gene AND (pathogenic OR likely pathogenic)

- **Count: 7.** IDs: 3906956, 3027283, 1701021, 1701020, 1701019, 1701018, 1701016.
- **Caveat:** the term `clinsig_likely_path[prop]` was not recognized (`errorlist.phrasesnotfound`). The `querytranslation` is `FOCAD[gene] AND single_gene[prop] AND clinsig_pathogenic[prop]`, so likely-pathogenic variants are not in this count.

| UID | Variant title | Classification | Review status | Last evaluated | Condition |
|---|---|---|---|---|---|
| 3906956 | NM_001375567.1(FOCAD):c.1560+1G>T | Pathogenic | criteria provided, single submitter | 2025/06/18 | Liver disease, severe congenital |
| 3027283 | NM_001375567.1(FOCAD):c.4051+2T>C | Pathogenic | criteria provided, single submitter | 2024/02/01 | not provided |
| 1701021 | NM_001375567.1(FOCAD):c.4343del (p.Leu1448fs) | Pathogenic | no assertion criteria provided | 2022/08/15 | Liver disease, severe congenital |
| 1701020 | NM_001375567.1(FOCAD):c.583C>T (p.Arg195Ter) | Pathogenic | no assertion criteria provided | 2022/08/16 | Liver disease, severe congenital |
| 1701019 | NM_001375567.1(FOCAD):c.2676dup (p.Trp893fs) | Pathogenic | no assertion criteria provided | 2022/08/15 | Liver disease, severe congenital |
| 1701018 | NM_001375567.1(FOCAD):c.5004G>C (p.Lys1668Asn) | Pathogenic | no assertion criteria provided | 2022/08/16 | Liver disease, severe congenital |
| 1701016 | NM_001375567.1(FOCAD):c.2587C>T (p.Arg863Ter) | Pathogenic | no assertion criteria provided | 2022/08/16 | Liver disease, severe congenital |

## (c) ClinVar: FOCAD[gene] AND single_gene (total)

- **Count: 1135.** The first request returned HTTP 429 with Retry-After 2. The single retry succeeded.
- The `querytranslation` is `FOCAD[gene] AND single_gene[prop]`. The `idlist` is capped at 20 by the default retmax.

## (d) HGNC: FOCAD

- **HGNC ID:** HGNC:23377
- **Symbol and name:** FOCAD, "focadhesin" (status Approved)
- **Location:** 9p21.3
- **Alias symbol:** FLJ20375
- **Previous symbol and name:** KIAA1797
- **Entrez Gene:** 54914
- **Ensembl:** ENSG00000188352
- **UniProt:** Q5VW36
- **Mouse ortholog (MGI):** MGI:2676921 (listed in the `mgd_id` field)
- **Other identifiers:** RefSeq NM_017794; MANE Select ENST00000338382.11 / NM_001375567.1; OMIM 614606; RGD:1311849. The ClinVar records use NM_001375567.1, not NM_017794.

Source: the REST XML at https://rest.genenames.org/fetch/symbol/FOCAD. I did not fetch the gene-symbol-report page.

## (e) ClinicalTrials.gov: query.term=FOCAD

- **Count: 0.** The response was `{"studies":[]}` with no `totalCount` field, so there are no titles to list.

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=FOCAD&format=json&pageSize=100 (three offset reads: 0, 39892, 79784)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=FOCAD%5Bgene%5D+AND+single_gene%5Bprop%5D+AND+%28clinsig_pathogenic%5Bprop%5D+OR+clinsig_likely_path%5Bprop%5D%29&retmax=100&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=3906956,3027283,1701021,1701020,1701019,1701018,1701016
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=FOCAD%5Bgene%5D+AND+single_gene%5Bprop%5D&retmode=json
- https://rest.genenames.org/fetch/symbol/FOCAD
- https://clinicaltrials.gov/api/v2/studies?query.term=FOCAD&pageSize=20

The PubMed fallback for (a) was not needed.

Sources are in hand, so here is the finished report.

# FOCAD-Related Severe Congenital Liver Disease (SCOLIV): Research Report

**Scope.** This report covers MONDO:0859273 (liver disease, severe congenital), OMIM 619991. It is an autosomal recessive disorder caused by biallelic loss of function of **FOCAD** (focadhesin; formerly KIAA1797; 9p21.3), HGNC:23377 (FOCAD) ([HGNC](https://rest.genenames.org/fetch/symbol/FOCAD)). Monoallelic germline *FOCAD* deletions reported in polyposis, and somatic 9p21.3 loss, are treated as separate entities (§4).

**How to read the evidence**
- Almost everything known comes from one cohort of 14 children ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/), Nat Genet, Aug 2022). A handful of single cases add to it.
- Papers were read through public APIs with a page-extraction tool. Quotes are short exact excerpts returned by that tool, so re-check them against the source before using them as `snippet` values.
- OMIM pages (HTTP 403) and the cohort's supplementary per-patient tables could not be opened.
- "Inferred" marks my reasoning, not a published finding.

**Key points**
- **Phenotype:** syndromic liver cirrhosis, usually of neonatal or infantile onset. Common extrahepatic features are growth restriction, diarrhea, hernias, hyperinsulinemic hypoglycemia and cardiac defects.
- **Mortality:** 6 of 14 cohort children died, five of them before age 1.
- **Mechanism:** loss of FOCAD lowers the SKI-complex proteins SKIC2 and SKIC3. How that injures hepatocytes has not been shown.
- **Treatment:** supportive care and liver transplant. Of three published transplants, one patient died at 2 weeks and two were surviving at last follow-up.

---

## 1. Disease information

**Overview.** The defining paper reports "14 children from ten unrelated families presenting with a syndromic form of pediatric liver cirrhosis" ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/)). UniProt describes the disease as "characterized by severe neonatal liver cirrhosis and progressive hepatic dysfunction" ([UniProt Q5VW36](https://rest.uniprot.org/uniprotkb/Q5VW36.txt)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0859273 (liver disease, severe congenital) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0859273) |
| OMIM | 619991 (phenotype), 614606 (gene) | [UniProt](https://rest.uniprot.org/uniprotkb/Q5VW36.txt) |
| MedGen / UMLS | 1823968 / C5774195 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5774195) |
| ICD-11 | KB8Y, a residual "other specified" category assigned by KEGG | [KEGG H02730](https://www.kegg.jp/entry/H02730) |
| Orphanet | No cross-reference in the Monarch record | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0859273) |
| ICD-10, MeSH | None found in the resources retrieved | – |

**Synonyms:** SCOLIV; FOCAD deficiency ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5774195)).

**Curation status**
- ClinGen "has not yet published curations for FOCAD". GenCC shows one Moderate and one Strong submission ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:23377)).
- Genomics England PanelApp promoted *FOCAD* from Amber to **Green** (biallelic) on its Cholestasis panel on 11 Dec 2026 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/544/gene/FOCAD/)).

**Type of information:** individual patients in a cohort and case reports. No registry or EHR-derived dataset was found.

## 2. Etiology

- **Cause:** germline biallelic *FOCAD* loss of function. "By genome/exome sequencing, we found recessive variants in FOCAD segregating with the disease" ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/)).
- **Risk factors:** six of the ten original families had consanguineous backgrounds ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).
- **Modifiers, protective factors, gene–environment interactions:** none found.

## 3. Phenotypes

Unless noted, counts are from the 14-patient cohort as annotated by [HPO for OMIM:619991](https://ontology.jax.org/api/network/annotation/OMIM:619991), citing PMID 35864190. Counts marked † are my conversions of percentages printed in [PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/). Annotated features may not have been assessed in every child.

### Hepatic and laboratory

| Phenotype | HPO term | Frequency |
|---|---|---|
| Any hepatic abnormality | – | 14/14 (100%) |
| Cirrhosis | HP:0001394 (Cirrhosis) | 10/14 † (71.4%) |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | 10/14 |
| Splenomegaly | HP:0001744 (Splenomegaly) | 10/14 |
| Raised transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | 10/14 |
| Low albumin | HP:0003073 (Hypoalbuminemia) | 10/14 † |
| Abnormal liver ultrasound | HP:0031142 (Abnormal hepatic echogenicity) | 7/14 |
| Coagulopathy | HP:0001928 (Abnormality of coagulation) | 7/14 |
| Liver failure | HP:0001399 (Hepatic failure) | 6/14 |
| Raised AFP | HP:0006254 (Elevated circulating alpha-fetoprotein concentration) | 6/14 |
| Cholestasis | HP:0001406 (Intrahepatic cholestasis) | 5/14 |
| Jaundice | HP:0000952 (Jaundice) | 5/14 |
| Raised ferritin | HP:0003281 (Increased circulating ferritin concentration) | 5/14 |
| Ascites | HP:0001541 (Ascites) | 4/14 |
| Biliary hyperplasia | HP:0006560 (Biliary hyperplasia) | 4/14 |
| Hepatocyte ballooning | HP:0033193 (Ballooning hepatocyte degeneration) | 4/14 |
| Portal inflammation | HP:0033196 (Portal inflammation) | 4/14 |
| Steatosis | HP:0001397 (Hepatic steatosis) | 3/14 |
| Hepatic iron | HP:0012465 (Elevated hepatic iron concentration) | 3/14 |
| Encephalopathy | HP:0002480 (Hepatic encephalopathy) | 1/14 |

### Extrahepatic

| Phenotype | HPO term | Frequency |
|---|---|---|
| Abdominal distention | HP:0003270 (Abdominal distention) | 11/14 |
| Failure to thrive | HP:0001508 (Failure to thrive) | 10/14 |
| Prenatal growth restriction | HP:0001511 (Fetal growth restriction) | 9/14 |
| Diarrhea | HP:0002014 (Diarrhea) | 8/14 |
| Feeding difficulty | HP:0011968 (Feeding difficulties) | 6/14 |
| Inguinal hernia | HP:0000023 (Inguinal hernia) | 6/14 |
| Umbilical hernia | HP:0001537 (Umbilical hernia) | 5/14 |
| Hyperinsulinism | HP:0000825 (Hyperinsulinemic hypoglycemia) | 5/14 |
| Anemia | HP:0001903 (Anemia) | 5/14 |
| Thyroid hormone abnormality | HP:0031508 (Abnormal circulating thyroid hormone concentration) | 4/14 |
| Cow milk allergy | HP:0100327 (Cow milk allergy) | 4/14 |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | 3/14 |
| Sepsis | HP:0100806 (Sepsis) | 3/14 |
| Joint hypermobility | HP:0001382 (Joint hypermobility) | 3/14 |
| Neurodevelopmental delay | HP:0012758 (Neurodevelopmental delay) | 1/14 |

Grouped rates from the paper ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)):
- Metabolic anomalies 85.7%, respiratory problems 50%, congenital cardiac defects 42.9%, genitourinary findings 42.9%.
- Craniofacial abnormalities 35.7%; the facial findings were mild.
- Neurological signs were "rare and nonspecific".

### Features added by later cases
- **Neutropenia:** HP:0001875 (Decreased total neutrophil count), noted from age 1 and persistent from 2 y 3 m. The same boy had HP:0000252 (Microcephaly), HP:0000400 (Macrotia), sparse hair, myopia and subclinical hypothyroidism ([PMID 41608453](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/), 13 Jan 2026).
- **Bone and coagulation:** metabolic bone disease with multiple fractures, HP:0005521 (Disseminated intravascular coagulation) and hyperinsulinemic hypoglycemia, in a preterm girl ([PMID 41189834](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580608/), 3 Oct 2025).

**Quality of life:** no EQ-5D, SF-36, PedsQL or similar data were found.

## 4. Genetic and molecular information

### Gene
- FOCAD is a 1,801-residue protein. MANE Select transcript is NM_001375567.1 ([UniProt](https://rest.uniprot.org/uniprotkb/Q5VW36.txt)).
- In 2022 it was described as "a poorly characterized protein whose exact function and structure remain unknown" ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).
- Heterozygous loss is tolerated at population level: pLI 0, LOEUF 0.96 ([ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:23377)).

### Published variants

| Variant (as published) | Type | Source |
|---|---|---|
| c.2587C>T p.Arg863* | Nonsense | PMID 35864190 |
| c.583C>T p.Arg195* | Nonsense | PMID 35864190 |
| c.460C>T p.Gln154* | Nonsense | PMID 35864190 |
| c.2675dupC p.Trp893Leufs*32 | Frameshift | PMID 35864190 |
| c.4343delT p.Leu1448Cysfs*3 | Frameshift | PMID 35864190 |
| c.1820-24876_4496+6663del | 164.8 kb deletion, exons 14–37 | PMID 35864190 |
| c.58-1G>C; c.2107-1G>A; c.1662+1G>A | Splice site | PMID 35864190 |
| c.5004G>C (p.Lys1668Asn); c.3529G>A (p.Gly1177Arg) | Predicted splice; also catalogued as missense | PMID 35864190; [UniProt](https://rest.uniprot.org/uniprotkb/Q5VW36.txt) |
| c.1687C>T p.Arg563Cys, in cis with c.3694G>C p.Ala1232Pro | Missense; UniProt calls R563C uncertain | PMID 35864190; UniProt |
| c.5339T>C p.Leu1780Pro | Missense | PMID 35864190 |
| c.4435del p.Lys1475Asnfs* plus exon 6–7 deletion | Compound heterozygous | [PMID 41189834](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580608/) |
| c.4203C>G p.Tyr1401* plus c.2303dupC p.Leu769Phefs*54 | Compound heterozygous | [PMID 39694570](https://pubmed.ncbi.nlm.nih.gov/39694570/) (Chinese; Jan 2025) |
| NM_001375570.1:c.1455+1G>T p.(Thr475_Val486del) | Homozygous splice, in-frame loss of 12 residues | [PMID 41608453](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/) |
| c.187C>T | Listed as a definitive diagnosis; zygosity not retrieved | [PMID 41790749](https://pubmed.ncbi.nlm.nih.gov/41790749/) (Feb 2026) |

**Numbering trap:** the Nuzhnaya variant c.1455+1G>T is the same ClinVar record (3906956) listed on MANE Select as **c.1560+1G>T**.

**Zygosity in the cohort:** F1–F3 were compound heterozygous and F4–F10 homozygous ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).

### ClinVar (E-utilities query, Dec 2026)
- 1,135 single-gene *FOCAD* records in total.
- Seven are Pathogenic. Five of those are 2022 entries with no assertion criteria.
- Seven are Likely pathogenic, including c.5231_5241del, c.3675+1G>A and c.2961+1G>T.
- Two more have conflicting classifications (c.2625+2T>C, c.782G>A).
- No expert-panel review was seen.

### Allele frequency
- Four cohort alleles are in public databases "with very low frequencies (minor allele frequency ≤10−4)". The rest were private ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).
- The gnomAD v4.1.0 figure for c.1455+1G>T is printed as "0.00004091%". That may be a proportion mislabelled as a percentage (inferred), so check gnomAD directly.

### Functional consequence
- Loss of function. FOCAD protein was "almost negligible" in fibroblasts from both patients tested. One carried only missense changes on one allele, which supports their pathogenicity ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).
- The c.1455+1G>T proband "expressed only an aberrant transcript isoform with a 36-nucleotide truncation in exon 11". Destabilization of the protein is an in silico prediction ([PMC12836385](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/)).

### Reports that should not count as established cases
- **Compound heterozygous VUS/VUS:** p.Tyr511Cys (REVEL 0.204) and p.Pro1713Thr (REVEL 0.011), in a growth-restricted boy whose cholestasis resolved by 6 months. The authors say causality "cannot yet be definitively proven" ([PMID 40662096](https://pmc.ncbi.nlm.nih.gov/articles/PMC12256164/), Jul 2025).
- **Heterozygous VUS:** p.Phe1538Leu in an 18-year-old with acute liver failure and an additional ERCC2 variant. The authors state "no causal relationship with the hepatic phenotype can be established" ([PMID 43172274](https://pmc.ncbi.nlm.nih.gov/articles/PMC13869087/), Dec 2026).
- **Homozygous VUS in an adult:** a patient with cryptogenic cirrhosis in a 53-adult exome cohort ([PMID 40870862](https://pmc.ncbi.nlm.nih.gov/articles/PMC12385362/), 2025). If confirmed, it would extend the age range. The variant and history details came only from an unverified extraction.

### Germline cancer predisposition: a separate and unsettled question
- **For:**
  - "monoallelic germline deletions in the tumour suppressor gene FOCAD underlie moderate genetic predisposition" to polyposis and colorectal cancer ([PMID 25712196](https://pubmed.ncbi.nlm.nih.gov/25712196/), 2015).
  - An internal *FOCAD* deletion was found in all tested members of a four-generation juvenile polyposis family ([PMID 35622075](https://pubmed.ncbi.nlm.nih.gov/35622075/), 2022).
- **Equivocal:** predicted deleterious variants were overrepresented in 177 polyposis patients, but not significantly ([PMID 31243857](https://pubmed.ncbi.nlm.nih.gov/31243857/), 2019).
- **Against:** a study of 473 familial or early-onset colorectal cancer cases reported "Lack of association" for *FOCAD* variants, while leaving large deletions open ([PMID 32449991](https://pubmed.ncbi.nlm.nih.gov/32449991/), 2020).
- **In SCOLIV families:** "no predispositions to neurological disorders or any form of cancer" were documented in probands or heterozygous relatives ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)). The probands were under 15, so this is weak reassurance (inferred).
- **Lump/split call:** I would keep the monoallelic polyposis association out of the SCOLIV entry.

**Modifier genes, epigenetic changes, recurrent chromosomal abnormalities:** none reported. The 164.8 kb intragenic deletion is the largest structural allele found.

## 5. Environmental information

No environmental, lifestyle or infectious cause was found. Sepsis (3/14) and pneumonia (2/14) are recorded as clinical features, not triggers ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:619991)).

## 6. Mechanism and pathophysiology

### Ordered causal chain
1. Biallelic *FOCAD* variants **lead to** near-absent FOCAD protein. *Demonstrated* in fibroblasts from two patients.
2. FOCAD loss **reduces** SKIC2 and SKIC3 protein, while SKIC8 is unchanged. *Demonstrated* in human knockout lines; SKIC2 loss was also shown in patient fibroblasts.
3. SKIC2/SKIC3 depletion **compromises** SKI-dependent cytoplasmic mRNA surveillance. *Inferred* from protein loss, known SKI biology and altered RNA-degradation signatures in zebrafish liver. No surveillance reporter or exosome activity assay was found in the paper.
4. Impaired surveillance **is proposed to cause** accumulation of aberrant transcripts and ribosome stalling. *Speculative*: "We can surmise that certain transcripts... may accumulate".
5. FOCAD-deficient hepatocytes **develop** persistent injury and reduced *ALB* expression. *Demonstrated* in a hepatocyte line; the link from step 4 is inferred. From here the mechanism branches:
   - **5a.** Hepatocytes **overproduce** CCL2, which **may promote** inflammation and fibrosis. CCL2 excess is *demonstrated in vitro*; its role in patients is *inferred*.
   - **5b.** Synthetic failure **results in** hypoalbuminemia, coagulopathy and ascites. *Inferred.*
6. Chronic hepatocyte injury **leads to** fibrosis and micronodular cirrhosis. *Observed* in patients; zebrafish show excess collagen and cell death.
7. Cirrhosis **results in** portal hypertension, liver failure and early death. *Observed clinically.*
8. Separately, FOCAD loss outside the liver **may cause** diarrhea, growth restriction, neutropenia and hyperinsulinism. *Inferred by analogy* with SKIC2/SKIC3 disease.

All steps draw on [PMID 35864190 / PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/); the neutropenia component draws on [PMC12836385](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/).

### Molecular detail
- **Core claim:** "FOCAD deficiency compromises the SKI mRNA surveillance pathway by reducing the levels of the RNA helicase SKIC2" and its cofactor SKIC3 ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/)).
- **Independent support:**
  - A mouse embryonic stem cell study identified "AVEN and FOCAD as SKIV2L interactors" ([PMID 32048998](https://pubmed.ncbi.nlm.nih.gov/32048998/), 2020). SKIV2L is SKIC2.
  - A cancer-dependency study calls FOCAD "a stabilizer of the superkiller complex" ([PMID 39910293](https://pubmed.ncbi.nlm.nih.gov/39910293/), Nature, Feb 2025).
- **Normal pathway:** SKI threads ribosome-bound RNA to the exosome through a gating system ([PMID 35120588](https://pubmed.ncbi.nlm.nih.gov/35120588/), 2022). The HBS1LV3 isoform links SKI to the cytoplasmic exosome in humans ([PMID 28204585](https://pubmed.ncbi.nlm.nih.gov/28204585/), 2017).
- **Ribosome rescue dependency:**
  - Cancer cells lacking FOCAD become dependent on PELO ([PMID 39910293](https://pubmed.ncbi.nlm.nih.gov/39910293/)) and HBS1L ([PMID 41101730](https://pubmed.ncbi.nlm.nih.gov/41101730/), 2026).
  - FOCAD-null patient cells might share this dependency (inferred, untested).

### Cell types
- "FOCAD knockout hepatocytes exhibited lowered albumin expression and signs of persistent injury" ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/)).
  - Up: *CK19*, *LCN2*, *CHAC1*. Down: *ALB*, *CYP3A4*, *LOX*.
  - Secreted CCL2, IL-7 and MIF rose in a 65-plex assay ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).
- Knockout stellate cells showed no change in activation state or TGFβ1 response. The authors therefore propose hepatocytes as the cell of origin. The LX-2 line used is already "semi-activated", which limits that conclusion.

### Molecular profiling (zebrafish liver)
- **Transcriptome:** 68 genes up and 100 down, with immune, redox, iron and metabolic enrichment, plus altered RNA-degradation and mRNA-surveillance pathways.
- **Lipidome:** changes in PC, PE, SM, PI, PG and LPC species.
- No patient liver transcriptome, single-cell or spatial data were found.

### Main evidence gaps
I found no SKIC2/SKIC3 mRNA measurement, no FOCAD re-expression rescue, no protein half-life assay and no albumin protein assay in the founding paper. "Produce significantly less albumin" therefore rests on mRNA data.

### Suggested terms
- **Genes:** HGNC:10898 (SKIC2), HGNC:23639 (SKIC3), HGNC:30300 (SKIC8), HGNC:10618 (CCL2), HGNC:1603 (CCR2), HGNC:399 (ALB), HGNC:8829 (PELO), HGNC:4834 (HBS1L).
- **Biological process:** GO:0000956 (nuclear-transcribed mRNA catabolic process), GO:0070481 (nuclear-transcribed mRNA catabolic process, non-stop decay), GO:0050821 (protein stabilization), GO:0036333 (hepatocyte homeostasis), GO:0032602 (chemokine production), GO:0072344 (rescue of stalled cytosolic ribosome).
- **Cell types:** CL:0000182 (hepatocyte) as primary; CL:0000632 (hepatic stellate cell), CL:1000488 (cholangiocyte), CL:0000775 (neutrophil) as secondary or inferred.

## 7. Anatomical structures affected

| Level | Structure | Basis |
|---|---|---|
| Primary organ | UBERON:0002107 (liver); UBERON:0001280 (liver parenchyma) | Cirrhosis, histology |
| Secondary | UBERON:0002106 (spleen) | Splenomegaly 10/14 |
| Secondary | UBERON:0002108 (small intestine) | Diarrhea 8/14; site inferred |
| Secondary | UBERON:0002394 (bile duct) | Biliary hyperplasia 4/14 |
| Subcellular | GO:0005829 (cytosol) | Endogenous FOCAD exclusively cytosolic in fibroblasts |
| Subcellular | GO:0055087 (Ski complex); GO:0000177 (cytoplasmic exosome (RNase complex)) | Pathway location |
| Subcellular | GO:0005925 (focal adhesion) | Glioma study; vinculin binding |

The two localizations come from different systems: focal adhesion in glioma ([PMID 22427331](https://pubmed.ncbi.nlm.nih.gov/22427331/), 2012) and cytosol in fibroblasts and HEK293T cells ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)). The cytosolic pool fits the liver disease mechanism better. Lateralization does not apply.

## 8. Temporal development

- **Onset** ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:619991)): HP:0003623 (Neonatal onset) 7/14; HP:0003593 (Infantile onset) 5/14; HP:0003577 (Congenital onset) 1/14; HP:0003621 (Juvenile onset) 1/14. Growth restriction in 9/14 shows that prenatal effects are common.
- **Progression:** usually progressive, at variable speed. One infant needed a transplant at 3 months ([PMID 41189834](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580608/)). Another presented at 8 months and was transplanted at 25 months ([PMID 41608453](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/)).
- **Remission:** cholestasis resolved spontaneously only in the VUS/VUS case, which may not be this disease.
- **Critical period:** the first year, when five of the six cohort deaths occurred.
- No staging system exists.

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** no unaffected biallelic individual was reported in the sources read, but no formal estimate exists. The authors read the public-database alleles as "suggesting that undiagnosed cases exist".
- **Expressivity:** variable. No genotype–phenotype correlation has been established.
- **Prevalence, incidence, carrier frequency:** no estimates found.
- **Reported cases:** by my count, about 18 individuals with variants reported as disease-causing: the 14 cohort children plus PMIDs 41189834, 39694570, 41608453 and 41790749. The last is provisional because zygosity was not retrieved.
- **Geography:** diagnosing centers were in India, France, the United States, Saudi Arabia (three families), Pakistan, Portugal and Brazil (two families) ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)). These are center locations, not ancestry.
- **Founder effects, sex ratio, anticipation, germline mosaicism:** no data found.

## 10. Diagnostics

**Laboratory.** Transaminases, albumin, INR, conjugated bilirubin, AFP, ferritin, glucose with insulin, blood count and thyroid function match the reported abnormalities. This grouping is inferred, not a published protocol. No disease-specific biomarker exists.

**Imaging.** Ultrasound may show altered echogenicity (7/14). One infant had an "oedematous liver with echogenic portal triads" giving a "starry-sky appearance" ([PMC12580608](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580608/)). Echocardiography is reasonable given cardiac defects in 42.9% (inferred).

**Histology**
- Explant at 6 months: "collapsed lobules and severe cirrhosis". Electron microscopy showed vesicular steatosis and enlarged lysosomes.
- Biopsy at 17 months: "broad septal fibrosis" with diastase-digestible glycogen ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).
- Biopsy at 2 years: HP:0001413 (Micronodular cirrhosis) with mixed steatosis, bile duct proliferation and lymphoid infiltration ([PMC12836385](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/)).

**Genetic testing**
- Trio NCIT:C101295 (Whole Exome Sequencing) or genome sequencing is the practical route, because the gene is recent and may be missing from older panels (inferred).
- **Copy-number analysis matters.** Two published patients carried an exon-level deletion on one allele (exons 14–37; exons 6–7). A single truncating *FOCAD* variant in a cirrhotic infant should prompt a search for a second deletion or splice allele (inferred).
- RNA from fibroblasts resolved a splice variant ([PMC12836385](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/)).
- Karyotype, FISH, mitochondrial DNA and repeat-expansion testing have no FOCAD-specific role in the sources found.

**Diagnostic criteria:** none published.

**Main differential: trichohepatoenteric syndrome (THES).** MONDO:0013818 (trichohepatoenteric syndrome 2) and MONDO:0024541 (trichohepatoenteric syndrome 1). Data are from Table 1 of [PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/), which labels *SKIC2* disease type 1 and *SKIC3* disease type 2. Check this against current OMIM/MONDO numbering before linking.

| Feature | FOCAD (n=14) | THES, SKIC2 (n=31) | THES, SKIC3 (n=65) |
|---|---|---|---|
| Hepatic abnormality | 100% | 88% | 51% |
| Diarrhea | 57.1% | 100% | 100% |
| Hair abnormality | 7.1% | 89% | 95% |
| Immune deficiency | 7.1% | 44% | 56% |
| Craniofacial | 35.7% | 84% | 84% |
| Skin abnormality | 21.4% | 53% | 39% |
| Growth restriction (IUGR) | 64.3% | 86% | 70% |

In short, liver-dominant disease with largely normal hair points to *FOCAD*. The boundary is soft: the 2026 splice case had sparse hair and neutropenia. FARSA deficiency is another cause of neonatal cholestasis progressing to multisystem disease with cirrhosis ([PMC11971029](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11971029/)).

**Screening:** no newborn screening was found. Cascade testing of siblings is reasonable once both alleles are known (inferred).

## 11. Outcome and prognosis

- **Mortality:** 6/14 (43%) died "due to hepatic or multiorgan failure", "5 of them before the age of 1 year" ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)). A further infant, with p.Tyr1401* and p.Leu769Phefs*54, died at or after about 2 months ([PMID 39694570](https://pubmed.ncbi.nlm.nih.gov/39694570/)).
- **Survival curves and life expectancy:** not available. All cohort patients were under 15 at report.
- **Transplant outcomes:**

| Age at transplant | Donor | Outcome | Source |
|---|---|---|---|
| 6 months | Not retrieved | Died of multiorgan failure 2 weeks later | [PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/) |
| 3 months | Deceased, left lateral segment | Mild rejection; "now thriving at three years of age" | [PMC12580608](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580608/) |
| 25 months | Living, father | Bowel obstruction, one rejection episode; well at 3 y 3 m | [PMC12836385](https://pmc.ncbi.nlm.nih.gov/articles/PMC12836385/) |

- **Persistent extrahepatic disease:** neutropenia continued after transplant in the 2026 case, so transplant should not be presented as correcting the systemic disorder (inferred from one patient).
- **Prognostic factors:** none validated.
- **Caveat on that report:** it describes "normalized liver function" in the Discussion but "mild cytolysis" in the Results. It also gives inconsistent follow-up lengths (about 1 year versus "almost two-year").

## 12. Treatment

No disease-modifying therapy or treatment guideline was found, and ClinicalTrials.gov returned **no studies** for FOCAD ([query](https://clinicaltrials.gov/api/v2/studies?query.term=FOCAD&pageSize=20), Dec 2026).

| Intervention | Term | Evidence |
|---|---|---|
| Liver transplant | NCIT:C15271 (Liver Transplantation) | Three patients (§11) |
| Supportive care: albumin, diuretics, vitamin K, plasma, nutrition | NCIT:C15747 (Supportive Care) | Case report, PMID 41189834 |
| Diazoxide for hyperinsulinism | NCIT:C428 (Diazoxide); CHEBI:4495 (diazoxide) | Case report, PMID 41189834; also used in the VUS case, PMID 40662096 |
| Post-transplant immunosuppression | NCIT:C1311 (Tacrolimus), NCIT:C290 (Azathioprine), NCIT:C769 (Prednisolone) | Case report, PMID 41189834 |
| Methylprednisolone pulses for rejection | NCIT:C647 (Methylprednisolone) | Case report, PMID 41608453 |
| G-CSF for neutropenia | NCIT:C26078 (Granulocyte Colony-Stimulating Factor) | Case report, PMID 41608453; response not reported |

**Investigational**
- **CCL2/CCR2 blockade:** the founding paper proposes "a possible therapeutic intervention point via inhibition of the CCL2/CCR2 signaling axis" ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/)). This rests on cell-line secretion data, with no reported FOCAD model or patient treated.
- **Gene, cell or RNA therapy:** no FOCAD-specific work found.

**Theoretical safety concern (inferred).** Drugs that exploit FOCAD loss are in development for cancer, such as the HBS1L degrader TNG961, which "regresses FOCAD-negative xenografts" ([PMID 42001523](https://pubmed.ncbi.nlm.nih.gov/42001523/), 2026). People with constitutional FOCAD deficiency could be unusually vulnerable to them.

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling). Prenatal or preimplantation testing is feasible once both familial alleles are confirmed. This is standard recessive-disease practice, not FOCAD-specific evidence.
- **Secondary:** Raja and colleagues' case led to a call to consider FOCAD testing when neonatal cirrhosis is unexplained ([PMID 41189834](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580608/)).
- **Tertiary:** no published surveillance schedule. Glucose, growth, coagulation, portal hypertension, blood count, thyroid and cardiac review follow from the phenotype (inferred). No hepatocellular carcinoma was identified in the sources read, but follow-up is short.
- **Heterozygous parents:** evidence does not support a defined colorectal surveillance recommendation (§4). Carriers of large deletions are the least settled group.
- **Immunization, behavioral and public health measures:** no disease-specific data.

## 14. Other species and natural disease

- **Orthologs:** mouse *Focad*, NCBI Gene 230393, NCBITaxon:10090 (Mus musculus); zebrafish *focad*, NCBI Gene 100150998, NCBITaxon:7955 (Danio rerio).
- **Natural disease:** none found, although OMIA was not searched directly.
- **Conservation:** loss of the zebrafish gene produces liver disease resembling the human disorder ([PMID 35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/)).
- **Transmission:** not applicable.

## 15. Model organisms

### Zebrafish knockout (best available model)
Exon 4 frameshift alleles Δ7 and Δ8, studied as maternal-zygotic nulls. "Zebrafish lacking focad phenocopied the human disease" ([PMC7615854](https://pmc.ncbi.nlm.nih.gov/articles/PMC7615854/)).

| Human feature | Zebrafish finding |
|---|---|
| Early mortality | 49% survival versus 76% in heterozygous siblings at 70 days |
| Growth failure | Smaller body size at 3 months |
| Fibrosis/cirrhosis | Increased liver collagen; swollen, steatotic hepatocytes |
| Hepatocyte injury | Increased TUNEL staining |
| Inflammation | About tenfold rise in *saa* expression |

**Limitations:** about half of the mutants survive to 70 days. Maternal-zygotic loss has no human equivalent (inferred).

### Human cell models
- Patient dermal fibroblasts show FOCAD and SKIC2 loss.
- CRISPR knockouts of Hc3716-hTERT hepatocytes and LX-2 stellate cells show SKIC2/SKIC3 loss. Only hepatocytes showed an injury phenotype.
- **Limitation:** these are immortalized lines, and no iPSC-derived or organoid model of SCOLIV was found.

### Mouse
- MGI lists 19 *Focad* alleles and "6 phenotypes from 1 allele in 1 genetic background" ([MGI:2676921](https://www.informatics.jax.org/marker/MGI:2676921)).
- IMPC flags significant effects in several systems, including mortality/aging, digestive, embryo and growth ([IMPC](https://www.mousephenotype.org/data/genes/MGI:2676921)). The specific calls and viability data did not load.
- No published mouse liver characterization was found. This is a clear research gap.

---

## Curation cautions

1. **One cohort drives all frequencies.** HPO annotations and Table 1 share the same 14 patients, so they are not independent support.
2. **Label the SKI mechanism in two parts.** Loss of SKIC2/SKIC3 protein is demonstrated. Defective RNA surveillance as the cause of liver injury is inferred.
3. **Keep the VUS cases out of phenotype counts:** PMIDs 40662096, 43172274 and 40870862.
4. **c.1455+1G>T classification differs.** It is "likely pathogenic" (PVS1, PM2) in the paper's Results, but pathogenic in its abstract and in ClinVar.
5. **Not verified:** OMIM text, cohort supplementary tables, per-patient sex and ancestry, Orphanet, and direct gnomAD frequencies.

## Principal references

| PMID | Citation | Evidence type |
|---|---|---|
| [35864190](https://pubmed.ncbi.nlm.nih.gov/35864190/) | Moreno Traspas R et al. Nat Genet 2022;54:1214–26 | Human cohort, zebrafish, in vitro |
| [36530527](https://pubmed.ncbi.nlm.nih.gov/36530527/) | Shao J. Glob Med Genet 2022;9:263–4 | Commentary (citation only; text not read) |
| [39694570](https://pubmed.ncbi.nlm.nih.gov/39694570/) | Li YP et al. Zhonghua Er Ke Za Zhi 2025;63:90–1 | Case report (abstract only) |
| [40662096](https://pubmed.ncbi.nlm.nih.gov/40662096/) | Tarrell A et al. Case Rep Genet 2025:9569160 | Case report, VUS |
| [41189834](https://pubmed.ncbi.nlm.nih.gov/41189834/) | Raja S et al. Cureus 2025;17:e93764 | Case report |
| [41608453](https://pubmed.ncbi.nlm.nih.gov/41608453/) | Nuzhnaya E et al. Front Med 2026;12:1680857 | Case report, patient RNA |
| [41790749](https://pubmed.ncbi.nlm.nih.gov/41790749/) | Bozkurt Kekilli S et al. Hum Mol Genet 2026;35:ddag008 | Exome cohort (abstract only) |
| [40870862](https://pubmed.ncbi.nlm.nih.gov/40870862/) | Moral K et al. Diagnostics 2025;15:2010 | Exome cohort, VUS |
| [43172274](https://pubmed.ncbi.nlm.nih.gov/43172274/) | Niu B et al. Medicine 2026;105:e51888 | Case report, heterozygous VUS |
| [39910293](https://pubmed.ncbi.nlm.nih.gov/39910293/) | Borck PC et al. Nature 2025;638:1104–11 | Cancer cell lines (abstract only) |
| [41101730](https://pubmed.ncbi.nlm.nih.gov/41101730/) | Zhang H et al. BBA Mol Cell Res 2026;1873:120070 | Cell lines, xenograft (abstract only) |
| [25712196](https://pubmed.ncbi.nlm.nih.gov/25712196/) | Weren RD et al. J Pathol 2015;236:155–64 | Human germline deletion study (abstract only) |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 85 |
| Resolved | 85 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 85 |
| On topic | 26 |
| Off topic | 8 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC7615854` *(abstract only)*: "a poorly characterized protein whose exact function and structure remain unknown"
  - closest text in source: "Cirrhosis is usually a late-onset and life-threatening disease characterized by fibrotic scarring and inflammation that disrupts liver architecture and function"
- `PMC:PMC12580608`: "starry-sky appearance"
  - Text part not found as substring: 'starry-sky appearance'
- `PMC:PMC7615854` *(abstract only)*: "5 of them before the age of 1 year"
  - Text part not found as substring: '5 of them before the age of 1 year' (note: only abstract available for PMID:35864190, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:35120588` (3 mentions) - The human SKI complex regulates channeling of ribosome-bound RNA to the exosome via an intrinsic gatekeeping mechanism.
  - shared terms: cell
- `PMC:PMC13817651` (1 mention) - Structural themes of cereblon-recruiting degraders: selected recent examples.
  - shared terms: none
- `PMC:PMC11347298` (1 mention) - Ferroptosis in the adjuvant treatment of lung cancer-the potential of selected botanical drugs and isolated metabolites.
  - shared terms: cell
- `PMC:PMC8704137` (1 mention) - Ferroptosis in Non-Small Cell Lung Cancer: Progression and Therapeutic Potential on It.
  - shared terms: cell
- `PMC:PMC13677149` (1 mention) - Precision in RNA degradation: helicases, ribosome and RNA polymerase stalling, and RNA modifications.
  - shared terms: cell
- `PMC:PMC11531954` (1 mention) - Genomic structural variants analysis in leukemia by a novel cytogenetic technique: Optical genome mapping.
  - shared terms: variant
- `PMC:PMC8116306` (1 mention) - The role of RST1 and RIPR proteins in plant RNA quality control systems.
  - shared terms: gene
- `PMC:PMC10955378` (1 mention) - Ferroptosis in lung cancer: dual role, multi-level regulation, and new therapeutic strategies.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `focad`, `liver`, `patient`, `pmc7615854`, `disease`, `found`, `gene`, `inferred`, `loss`, `cohort`, `cirrhosis`, `variant`, `count`, `cell`, `phenotype`, `allele`, `skic2`, `heterozygous`, `skic3`, `growth`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 91 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 64 |
| Terms named correctly | 64 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:2676921` (6 mentions), reported as "listed in the `mgd_id` field"
- `RGD:1311849` (1 mention)
- `OMIM:619991` (5 mentions)

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001399` (1 mention)
- `HP:0033196` (1 mention)
- `HP:0001537` (1 mention)
- `HP:0031508` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C428` (1 mention)
- `NCIT:C26078` (1 mention)

### Terms whose obsolescence could not be checked

7 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000952` (1 mention)
- `HP:0002480` (1 mention)
- `HP:0002014` (1 mention)
- `HP:0001382` (1 mention)
- `GO:0055087` (1 mention)
- `HP:0003621` (1 mention)
- `MONDO:0024541` (1 mention)

72 of 91 terms resolved to a current term; the rest could not be looked up either way.