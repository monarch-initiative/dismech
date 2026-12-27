---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:53:34.349798'
end_time: '2026-12-16T17:59:36.589471'
duration_seconds: 362.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 94 With Autoinflammation And Dysmorphic Facies
  mondo_id: MONDO:0030681
  category: Genetic
  causal_genes: IL6ST
  omim_id: OMIM:619750
  synonyms: IMD94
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
  web_search_requests: 2
  num_turns: 9
  total_cost_usd: 0.6969167050000001
  session_id: 951d1966-710e-4268-a7c4-47f08995989d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 86
  retrieval_calls: 84
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 7
  relevance_assessed: 6
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 59
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 58
  not_configured: 1
  not_configured_terms:
  - OMIM:619750
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 94 With Autoinflammation And Dysmorphic Facies
- **MONDO ID:** MONDO:0030681 (if available)
- **Causal gene(s):** IL6ST
- **OMIM:** OMIM:619750
- **Synonyms:** IMD94
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 94 With Autoinflammation And Dysmorphic Facies** covering all of the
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

I'm gathering the main primary paper (Materna-Kiryluk 2021) and a few ontology identifiers. After that I'll write the report.

# Immunodeficiency 94 With Autoinflammation and Dysmorphic Facies (IMD94; OMIM:619750; MONDO:0030681): Research Report

**How this report was scoped:** I researched the disease defined by MONDO:0030681 and OMIM:619750, which is caused by **IL6ST**. IL6ST is HGNC:6021 (gene OMIM 600694, Entrez 3572, chromosome 5q11.2) and encodes the GP130 cytokine receptor. Other IL6ST disorders were excluded: hyper-IgE syndrome 4A/4B and Stüve-Wiedemann syndrome 2. The literature on IMD94 is a single published patient, so most template sections have little or no disease-specific data. I say so in each section rather than fill gaps from related disorders.

**Limits on sourcing:** I could not reach OMIM directly (HTTP 403) or the PubMed page for PMID 33517393 (blocked by a browser check). I therefore used the NCBI MedGen copy of the OMIM summary and the Europe PMC record of the primary paper. Its abstract is paraphrased, not quoted verbatim. I did not retrieve Orphanet, ICD-10/11 or MeSH identifiers, so none are given.

---

## 1. Disease Information

**Overview.** IMD94 is described as a systemic immunologic disorder that begins in early infancy. Its main features are:
- lymphadenopathy
- autoinflammation
- immunodeficiency with hypogammaglobulinemia
- dysmorphic facial features

