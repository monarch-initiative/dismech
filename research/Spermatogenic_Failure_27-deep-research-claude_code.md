---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T00:41:05.525491'
end_time: '2026-12-23T00:46:07.499873'
duration_seconds: 301.97
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spermatogenic Failure 27
  mondo_id: MONDO:0054731
  category: Mendelian
  causal_genes: AK7
  omim_id: OMIM:617965
  synonyms: SPGF27; AK7-related multiple morphological abnormalities of the sperm
    flagella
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
  total_cost_usd: 0.9253637799999997
  session_id: 63acad81-a7a5-4002-bc55-86b80f19a782
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 67
  retrieval_calls: 65
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 3
  not_configured_terms:
  - OMIM:617965
  - DOID:0111928
  - ORPHA:276234
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spermatogenic Failure 27
- **MONDO ID:** MONDO:0054731 (if available)
- **Causal gene(s):** AK7
- **OMIM:** OMIM:617965
- **Synonyms:** SPGF27; AK7-related multiple morphological abnormalities of the sperm flagella
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spermatogenic Failure 27** covering all of the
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

I have the core papers and ontology IDs. Next I'm pulling the verbatim abstracts from Europe PMC, then I'll write the report.

# Spermatogenic Failure 27 (SPGF27; AK7-related MMAF): Research Report

**Scope.** This report covers the disease defined by **MONDO:0054731 (spermatogenic failure 27)** and OMIM:617965. Its causal gene is **AK7** (adenylate kinase 7; HGNC:20091 (AK7)). I did not research other "spermatogenic failure" entries.

**Limits of the sources.**
- **Abstract quotes.** PubMed abstract pages were blocked by a cookie wall, and the fetch tools would only return short excerpts of Europe PMC records.
- **Lorès 2018 (PMID 29365104).** I could not open the full text: the HAL copy was access-denied and the repository PDF had an expired certificate. Statements about this paper come from its PubMed and Europe PMC record summaries, the OMIM-derived definition on MedGen, and a search-result summary. They are not verbatim quotes from the paper.
- **Mouse paper.** Verbatim quotes are from the open-access full text of Fernandez-Gonzalez et al. (PMC2645528).
- **Databases not queried.** I did not query gnomAD, ClinVar or ClinGen directly. Where those data would belong, the section says so.

---

## 1. Disease Information

