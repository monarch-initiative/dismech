---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-28T22:56:21.010740'
end_time: '2026-12-28T23:04:23.742612'
duration_seconds: 482.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Smith-Kingsmore Syndrome
  mondo_id: MONDO:0014716
  category: Mendelian
  causal_genes: MTOR
  omim_id: OMIM:616638
  synonyms: MINDS syndrome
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
  web_search_requests: 7
  num_turns: 26
  total_cost_usd: 2.15375653
  session_id: 8f624b35-a380-4fd9-bdcf-742bcd77505c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 231
  retrieval_calls: 229
  assistant_text_blocks: 2
citation_count: 39
reference_validation:
  total_references: 28
  verified: 28
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 10
  relevance_assessed: 28
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 110
  verified: 102
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 100
  labels_matching: 100
  not_configured: 2
  not_configured_terms:
  - OMIM:616638
  - MGI:1928394
  service_unreachable: 5
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Smith-Kingsmore Syndrome
- **MONDO ID:** MONDO:0014716 (if available)
- **Causal gene(s):** MTOR
- **OMIM:** OMIM:616638
- **Synonyms:** MINDS syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Smith-Kingsmore Syndrome** covering all of the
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

Sources are mostly in; I'm filling two last gaps (the mouse S2215Y model and the original 2013 report), then writing the report.

# Smith-Kingsmore Syndrome (MTOR): Disease Characteristics Report

Smith-Kingsmore syndrome (SKS; MONDO:0014716; OMIM:616638) is an autosomal dominant neurodevelopmental overgrowth disorder. It is caused by heterozygous gain-of-function variants in **MTOR**, HGNC:3942 (MTOR).

**Scope and reading notes**

- **Interpretation.** "SKS" here means constitutional or early-postzygotic (disseminated mosaic) MTOR gain-of-function disease. Brain-restricted somatic MTOR disease (focal cortical dysplasia type II) is covered only as mechanistic evidence. This is a lump/split decision for the curator (section 4).
- **How sources were read.** Papers were read through Europe PMC records and automated page extraction. Quotes are short because the extraction tool capped their length. Check them against the source before using them as `snippet` values.
- **‡** marks figures taken from an automated summary of a part of the paper that was not seen verbatim. Treat these as leads.
- **Could not be opened:**
  - GeneReviews full text (abstract only)
  - OMIM entry, Orphanet page and NORD page
  - Wiley full text of the 2026 review (abstract only)
  - The original 2013 case report by Smith and colleagues, which could not be located
- **Ontology pairings** are my suggestions unless attributed to the HPO annotation file.

---

## 1. Disease Information

**Overview.** GeneReviews (expert review, 2025) describes "varying degrees of overgrowth, developmental delay / intellectual disability, neurodevelopmental issues (autistic features, ADHD), and congenital anomalies" ([PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/), quoted via [MedGen](https://www.ncbi.nlm.nih.gov/medgen/899689)). Other features listed there are hypotonia, epilepsy, sleep-wake disturbance, macrocephaly, hyperphagia, and eye, skeletal, cardiac and genitourinary findings.

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0014716 (macrocephaly-intellectual disability-neurodevelopmental disorder-small thorax syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014716) |
| OMIM phenotype / gene | 616638 / 601231 | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/MTOR) |
| Orphanet | 457485 | OLS cross-reference |
| UMLS / MedGen / GARD | C4225259 / 899689 / 0013636 | OLS |
| GeneReviews | NBK619247 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/899689) |
| ICD-10, ICD-11, MeSH | Not retrieved; MONDO lists no ICD cross-reference | OLS |

**Synonyms (MONDO):** Smith-Kingsmore syndrome, SKS, MINDS syndrome, and the full MONDO label above.

**Data type.** The evidence is aggregated from case reports, small cohorts and an expert review. No EHR-derived or population-based dataset was found.

---

## 2. Etiology

**Cause.** The cause is monogenic. Besterman et al. 2021 state: "It is caused by dominant missense mutations in MTOR" ([PMID 34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/), human and in vitro). At least one in-frame deletion, p.(Arg1480_Cys1483del), is also established ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).

**Origin of the variant** (GeneReviews abstract, [PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)):

- About 86% are de novo, either constitutional or early postzygotic.
- About 11% are inherited from an unaffected parent with gonadal mosaicism.
- About 3% are inherited from an affected parent.

**Risk factors.** Parental gonadal mosaicism is the only documented familial risk factor. I found no support for environmental, infectious or lifestyle risk factors, susceptibility loci, or a parental age effect.

**Protective factors and gene-environment interaction.** None were found in humans. In cells, SKS mutants keep more mTOR activity than wild type under glucose, serum or amino acid starvation ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/), in vitro). Whether diet modifies disease is untested.

---

## 3. Phenotypes

### 3.1 Frequencies across series

