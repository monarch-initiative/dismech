---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-15T22:17:15.613362'
end_time: '2026-12-15T22:21:30.689002'
duration_seconds: 255.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ververi-Brady Syndrome 1
  mondo_id: MONDO:0060707
  category: Mendelian
  causal_genes: QRICH1
  omim_id: OMIM:617982
  synonyms: VERBRAS1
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
  num_turns: 15
  total_cost_usd: 0.9173350550000001
  session_id: 00eb8ed7-5848-4d86-9b64-c21fc377c5ae
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 122
  retrieval_calls: 120
  assistant_text_blocks: 2
citation_count: 1
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 14
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 42
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:617982
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ververi-Brady Syndrome 1
- **MONDO ID:** MONDO:0060707 (if available)
- **Causal gene(s):** QRICH1
- **OMIM:** OMIM:617982
- **Synonyms:** VERBRAS1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ververi-Brady Syndrome 1** covering all of the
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

Gathering the abstracts of the key QRICH1 papers and looking up the ontology terms.

# Ververi-Brady Syndrome 1 (VERBRAS1; MONDO:0060707; OMIM:617982): research report

**Scope:** This report covers MONDO:0060707 (Ververi-Brady syndrome 1), the form caused by heterozygous variants in **QRICH1**, HGNC:24713 (QRICH1), "glutamine rich 1". It does not cover Ververi-Brady syndrome 2, the SEPHS1-linked form (MONDO:0980726).

**Gaps in retrieval:** Several sources would not load: Orphanet, UniProt, HGNC REST, Alliance/MGI/IMPC, the Wiley full texts and the Frontiers article. Some sections therefore rely only on abstracts and database snippets, and I mark these places below. I did not read full abstracts from PubMed itself. Quotes come from abstract text returned by Europe PMC, or from full text on PMC.

---

## 1. Disease information

**Overview.** VERBRAS1 is a rare autosomal dominant neurodevelopmental disorder. It was first described in 2018 in three unrelated children with *"de novo loss-of-function (LoF) mutations in QRICH1"*, who had speech delay and learning difficulties (Ververi et al., *Clin Genet* 2018;93:286-292, **PMID 28692176**).

Lui et al. then showed that the disorder also includes a growth-plate chondrodysplasia: *"Our findings indicate that QRICH1 mutations cause not only developmental delay but also a chondrodysplasia"* (*Clin Genet* 2019;95:160-164, **PMID 30281152**).

The largest cohort, the Undiagnosed Diseases Network study (Kumble et al., *Hum Mutat* 2022;43:266-282, **PMID 34859529**), brought the total to 38 individuals. It reported *"mild to moderate developmental delay/ID (71%)"*, nonspecific facial dysmorphism (92%) and hypotonia (39%).

