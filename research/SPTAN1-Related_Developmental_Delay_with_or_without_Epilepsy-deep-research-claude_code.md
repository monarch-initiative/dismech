---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T08:12:25.687454'
end_time: '2026-12-23T08:19:01.710065'
duration_seconds: 396.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SPTAN1-Related Developmental Delay with or without Epilepsy
  mondo_id: MONDO:0957815
  category: Mendelian
  causal_genes: SPTAN1
  omim_id: OMIM:620540
  synonyms: DDEP; SPTAN1-related neurodevelopmental disorder, mild form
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
  web_search_requests: 6
  num_turns: 16
  total_cost_usd: 1.205686525
  session_id: 14a0392c-449a-43c5-8f3b-608aeae7f6ef
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 115
  retrieval_calls: 113
  assistant_text_blocks: 2
citation_count: 1
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 17
  on_topic: 14
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 57
  labels_matching: 57
  not_configured: 1
  not_configured_terms:
  - OMIM:620540
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SPTAN1-Related Developmental Delay with or without Epilepsy
- **MONDO ID:** MONDO:0957815 (if available)
- **Causal gene(s):** SPTAN1
- **OMIM:** OMIM:620540
- **Synonyms:** DDEP; SPTAN1-related neurodevelopmental disorder, mild form
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SPTAN1-Related Developmental Delay with or without Epilepsy** covering all of the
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

I'm gathering the main SPTAN1 cohort papers. Next I'll look up the mouse models, mechanism papers, and ontology IDs.

# SPTAN1-Related Developmental Delay with or without Epilepsy (DEVEP; OMIM:620540; MONDO:0957815): research report

**Scope and method.** The disease is caused by heterozygous variants in **SPTAN1** (HGNC:11273 (SPTAN1)), which encodes non-erythrocytic αII-spectrin. It is the milder neurodevelopmental part of the SPTAN1 spectrum. It is distinct from developmental and epileptic encephalopathy 5 (MONDO:0013277 (developmental and epileptic encephalopathy, 5); OMIM 613477) and from spastic paraplegia 91 (MONDO:0957813 (spastic paraplegia 91, autosomal dominant, with or without cerebellar ataxia); OMIM 620538).

Sources were retrieved this session from PMC, Europe PMC, KEGG, OLS4 and HGNC REST.

- **Blocked:** OMIM (omim.org returned HTTP 403), Orphanet (not retrieved) and one University of Minnesota page (403).
- **Quotes:** Some come from a fetch agent that capped quotes at about 125 characters. Where I only have a paraphrase, I say so.
- **Unverified data:** Claims marked *[unverified]* come from model summaries of parts of full texts that I could not check word for word.

---

## 1. Disease information

