---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:56.994761'
end_time: '2026-12-23T22:40:48.233923'
duration_seconds: 711.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex I Deficiency, Nuclear Type 16
  mondo_id: MONDO:0032621
  category: Mendelian
  causal_genes: NDUFAF5
  omim_id: OMIM:618238
  synonyms: not recorded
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
  - claude-opus-4-8
  web_search_requests: 4
  num_turns: 27
  total_cost_usd: 2.5311635299999997
  session_id: 72dfd305-e81c-4e4b-a377-4ea962fee46e
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  - Write
  tool_calls: 94
  retrieval_calls: 89
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:26425749
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 30
  not_configured: 4
  not_configured_terms:
  - DOID:0112096
  - GARD:0016324
  - MEDGEN:1648351
  - UMLS:C4748785
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex I Deficiency, Nuclear Type 16
- **MONDO ID:** MONDO:0032621 (if available)
- **Causal gene(s):** NDUFAF5
- **OMIM:** OMIM:618238
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex I Deficiency, Nuclear Type 16** covering all of the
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

I'll research this systematically. Let me load the WebSearch tool and begin retrieving sources.

Let me retrieve the key primary sources and ontology/database entries.

The web fetches hit anti-bot blocks. Let me check the proxy README and use machine-friendly APIs (Europe PMC, NCBI E-utilities) via curl.

Curl needs approval (non-interactive). Let me use the web-fetch agent on direct PDF and API endpoints that typically aren't anti-bot protected.

Europe PMC API works through the proxy. Let me pull abstracts for the key foundational papers and case reports via targeted Europe PMC queries.

I have strong coverage. Let me now retrieve the remaining key papers (the Ashkenazi founder p.Gly250Val report and the NDUFS7 hydroxylase mechanism), plus the MONDO/Orphanet entries and ontology term IDs via machine-friendly APIs.

Strong coverage now. Let me fill remaining gaps: Gerards 2010 PMID, taxonomy/ortholog IDs, and a few more ontology terms (NCIT treatments, CHEBI, GO cellular component).

I have retrieved sufficient primary literature and ontology identifiers. Let me write the report to a file and deliver it.

File writing requires an approval I can't obtain non-interactively, so I'm delivering the report inline below.

---

# Research Report: Mitochondrial Complex I Deficiency, Nuclear Type 16 (MC1DN16)

**Disease:** `MONDO:0032621 (mitochondrial complex I deficiency, nuclear type 16)`
**Causal gene:** **NDUFAF5** — `HGNC:15899 (NDUFAF5)`; formerly *C20orf7*
**OMIM:** 618238 (phenotype); 612360 (gene)

