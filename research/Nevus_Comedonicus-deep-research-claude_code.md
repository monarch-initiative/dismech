---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T04:18:12.341998'
end_time: '2026-12-10T04:25:13.340856'
duration_seconds: 421.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nevus Comedonicus Syndrome
  mondo_id: MONDO:0014873
  category: Genetic
  causal_genes: NEK9
  omim_id: OMIM:617025
  synonyms: nevus comedonicus, somatic; Nevus comedonicus; acne Nevus; acneiform Nevus;
    comedo Nevus; pilosebaceous nevoid disorder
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
  web_search_requests: 11
  num_turns: 23
  total_cost_usd: 1.275577845
  session_id: 7de42d1b-5f0e-4d03-aa87-134570a67bf7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 142
  retrieval_calls: 140
  assistant_text_blocks: 1
citation_count: 6
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 52
  not_configured: 3
  not_configured_terms:
  - OMIM:617025
  - ORPHA:64754
  - MGI:2387995
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nevus Comedonicus Syndrome
- **MONDO ID:** MONDO:0014873 (if available)
- **Causal gene(s):** NEK9
- **OMIM:** OMIM:617025
- **Synonyms:** nevus comedonicus, somatic; Nevus comedonicus; acne Nevus; acneiform Nevus; comedo Nevus; pilosebaceous nevoid disorder
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nevus Comedonicus Syndrome** covering all of the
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

**Nevus Comedonicus Syndrome (MONDO:0014873): research report**

**How I read the request:** this report covers MONDO:0014873 (nevus comedonicus syndrome) / OMIM:617025. The causal gene is **NEK9**, HGNC:18591 (NIMA related kinase 9), at 14q24.3; its gene MIM number is 609798. It covers isolated nevus comedonicus (NC) and NC syndrome (NCS, meaning NC plus ocular, skeletal or CNS findings) as one mosaic spectrum. Where the literature lumps or splits differently, that is flagged rather than settled.

**How the evidence was gathered and where it is thin:**
- OMIM:617025 itself returned HTTP 403, so nothing below is quoted from OMIM.
- PubMed pages were blocked by a bot check. Abstracts were retrieved through Europe PMC and PMC instead.
- Several key letters (Carmignac 2021, Juratli 2022) have no abstract and their full text could not be retrieved, so their variant details are **not reported**.
- Quotes are exact unless marked as paraphrase. Because of fetch-tool limits, many abstract quotes are short fragments.

---

## 1. Disease information

**Overview.** NC is a mosaic developmental anomaly of the pilosebaceous unit. It presents as grouped or linear dilated follicular openings filled with keratin plugs (comedones). NCS adds extracutaneous anomalies.
- Primary literature (Sheppard et al. 2020, PMID 31961058) describes NCS as "a rare epidermal nevus syndrome … characterized by ocular, skeletal, and central nervous system anomalies."
- The 2013 review by Tchernev et al. (PMID 23888253) states: "NC is a rare epidermal nevus type."
- The cause was established by Levinsohn et al. 2016 (PMID 27153399; DOI 10.1016/j.ajhg.2016.03.019). Torchia's 2021 systematic review (PMID 33481271) summarises it: "The cause of NC syndrome has been recently proven to be a gain-of-function, mosaic postzygotic mutation of the NEK9 gene."

**Identifiers.** All of the following come from the MONDO record in OLS4 (structured database), except where noted:

| Resource | ID |
|---|---|
| MONDO | MONDO:0014873 (nevus comedonicus syndrome). Parents: MONDO:0100118 (hereditary skin disorder) and MONDO:0005073 (melanocytic nevus); the latter is marked as scheduled for obsoletion. |
| OMIM | 617025 |
| Orphanet | ORPHA:64754 |
| NCIT | NCIT:C3946 (Nevus Comedonicus) |
| UMLS / MedGen | C0265987 / 75592 |
| SNOMED CT | 35962006 |
| GARD | 0013073 |
| HPO (lesion-level) | HP:0020154 (Nevus comedonicus) |
| MeSH / ICD-10 / ICD-11 | No xref in MONDO; not otherwise retrieved |

**Synonyms (MONDO).** nevus comedonicus, somatic; nevus comedonicus; acne nevus; acneiform nevus; comedo nevus; pilosebaceous nevoid disorder; NC.