**Identifiers**
- MONDO:0060707 (Ververi-Brady syndrome 1); exact synonym VERBRAS1. The parent grouping term is MONDO:0979877 (Ververi-Brady syndrome). Source: EBI OLS4.
- OMIM: 617982 (phenotypic series PS617982).
- MedGen grouping concept: UID 1647785, "QRICH1-related intellectual disability, chondrodysplasia syndrome"; UMLS C4693824; SNOMED CT 1220568003. MedGen lists QRICH1 (NCBI Gene 54870) and SEPHS1 as related genes (https://www.ncbi.nlm.nih.gov/medgen/1647785).
- Orphanet, ICD-10/ICD-11, MeSH: **not retrieved**, because the Orphanet page was blocked by a bot check. I am not aware of a disease-specific ICD-10 code; ICD-10 would fall under nonspecific codes, but this is unverified.

**Synonyms:** Ververi-Brady syndrome; VERBRAS / VERBRAS1; QRICH1-related intellectual disability-chondrodysplasia syndrome; QRICH1-associated neurodevelopmental disorder.

**Data source type:** All current knowledge comes from aggregated case reports and case series of individual patients. There is no registry or EHR-based cohort.

## 2. Etiology

- **Cause:** Germline heterozygous variants in QRICH1 (3p21; per Baruch et al. 2021, which I saw only as a search snippet).
  - Most variants are de novo, either truncating (nonsense, frameshift) or splice-site.
  - A smaller group are missense: Kumble 2022 reported 28 truncating/splice variants and 10 missense (PMID 34859529; search-result summary).
- **Genetic risk factors:**
  - The only established risk factor is carrying a pathogenic QRICH1 variant.
  - An affected parent can transmit it. Kumble 2022 described *inherited variants from mildly affected parents* for the first time. A mother-daughter pair has also been reported (Roddate et al., *Am J Case Rep* 2023, **PMID 37211757**).
  - No modifier genes or susceptibility loci are known.
- **Environmental risk factors, protective factors, gene-environment interactions:** None reported. The CTD/GWAS-type resources listed in the template are not applicable to this monogenic disorder.

## 3. Phenotypes

Frequencies come from the 38-person cohort (PMID 34859529) unless stated otherwise. Onset is congenital or infantile, and the course is a static, non-progressive neurodevelopmental one.

| Phenotype | Type | Frequency / notes | HPO |
|---|---|---|---|
| Developmental delay / intellectual disability (mostly mild to moderate) | sign / cognitive | 71% | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) |
| Speech/language delay | developmental | Core feature in the original report (PMID 28692176); frequency not retrieved | HP:0000750 (Delayed speech and language development) |
| Facial dysmorphism (nonspecific) | physical | 92% | HP:0001999 (Abnormal facial shape) |
| Hypertelorism, upslanted palpebral fissures, broad nasal tip, low-set cupped ears | physical | Reported features (MedGen summary); individual frequencies not retrieved | HP:0000316 (Hypertelorism); HP:0000582 (Upslanted palpebral fissure); HP:0000455 (Broad nasal tip); HP:0000369 (Low-set ears); HP:0000378 (Cupped ear) |
| Hypotonia | sign | 39% | HP:0001252 (Hypotonia) |
| Autism spectrum disorder | behavioural | 29% | HP:0000717 (Autism) |
| Seizures | neurologic | 24%; includes infantile epileptic spasms (Fang et al. 2026, **PMID 42375630**) | HP:0001250 (Seizure); HP:0011097 (Epileptic spasm) |
| Minor structural brain anomalies | imaging | 52% of those imaged | HP:0012443 (Abnormal brain morphology) |
| Short stature | growth | Recurrent (PMIDs 30281152, 33009816, 37211757); cohort frequency not retrieved | HP:0004322 (Short stature) |
| Growth-plate irregularity / chondrodysplasia (proximal phalanges) | radiologic | Index case of PMID 30281152 | HP:0025368 (Abnormal growth plate morphology) |
| Microcephaly | growth | Mother-daughter report (PMID 37211757) | HP:0000252 (Microcephaly) |
| Learning disability | cognitive | PMIDs 28692176, 37211757 | (covered by HP:0001249) |
| Congenital heart defects (VSD, coarctation; prenatal) | structural | 5/38 had cardiac anomalies, as cited in the prenatal case report (PMC13377317) | none looked up |
| Nephroblastoma | neoplasm | 1 case (PMID 33009816) | HP:0002667 (Nephroblastoma) |
| Severe growth retardation / severe developmental delay (more severe end of the spectrum) | growth | 1 case (Wang & Wu 2023, **PMID 37331002**) | HP:0004322 (Short stature) |

**Quality of life:** No QoL studies (EQ-5D, SF-36 or similar) have been retrieved or published. The main functional burdens are likely to be learning and language disability, ASD and epilepsy.

## 4. Genetic and molecular information

- **Gene:** QRICH1, HGNC:24713 (QRICH1); NCBI Gene 54870; previous aliases AB-DIP and FLJ20259.
  - The protein carries an N-terminal CARD-like domain and a C-terminal DUF3504 domain (You et al., *Science* 2021, **PMID 33384352**, full text), plus a glutamine-rich region (implied by the gene name; I did not retrieve UniProt).
  - Reference transcripts used in reports: NM_198880.3 and NM_017730.3.
- **Reported variants:**

| Variant | Type | Inheritance / classification | Source |
|---|---|---|---|
| c.1954C>T p.(Arg652*) | nonsense, recurrent | — | PMID 33009816 |
| c.1606C>T p.(Arg536*) | nonsense | de novo; reduced protein in vitro | PMID 30281152 |
| c.832_833del | frameshift | — | PMID 33009816 |
| c.337C>T p.(Gln113*) | nonsense (NM_017730.3) | mother-daughter transmission | PMID 37211757 |
| c.1282dup p.(Gln428Profs*27) | frameshift | de novo; pathogenic per ACMG | PMID 42375630 |
| c.1337C>G p.(Ser446*) | nonsense | prenatal; de novo; likely pathogenic (PVS1 + PM2_Supporting); absent from gnomAD v4.1 | PMID 42084150 / PMC13377317 |

  - Missense variants were 10 of the 38 cases in Kumble 2022. I could not retrieve their positions or any clustering pattern.
