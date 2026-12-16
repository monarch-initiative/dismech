---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T04:11:18.652233'
end_time: '2026-11-30T04:14:18.093607'
duration_seconds: 179.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Basidiobolomycosis
  mondo_id: MONDO:0000302
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Basidiobolus disease or disorder; Basidiobolus infectious disease; Basidiobolus
    caused disease or disorder; infection by Basidiobolus; infection caused by Basidiobolus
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
  web_search_requests: 14
  num_turns: 19
  total_cost_usd: 0.9085215999999998
  session_id: ac0d9e2b-2b2b-4ae9-8ac6-963566e90729
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 18
  retrieval_calls: 15
  assistant_text_blocks: 3
citation_count: 42
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:27109491
  relevance_assessed: 20
  on_topic: 8
  off_topic: 2
  off_topic_references:
  - PMC:PMC90343
  - PMC:PMC185542
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 27
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 2
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0000302
    reported_labels:
    - basidiobolomycosis
    - MONDO
    ontology_label: basidiobolomycosis
  - term_id: UBERON:0002048
    reported_labels:
    - Retroperitoneum and lung
    ontology_label: lung
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Basidiobolomycosis
- **MONDO ID:** MONDO:0000302 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Basidiobolus disease or disorder; Basidiobolus infectious disease; Basidiobolus caused disease or disorder; infection by Basidiobolus; infection caused by Basidiobolus
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Basidiobolomycosis** covering all of the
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


## Output

Let me try PubMed E-utilities directly for PMIDs and abstracts.

Still gathering sources; a few more searches on treatment, pediatric series and identifiers, then I'll write the report.

**Scope and interpretation:** This report covers MONDO:0000302 (basidiobolomycosis), an infection caused by fungi of the genus *Basidiobolus* (mainly *B. ranarum*). It is not a genetic disease, so there is **no causal human gene**. That matches the "not recorded" gene and OMIM fields in the request.

**Method note:** I could not reach PubMed E-utilities directly because shell access was denied in this run. All facts below come from web search results that returned summaries of abstracts and full texts. Text in quotation marks is the wording those tools returned. Check it against the original abstracts before you use it as an exact "abstract quote" in the knowledge base. Each claim is cited with a PMID, a PMC ID or a URL. Where no source was retrieved, the section says so.

---

## 1. Disease Information