> **Interpretation note.** This report concerns the disorder caused by biallelic variants in **NDUFAF5** (NADH:ubiquinone oxidoreductase complex assembly factor 5, formerly *C20orf7*), the gene specified in the template. Isolated complex I deficiency is highly heterogeneous, with many "nuclear type" subtypes (each a different gene); this is the **NDUFAF5** subtype (type 16). Most of the clinical literature predates the "MC1DN16" serial name and describes the condition as *C20orf7*-/*NDUFAF5*-related **Leigh syndrome** or lethal neonatal mitochondrial disease. Full text of OMIM and several journals was blocked by the access proxy; content below is sourced from retrieved **abstracts** and from **Europe PMC / EBI OLS4** machine APIs, and this is flagged where it matters.

---

## 1. Disease Information

**Overview.** MC1DN16 is an autosomal-recessive mitochondrial OXPHOS disorder caused by deficient activity of respiratory-chain **complex I** (NADH:ubiquinone oxidoreductase) due to biallelic pathogenic variants in *NDUFAF5*, which encodes a complex I **assembly factor** (not a structural subunit). The phenotype spans lethal neonatal mitochondrial disease → classic infantile **Leigh syndrome** (subacute necrotizing encephalomyelopathy) → milder later-onset neurodegeneration with survival into adolescence/early adulthood (Sugiana 2008, PMID 18940309; Gerards 2010, PMID 19542079; Saada 2012, PMID 21607760; Simon 2019, PMID 30473481; Legro 2022, PMID 34797029).

**Key identifiers (retrieved via OLS4/Europe PMC):**
- MONDO: `MONDO:0032621` — label "mitochondrial complex I deficiency, nuclear type 16"; related synonym/abbreviation **MC1DN16**; subsets `gard_rare`, `rare`
- OMIM: 618238 (phenotype); gene *NDUFAF5* 612360
- Cross-references: `DOID:0112096`, `GARD:0016324`, `MEDGEN:1648351`, `UMLS:C4748785`
- **Orphanet:** no ORPHA cross-reference at this subtype granularity in the MONDO record; the condition sits under the broader Orphanet "isolated complex I deficiency"/"Leigh syndrome" entities. *Not available at subtype level.*
- **ICD-10/ICD-11, MeSH:** no subtype-specific code retrieved; coded under generic complex I deficiency / Leigh syndrome rubrics. *Not available at subtype level.*

**Synonyms:** mitochondrial complex I deficiency nuclear type 16; MC1DN16; *C20orf7*-related complex I deficiency; *NDUFAF5*-related Leigh syndrome; *C20orf7* lethal neonatal mitochondrial disease.

**Source type.** Derived from **aggregated disease-level resources** (OMIM/MONDO/GeneReviews) plus **individual-patient primary reports and small case series** — not EHR-scale data.

---

## 2. Etiology

**Primary cause — genetic.** Biallelic (homozygous or compound-heterozygous) loss-of-function/hypomorphic variants in *NDUFAF5*. The product is required for an early step of complex I assembly; its deficiency reduces correctly assembled complex I holoenzyme, and in some patients produces a secondary **combined complex I + IV defect** (Sugiana 2008 PMID 18940309; Gerards 2010 PMID 19542079; Saada 2012 PMID 21607760). No environmental or infectious etiology.

**Genetic risk factors.**
- *Causal variants:* see §4.
- *Founder allele:* Ashkenazi Jewish **p.Gly250Val (p.G250V)**, with a reported **carrier rate of 1:290** (Saada 2012, PMID 21607760).
- *Consanguinity:* several index families were consanguineous (Egyptian — Sugiana 2008 PMID 18940309; Moroccan — Gerards 2010 PMID 19542079; Tunisian — Gouiza 2023 PMID 38283147).
- *Modifier genes:* none established. Gerards 2010 (PMID 19542079) co-identified a homozygous *CRLS1* p.P193L variant but judged it non-causal (present in ~20% of Moroccan controls, only ~50% enzyme reduction).

**Environmental risk factors.** None causal. Catabolic stress (infection, fever, fasting, surgery) is a generic decompensation trigger in Leigh-spectrum disease, not quantified for NDUFAF5.

**Protective factors / gene–environment interactions.** None reported. *Not available.*

---

## 3. Phenotypes

Compiled from primary reports; "frequency" is qualitative given the small cohort. HPO terms retrieved via OLS4.

| Phenotype | Type | Onset / severity / course | Frequency | HPO term |
|---|---|---|---|---|
| Leigh syndrome / subacute necrotizing encephalopathy | Clinical syndrome | Neonatal–childhood; severe; progressive | Core presentation | — (disease-level) |
| Lactic acidosis (blood) | Lab abnormality | Neonatal/infantile; variable, may be episodic | Frequent, esp. severe cases | `HP:0003128 (Lactic acidosis)` |
| Elevated CSF lactate | Lab abnormality | Infantile | Frequent | `HP:0002490 (Increased CSF lactate)` |
| Bilateral basal ganglia/putaminal lesions (incl. isolated bilateral striatal necrosis) | Imaging sign | Childhood | Neuroimaging hallmark | `HP:0007146 (Bilateral basal ganglia lesions)` |
| Dystonia / generalized dystonia | Clinical sign | First decade; progressive | Reported | `HP:0001332 (Dystonia)` |
| Developmental delay / regression | Clinical sign | Infantile–childhood; progressive | Frequent | `HP:0001263 (Global developmental delay)`; `HP:0002376 (Developmental regression)` |
| Seizures | Clinical sign | Neonatal/infantile; severe | Reported | `HP:0001250 (Seizure)` |
| Hypotonia | Clinical sign | Infantile | Reported | `HP:0001252 (Hypotonia)` |
| Optic atrophy (bilateral) | Clinical sign | Childhood; progressive | Reported | `HP:0000648 (Optic atrophy)` |
| Nystagmus/oculomotor signs | Clinical sign | Infantile | Reported | `HP:0000639 (Nystagmus)` |
| Recurrent vomiting / feeding difficulty | Symptom | Neonatal/infantile | Reported | `HP:0011968 (Feeding difficulties)` |
| Failure to thrive | Clinical sign | Infantile | Reported | `HP:0001508 (Failure to thrive)` |
| Severe hyponatremia | Lab abnormality | Infantile | Taiwanese-descent p.M279R patients | — |

**Supporting evidence (retrieved abstracts):**
- Wen 2022 (PMID 34964562): proband a **2-month-old male with recurrent vomiting and persistent seizures**, **died at 2 months**; older brother died ~1 year. Abstract conclusion (per Europe PMC): Leigh syndrome should be considered in patients with severe recurrent vomiting, feeding difficulties and persistent seizures.
- Bi 2021 (PMID 34177781): three siblings with **generalized dystonia within the first decade** and **bilateral putaminal lesions** (isolated bilateral striatal necrosis).
- Legro 2022 (PMID 34797029): **17-year-old** with **childhood-onset bilateral optic atrophy** then **progressive neuromuscular decline** with relatively preserved cognition; natural-history review notes the range "from classical early-onset Leigh syndrome to survival into early adulthood with progressive neurological decline."
- Simon 2019 (PMID 30473481): three infants with **classic Leigh syndrome and lactic acidosis**; one milder patient with onset at **27 months**.

**Quality of life.** No formal instrument (EQ-5D/SF-36/PROMIS) data for this ultra-rare disorder. *Not available.* Qualitatively: fatal/profoundly disabling in severe cases; progressive motor/visual disability in milder ones.

---

## 4. Genetic / Molecular Information

**Causal gene.** *NDUFAF5* (`HGNC:15899`, "NADH:ubiquinone oxidoreductase complex assembly factor 5"); aliases *C20orf7*, dJ842G6.1 (OLS4/HGNC). Location **20p12.1**; gene OMIM 612360.

**Reported variants** (nomenclature as given; germline, biallelic; mostly **missense**, plus splice-affecting):

| Protein change | Nucleotide | Type | Zygosity / population | Source |
|---|---|---|---|---|
| homozygous missense (unnamed in abstract) | — | missense | homozygous, Egyptian | Sugiana 2008, PMID 18940309 |
| **p.Leu159Phe** | — | missense (SAM-MTase domain) | homozygous, Moroccan | Gerards 2010, PMID 19542079 |
| **p.Gly250Val** (Ashkenazi founder) | — | missense | homozygous, Ashkenazi (5 pts/2 families) | Saada 2012, PMID 21607760 |
| **p.Met279Arg** | c.836T>G | missense | homozygous (Taiwanese-descent) / compound het | Simon 2019 PMID 30473481; Bi 2021 PMID 34177781 |
| **p.Lys52Thr** | — | missense (novel) | compound het w/ p.M279R | Simon 2019, PMID 30473481 |
| **p.Lys109Asn** | — | missense → **exon 3 skipping** | — | Simon 2019, PMID 30473481 |
| deep-intronic splice | **c.223-907A>C** | intronic (creates exonic splice enhancer) | novel | Simon 2019, PMID 30473481 |
| **p.Glu142Ala** | c.425A>C | missense | compound het, Chinese | Bi 2021, PMID 34177781 |
| **p.Asp119Glu** | c.357C>G | missense | compound het, infant | Wen 2022, PMID 34964562 |
| **p.Ala204Val** | c.611C>T | missense | compound het, infant | Wen 2022, PMID 34964562 |
| **p.Arg276Pro** | c.827G>C | missense (novel) | homozygous, Tunisian | Gouiza 2023, PMID 38283147 |

**ACMG/AMP classification.** Reported as pathogenic/likely-pathogenic by authoring labs; Wen 2022 (PMID 34964562) reports MutationTaster pathogenic p=0.99 and reduced protein-stability ΔΔG (−0.623 kcal/mol for p.D119E; −0.813 kcal/mol for p.A204V). Formal ClinVar/ClinGen expert classifications not individually retrieved.

**Allele frequency.** Only founder p.G250V is quantified (Ashkenazi carrier rate **1:290**; Saada 2012, PMID 21607760). Others are private/rare; gnomAD values not individually retrieved.

**Functional consequence.** **Loss of function** of an assembly factor → reduced complex I. Gerards 2010 (PMID 19542079): BN-PAGE "only **30–40% of mature complex I** present in patients and **70–90% in carriers**." Sugiana 2008 (PMID 18940309): near-complete absence of complex I holoenzyme; RNAi knockdown decreases complex I activity. Recessive — no gain-of-function/dominant-negative.

**Modifier genes / epigenetics / chromosomal abnormalities.** None established (non-causal *CRLS1* variant noted above). No epigenetic or large structural mechanism implicated. *Not applicable.*

---

## 5. Environmental Information

Not an environmental, lifestyle, or infectious disease — no toxins, exposures, dietary factors, or pathogens are causal. Catabolic stress is a generic, non-specific decompensation trigger in Leigh-spectrum disease. *Not applicable.*

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic *NDUFAF5* variant** → reduced/abolished functional NDUFAF5 protein (a matrix-facing, seven-β-strand SAM-dependent enzyme of the inner mitochondrial membrane) → **leads to** loss of its catalytic activity on nascent complex I (Sugiana 2008 PMID 18940309; Rhein 2016 PMID 27226634).
2. Loss of activity → **results in** failure to **hydroxylate Arg-73 of core subunit NDUFS7** at an early assembly stage (Rhein 2016, PMID 27226634: "NDUFAF5 Hydroxylates NDUFS7 at an Early Stage in the Assembly of Human Complex I"). *(Earlier reports — Gerards 2010 PMID 19542079 — hypothesized methyltransferase/NDUFB3-methylation; the Rhein enzymology supersedes this, showing arginine **hydroxylation**, not methylation. The mechanistic link between the Arg-73 modification and subsequent assembly is inferred, not fully demonstrated.)*
3. Defective early NDUFS7 modification → **leads to** impaired assembly of the complex I matrix (peripheral) arm and failure to build the holoenzyme before peripheral/membrane arms join (Rhein 2016, PMID 27226634).
4. → **results in** markedly reduced **mature complex I** (BN-PAGE 30–40% of normal; Gerards 2010 PMID 19542079) and reduced complex I activity (Sugiana 2008 PMID 18940309).
5. → **leads to** deficient **NADH:ubiquinone oxidoreductase activity** (`GO:0008137`), impairing **ATP-synthesis-coupled electron transport** (`GO:0042773`); **branch:** in some patients a **combined complex I + IV defect** (Saada 2012, PMID 21607760) indicates secondary effects on respiratory-chain/supercomplex integrity.
6. → **results in** impaired **aerobic respiration** (`GO:0009060`)/OXPHOS, a glycolytic shift, and accumulation of **lactate** (`CHEBI:24996`)/**lactic acid** (`CHEBI:749277`) → **lactic acidosis** (`HP:0003128`) and elevated CSF lactate (`HP:0002490`).
7. Chronic ATP deficit in high-demand **neurons** (`CL:0000540`) of **basal ganglia** (`UBERON:0002420`), **putamen** (`UBERON:0001874`), and **brainstem** (`UBERON:0002298`) → **leads to** bilaterally symmetric spongiform neurodegeneration/necrosis (Leigh/striatal lesion) → **results in** dystonia, developmental regression, oculomotor/bulbar signs, seizures, and in severe cases death.

### Checklist detail
- **Pathway / biochemical defect:** mitochondrial OXPHOS complex I. NDUFAF5 is a **protein hydroxylase** acting on peptidyl-arginine (`GO:0030961 (peptidyl-arginine hydroxylation)`) within the seven-β-strand SAM-dependent methyltransferase superfamily (cofactor **S-adenosyl-L-methionine**, `CHEBI:15414`) but, like RdmB, "catalyzes the introduction of a hydroxyl group" into Arg-73 (Rhein 2016, PMID 27226634).
- **Cellular process:** `GO:0032981 (mitochondrial respiratory chain complex I assembly)` — primary disrupted process; downstream bioenergetic failure and neuronal death.
- **Protein dysfunction:** loss of function of the assembly factor → reduced holoenzyme (recessive).
- **Metabolic changes:** reduced ATP, elevated NADH/NAD⁺, lactate accumulation.
- **Immune involvement:** none.
- **Tissue-damage mechanism:** chronic bioenergetic insufficiency ± oxidative stress in energy-dependent CNS neurons; bilaterally symmetric necrosis.
- **Omics / single-cell / spatial / multi-omics / CRISPR screens:** no NDUFAF5-patient-specific datasets retrieved. Functional validation is targeted: RNAi (Sugiana 2008 PMID 18940309), in-vitro enzymology (Rhein 2016 PMID 27226634), lentiviral wild-type complementation restoring complex I (Saada 2012 PMID 21607760). *Omics not available.*

**Upstream:** *NDUFAF5* lesion + failed NDUFS7 Arg-73 hydroxylation. **Intermediate:** reduced complex I amount/activity + lactic acidosis. **Downstream:** neuronal necrosis + clinical Leigh phenotype.

**Suggested GO/CL:** `GO:0032981`, `GO:0030961`, `GO:0008137`, `GO:0042773`, `GO:0009060`, `GO:0005743 (mitochondrial inner membrane)`, `GO:0005759 (mitochondrial matrix)`; `CL:0000540 (neuron)`, `CL:0000188 (cell of skeletal muscle)`.

---

## 7. Anatomical Structures Affected

- **Organ/system — primary:** central nervous system; hallmark deep gray-matter involvement — `UBERON:0002420 (basal ganglion)`, `UBERON:0001874 (putamen)`, `UBERON:0002298 (brainstem)`, bilaterally symmetric (Bi 2021 PMID 34177781).
- **Secondary/other systems:** skeletal muscle (OXPHOS tissue, biopsy substrate); optic pathway (optic atrophy — Legro 2022 PMID 34797029); systemic lactic acidosis reflects whole-body bioenergetic impairment.
- **Tissue/cell level:** post-mitotic **neurons** (`CL:0000540`) of basal ganglia/brainstem selectively vulnerable; **skeletal muscle cells** (`CL:0000188`) show the biochemical defect.
- **Subcellular:** mitochondrion — **inner membrane** (`GO:0005743`) and matrix (`GO:0005759`); NDUFAF5 is peripherally associated with the matrix face (Sugiana 2008 PMID 18940309).
- **Lateralization:** characteristically **bilateral and symmetric** (`HP:0007146`).

---

## 8. Temporal Development

- **Onset:** congenital/neonatal to childhood; neonatal-lethal form (Sugiana 2008 PMID 18940309), classic infantile Leigh (Simon 2019 PMID 30473481), and later/milder onset (~27 months, or first decade — Simon 2019 PMID 30473481; Bi 2021 PMID 34177781). Typically subacute, often illness-triggered, then progressive.
- **Progression:** progressive neurodegeneration; milder cases may show relapsing episodes with partial inter-crisis recovery (Simon 2019 PMID 30473481); Legro 2022 (PMID 34797029) documents progressive neuromuscular decline with preserved cognition over years.
- **Duration/course:** chronic/lifelong; from neonatal/infantile death (Sugiana 2008 PMID 18940309; Wen 2022 PMID 34964562 — death at 2 months) to survival into adolescence/early adulthood (Legro 2022 PMID 34797029).
- **Remission:** no true remission; partial transient improvement between crises in milder cases.
- **Critical period:** infancy/early childhood — greatest vulnerability and the key window for diagnosis and supportive intervention. *Inferred from Leigh-spectrum natural history.*

---

## 9. Inheritance and Population

- **Inheritance:** **autosomal recessive** (biallelic *NDUFAF5*), confirmed by family segregation (Sugiana 2008 PMID 18940309; Gerards 2010 PMID 19542079; Saada 2012 PMID 21607760).
- **Epidemiology:** **ultra-rare**; no reliable prevalence/incidence figure. Legro 2022 (PMID 34797029) cites "over 15 affected individuals" described to date. MONDO subset `rare`/`gard_rare`. *No per-100,000 figure available.*
- **Penetrance/expressivity:** biallelic genotypes appear fully penetrant for disease but with **markedly variable expressivity** (classic infantile Leigh ↔ milder adolescent/adult-surviving forms) — Simon 2019 (PMID 30473481); Finsterer 2019 (PMID 30581749, "NDUFAF5 variants manifest phenotypically heterogeneously").
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** not reported.
- **Founder effect:** Ashkenazi Jewish **p.Gly250Val**, carrier rate **1:290** (Saada 2012, PMID 21607760), prompting the authors to recommend testing all Ashkenazi Leigh patients for this variant before muscle biopsy.
- **Consanguinity:** major route to homozygous disease (Egyptian, Moroccan, Tunisian families).
- **Carrier frequency:** only Ashkenazi founder quantified (1:290).
- **Populations/geography:** Egyptian, Moroccan, Tunisian, Ashkenazi Jewish, Taiwanese-descent, Han Chinese, European/African-American individuals reported; listed among nuclear Leigh genes in a 219-patient Russian cohort (Kistol 2023, PMID 36675121). **Sex ratio:** no predilection expected; not quantified. **Age distribution:** predominantly neonatal–pediatric.
- `NCBITaxon:9606 (Homo sapiens)`.

---

## 10. Diagnostics

**Clinical/laboratory:**
- Elevated blood/CSF lactate (`HP:0003128`, `HP:0002490`).
- Respiratory-chain enzymology (muscle/fibroblasts): isolated complex I deficiency, or **combined complex I + IV** in some (Saada 2012 PMID 21607760); reduced complex I activity (Sugiana 2008 PMID 18940309).
- **Blue-native PAGE:** reduced assembled complex I (30–40%; Gerards 2010 PMID 19542079).
- Electrolytes: severe hyponatremia in some (Simon 2019 PMID 30473481).

**Imaging.** Brain MRI/CT: bilaterally symmetric basal-ganglia (putamen)/brainstem T2 lesions (Leigh pattern) or isolated bilateral striatal necrosis (Bi 2021 PMID 34177781).

**Genetic testing (diagnostic gold standard).**
- **WES/WGS** solved most families (Simon 2019 PMID 30473481; Wen 2022 PMID 34964562; Bi 2021 PMID 34177781; Gouiza 2023 PMID 38283147). **WGS** is important because of the **deep-intronic c.223-907A>C** variant that WES/panels can miss (Simon 2019 PMID 30473481).
- **Gene panels:** mitochondrial / Leigh / nuclear complex-I panels including *NDUFAF5* (NCBI GTR lists multiple clinical tests).
- **Targeted single-variant testing:** p.G250V in Ashkenazi patients, cost-effective before muscle biopsy (Saada 2012 PMID 21607760).
- **RNA studies** confirm splice effects (exon-3 skip for p.K109N; splice-enhancer for c.223-907A>C — Simon 2019 PMID 30473481).
- Karyotype/CMA/FISH/repeat-expansion testing are **not** primary; mtDNA testing is used to exclude mtDNA-encoded Leigh syndrome.

**Clinical criteria / differential.** Diagnosed within the **Leigh-syndrome spectrum** (characteristic imaging + bioenergetic/lactate abnormality + biallelic *NDUFAF5* variants). Differential: other nuclear/mtDNA Leigh genes (Rahman GeneReviews, PMID 26425749); other causes of bilateral striatal necrosis (Bi 2021 PMID 34177781 excluded PANK2, SLC25A19, SLC19A3, NUP62, mtDNA); other combined OXPHOS defects.

**Omics diagnostics.** Not routine beyond RNA splice confirmation. **Screening:** not on standard newborn panels; carrier screening relevant for Ashkenazi p.G250V; cascade family testing appropriate.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** highly variable. Lethal neonatal form (Sugiana 2008 PMID 18940309); infantile death (Wen 2022 PMID 34964562 — death at 2 months, sib at ~1 year); at the mild end, survival into adolescence/early adulthood (Legro 2022 PMID 34797029). No formal survival statistics. *Quantitative survival not available.*
- **Morbidity/disability:** severe neurodevelopmental disability (dystonia, regression, visual loss, bulbar dysfunction) in classic cases; progressive motor/visual disability with preserved cognition in milder cases (Legro 2022 PMID 34797029).
- **QoL:** none published. *Not available.*
- **Complications:** recurrent lactic-acidotic/metabolic crises, seizures, feeding failure/aspiration, respiratory compromise.
- **Prognostic factors:** earlier onset and the combined complex I + IV defect track with more severe disease; later onset (≈27 months) with protracted/relapsing course is milder (Simon 2019 PMID 30473481; Saada 2012 PMID 21607760). No validated prognostic biomarker beyond these descriptors.

---

## 12. Treatment

No disease-specific or curative therapy; management is supportive, per general mitochondrial/Leigh practice (`NCIT:C15747 (Supportive Care)`). No NDUFAF5-specific trials retrieved.

- **Empirical supplements ("mitochondrial cocktail", not proven disease-modifying in this subtype):** riboflavin (`NCIT:C808 (Riboflavin)`; `CHEBI:17015 (riboflavin)`), thiamine (`NCIT:C874 (Thiamine)`), coenzyme Q10 (`NCIT:C916 (Coenzyme Q10)`). *General practice; not validated for NDUFAF5.*
- **Acute management:** treat lactic acidosis/decompensation; avoid prolonged fasting and mitochondrial-toxic agents; control seizures.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none approved or in trials. The recessive loss-of-function mechanism makes it a theoretical gene-replacement candidate, but no program retrieved. *Not available.*
- **Supportive/rehabilitative:** nutritional support (e.g., gastrostomy), physical therapy (`NCIT:C15302 (Physical Therapy)`), occupational/speech therapy, dystonia and low-vision management, multidisciplinary mitochondrial care.
- **Treatment outcomes/adverse events/algorithms/personalized medicine:** no subtype-specific response-rate or FAERS data; care follows Leigh-spectrum guidance (Rahman GeneReviews, PMID 26425749).

---

## 13. Prevention

- **Primary:** not individually preventable (monogenic). **Genetic counseling** and reproductive options (carrier screening, prenatal diagnosis, PGT) are the main levers — especially for Ashkenazi p.G250V (carrier 1:290; Saada 2012 PMID 21607760) and in consanguineous families.
- **Secondary (early detection):** targeted *NDUFAF5* p.G250V testing in at-risk Ashkenazi Leigh patients before muscle biopsy (Saada 2012 PMID 21607760); cascade testing of relatives.
- **Tertiary:** anticipatory supportive care to limit complications; avoid decompensation triggers.
- **Carrier/population screening:** p.G250V is a candidate for Ashkenazi recessive-disease carrier panels (large such programs exist — Shi 2017, PMID 27415407, which did not itself name NDUFAF5).
- **Immunization / public-health / environmental interventions:** not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Taxonomy/orthologs:** *NDUFAF5* is evolutionarily conserved, with orthologs in mouse (*Mus musculus*, `NCBITaxon:10090`; gene *Ndufaf5*) and zebrafish (*Danio rerio*, `NCBITaxon:7955`), among others; early functional hypotheses drew on a *Dictyostelium* study. Specific ortholog NCBI Gene IDs not individually retrieved.
- **Natural disease in other species:** none retrieved (OMIA not successfully queried). *Not available.*
- **Comparative biology:** the complex I–assembly role is conserved across eukaryotes; the NDUFS7 Arg-73 hydroxylation mechanism was characterized in human complex I (Rhein 2016, PMID 27226634).
- **Zoonotic/transmission:** not applicable (non-communicable genetic disease).

---

## 15. Model Organisms

- **In-vitro / cellular models (the main evidence base):**
  - **Patient fibroblasts** with complex I assembly defect, used for **lentiviral wild-type complementation** (restored complex I, partially complex IV) — Saada 2012 (PMID 21607760); also Sugiana 2008 (PMID 18940309).
  - **RNAi knockdown** in cultured cells reduced complex I activity, establishing the gene's requirement (Sugiana 2008 PMID 18940309).
  - **Recombinant-protein / in-vitro enzymology** showing Arg-73 hydroxylation of NDUFS7 (Rhein 2016, PMID 27226634).
- **Animal models:** no dedicated *NDUFAF5* knockout/knock-in mouse, zebrafish, or invertebrate disease model retrieved (MGI/ZFIN/IMPC not directly queried). *Not available / not confirmed.*
- **Phenotype recapitulation & limitations:** current models are cellular/biochemical — they reproduce the **molecular/enzymatic** defect but not the whole-organism neurodegenerative phenotype.
- **Resources:** none specific to NDUFAF5 retrieved.

---

## Evidence Summary (key citations)

| Finding | Source | PMID / DOI |
|---|---|---|
| *C20orf7/NDUFAF5* is a complex I assembly factor; mutation → lethal neonatal mitochondrial disease; matrix-face inner-membrane localization; RNAi reduces complex I | Sugiana et al., *Am J Hum Genet* 2008;83(4):468-478 | **18940309** / 10.1016/j.ajhg.2008.09.009 |
| *C20orf7* p.L159F → Leigh syndrome; BN-PAGE 30–40% CI (patients), 70–90% (carriers); SAM-MTase domain | Gerards et al., *J Med Genet* 2010;47(8):507-512 | **19542079** / 10.1136/jmg.2009.067553 |
| Ashkenazi founder p.G250V; combined CI+CIV defect; carrier 1:290; complementation restores CI | Saada et al., *J Inherit Metab Dis* 2012;35(1):125-131 | **21607760** / 10.1007/s10545-011-9348-y |
| NDUFAF5 hydroxylates Arg-73 of NDUFS7 early in CI assembly (hydroxylase, not methylase) | Rhein et al. (Walker lab), *J Biol Chem* 2016;291(28):14851-14860 | **27226634** / 10.1074/jbc.M116.734970 |
| Four families; novel p.K52T, p.K109N (exon-3 skip), deep-intronic c.223-907A>C; heterogeneous phenotypes; hyponatremia; milder 27-mo onset | Simon et al., *Mol Genet Metab* 2019;126(1):53-63 | **30473481** / 10.1016/j.ymgme.2018.11.001 |
| Phenotypic heterogeneity commentary | Finsterer, *Mol Genet Metab Rep* 2019 (letter) | **30581749** / 10.1016/j.ymgmr.2018.11.005 |
| Isolated bilateral striatal necrosis; compound het p.E142A (c.425A>C), p.M279R (c.836T>G); dystonia first decade | Bi et al., *Front Neurol* 2021;12:675616 (corrigendum 34858319) | **34177781** / 10.3389/fneur.2021.675616 |
| Infant death (2 mo); compound het p.D119E (c.357C>G), p.A204V (c.611C>T); vomiting, seizures | Wen et al., *Mol Genet Genomic Med* 2022;10(1):e1852 | **34964562** / 10.1002/mgg3.1852 |
| Atypical Leigh in 17-yo; bilateral optic atrophy; natural-history review (>15 individuals; spectrum to early adulthood) | Legro et al., *Am J Med Genet A* 2022;188(3):896-899 | **34797029** / 10.1002/ajmg.a.62568 |
| Homozygous novel p.Arg276Pro (c.827G>C) in severe Leigh, Tunisia | Gouiza et al., *Front Genet* 2023;14:1259826 | **38283147** / 10.3389/fgene.2023.1259826 |
| NDUFAF5 among nuclear Leigh genes, 219-patient Russian cohort | Kistol et al., *Int J Mol Sci* 2023;24(2):1597 | **36675121** / 10.3390/ijms24021597 |
| Nuclear-gene Leigh syndrome spectrum overview (management, differential) | Rahman et al., *GeneReviews* (NBK320989) | **26425749** |

### Ontology terms used (all looked up this session)
- **Disease/gene/taxon:** `MONDO:0032621`, `HGNC:15899 (NDUFAF5)`, `NCBITaxon:9606`, `NCBITaxon:10090`, `NCBITaxon:7955`
- **HP:** `HP:0003128`, `HP:0002490`, `HP:0001332`, `HP:0000648`, `HP:0002376`, `HP:0001250`, `HP:0001252`, `HP:0000639`, `HP:0011968`, `HP:0001508`, `HP:0007146`, `HP:0001263`
- **GO:** `GO:0032981`, `GO:0030961`, `GO:0009060`, `GO:0005743`, `GO:0005759`, `GO:0008137`, `GO:0042773`
- **UBERON:** `UBERON:0001874`, `UBERON:0002298`, `UBERON:0002420`
- **CL:** `CL:0000540`, `CL:0000188`
- **CHEBI:** `CHEBI:24996 (lactate)`, `CHEBI:749277 (lactic acid)`, `CHEBI:15414 (S-adenosyl-L-methionine)`, `CHEBI:17015 (riboflavin)`
- **NCIT:** `NCIT:C15747`, `NCIT:C808`, `NCIT:C874`, `NCIT:C916`, `NCIT:C15302`

### Gaps (not retrievable this session)
- Full text of OMIM 618238 and several primary journals was blocked by the access proxy; content above is from retrieved abstracts and Europe PMC/OLS4 metadata. The exact variant in the original Egyptian family (Sugiana 2008) was not named in its abstract.
- No subtype-specific Orphanet/ICD/MeSH code; no per-100,000 prevalence/incidence; no formal QoL or survival statistics; no dedicated whole-animal model; no NDUFAF5-specific clinical trials.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 11 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:26425749` (2 mentions) - Nuclear Gene-Encoded Leigh Syndrome Spectrum Overview.
  - shared terms: leigh

Weighed against this report's own most characteristic terms: `ndufaf5`, `sugiana`, `complex`, `leigh`, `gene`, `saada`, `disease`, `assembly`, `patient`, `primary`, `simon`, `variant`, `gerard`, `defect`, `ashkenazi`, `mitochondrial`, `neonatal`, `legro`, `biallelic`, `carrier`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 30 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0112096` (1 mention)
- `GARD:0016324` (1 mention)
- `MEDGEN:1648351` (1 mention)
- `UMLS:C4748785` (1 mention)

37 of 42 terms resolved to a current term; the rest could not be looked up either way.