- **Origin:** All reported variants are germline. A QRICH1 likely-pathogenic variant also appears in a Brazilian intellectual-disability exome cohort (Carvalho et al. 2026, **PMID 43081192**).
- **Functional consequence:** Loss of function and haploinsufficiency are the presumed mechanism. Supporting evidence:
  - Truncating variants predominate.
  - p.Arg536* impaired protein expression.
  - Knocking down Qrich1 reproduced a chondrocyte defect (PMID 30281152).
  
  A dominant-negative effect of the missense variants has not been shown.
- **Modifier genes, epigenetic signature, chromosomal abnormalities:** None reported. No DNA-methylation episignature for VERBRAS1 was found.

## 5. Environmental information
No environmental, lifestyle or infectious contributors are known. This section is not applicable.

## 6. Mechanism and pathophysiology

**Causal chain:**
1. A heterozygous QRICH1 loss-of-function variant (germline, usually de novo) **leads to** about 50% QRICH1 protein. This is shown for p.Arg536* in vitro (PMID 30281152) and inferred for other truncating variants.
2. Reduced QRICH1, a nucleus-restricted transcriptional regulator, **results in** under-expression of its target gene program. In intestinal epithelium, QRICH1 binds the promoters of protein-synthesis and secretion genes, including SEC61B, TRAM1, SRP72, SRPRA and tRNA synthetases (PMID 33384352; demonstrated in mouse and human intestinal cells, not in patient tissue).
   - **Branch A, skeletal:** In growth-plate chondrocytes, Qrich1 knockdown **leads to** lower expression of hypertrophic-differentiation genes (*Col10a1, Alpl, Mmp13*) without a change in proliferation (PMID 30281152; mouse epiphyseal chondrocytes in vitro). This **results in** impaired chondrocyte hypertrophy and endochondral ossification. That in turn **leads to** irregular growth plates and short stature. The step from cells to the patient's growth plate is inferred.
   - **Branch B, nervous system:** Reduced QRICH1 in the developing brain **leads to** abnormal neurodevelopment: ID, speech delay, ASD, seizures, and minor MRI anomalies. This step is **inferred**; no neuronal mechanism has been demonstrated. A 2026 bioRxiv preprint on brain-specific functions of neurodevelopmental-disorder genes (Djokic et al., PPR1351659) mentions QRICH1, but I could not verify how.
   - **Branch C, stress signaling (context only):** Under ER stress, the PERK-eIF2α pathway translationally induces QRICH1 through uORFs. QRICH1 then drives proteostasis gene expression and promotes ER-stress-induced apoptosis: Qrich1 knockout organoids showed *reduced* caspase-3 activation (PMID 33384352). The abstract states: *"We identified QRICH1 as a key effector of the PERK-eIF2α axis of the UPR."* How this pathway contributes to the syndrome is unknown.
3. Developmental defects in the skeleton and brain **result in** the static clinical picture of short stature, chondrodysplasia, ID/DD and dysmorphism.

**Other reported QRICH1 functions, not yet linked to the syndrome:**
- QRICH1 binds CARD11 and negatively regulates TCR-to-NF-κB signaling in CD8⁺ T cells (Carter et al., *Sci Immunol* 2025, **PMID 40085689**). No immunodeficiency has been reported in patients.
- QRICH1 suppresses pediatric T-ALL by inhibiting GRP78 (**PMID 39227586**; title only).
- It has roles in ER stress in cardiac hypertrophy via ATF6 (**PMID 40355839**; title only) and in neuronal apoptosis after traumatic brain injury (**PMID 39662754**; title only).
- The 2024 T-ALL study's tumor-suppressor role could bear on the single nephroblastoma case, but this link is speculative.

**Suggested GO terms:**
- GO:0006357 (regulation of transcription by RNA polymerase II)
- GO:0036499 (PERK-mediated unfolded protein response)
- GO:0030968 (endoplasmic reticulum unfolded protein response)
- GO:0070059 (intrinsic apoptotic signaling pathway in response to endoplasmic reticulum stress)
- GO:0009306 (protein secretion)
- GO:0003415 (chondrocyte hypertrophy)
- GO:0003418 (growth plate cartilage chondrocyte differentiation)
- GO:0001958 (endochondral ossification)
- GO:0007399 (nervous system development)

**Suggested CL terms:**
- CL:0000138 (chondrocyte)
- CL:0000743 (hypertrophic chondrocyte)
- CL:0000540 (neuron); involvement is inferred
- CL:0000625 (CD8-positive, alpha-beta T cell); based on gene biology only