**Lump/split flag:**
- "Acne nevus" / "Munro acne nevus" is used in the literature for an FGFR2-mosaic lesion (Sun et al. 2025, PMID 40664117). That letter equates it with OMIM 617025 ("Munro acne nevus, also known as nevus comedonicus (MIM 617025)").
- I did not decide whether the MONDO class should keep FGFR2-driven lesions; see §4.

**Data provenance.** The evidence is aggregated from single cases and small series: 43 well-established NCS cases up to 2021 (Torchia, PMID 33481271). There is no registry or EHR cohort.

## 2. Etiology

- **Causal factor.** Post-zygotic (somatic mosaic) gain-of-function NEK9 variants. Levinsohn 2016 (PMID 27153399), primary literature: "WES identified somatic NEK9 mutations, each affecting highly conserved residues within its kinase or RCC1 domains, in affected tissue of three out of three NC-affected subjects." In that study, "no non-reference reads were identified in blood DNA in any individual."
- **Genetic heterogeneity, or phenocopies.** Activating mosaic FGFR2 variants have been reported in lesions called NC or acne nevus. Sun et al. (PMID 40664117) list p.Ser252Trp, p.Pro253Arg and p.Cys382Arg, citing PMIDs 30117157, 18410418, 37183147 and 27095246. I have not checked those primary reports myself (lead only). One of them, Kuentz 2017 (PMID 27095246), concerns a *papillomatous pedunculated sebaceous naevus*, not NC. FGFR3 is also mentioned, but only in Sun's letter (unverified).
- **Risk factors.** No inherited or environmental risk factors are established. The variants arise post-zygotically and at random.
- **Protective factors.** None known.
- **Gene–environment interaction.** None demonstrated.
  - A brassiere has been proposed as a "triggering factor" for inflammation (PMID 42388432, title only; not read).
  - A hypothesised protective effect of NEK9-mutant skin against bullous pemphigoid is explicitly speculative (Herzum 2021, PMID 34002421): "genetic studies would be needed to confirm or reject the proposed hypothesis."

## 3. Phenotypes

Frequency figures are case tallies from the literature, not population estimates. The denominators come from the Sheppard 2020 Table 1 totals across 20 previously reported NCS cases (PMID 31961058).

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Nevus comedonicus / comedones | HP:0020154 (Nevus comedonicus); HP:0025249 (Comedo) | 20/20 (defining) | PMID 31961058 |
| Inflammatory cysts, abscesses, scarring | HP:0025245 (Cutaneous cyst); HP:0025615 (Abscess); HP:0100699 (Scarring) | Some cases; NC101 had "inflammatory cysts" (paraphrase), NC102 had cribriform scarring | PMID 27153399 |
| Alopecia (scalp lesion) | HP:0001596 (Alopecia) | Case NC103 | PMID 27153399 |
| Cataract, usually ipsilateral congenital | HP:0000519 (Developmental cataract); HP:0000518 (Cataract) | 8/19; "most typically ipsilateral congenital cataract" | PMIDs 31961058, 33481271 |
| Nystagmus | HP:0000639 (Nystagmus) | 2/19 | PMID 31961058 |
| Scoliosis | HP:0002650 (Scoliosis) | 5/20 | PMID 31961058 |
| Vertebral fusion, spina bifida | HP:0002948 (Vertebral fusion); HP:0002414 (Spina bifida) | Listed among "most common" associated features; no count retrieved | PMID 31961058 |
| Polydactyly | HP:0010442 (Polydactyly) | 4/20 | PMID 31961058 |
| Syndactyly | HP:0001159 (Syndactyly) | 2/20 | PMID 31961058 |
| Developmental delay | HP:0001263 (Global developmental delay) | 4/17 | PMID 31961058 |
| Learning disability | — (no term looked up) | 4/17 | PMID 31961058 |
| Seizures | HP:0001250 (Seizure) | 1/18 | PMID 31961058 |
| Structural brain abnormality | — | 3/18 | PMID 31961058 |
| Congenital pulmonary airway malformation | HP:0010959 (Congenital pulmonary airway malformation) | 1 case with NEK9 in CPAM tissue | PMID 31961058 |
| Internal carotid aneurysm | HP:0004944 (Dilatation of the cerebral artery) | 1 case (10 mm aneurysm of the right ICA) | PMID 31961058 |
| Fibrous dysplasia, premature puberty | — | 1 case, per title only; details not retrieved | PMID 34184242 |
| Mood disorder / ADHD | — | 1 case, not genotyped | PMID 35204472 |

