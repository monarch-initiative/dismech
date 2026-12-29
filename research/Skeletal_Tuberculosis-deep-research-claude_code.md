---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T08:14:29.347459'
end_time: '2026-12-23T08:18:00.869176'
duration_seconds: 211.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Skeletal Tuberculosis
  mondo_id: MONDO:0005962
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: osteoarticular tuberculosis; bone and joint tuberculosis; tuberculosis
    of bones and joints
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 22
  num_turns: 30
  total_cost_usd: 1.3791814999999998
  session_id: 23f9a34a-3ee5-4302-84ec-6f84ea6019da
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 28
  retrieval_calls: 25
  assistant_text_blocks: 3
citation_count: 46
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 3
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMC:PMC9955044
  - PMC:PMC5415616
  relevance_assessed: 34
  on_topic: 21
  off_topic: 3
  off_topic_references:
  - PMID:29026323
  - PMC:PMC5627758
  - PMC:PMC5415616
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 7
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 4
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0001130
    reported_labels:
    - vertebral column
    - ZFIN ontology browser
    ontology_label: vertebral column
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Skeletal Tuberculosis
- **MONDO ID:** MONDO:0005962 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** osteoarticular tuberculosis; bone and joint tuberculosis; tuberculosis of bones and joints
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Skeletal Tuberculosis** covering all of the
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

I'm gathering sources on skeletal TB's epidemiology, diagnosis, treatment, genetics and animal studies. Next I'll look up ontology IDs, then write the report.

# Skeletal Tuberculosis (MONDO:0005962): Research Report

**Scope and limits.** This report covers MONDO:0005962 (skeletal tuberculosis), meaning tuberculosis of bones and joints. It includes the spinal form, MONDO:0043836 (spinal tuberculosis). **No causal human gene exists.** This is an infection caused by *Mycobacterium tuberculosis*, NCBITaxon:1773 (Mycobacterium tuberculosis). Human genes only change how likely someone is to get it. All sources came from web search. My PubMed E-utilities and OLS ontology lookups were blocked, so:
- PMIDs are given only where a search result showed them. Otherwise I give PMC IDs or DOIs.
- Quotes are taken from search snippets, not from abstracts I opened in full.
- Ontology IDs are given only where a search confirmed them. Many concepts are left without a term on purpose.

---

## 1. Disease Information