**Omics:** There are no patient transcriptomic, proteomic, metabolomic or single-cell studies. The scRNA-seq and CRISPR-screen data come from the intestinal ER-stress model (PMID 33384352).

## 7. Anatomical structures affected
- **Primary:**
  - Brain: UBERON:0000955 (brain).
  - Skeleton and growth plate: UBERON:0001434 (skeletal system); UBERON:0002516 (epiphyseal plate); UBERON:0001436 (phalanx of manus), where the growth-plate irregularity is in the proximal phalanges (PMID 30281152).
  - Craniofacial region: UBERON:0001456 (face); UBERON:0000033 (head).
- **Secondary or occasional:** Heart (cardiac anomalies in 5 of 38); UBERON:0002113 (kidney), with one nephroblastoma case.
- **Subcellular:** GO:0005634 (nucleus). QRICH1 is *"strictly localized to the nucleus under both ER stress and at baseline"* (PMID 33384352, full text).
- **Lateralization:** Not applicable; the features are bilateral or systemic.

## 8. Temporal development
- **Onset:** Congenital to infantile (HP:0003577 (Congenital onset); HP:0003593 (Infantile onset)).
  - Prenatal findings can occur. A 24-week fetus had VSD, coarctation and a persistent left SVC (PMID 42084150). Another prenatal case presented with increased nuchal translucency (Agarwal et al. 2026, **PMID 42844712**).
  - Retrospectively, 6 of 38 patients had prenatal findings (cited in PMC13377317).
- **Course:** Chronic, lifelong and apparently non-progressive. No natural-history study exists, and there is no staging.
- **Critical period:** Early childhood is the window for developmental intervention and for seizure control (infantile spasms; PMID 42375630). This is clinical inference.

## 9. Inheritance and population
- **Inheritance:** Autosomal dominant (HP:0000006 (Autosomal dominant inheritance)). Most cases are de novo; parent-to-child transmission is documented (PMIDs 34859529, 37211757).
- **Penetrance and expressivity:** Expressivity is variable. In the mother-daughter report, the mother was largely asymptomatic (PMID 37211757). Penetrance appears high, but the reduced-penetrance question has not been formally studied.
- **Prevalence:** Unknown. Reported cases number in the low tens: 38 in 2022, plus later single case reports.
- **Not reported:** anticipation, germline mosaicism and founder effects. Consanguinity is irrelevant to a dominant disorder. Sex ratio has not been documented.

## 10. Diagnostics
- **Genetic testing:** Diagnosis rests on exome sequencing, ideally trio exome (NCIT:C101295 (Whole Exome Sequencing)). Nearly all cases were found by WES or trio-WES (PMIDs 30281152, 42375630, 42084150).
  - Chromosomal microarray is normal, as in the prenatal case.
  - QRICH1 is on intellectual-disability panels. GTR lists clinical sequencing and deletion/duplication tests (MedGen 1647785).
  - Karyotype, FISH, mtDNA and repeat-expansion testing are not useful.
- **Imaging:**
  - Skeletal survey or hand radiographs can show phalangeal growth-plate irregularity (PMID 30281152).
  - Brain MRI shows minor anomalies in about half of those imaged.
  - Echocardiography is indicated given the cardiac anomalies.
- **EEG:** Indicated when seizures or spasms occur.
- **Biomarkers and clinical criteria:** No laboratory biomarker exists, and there are no formal diagnostic criteria.
- **Differential diagnosis:** Other syndromic ID with short stature (mild skeletal dysplasias and other monogenic NDDs). A distinguishing gestalt has not been established, since the facial features are "nonspecific".
- **Screening:** No newborn screening. Prenatal exome is feasible (PMIDs 42084150, 42844712).

## 11. Outcome and prognosis
- **Survival and life expectancy:** No data are available, and no excess mortality has been reported.
- **Morbidity:** Lifelong mild-to-moderate ID, language impairment, ASD in some patients, epilepsy in about a quarter, and short stature.
- **Prognostic factors and biomarkers:** No genotype-phenotype correlation was established in the sources retrieved.
- **Tumor risk:** One nephroblastoma led Föhrenbach et al. to write that *"careful surveillance"* is *"a key priority"* (PMID 33009816). The risk has not been quantified.

## 12. Treatment
There is no disease-modifying therapy, and there are no clinical trials. I found no NCT records; a ClinicalTrials.gov search was not completed. Management is supportive:
- **Developmental and rehabilitation services:** NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); speech therapy (no exact NCIT term found).
- **Antiseizure treatment:** NCIT:C264 (Anticonvulsant Agent). For infantile epileptic spasms, ACTH plus vigabatrin controlled seizures in one case (PMID 42375630).
- **Growth hormone:** NCIT:C2288 (Somatropin) has not been reported for VERBRAS1, and its efficacy is unknown.
- **Pharmacogenomics, gene, RNA or cell therapy:** None.