Intellectual development is normal and serum IgE is **not** elevated. The disorder is attributed to **constitutive activation of IL-6 signaling** (OMIM summary, "summary by Materna-Kiryluk et al., 2021"; reproduced in [NCBI MedGen C5676918](https://ncbi.nlm.nih.gov/medgen/C5676918)).

**Identifiers.**
- OMIM: 619750
- MONDO: MONDO:0030681
- MedGen: C5676918 ([MedGen](https://ncbi.nlm.nih.gov/medgen/C5676918))
- Mouse Genome Informatics (MGI) has a disease page for OMIM:619750 ([MGI](https://www.informatics.jax.org/disease/OMIM:619750))
- Orphanet, ICD-10/11 and MeSH: not retrieved

**Synonyms.**
- IMD94
- The original paper's description: "neonatal onset immunodeficiency with autoinflammation and dysmorphy" (Materna-Kiryluk et al., *Hum Mol Genet* 2021;30(3-4):226-233; PMID 33517393; doi:10.1093/hmg/ddab035)

**Source of the information.** Everything comes from **one patient** in one case report. The OMIM and MedGen phenotype annotations are aggregated disease-level records built from that single case, not from health-record cohorts. Gene-panel curators reflect how thin this is: Genomics England PanelApp lists the association with a "?" (provisional) prefix ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/IL6ST/)).

## 2. Etiology

**Cause.** A **de novo, mosaic, in-frame deletion in IL6ST**: p.Tyr186_Tyr190del. The variant makes the GP130 receptor active without its normal cytokine ligand (PMID 33517393).

**Genetic risk factors.**
- The only known risk factor is the causal post-zygotic (mosaic) IL6ST variant.
- No susceptibility loci or modifier genes have been reported.
- A 2023 atlas of IL6ST variants states that "Constitutively active GP130 germ line variants have not been reported" (Chen YH et al., *J Clin Immunol* 2023;44(1):30; PMID 38133879; [PMC10746620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10746620/)).

**Environmental risk factors, protective factors and gene-environment interactions.** None are reported. This is a Mendelian (mosaic) disorder.

## 3. Phenotypes

All features below come from the single proband (Materna-Kiryluk 2021) as annotated in OMIM/HPO via [MedGen](https://ncbi.nlm.nih.gov/medgen/C5676918). **Frequency is 1/1 for every feature.** Onset is neonatal or early infancy, and inflammation is described as chronic and systemic. Per-feature severity, course and quality-of-life data were not available.

| Domain | Phenotype | HPO term |
|---|---|---|
| Immune | Lymphadenopathy | HP:0002716 (Lymphadenopathy) |
| Immune | Hypogammaglobulinemia | HP:0004313 (Decreased circulating immunoglobulin concentration) |
| Immune / infection | Recurrent pneumonia | HP:0006532 (Recurrent pneumonia) |
| Inflammation (lab) | Raised CRP | HP:0011227 (Elevated circulating C-reactive protein concentration) |
| Inflammation (lab) | Raised serum amyloid A | Candidate HP:0033332 (Elevated circulating serum amyloid A concentration); found only as a non-exact search match |
| Inflammation | Autoinflammation | Candidate HP:0033428 (Systemic autoinflammation); found only as a non-exact search match |
| Abdomen | Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) |
| Growth | Short stature | HP:0004322 (Short stature) |
| Head | Macrocephaly | HP:0000256 (Macrocephaly) |
| Face | Prominent forehead | HP:0011220 (Prominent forehead) |
| Face | Hypertelorism | HP:0000316 (Hypertelorism) |
| Face | Downslanted palpebral fissures | HP:0000494 (Downslanted palpebral fissures) |
| Face | Depressed nasal bridge | HP:0005280 (Depressed nasal bridge) |
| Face | Anteverted nares | HP:0000463 (Anteverted nares) |
| Face | Deep philtrum | HP:0002002 (Deep philtrum) |
| Ears | Low-set ears | HP:0000369 (Low-set ears) |
| Ears | Posteriorly rotated ears | HP:0000358 (Posteriorly rotated ears) |
| Mouth | Byzantine arch palate | No HPO term found |
| Mouth | Angle class III malocclusion | Possibly related: HP:0000303 (Mandibular prognathia); this mapping is my inference |
| Neck | Short neck | HP:0000470 (Short neck) |
| Respiratory | Asthma | HP:0002099 (Asthma) |
| Cardiac | Mitral valve regurgitation | HP:0001653 (Mitral regurgitation) |
| Skeletal | Scoliosis | HP:0002650 (Scoliosis) |
| Skeletal | Pectus carinatum | HP:0000768 (Pectus carinatum) |
| Skeletal | Cubitus valgus | HP:0002967 (Cubitus valgus) |
| Skeletal | Avascular necrosis | HP:0010885 (Avascular necrosis) |
| Skin | Hypertrichosis | HP:0000998 (Hypertrichosis) |
| Endocrine | Hypothyroidism | HP:0000821 (Hypothyroidism) |
| Blood | Microcytic anemia | HP:0001935 (Microcytic anemia) |
| Neoplasm | Fibroma | HP:0010614 (Fibroma) |

Two features are notably absent. Intellectual development is normal, and IgE is **not** elevated ([MedGen](https://ncbi.nlm.nih.gov/medgen/C5676918)). The normal IgE separates IMD94 from the loss-of-function IL6ST hyper-IgE syndromes.

Some features may be secondary to treatment rather than the disease itself, for example avascular necrosis after corticosteroids. This is my speculation; it is not stated in the sources I retrieved.

## 4. Genetic and Molecular Information

**Causal gene.** IL6ST, HGNC:6021 (gene OMIM 600694, 5q11.2). It encodes GP130, the shared signal-transducing receptor chain for the IL-6 cytokine family.

**Pathogenic variant.**
- **Protein:** p.Tyr186_Tyr190del (PMID 33517393).
- **cDNA:** the Chen 2023 atlas lists the same patient's variant as c.557_571del, written as p.S187_Y190del. A 15-bp deletion removes 5 amino acids, which fits Tyr186_Tyr190del. The two protein descriptions differ, and this should be reconciled against the original paper.
- **Type:** in-frame deletion in the extracellular region of GP130.
- **Origin:** de novo and **somatic mosaic**, present in about 15–40% of cells depending on tissue (PMID 33517393; PMID 38133879). The atlas states that "the mosaic variant likely arose early in embryonic development."
- **ACMG classification:** "likely pathogenic" (PMID 38133879).
- **Effect:** gain of function, with ligand-independent (constitutive) activation of GP130 and STAT3.
- **Population frequency:** gnomAD and ClinVar were not queried, so no frequency is given. A de novo mosaic variant is expected to be absent from population databases.

**Related somatic variants.** The same deletion is the most common somatic IL6ST variant in **inflammatory hepatocellular adenoma**. In a meta-analysis of 926 liver samples, p.S187_Y190del occurred at "4.86% (45/926)", and "around 60% of [inflammatory hepatocellular adenomas] have in-frame somatic deletions of IL6ST". The atlas also states that "p.Y186_Y190del and p.A418_F421del variants contributed to GP130 activation" by homo- or heterodimerizing "in the absence of IL-6 or OSM" (PMID 38133879).

**Allelic disorders of IL6ST, for comparison** (PMID 38133879; Béziat et al., *J Exp Med* 2020; PMID 32207811). The atlas grades six variant classes:
1. Biallelic complete loss of function: extended Stüve-Wiedemann syndrome.
2. Biallelic partial loss of function: autosomal recessive hyper-IgE syndrome.
3. Monoallelic dominant-negative truncation: autosomal dominant hyper-IgE syndrome; 12 patients reported.
4. Biallelic loss of function that selectively affects IL-11 signaling: craniosynostosis.
5. Somatic gain of function in liver cells: inflammatory hepatocellular adenoma.
6. **Mosaic constitutively active gain of function: the immune dysregulation syndrome that corresponds to IMD94.**

**Modifier genes, epigenetic changes and chromosomal abnormalities.** None reported.

## 5. Environmental Information

- No environmental, lifestyle or occupational factors are known.
- No infectious agent causes the disease. Recurrent pneumonia is a consequence of the immunodeficiency.

## 6. Mechanism and Pathophysiology

**Causal chain:**
1. A post-zygotic, early-embryonic in-frame deletion in IL6ST (p.Tyr186_Tyr190del) **leads to** mosaicism, with about 15–40% of cells in several tissues carrying the variant (demonstrated; PMID 33517393).
2. The deletion in the extracellular region of GP130 **results in** dimerization of the receptor without its ligand (demonstrated for this deletion in liver-tumour studies, as summarized in PMID 38133879).
3. Ligand-free dimerization **leads to** constant activation of JAK kinases and **phosphorylation of STAT3 at Tyr705** without IL-6. This was shown in the patient's EBV-transformed B-cell line, in which about 95% of cells carried the variant (PMID 33517393).
4. Constant STAT3 signalling **results in** an IL-6-like inflammatory programme, including acute-phase proteins (raised CRP and serum amyloid A in the patient). This link is **inferred**. It is supported by mice whose liver cells express a constitutively active gp130 and show raised acute-phase proteins and, with age, serum amyloid A amyloidosis (PMID 38133879).
5. The chain then branches:
   - **5a. Lymphoid cells:** inflammatory and proliferative signalling **leads to** lymphadenopathy and hepatosplenomegaly. **Inferred.** In mice, B-cell-specific constitutively active gp130 "induced mature lymphoma and plasmacytoma", although "no signs of B-cell malignancies were reported for this patient" (PMID 38133879).
   - **5b. B-cell and antibody production:** immune dysregulation **results in** hypogammaglobulinemia and recurrent pneumonia. **The mechanism has not been established.**
   - **5c. T cells:** in mice, constitutive gp130 signalling in T cells caused severe lung autoinflammation linked to more Th17 cells (PMID 38133879). **Inferred** as a possible contributor to asthma and lung disease in the patient.
   - **5d. Non-blood tissues (mesenchymal and skeletal):** mosaic gain of function **is presumed to** disturb skeletal and craniofacial development (dysmorphic facies, scoliosis, pectus carinatum, short stature). **Inferred; not demonstrated.**
6. The JAK inhibitors ruxolitinib and tofacitinib **block** the constitutive STAT3 phosphorylation in patient cells in the laboratory (demonstrated; PMID 33517393, 38133879). This points to the JAK/STAT pathway as the treatable step.

**Pathway and process terms (GO):**
- GO:0070102 (interleukin-6-mediated signaling pathway)
- GO:0007259 (cell surface receptor signaling pathway via JAK-STAT)
- GO:0042531 (positive regulation of tyrosine phosphorylation of STAT protein)
- GO:0006953 (acute-phase response)
- GO:0006954 (inflammatory response)

**Cell types (CL):**
- CL:0000236 (B cell)
- CL:0000084 (T cell)
- CL:0000899 (T-helper 17 cell)
- CL:0000576 (monocyte)
- CL:0000182 (hepatocyte)
- CL:0000786 (plasma cell)

**Protein dysfunction.** A gain-of-function receptor that is active without its ligand. It is the opposite of the dominant-negative truncations behind autosomal dominant hyper-IgE syndrome, which keep the transmembrane domain but lose the STAT3-docking tyrosines (PMID 32207811).

**Molecular profiling.** No transcriptomic, proteomic, metabolomic, single-cell or screening data exist for IMD94.

## 7. Anatomical Structures Affected

- **Primary sites:**
  - lymph nodes: UBERON:0000029 (lymph node)
  - blood and immune system: UBERON:0000178 (blood)
  - face: UBERON:0001456 (face)
- **Secondary sites:**
  - liver: UBERON:0002107 (liver)
  - spleen: UBERON:0002106 (spleen)
  - lungs (pneumonia, asthma)
  - heart (mitral regurgitation)
  - thyroid (hypothyroidism)
  - skeleton (spine, chest wall, elbow)
  - skin (hypertrichosis)
- **Subcellular:** GP130 sits at the plasma membrane, GO:0005886 (plasma membrane), as part of the GO:0005896 (interleukin-6 receptor complex).
- **Distribution:** mosaic, so involvement can vary by tissue. Most features are systemic or bilateral; no lateralization is described.

## 8. Temporal Development

- **Onset:** neonatal or early infancy ("neonatal onset"; PMID 33517393).
- **Course:** chronic and lifelong, with persistent systemic inflammation.
- **Natural history:** no data on stages, remission or critical periods. There is only one pediatric case.

## 9. Inheritance and Population

- **Inheritance:**
  - The only known case is de novo and somatic mosaic, HP:0001442 (Typified by somatic mosaicism).
  - The Disease Ontology describes the disease as caused by "heterozygous gain-of-function" variants (summarized in the [OMIM/MedGen search results](https://ncbi.nlm.nih.gov/medgen/C5676918)). However, germline transmission has never been observed (PMID 38133879).
  - HP:0000006 (Autosomal dominant inheritance) would apply only formally, and should not be assumed.
- **Prevalence:** one reported patient, a child from Poland, according to the authors' institutions in PMID 33517393. Prevalence and incidence are unknown.
- **Not applicable or unknown:** penetrance, expressivity, anticipation, founder effects, consanguinity, carrier frequency and sex ratio.

## 10. Diagnostics

**Laboratory findings that should raise suspicion:**
- raised CRP and serum amyloid A
- low immunoglobulins
- **normal** IgE

**Genetic testing:**
- Exome sequencing found the variant (PMID 33517393).
- Because the variant is mosaic at 15–40%, use **deep sequencing**, test several tissues, and set a low threshold for calling variants present in a minority of reads. Standard Sanger sequencing or low-coverage panels may miss it; this is a practical inference.
- IL6ST appears on primary immunodeficiency and Mendeliome gene panels. PanelApp Australia rates the gene green ([PanelApp Australia](https://panelapp-aus.org/panels/137/gene/IL6ST/)).

**Functional test.** Constant STAT3 Tyr705 phosphorylation without IL-6 stimulation, measured in patient cells (PMID 33517393).

**Differential diagnosis:**
- IL6ST hyper-IgE syndromes: very high IgE, staphylococcal abscesses, pneumatoceles; caused by loss of function (PMID 32207811).
- Stüve-Wiedemann syndrome 2.
- STAT3 gain-of-function disease and other monogenic autoinflammatory or immune dysregulation disorders. These are listed on clinical reasoning; I retrieved no comparative source.

**Screening.** No newborn or population screening exists.

## 11. Outcome and Prognosis

- Survival, mortality and quality-of-life data are not available.
- The patient's long-term outcome after the 2021 report was not available in the sources I retrieved.
- Possible complications by analogy:
  - Mouse models suggest a theoretical risk of B-cell lymphoma or plasmacytoma, and of serum amyloid A amyloidosis.
  - No B-cell malignancy was reported in the patient (PMID 38133879).

## 12. Treatment

No treatment has been proven for IMD94.

**Targeted therapy (proposed).** The JAK inhibitors below blocked STAT3 activation in patient cells. The authors suggested they might benefit the patient, but clinical outcome data were not available (PMID 33517393). The atlas adds that "Gain-of-function variants can potentially be treated using a variety of JAK1 or JAK1/2 inhibitors" (PMID 38133879).
- Ruxolitinib: NCIT:C77888 (Ruxolitinib), CHEBI:66919 (ruxolitinib)
- Tofacitinib: NCIT:C95800 (Tofacitinib), CHEBI:71200 (tofacitinib)
- Drug class: NCIT:C172200 (JAK Inhibitor)

**IL-6 receptor blockade.** Tocilizumab, NCIT:C84217 (Tocilizumab), is not expected to work. Signalling here does not need IL-6, so blocking the IL-6 receptor cannot switch it off. This is a mechanistic inference; no report was found.

**Supportive care.**
- Immunoglobulin replacement for hypogammaglobulinemia: NCIT:C121331 (Intravenous Immunoglobulin Therapy). This is standard practice; I did not confirm that it was used in this patient.
- Infection prophylaxis and asthma treatment.

**Other therapies.**
- Hematopoietic cell transplantation, NCIT:C15431 (Hematopoietic Cell Transplantation), has not been reported. It would not correct the variant in non-blood tissues.
- No gene, RNA or cell therapy exists, and no clinical trials were found.

## 13. Prevention

- **Primary prevention:** not applicable. The variant arises as a sporadic post-zygotic event.
- **Recurrence risk for parents:** very low, given the de novo mosaic origin (a counselling inference).
- **Risk to the patient's offspring:** possible if the variant is present in germ cells.
- **Tertiary prevention:**
  - infection prophylaxis
  - immunoglobulin replacement
  - vaccination, with live vaccines considered cautiously while on immunosuppression
  - monitoring for amyloidosis and lymphoproliferation (inferred from mouse data)

## 14. Other Species and Natural Disease

- No naturally occurring animal disease or OMIA entry was found.
- GP130 is conserved across mammals, with a mouse ortholog Il6st in NCBITaxon:10090 (Mus musculus). Its mouse gene ID was not retrieved.
- Zoonotic transmission: not applicable.

## 15. Model Organisms

There is no model carrying the human variant. Related mouse models of constitutive gp130 signalling, all summarized in PMID 38133879:
- **B cells with constitutively active gp130 (L-gp130):** mature lymphoma and plasmacytoma. This models the lymphoproliferative risk.
- **T cells with constitutive gp130 signalling:** severe lung autoinflammation with more Th17 cells.
- **Liver cells with constitutively active gp130 (transgenic):** raised acute-phase proteins and, with age, serum amyloid A amyloidosis.

**Limitation of these models:** none reproduces mosaicism, the dysmorphic face or hypogammaglobulinemia.

**Cellular model:** the patient's EBV-immortalized B-cell line, in which about 95% of cells carry the variant (PMID 33517393).

---

## Key Evidence

- **PMID 33517393:** Materna-Kiryluk A, Pollak A, … Ploski R. "Mosaic IL6ST variant inducing constitutive GP130 cytokine receptor signaling as a cause of neonatal onset immunodeficiency with autoinflammation and dysmorphy." *Hum Mol Genet* 2021;30:226–233. Human clinical and in vitro evidence. This is the defining paper; its abstract was paraphrased, not quoted.
- **PMID 38133879:** Chen YH, van Zon S, Adams A, Schmidt-Arras D, Laurence ADJ, Uhlig HH. "The Human GP130 Cytokine Receptor and Its Expression—an Atlas and Functional Taxonomy of Genetic Variants." *J Clin Immunol* 2023;44:30. A review covering human, mouse and in vitro evidence. Quote: "we grade six classes of IL6ST variants."
- **PMID 32207811:** Béziat V et al. "Dominant-negative mutations in human IL6ST underlie hyper-IgE syndrome." *J Exp Med* 2020;217:e20191804. Human evidence for the contrasting loss-of-function disorder.

**Sources:** [MedGen C5676918](https://ncbi.nlm.nih.gov/medgen/C5676918) · [MGI OMIM:619750](https://www.informatics.jax.org/disease/OMIM:619750) · [PubMed 33517393](https://www.pubmed.gov/33517393/) · [PMC10746620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10746620/) · [PMC7971136](https://pmc.ncbi.nlm.nih.gov/articles/PMC7971136/) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/IL6ST/) · [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/IL6ST/) · [HGNC IL6ST](https://rest.genenames.org/fetch/symbol/IL6ST) · Ontology identifiers from EBI OLS4.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 6 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 58 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:6021` - called "gene OMIM 600694, Entrez 3572, chromosome 5q11.2", "gene OMIM 600694, 5q11.2"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619750` (7 mentions)

59 of 61 terms resolved to a current term; the rest could not be looked up either way.