**Onset, severity, course and quality of life:**
- Onset is congenital or in childhood (HP:0003577 (Congenital onset), HP:0011463 (Childhood onset)). Two of the three Levinsohn cases had lesions "present at birth" (paraphrase). The Sheppard patient's comedones appeared during infancy and were progressive.
- Severity is variable. It depends on extent and on whether the lesions are inflammatory.
- Quality of life: no validated QoL instrument data were found. The main burdens are cosmetic, along with recurrent inflammation and scarring.

## 4. Genetic and molecular information

**Gene.** NEK9: HGNC:18591; Entrez 91754; UniProt Q8TD19; MIM 609798; 14q24.3 (HGNC REST, structured database).

**Variants reported in NC/NCS.** All were somatic and in-frame. ClinVar/ACMG classifications were not retrieved.

| Variant (NM_033116.4) | Domain | Case | Source |
|---|---|---|---|
| c.1731+1G>T in cis with c.1715G>T, giving p.Gly572_Glu577del | RCC1 | NC101, 43-year-old woman, back | PMID 27153399 |
| c.1718T>C, p.Ile573Thr | RCC1 | NC102, 10-year-old boy, buttock/thigh | PMID 27153399 |
| c.500T>C, p.Ile167Thr | Kinase | NC103, 19-year-old woman, scalp | PMID 27153399 |
| c.1755_1757delAAC, p.Thr586del (exon 15); VAF 28% in skin, also present in CPAM tissue | RCC1 | 23-month-old boy with NCS | PMID 31961058 |
| Three further "novel pathogenic" variants | not retrieved | case series | Juratli 2022, PMID 33819539 (letter; details not retrieved) |
| Mosaic NEK9 variant | not retrieved | NCS with fibrous dysplasia | Carmignac 2021, PMID 34184242 (details not retrieved) |

**Functional consequence: gain of function.**
- Levinsohn (PMID 27153399), in vitro (HEK293): "All mutations are gain of function, resulting in increased phosphorylation at Thr210, a hallmark of NEK9 kinase activation."
- The variants cluster in the kinase domain and in a short stretch of the RCC1 domain.
- Ellis et al. 2025 (PMID 39706256), primary literature, author manuscript: in sporadic adult epidermal inclusion cysts, somatic NEK9 variants were found "in 12/14" cysts, and "9/12 variants were previously identified in NC". The authors note a "concentration of variants at a single locus within the kinase domain and a 19-residue stretch of the RCC1 domain". This points to the same mutational hotspot in acquired comedogenic cysts.

**Germline NEK9 is a separate entity, with the opposite mechanism.**
- Biallelic loss-of-function NEK9 causes a lethal skeletal dysplasia. Casey 2016 (PMID 26908619; DOI 10.1093/hmg/ddw054): homozygous "c.1489C>T; p.Arg497*". Web sources map this to LCCS10, but I did not check that against OMIM.
- Biallelic NEK9 has also been reported in neonatal arthrogryposis (Liu 2022, PMID 36712877).
- Levinsohn: "Recent reports have shown that recessive germline NEK9 mutations cause skeletal disease without cutaneous phenotypes."
- These germline disorders should stay as separate entries from mosaic gain-of-function NCS.

**Allele frequency.** gnomAD was not queried. Because the variants are somatic, population frequency is not informative. Ellis et al. excluded variants with gnomAD AF > 0.01.

**Other molecular layers.** No modifier genes, epigenetic data or chromosomal abnormalities have been reported.

## 5. Environmental information

No environmental, lifestyle or infectious causes are established.
- Ellis 2025 found "no UV signature (C>T, G>A)" in the NEK9-mutant cysts.
- Secondary bacterial infection of inflamed lesions is clinically plausible, but I did not retrieve a source for it.

## 6. Mechanism and pathophysiology