**Overview.** Basidiobolomycosis is one of two forms of entomophthoramycosis (also spelled entomophthoromycosis), a mycosis caused by fungi of the order Entomophthorales; the other form is conidiobolomycosis ([StatPearls, PMID 34033391](https://pubmed.ncbi.nlm.nih.gov/34033391/); [Wikipedia](https://Www.Wikipedia.org/wiki/Entomophthoramycosis)).
- The classic form is a chronic subcutaneous infection of children in the tropics.
- A gastrointestinal form (GIB) is increasingly recognized and often mimics cancer or inflammatory bowel disease ([Vilela & Mendoza 2018, PMID 30158298, PMC6148186](https://pmc.ncbi.nlm.nih.gov/articles/PMC6148186)).
- Vilela & Mendoza note that *B. ranarum* infection "is restricted to subcutaneous tissues but may be involved in intestinal and disseminated infections". They add that its "early diagnosis remains challenging due to clinical similarities to other intestinal diseases."

**Identifiers**

| System | Identifier | Source and status |
|---|---|---|
| MONDO | MONDO:0000302 | Given in the request |
| ICD-11 | 1F21 Basidiobolomycosis (1F26 is conidiobolomycosis) | [KEGG H01503](https://www.kegg.jp/entry/H01503); [KEGG H02032](https://www.kegg.jp/entry/H02032+-ja) |
| ICD-10 | B46.8 "Other zygomycoses" | [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/b46-8). The mapping to basidiobolomycosis is inferred, not confirmed. |
| MeSH | D020096, where entomophthoramycosis is an entry term; D020091 is the fungal order Entomophthorales | [MeSH D020096](https://meshb.nlm.nih.gov/record/ui?ui=D020096); [MeSH D020091](https://meshb.nlm.nih.gov/record/ui?ui=D020091) |
| KEGG Disease | H02032 (entomophthoramycosis) | [KEGG](https://www.kegg.jp/entry/H02032+-ja) |
| OMIM | Not applicable (not a Mendelian disease) | — |
| Orphanet | No ORPHA code was retrieved | — |

**Synonyms:**
- Basidiobolus infection, infection caused by Basidiobolus
- Subcutaneous phycomycosis or subcutaneous zygomycosis (historical names)
- Entomophthoramycosis basidiobolae
- Gastrointestinal basidiobolomycosis (GIB) for the gut form

**Source of the data.** The information is aggregated from case reports, case series and literature reviews. No EHR or registry data were found.

## 2. Etiology

**Causal factor (infectious).**
- The disease is caused by *Basidiobolus* species, which belong to the order Entomophthorales.
- *Basidiobolus* species live in soil and in the droppings of insects, reptiles and amphibians in tropical and subtropical areas ([PMID 30158298](https://pmc.ncbi.nlm.nih.gov/articles/PMC6148186)).
- Pathogenic species:
  - *B. ranarum*, the main human pathogen. Older literature also uses *B. haptosporus* and *B. meristosporus* ([PMC3010656](https://pmc.ncbi.nlm.nih.gov/articles/PMC3010656)).
  - *B. omanensis* sp. nov., which caused angioinvasive abdominal disease in a 20-year-old man in Oman (holotype CBS 146281) ([Al-Hatmi et al. 2021, PMC8400364](https://pmc.ncbi.nlm.nih.gov/articles/PMC8400364)).
  - *B. arizonensis*, a novel species described in a dog ([PMC11420620](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11420620/)).

**Risk factors (environmental).**
- **Residence in endemic areas.** In the Arizona case-control study, case-patients had lived in Arizona longer than controls: OR = 1.1 per additional year of residence, p = 0.03 ([CDC MMWR 1999](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm4832a3.htm)).
- **Reduced gastric acidity.** Lyon et al. found that "potential risk factors included prior ranitidine use and longer residence in Arizona" ([Lyon et al., Clin Infect Dis 2001;32:1448-55, PMID 11317246](https://searchworks.jioinstitute.edu.in/articles/cmedm__11317246)). The proposed mechanism is that lower gastric acid lets the organism survive past the pylorus. Gardening and dog ownership did not reach statistical significance, but the study was small (7 cases, 28 controls) ([PMC3885966](https://pmc.ncbi.nlm.nih.gov/articles/PMC3885966)).
- **Age and sex.** The disease is more common in males and in children. Among 102 GIB cases, 74.5% were male and 41.2% were children ([Pezzani et al. 2019, PMID 30660554](https://air.unimi.it/bitstream/2434/635956/2/pagination_TMAID_1378.pdf)).
- **Subcutaneous form.** It mainly affects children and adolescents in rural tropical settings ([dspace.uac.bj](https://dspace.uac.bj/bitstreams/3260b9c6-c303-4aaf-b213-8f39745037a4/download)). Minor trauma or inoculation is presumed to be the entry route; this was not specifically retrieved.
- **Host immune status.** Most patients are immunocompetent. The Geramizadeh 2015 review deliberately covered only immunocompetent hosts ([PMC4359942](https://pmc.ncbi.nlm.nih.gov/articles/PMC4359942)).

**Genetic risk and protective factors:** None reported. No GWAS, ClinVar or modifier-gene data exist.
**Environmental protective factors:** None established.
**Gene-environment interactions:** Not characterized.

## 3. Phenotypes

The frequencies below come from 102 GIB cases ([Pezzani 2019, PMID 30660554](https://air.unimi.it/bitstream/2434/635956/2/pagination_TMAID_1378.pdf)) unless another source is given.

| Phenotype | Suggested HPO term | Frequency and characteristics |
|---|---|---|
| Abdominal pain (GIB) | HP:0002027 Abdominal pain | 86.3% |
| Fever | HP:0001945 Fever | 40.2% |
| Abdominal mass | HP:0031500 Abdominal mass (verify ID) | 30.4%; often mistaken for a malignancy |
| Peripheral eosinophilia | HP:0001880 Eosinophilia | 85.7% (Pezzani); "at least two-thirds" of cases according to a Mayo Clinic clinician quoted in the press ([Mayo News](https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-reports-emerging-fungal-infection-in-southwest-that-mimics-cancer/)); described as newly recognized in the CDC 1999 report |
| Inflammatory mass of stomach or colon extending to adjacent organs, e.g. the pancreas | HP:0002242 Abnormal intestinal morphology (approximate) | CDC 1999 |
| Hepatic involvement (pediatric) | HP:0410042 Abnormal liver morphology | Associated with a complicated course in the 2025 Saudi pediatric series ([Sci Rep 2025](https://library.kab.ac.ug/Record/doaj-art-b812e1f1a0264a159a3a400da224fc07/Description)) |
| Firm, painless subcutaneous swelling of the thigh, buttock or trunk (subcutaneous form) | HP:0001482 Subcutaneous nodule | The main sign of this form; occurs in children and has been reported from 1 month of age ([PMC4359942](https://pmc.ncbi.nlm.nih.gov/articles/PMC4359942); [PMC5611946](https://pmc.ncbi.nlm.nih.gov/articles/PMC5611946)) |
| Presentation resembling Crohn's disease | — | Shaikh 2016 ([PMID 27109491](https://pesquisa.bvsalud.org/portal/resource/e/mdl-27109491)) |

- Other sites reported: retroperitoneal, pulmonary, nasal and disseminated disease ([PMID 27109491](https://pesquisa.bvsalud.org/portal/resource/e/mdl-27109491)).
- Severity ranges from a localized swelling in the subcutaneous form to severe or fatal disease in the GI and disseminated forms.
- Disease is generally progressive without treatment.
- Quality-of-life data (EQ-5D, SF-36): none found.

## 4. Genetic/Molecular Information

**Host.** There are no causal genes, pathogenic variants, modifier genes, epigenetic findings or chromosomal abnormalities. All of these fields are not applicable.

**Pathogen genomics.**
- The *B. meristosporus* reference strain CBS 931.73 (from gecko dung, Ivory Coast) has been sequenced. Reported figures are about 89.5 Mb assembly size and about 16,111 genes ([PMC7466969](https://pmc.ncbi.nlm.nih.gov/articles/PMC7466969)).
- Tabima et al. 2020 found that *Basidiobolus* genomes are enriched in secondary-metabolite genes for siderophore, surfactin-like and terpene-cyclase products. This expansion is "partially due to horizontal gene transfer from bacteria, likely as a consequence of its ecology as an amphibian gut endosymbiont" ([Tabima et al., G3 2020, PMID 32727924](https://pubmed.ncbi.nlm.nih.gov/32727924/)).
- A 2025 preprint sequenced 19 new isolates and suggests some may be undescribed species ([bioRxiv 2025.03.31.646025](https://www.biorxiv.org/content/10.1101/2025.03.31.646025.full.pdf)).

## 5. Environmental Information

- **Infectious agent:** *Basidiobolus ranarum* and related species.
  - Phylum Zoopagomycota (or Entomophthoromycota), order Entomophthorales or Basidiobolales.
  - NCBI Taxon IDs were not retrieved in this run; look them up for genus *Basidiobolus* and for *B. ranarum*.
- **Environmental reservoirs:** soil, decaying vegetation, and the gut and feces of amphibians, reptiles and insects ([PMID 30158298](https://pmc.ncbi.nlm.nih.gov/articles/PMC6148186)).
- **Exposure:** probably ingestion for GIB, and possibly direct inoculation through minor rectal trauma ([UnB case report](https://www.repositorio.unb.br/bitstream/10482/26332/1/ARTIGO_CaseReportSubcutaneous.pdf)).
- **Lifestyle factor:** acid-suppressive medication, specifically ranitidine ([PMID 11317246](https://searchworks.jioinstitute.edu.in/articles/cmedm__11317246)).

## 6. Mechanism / Pathophysiology

**Causal chain.** Most of this chain is inferred from histopathology. Experimental data are minimal.

1. Exposure to *Basidiobolus* in soil, animal feces or contaminated material leads to entry of the fungus into the host, by ingestion for GIB or through a skin breach for the subcutaneous form. *Inferred* ([PMC6148186](https://pmc.ncbi.nlm.nih.gov/articles/PMC6148186); [UnB](https://www.repositorio.unb.br/bitstream/10482/26332/1/ARTIGO_CaseReportSubcutaneous.pdf)).
2. In the stomach, reduced gastric acidity (for example from H2 blockers) allows the organism to survive past the pylorus and results in colonization of the gut wall. *Inferred from the case-control association* ([PMID 11317246](https://searchworks.jioinstitute.edu.in/articles/cmedm__11317246); [PMC3885966](https://pmc.ncbi.nlm.nih.gov/articles/PMC3885966)).
3. Hyphae invade tissue, possibly helped by fungal proteases. This is *hypothesized* and was not demonstrated in the retrieved sources ([UnB](https://www.repositorio.unb.br/bitstream/10482/26332/1/ARTIGO_CaseReportSubcutaneous.pdf)).
4. The host mounts an eosinophil-rich granulomatous inflammatory response. Eosinophil-derived material coats the hyphae, which results in the **Splendore-Hoeppli phenomenon**, an eosinophilic halo that stains with PAS ([PMC3885966](https://pmc.ncbi.nlm.nih.gov/articles/PMC3885966)). This is *demonstrated histologically*.
5. Ongoing granulomatous inflammation with necrotizing granulomas and eosinophilic microabscesses ([PMC88148](https://pmc.ncbi.nlm.nih.gov/articles/PMC88148)) leads to thickening of the bowel wall and an inflammatory mass. That mass produces abdominal pain, palpable masses and obstruction, and mimics cancer or IBD.
   - **Branch A, subcutaneous form:** chronic granulomatous inflammation stays in subcutaneous tissue and results in a slowly enlarging, firm swelling.
   - **Branch B, GIB or *B. omanensis*:** the infection extends into neighbouring organs such as the pancreas and liver, invades blood vessels (angioinvasion, [PMC8400364](https://pmc.ncbi.nlm.nih.gov/articles/PMC8400364)), and leads to dissemination and death.
6. A systemic type-2-like inflammatory response is shown by peripheral eosinophilia, the most frequent laboratory abnormality (85.7%). The upstream cytokines (for example IL-5) are *not established* in the retrieved literature.

**Detail and checklist:**
- **Molecular pathways:** no host signaling data found. The fungus carries siderophore-producing genes ([PMID 32727924](https://pubmed.ncbi.nlm.nih.gov/32727924/)), which suggests iron acquisition as a candidate virulence factor (*computational inference*).
- **Suggested GO terms:**
  - GO:0002544 chronic inflammatory response
  - GO:0002432 granuloma formation
  - GO:0072677 eosinophil migration
  - GO:0043308 eosinophil degranulation
  - GO:0050832 defense response to fungus
- **Suggested CL terms:**
  - CL:0000771 eosinophil
  - CL:0000235 macrophage
  - CL:0000453 Langerhans cell is **not** relevant; use instead CL:0000449 epithelioid cell (verify ID) or multinucleated giant cell CL:0000647
  - CL:0000775 neutrophil
- **Omics, single-cell, CRISPR and similar data:** none available.

## 7. Anatomical Structures Affected

- **Primary sites:**
  - Colon (UBERON:0001155) and stomach (UBERON:0000945). Small intestine and rectum (UBERON:0001052) are also involved, as in the canine coloproctitis case.
  - Subcutaneous tissue (UBERON:0002072) of the thigh, buttock and trunk.
- **Secondary involvement:**
  - Liver (UBERON:0002107) and pancreas (UBERON:0001264) ([CDC 1999](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm4832a3.htm))
  - Retroperitoneum and lung (UBERON:0002048), from [PMID 27109491](https://pesquisa.bvsalud.org/portal/resource/e/mdl-27109491)
  - Nasal cavity
  - Disseminated disease
- **Tissue level:** connective tissue and the bowel wall (submucosa and muscularis), with blood vessels involved in the angioinvasive form.
- **Subcellular level:** not applicable. The fungus is extracellular; GO:0005576 extracellular region.
- **Lateralization:** subcutaneous lesions are usually unilateral; no quantitative data were found.

## 8. Temporal Development

- **Onset:** subacute to chronic and insidious. In the Saudi pediatric series, 76% of patients were aged ≤6 years ([Sci Rep 2025](https://library.kab.ac.ug/Record/doaj-art-b812e1f1a0264a159a3a400da224fc07/Description)). Adults are affected in Arizona and the Middle East.
- **Progression:**
  - Progressive inflammatory masses. One dog had a 3.5-month clinical course ([PMC11420620](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11420620/)).
  - No formal staging system exists.
- **Remission:** remission depends on treatment. Complete cure without relapse has been reported after antifungal therapy ([J Pediatr Surg Case Rep 2020](https://doaj.org/article/179d4238d4674eac964c9c3745611158); [2022](https://doaj.org/article/5e388d6ba788470f806b71f00b1777a2)).
- **Critical window:** early diagnosis lets patients be cured with medical therapy alone, without surgery ([Saudi J Med Med Sci 2017](https://doaj.org/article/57db11b587ed4dacadbf84d6d19cd075)).

## 9. Inheritance and Population

- **Inheritance:** not applicable (infectious). Penetrance, anticipation, founder effects and carrier frequency do not apply.
- **Prevalence and incidence:** not established. The disease is rare and probably under-diagnosed ([PMC4359942](https://pmc.ncbi.nlm.nih.gov/articles/PMC4359942)).
- **Geography:**
  - Subcutaneous form: sub-Saharan Africa (Ghana, Benin, Togo), India, Indonesia and Myanmar ([PMC6137730](https://pmc.ncbi.nlm.nih.gov/articles/PMC6137730); [PMC5611946](https://pmc.ncbi.nlm.nih.gov/articles/PMC5611946)).
  - GI form: the US Southwest (Arizona), Saudi Arabia, Iran, Iraq, Kuwait, Oman, Egypt, Thailand and Australia ([PMID 27109491](https://pesquisa.bvsalud.org/portal/resource/e/mdl-27109491)).
  - Of 44 cases in Vikram et al., "19 patients [43%], of whom 17 [89%] were from Arizona" and 11 (25%) were from Saudi Arabia ([PMID 22441651](https://www.pubmed.gov/22441651/)).
  - Pezzani 2019 calls GIB "an emerging intestinal mycosis among immunocompetent patients living in the Middle East and Arizona."
- **Sex ratio:** mostly male, 74.5% in GIB (Pezzani) and about 64% in the Saudi pediatric series.
- **Clusters:** 7 cases in Arizona between April 1994 and May 1999, including 4 between December 1998 and May 1999 ([PMID 11317246](https://searchworks.jioinstitute.edu.in/articles/cmedm__11317246)).

## 10. Diagnostics

- **Histopathology (key test):**
  - Broad, thin-walled, sparsely septate hyphae surrounded by Splendore-Hoeppli eosinophilic material.
  - Granulomas with many eosinophils and eosinophilic microabscesses.
  - Hyphae stain with H&E and PAS ([PMC3885966](https://pmc.ncbi.nlm.nih.gov/articles/PMC3885966); [PMC88148](https://pmc.ncbi.nlm.nih.gov/articles/PMC88148)).
  - The Splendore-Hoeppli phenomenon is **not specific**: it also occurs in sporotrichosis, blastomycosis and schistosomiasis ([StatPearls](https://www.statpearls.com/point-of-care/131044)).
- **Culture:** "a definitive diagnosis requires culture of *B. ranarum* from clinical or surgical specimens, but a probable diagnosis can be made based on histopathologic appearance" ([CDC 1999](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm4832a3.htm)). Shaikh 2016 also names culture as the definitive method.
- **Molecular identification:** sequencing of ITS and LSU rDNA ([PMC8400364](https://pmc.ncbi.nlm.nih.gov/articles/PMC8400364)).
- **Laboratory:** complete blood count to look for eosinophilia (LOINC 26449-9 eosinophils per volume; verify).
- **Imaging:** contrast CT of the abdomen shows bowel-wall thickening and an inflammatory mass ([Cureus 2024](https://assets.cureus.com/uploads/case_report/pdf/286678/20241227-982911-7gbuve.pdf)).
- **Differential diagnosis:** intra-abdominal malignancy was the leading working diagnosis in 43% of cases ([PMID 22441651](https://www.pubmed.gov/22441651/)). Others include:
  - Crohn's disease and other inflammatory bowel disease
  - Peptic ulcer disease
  - Diverticulitis
  - Gastroenteritis
  - Intestinal tuberculosis
  - Mucormycosis
  - Conidiobolomycosis
  - Sources for the list: [PMID 11317246](https://searchworks.jioinstitute.edu.in/articles/cmedm__11317246); [PMID 27109491](https://pesquisa.bvsalud.org/portal/resource/e/mdl-27109491)
- **Genetic testing, screening and omics-based diagnostics:** not applicable. No validated serology was retrieved.

## 11. Outcome/Prognosis

- **Mortality:**
  - 8 of 44 patients (18%) died in Vikram et al. ([PMID 22441651](https://www.pubmed.gov/22441651/)).
  - An unfavourable outcome occurred in 18.6% of 102 GIB cases ([PMID 30660554](https://air.unimi.it/bitstream/2434/635956/2/pagination_TMAID_1378.pdf)).
- **Favourable outcomes:**
  - All Arizona patients treated with surgery plus itraconazole survived ([Mayo/MDedge report](https://mdedge.com/internalmedicinenews/article/12035/gastroenterology/unexplained-gi-fungal-infections-seen-arizona)).
  - Saudi pediatric series reported complete recovery after antifungal therapy.
- **Poor-prognosis factors:**
  - Liver involvement ([Sci Rep 2025](https://library.kab.ac.ug/Record/doaj-art-b812e1f1a0264a159a3a400da224fc07/Description))
  - Delayed or wrong diagnosis ([Cureus 2024](https://assets.cureus.com/uploads/case_report/pdf/286678/20241227-982911-7gbuve.pdf))
  - Angioinvasion or dissemination
- **Not available:** quality-of-life data, prognostic biomarkers and 5- or 10-year survival figures.

## 12. Treatment

- **Antifungals:** suggested NCIT intervention terms should be looked up and verified for each drug.
  - **Itraconazole:** the most commonly used drug, given for months.
  - **Voriconazole:** monotherapy is reported as "highly effective" in pediatric GIB (Saudi series, 2025), and medical therapy without surgery can be curative when the disease is diagnosed early ([Saudi J Med Med Sci 2017](https://doaj.org/article/57db11b587ed4dacadbf84d6d19cd075)).
  - **Ketoconazole, potassium iodide and co-trimoxazole:** traditional treatments for the subcutaneous form ([PMC5611946](https://pmc.ncbi.nlm.nih.gov/articles/PMC5611946)).
  - **Triazoles in children:** reported to work well with fewer side effects ([PMC11444429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11444429)).
  - **Combination antifungal therapy with surgery:** used in most reported GIB cases ([Bahrain Med Bull 2026](https://bahrainmedicalbulletin.com/June_2026/BMB-25-1074.pdf)).
- **Surgery:** resection plus antifungal therapy was used in 77.5% of GIB cases ([PMID 30660554](https://air.unimi.it/bitstream/2434/635956/2/pagination_TMAID_1378.pdf)). Surgery has "a selective role depending on location, organism and extent" ([PMID 27109491](https://pesquisa.bvsalud.org/portal/resource/e/mdl-27109491)).
- **In vitro susceptibility:**
  - Amphotericin B is active against many isolates. For *B. omanensis*, the amphotericin B MIC was 1 µg/mL, while fluconazole was >64 µg/mL and itraconazole, voriconazole and the echinocandins were >16 µg/mL ([PMC8400364](https://pmc.ncbi.nlm.nih.gov/articles/PMC8400364)).
  - One *B. ranarum* case did not respond to amphotericin B; that isolate had an amphotericin B MIC of 4 µg/mL and an itraconazole MIC of 8 µg/mL ([PMC90343](https://pmc.ncbi.nlm.nih.gov/articles/PMC90343)).
  - An older study found ketoconazole the most active drug ([PMC185542](https://pmc.ncbi.nlm.nih.gov/articles/PMC185542)).
  - Preprint data suggest activity of artesunate, chloramphenicol and co-trimoxazole ([bioRxiv 2021.01.11.426312](https://www.biorxiv.org/content/10.1101/2021.01.11.426312.full.pdf)).
- **Not applicable or none found:**
  - Pharmacogenomics: no specific data. CYP2C19 effects on voriconazole are general and were not retrieved for this disease.
  - Gene, cell, RNA and immune therapies: not applicable.
  - Registered clinical trials: none found.
  - Formal treatment guidelines: none retrieved. Management is based on case series.

## 13. Prevention

- **No vaccine or prophylaxis.**
- **Primary prevention (inferred, not evidence-based):**
  - Less exposure to soil and animal feces.
  - Caution with acid suppression in endemic areas, based on the ranitidine association.
- **Secondary prevention:** clinicians in endemic areas should keep GIB in mind for any abdominal mass with eosinophilia, and should obtain a biopsy and culture before major resection ([Mayo News](https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-reports-emerging-fungal-infection-in-southwest-that-mimics-cancer/)).
- **Public health:** the 1999 cluster was investigated through CDC and Arizona surveillance ([CDC MMWR 1999](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm4832a3.htm)).
- **Genetic counseling:** not applicable.

## 14. Other Species / Natural Disease

- **Dogs** (*Canis lupus familiaris*, NCBI Taxon 9615):
  - A 6-year-old boxer mix in Arizona developed pyogranulomatous coloproctitis caused by *B. arizonensis*. It did not respond to diet, antibiotics or steroids and was euthanized ([PMC11420620](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11420620/)).
  - A French Bulldog with eosinophilic proctitis caused by *B. ranarum* improved on itraconazole, terbinafine and prednisone ([AGRIS](https://agris.fao.org/search/en/records/675adeb90ce2cede71d3b9a7)).
- **Horses** (*Equus caballus*, Taxon 9796): ulcerative ventral midline lesions caused by *B. haptosporus*, treated with surgery and potassium iodide (1985) ([MadBarn summary](https://madbarn.com/research/phycomycosis-caused-by-basidiobolus-haptosporus-in-two-horses)).
- **Other hosts:** nasopharyngeal and subcutaneous disease in dogs and horses, and rare disseminated disease in a mandrill ([MSD Vet Manual](https://www.msdvetmanual.com/veterinary/generalized-conditions/fungal-infections/zygomycosis)).
- **Comparative pathology:** the same eosinophilic and pyogranulomatous inflammation is seen in dogs and humans.
- **Zoonotic potential:** no transmission between animals and humans has been reported. Both are infected from the environment, and amphibians and reptiles act as reservoirs rather than vectors ([PMC6148186](https://pmc.ncbi.nlm.nih.gov/articles/PMC6148186)).
- **Breed predisposition and orthologous genes:** not applicable or none known.

## 15. Model Organisms

No established animal model of basidiobolomycosis was found in the retrieved literature, and no genetic models such as knockouts exist. Available research resources are:
- Fungal isolates in culture collections, such as CBS 931.73 and CBS 146281.
- Genomes in JGI MycoCosm ([PMC7466969](https://pmc.ncbi.nlm.nih.gov/articles/PMC7466969)).
- In vitro antifungal susceptibility testing.

Naturally infected dogs are the closest comparative system. Experimental infection models should be confirmed by a targeted PubMed search before this field is filled.

---

### Key references
- Lyon GM et al. Clin Infect Dis 2001;32:1448-55. PMID 11317246
- Vikram HR et al. Clin Infect Dis 2012. PMID 22441651
- Geramizadeh B et al. Iran J Med Sci 2015. PMC4359942
- Shaikh N et al. Clin Microbiol Infect 2016;22:688-94. PMID 27109491
- Vilela R, Mendoza L. Clin Microbiol Rev 2018;31:e00014-18. PMID 30158298
- Pezzani MD et al. Travel Med Infect Dis 2019;31:101378. PMID 30660554
- Tabima JF et al. G3 2020. PMID 32727924
- Al-Hatmi AMS et al. J Fungi 2021 (*B. omanensis*). PMC8400364
- CDC MMWR 1999;48(32):702-5 (mm4832a3)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 8 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27109491` *(abstract only)*: "a selective role depending on location, organism and extent"
  - closest text in source: "Surgery plays a selective role in the management of entomophthoramycosis, depending upon location, organism and extent of the infection."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC90343` (3 mentions) - In vitro activities of approved and investigational antifungal agents against 44 clinical isolates of basidiomycetous fungi.
  - shared terms: none
- `PMC:PMC185542` (3 mentions) - In vitro susceptibilities of human and wild-type isolates of Basidiobolus and Conidiobolus species.
  - shared terms: basidiobolus

Weighed against this report's own most characteristic terms: `disease`, `gib`, `subcutaneous`, `found`, `form`, `ranarum`, `serie`, `arizona`, `basidiobolus`, `pediatric`, `genetic`, `gene`, `inflammatory`, `mass`, `saudi`, `sci`, `pmc8400364`, `caused`, `infection`, `abdominal`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 5 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0000302` (2 mentions) - the report calls it "basidiobolomycosis", "MONDO"; MONDO calls it **basidiobolomycosis**
- `UBERON:0002048` (1 mention) - the report calls it "Retroperitoneum and lung"; UBERON calls it **lung**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002072` (1 mention) - the report calls it "Subcutaneous tissue"; UBERON calls it **hypodermis**, and lists "subcutaneous tissue" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0000302` - called "basidiobolomycosis", "MONDO"