- **Overview.** KEGG H02989 describes the disease this way: *"Developmental delay with or without epilepsy (DEVEP) is a clinically heterogeneous neurodevelopmental disorder… characterized by milder phenotypes of developmental delay with or without seizures… DEVEP is one part of the phenotypic spectrum caused by SPTAN1 variants."* (https://www.kegg.jp/entry/H02989)
- **Defining study.** Morsy et al. (2023) proposed three SPTAN1 subgroups: (1) developmental epileptic encephalopathy, (2) milder developmental delay with or without seizures (the subject of this report), and (3) pure or complex HSP/hereditary ataxia. Key quote: *"We found that SPTAN1 is a genetic cause of neurodevelopmental disorder, which we classified into 3 distinct subgroups."* (PMID:36331550; Genet Med 2023;25:76–89; doi:10.1016/j.gim.2022.09.013)
- **Identifiers:**

| Resource | Identifier |
|---|---|
| OMIM phenotype | 620540 |
| OMIM gene | 182810 |
| MONDO | MONDO:0957815 (developmental delay with or without epilepsy) |
| ICD-11 (from KEGG) | 8E7Y |
| KEGG disease | H02989 |
| HGNC | HGNC:11273 |
| Entrez Gene | 6709 |
| Ensembl | ENSG00000197694 |
| Locus | 9q34.11 |
| Orphanet, MeSH | Not retrieved |

- **Synonyms:** DEVEP / DDEP; "SPTAN1-related neurodevelopmental disorder, mild form"; and, in Syrbe et al. 2017, "mild to moderate intellectual disability with or without epilepsy and behavioural disorders".
- **Data source type:** Aggregated disease-level resources (OMIM, KEGG, MONDO) built on case series of individual patients. No EHR-based data were found.

## 2. Etiology

- **Cause.** The disease is monogenic, caused by heterozygous germline SPTAN1 variants that are mostly de novo, with some inherited dominantly.
  - In the 100,000 Genomes Project, DECIPHER and GeneMatcher series, 31 individuals carried *"heterozygous SPTAN1 variants or deletions."* Of these, *"The remaining 21 patients had developmental delay and seizures,"* and *"A total of 10 patients presented with pure or complex HSP/HA."* (PMID:36331550)
- **Genetic risk factors.** These are the causal variants (Section 4). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors, protective factors and gene–environment interactions.** None reported. I found no evidence of any, and none would be expected for a de novo Mendelian disorder.

## 3. Phenotypes

Frequencies are hard to give because the mild subgroup has been described in small series.

- **Syrbe et al. 2017 (PMID:29050398):** 6 of 20 patients were *"six patients with mild to moderate intellectual disability, with or without epilepsy and behavioural disorders."*
- **Morsy et al. 2023:** about 16 patients with developmental delay with or without seizures *[split unverified; the verbatim abstract gives only 21 with DD + seizures across both neurodevelopmental subgroups]*.

| Phenotype | HPO | Type / onset / course | Frequency and evidence |
|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | Sign; infancy; static or slowly improving | Core feature in essentially all patients (PMID:29050398; 36331550) |
| Intellectual disability, mild–moderate | HP:0001249 (Intellectual disability) | Childhood | 5/6 in the Syrbe mild group (one patient had normal cognition) *[per-patient table unverified]*; also both cases in PMID:30548380 |
| Seizures (often focal, myoclonic or myoclonic-atonic; frequently treatment-responsive) | HP:0001250 (Seizure); HP:0007359 (Focal-onset seizure); HP:0032794 (Myoclonic seizure) | Infancy to childhood (onset 2–10 y reported); variable | About 5/6 in the Syrbe mild group *[unverified]*; absent in both PMID:30548380 cases (*"He has never had seizures"*) |
| Autism | HP:0000717 (Autism) | Behavioral; childhood | 2/6 Syrbe mild patients *[unverified]* |
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | Behavioral | Reported in Syrbe P15 *[unverified]* and PMID:30548380 P2 |
| Behavioral abnormality | HP:0000708 (Atypical behavior) | Behavioral | Part of the Syrbe subgroup definition (PMID:29050398) |
| Speech delay / absent speech | HP:0000750 (Delayed speech and language development) | Childhood | Caregiver survey (n=25, all SPTAN1 phenotypes) reported *"absent or difficult speech"* (PMID:40261672, paraphrased) |
| Motor delay | HP:0001270 (Motor delay) | Infancy | PMID:30548380 (*"fine and gross motor impairment"*, paraphrased) |
| Ataxia | HP:0001251 (Ataxia) | Childhood; may progress | Syrbe P18; PMID:30548380 P2; Lu 2025 P1 (PMID:39988451) |
| Hypotonia | HP:0001252 (Hypotonia) | Infancy | PMID:30548380 P2 |
| Cerebellar atrophy or hypoplasia | HP:0001272 (Cerebellar atrophy) | Imaging | Syrbe: *"Out of seven patients harbouring mutations outside the α/β spectrin heterodimerization domain, four had normal brain imaging"*; isolated cerebellar atrophy in some (PMID:29050398) |
| Microcephaly | HP:0000252 (Microcephaly) | Sign | PMID:30548380 P1 |
| Ptosis | HP:0000508 (Ptosis) | Sign | PMID:30548380 P1 (bilateral) |
| Thyroid dysfunction | HP:0000821 (Hypothyroidism) | Lab | Both PMID:30548380 patients (P1 *"dysregulated TSH secretion"*); a novel association from a single report |

- **Quality of life.** No validated QoL (EQ-5D, SF-36) data exist. The caregiver survey reported a *"happy personality"*, a decline in cognitive and motor skills with age, vision and hearing abnormalities, autoimmune disease and weakened immune systems (PMID:40261672, abstract paraphrase; the survey covered all SPTAN1 phenotypes).

## 4. Genetic and molecular information

- **Gene.** SPTAN1 (HGNC:11273), "spectrin alpha, non-erythrocytic 1", at 9q34.11; OMIM 182810.
- **Variant classes in the mild subgroup.**
  - **Syrbe 2017 mild patients** *[per-patient detail unverified]*: missense variants p.(Gly178Asp), p.(Ala306Val), p.(His1239Arg) and p.(Arg1610Trp), plus in-frame deletions p.(Asp2303_Leu2305del) and p.(Ala927_Lys1002del). They were *"more likely to carry missense variants (4/6, 67%)"*, mostly outside the heterodimerization domain (5/6).
  - **Morsy 2023 DD-group truncating variants and deletions** (verbatim Table 1; my mapping of patients to columns is approximate):
    - c.4458delA p.Lys1486Asnfs*51 (AD)
    - c.2197C>T p.Arg733* (sporadic)
    - c.4936C>T p.Gln1646* (de novo)
    - c.1879C>T p.Arg627* (AD)
    - c.2612del p.Lys871Serfs*5 (de novo)
    - in-frame multi-exon deletions p.(Ile1563_?)del and p.(Asp1003_Lys1193)del (9q34.11 microdeletions, de novo) (PMID:36331550)
  - **Gartner 2018:** c.2950C>T p.Arg984* and c.6690-17G>A (a cryptic splice acceptor before exon 50), both de novo, in children without epilepsy. The authors concluded that both variants reduce SPTAN1 mRNA (PMID:30548380; NM_001130438.2).
  - **Lu 2025:** p.(Asn1839del), heterozygous, with developmental delay, motor problems and seizures. A homozygous p.(Gln1448Pro) variant arising through uniparental disomy 9 caused ataxia and mild ID. Zebrafish showed *"both variants create loss-of-function alleles"* (PMID:39988451).
- **Genotype–phenotype correlation.**
  - Severe DEE is linked to in-frame variants in the last two spectrin repeats, the α/β heterodimer nucleation site. *"Twelve of 13 patients with mutations located within the spectrin heterodimer contact site exhibited severe and progressive"* disease (PMID:29050398). Gartner et al. state that *"The last two spectrin repeats in the C-terminus of SPTAN1 contain all of the known variants associated with epilepsy"* (PMID:30548380).
  - The milder DD group is enriched for missense variants outside this site and for truncating variants (null alleles).
- **Functional class.**
  - DEE5 variants act through a dominant-negative mechanism (PMID:20493457; PMID:29337302: *"support a dominant-negative mechanism of SPTAN1 mutations in EIEE5"*).
  - Milder phenotypes are linked to loss of function or haploinsufficiency (PMID:30548380; 39988451).
  - **Caveat:** heterozygous null mice *"displayed no phenotype by 2 years of age"* (PMID:22159418), so human haploinsufficiency is plausible but not fully settled.
- **Classification and population data.**
  - Many variants are listed in ClinVar, but I did not retrieve ClinVar classifications this session.
  - SPTAN1 is highly LoF-intolerant: observed versus expected LoF counts are 8 vs 142.7, p < 5×10⁻¹⁵ (PMID:31515523). Causal variants are absent or ultra-rare in gnomAD.
- **Origin.** Germline, usually de novo. Dominant transmission occurs in some families (PMID:36331550).
- **Modifier genes and epigenetics.** None reported.
- **Chromosomal abnormalities.** Intragenic or small 9q34.11 deletions involving SPTAN1 have been reported (PMID:36331550). A larger 9q34.11 deletion syndrome also exists; a 2026 study defined a critical region *"excluding upstream NDD-associated genes, STXBP1 and SPTAN1"* (PMID:42432431).
- **Related allelic phenotypes.**
  - Autosomal recessive HSP candidate (PMID:31515523).
  - AD spastic paraplegia/ataxia, including p.Arg19Trp and p.Lys2083del (PMID:35150594).
  - Distal myopathy from heterozygous LoF variants in 14 families (medRxiv preprint, doi:10.1101/2024.09.23.24313872; not peer-reviewed).

## 5. Environmental information

None reported. There are no known environmental, lifestyle or infectious contributors. The disease is genetic.

## 6. Mechanism and pathophysiology

**Causal chain** (inferred steps are marked as inferred):

1. A heterozygous SPTAN1 variant (missense outside the heterodimer site, truncating, or in-frame deletion) **leads to** reduced functional αII-spectrin. Truncating variants reduce mRNA, probably through NMD (PMID:30548380). Missense or deletion alleles **result in** hypomorphic or loss-of-function protein (zebrafish data, PMID:39988451).
   - **Branch A (severe DEE5, contrast):** in-frame variants at the C-terminal heterodimer nucleation site **lead to** dominant-negative αII/βII heterodimers that are thermally unstable and **result in** aggregates (PMID:20493457; PMID:29050398, where aggregates were seen with p.(Glu2207del), p.(Asp2303_Leu2305dup) and p.(Arg2308_Met2309dup)).
   - **Branch B (milder DEVEP):** partial loss of function without strong aggregation. This is inferred from variant classes and fibroblast studies (aggregates were absent in some mild-group patients *[unverified]*).
2. Less αII-spectrin **leads to** secondary loss of its β-spectrin partners. In null mice, loss *"secondarily reduced by about 80% the steady state protein levels of βII- and βIII-spectrin"* (PMID:22159418). This **destabilizes** the periodic spectrin–actin membrane skeleton (GO:0014731 (spectrin-associated cytoskeleton); GO:0030864 (cortical actin cytoskeleton)).
3. Disrupted αII/βIV spectrin scaffolds **result in** failure to cluster ankyrin-G and voltage-gated sodium channels at the axon initial segment (GO:0043194 (axon initial segment)) and node of Ranvier (GO:0033268 (node of Ranvier)).
   - CRISPR deletion in rat cortex caused *"loss of the AIS, and decreased inhibitory innervation"* (PMID:29337302).
   - A Q1448P variant *"failed to restore voltage-gated sodium channel localization in sptan1-null axons"* (PMID:39988451, paraphrase with excerpt).
   - Avil-cre;Sptan1f/f mice have *"reduced numbers of nodes, disrupted paranodal junctions, and mislocalized Kv1 K+ channels"* (PMID:29038243).
4. AIS and polarity defects **lead to** abnormal dendritic and axonal development (GO:0007409 (axonogenesis); GO:0007010 (cytoskeleton organization)) and fewer inhibitory synapses (gephyrin puncta down 45.8%, PMID:29337302).
5. Network consequences then branch:
   - (a) Reduced inhibition and altered AIS excitability **result in** neuronal hyperexcitability and seizures. R1098Q mice show *"abnormal electroencephalographic activity, increased neuronal excitability, and heightened sensitivity to a chemoconvulsant"* with fewer, shorter AIS (PMID:41370269).
   - (b) Abnormal neurodevelopment **results in** developmental delay, ID and autism. This step is inferred.
   - (c) Large-diameter myelinated axons lose mechanical resilience, which **leads to** axonal degeneration and ataxia or spasticity. Mice show *"severe ataxia due to preferential degeneration of large-diameter myelinated axons"* (PMID:29038243). R1098Q mice develop progressive ataxia from enhanced calpain cleavage (PMID:33790315).
6. Over time this **may lead to** cerebellar atrophy and a slow decline in cognitive and motor skills, as caregivers report (PMID:40261672). This link is inferred for the mild form.

**Mechanism categories:**

- **Protein dysfunction:** αII-spectrin binds calmodulin (GO:0005516 (calmodulin binding)) and is a calpain substrate. R1098Q reduces calmodulin affinity and increases calpain sensitivity (PMID:33790315).
- **Pathways:** KEGG lists hsa04517 (IGSF CAM signaling) (KEGG H02989).
- **Not implicated:** No metabolic, immune, epigenetic or transcriptomic profiling data were found. No single-cell, spatial or CRISPR-screen data were found for SPTAN1 disease.
- **Cell types:**
  - CL:0000540 (neuron)
  - CL:0000679 (glutamatergic neuron)
  - CL:0011005 (GABAergic interneuron)
  - CL:0000121 (Purkinje cell), inferred from cerebellar involvement
  - CL:0000128 (oligodendrocyte), relevant to DEE5 hypomyelination (PMID:20493457)
  - CL:0000057 (fibroblast), the patient cell model

## 7. Anatomical structures affected

- **Primary system:** the nervous system.
  - UBERON:0000955 (brain), UBERON:0000956 (cerebral cortex), UBERON:0002037 (cerebellum).
  - Peripheral or spinal long axons in the overlapping phenotypes: UBERON:0002240 (spinal cord).
  - In the severe spectrum: UBERON:0002316 (white matter), UBERON:0002336 (corpus callosum), UBERON:0002298 (brainstem). Imaging terms: HP:0033725 (Thin corpus callosum), HP:0002059 (Cerebral atrophy), HP:0006808 (Cerebral hypomyelination).
- **Possible secondary involvement:** thyroid (PMID:30548380), and vision and hearing (PMID:40261672). Both are low-evidence.
- **Subcellular:** GO:0008091 (spectrin), GO:0043194 (axon initial segment), GO:0033268 (node of Ranvier), GO:0030424 (axon), GO:0014069 (postsynaptic density). αII-spectrin *"is expressed ubiquitously in rodent and human somatodendritic and axonal domains"* (PMID:29337302).
- **Lateralization:** bilateral and diffuse.

## 8. Temporal development

- **Onset:** infancy or early childhood, with insidious developmental delay. Seizure onset ranges from infancy to about 10 years *[per-patient data unverified]*.
- **Course:** mostly static neurodevelopmental impairment, with possible slow progression of ataxia or cerebellar atrophy.
  - Caregivers report *"decline in cognitive and motor skills with age"* (PMID:40261672, paraphrase).
  - This contrasts with the progressive brain atrophy and early death seen in DEE5 (PMID:29050398).
- **Remission:** seizures in the mild subgroup are often controlled or seizure-free on monotherapy *[unverified]*.
- **Natural history:** no formal natural history studies exist.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Variants are mostly de novo, with familial AD transmission reported (PMID:36331550).
  - A recessive or UPD mechanism has been reported in rare cases (PMID:39988451; 31515523).
- **Penetrance:** apparently incomplete or variable for some truncating alleles inherited from relatives (inferred from AD transmission in Morsy et al.). Expressivity is variable. Anticipation has not been reported.
- **Germline mosaicism:** not specifically documented in the retrieved sources.
- **Founder effects:** none reported.
- **Prevalence, incidence, sex ratio:** unknown. The caregiver survey had 14 males and 11 females (PMID:40261672). There is no population or geographic predilection; cases are reported worldwide.

## 10. Diagnostics

- **Genetic testing is the diagnostic standard.**
  - Exome or genome sequencing (NCIT:C101295 (Whole Exome Sequencing)), or epilepsy, NDD, ataxia or HSP panels; SPTAN1 is on Genomics England PanelApp.
  - Chromosomal microarray or CNV analysis can detect intragenic or 9q34.11 deletions (PMID:36331550).
  - RNA studies can resolve deep intronic or splice variants (PMID:30548380).
- **Supporting tests:**
  - MRI (NCIT:C16809 (Magnetic Resonance Imaging)) is often normal or shows isolated cerebellar atrophy (PMID:29050398).
  - EEG (NCIT:C38054 (Electroencephalography)).
  - Thyroid function, given the Gartner report.
  - Research-only: fibroblast immunocytochemistry for spectrin aggregates.
- **No biomarkers** or established clinical criteria exist.
- **Differential diagnosis:**
  - SPTAN1-DEE5, distinguished by severe infantile spasms, hypomyelination and progressive atrophy.
  - SPTBN1-related ID or autism (a different gene).
  - STXBP1 and other DEE genes.
  - 9q34.11 deletion syndrome (SET).
  - SCAs and HSPs.
- **Screening:** no newborn or carrier screening exists. Testing of the parents is indicated.

## 11. Outcome and prognosis

- **Survival:** no mortality data exist for the mild form. Survival appears much better than in the severe group: in Syrbe et al., four of the 13 severe patients died in early childhood (PMID:29050398).
- **Morbidity:** lifelong ID, speech impairment, behavioural disorders and possible ataxia. No validated QoL data exist.
- **Prognostic factors:** variant location relative to the heterodimer site. Imaging severity *"correlates with that of structural abnormalities as well as the mutation type and location"* (PMID:29050398).

## 12. Treatment

- **No disease-specific therapy exists.**
- **Seizures** are managed with symptomatic antiseizure medication: NCIT:C264 (Anticonvulsant Agent).
  - Reported drugs include valproate (NCIT:C29536 (Valproic Acid); CHEBI:39867 (valproic acid)). Morsy et al. report *"VAL; controlled"* in one patient (PMID:36331550).
  - Phenobarbital (NCIT:C739 (Phenobarbital); CHEBI:8069 (phenobarbital)) was linked to seizure freedom in Syrbe mild-group patients *[unverified]*.
- **Supportive care:** NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), speech-language therapy (NCIT:C159273 (Speech Language Therapy)), and behavioural or psychiatric support.
- **Experimental:** D-aspartate improved motility in sptan1-null zebrafish (PMID:39988451). This is preclinical only.
- **Not identified:** no clinical trials, gene or RNA therapies, or pharmacogenomic data.

