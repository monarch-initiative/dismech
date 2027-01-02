---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T16:55:04.098876'
end_time: '2026-12-30T17:04:42.493176'
duration_seconds: 578.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: X-Linked Severe Congenital Neutropenia
  mondo_id: MONDO:0010294
  category: Mendelian
  causal_genes: WAS
  omim_id: OMIM:300299
  synonyms: neutropenia, severe congenital, X-linked, X-linked recessive; severe congenital
    neutropenia, X-linked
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
  web_search_requests: 3
  num_turns: 29
  total_cost_usd: 1.9124723500000003
  session_id: b90f9132-643c-4eb2-ae2a-a33000e13699
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 228
  retrieval_calls: 223
  assistant_text_blocks: 1
citation_count: 47
reference_validation:
  total_references: 36
  verified: 35
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.028
  relevance_assessed: 35
  on_topic: 18
  unresolved_references:
  - PMID:35932529
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 68
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 60
  not_configured: 1
  not_configured_terms:
  - OMIM:300299
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** X-Linked Severe Congenital Neutropenia
- **MONDO ID:** MONDO:0010294 (if available)
- **Causal gene(s):** WAS
- **OMIM:** OMIM:300299
- **Synonyms:** neutropenia, severe congenital, X-linked, X-linked recessive; severe congenital neutropenia, X-linked
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **X-Linked Severe Congenital Neutropenia** covering all of the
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

# X-Linked Severe Congenital Neutropenia (MONDO:0010294; OMIM 300299): Disease Characteristics Report

**Scope.** X-linked severe congenital neutropenia, usually called X-linked neutropenia (XLN), is caused by germline **gain-of-function** variants in **WAS** (HGNC:12731), which encodes the Wiskott-Aldrich syndrome protein (WASp). It is allelic to, but mechanistically opposite from, Wiskott-Aldrich syndrome (WAS) and X-linked thrombocytopenia (XLT), which result from reduced WASp function. X-linked *SEPT6* neutropenia is a different disease and appears here only as a differential diagnosis.

**How to read the evidence**
- XLN is ultra-rare. Most data come from a few kindreds and case reports, so frequencies are unstable.
- Findings extrapolated from severe congenital neutropenia (SCN) in general are labelled **[SCN-general]**.
- Many papers were read as abstracts only.
- OMIM, Orphanet and the GeneReviews chapter body blocked retrieval. GeneReviews content comes from its PubMed abstract.
- Quotes are short fragments captured through a page-reading tool. Check them against the source before storing them as exact-match strings.

**Evidence tags:** [H] human clinical, [M] model organism, [V] in vitro, [C] computational.

---

## 1. Disease Information

**Overview.** XLN is an inborn error of myelopoiesis and immunity. Its main features are:
- congenital, often profound neutropenia
- variable monocytopenia
- maturation arrest of granulopoiesis at the promyelocyte stage
- mild lymphoid abnormalities
- a risk of myelodysplasia (MDS) and acute myeloid leukemia (AML)