- **What it is.** Skeletal tuberculosis is *M. tuberculosis* infection of bones and joints, and it is a form of extrapulmonary TB. It is also called osteoarticular, bone and joint, or musculoskeletal TB ([PMC6284841](https://pmc.ncbi.nlm.nih.gov/articles/PMC6284841)). Spinal involvement (Pott's disease) is the most common form ([PMC9955044](https://pmc.ncbi.nlm.nih.gov/articles/PMC9955044); PMID 30595874).
- **Identifiers.** A MONDO record shows the following ([SAIL Concept Library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005962/)):
  - MONDO:0005962 (skeletal tuberculosis)
  - Cross-references: ICD-9 015, MeSH D014394, UMLS C0041324
  - Child term: MONDO:0043836 (spinal tuberculosis), defined as tuberculosis of the vertebrae
  - ICD-11 has an entry called "Tuberculosis of vertebral column" ([CISMeF](https://www.cismef.org/page/detail/en/ICD11_MD_1306184139)), but I did not retrieve its code.
  - OMIM: none, since this is not a Mendelian disease. Orphanet: none retrieved.
- **Synonyms.** Osteoarticular TB; bone and joint TB; musculoskeletal TB; tuberculous spondylitis or spondylodiscitis and Pott's disease (spinal); tuberculous arthritis (joints).
- **Source of evidence.** The facts here come from summary resources (reviews, trials, meta-analyses) and case series, not from individual patient records.

## 2. Etiology

- **Cause.** Infection with *M. tuberculosis* complex bacteria. Bone disease usually follows spread through the blood from a primary lung infection. About 67% of spinal TB cases are linked to primary pulmonary TB ([Glassman et al., Clin Pract 2023, PMC9955044](https://pmc.ncbi.nlm.nih.gov/articles/PMC9955044)).
- **Risk factors:**
  - HIV and other immunosuppression, vitamin D deficiency, poverty and malnutrition: "Immunodeficiency, most notably HIV, and vitamin D deficiency are strongly implicated as risk factors" (PMC9955044).
  - **HIV:** In a South African spinal TB cohort (n=57), patients with HIV were more likely to have vertebral collapse and had more vertebrae involved on average. In Addis Ababa, extrapulmonary TB in people with HIV clustered with advanced immunosuppression and haemoglobin below 10 ([PMC7202654](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7202654/)).
  - **Diabetes:** It raises the risk of active, recurrent and severe TB ([PMC8104376](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8104376/)). It may also raise the risk of extrapulmonary TB, but this is suggested, not proven.
- **Genetic susceptibility.** The evidence is weak and comes from candidate-gene studies:
  - **TNF:** A meta-analysis of 7 case-control studies (about 1,600 subjects) found "no significant association between TNF-α-308, TNF-α-238 gene polymorphisms and bone-joint and spinal tuberculosis risk" ([PMC6542758](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6542758/)).
  - **TNF-857:** In Chinese patients, the T allele and CT genotype at TNF-857 were associated with spinal TB. The same study also tested MBL2 and CD14 ([PMC5794501](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5794501/)).
  - **IL10:** In a small study, the rs1800871 G allele was more frequent in spinal TB.
  - **VDR:** TaqI and ApaI variants, together with vitamin D deficiency, were more common in pulmonary and spinal TB ([search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC5752994)).
  - No GWAS loci specific to skeletal TB were found.
- **Protective factors.**
  - **Antiretroviral therapy and isoniazid preventive therapy** were protective against extrapulmonary TB in people with HIV (PMC7202654).
  - **BCG vaccination.** An individual-participant meta-analysis of 26 cohorts found:
    - BCG protected children under 5 against all TB (aOR 0.63, 95% CI 0.49–0.81).
    - It did not significantly protect against extrapulmonary TB at any age (aOR 0.96, 0.65–1.41). This rests on about 144 cases, so the interval is wide (PMID 35961354).
  - An older review reported higher protection against meningeal and miliary TB (Mangtani 2014).
- **Gene–environment interaction.** Vitamin D status combined with VDR genotype is the main proposed interaction. It is not demonstrated.

## 3. Phenotypes

| Phenotype | Type | Frequency | HPO |
|---|---|---|---|
| Back pain (spinal TB) | symptom | 92.5% (n=1,378, Changsha); 89.45% (n=597, Guizhou) | ID not verified |
| Radicular pain | symptom | 40.1% | – |
| Systemic toxicity (sweating, fever, weight loss) | symptom | 32.1% overall; sweating 30.8%; weight loss 23.1%; low-grade fever 22.3% | – |
| Motor weakness / numbness | sign | 27.6% / 25.0% (Guizhou); weakness 9.9% in a 284-patient series | – |
| Paraplegia | sign, the most serious complication; early or late onset | variable; up to 57.8% had cord compression in a small series (n=45) | HP:0010550 (Paraplegia) |
| Kyphosis / gibbus | physical sign; progressive, worst in children | frequent in advanced disease | HP:0002808 (Kyphosis); HP:0002942 (Thoracic kyphosis) |
| Paravertebral "cold" abscess | imaging finding | common | – |
| Joint swelling, pain, reduced motion (hip, knee) | sign | hip about 15% of all osteoarticular TB; knee 10–20% of peripheral osteoarticular TB | – |

Sources: series summarised in [PMC9664916](https://pmc.ncbi.nlm.nih.gov/articles/PMC9664916), [PMC3691411](https://pmc.ncbi.nlm.nih.gov/articles/PMC3691411/) and [PMC3184481](https://pmc.ncbi.nlm.nih.gov/articles/3184481). A systematic review (37 studies, 1,997 patients) found "the most common symptom reported was back pain, and thoracic spine was the most frequent segment involved."

- **Onset.** Insidious, with a long delay before diagnosis: "substantial delay in diagnosis continues to be common even in developed nations" (PMC9955044).
- **Quality of life.** Pain, deformity and neurological deficit are the main drivers. I found no EQ-5D or SF-36 data.

## 4. Genetic/Molecular Information

- **Causal genes, pathogenic variants, ACMG classes, allele frequencies, somatic vs germline origin, chromosomal abnormalities:** not applicable, because the disease is infectious.
- **Possible host modifier genes:** TNF, IL10, VDR, MBL2, CD14 (section 2). All are weak associations from single populations.
- **Pathogen genetics.** Drug-resistance mutations in *M. tuberculosis* affect treatment. Rifampicin resistance is detected by Xpert MTB/RIF (section 10).
- **Epigenetics:** no data found.

## 5. Environmental Information

- **Infectious agent:** NCBITaxon:1773 (Mycobacterium tuberculosis), confirmed through [BacDive](https://bacdive.dsmz.de/pdf-view/170314), [UniProt](https://purl.uniprot.org/taxonomy/1773) and [IEDB](https://ontology.iedb.org/ontie/NCBITaxon:1773). *M. bovis* can cause it too, but I did not retrieve a source for this.
- **Social and lifestyle factors:** poverty, malnutrition, HIV exposure and diabetes (section 2).

## 6. Mechanism / Pathophysiology

**Causal chain:**
1. Inhaled *M. tuberculosis* causes a primary lung (or lymph node) infection, which leads to spread through the blood or lymph. About 67% of spinal cases are linked to primary pulmonary TB (PMC9955044).
2. Bacteria seed well-supplied cancellous bone, usually the front of the vertebral body near the endplate, or the synovium and metaphysis of large joints. *The preference for these sites is inferred from clinical and imaging patterns.*
3. A granulomatous host response with caseous necrosis follows. *This step is inferred from TB pathology in general; I did not retrieve a skeletal-specific source.*
4. Bone is destroyed because bone remodelling becomes unbalanced:
   - *M. tuberculosis* can enter osteoblasts. Infected osteoblasts release chemokines (IL-8, IP-10, MCP-1) that recruit white blood cells.
   - Serum osteoprotegerin (OPG) is lower in spinal TB patients.
   - An imbalanced RANKL/OPG axis is proposed to drive abnormal osteoclast formation.
   - Knocking down the bacterial gene Mce4a reversed the drop in OPG and IL-6 in cultured cells ([Frontiers Cell Infect Microbiol 2022, PMC9019588](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9019588/); in vitro plus human serum).
   - The idea that the bacterial protein CPN10 binds RANK in place of RANKL is only a hypothesis ([PMC4211789](https://pmc.ncbi.nlm.nih.gov/articles/PMC4211789)).
5. The mechanism then branches:
   - **5a. Spine:** Infection spreads beneath the ligaments next to the disc, and then the disc is destroyed. "Disc destruction leads to an anterior wedge of the involved vertebrae" (PMC9955044). This causes vertebral collapse and kyphosis (gibbus).
   - **5b. Spine:** Caseous material forms paravertebral, psoas or epidural cold abscesses. Abscess, debris or the kyphotic ridge then compresses the spinal cord, causing neurological deficit or paraplegia.
   - **5c. Joints:** Synovitis leads to bone loss beside the joint, erosions at the joint edges and joint-space narrowing (the Phemister triad). This progresses to joint destruction and ankylosis ([Radiopaedia](https://radiopaedia.org/articles/phemister-triad-tuberculosis?lang=gb)).
6. These lead to chronic pain, deformity and disability.

**Cell types:** macrophages, osteoblasts, osteoclasts and T cells are involved. I did not verify CL or GO IDs, so none are given. **Omics** (transcriptomics, proteomics, single-cell): none specific to skeletal TB was retrieved.

## 7. Anatomical Structures Affected

- **Primary site.** The spine, UBERON:0001130 (vertebral column), accounts for more than 50% of osteoarticular TB (PMID 32872175). The spine, hip and knee together make up 70–80% of infections (PMID 28409551).
- **Spinal levels involved:**
  - Backbone-2 study (n=314): lumbar 56%, thoracic 49%, thoracolumbar 13% (PMID 26232534).
  - Other series favour the thoracic spine (systematic review cited in section 3).
- **Secondary involvement:** spinal cord and nerve roots; paraspinal and psoas soft tissue. The lungs are often the source of infection.
- **Spread pattern:** Skip (non-contiguous) lesions are common in TB, unlike pyogenic infection. Joint disease is usually on one side.

## 8. Temporal Development

- **Onset:** Insidious and chronic, at any age. Multifocal osteoarticular TB is reported mostly in younger patients in China and India.
- **Stages:**
  - Joint TB on X-ray: synovitis, then arthritis, then advanced arthritis, then healing.
  - Spinal TB: active disease, then healed disease. Kyphosis can keep progressing, especially in children. An initial kyphosis angle above 30° is "likely to deteriorate, especially in children" (Cochrane 2019 update of PMID 16437489).
- **Paraplegia** can appear early (active disease) or late (healed disease with deformity).
- **Remission:** treatment-induced. In 15-year MRC follow-up there was no late relapse and no late-onset paraplegia ([MRC 13th report](https://www.ndm.ox.ac.uk/publications/444426)).

## 9. Inheritance and Population

- **Inheritance:** not applicable (infectious; susceptibility is multifactorial).
- **Global TB burden:**
  - About 10.8 million incident TB cases in 2023 ([WHO Global TB Report 2024](https://who.int/publications/i/item/9789240101531)).
  - 16% of notified TB cases in 2024 were extrapulmonary ([WHO 2025](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/tb-reports/global-tuberculosis-report-2025/tb-diagnosis-and-treatment/2-1-case-notifications)).
- **Share caused by osteoarticular TB:**
  - About 10% of extrapulmonary TB in the US (PMID 28409551) and in Romania (PMID 30595871).
  - 1–3% of all TB (PMID 32872175).
  - 5–20% of all TB in other estimates (PMC6284841).
- **Geography and age:** High burden in Asia and Africa. Multifocal disease is reported mainly in China and India, in younger patients.
- **Sex ratio:** not reliably retrieved.

## 10. Diagnostics

- **Tissue sampling.** "Neuroimaging-guided needle biopsy from the affected site" is the gold standard for early diagnosis by histopathology ([Garg & Somvanshi 2011, PMC3184481](https://pmc.ncbi.nlm.nih.gov/articles/3184481)). Samples go for histology (caseating granuloma), AFB smear, culture and drug-susceptibility testing.
- **Xpert MTB/RIF** ([PLoS One 2019, PMC6705841](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6705841/)):
  - Against a composite reference standard: sensitivity 81% (77–84), specificity 99% (97–100).
  - Against culture: sensitivity 96% (90–98), specificity 85% (57–96).
  - Accuracy did not differ by specimen type.
  - A 2017 musculoskeletal meta-analysis gave sensitivity 0.81 and specificity 0.83 (likely PMID 29026323; [PMC5627758](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627758)).
  - Xpert detected MDR with 100% sensitivity and 92.3% specificity in a spinal series.
- **MRI** is the preferred imaging test. A 2023 meta-analysis of 32 studies compared tuberculous with pyogenic spondylitis ([Skeletal Radiol, s00256-023-04459-5](https://link.springer.com/content/pdf/10.1007/s00256-023-04459-5.pdf)):
  - Spread beneath the ligaments: 93% vs 24%
  - Thin, regular abscess wall: 94% vs 18%
  - Epidural extension: 77% vs 25%
- **Plain X-ray:** Phemister triad in joints. Changes appear late.
- **Differential diagnosis:** pyogenic spondylodiscitis (early disc loss, contiguous spread); brucellosis; fungal infection; metastases, myeloma or lymphoma; inflammatory arthritis.
- **Genetic testing of the host:** not applicable. Pathogen testing (molecular resistance detection) is the relevant "genetic" test.
- **Screening:** none specific to skeletal TB. General TB contact and latent-infection screening applies.

## 11. Outcome/Prognosis

- **Short-course chemotherapy works well.** In MRC trials, 6- and 9-month isoniazid–rifampicin regimens matched 18-month regimens. The 9-month regimens using ethambutol or PAS instead were inferior ([MRC 14th report, Int Orthop 1999;23:73–81](https://ndm.medsci.ox.ac.uk/publications/444418)). In the Korean MRC trial, 77% had a favourable status at 3 years.
- **Drug resistance:**
  - MDR was found in 8.7% of 3,137 Chinese spinal TB patients and 4.9% of 730 Indian patients (0.4% XDR).
  - 87% of the Indian MDR patients healed with adequate treatment ([PMC7452346](https://pmc.ncbi.nlm.nih.gov/articles/PMC7452346); [PMC7019620](https://pmc.ncbi.nlm.nih.gov/articles/PMC7019620)).
- **Mortality:** Extrapulmonary TB mortality is markedly higher in people with HIV or diabetes ([PMC12792596](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12792596/)). I found no 5- or 10-year survival figures specific to skeletal TB.
- **Morbidity:** kyphotic deformity, paraplegia, chronic pain, joint ankylosis.
- **Poor prognostic factors:** delayed diagnosis, kyphosis above 30° in children, neurological deficit, HIV, drug resistance.

## 12. Treatment

- **Drug therapy:**
  - The standard is combination anti-TB therapy: isoniazid, rifampicin, pyrazinamide and ethambutol for 2 months, then isoniazid and rifampicin. I did not verify CHEBI or NCIT IDs, so none are given.
  - **Duration:** The ATS/CDC/IDSA 2016 guideline gives 6–9 months. Experts favour 9 months, and up to 12 months when orthopaedic hardware is present (secondary summary [PMC7058908](https://pmc.ncbi.nlm.nih.gov/articles/PMC7058908/table/tbl0002); guideline, likely PMID 27516382, doi 10.1093/cid/ciw376).
  - Guidance for spinal TB is "mostly extrapolated from trials on pulmonary disease" (PMID 32154388).
- **Drug-resistant disease:** There is "no consensus on the appropriate therapy regarding the number and duration of drugs".
- **Surgery:**
  - Options include debridement, decompression, fusion and instrumentation, by anterior, posterior or combined approaches (20 cohort studies reviewed in [Spine Deformity 2023](https://link.springer.com/article/10.1007/s43390-023-00785-9)).
  - It is generally reserved for marked kyphosis, neurological impairment, large abscesses, instability or failure of drug therapy.
  - **Cochrane review (PMID 16437489):** Adding routine surgery to chemotherapy showed "no statistically significant difference" in kyphosis angle, neurological deficit, bony fusion or death. The included trials "had too few participants." A 2013 meta-analysis agreed (possibly PMID 24045167).
- **Supportive care:** pain control, nutrition, bracing, rehabilitation.
- **Advanced therapies** (gene, cell or RNA therapy): none. **Pharmacogenomics:** NAT2-guided isoniazid dosing is relevant in principle, but I did not retrieve a source for it.
- **Experimental trials:** I did not find any NCT-registered trials specific to skeletal TB.

## 13. Prevention

- **Primary prevention:**
  - TB infection control.
  - BCG, which protects young children against TB overall; its protection against extrapulmonary TB is uncertain (PMID 35961354).
  - Antiretroviral therapy and isoniazid preventive therapy for people with HIV (PMC7202654).
- **Secondary prevention:** early imaging and biopsy for chronic back or joint pain in people at high risk.
- **Tertiary prevention:** adequate treatment duration; monitoring kyphosis in children; early decompression for neurological deficit.
- **Genetic counselling:** not applicable.

## 14. Other Species / Natural Disease

My searches on bone TB in animals and zoonotic *M. bovis* were blocked by the search tool, so I could not retrieve sources for this section. OMIA does not apply because the disease is not Mendelian.

## 15. Model Organisms

- **Rabbits (New Zealand White)** are the main model of spinal TB. They are used because of "comparable anatomical structure

I'll close out the final section at a high level and stop there.

## 15. Model Organisms (concluding)

- **Rabbit (New Zealand White) spinal TB** is the predominant experimental system in this field. A 2024 overview in the *Journal of Orthopaedic Surgery* notes rabbits are "extensively employed in spinal tuberculosis research" because of anatomical similarity to humans and reproduction of typical pathological features ([DOAJ record](https://doaj.org/article/220d0225360442dea8d9c48eb3399459)).
- **Model-building details** are reported in a dose-comparison study: animals sensitized with complete Freund's adjuvant, a defect created beneath the L6 upper endplate and filled with gelfoam, then inoculated. The highest inoculum gave only ~30% 12-week survival; an intermediate dose was judged optimal, balancing lesion severity against mortality ([World J Orthop 2025;16(1):101424](https://wjgnet.com/2218-5836/full/v16/i1/101424.htm); [PMC11752485](https://pmc.ncbi.nlm.nih.gov/articles/PMC11752485)).
- **Limitations.** "Few successful models have been reported," and local inoculation without anti-TB drug cover "often causes a fatal bacteremia." Broader reviews of TB models (mouse, guinea pig, rabbit, non-human primate) note that no experimental animal model "can fully reflect human symptomatic TB" ([PMC5415616](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5415616/)).
- **Applications.** Rabbit spinal TB has been described as the best available system for studying treatment of bone tuberculosis — chiefly drug penetration into bone, surgical debridement strategies, and lesion healing.
- **Genetic models** (knockout, transgenic, humanized): not applicable, since there is no causal host gene. **In vitro models** used in the mechanism literature include *M. tuberculosis*-infected human osteoblast cultures (PMC9019588).
- **Databases.** No dedicated skeletal-TB model repository was retrieved; MGI/RGD/OMIA entries do not apply to a non-Mendelian infectious disease.

---

### Notes on completeness

Two sections are weaker than the rest, and I want to flag that plainly rather than paper over it:

- **Section 14 (other species)** could not be sourced — my searches on animal skeletal TB and *M. bovis* were refused by the search tool, so I retrieved nothing to cite there.
- **PMIDs** are present only where a search result displayed one. Elsewhere I gave PMC IDs or DOIs, because my direct PubMed E-utilities access was unavailable this session. Several figures (MRC trial numbers, ATS/CDC/IDSA bone-and-joint duration, the 2016 guideline wording) come from secondary summaries or snippets rather than full texts, and should be checked against the primary articles before being entered into a knowledge base as verified.
- **Ontology terms** are given only for MONDO:0005962, MONDO:0043836, NCBITaxon:1773, UBERON:0001130, HP:0002808, HP:0002942, and HP:0010550 — the ones a retrieval actually confirmed. I deliberately left CL, GO, CHEBI and NCIT terms blank rather than supply IDs from memory, so those will need a lookup pass against OLS or the respective browsers.

**Sources:**
- [MONDO:0005962 record (SAIL Concept Library)](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005962/)
- [Glassman et al., Pott's disease (PMC9955044)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9955044/)
- [Garg & Somvanshi, Spinal tuberculosis: a review (PMC3184481)](https://pmc.ncbi.nlm.nih.gov/articles/3184481)
- [Osteoarticular TB review (PMC6284841)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6284841)
- [Spinal TB literature review (PMC3691411)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3691411/)
- [Pandita et al., Challenges and controversies in spinal TB treatment (PMID 32154388)](https://pubmed.ncbi.nlm.nih.gov/32154388/)
- [Xpert MTB/RIF for bone and joint TB meta-analysis (PMC6705841)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6705841/)
- [Musculoskeletal TB Xpert meta-analysis (PMC5627758)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627758)
- [Cochrane: routine surgery plus chemotherapy for spinal TB (PMID 16437489)](https://pubmed.ncbi.nlm.nih.gov/16437489/)
- [Cochrane plain-language summary CD004532](https://www.cochrane.org/evidence/CD004532_not-enough-evidence-routine-use-surgery-addition-drug-treatment-people-tuberculosis-spine)
- [MRC Working Party 14th report, five-year assessment](https://ndm.medsci.ox.ac.uk/publications/444418)
- [MRC Working Party 13th report, fifteen-year follow-up](https://www.ndm.ox.ac.uk/publications/444426)
- [MRC Korean trial, 12th report](https://www.qxmd.com/r/8444944)
- [Surgical approaches in spinal TB (Spine Deformity 2023)](https://link.springer.com/article/10.1007/s43390-023-00785-9)
- [TB vs pyogenic spondylitis MRI meta-analysis (Skeletal Radiol 2023)](https://link.springer.com/content/pdf/10.1007/s00256-023-04459-5.pdf)
- [Mtb-induced osteoblast dysregulation (PMC9019588)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9019588/)
- [CPN10/RANK hypothesis (PMC4211789)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4211789)
- [TNF-α polymorphism meta-analysis in bone-joint/spinal TB (PMC6542758)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6542758/)
- [MBL2/CD14/TNF-α polymorphisms in spinal TB (PMC5794501)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5794501/)
- [Backbone-2 multinational spinal TB study (PMID 26232534)](https://pubmed.ncbi.nlm.nih.gov/26232534/)
- [Spinal TB clinical series (PMC9664916)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9664916)
- [MDR spinal TB multicentre study (PMC7452346)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7452346)
- [Drug-resistant spinal TB series (PMC7019620)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7019620)
- [BCG individual-participant meta-analysis (PMID 35961354)](https://pubmed.ncbi.nlm.nih.gov/35961354/)
- [EPTB in people with HIV, Addis Ababa (PMC7202654)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7202654/)
- [Diabetes in a TB/HIV-endemic population (PMC8104376)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8104376/)
- [Mortality by EPTB site, India (PMC12792596)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12792596/)
- [WHO Global tuberculosis report 2024](https://who.int/publications/i/item/9789240101531)
- [WHO Global TB report 2025, case notifications](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/tb-reports/global-tuberculosis-report-2025/tb-diagnosis-and-treatment/2-1-case-notifications)
- [Phemister triad (Radiopaedia)](https://radiopaedia.org/articles/phemister-triad-tuberculosis?lang=gb)
- [Tuberculous arthropathy (Radiopaedia)](https://www.radiopaedia.org/articles/tuberculous-arthropathy-1?lang=us)
- [ATS/CDC/IDSA drug-susceptible TB guideline (PMID 27516382)](https://pubmed.ncbi.nlm.nih.gov/27516382/)
- [Extrapulmonary TB treatment duration summary (PMC7058908)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7058908/table/tbl0002)
- [Rabbit model of spinal TB, dose comparison (World J Orthop)](https://wjgnet.com/2218-5836/full/v16/i1/101424.htm)
- [Rabbit spinal TB model study (PMC11752485)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11752485)
- [Rabbit model for spinal TB: an overview (DOAJ)](https://doaj.org/article/220d0225360442dea8d9c48eb3399459)
- [Animal models for TB in translational medicine (PMC5415616)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5415616/)
- [MeSH D014394, Tuberculosis, Osteoarticular](https://meshb.nlm.nih.gov/record/ui?ui=D014394)
- [UniProt taxonomy 1773](https://purl.uniprot.org/taxonomy/1773)
- [BacDive M. tuberculosis record](https://bacdive.dsmz.de/pdf-view/170314)
- [UBERON:0001130 (ZFIN ontology browser)](https://watson.zfin.org/action/ontology/term/UBERON:0001130)
- [ICD-11 Tuberculosis of vertebral column (CISMeF)](https://www.cismef.org/page/detail/en/ICD11_MD_1306184139)
- [Musculoskeletal manifestations in tuberculosis (PMID 40089429)](https://pubmed.ncbi.nlm.nih.gov/40089429/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 34 |
| On topic | 21 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC9955044` *(abstract only)*: "Immunodeficiency, most notably HIV, and vitamin D deficiency are strongly implicated as risk factors"
  - closest text in source: "Research has implicated the risk factors for the susceptibility and severity of Pott's disease, such as HIV and immunosuppression, poverty, and malnutrition"
- `PMC:PMC9955044` *(abstract only)*: "substantial delay in diagnosis continues to be common even in developed nations"
  - closest text in source: "Tuberculosis (TB) prevalence is increasing in developed nations and continuing to cause significant mortality in low- and middle-income countries"
- `PMC:PMC9955044` *(abstract only)*: "Disc destruction leads to an anterior wedge of the involved vertebrae"
  - closest text in source: "The frequency, symptoms, and severity of the disease range by the location of the spine and the region of the affected vertebrae"
- `PMC:PMC5415616` *(abstract only)*: "can fully reflect human symptomatic TB"
  - Text part not found as substring: 'can fully reflect human symptomatic TB' (note: only abstract available for PMID:28522990, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:29026323` (1 mention) - Diagnostic accuracy of Xpert MTB/RIF assay for musculoskeletal tuberculosis: a meta-analysis.
  - shared terms: tuberculosis
- `PMC:PMC5627758` (5 mentions) - Diagnostic accuracy of Xpert MTB/RIF assay for musculoskeletal tuberculosis: a meta-analysis.
  - shared terms: tuberculosis
- `PMC:PMC5415616` (5 mentions) - Animal Models for Tuberculosis in Translational and Precision Medicine.
  - shared terms: tuberculosis

Weighed against this report's own most characteristic terms: `spinal`, `disease`, `joint`, `tuberculosis`, `skeletal`, `bone`, `infection`, `patient`, `treatment`, `extrapulmonary`, `kyphosis`, `gene`, `osteoarticular`, `genetic`, `deformity`, `hiv`, `pain`, `serie`, `spine`, `children`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 5 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0001130` (5 mentions) - the report calls it "vertebral column", "ZFIN ontology browser"; UBERON calls it **vertebral column**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0001130` - called "vertebral column", "ZFIN ontology browser"