## 13. Prevention

- **Primary prevention** is not applicable.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)):
  - Recurrence risk is low after a de novo variant, but parental testing is needed.
  - The risk is 50% for an affected or carrier parent with an AD variant.
  - Prenatal or preimplantation testing is possible once the familial variant is known.
- **Tertiary prevention:** seizure control and monitoring for ataxia, behavioural issues and thyroid function.

## 14. Other species

- **Naturally occurring disease:** none found. No OMIA search was performed.
- **Orthologs:** mouse *Sptan1* (also called *Spna2*) in NCBITaxon:10090 (Mus musculus); zebrafish *sptan1* in NCBITaxon:7955 (Danio rerio). NCBI Gene IDs were not retrieved.
- **Conservation:** spectrin function is conserved, and αII-spectrin is needed for myelination in zebrafish (cited in PMID:20493457).

## 15. Model organisms

| Model | Phenotype | Evidence |
|---|---|---|
| *Sptan1* null mouse | Homozygotes die at E12.5–16.5 with *"craniofacial, neural tube and cardiac anomalies"*; heterozygotes normal at 2 y | PMID:22159418 |
| *Sptan1* R1098Q mouse | Heterozygotes develop *"a progressive ataxia"* with calpain-mediated cleavage and neurodegeneration (homozygotes lethal) | PMID:33790315 |
| *Sptan1* R1098Q mouse | Memory impairment and stress-induced seizure episodes | PMID:36831804 |
| *Sptan1* R1098Q mouse | AIS loss or shortening, EEG abnormalities, hyperexcitability | PMID:41370269 |
| Avil-cre;Sptan1f/f mouse (conditional) | Ataxia, node loss, degeneration of large axons | PMID:29038243 |
| Rat in utero CRISPR; overexpression of EIEE5 mutants; patient iPSC neurons | AIS loss, dendrite defects, reduced inhibitory synapses, aggregation | PMID:29337302 |
| Zebrafish sptan1-null with variant rescue | Loss-of-function alleles; sodium-channel mislocalization; D-aspartate rescue of motility | PMID:39988451 |
| Patient fibroblasts | αII-spectrin aggregation (mainly with C-terminal in-frame variants) | PMID:29050398; 36331550 |