UniProt describes promyelocyte-level arrest, absolute neutrophil counts below 0.5 × 10⁹/L and early severe bacterial infections ([UniProt P42768](https://rest.uniprot.org/uniprotkb/P42768.txt)). It was first defined in 2001 through a WAS L270P variant, "indicating that loss of WASP autoinhibition is a key event in XLN" [H, V] ([PMID 11242115](https://pubmed.ncbi.nlm.nih.gov/11242115/)). A 2018 study reclassified it as an *atypical* congenital neutropenia, because the few circulating neutrophils are hyperactive and still reach tissues [H, M] ([PMID 30124469](https://pubmed.ncbi.nlm.nih.gov/30124469/)).

**Identifiers** ([OLS4 MONDO record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0010294))

| Resource | ID |
|---|---|
| MONDO | MONDO:0010294 (X-linked severe congenital neutropenia) |
| OMIM (disease) | 300299 |
| OMIM (gene) | 300392 ([HGNC](https://rest.genenames.org/fetch/symbol/WAS)) |
| Orphanet | 86788 |
| MeSH | C564539 |
| DOID | 0112128 |
| GARD | 0003981 |
| UMLS / MedGen | C1845987 / 335314 |
| SNOMED CT | 718882006 |
| NANDO | 2200753 |
| ICD-10 / ICD-11 | Not retrieved |

**Synonyms:** SCNX; severe congenital neutropenia, X-linked; neutropenia, severe congenital, X-linked. The literature uses XLN.

**Data source type.** Disease-level resources (MONDO, HPO) rest largely on one family (PMID 11242115). The remaining evidence is individual patients and kindreds, not electronic health record or population data.

---

## 2. Etiology

**Primary cause.** Germline missense variants in the WASp GTPase-binding domain (GBD) that disrupt autoinhibition. No environmental or infectious cause was found.

**Genetic risk factors**
- Hemizygosity for an activating WAS variant is the causal factor.
- For malignant evolution, acquired *CSF3R* mutations and monosomy 7 were found in both reported L270P cases that progressed to MDS or AML [H] ([PMID 19794089](https://pubmed.ncbi.nlm.nih.gov/19794089/)).
- No germline modifier genes were found.

**Non-genetic risk factors**
- Male sex and a maternal family history, through X-linkage.
- G-CSF exposure is a *suspected* contributor to leukemic transformation. It is not proven in XLN. The authors of the L270P report advised that "G-CSF be used sparingly in XLN and restricted to infectious episodes" [H] ([Haematologica 2009](https://haematologica.org/article/view/5383)).

**Protective factors**
- No protective alleles or exposures were found.
- Tissue hyperactivity of WASp-mutant neutrophils may partly offset low counts (see Section 6).

**Gene-environment interactions.** No formal studies were found. Two plausible interactions are infection exposure, which determines clinical expression, and G-CSF acting on *CSF3R*-mutant clones. The second is inferred.

---

## 3. Phenotypes

HPO annotations for this disease come from six individuals in PMID 11242115 ([HPO annotation](https://ontology.jax.org/api/network/annotation/OMIM:300299)).

| Phenotype | HPO term | Frequency and data | Onset, severity, course |
|---|---|---|---|
| Neutropenia | HP:0001875 (Decreased total neutrophil count) | 6/6 (HPO); 15/18 in a literature review, range 0.1–1.0 × 10⁹/L | Congenital; often severe; lifelong; fluctuates |
| Recurrent bacterial infection | HP:0002718 (Recurrent bacterial infections) | 6/6 (HPO) | Early childhood; episodic; severity variable |
| Recurrent pneumonia | HP:0006532 (Recurrent pneumonia) | Among the most common infections; no percentage | Episodic |
| Recurrent otitis media | HP:0000403 (Recurrent otitis media) | Among the most common infections; no percentage | Childhood; episodic |
| Monocytopenia | HP:0012312 (Decreased total monocyte count) | 4/6 (HPO) | Persistence not reported |
| Promyelocyte-stage arrest | HP:0033607 (Bone marrow arrest at the promyelocytic stage) | Annotated without frequency | Laboratory finding |
| Reduced NK cells | HP:0040218 (Reduced total natural killer cell count) | Described as consistent in the I294T kindred | Laboratory finding |
| Low to low-normal IgA | HP:0002720 (Decreased circulating IgA concentration) | Consistent in the I294T kindred | Mild |
| Low to low-normal platelets | HP:0001873 (Thrombocytopenia) | Consistent in the I294T kindred | Usually mild |
| Large platelets | HP:0011877 (Increased mean platelet volume) | Two reports (I290T; I294T) | Contrasts with the small platelets of WAS/XLT |
| Lymphopenia | HP:0001888 (Decreased total lymphocyte count) | Seen in both patients of the 2006 series; normal in two L270P brothers | Mild; variable |
| Inverted CD4:CD8 ratio | HP:0033222 (Inverted CD4:CD8 ratio) | 6/6 in the L270P family; absent in the I294T kindred | Family-specific |
| Reduced memory B cells | HP:0030374 (Decreased memory B cell proportion) | Group finding, 6 patients studied | Laboratory finding |
| Myelodysplasia | HP:0002863 (Myelodysplasia) | Individual cases | Childhood to adult |
| Acute myeloid leukemia | HP:0004808 (Acute myeloid leukemia) | One detailed case | Adult |
| Cutaneous abscess | HP:0031292 (Cutaneous abscess) | Case reports | Episodic; may be sterile |
| Neutrophilic dermatosis | HP:0031234 (Neutrophilic infiltration of the skin) | One case, triggered by G-CSF | Treatment-related |
| Proteinuria, renal failure | HP:0000093 (Proteinuria); HP:0003774 (Stage 5 chronic kidney disease) | One family | Progressive |
| Eczema | HP:0000964 (Eczematoid dermatitis) | **0/6 (absent)** | Helps separate XLN from WAS |

**Sources**
- Literature review of 18 patients from 5 families: neutropenia in 15 of 18, normal counts in 3, with pneumonia and otitis media the most common infections [H] ([PMID 31352750](https://pubmed.ncbi.nlm.nih.gov/31352750/)).
- I294T kindred (10 affected males, 8 carriers): "low-normal IgA levels, low to low-normal platelet counts and reduced natural killer (NK)-cell counts" [H] ([PMID 19006568](https://pubmed.ncbi.nlm.nih.gov/19006568/)).
- Series of two patients with reduced lymphoid and NK cells [H] ([PMID 16804117](https://pubmed.ncbi.nlm.nih.gov/16804117/)).
- Normal absolute lymphocyte counts in two L270P brothers [H] ([JCI 2018](https://www.jci.org/articles/view/64772)).
- Memory B-cell data [H] ([PMID 34384840](https://pubmed.ncbi.nlm.nih.gov/34384840/)).
- Macrothrombocytopenia [H] ([PMID 29991546](https://pubmed.ncbi.nlm.nih.gov/29991546/); [PMID 35404999](https://pubmed.ncbi.nlm.nih.gov/35404999/)).
- Sterile abscesses and G-CSF-triggered dermatosis [H] ([PMID 32202653](https://pubmed.ncbi.nlm.nih.gov/32202653/)).

**Key clinical point.** Neutrophil count predicts infection severity poorly. The 2019 review found that neutropenia is prominent but does not necessarily correlate with infection severity (PMID 31352750). The I294T kindred had mild, variable infections despite profound neutropenia (PMID 19006568).

**Quality of life.** No XLN-specific EQ-5D, SF-36 or PROMIS data were found. Likely burdens are recurrent infections, hospitalization, injections and marrow surveillance (inferred).

---

## 4. Genetic and Molecular Information

**Gene.** WAS, HGNC:12731, "WASP actin nucleation promoting factor", Xp11.23, NCBI Gene 7454, RefSeq NM_000377, UniProt P42768, 502 amino acids ([HGNC](https://rest.genenames.org/fetch/symbol/WAS); [UniProt](https://rest.uniprot.org/uniprotkb/P42768.txt)).

**Reported activating variants** (ClinVar records from [NCBI ClinVar E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=11125,992234,29967,1018255,29966))

| Protein | cDNA (NM_000377.3) | ClinVar classification | Notes |
|---|---|---|---|
| p.Leu270Pro | c.809T>C | Pathogenic/Likely pathogenic, VCV000011125 | Original family; MDS and AML cases |
| p.Phe271Ser | Not found in ClinVar | None | Constitutively open and active in vitro |
| p.Ser272Pro | c.814T>C | Likely pathogenic, VCV000029966 | See numbering note |
| p.Ile290Thr | c.869T>C | Likely pathogenic, VCV000992234 | Also reported with macrothrombocytopenia |
| p.Ile294Thr | c.881T>C | Pathogenic/Likely pathogenic, VCV000029967 | Largest kindred; MDS; one renal family |
| p.Ser271Phe | Not found in ClinVar | None | Reported as novel in 2022 |
| p.Arg268Trp | c.802C>T | **Uncertain significance**, VCV001018255 | **Disputed; see below** |

- **R268W should not be curated as an established XLN variant.** It was reported in an XLN B-cell study (PMID 34384840). A December 2026 biochemical study found it behaved like wild-type WASp, whereas L270P, F271S, S272P, I290T and I294T were open and highly active without Cdc42 [V] ([PMID 43254318](https://pubmed.ncbi.nlm.nih.gov/43254318/)). It is also present in gnomAD at about 0.00002–0.00004.
- **Numbering discrepancies.**
  - The 2006 abstract reports "Ser270Pro" (PMID 16804117), but residue 270 is leucine in UniProt P42768. Later work and ClinVar use S272P. These are probably the same variant (my inference).
  - Older papers give L270P as g.810T>C and I294T as c.882T>C. Current HGVS nomenclature is c.809T>C and c.881T>C.

**Variant characteristics**
- **Type:** missense, clustered in the GBD (residues 270–294 for the validated variants). Truncating, splice and other loss-of-function WAS variants cause WAS or XLT, not XLN. ClinVar submissions often list all three conditions for one variant, so a ClinVar condition label alone does not establish XLN.
- **Consequence:** gain of function through loss of autoinhibition. WASp is expressed, not absent. Two patients had WASp-positive lymphocytes of 97.7% and 92% (PMID 31352750).
- **Population frequency:** ClinVar listed no gnomAD frequency for L270P, S272P, I290T or I294T. gnomAD was not queried directly.
- **Origin:** germline in XLN. *Somatic* activating WASP mutations occur in juvenile myelomonocytic leukemia: a major clone in one of two twins at relapse, and minor clones in 2 of 46 sporadic patients [H] ([PMID 29316027](https://pubmed.ncbi.nlm.nih.gov/29316027/)).

**Modifier genes.** None established. *CSF3R* changes are acquired, not inherited.

**Epigenetics.** No methylation or histone study in XLN was found. Altered nuclear WASp activity is covered in Section 6.

**Chromosomal abnormalities.** Acquired monosomy 7 accompanied both L270P transformations (PMID 19794089). No constitutional chromosomal abnormality is known to cause XLN.

---

## 5. Environmental Information

- **Environmental, toxic and lifestyle factors:** no evidence of a causal role was found.
- **Infectious agents:** these are consequences, not causes. One L270P patient had staphylococcal skin infections, bronchitis, pulmonary tuberculosis and peritonitis. Another had a staphylococcal thigh abscess, herpes labialis and anal fistulas [H] ([Haematologica 2009](https://haematologica.org/article/view/5383)).

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. A germline missense variant in the WAS GBD **disrupts** the contact between the GBD and the C-terminal region that normally keeps WASp autoinhibited. *Demonstrated [V, C].*
2. Loss of autoinhibition **results in** constitutively open WASp that no longer needs Cdc42 for activation. *Demonstrated [V].*
3. Open WASp **leads to** excessive, mislocalized Arp2/3-dependent actin polymerization and raised cytoplasmic F-actin. *Demonstrated [V].*
4. The mechanism then **branches**:
   - **Branch A, failed myelopoiesis**
     - 4a. Excess F-actin **increases** cytoplasmic viscosity and **slows** every mitotic phase, overloading Aurora B error correction. *Demonstrated in cell models [V].*
     - 5a. Defective mitosis **causes** aborted cytokinesis, binucleation, micronuclei and apoptosis. *Demonstrated [V].*
     - 6a. Loss of dividing progenitors **results in** promyelocyte-stage arrest and neutropenia. *Link to patient marrow is inferred, supported by patient progenitor cultures.*
     - 7a. Neutropenia **leads to** recurrent bacterial infection. *Clinically observed, but count and severity correlate poorly.*
   - **Branch B, genomic instability**
     - 5b. Chromosome mis-segregation **promotes** genomic instability. *Demonstrated in cells and mouse lymphocytes.*
     - 6b. Instability, with acquired *CSF3R* mutation and monosomy 7, **contributes to** MDS and AML. *Inferred from human cases.*
   - **Branch C, hyperactive mature neutrophils**
     - 4c. Open WASp with Tyr293 phosphorylation at the plasma membrane **increases** actin dynamics and tissue migration. *Demonstrated [H, M].*
     - 5c. Enhanced tissue entry **partly compensates** for low blood counts, and may explain mild infections. *Inferred.*
   - **Branch D, lymphoid effects**
     - 4d. Overactive WASp **impairs** B-cell proliferation and class switching and **alters** NK and T-cell function. *Demonstrated [H, M].*
     - 5d. This **results in** low memory B cells and low-normal IgA. *Supported by patient data.*

### Supporting detail

**Autoinhibition and protein structure**
- In normal WASp, "Activation relieves an autoinhibitory contact between the GTPase-binding domain and the" C-terminal region, and Cdc42 binding triggers a dramatic conformational change [V] ([PMID 10724160](https://pubmed.ncbi.nlm.nih.gov/10724160/)).
- Molecular dynamics of L270P predicted greater flexibility, fewer internal hydrogen bonds and higher Cdc42 affinity [C] ([PMID 26457828](https://pubmed.ncbi.nlm.nih.gov/26457828/)).

**Mitosis and cytokinesis**
- I294T expression increased apoptosis, delayed prometaphase-to-anaphase transition and produced micronuclei: "Cells became binucleated, suggesting a failure of cytokinesis" [V] ([PMID 17724125](https://pubmed.ncbi.nlm.nih.gov/17724125/)).
- Arp2/3 inhibition experiments tied the defect to excess F-actin. Aurora overexpression reduced the abnormalities [V] ([PMID 22972986](https://pubmed.ncbi.nlm.nih.gov/22972986/)).
- Patient marrow progenitor cultures showed profoundly reduced neutrophil output and increased apoptosis [H, V] (PMID 16804117).

**Neutrophil function**
- Two L270P brothers had granulocytes 24-fold below controls, yet normal salivary neutrophil numbers. Surface gp91phox was 4- to 6-fold higher [H] ([JCI 2018](https://www.jci.org/articles/view/64772)).
- WASp was less dependent on PI3K signalling (PMID 30124469). This paper has a 2021 erratum whose content was not retrieved.

**Nuclear and transcriptional effects**
- L270P, S272P and I294T were hyperphosphorylated by Src-family kinases and favored nuclear localization.
- L270P changed expression of the G-CSF receptor, *Runx1* and *PTPRC* in K562 cells [V] ([PMID 24402308](https://pubmed.ncbi.nlm.nih.gov/24402308/)). This is the main transcriptomic dataset found.

**Lymphoid cells**
- B cells: fewer IgA+ and memory B cells with poor proliferation in patients. Immunized mice had a 2-fold drop in splenic germinal center B cells but more plasma cells [H, M] (PMID 34384840).
- Cytotoxic cells: reduced numbers in two L270P patients, but higher granzyme B, degranulation and IFN-γ [H, M] ([PMID 33621210](https://pubmed.ncbi.nlm.nih.gov/33621210/)).
- Regulatory T cells: XLN mouse thymocytes differentiated efficiently into Foxp3+ cells [M] ([PMID 38356202](https://pubmed.ncbi.nlm.nih.gov/38356202/)).

**Conflicting mouse evidence.** An I292T knock-in had *raised* marrow neutrophils, impaired transmigration and reduced NF-κB and TP53 signalling [M] ([PMID 35932529](https://pubmed.ncbi.nlm.nih.gov/35932529/)). The L272P and I296T models showed *increased* tissue migration. This is unresolved.

**Not available.** No XLN-specific metabolomic, lipidomic, spatial, single-cell or CRISPR-screen dataset was found, and no primary metabolic defect is described.

### Suggested ontology terms

- **GO processes:** GO:0034314 (Arp2/3 complex-mediated actin nucleation); GO:0030041 (actin filament polymerization); GO:0000281 (mitotic cytokinesis); GO:0007059 (chromosome segregation); GO:0030851 (granulocyte differentiation); GO:0033028 (myeloid cell apoptotic process); GO:0030593 (neutrophil chemotaxis); GO:0045190 (isotype switching)
- **Cell types:** CL:0000836 (promyelocyte); CL:0000775 (neutrophil); CL:0000557 (granulocyte monocyte progenitor cell); CL:0000576 (monocyte); CL:0000623 (natural killer cell); CL:0000236 (B cell); CL:0000787 (memory B cell); CL:0000625 (CD8-positive, alpha-beta T cell); CL:0000815 (regulatory T cell)

---

## 7. Anatomical Structures Affected

| Level | Structure | Involvement |
|---|---|---|
| Primary organ | UBERON:0002371 (bone marrow) | Failed granulopoiesis; site of MDS/AML |
| Primary tissue | UBERON:0000178 (blood) | Neutropenia, monocytopenia, lymphoid changes |
| Secondary | UBERON:0002048 (lung) | Pneumonia, bronchitis |
| Secondary | UBERON:0002097 (skin of body) | Abscesses, neutrophilic dermatosis |
| Secondary, one family | Kidney; CL:0000653 (podocyte) | Proteinuria, glomerular lesions |
| Model data | UBERON:0002106 (spleen); UBERON:0002370 (thymus) | Germinal center and Treg changes in mice |

**Subcellular:** GO:0015629 (actin cytoskeleton); GO:0005634 (nucleus); GO:0032154 (cleavage furrow); GO:0051233 (spindle midzone); GO:0002102 (podosome). Podosomes were larger in L272P mouse dendritic cells [M] ([PMID 34431547](https://pubmed.ncbi.nlm.nih.gov/34431547/)).

**Lateralization:** not applicable (systemic hematopoietic disease).

---

## 8. Temporal Development

- **Onset:** congenital in 6/6 annotated individuals (HPO). One patient presented at 42 days with fever and neutropenia of 0.5 × 10⁹/L (PMID 31352750).
- **Recognition can be late.** Examples include an incidental finding at 16 (PMID 29991546), neutropenia first diagnosed at 27 (Haematologica 2009), and a genetic diagnosis at 36 in someone symptomatic by 13 (PMID 32202653).
- **Course:** chronic and lifelong, with episodic infections and fluctuating counts. No formal staging exists.
- **Malignant evolution:** in the L270P family, MDS was diagnosed at 65 in one man. In another, monosomy 7 first appeared at 31, disappeared, returned at 37, and refractory AML followed about a year later (Haematologica 2009).
- **Remission:** spontaneous resolution of the germline disease was not reported.
- **Critical periods:** infancy (infection before diagnosis), and any period of clonal evolution. The *CSF3R* mutation preceded leukemia by about 21 months in one patient, which suggests a possible detection window.

---

## 9. Inheritance and Population

**Epidemiology**
- No prevalence or incidence figure for XLN was retrieved.
- SCN overall is estimated at 1 in 200,000 **[SCN-general]** ([MedlinePlus](https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/)).
- WAS variants are a very small share. In 73 SCN patients sequenced for several genes, only 1 had a WAS mutation (about 1.4%, my calculation) [H] ([PMID 19775295](https://pubmed.ncbi.nlm.nih.gov/19775295/)).
- In 14 young males with SCN and normal *ELA2*, 2 had activating WAS variants (PMID 16804117). Yield is therefore higher in *ELANE*-negative males, though the sample is small.
- A review covering 2000–2018 found 18 patients from 5 families, 4 Western and 1 Japanese (PMID 31352750). Later reports add families from China and elsewhere.

**Inheritance:** HP:0001419 (X-linked recessive inheritance). Carrier mothers have a 50% chance of transmitting the variant in each pregnancy. Affected males transmit it to all daughters and no sons ([GeneReviews abstract, PMID 20301357](https://pubmed.ncbi.nlm.nih.gov/20301357/)).

**Females can be affected.**
- Carriers in the I294T kindred had a variable, attenuated phenotype (PMID 19006568).
- In a second I294T family, a heterozygous woman had counts of 0.15–1.5 × 10⁹/L, and the pedigree looked dominant [H] ([PMC9631694](https://pmc.ncbi.nlm.nih.gov/articles/PMC9631694/)).

**Penetrance and expressivity.** Neutropenia is highly but not completely penetrant: 3 of 18 reviewed patients had normal counts. Expressivity is variable even for the same variant. I294T has been linked to mild infection, to myelodysplasia and to renal disease in different families.

**Not reported:** anticipation, germline mosaicism, founder variants, carrier frequency, ethnic predilection. Consanguinity is not expected to matter for an X-linked trait.

**Sex ratio:** strongly male-predominant by mechanism; no numerical ratio was found.

---

## 10. Diagnostics

**Laboratory findings**
- Serial blood counts with differential, looking for neutropenia, monocytopenia and platelet count and size.
- Severe neutropenia is an absolute count below 0.5 × 10⁹/L, and moderate is 0.5–1.0 × 10⁹/L ([European guideline 2023, PMID 37008163](https://pubmed.ncbi.nlm.nih.gov/37008163/)).
- Lymphocyte subsets including NK cells, plus immunoglobulins with attention to IgA.
- **Normal WASp expression by flow cytometry does not exclude XLN**, because the mutant protein is present (PMID 31352750).

**Bone marrow** (NCIT:C15193 (Bone Marrow Biopsy)). Expect promyelocyte arrest, HP:0033607 (Bone marrow arrest at the promyelocytic stage). Assess dysplasia and cytogenetics, especially chromosome 7. The European guideline lists "WAS gain of function" as X-linked with "Maturation delay, monocytopenia."

**Genetic testing** (NCIT:C15709 (Genetic Testing))

| Method | Role |
|---|---|
| Congenital neutropenia gene panel including WAS | Preferred first test (my recommendation, in line with the guideline's emphasis on genetic analysis) |
| Whole exome sequencing | Useful in atypical cases; made the diagnosis in PMID 32202653 and PMID 35404999 |
| Single-gene or targeted WAS testing | Suitable for a known family variant |
| Karyotype and FISH | For acquired monosomy 7, not for the germline diagnosis |
| *CSF3R* and *RUNX1* sequencing | Monitoring for clonal evolution |
| Microarray, mitochondrial, repeat-expansion testing | Not indicated for this mechanism |

The 2019 authors advise that "Gene sequencing should be considered for the male patients with persistent neutropenia." A 2006 series advised screening males with myelodysplasia and immune dysfunction (PMID 16804117).

**Functional confirmation.** For novel GBD variants, native mass spectrometry and pyrene-actin assays without Cdc42 separate gain-of-function from benign variants [V] (PMID 43254318). These are research tools.

**Clinical criteria.** No XLN-specific criteria were found. The GeneReviews criteria focus on thrombocytopenia with small platelets, which fits WAS/XLT better than XLN.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:0010518 (Wiskott-Aldrich syndrome) | Small platelets, eczema, bleeding, autoimmunity; WASp loss of function |
| MONDO:0010743 (thrombocytopenia 1) | Small platelets and thrombocytopenia dominate |
| *ELANE*-related SCN | Autosomal dominant; about half of SCN cases |
| *HAX1*-related SCN (Kostmann) | Autosomal recessive; some patients have neurological features |
| *SEPT6*-related neutropenia | X-linked, with dysmyelopoiesis and tetraploid myeloid precursors ([PMID 34677878](https://pubmed.ncbi.nlm.nih.gov/34677878/)) |
| *MYH9*-related disease | Macrothrombocytopenia with renal disease; I294T can mimic it (PMID 35404999) |

**Screening.** No newborn screening program specific to XLN was identified. T-cell receptor excision circle screening is not expected to detect it reliably (inferred). Cascade testing of relatives is appropriate once the family variant is known.

---

## 11. Outcome and Prognosis

**XLN-specific**
- No survival curve or life-expectancy estimate exists in the retrieved literature.
- Long survival is possible. An affected I294T heterozygous woman died at 89 of pleural tuberculosis (PMC9631694), and an L270P man died at 68 of an unrelated cause, three years after MDS was diagnosed (Haematologica 2009).
- **MDS/AML:** two cases in the L270P kindred, which had 5 affected males when first described. None were found in the 10 affected males of the I294T kindred. However, a separate I294T patient presented with myelodysplasia (PMID 16804117), so I294T should not be treated as leukemia-safe.

**[SCN-general] Registry figures for patients on long-term G-CSF.** These cohorts were not analysed by WAS status, so apply them to XLN with caution.

| Outcome | Figure | Source |
|---|---|---|
| Sepsis mortality | 0.9% per year; 8% cumulative at 10 years | [PMID 16497969](https://pubmed.ncbi.nlm.nih.gov/16497969/) |
| MDS/AML cumulative incidence | 21% at 10 years | PMID 16497969 |
| MDS/AML in poor G-CSF responders | 40% at 10 years (vs 11% in good responders) | PMID 16497969 |
| Long-term MDS/AML hazard | Plateau of 2.3% per year after 10 years (updated analysis) | [PMID 20456363](https://pubmed.ncbi.nlm.nih.gov/20456363/) |
| MDS/leukemia, French registry | 2.7% at 10 years; 8.1% at 20 years | [PMID 15642668](https://pubmed.ncbi.nlm.nih.gov/15642668/) |

**Complications:** pneumonia, otitis, skin and perianal infection, MDS/AML, and in one family, kidney failure requiring dialysis or transplantation.

**Prognostic factors.** Monosomy 7 and *CSF3R* mutation are adverse signs in XLN, based on two cases. G-CSF dose requirement is prognostic in SCN generally. Neutrophil count alone is a weak predictor of infection.

---

## 12. Treatment

No randomized or XLN-specific therapeutic trial was found. Management follows SCN practice, modified by case-level XLN evidence.

| Treatment | NCIT / CHEBI term | Evidence and comments |
|---|---|---|
| G-CSF (filgrastim) | NCIT:C1474 (Filgrastim); CHEBI:749461 (filgrastim) | Standard pharmacotherapy; stimulates granulopoiesis. Use the minimum effective exposure in XLN |
| Prompt empiric antibiotics | NCIT:C15620 (Antibiotic Therapy) | GeneReviews advises parenteral antibiotics and a source search for infection |
| Allogeneic HSCT | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | Potentially curative; no XLN-specific outcomes found |
| MDS/AML therapy | NCIT:C981 (Decitabine); CHEBI:50131 (5-aza-2'-deoxycytidine) | One patient had stable remission after four courses |
| Mavorixafor | NCIT:C126660 (Mavorixafor) | Investigational for chronic neutropenia |

**G-CSF**
- GeneReviews lists G-CSF, routine non-live immunizations, prompt infection treatment and specialist care of MDS/AML as XLN management (PMID 20301357).
- The European panel recommends G-CSF in severe congenital neutropenia, particularly with recurrent or severe infection ([PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)). It favors a patient-centred approach "rather than a numerical correction of the absolute neutrophil count."
- XLN authors go further and suggest limiting G-CSF to infectious episodes. This rests on two transformed cases and is expert opinion. It has some biological support, since XLN neutrophils are functional in tissue.
- Doses used in the L270P cases were 0.3 mg/day, and 0.3 mg three times weekly.
- XLN-specific adverse event: neutrophilic dermatosis in one patient (PMID 32202653).

**HSCT [SCN-general].** In 136 SCN patients transplanted from 1990 to 2012, 3-year overall survival was 82%, transplant-related mortality 17% and graft failure 10%. Outcomes were better under age 10 and with matched donors ([PMID 26185129](https://pubmed.ncbi.nlm.nih.gov/26185129/)). HSCT is "clearly indicated" when G-CSF fails ([PMID 43171200](https://pubmed.ncbi.nlm.nih.gov/43171200/)). Reasonable XLN triggers are G-CSF failure, MDS/AML or high-risk clonal evolution (inferred).

**Gene therapy.** None was found for XLN. Gene-addition therapy developed for WAS replaces missing protein. It would not be expected to correct a constitutively active protein, so gene editing or allele silencing is the more logical strategy (inferred). For congenital neutropenia generally, gene therapy remains preclinical (PMID 43171200).

**Trials**
- [NCT06056297](https://clinicaltrials.gov/study/NCT06056297): phase 3, mavorixafor versus placebo, listed as recruiting. Its congenital neutropenia examples **include WAS**. Entry needs a count below 1,000/µL and at least two qualifying infections in 12 months. Immune-dysregulation exclusions may apply.
- [NCT04154488](https://clinicaltrials.gov/study/NCT04154488): phase 1/2, mavorixafor in congenital and chronic idiopathic neutropenia, completed.
- Empagliflozin (NCIT:C158136 (Empagliflozin)) is being studied for *G6PC3* deficiency and has no rationale in XLN.

**Not applicable or not found:** RNA therapies, WASp or Arp2/3 inhibitors in clinical use, pharmacogenomic guidance, disease-specific surgery or rehabilitation.

**Suggested pragmatic approach (synthesis, not a published algorithm)**
1. Confirm an activating GBD variant.
2. Base treatment on infections, not count alone.
3. Use the lowest effective G-CSF exposure, or intermittent dosing.
4. Monitor marrow and clonal markers.
5. Refer early for HSCT if G-CSF fails or a high-risk clone emerges.

---

## 13. Prevention

- **Primary prevention:** not possible for the germline disease beyond reproductive options. Carrier testing, prenatal testing and preimplantation testing are available once the family variant is known (PMID 20301357).
- **Counseling:** NCIT:C15240 (Genetic Counseling). Tell carrier females that they may themselves be neutropenic.
- **Secondary prevention:** evaluate at-risk newborn males early, and test relatives before stem cell donation (PMID 20301357).
- **Tertiary prevention, malignancy [SCN-general]:** a 2017 review recommends yearly marrow examination with cytogenetics for monosomy 7 and trisomy 21 ([PMID 28593997](https://pubmed.ncbi.nlm.nih.gov/28593997/)).
- **Immunization:** NCIT:C15346 (Vaccination). GeneReviews recommends routine non-live vaccines. Decide on live vaccines with an immunologist, given the lymphoid abnormalities.
- **Antibiotic prophylaxis:** NCIT:C51993 (Antibiotic Prophylaxis). The 2025 European guideline appears to advise against routine use in neutropenia. I could read that section only as a machine summary, so check it before relying on it.
- **Precautions:** GeneReviews advises avoiding platelet-inhibiting drugs, and circumcision in at-risk newborns *with thrombocytopenia*. This applies mainly to WAS/XLT.
- **Public health and environmental measures:** not applicable beyond general infection control.

---

## 14. Other Species and Natural Disease

- **Natural disease:** no naturally occurring activating WAS neutropenia in animals was found. The OMIA search was inconclusive because its filter did not work, so this is not a confirmed negative.
- **Related canine disease:** cyclic neutropenia occurs in dogs but involves neutrophil elastase processing, not WAS ([PMID 12897784](https://pubmed.ncbi.nlm.nih.gov/12897784/)).
- **Orthologs** ([NCBI Gene](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&retmode=json&id=22376,335158,491867)):

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | *Was*, X chromosome | 22376 |
| NCBITaxon:7955 (Danio rerio) | *wasb*, chromosome 8 | 335158 |
| Dog | *WAS*, X chromosome | 491867 |

- **Conservation:** the GBD is 100% identical between mouse and human (JCI 2018).
- **Zoonotic transmission:** not applicable.

---

## 15. Model Organisms

| Model | Findings | Recapitulation |
|---|---|---|
| Mouse knock-in L272P (human L270P) and I296T (human I294T) | Hyperactive neutrophils, raised F-actin, more tissue migration; **normal neutrophil counts** in blood, marrow and spleen (PMID 30124469) | Partial: function yes, neutropenia no |
| Mouse knock-in I292T | No neutropenia; raised marrow neutrophils; extramedullary hematopoiesis (PMID 35932529) | Partial |
| XLN-WASP mice, lymphocyte study | Raised F-actin, poor B-cell proliferation, modest apoptosis and genomic instability ([PMID 20513746](https://pubmed.ncbi.nlm.nih.gov/20513746/)) | Models lymphoid features |
| L272P mice, tumor study | Reduced B16 melanoma growth; stronger rejection of MHC-I-deficient cells (PMID 33621210) | Models cytotoxic cell changes |
| Zebrafish, WASp-null with human transgenes | Constitutively active WASp expressed in leukocytes to assess neutrophil generation, wound chemotaxis and phagocytosis ([PMID 23868979](https://pubmed.ncbi.nlm.nih.gov/23868979/)) | Live imaging of leukocyte behavior |
| Human cells expressing I294T or L270P | Mitotic failure, F-actin excess, transcriptional change (PMIDs 17724125, 22972986, 24402308) | Models the cell-division defect |

**Main limitation.** No mouse model reproduces the defining human feature, neutropenia. They suit studies of neutrophil and lymphocyte function better than studies of myeloid arrest or G-CSF response. No patient-derived iPSC or organoid model of XLN was found.

---

## Gaps and Curation Cautions

1. **Frequencies.** HPO frequencies derive from one six-person family. Record them as counts (e.g., 6/6), not as population rates.
2. **CD4:CD8 inversion** is family-specific and absent from the largest kindred. Do not curate it as a core feature.
3. **R268W** is disputed. Prefer L270P, F271S, S272P, I290T and I294T as validated activating variants.
4. **Renal disease** rests on one family. A second genetic cause remains possible, although *MYH9*, *TUBB1* and *ACTN1* were negative.
5. **Leukemia risk** in XLN cannot be quantified from current data. SCN-wide figures should not be entered as XLN rates.
6. **Transplant and gene therapy outcomes** specific to XLN were not found.
7. **Not retrieved:** ICD codes, OMIM and Orphanet text, direct gnomAD data, and full text of several key papers (PMIDs 11242115, 16804117, 19006568).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 35 |
| On topic | 18 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:35932529` (4 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 60 |
| Terms named correctly | 60 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:300299` (2 mentions)

68 of 70 terms resolved to a current term; the rest could not be looked up either way.