**Causal chain:**
1. A post-zygotic NEK9 missense or in-frame variant in an embryonic progenitor (kinase or RCC1 domain) **leads to** a mosaic clone of cells. Its tissue distribution is set by the timing and lineage of the mutation. The lineage is inferred from lesion pattern and from the variant being absent in blood (PMID 27153399), and from its presence in both skin and lung in one case (PMID 31961058).
2. The variant **results in** constitutive or increased NEK9 activation, measured as Thr210 phosphorylation. This was shown in vitro in HEK293 (PMID 27153399).
3. Increased NEK9 activity **leads to** disrupted follicular differentiation, which was observed in lesional skin. Follicles lose AE13/AE15/K6 markers, K15+ bulge-like cells expand through the follicle and cyst, and suprabasal K10 is expressed ectopically ("K10 was ectopically localized suprabasally throughout NC follicles and cysts"). Proliferation (Ki67) was unchanged.
   - How NEK9 activity connects to this fate change is **not demonstrated**. Ellis 2025 proposes "a transition from follicular to epidermal fates within the follicle" (hypothesis).
4. The epidermal-type keratinisation inside the follicle **results in** laminated keratin plugs, dilated ostia (comedones), and then cysts. Rupture of cysts **leads to** inflammation, abscesses and scarring (clinical inference).
5. **Branch: extracutaneous involvement.** If the clone also contributes to lens, bone, CNS, lung or vascular lineages, this **is proposed to cause** cataract, vertebral and digital anomalies, CPAM and aneurysm.
   - The variant has been shown in non-skin tissue only for the CPAM (PMID 31961058).
   - Levinsohn proposes somatic mutation in bone progenitors as the explanation for skeletal features (paraphrase; untested).

**Pathway context.**
- NEK9 is a mitotic NIMA-family kinase that sits upstream of NEK6 and NEK7. Belham et al. 2003 (JBC 278:34897; PMID 12840024, identifier taken from a search-result URL) reported that "Nercc1 catalyzes the direct phosphorylation of … Nek6 at Ser206 … concomitant with 20-25-fold activation."
- Germline loss-of-function NEK9 produces cell-cycle and ciliary defects (PMID 26908619).
- Whether these cell-cycle and ciliary pathways mediate the gain-of-function skin phenotype is **unknown**.
- No transcriptomic, proteomic, single-cell or other omics data on NC were found.

**Suggested terms:**
- **GO:**
  - GO:0004674 (protein serine/threonine kinase activity)
  - GO:0046777 (protein autophosphorylation)
  - GO:0001942 (hair follicle development)
  - GO:0048820 (hair follicle maturation)
  - GO:0030216 (keratinocyte differentiation)
  - GO:0007052 (mitotic spindle organization)
  - GO:0051726 (regulation of cell cycle)
  - GO:0005813 (centrosome)
  - GO:0000922 (spindle pole)
  - GO:0005929 (cilium)
- **CL:** CL:0000312 (keratinocyte), CL:0002559 (hair follicle cell), CL:0002337 (keratinocyte stem cell). The last is a proxy for the K15+ bulge population; no exact "bulge stem cell" term was found.

## 7. Anatomical structures

- **Primary:**
  - UBERON:0011932 (pilosebaceous unit)
  - UBERON:0002073 (hair follicle)
  - UBERON:0001003 (skin epidermis)
  - UBERON:0002097 (skin of body)
- **Common sites:** UBERON:0001456 (face), UBERON:0000403 (scalp), and the trunk and limbs (PMID 27153399; MONDO definition).
- **Extracutaneous:**
  - UBERON:0000965 (lens of camera-type eye)
  - UBERON:0001130 (vertebral column)
  - UBERON:0002398 (manus)
  - UBERON:0000955 (brain)
  - UBERON:0002048 (lung)
  - UBERON:0001532 (internal carotid artery)
- **Cell types:** CL:0000312 (keratinocyte), CL:0011004 (lens fiber cell) (inferred), CL:0000062 (osteoblast) (inferred).
- **Subcellular:** NEK9 localisation is in the cytoplasm and at the centrosome/spindle pole (GO:0005737 (cytoplasm), GO:0005813 (centrosome)). This is general NEK9 biology and has not been studied in NC.
- **Lateralisation:** lesions are often unilateral, linear or segmental, and cataract is "ipsilateral" (PMID 33481271). Bilateral and widespread cases also occur (PMID 31961058).

## 8. Temporal development

- **Onset:** congenital or in early childhood. Comedones may appear progressively in infancy (onset at about 12 months in the Sheppard case).
- **Course:** lesions are lifelong. Some enlarge or extend over time (NC102 extended to the thigh). Inflammation is episodic.
- No spontaneous remission has been reported in the retrieved sources.
- **Critical window:** cataract is congenital, so early ophthalmologic assessment matters. This is an inference from Sheppard, where cataract was found by consultation prompted by the nevi.