**Model limitations:**

- Heterozygous null mice do not reproduce human haploinsufficiency phenotypes (PMID:22159418).
- Most models represent the severe or ataxic end of the spectrum rather than mild ID ± epilepsy.
- No Drosophila or C. elegans variant models were found.

---

### Key references

- 36331550 — Morsy et al., Genet Med 2023
- 29050398 — Syrbe et al., Brain 2017
- 30548380 — Gartner et al., Am J Med Genet A 2018
- 39988451 — Lu et al., Clin Genet 2025
- 20493457 — Saitsu et al., Am J Hum Genet 2010
- 35150594 — Van de Vondel et al., Mov Disord 2022
- 31515523 — Leveille et al., J Hum Genet 2019
- 29337302 — Wang et al., J Clin Invest 2018
- 29038243 — Huang et al., J Neurosci 2017
- 22159418 — Stankewich et al., J Cell Sci 2011
- 33790315 — Miazek et al., Sci Rep 2021
- 36831804 — Zalas et al., Brain Sci 2023
- 41370269 — Hobbib et al., Neurobiol Dis 2025
- 40261672 — Wilson & Wong, J Child Adolesc Psychopharmacol 2025
- 42432431 — Condell et al., Clin Genet 2026

### Gaps to fill before using this as a knowledge-base entry

- I could not access OMIM, so its clinical synopsis for 620540 was not checked.
- Orphanet, MeSH, ClinVar and gnomAD were not queried directly.
- Several per-patient details from the full texts (marked *[unverified]*) need checking against the original papers.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 17 |
| On topic | 14 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 57 |
| Terms named correctly | 57 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:11273` - called "SPTAN1", "HGNC"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620540` (1 mention)

60 of 62 terms resolved to a current term; the rest could not be looked up either way.