## 13. Prevention
- **Primary prevention:** Not applicable, since most cases are de novo.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
  - A de novo case carries a low recurrence risk; germline mosaicism is a theoretical possibility.
  - An affected or carrier parent has a 50% risk per pregnancy.
  - Parents should be tested, because mildly affected carriers exist (PMIDs 34859529, 37211757).
  - Prenatal and preimplantation testing are possible once the familial variant is known.
- **Tertiary prevention:** Developmental surveillance, EEG when seizures are suspected, cardiac evaluation, growth monitoring, and possibly renal surveillance (expert opinion from PMID 33009816; not standardized).

## 14. Other species and natural disease
- No naturally occurring animal disease is known. OMIA was not checked successfully.
- Orthologs exist in vertebrates, for example NCBITaxon:10090 (Mus musculus) *Qrich1*. I did not retrieve the MGI or NCBI Gene IDs, nor any zebrafish (NCBITaxon:7955 (Danio rerio)) ortholog details.
- There is no zoonotic relevance.

## 15. Model organisms
Three types of model exist, none of which reproduces the syndrome:
- **Cellular, skeletal:** Qrich1 knockdown in mouse epiphyseal chondrocytes reduced *Col10a1/Alpl/Mmp13* (PMID 30281152). This recapitulates the chondrodysplasia mechanism in vitro.
- **Cellular, ER stress:** Qrich1-knockout mouse intestinal organoids and monolayers, human HT-29 cells and human intestinal organoids (PMID 33384352). These study UPR and proteostasis rather than neurodevelopment.
- **Immune:** T-cell models of the QRICH1-CARD11 checkpoint (PMID 40085689).
- **Gaps:** I could not confirm a whole-animal heterozygous model of the neurodevelopmental phenotype. The You et al. full text cites renal and cardiac phenotypes in knockout mice from a prior study, which I did not retrieve. IMPC and MGI data could not be accessed.

**Main limitation:** No validated in vivo or iPSC-neuronal model exists for the cognitive, behavioural and seizure phenotypes.

---

### Key references
- PMID 28692176: Ververi A et al. Phenotypic spectrum associated with de novo mutations in QRICH1 gene. *Clin Genet* 2018.
- PMID 30281152: Lui JC et al. QRICH1 mutations cause a chondrodysplasia with developmental delay. *Clin Genet* 2019.
- PMID 33009816: Föhrenbach M et al. QRICH1 variants in Ververi-Brady syndrome—delineation of the genotypic and phenotypic spectrum. *Clin Genet* 2021.
- PMID 33738978: Baruch et al. *Am J Med Genet A* 2021 (doi 10.1002/ajmg.a.62184). The PMID was found only secondhand and is unverified.
- PMID 34859529: Kumble S et al. The clinical and molecular spectrum of QRICH1 associated neurodevelopmental disorder. *Hum Mutat* 2022.
- PMID 37211757: Roddate M et al. *Am J Case Rep* 2023.
- PMID 37331002: Wang D, Wu J. *Mol Genet Genomic Med* 2023.
- PMID 42375630: Fang H et al. *Front Neurosci* 2026.
- PMID 42084150: Luo et al. *Prenat Diagn* 2026.
- PMID 42844712: Agarwal I et al. *J Clin Ultrasound* 2026.
- PMID 43081192: Carvalho LML et al. *Front Genet* 2026.
- PMID 33384352: You K et al. QRICH1 dictates the outcome of ER stress through transcriptional control of proteostasis. *Science* 2021.
- PMID 40085689: Carter NM et al. *Sci Immunol* 2025.
- PMID 39227586: Zhao J et al. *Cell Death Dis* 2024.
- PMID 40355839: Zhang L et al. *Mol Med* 2025.
- PMID 39662754: Wang S et al. *Biochim Biophys Acta Mol Basis Dis* 2025.
- Databases: MedGen 1647785 (https://www.ncbi.nlm.nih.gov/medgen/1647785); EBI OLS4 (MONDO, HP, GO, CL, UBERON, NCIT, HGNC lookups).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 14 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 43 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCIT:C2288` (1 mention) - the report calls it "Somatropin"; NCIT calls it **Somatotropin**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617982` (1 mention)

53 of 55 terms resolved to a current term; the rest could not be looked up either way.