## 9. Inheritance and population

- **Inheritance:** not inherited; sporadic post-zygotic mosaicism (HP:0001442 (Typified by somatic mosaicism)) (PMIDs 27153399, 33481271).
- **Recurrence risk:** no familial NEK9-NC has been reported. Penetrance, anticipation, founder effects, carrier frequency and consanguinity do not apply.
- **Prevalence:** an estimate of 1/45,000–1/100,000 is attributed in search summaries to the 2013 review (PMID 23888253). I could not confirm it in the abstract. The Orphanet mirror says "No data available."
- **NCS case count:** 43 cases up to 2021 (PMID 33481271).
- **Sex ratio and geography:** no data retrieved. The "no gender or racial preference" statement is unverified secondary.

## 10. Diagnostics

- **Clinical diagnosis:** grouped or linear comedones from early life. The histology is characteristic: "prominent laminated keratin plugs" in dilated follicles (PMID 35204472). NC lesions also show ectopic K10 and an expanded K15 zone (PMID 27153399).
- **Genetic testing:**
  - Test affected tissue, not blood. Blood NEK9 was wild-type in all three Levinsohn cases.
  - Options are NGS of lesional skin (single-gene, deep-sequencing mosaic panel, or exome).
  - The Sheppard case used "clinical single gene testing by next-generation sequencing from the nevus."
  - Genomics England PanelApp lists NEK9 on a "Mosaic skin disorders – deep sequencing" panel. I did not retrieve its rating (lead).
  - If the lesion is NEK9-negative, consider FGFR2 (Sun 2025, PMID 40664117; Schmidt 2024, PMID 38265560).
  - CMA and karyotype have no role.
- **NCS work-up (clinical practice, inferred from the reported features):**
  - ophthalmologic exam for cataract
  - spine and limb assessment, with radiographs as indicated
  - neurodevelopmental assessment
  - consider brain MRI. Sheppard found a 10 mm ICA aneurysm and recommended considering vascular imaging; that recommendation is paraphrased.
- **Differential diagnosis:**
  - FGFR2-mosaic acne nevus / Munro nevus
  - other epidermal nevus syndromes (Schmimmelpenning; FGFR2 can mimic it, PMID 38265560)
  - linear porokeratosis
  - familial dyskeratotic comedones
  - Favre–Racouchot
  - acne

  Of these, only the FGFR2 differentials are sourced here; the others are clinical inference.
- **Screening:** no population, newborn or prenatal screening applies.

## 11. Outcome and prognosis

- Life expectancy is presumed normal for isolated NC. No survival data exist.
- Morbidity comes from:
  - recurrent inflammation, cysts and scarring
  - cosmetic and psychosocial impact
  - in NCS, visual impairment (cataract), skeletal deformity, developmental issues and, rarely, serious vascular lesions (PMID 31961058)
- Benign secondary skin tumours arising on NC are noted in the 2013 review (PMID 23888253; abstract-level paraphrase).
- No prognostic biomarkers are known.

## 12. Treatment

No trials exist; the evidence is limited to case reports and reviews.

- **Topical retinoids:**
  - NCIT:C900 (Tretinoin), NCIT:C28989 (Adapalene). Sheppard reports "minimal success."
  - Keratolytics: NCIT:C28821 (Ammonium Lactate) (review-level).
- **Oral isotretinoin** (NCIT:C603 (Isotretinoin)): per secondary summaries of the 2013 review, it is generally ineffective but an option for widespread inflammatory variants (unverified quote).
- **Laser and abrasion:**
  - NCIT:C15466 (Laser Therapy), NCIT:C154265 (Carbon Dioxide Fractional Laser), NCIT:C93346 (Dermabrasion)
  - Erbium:YAG and CO₂ lasers have helped single patients, with relapse noted (secondary summaries).
- **Surgical excision** (NCIT:C15232 (Excision)): regarded as the most definitive option for localised lesions. A 2025 case report described flap reconstruction (PMID 41450453).
- **Biologics:** adalimumab was reported in one inflammatory case (search summary; PMID not retrieved).
- **Managing extracutaneous features:** cataract surgery, orthopaedic care, and CPAM resection (done at birth in PMID 31961058).
- **Targeted therapy:** no NEK9 inhibitor has been used clinically. NEK9-directed degraders exist only as chemistry tools (PMID 40837099, title only).
- **Other:** no gene, cell or RNA therapies, no pharmacogenomics, and no NCT trials were found.