**Overview.** SPGF27 is an autosomal recessive form of primary male infertility caused by biallelic AK7 variants. It presents as **multiple morphological abnormalities of the sperm flagella (MMAF)** with asthenozoospermia. The OMIM-derived definition on MedGen says SPGF27 *"is characterized by infertility due to multiple morphologic abnormalities of the sperm flagella (MMAF)"* and that *"Spermatozoa in the ejaculate exhibit short, irregular, coiled, or absent flagella."* Electron microscopy shows *"loss of the central pair of microtubules, loss of the inner dynein arms"* and peripheral doublet disorganization (Lores et al., 2018) ([MedGen 1634748](https://www.ncbi.nlm.nih.gov/medgen/1634748)).

The first report found no respiratory or primary ciliary dyskinesia (PCD) features, despite AK7's expression in motile cilia. Its title states that L673P in AK7 *"leads to primary male infertility and multiple morphological anomalies of the flagella but not to primary ciliary dyskinesia"* (Lorès et al., Hum Mol Genet 2018;27(7):1196–1211, PMID 29365104, DOI 10.1093/hmg/ddy034).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0054731 (spermatogenic failure 27), confirmed in OLS |
| OMIM | 617965, labelled "?Spermatogenic failure 27" in LOVD ([LOVD](https://databases.lovd.nl/shared/diseases/06241)). The "?" indicates OMIM treats the gene–disease link as provisional. |
| Disease Ontology | DOID:0111928 ([DO](https://disease-ontology.org/term/DOID:0111928)) |
| MedGen / UMLS | MedGen 1634748; C4693784 |
| Orphanet | No SPGF27-specific code was shown on MedGen. The parent grouping "Non-syndromic male infertility due to sperm motility disorder" is ORPHA:276234 (per search summary; GeneCards links AK7 to it) ([GeneCards](https://www.genecards.org/card/AK7)) |
| ICD-10/ICD-11, MeSH | Nothing disease-specific was retrieved. Generic male infertility codes would apply, but I did not verify them. |

**Synonyms.** SPGF27; AK7-related MMAF; and, from the OMIM text, the older terms *"dysplasia of the fibrous sheath," "short tails," "stump tails"* ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1634748)).

**Type of evidence.** All information is at the level of individual case reports and families: about five families across four papers. No registries or electronic health record studies exist.

## 2. Etiology

- **Cause.** Biallelic (homozygous) loss-of-function or hypomorphic variants in AK7, located at 14q32.2. DO describes the cause as *"homozygous or compound heterozygous mutations in AK7"* ([DO](https://disease-ontology.org/term/DOID:0111928)).
- **Genetic risk.**
  - Consanguinity is common among reported families: consanguineous Pakistani families (PMID 39254435) and a consanguineous family (PMID 34854019, per record summary).
  - GenCC classifies the AK7 link as "supportive", autosomal recessive ([GenCC](https://search.thegencc.org/genes/HGNC:20091)).
- **Environmental risk, protective factors, gene–environment interactions.** None are documented. One AK7 patient showed *"severe oxidative stress and apoptosis"* in sperm (Chang et al. 2024, PMID 38492416, record summary). This was a downstream observation, not an environmental cause.
- **Modifier genes.** None identified. A hypothesis relevant to which tissues are affected: Lorès et al. suggested that *"more deleterious AK7 mutations might induce PCD"* in humans (search summary of PMID 29365104). This implies allele severity, rather than modifiers, may decide whether cilia are involved.

## 3. Phenotypes

All phenotypes are present from puberty onward (spermatogenesis-dependent) and are stable. They are typically recognised in adulthood during infertility work-up. No published frequencies exist beyond "all reported patients" in about five families.

| Phenotype | Type | HPO | Notes and evidence |
|---|---|---|---|
| Male infertility | Clinical sign | HP:0003251 (Male infertility) | All reported cases (PMIDs 29365104, 34854019, 38492416, 39254435) |
| Asthenozoospermia | Laboratory finding | HP:0012207 (Reduced sperm motility) | Listed on MedGen. Asthenoteratozoospermia in two siblings (PMID 38492416) |
| Teratozoospermia | Laboratory finding | HP:0012864 (Abnormal sperm morphology) | PMIDs 38492416, 34854019 |
| Absent flagella | Laboratory finding | HP:0032558 (Absent sperm flagella) | MedGen/OMIM; PMID 39254435 |
| Short flagella | Laboratory finding | HP:0032559 (Short sperm flagella) | MedGen/OMIM |
| Coiled flagella | Laboratory finding | HP:0032560 (Coiled sperm flagella) | MedGen/OMIM; PMID 39254435 ("coiled, bent, short, absent and irregular flagella") |
| Irregular-calibre flagella | Laboratory finding | HP:0033393 (Irregularly shaped sperm tail) | MedGen/OMIM ("irregular") |
| Loss of the axonemal central pair (9+0) | Ultrastructural finding | HP:0033525 (Absent sperm axoneme central pair complex) | MedGen; Lorès 2018 |
| Oligozoospermia | Laboratory finding | HP:0000798 (Oligozoospermia) | Only in the E616K family (oligoasthenoteratozoospermia, PMID 34854019). Variable. |
| Loss of inner dynein arms; disorganised peripheral doublets; abnormal mitochondrial sheath | Ultrastructural finding | No HPO term looked up | Lorès 2018 (via OMIM); Hussain 2025 (PMID 39254435); mitochondrial vacuolisation and multiple axonemes in single-tailed sperm (PMID 38492416) |

- **Not observed.** No respiratory, laterality or other PCD features were seen in the L673P siblings (PMID 29365104).
- **Quality of life.** No measured data exist. The impact is limited to infertility and its psychosocial burden. There are no systemic effects.

## 4. Genetic and Molecular Information

**Gene.** AK7, HGNC:20091 (AK7). Approved name "adenylate kinase 7"; aliases FAP75, CFAP75, FLJ32864; location 14q32.2; NCBI Gene 122481 ([HGNC](https://rest.genenames.org/fetch/symbol/AK7)).
- AK7 is an atypical adenylate kinase. The main mouse isoform has 723 amino acids, and human and mouse AK7 share 85% identity and 94% similarity ([PMC2645528](https://pmc.ncbi.nlm.nih.gov/articles/PMC2645528/)).
- The mouse paper's Discussion names a DPY-30 domain alongside the catalytic AK domain. This comes from a summary, not a verbatim quote.
- Molecular function: GO:0004017 (AMP kinase activity), which has "adenylate kinase activity" as an exact synonym.

**Reported pathogenic variants (all germline, homozygous)**

| Variant | Type | Family / origin | Protein effect | Source |
|---|---|---|---|---|
| c.2018T>G, p.(Leu673Pro) | Missense | Two siblings | AK7 lost in sperm, retained in airway cells | Lorès 2018, PMID 29365104 |
| NM_152327: c.1846G>A, p.(Glu616Lys) | Missense | Two brothers, consanguineous family | AK7 reduced in sperm | Xiang et al. 2022, J Assist Reprod Genet 39:261–266, PMID 34854019 |
| c.1153A>T, p.(Lys385*) | Nonsense | Two infertile siblings | *"practically complete absence"* of AK7 (immunoblot and immunofluorescence) | Chang et al. 2024, Reprod Biomed Online 48(5), PMID 38492416 |
| c.871-4 ACA>A | Splice-region | Consanguineous Pakistani families | AK7 absent in sperm by immunofluorescence | Hussain et al. 2025, Asian J Androl 27(2):189–195, PMID 39254435; commentary by Greither et al., PMID 39285691 |
| Unspecified AK7 variant(s) | Not stated | One or more men in a French MMAF cohort | Not stated | Ferreux et al. 2021, Hum Reprod 36(11):2848–2860, PMID 34529793 (record summary) |

- **ACMG classification, ClinVar status, gnomAD frequencies.** Not retrieved. The variants should be checked in ClinVar and gnomAD before curation.
- **Functional consequence.** Loss of function. Protein is absent or reduced in sperm in every family.
- **Tissue-specific instability.** For L673P, the mutant transcript was present in both sperm and airway cells, but protein was lost only in sperm (PMID 29365104 record).
- **Modifiers, epigenetics, chromosomal abnormalities.** None reported.
- **Unrelated AK7 PCD reports.** These concern PCD, not SPGF27. A frameshift, c.1214insT, was reported in a PCD/Kartagener cohort (Mata et al. 2012, PMID 22801010). Reduced airway AK7 expression in PCD correlated with ciliary beat frequency (Milara et al. 2010, PMID 20537283).

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. This is not applicable for a monogenic flagellar disorder, based on the available literature.

## 6. Mechanism and Pathophysiology

**Causal chain**

1. Biallelic AK7 loss-of-function or destabilising variants **lead to** absent or markedly reduced AK7 protein in germ cells and sperm. This is demonstrated in humans (PMIDs 29365104, 34854019, 38492416, 39254435).
2. Loss of AK7, an adenylate kinase (2 ADP ⇌ ATP + AMP; CHEBI:16761 (ADP), CHEBI:15422 (ATP), CHEBI:16027 (adenosine 5'-monophosphate)) and axonemal or ciliary protein (alias CFAP75), **is thought to result in** impaired local nucleotide homeostasis and/or loss of a structural axonemal partner during flagellum assembly. This step is *inferred*: no direct measurement of energetics in human sperm was retrieved.
   - A 2025 preprint (Zhao et al., PMID 40475651) uses AK7-deficient mouse cilia in describing radial spoke 3 as a *"metabolic and regulatory hub."* This suggests AK7 is linked to the radial spoke and central apparatus, but that is also inferred.
3. Defective axoneme assembly during spermiogenesis (GO:0007288 (sperm axoneme assembly); GO:0007286 (spermatid development)) **leads to** loss of the central pair (GO:1990716 (axonemal central apparatus)), loss of inner dynein arms (GO:0036156 (inner dynein arm)), disorganised doublets and abnormal mitochondrial sheath. This is shown by electron microscopy in humans (OMIM/Lorès 2018; PMID 39254435).
4. Structural disorganisation **results in** short, coiled, absent or irregular flagella, which is the MMAF phenotype (GO:0036126 (sperm flagellum)).
5. Defective flagella **lead to** loss of sperm motility (GO:0030317 (flagellated sperm motility)), which **results in** asthenoteratozoospermia and male infertility.
   - **Branch A:** in some patients, oxidative stress and apoptosis of sperm (PMID 38492416), and/or reduced sperm count (PMID 34854019), add to the phenotype.
   - **Branch B, motile cilia:** in human airway cells the L673P protein is retained, so PCD does not develop (PMID 29365104). Complete Ak7 loss in mice does cause PCD-like disease (see Section 15). Whether human null alleles cause respiratory disease is unresolved. The p.Lys385* and splice families were reported only as MMAF in their abstracts.

**Other mechanism categories**
- **Cell types:** CL:0000018 (spermatid) and CL:0000019 (sperm). Secondary relevance: CL:4030034 (respiratory tract multiciliated cell).
- **Centrioles.** In Xenopus multiciliated cells, AK7 depletion reduced cilia number, length and beat frequency, while overexpression increased centriole number (Sheridan et al., Dev Biol 2025;524:152–161, PMID 40381709). This points to a centriolar role, though its relevance to sperm is unknown.
- **Other categories.** No immune, metabolomic, transcriptomic, single-cell or CRISPR-screen data specific to SPGF27 were retrieved.
- **Expression changes in asthenospermia.** A Chinese-language study examined adenylate kinase family expression in asthenospermia (Wang HS et al., Zhonghua Nan Ke Xue 2019, PMID 32251557; title only).

## 7. Anatomical Structures Affected

- **Organ.** Primary: UBERON:0000473 (testis), where spermiogenesis takes place. Sperm pass through UBERON:0001301 (epididymis). No secondary organ involvement has been reported in humans.
- **Body system.** Male reproductive system.
- **Cell level.** CL:0000018 (spermatid) and CL:0000019 (sperm).
- **Subcellular level.** GO:0036126 (sperm flagellum), GO:1990716 (axonemal central apparatus), GO:0036156 (inner dynein arm), and the mitochondrial sheath of the midpiece (no GO term looked up).
- **Laterality.** Not applicable.

## 8. Temporal Development

- **Onset.** The defect is genetically present from conception but shows only once spermatogenesis begins at puberty. In practice it is diagnosed in adulthood during evaluation of primary infertility.
- **Course.** Chronic, lifelong and non-progressive as far as is known. No natural-history data, remissions or critical periods have been described.

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive (LOVD; GenCC).
- **Penetrance.** Appears complete in homozygous males: all reported affected brothers were infertile. Females have no reported phenotype. Sex-limited expression is expected because the phenotype is sperm-specific.
- **Expressivity.** Mildly variable. Oligozoospermia was present in only one family, and multiple axonemes and oxidative stress in another.
- **Consanguinity.** Common among families (Pakistani families in PMID 39254435; a consanguineous family in PMID 34854019).
- **Founder effects, carrier frequency, prevalence.** Unknown. No epidemiological data exist; fewer than about 10 families have been published.
- **Contribution to MMAF.** AK7 is a rare cause of MMAF. In a French cohort of 25 men with MMAF, 13 of 24 sequenced men had a genetic diagnosis across 8 genes, including AK7 (PMID 34529793, record summary).
- **Geographic distribution of reported families.** France (Lorès), China (Xiang; Chang), Pakistan (Hussain). The origins are inferred from author groups and titles; only Pakistan is stated explicitly.

## 10. Diagnostics

- **Semen analysis** (WHO criteria): asthenozoospermia and teratozoospermia, with Papanicolaou or similar morphology staining showing MMAF features.
- **Sperm transmission electron microscopy:** loss of the central pair, inner dynein arms, and doublet organisation.
- **Immunofluorescence or immunoblot of AK7 in sperm:** absent or reduced protein. This was used in all reports as functional confirmation.
- **Genetic testing.**
  - Whole-exome sequencing identified every reported variant.
  - MMAF or infertility gene panels should include AK7 together with DNAH1, CFAP43, CFAP44, CFAP69, DNAH8, TTC29, MAATS1 (FSIP2) and others (gene set per PMID 34529793).
  - Karyotyping, chromosomal microarray and Y-microdeletion testing belong to routine infertility work-up but do not diagnose SPGF27.
- **Differential diagnosis:**
  - MMAF caused by other genes (DNAH1, CFAP43/44, etc.). These are distinguished only by genetics.
  - PCD-associated asthenozoospermia. Distinguish by respiratory history, nasal nitric oxide and airway cilia studies.
  - Joubert syndrome 10. GeneCards lists it among AK7-associated conditions, but this is likely a database artefact and I did not verify it.
- **Screening.** No population screening exists. Cascade testing of brothers is reasonable; the reported families were sibling pairs.

## 11. Outcome and Prognosis

- **Survival.** Life expectancy is normal, and no disease-related mortality has been reported.
- **Morbidity.** Infertility is the only reported morbidity.
- **Assisted reproduction prognosis.**
  - In the E616K family, *"two cycles of ICSI"* gave *"unfavorable outcomes"* (PMID 34854019, record summary).
  - Across mixed-gene MMAF, ICSI fertilisation was 65.7% versus 66.0% in non-MMAF controls. Clinical pregnancy per embryo transfer was 23.3% versus 37.1%, and 7 of 20 couples had live births (11 babies) (Ferreux 2021, PMID 34529793, record summary). No AK7-specific breakdown was retrieved.
- **Prognostic biomarkers.** None established. The severity of sperm DNA damage or oxidative stress (PMID 38492416) might plausibly affect ICSI outcome, but this has not been shown.

## 12. Treatment

- **No disease-modifying therapy exists.**
- **ICSI (NCIT:C185482 (Intracytoplasmic Sperm Injection))** is the only route to biological paternity. Selecting viable immotile sperm, for example by hypo-osmotic swelling testing, is general MMAF practice; I did not find an AK7-specific source for it. Response rates are given in Section 11.
- **Genetic counselling (NCIT:C15240 (Genetic Counseling))** is recommended because of recessive inheritance and consanguinity.
- **Pharmacotherapy, gene therapy, cell therapy, RNA therapies.** None. I found no clinical trials. Pharmacogenomics is not applicable.

## 13. Prevention

- **Primary prevention.** Not applicable, apart from reproductive genetic counselling in consanguineous families.
- **Carrier and cascade testing.** Carrier testing of partners and relatives once a familial variant is known. Preimplantation genetic testing is possible, though there is no direct AK7-specific literature and no NCIT term was found for it.
- **Risk of transmission through ICSI.** All offspring of an affected man will be obligate heterozygous carriers. A son is at risk only if the partner also carries an AK7 variant.
- **Vaccination, behavioural or public-health measures.** Not applicable.

## 14. Other Species / Natural Disease

- **Orthologue.** Mouse Ak7 (NCBITaxon:10090 (Mus musculus)), with 85% identity to human (NCBITaxon:9606 (Homo sapiens)).
- **Naturally occurring disease.** No natural AK7 disease in animals was found; I did not query OMIA. AK7 appears incidentally in unrelated livestock and primate expression studies (PMIDs 38497118, 39569727).
- **Zoonotic potential.** Not applicable.

## 15. Model Organisms

**Mouse Ak7⁻/⁻** (Fernandez-Gonzalez et al., Am J Respir Cell Mol Biol 2009;40:305–313, PMID 18776131; [PMC2645528](https://pmc.ncbi.nlm.nih.gov/articles/PMC2645528/))

- **Allele.** A spontaneous transgene-insertion allele: *"arose serendipitously in the process of generating transgenic mice"*. *"the insertion event was associated with a deletion of a single T:A base pair within exon 4."*
- **PCD phenotype.**
  - *"The mutation is associated with hydrocephalus, abnormal spermatogenesis, mucus accumulation in paranasal passages."*
  - Ciliary beat frequency *"9.74 ± 0.46 Hz versus 16.74 ± 0.98 Hz"* (mutant versus wild type).
  - Central-pair defects in *"28.30 ± 4.17% in Ak7−/− versus 5.85 ± 2.07% in wild type"* airway axonemes.
  - *"Situs inversus and polycystic kidney disease were not detected."*
  - About half of homozygotes died between weeks 3 and 4.
- **Reproductive phenotype.**
  - *"almost complete absence of mature spermatids and spermatozoa in the seminiferous tubules"*
  - *"misshaped sperm heads, with absence of mature tail structures"*
  - *"Ak7−/− males surviving to sexual maturity were not able to produce pregnancies."*
  - *"abundant Ak7 mRNA was detected in the seminiferous tubules."*
- **Recapitulation and limitations.** The model reproduces male infertility, flagellar absence and central-pair loss. It is more severe than human SPGF27, with hydrocephalus, sinus disease and early death. It therefore models a complete loss of function closer to PCD than the human L673P hypomorph.

**Xenopus laevis multiciliated epidermis (morpholino or overexpression)** (PMID 40381709; preprint PMID 37546962)
- Models ciliary and centriolar functions of AK7. Not a sperm model.

**Mouse radial spoke 3 cryo-EM study using AK7-deficient cilia** (preprint PMID 40475651)
- A structural and mechanistic resource.

**Resources.** MGI lists OMIM:617965 ([MGI](https://informatics.jax.org/disease/OMIM:617965)). I found no IMPC or KOMP sperm-specific data.

---

## Key references (PMIDs retrieved this session)

- **29365104**: Lorès P et al., Hum Mol Genet 2018 (L673P; founding report). Corrigendum: 30517620.
- **34854019**: Xiang M et al., J Assist Reprod Genet 2022 (E616K).
- **38492416**: Chang T et al., Reprod Biomed Online 2024 (p.Lys385*).
- **39254435**: Hussain A et al., Asian J Androl 2025 (c.871-4 ACA>A). Related: 39285691.
- **34529793**: Ferreux L et al., Hum Reprod 2021 (MMAF cohort and ICSI).
- **18776131**: Fernandez-Gonzalez A et al., Am J Respir Cell Mol Biol 2009 (mouse model).
- **20537283**, **22801010**: Milara 2010 and Mata 2012 (AK7 in PCD).
- **40381709**: Sheridan J et al., Dev Biol 2025 (Xenopus centriole defects).
- **Reviews:** 31210147, 30867909, 39417902, 43099271.

**Gaps to fill before curation:**
- ClinVar and ACMG classifications and gnomAD allele frequencies for the four variants.
- Full-text semen parameters (percentages) from Lorès 2018 and Chang 2024.
- AK7-specific ICSI outcomes.
- Whether human AK7 null alleles cause any respiratory phenotype.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617965` (4 mentions)
- `DOID:0111928` (4 mentions)
- `ORPHA:276234` (1 mention)

29 of 33 terms resolved to a current term; the rest could not be looked up either way.