| Phenotype (suggested HPO term) | Liu 2024, n=28 ([39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)) | Lei 2022, 47 pooled cases ([36038305](https://pubmed.ncbi.nlm.nih.gov/36038305/)) | Besterman 2021, n=7 ([34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/)) | Besterman 2025 preprint, n=17‡ ([40894148](https://pubmed.ncbi.nlm.nih.gov/40894148/)) |
|---|---|---|---|---|
| HP:0000256 (Macrocephaly) / HP:0001355 (Megalencephaly) | 26/28 (93%) | 42/47 | 7/7 | 17/17 |
| HP:0001263 (Global developmental delay) | 26/27 (96%) | 46/47 (with ID) | 7/7 | 17/17 |
| HP:0001249 (Intellectual disability) | – | see above | 5/7 (2 undetermined) | 10 present, 7 undetermined or N/A |
| HP:0001999 (Abnormal facial shape) | 21/25 (84%) | 30/47 | 7/7 | – |
| HP:0001290 (Generalized hypotonia) | "neuromuscular concerns" 19/25 (76%) | 16/47 | 6/7 | 16/17 |
| HP:0001250 (Seizure) | 13/27 (48%) | – | 3/7 | 10/17 |
| HP:0000729 (Autistic behavior) | 13/25 (52%) | 17/47 | 1/7 | 8/17 |
| HP:0007018 (Attention deficit hyperactivity disorder) | 10/26 (38%) | 3/47 | – | 1/17 |
| HP:0002360 (Sleep disturbance) | 21/27 (78%) | – | – | 8/17 |
| HP:0002591 (Polyphagia) | 11/26 (42%) | – | – | – |
| HP:0001548 (Overgrowth) | 13/24 (54%) | – | – | – |
| Vision or eye problems | 15/27 (56%) | 13/47 | – | – |
| Skeletal abnormalities | 18/28 (64%) | – | – | – |
| Gastrointestinal; HP:0002019 (Constipation) | 14/28 (50%), any GI | – | 4/7 constipation | 9/17 constipation |
| Cardiovascular | 11/28 (39%) | – | – | – |
| Hernias; HP:0001537 (Umbilical hernia) | 8/28 (29%) | – | – | – |
| HP:0000365 (Hearing impairment) | 6/28 (21%) | – | – | – |
| HP:0001508 (Failure to thrive) | 4/25 (16%) | – | – | – |
| HP:0000826 (Precocious puberty) | 3/23 (13%) | – | – | – |
| HP:0001943 (Hypoglycemia) | – | 9/47 | – | – |
| HP:0002376 (Developmental regression) | – | 9/47 | – | – |
| HP:0002719 (Recurrent infections) | – | – | 4/7 | – |
| HP:0002119 (Ventriculomegaly) | brain abnormality 21/25 (84%) | – | 5/7 | 9/17 |

- Pooled literature counts treat "not reported" as absent, so features such as hypotonia and ADHD are probably under-counted. This is my inference.
- The HPO annotation file has 43 terms, but most frequencies use a denominator of 3 or 4, so they should not be read as population frequencies ([HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:616638)).
- That file also lists HP:0002720 (Decreased circulating IgA concentration) at 11/11. I could not trace this figure to a primary paper. Verify it before use.

### 3.2 Development and behaviour

**Milestones** in 14 confirmed individuals ([PMID 41216843](https://pubmed.ncbi.nlm.nih.gov/41216843/), abstract):

| Milestone | Achieved | Average age |
|---|---|---|
| Crawling | 8/12 (67%) | 23 months |
| Walking | 9/14 (64%) | 32 months |
| Babbling | 10/13 (77%) | 20 months |
| First word | 8/14 (57%) | 34 months |
| Short phrases | 4/14 (29%) | 4.6 years |

- **Speech:** HP:0000750 (Delayed speech and language development). "Virtually all individuals have speech delay," and about 50% use verbal communication ([PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)).
- **Intellectual disability:** often moderate to severe, with regression in a minority (same source). Two children with p.Glu1799Lys had mild disability, with IQs of 57 and 61 ([PMID 38495955](https://pubmed.ncbi.nlm.nih.gov/38495955/)).
- **Social function:** the mean SRS-2 score was 77 (range 65–90) in 18 children ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).
- **Other behaviours:** aggression, anxiety and HP:0100716 (Self-injurious behavior) are named as surveillance targets in GeneReviews.

### 3.3 Neurologic and sleep

- **Epilepsy** ranges from absent to drug-resistant infantile spasms.
  - A 5-month-old with p.(Cys1483Tyr) had HP:0002521 (Hypsarrhythmia) and HP:0011097 (Epileptic spasm). Nystagmus was the first sign ([PMID 40217313](https://pubmed.ncbi.nlm.nih.gov/40217313/)).
  - Two brothers with p.Glu1799Lys, aged 6 and 23, had no seizures ([PMID 26542245](https://pubmed.ncbi.nlm.nih.gov/26542245/)).
- **Sleep:**
  - HP:0100785 (Insomnia) was reported in 11 individuals and HP:0002870 (Obstructive sleep apnea) in 10 in the 28-person cohort ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).
  - Pooled with published cases, sleep difficulty affected 27/35 (77%).
- **Brain imaging:**
  - Megalencephaly, ventriculomegaly and HP:0002079 (Hypoplasia of the corpus callosum).
  - HP:0012650 (Perisylvian polymicrogyria) and HP:0007206 (Hemimegalencephaly).

### 3.4 Other systems

- **Facial features (HPO file):** HP:0000316 (Hypertelorism), HP:0000348 (High forehead), HP:0002007 (Frontal bossing), HP:0000494 (Downslanted palpebral fissures), HP:0005280 (Depressed nasal bridge), HP:0000343 (Long philtrum) and HP:0000154 (Wide mouth).
- **Thorax:** HP:0005257 (Thoracic hypoplasia). This comes from the early familial report of three siblings with small thoraces ([PMID 25851998](https://pubmed.ncbi.nlm.nih.gov/25851998/)). Despite the disease name, I found no evidence that it is common.
- **Eye:** HP:0000486 (Strabismus), HP:0000612 (Iris coloboma) in one sibship ([PMID 26542245](https://pubmed.ncbi.nlm.nih.gov/26542245/)), and bilateral HP:0000518 (Cataract) in one boy ([PMID 32494756](https://pubmed.ncbi.nlm.nih.gov/32494756/)).
- **Skin:** HP:0000957 (Cafe-au-lait spot). HP:0001010 (Hypopigmentation of the skin) along Blaschko lines suggests mosaicism.
- **Cardiac:** GeneReviews lists stable aortic root dilatation, HP:0002616 (Aortic root aneurysm).
- **Genitourinary:** HP:0000028 (Cryptorchidism) and HP:0000047 (Hypospadias).
- **Single-report associations, not established features:**
  - Antiphospholipid syndrome with p.(Asp2412Val) ([PMID 31053780](https://pubmed.ncbi.nlm.nih.gov/31053780/)).
  - Neurovascular complications and HP:0001297 (Stroke) in two cases ([PMID 42456894](https://pubmed.ncbi.nlm.nih.gov/42456894/)). This is a 2026 letter with no abstract, so only the title could be verified.

**Onset, severity and quality of life.** Onset is congenital or infantile and severity is variable. No EQ-5D, SF-36 or similar quality-of-life data were found. In a 17-person preprint cohort, SKS showed more severe motor and adaptive deficits than PTEN-associated autism ([PMID 40894148](https://pubmed.ncbi.nlm.nih.gov/40894148/), preprint).

---

## 4. Genetic and Molecular Information

**Gene.** MTOR (mechanistic target of rapamycin kinase): HGNC:3942 (MTOR), NCBI Gene 2475, UniProt P42345, 1p36.22, MANE Select NM_004958.4 ([HGNC](https://rest.genenames.org/fetch/symbol/MTOR)).

**Gene-disease validity (ClinGen).** The Brain Malformations panel rates MTOR **Definitive**, autosomal dominant (29 July 2021). The rating is for the lumped entity MONDO:0100283 (overgrowth syndrome and/or cerebral malformations due to abnormalities in MTOR pathway genes), not for MONDO:0014716. Haploinsufficiency and triplosensitivity scores are both 0, meaning no evidence ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:3942)).

### Reported variants

| Variant | Domain or note | Origin | Source |
|---|---|---|---|
| c.5395G>A p.(Glu1799Lys) | FAT; most common, 28/45 previously reported cases (62%) | Constitutional; gonadal mosaicism in several families | [36038305](https://pubmed.ncbi.nlm.nih.gov/36038305/) |
| p.(Cys1483Phe) | Known activating variant | Used as a functional comparator | [34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/) |
| c.4448G>A p.(Cys1483Tyr) | FAT | Constitutional and mosaic | [40217313](https://pubmed.ncbi.nlm.nih.gov/40217313/), [33506498](https://pubmed.ncbi.nlm.nih.gov/33506498/) |
| p.(Arg1480_Cys1483del) | In-frame deletion; highest activity of five alleles tested | Patient-derived | [39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/) |
| p.(Lys1395Arg), p.(Cys1390Tyr) | FAT | De novo | [34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/) |
| p.(Val2406Met) | Kinase C-lobe | De novo, 3 patients | [34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/) |
| p.(Gln2524Lys) | FATC | Unknown | [34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/) |
| c.5663T>G p.(Phe1888Cys) | Likely pathogenic; absent from gnomAD | Parents untested | [32494756](https://pubmed.ncbi.nlm.nih.gov/32494756/) |
| p.(Thr1977Ile) | Recurrent mosaic variant | Mosaic in 3 unrelated children | [27159400](https://pubmed.ncbi.nlm.nih.gov/27159400/) |
| c.7234G>C p.(Asp2412His); c.7235A>T p.(Asp2412Val) | Same residue | De novo | [36038305](https://pubmed.ncbi.nlm.nih.gov/36038305/), [31053780](https://pubmed.ncbi.nlm.nih.gov/31053780/) |
| c.6644C>T p.(Ser2215Phe) | Brain 8–23%; absent from blood | Mosaic | [34359351](https://pubmed.ncbi.nlm.nih.gov/34359351/) |

- **Domain distribution** in 28 individuals: FAT 68%, kinase 18%, HEAT 7%, FIT 7% ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).
- **Population frequency:** Poole et al. propose that a de novo, population-absent MTOR missense variant with head circumference ≥3 SD and intellectual disability be considered diagnostic ([PMID 34032352](https://pubmed.ncbi.nlm.nih.gov/34032352/)). I did not query gnomAD or ClinVar directly.
- **Functional consequence:** gain of function. The four variants tested in 2021 raised the phospho-S6K ratio "1.5-fold to less than 5-fold relative to transfected wild-type MTOR" ([PMID 34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/), in vitro).
- **Somatic cancer overlap:** in tumour genomes, 33 hyperactivating MTOR variants cluster in six C-terminal regions ([PMID 24631838](https://pubmed.ncbi.nlm.nih.gov/24631838/)). Residue Glu1799 is a recurrent somatic site in several cancers ([PMID 27753196](https://pubmed.ncbi.nlm.nih.gov/27753196/)).

### Mosaic spectrum (lump/split decision needed)

| Group | Evidence |
|---|---|
| Constitutional | De novo p.Glu1799Lys in 3 unrelated children with diffuse megalencephaly and ID ([27159400](https://pubmed.ncbi.nlm.nih.gov/27159400/)) |
| Disseminated mosaic, often with MONDO:0010302 (Ito hypomelanosis) | 15 patients with mosaic MTOR variants; skin allele fraction 10–40%, blood negative in half; "Most patients (80%) had macrocephaly or (hemi)megalencephaly on MRI" ([33833411](https://pubmed.ncbi.nlm.nih.gov/33833411/)) |
| Mosaic with lateralized overgrowth | p.Cys1483Tyr at 32% in skin, 3% in saliva, 0.46% in blood ([33506498](https://pubmed.ncbi.nlm.nih.gov/33506498/)) |
| Brain-restricted: MONDO:0011818 (isolated focal cortical dysplasia type II) | Allele fractions 0.012–0.086 in 4 children ([27159400](https://pubmed.ncbi.nlm.nih.gov/27159400/)); 12/77 FCDII subjects, 15.6% ([25799227](https://pubmed.ncbi.nlm.nih.gov/25799227/)) |

**Recommendation:** include constitutional and disseminated mosaic disease in the SKS entry, as GeneReviews does. Keep brain-restricted focal cortical dysplasia type II separate.

**Genotype-phenotype.** Correlations are weak.
- The 2025 preprint cites "limited predictive value of variant pathogenicity scores" ([PMID 40894148](https://pubmed.ncbi.nlm.nih.gov/40894148/)).
- That preprint also links FAT-domain variants to worse fine-motor function‡.

**Modifier genes, epigenetic signature, chromosomal abnormalities.** None were found for SKS.

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors were found. This section is not applicable for a monogenic, mostly de novo disorder.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. A heterozygous activating MTOR variant arises de novo, postzygotically, or by parental gonadal mosaicism. It **leads to** a hyperactive kinase. *Demonstrated.*
2. The altered FAT or kinase domain **results in** loss of autoinhibition; some activating variants also bind less DEPTOR, an mTOR inhibitor. *Shown for cancer-associated variants ([24631838](https://pubmed.ncbi.nlm.nih.gov/24631838/)); inferred for most SKS alleles.*
3. The hyperactive kinase **causes** raised mTORC1 signalling that partly persists without nutrients. *Demonstrated in vitro ([39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/), [24631838](https://pubmed.ncbi.nlm.nih.gov/24631838/)).* The pathway then branches.
   - **3a. Growth branch.** mTORC1 activation **causes** neuronal enlargement. *Demonstrated in cultured neurons ([27159400](https://pubmed.ncbi.nlm.nih.gov/27159400/)).* This **leads to** megalencephaly. *Inferred.*
   - **3b. Migration branch.** Mutant MTOR in developing cortex **disrupts** neuronal migration and **produces** cytomegalic neurons. This **results in** spontaneous seizures. *Demonstrated in mice for somatic FCDII variants ([25799227](https://pubmed.ncbi.nlm.nih.gov/25799227/)); inferred for constitutional SKS.*
   - **3c. Circadian branch.** SKS variants **dampen** cellular circadian rhythms. *Demonstrated in U2OS cells ([39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).* This **contributes to** sleep-wake disturbance. *Inferred.*
   - **3d. mTORC2 branch.** Some variants **raise** AKT Ser473 phosphorylation. *Demonstrated in vitro for a subset ([34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/)).* The clinical contribution is unknown.
   - **3e. Rewiring branch.** The p.(Arg1480_Cys1483del) variant **redirects** nutrient signalling toward MAPK/ERK and calcium/CaMK. *One preprint, one allele, U2OS cells ([Carlson 2026](https://www.biorxiv.org/content/10.64898/2026.05.09.724025v1.full)).*
   - **3f. Pigmentary branch (mosaic).** Mutant skin **shows** fewer melanocytes, 5.2 versus 15.8 per field in controls. This **results in** patterned hypopigmentation. *Demonstrated in patient skin ([33833411](https://pubmed.ncbi.nlm.nih.gov/33833411/)).*
4. Abnormal cortical structure and neuronal signalling **lead to** developmental delay, autism features and epilepsy. *Inferred; no constitutional SKS animal or neuronal model was found that proves this step.*

### 6.2 Points in dispute

- **Is SKS simply mTORC1 overactivity?**
  - Mirzaa et al. state that "all MTOR mutations identified here drive constitutive activation of mTOR complex 1" ([PMID 27159400](https://pubmed.ncbi.nlm.nih.gov/27159400/)).
  - The 2026 preprint instead calls SKS "a signaling rewiring disorder distinct from classical mTORC1 hyperactivation." It has not been peer reviewed and used non-neuronal cells.
- **Is mTORC2 involved?** Besterman et al. "identify MTOR Complex 2 activation as a new potential mechanism of disease in SKS." Effects were modest: about 1.5-fold for Gln2524Lys and 1.2-fold for Cys1390Tyr. Val2406Met did not reach significance (p=0.06).

### 6.3 Structure, profiling and metabolism

- **Protein structure:** disease variants cluster in four locations and sit at less solvent-accessible positions than benign variants. The area under the ROC curve for predicting neurodevelopmental variants was 0.76 ([PMID 34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/), computational).
- **Proteomics:** glucose-depleted SKS-model cells had 1,014 proteins up and 964 down versus wild type. TSC2-null cells had 1,536 up and 1,547 down ([Carlson 2026](https://www.biorxiv.org/content/10.64898/2026.05.09.724025v1.full), preprint).
- **Transcriptomics:** E2F/MYC programs were enriched in SKS cells. NF-κB/STAT inflammatory programs were enriched in TSC2-null cells (same preprint).
- **Metabolic:**
  - Hypoglycaemia was reported in 9 of 47 pooled cases. In one mosaic patient it was recurrent and not hyperinsulinaemic ([PMID 34359351](https://pubmed.ncbi.nlm.nih.gov/34359351/)). The mechanism is unresolved.
  - One patient had combined oxidative phosphorylation deficiency ([PMID 31053780](https://pubmed.ncbi.nlm.nih.gov/31053780/)).
- **Immune:** recurrent infections were seen in 4/7 patients in one series. No defined immune mechanism was found.
- **Not found for SKS:** single-cell, spatial, lipidomic, metabolomic or CRISPR-screen data.

### 6.4 Suggested annotations

- **Molecular function:** GO:0004674 (protein serine/threonine kinase activity).
- **Biological process:**
  - Signalling: GO:0038202 (TORC1 signaling), GO:0038203 (TORC2 signaling), GO:0000165 (MAPK cascade)
  - Growth and development: GO:0008361 (regulation of cell size), GO:0001764 (neuron migration), GO:0021987 (cerebral cortex development)
  - Physiology: GO:0007623 (circadian rhythm), GO:0031667 (response to nutrient levels)
- **Cell types:** CL:0000540 (neuron), CL:0011020 (neural progenitor cell), CL:0000148 (melanocyte), CL:0000057 (fibroblast).
- **Autophagy:** GO:0010507 (negative regulation of autophagy) is plausible from general mTOR biology. I retrieved no SKS-specific evidence, so do not add it without a source.

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain).
  - UBERON:0000956 (cerebral cortex)
  - UBERON:0002336 (corpus callosum)
  - UBERON:0002285 (telencephalic ventricle)
  - UBERON:0011299 (white matter of telencephalon)
- **Secondary sites:** UBERON:0000970 (eye), UBERON:0002097 (skin of body) and UBERON:0000915 (thoracic segment of trunk). Skeletal, cardiac, gastrointestinal and genitourinary systems are also involved.
- **Histology:** resected or biopsied mosaic brain tissue showed cytomegalic dysmorphic neurons and balloon cells ([PMID 34359351](https://pubmed.ncbi.nlm.nih.gov/34359351/)).
- **Subcellular:** GO:0031931 (TORC1 complex) and GO:0031932 (TORC2 complex).
- **Lateralization:** constitutional cases show diffuse megalencephaly. Mosaic cases can be asymmetric, with hemimegalencephaly or lateralized body overgrowth ([PMID 33506498](https://pubmed.ncbi.nlm.nih.gov/33506498/)). HP:0100555 (Asymmetric growth) fits the latter.
- **Circadian centre:** involvement of UBERON:0002034 (suprachiasmatic nucleus) is a hypothesis only. No SKS tissue data were found.

---

## 8. Temporal Development

- **Onset:** congenital to infantile. HPO lists HP:0003593 (Infantile onset). Hypoglycaemia monitoring is typically needed in infancy ([PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)).
- **Diagnosis:** median age 3 years (range 0.25–30), with an average of 3 years to diagnosis ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).
- **Course:** chronic and lifelong. Delay is generally static with slow gains, and regression was reported in 9 of 47 pooled cases.
- **Stages and remission:** no staging system or spontaneous remission was described.
- **Critical period:** a prenatal cortical-development window is biologically likely, but no SKS data define a treatment window.

---

## 9. Inheritance and Population

**Epidemiology.** Prevalence and incidence are unknown. MedlinePlus calls SKS "a rare condition with an unknown prevalence" ([MedlinePlus](https://medlineplus.gov/genetics/condition/smith-kingsmore-syndrome), last updated 2019). A 2026 preprint cites "over 30 distinct alleles" in "over 100 individuals worldwide" ([Carlson 2026](https://www.biorxiv.org/content/10.64898/2026.05.09.724025v1.full)). Reported cases had numbered 23 in 2018 ([PMID 28892148](https://pubmed.ncbi.nlm.nih.gov/28892148/)).

| Item | Finding |
|---|---|
| Inheritance | HP:0000006 (Autosomal dominant inheritance) |
| Penetrance | No formal estimate found. Unaffected transmitting parents are explained by gonadal mosaicism, not proven non-penetrance |
| Expressivity | Variable, even with the same variant ([38495955](https://pubmed.ncbi.nlm.nih.gov/38495955/)) |
| Mosaicism | 20%–25% of affected individuals are postzygotic mosaics ([41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)) |
| Gonadal mosaicism | Recurrent with p.Glu1799Lys ([26542245](https://pubmed.ncbi.nlm.nih.gov/26542245/), [27753196](https://pubmed.ncbi.nlm.nih.gov/27753196/)) |
| Anticipation, founder effect, carrier frequency | Not found; not expected for this mechanism |
| Consanguinity | No role found; one sibship was from a non-consanguineous family ([27753196](https://pubmed.ncbi.nlm.nih.gov/27753196/)) |
| Sex ratio | 17 male, 11 female in the 28-person cohort; too small to infer a bias |
| Age range | 1.5–31 years in that cohort; oldest individual found was in their late 40s or early 50s ([34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/)) |
| Populations | Reported in European, Latin American, Chinese and Aboriginal Australian individuals; no enrichment shown |

**Source discrepancy.** Liu et al. report gonadal mosaicism in 0/25 individuals and inheritance from an affected parent in 1/25. Their text counts differently, by allele. Use the GeneReviews 86/11/3 split for counselling.

---

## 10. Diagnostics

**Criteria.** No consensus clinical diagnostic criteria have been published ([GeneReviews, NBK619247](https://www.ncbi.nlm.nih.gov/books/NBK619247/), seen in a search excerpt). Diagnosis needs suggestive findings plus a heterozygous constitutional or early postzygotic pathogenic MTOR variant ([PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)).

**Recommended genetic testing approach**

1. Start with trio exome or genome sequencing, or a macrocephaly/overgrowth panel that includes MTOR. NCIT:C101295 (Whole Exome Sequencing). This order is my synthesis; most cohorts were diagnosed by exome.
2. If blood is negative and suspicion remains, test a second tissue. GeneReviews suggests options such as dermal biopsy. NCIT:C51692 (Skin Biopsy).
   - In MTOR-related hypomelanosis of Ito, variants were "absent from blood in half of cases" ([PMID 33833411](https://pubmed.ncbi.nlm.nih.gov/33833411/)).
3. Use deep amplicon sequencing for low-level mosaicism. One brain variant read 8% by exome and 23% by deep sequencing, with 0% in blood ([PMID 34359351](https://pubmed.ncbi.nlm.nih.gov/34359351/)).
4. Consider RNA sequencing of affected tissue if DNA is uninformative. It found a complex somatic variant in one twin ([PMID 42549377](https://pubmed.ncbi.nlm.nih.gov/42549377/)).

**Tests of limited value.** Microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion tests do not detect the causal missense variants. They serve only to exclude other diagnoses.

**Variant classification.** ClinGen's Brain Malformation panel published adapted ACMG/AMP rules for somatic variants in AKT3, MTOR, PIK3CA and PIK3R2 ([PMID 35997716](https://pubmed.ncbi.nlm.nih.gov/35997716/)).

**Clinical tests**

- **MRI:** NCIT:C16809 (Magnetic Resonance Imaging), for megalencephaly, ventricular size, corpus callosum and cortical malformation.
- **EEG:** NCIT:C38054 (Electroencephalography). Two children with p.Glu1799Lys had midline rhythmic waveforms, proposed as a biomarker. The authors say the finding needs larger cohorts ([PMID 38495955](https://pubmed.ncbi.nlm.nih.gov/38495955/)).
- **Glucose:** check in infancy and with symptoms.
- **Biomarker:** no validated blood biomarker was found. Sleep-wake behaviour has been proposed as a readout of mTOR activity ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).

**Differential diagnosis.** The gene-level overlap is sourced. The distinguishing features marked † are clinical inference, not retrieved text.

| Condition | Distinguishing point |
|---|---|
| MONDO:0017623 (PTEN hamartoma tumor syndrome) | Less severe motor and adaptive deficits than SKS ([40894148](https://pubmed.ncbi.nlm.nih.gov/40894148/), preprint); PTEN variant |
| MONDO:0011240 (megalencephaly-capillary malformation-polymicrogyria syndrome) | PIK3CA, usually mosaic; capillary malformations† |
| MONDO:0019375 (megalencephaly-polymicrogyria-postaxial polydactyly-hydrocephalus syndrome) | PIK3R2 or AKT3; polydactyly† |
| MONDO:0001734 (tuberous sclerosis) | TSC1/TSC2; tubers and systemic hamartomas† |
| MONDO:0009026 (Costello syndrome) and other RASopathies | Overlap noted in the first familial report ([25851998](https://pubmed.ncbi.nlm.nih.gov/25851998/)) |
| MONDO:0019349 (Sotos syndrome) | NSD1; characteristic facies and tall stature† |

**Screening.** No newborn or population screening exists. Targeted testing of siblings and parents is appropriate after a molecular diagnosis.

---

## 11. Outcome and Prognosis

- **Survival:** no survival, mortality or life-expectancy figures were found. Adults are described, including one aged 30 and another who died in an accident ([PMID 34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/)).
- **Function:** 9 of 14 individuals walked, and 4 of 14 used short phrases ([PMID 41216843](https://pubmed.ncbi.nlm.nih.gov/41216843/)). Lifelong support is likely for many.
- **Complications:** refractory epilepsy, obesity from hyperphagia, infant hypoglycaemia, sleep apnoea and scoliosis. Stroke is a new signal from two cases.
- **Cancer risk:** no established germline tumour predisposition was found.
  - Glu1799 is a somatic cancer hotspot, but that does not establish germline risk.
  - One sibling had multiple intestinal polyps ([PMID 27753196](https://pubmed.ncbi.nlm.nih.gov/27753196/)). The later cohort found polyps in 0 of 26 ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)).
  - The retrieved GeneReviews abstract lists no tumour surveillance.
- **Prognostic factors:** none validated. Computational pathogenicity scores did not consistently predict neurobehavioural outcome ([PMID 40894148](https://pubmed.ncbi.nlm.nih.gov/40894148/), preprint).

---

## 12. Treatment

No drug is approved for SKS, and no controlled trial was found. Care is supportive.

### 12.1 mTOR inhibitors (off-label)

NCIT:C1212 (Sirolimus); CHEBI:9168 (sirolimus).

**Seven treated individuals**, uncontrolled and parent-reported ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)):

| Outcome | Number |
|---|---|
| New words or verbal skills | 4/7 |
| Better attention | 4/7 |
| Less self-aggression | 3/7 |
| More stable mood | 3/7 |
| Improved hyperphagia | 2/7 |
| Fewer seizures | 1 patient with refractory seizures |

- **Main toxicity:** four patients had sleep-wake abnormalities at trough levels above 3 ng/mL. The authors suggest "a target blood level of <3 ng/mL should be considered," compared with 6–15 ng/mL in tuberous sclerosis or transplant.
- **Second report:** in a mosaic patient, sirolimus gave "approximately 50% reduction in seizure frequency," with better autistic features and speech ([PMID 42549377](https://pubmed.ncbi.nlm.nih.gov/42549377/)).
- **Negative experience:** one mosaic child stopped rapamycin "due to decreased immunity" ([PMID 34359351](https://pubmed.ncbi.nlm.nih.gov/34359351/)). Besterman et al. describe "mixed results," with poor tolerability in some patients ([PMID 34197453](https://pubmed.ncbi.nlm.nih.gov/34197453/)).
- **Guidance:** GeneReviews advises assessing the variant's functional effect before treatment. It states that use is "not endorsed by GeneReviews or the authors of this chapter" ([PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)).
- **Conflict of interest:** Cincinnati Children's holds a patent on low-dose rapamycin for SKS ([US12514848B2](https://patents.google.com/patent/US12514848B2/en), granted 2026). One inventor, Carlos Prada, is also first author of the GeneReviews chapter.
- **Genotype-guided dosing:** Arg1480_Cys1483del, Ser2215Tyr and Val2406Met were more rapamycin-resistant than wild type at 1 hour. All were inhibited at 5–10 nM by 2 hours ([PMID 39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/), in vitro).

### 12.2 Other drugs

- **Semaglutide:** NCIT:C152328 (Semaglutide); CHEBI:167574 (semaglutide). A 22-year-old with mosaic SKS and severe obesity "achieved a 9 kg (7.44%) weight loss over 12 months without adverse effects" ([PMID 38582735](https://pubmed.ncbi.nlm.nih.gov/38582735/), single case).
- **Antiseizure drugs:** NCIT:C264 (Anticonvulsant Agent). Standard treatment applies, and no SKS-specific agent is supported. The infant with p.(Cys1483Tyr) was drug-resistant.
- **Suvorexant:** NCIT:C171858 (Suvorexant); CHEBI:82698 (suvorexant). It was used with low-dose rapamycin in one patient, so its separate effect is unknown.
- **Ketogenic diet:** NCIT:C173168 (Ketogenic Diet). Suggested by the authors of one case, with no outcome data ([PMID 34359351](https://pubmed.ncbi.nlm.nih.gov/34359351/)).

### 12.3 Supportive and surgical care

The management items below follow the GeneReviews abstract. The term mapping is mine.

- **Therapies:** NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), NCIT:C159273 (Speech Language Therapy), NCIT:C159269 (Special Education) and NCIT:C15184 (Behavioral Intervention).
- **Feeding:** feeding therapy, with NCIT:C52006 (Gastrostomy) if problems persist.
- **Surgery:** NCIT:C111066 (Orchiopexy) for undescended testes. Resective epilepsy surgery applies to focal mosaic disease; seizures later returned in one patient ([PMID 42549377](https://pubmed.ncbi.nlm.nih.gov/42549377/)).

### 12.4 Trials and advanced therapeutics

- ClinicalTrials.gov returned one record. [NCT04395495](https://clinicaltrials.gov/study/NCT04395495) is an observational biorepository with an SKS arm. It is recruiting, with an estimated enrolment of 1,000.
- No gene, cell or RNA therapy trial was found. Gene editing for mTORopathies is discussed only as a future option ([PMID 40358185](https://pubmed.ncbi.nlm.nih.gov/40358185/), review).

---

## 13. Prevention

- **Primary prevention:** none for de novo disease. Prenatal and preimplantation testing are possible once the familial variant is known ([PMID 41264764](https://pubmed.ncbi.nlm.nih.gov/41264764/)).
- **Counselling:** NCIT:C15240 (Genetic Counseling). Discuss gonadal mosaicism even when both parents test negative. An affected person with a constitutional variant has a 50% transmission risk, by standard dominant inheritance.
- **Surveillance** (GeneReviews abstract):

| Interval | Items |
|---|---|
| Every visit | Growth, nutrition, hyperphagia, seizures, regression, development, mobility, sleep; scoliosis until skeletal maturity |
| At least yearly | Ophthalmology |
| As indicated | Glucose (typically infancy), behaviour, audiology |

- **Immunization:** no SKS-specific guidance was found. Vaccine planning matters if sirolimus is used, because it is immunosuppressive. This is general clinical reasoning, not a retrieved SKS source.
- **Public health and environmental measures:** not applicable.

---

## 14. Other Species / Natural Disease

- I found no naturally occurring SKS equivalent in animals. OMIA was not searched directly, so this is not a confirmed absence.
- **Mouse ortholog:** Mtor, MGI:1928394 (from the [HGNC record](https://rest.genenames.org/fetch/symbol/MTOR)), in NCBITaxon:10090 (Mus musculus). The mouse NCBI Gene ID was not retrieved.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

**No constitutional knock-in animal carrying an SKS variant was found.** This is the main gap in the mechanistic evidence.

| Model | Findings | Relevance to SKS |
|---|---|---|
| Mouse, in utero electroporation of mutant MTOR ([25799227](https://pubmed.ncbi.nlm.nih.gov/25799227/)) | Disrupted migration, spontaneous seizures and cytomegalic neurons; rapamycin suppressed the neuron enlargement and seizures | Good for focal epilepsy; does not model diffuse megalencephaly |
| Mouse, in utero MTOR or Rheb activation versus Depdc5, Tsc1 or Pten loss ([38411613](https://pubmed.ncbi.nlm.nih.gov/38411613/)) | "convergent and divergent impacts on cortical neuron development and function" (title); a search excerpt gives the MTOR allele as S2215Y | Shows pathway genes are not interchangeable |
| Mouse, electroporated MTOR p.L2427P ([bioRxiv 2026](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PPR1349653&format=json), Řehořová, PPR1349653) | Lesion expanded over weeks; dysmorphic neurons mostly hypoactive | Focal model; preprint |
| Transgenic mouse, mTORC1 activation ([24857653](https://pubmed.ncbi.nlm.nih.gov/24857653/)) | Embryonic activation caused cortical **atrophy**; adult activation caused cortical hypertrophy with fatal seizures | Embryonic result is opposite to human megalencephaly; dose and timing matter |
| Human U2OS cells, knock-in Arg1480_Cys1483del ([39030910](https://pubmed.ncbi.nlm.nih.gov/39030910/)) | Activity followed gene dosage; reduced circadian amplitude under low amino acids; rapamycin raised amplitude | True SKS allele, but non-neuronal |
| Patient fibroblasts, mosaic ([33833411](https://pubmed.ncbi.nlm.nih.gov/33833411/)) | Increased AKT and p70S6K phosphorylation | Patient-derived, single case |

**Limitations.** Available models do not capture constitutional dosage, behaviour, hyperphagia or non-neural features. I found no patient-derived iPSC neuron or organoid study for SKS.

---

## Key Gaps for Curation

1. **Prevalence, penetrance and life expectancy:** no usable figures. Leave blank rather than estimate.
2. **Original 2013 case report:** not retrieved. Find its PMID before citing it.
3. **GeneReviews full text:** needs manual reading for the feature-frequency and surveillance tables.
4. **Stroke signal:** the full 2026 letter ([PMID 42456894](https://pubmed.ncbi.nlm.nih.gov/42456894/)) needs reading, since it could affect surveillance.
5. **IgA annotation (11/11):** trace to a primary source before use.
6. **Sirolimus:** evidence is uncontrolled, small and partly tied to a patent-holding centre. Record it as off-label and investigational.
7. **Entity boundaries:** ClinGen's Definitive rating belongs to MONDO:0100283, not to the SKS term.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 28 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 110 |
| Resolved | 102 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 100 |
| Terms named correctly | 100 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616638` (3 mentions)
- `MGI:1928394` (1 mention)

### Terms the ontology service could not be reached for

5 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000750` (1 mention)
- `HP:0000047` (1 mention)
- `GO:0038202` (1 mention)
- `GO:0031932` (1 mention)
- `NCIT:C52006` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002720` (1 mention)
- `HP:0000348` (1 mention)
- `HP:0000518` (1 mention)
- `GO:0031931` (1 mention)
- `MONDO:0009026` (1 mention)
- `NCIT:C111066` (1 mention)

102 of 110 terms resolved to a current term; the rest could not be looked up either way.