## 13. Prevention

- Primary prevention is not possible (sporadic somatic event). Recurrence risk for siblings and offspring is presumed low, although germline transmission has not been formally assessed.
- Secondary and tertiary prevention means early eye, spine and development evaluation in children with extensive or early-onset NC, plus management of inflammation to limit scarring. This is clinical inference.
- Genetic counselling should cover mosaicism and the importance of testing lesional tissue.

## 14. Other species

- No naturally occurring NC or NEK9 disease was found in animals. OMIA was not queried.
- Orthologues exist: mouse Nek9 (MGI:2387995; NCBITaxon:10090 (Mus musculus)), and the worm orthologue *nekl-1* is expressed in ciliated cells (PMID 26908619).

## 15. Model organisms

- **No NC model exists.** No gain-of-function or skin-targeted Nek9 model was found.
- **Mouse Nek9 loss-of-function** (MGI/Alliance and IMPC, structured databases):
  - Homozygous knockout (tm1a) is embryonic lethal with "small/hypocellular and hemorrhagic placenta."
  - Nek9^em1Nmz shows renal tubule ciliary and autophagy phenotypes.
  - IMPC lists the "integument" system as affected; I did not retrieve details.
- **Cellular models:** HEK293 overexpression of mutant NEK9 (Thr210 phosphorylation readout; PMID 27153399). Patient fibroblasts for the germline loss-of-function disease (PMID 26908619).
- **Gap:** a conditional, keratinocyte-specific knock-in carrying an activating variant such as p.Ile167Thr or p.Ile573Thr would be needed to test the follicular-fate mechanism.

---

### Key sources

**Primary literature**
- Levinsohn JL et al., Somatic mutations in NEK9 cause nevus comedonicus. Am J Hum Genet 2016. PMID 27153399. https://pmc.ncbi.nlm.nih.gov/articles/PMC4863661/
- Sheppard SE et al., Further delineation of the phenotypic spectrum of NCS to include CPAM and aneurysm. Am J Med Genet A 2020. PMID 31961058. https://pmc.ncbi.nlm.nih.gov/articles/PMC8630880/
- Ellis KT et al., NEK9 variants in epidermal inclusion cysts. J Invest Dermatol 2025. PMID 39706256. https://pmc.ncbi.nlm.nih.gov/articles/PMC12103287/
- Casey JP et al., Recessive NEK9 mutation causes a lethal skeletal dysplasia (germline entity). Hum Mol Genet 2016. PMID 26908619.
- Liu F et al., NEK9 neonatal arthrogryposis (germline entity). Front Genet 2022. PMID 36712877.
- Schmidt J et al., FGFR2-associated neurocutaneous syndromes (differential). Hum Genet 2024. PMID 38265560.
- Woo HY et al., NCS with psychiatric disorder (case report). Diagnostics 2022. PMID 35204472.
- Herzum A et al., Giant NC with bullous pemphigoid (case report). J Dermatol 2021. PMID 34002421.
- Belham C et al., A mitotic cascade of NIMA family kinases. JBC 2003. PMID 12840024.
- Sun J et al., FGFR2 mosaic Munro acne nevus (letter). An Bras Dermatol 2025. PMID 40664117. https://pmc.ncbi.nlm.nih.gov/articles/PMC12281516/
- Not retrieved: Carmignac V et al., BJD 2021, PMID 34184242; Juratli HA et al., JAAD 2022, PMID 33819539.

**Reviews**
- Torchia D, NCS systematic review. Pediatr Dermatol 2021. PMID 33481271.
- Tchernev G et al., Nevus comedonicus: an updated review. Dermatol Ther 2013. PMID 23888253.

**Structured databases**
- MONDO:0014873 via EBI OLS4
- HGNC REST for NEK9
- MGI:2387995 (https://www.informatics.jax.org/marker/MGI:2387995)
- IMPC (https://www.mousephenotype.org/data/genes/MGI:2387995)
- Orphanet ORPHA:64754, via the MONDO xref

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 52 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617025` (2 mentions)
- `ORPHA:64754` (2 mentions), reported as "Orphanet"
- `MGI:2387995` (6 mentions)

62 of 66 terms resolved to a current term; the rest could not be looked up either way.