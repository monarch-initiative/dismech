---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T07:15:45.977594'
end_time: '2026-12-09T07:24:23.140358'
duration_seconds: 517.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Contractures, Pterygia, and Spondylocarpotarsal Fusion Syndrome 1B
  mondo_id: MONDO:0020746
  category: Musculoskeletal Disorder
  causal_genes: MYH3
  omim_id: OMIM:618469
  synonyms: CPSFS1B; autosomal recessive MYH3-related spondylocarpotarsal synostosis
    syndrome; autosomal recessive MYH3-associated skeletal fusion syndrome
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
  web_search_requests: 8
  num_turns: 18
  total_cost_usd: 1.166052805
  session_id: b647bc1e-2355-4aa3-95d2-599c69410ef4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 116
  retrieval_calls: 114
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 5
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37492882
  relevance_assessed: 17
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 66
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 53
  labels_matching: 53
  not_configured: 3
  not_configured_terms:
  - ORPHA:3275
  - MGI:1339709
  - OMIM:618469
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Contractures, Pterygia, and Spondylocarpotarsal Fusion Syndrome 1B
- **MONDO ID:** MONDO:0020746 (if available)
- **Causal gene(s):** MYH3
- **OMIM:** OMIM:618469
- **Synonyms:** CPSFS1B; autosomal recessive MYH3-related spondylocarpotarsal synostosis syndrome; autosomal recessive MYH3-associated skeletal fusion syndrome
- **Category:** Musculoskeletal Disorder

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Contractures, Pterygia, and Spondylocarpotarsal Fusion Syndrome 1B** covering all of the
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

Still collecting sources: I'm pulling Europe PMC records for the key papers on recessive MYH3 disease.

**Scope:** This report covers MONDO:0020746 (contractures, pterygia, and variable skeletal fusions syndrome 1B), OMIM 618469. It is the **autosomal recessive** disorder caused by **biallelic variants in *MYH3*** (myosin heavy chain 3, embryonic myosin; HGNC:7573), not the dominant *MYH3* form (CPSFS1A, OMIM 178110) and not the *FLNB*-related spondylocarpotarsal synostosis.

**How the sources were gathered:** Direct access to PubMed and PMC full text was blocked: the PMC pages returned bot-check screens, and some APIs were refused by the network proxy. Abstracts therefore come from Europe PMC REST records. Quoted fragments were relayed by a page-fetching helper and are capped at about 125 characters each. The quotes taken from Zhao et al. 2022 came partly from a model-generated summary of the full text and are marked as such. Ontology IDs were looked up in EBI OLS4. Where nothing could be retrieved for a section, the section says so.

---

## 1. Disease Information

**Overview.** CPSFS1B is a rare, congenital, autosomal recessive myosinopathy within the spondylocarpotarsal synostosis (SCTS) spectrum. Its main features are:
- contractures of proximal and distal joints;
- pterygia (webbing) of the neck, elbows, fingers and/or knees;
- variable fusions of the vertebrae, carpal bones and tarsal bones.

OMIM states that it is caused by compound heterozygous *MYH3* mutation on 17p13 ([OMIM 618469](https://https.ncbi.nlm.nih.gov/omim/618469); [KEGG H02717](https://www.kegg.jp/entry/H02717)).

- Cameron-Christie et al. 2018 (PMID 29805041) defined the condition, describing SCTS as "characterized by intervertebral fusions and fusion of the carpal and tarsal bones."
- A 2026 spine paper calls it "a rare autosomal recessive musculoskeletal disorder caused by biallelic mutations in MYH3" (PMID 40848153).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0020746 (contractures, pterygia, and variable skeletal fusions syndrome 1B). OLS lists "…spondylocarpotarsal fusion syndrome 1B" as an exact synonym. |
| Parent concept | MONDO:0010094 (spondylocarpotarsal synostosis syndrome) |
| OMIM | 618469 (dominant counterpart: 178110) |
| KEGG Disease | H02717 ([link](https://www.kegg.jp/entry/H02717)) |
| MedGen | MedGen pages 1676457 / 401232 appeared in search results; I did not confirm which one maps to 1B. |
| Orphanet | No *MYH3*-specific ORPHA code was found. MedGen lists ORPHA:3275 for SCTS generally, in its *FLNB*-associated sense ([MedGen](https://ncbi.nlm.nih.gov/medgen/C1848934)). |
| ICD-10/ICD-11, MeSH | No disease-specific codes were retrieved. |

**Synonyms:** CPSFS1B; CPSKF1B (the abbreviation used in PMID 38444278); "contractures, pterygia, and variable skeletal fusions syndrome 1B" (PMID 32902138); autosomal recessive *MYH3*-related SCTS; recessive spondylocarpotarsal synostosis syndrome.

**Evidence base:** All knowledge comes from individual case reports and small case series, plus aggregated resources (OMIM, MONDO). No registry or EHR-derived data exist. The number of reported cases is about two dozen: 23 cases according to Zhang et al. 2026 (PMID 40848153), and "no more than two dozen" according to He et al. 2024 (PMID 38444278).

## 2. Etiology

**Causal factor.** The disease is purely genetic. Affected individuals carry biallelic *MYH3* variants, typically one of two combinations:
- **One null allele plus one hypomorphic allele.** The null allele is a truncating, frameshift or canonical-splice variant. The hypomorphic allele is classically the 5′-UTR splice-donor variant c.-9+1G>A (rs557849165).
- **Two loss-of-function or splice/missense alleles**, which can produce a more severe or even lethal form.

Cameron-Christie et al. 2018 (PMID 29805041) found that "nine had truncating mutations transmitted by unaffected parents, and six inherited the rs557849165 variant in trans." They concluded that truncating variants cause disease only when they are compound heterozygous with a second, hypomorphic allele.

**Genetic risk factors**
- **Carrier status of c.-9+1G>A.** gnomAD v4 gives an allele frequency of about 0.00114 overall and about 0.0075 in Finns (80/10,614 alleles), with no homozygotes. These figures come from variant-annotation pages (GeneBe/ClinVar) in search results ([genebe](https://genebe.net/variant/hg38/rs557849165); [ClinVar RCV001778906](https://ncbi.nlm.nih.gov/clinvar/RCV001778906/?cmd=HTOff)).
- Zhao et al. 2022 (from the summarized full text) reported the variant "has a minor allele frequency of 0.01 in the Finnish population" and was absent from their Chinese cohort.
- **Consanguinity** raises risk for the homozygous forms (PMIDs 38856159, 41180161).

**Environmental risk factors:** None are known.

**Protective factors and gene–environment interactions:** None have been reported. One relevant genetic observation is that heterozygous carriers of a single truncating allele are generally unaffected (PMID 29805041). Zgheib et al. 2026, however, reported a "subclinical phenotype" in some heterozygotes for other variants (PMID 41562327).

## 3. Phenotypes

Frequencies below come from:
- **Zhao et al. 2022:** 7 recessive families, with counts taken from the summarized full text (PMID 35169139);
- **Hakonen et al. 2020:** 4 patients (PMID 32902138);
- **Cameron-Christie et al. 2018:** the original series (PMID 29805041);
- OMIM.

All features are present from birth: HP:0003577 (Congenital onset). Inheritance: HP:0000007 (Autosomal recessive inheritance).

| Phenotype | HPO | Frequency / notes |
|---|---|---|
| Multiple joint contractures | HP:0002804 (Arthrogryposis multiplex congenita) | 7/7 families (Zhao). OMIM: consistent, involving the neck, shoulders, elbows, fingers, hips and knees. |
| Elbow / knee / hip / shoulder contractures | HP:0002987 (Elbow flexion contracture); HP:0006380 (Knee flexion contracture); HP:0003273 (Hip contracture); HP:0003044 (Shoulder flexion contracture) | Variable |
| Camptodactyly | HP:0012385 (Camptodactyly) | Common (finger contractures, per OMIM) |
| Limited neck movement | HP:0000466 (Limited neck range of motion) | Frequent |
| Pterygia | HP:0001059 (Pterygium); HP:0000465 (Webbed neck); HP:0009760 (Antecubital pterygium); HP:0009756 (Popliteal pterygium) | 4/4 in Hakonen ("multiple pterygia as an important feature"). Short neck and/or pterygium in 3/7 Zhao families. |
| Vertebral fusion / segmentation defects | HP:0002948 (Vertebral fusion); HP:0003422 (Vertebral segmentation defect) | 7/7 (Zhao); a defining feature |
| Carpal fusion | HP:0009702 (Carpal synostosis) | Variable, and fusion may appear with age |
| Tarsal fusion | HP:0008368 (Tarsal synostosis) | Variable |
| Scoliosis | HP:0002650 (Scoliosis) | 5/7 (Zhao). It can be severe: 100° thoracic curve (PMID 40848153). |
| Lordosis / kyphosis | HP:0003307 (Hyperlordosis); HP:0002808 (Kyphosis) | Reported (PMID 40848153) |
| Short stature | HP:0004322 (Short stature) | 5/7 (Zhao); overlaps in degree with dominant disease |
| Short neck | HP:0000470 (Short neck) | Common |
| Clubfoot | HP:0001762 (Talipes equinovarus) | Reported in the SCTS spectrum; frequency not retrieved |
| Developmental delay | — | 2/7 (Zhao), stated explicitly |
| Lethal fetal arthrogryposis with pterygia | HP:0001989 (Fetal akinesia sequence) | In fetuses with biallelic null variants (PMID 35484034) |
| Abnormal fetal vertebral bone density | — | Prenatal ultrasound sign (PMID 40600006) |
| Lingual dystonia | — | Seen with homozygous p.Glu1149Lys/p.Leu1587Pro, in an allelic distal arthrogryposis phenotype (PMID 41180161) |

**Quality of life:** No validated QoL instrument data exist. The main functional burdens are restricted mobility from contractures, deformity from progressive spinal disease, and possible restrictive breathing problems; restrictive lung function is inferred, not measured, in this cohort. After halo traction and osteotomy, one patient was able to carry out daily activities (PMID 40848153).

## 4. Genetic/Molecular Information

**Gene:** *MYH3*, HGNC:7573, located at 17p13.1 ([bioregistry HGNC:7573](https://bioregistry.io/HGNC:7573)). It encodes the embryonic skeletal myosin heavy chain (MyHC-emb), a protein with a motor domain and an IQ motif ([GeneCards](https://genecards.org/card/MYH3)). Reference transcript: NM_002470.4.

**Reported biallelic variants**

| Variant (NM_002470.4) | Type | Source |
|---|---|---|
| c.-9+1G>A (rs557849165) | 5′-UTR splice donor, hypomorphic | PMIDs 29805041, 32902138, 35169139, 40848153 |
| c.1053C>G p.(Tyr351Ter) | Nonsense | PMID 32902138 |
| c.3102+5G>C | Splice region | PMID 32902138 |
| c.3062delT p.(Leu1021*) + c.4244T>G p.(Leu1415Arg) | Frameshift + missense | PMID 35169139 |
| c.4000del p.(Leu1334Cysfs*75); c.5220_5223del p.(Ser1740Argfs*2); c.1002+1G>A; c.5658+3_5658+6del; c.4357-10G>A (each in trans with c.-9+1G>A) | Frameshift / splice | PMID 35169139 (summarized) |
| c.3249-9_3249-5delTCTTC + c.1582-6A>G | Intronic splice | PMID 35169139 (summarized) |
| c.3377A>G p.(Glu1126Gly) + c.5161-2A>C | Missense + canonical splice | PMID 38444278 |
| c.748C>T | Reported in the global cohort | PMID 40848153 |
| Homozygous frameshift; homozygous nonsense; missense + extended splice (lethal) | Null | PMID 35484034 |

**Variant classification:** ClinVar classifications could not be retrieved directly. c.-9+1G>A has a ClinVar record (RCV001778906).

**Germline origin:** All variants are germline; no somatic involvement has been reported.

**Functional consequences**
- c.-9+1G>A "disrupts splicing in the 5′ UTR but is still permissive of MYH3 translational initiation, albeit with reduced efficiency" (PMID 29805041). One summary reports that transcripts lacking exon 2 have about 54% of wild-type translational efficiency.
- In the lethal fetal series, minigene assays showed aberrant splicing and a near-complete loss of full-length transcript (PMID 35484034): "loss of MYH3 is associated with a lethal arthrogryposis phenotype."
- Zhao et al. 2022: the recessive missense p.(Leu1415Arg) "was found to alter the phosphorylation level of p38", indicating a non-canonical TGF-β pathway effect. Dominant variants instead reduced SMAD3 phosphorylation.
- He et al. 2024: p.Glu1126Gly "impaired the local hydrogen bond formation and impacted the TGF-B pathway," and c.5161-2A>C produced "multiple abnormal transcripts."

**Overall mechanism:** The disease reflects a reduced dosage of functional MyHC-emb (loss of function or hypomorph). Dominant *MYH3* disease, by contrast, typically involves missense variants that act through dominant-negative or gain-of-function effects ([Chong et al. 2015, PMID 25957469](https://pubmed.ncbi.nlm.nih.gov/25957469/)). There appears to be an allelic severity series: null/null may be lethal, null/hypomorph causes CPSFS1B, and a single null allele is usually unaffected.

**Not reported:** modifier genes, epigenetic changes, and chromosomal abnormalities. Exome capture often misses c.-9+1G>A (PMIDs 29805041, 32902138), which is a diagnostic issue rather than a structural one.

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious contributors have been described.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic *MYH3* variants (null + hypomorph such as c.-9+1G>A) **lead to** a marked reduction of MyHC-emb protein (shown by splicing and translation assays, PMIDs 29805041, 35484034).
2. Reduced MyHC-emb in fetal muscle **results in** abnormal embryonic and fetal myogenesis. In mice, Myh3 loss alters fiber size, number and type and dysregulates the progenitor and myoblast pools through FGF signalling (mouse evidence: Agarwal et al. 2020, *Development*, PMID 32094117 per PMC record PMC7157585).
3. Impaired fetal muscle function and reduced fetal movement **lead to** congenital contractures and pterygia (fetal akinesia). This step is inferred from the general arthrogryposis model. In its most severe form it is supported by lethal fetal akinesia with pterygia in null/null fetuses (PMID 35484034).
4. In parallel, *MYH3* deficiency **results in** altered signalling in the muscle–skeleton unit:
   - **Branch a:** increased YAP (Hippo pathway) activation, integrin and cytoskeletal pathway disruption, and fibrosis in Myh3-knockout mice (PMID 37492882): "increased YAP activation underlies the musculoskeletal defects seen in Myh3 knockout mice."
   - **Branch b:** altered TGF-β/p38 signalling (in vitro, PMIDs 35169139, 38444278).
5. These changes **lead to** abnormal vertebral segmentation and fusion and to carpal/tarsal synostosis. Myh3-null mice show "scoliosis and vertebral fusion" (PMID 37492882). How muscle-derived MyHC-emb deficiency produces bone fusion in humans is not fully demonstrated; candidates are mechanical (reduced fetal movement) and signalling (YAP/TGF-β) mechanisms.
6. Vertebral fusions and paraspinal muscle imbalance **result in** progressive scoliosis and lordosis, shortened trunk, and short stature (clinical, PMIDs 40848153, 35169139).

**Checklist summary**
- **Pathways:** GO:0035329 (hippo signaling); GO:0007179 (transforming growth factor beta receptor signaling pathway); FGF signalling (mouse).
- **Processes:** GO:0007519 (skeletal muscle tissue development); GO:0030239 (myofibril assembly); GO:0003009 (skeletal muscle contraction); GO:0048705 (skeletal system morphogenesis).
- **Protein dysfunction:** loss or reduced quantity of a motor protein with GO:0016887 (ATP hydrolysis activity) and GO:0051015 (actin filament binding) activities, which uses CHEBI:15422 (ATP).
- **Cell types:** CL:0000515 (skeletal muscle myoblast); CL:0002372 (myotube); CL:0008002 (skeletal muscle fiber); CL:0000594 (skeletal muscle satellite cell) (Pax7 normalized after YAP inhibition in mice); CL:0000057 (fibroblast) (fibrosis in mice); CL:0000138 (chondrocyte) and CL:0000062 (osteoblast) are presumed downstream in vertebral fusion (inferred).
- **Immune, metabolic, epigenetic, omics, single-cell, CRISPR screens:** no data. The mouse knockout study used transcriptomic/pathway analysis that showed integrin and cytoskeletal pathways most affected (PMID 37492882).

## 7. Anatomical Structures Affected

- **Primary tissue:** UBERON:0001134 (skeletal muscle tissue) of the developing fetus.
- **Skeletal involvement:** UBERON:0001130 (vertebral column), particularly UBERON:0002413 (cervical vertebra) and UBERON:0002347 (thoracic vertebra); UBERON:0001435 (carpal bone); UBERON:0001447 (tarsal bone).
- **Joints and soft tissue:** UBERON:0001490 (elbow joint); UBERON:0001485 (knee joint); UBERON:0001486 (hip joint); UBERON:0002389 (manual digit); UBERON:0000974 (neck) (pterygia).
- **Allelic phenotype:** UBERON:0001723 (tongue) (lingual dystonia, PMID 41180161).
- **Subcellular:** GO:0005859 (muscle myosin complex); GO:0032982 (myosin filament); GO:0030017 (sarcomere).
- **Lateralization:** Typically bilateral and multi-joint. Fusions are variable and segmental.

## 8. Temporal Development

- **Onset:** Congenital. Abnormalities can be detected prenatally: abnormal fetal spinal density and segmentation on ultrasound (PMID 40600006), and second-trimester lethal arthrogryposis (PMID 35484034).
- **Course:** Lifelong. Contractures are present at birth. Spinal deformity (scoliosis, lordosis) can progress through childhood and adolescence, as in the 100° curve treated surgically (PMID 40848153). In SCTS generally, carpal and tarsal fusions may become evident radiographically with age; *MYH3*-specific longitudinal data were not retrieved.
- **Remission:** None.
- **Critical periods:** Fetal myogenesis (cause). For intervention, early physiotherapy and surgical treatment of spinal deformity before curves become rigid would be the targets; this is inferred.
- **Natural history studies:** None exist.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (HP:0000007), with compound heterozygosity being the most common genotype.
- **Penetrance and expressivity:**
  - Penetrance appears high for null + hypomorph genotypes.
  - Expressivity is variable, ranging from mild distal arthrogryposis through classic CPSFS1B to lethal fetal akinesia.
  - Some heterozygotes show a subclinical phenotype (PMID 41562327), so the inheritance boundary is "still evolving."
- **Not reported:** anticipation and germline mosaicism.
- **Prevalence:** Unknown. About 23–24 cases have been published (PMIDs 40848153, 38444278).
- **Founder effect and geography:**
  - The hypomorphic allele is enriched in Finns: about 0.0075 in gnomAD v4 and 0.01 per Zhao et al. Carrier frequency ranges from about 1/70 to 1/430 across gnomAD populations. Calling this a founder effect is my inference; it is not stated in the sources.
  - Cases have been reported from New Zealand/Europe (PMID 29805041), Finland (PMID 32902138), China (PMIDs 35169139, 38444278, 40848153), Australia (PMID 35484034) and Canada/Europe (PMIDs 38856159, 41180161).
  - Zhang et al. 2026 reported "the first report of the c.-9 + 1G > A variant in the East Asian population."
- **Sex ratio:** No sex bias is expected (autosomal); no data exist.

## 10. Diagnostics

- **Clinical and imaging:**
  - Skeletal survey or radiographs of the spine, wrists and feet to look for vertebral, carpal and tarsal fusions.
  - Spinal CT/MRI for surgical planning.
  - Prenatal ultrasound may show abnormal vertebral density and segmentation (PMID 40600006).
- **Laboratory:** No biochemical biomarkers exist. EMG and muscle biopsy findings for this specific disease were not retrieved.
- **Genetic testing:**
  - Multigene arthrogryposis/skeletal panel or exome/genome sequencing. Panels include *MYH3*, *FLNB* and genes for multiple pterygium syndromes such as *CHRNG*.
  - **Key pitfall:** c.-9+1G>A lies in the 5′ UTR and "is typically not covered in routine whole exome sequencing." When only one *MYH3* null variant is found, laboratories should use genome sequencing or targeted Sanger sequencing of the 5′ UTR (PMIDs 29805041, 32902138).
  - RNA studies or minigene assays help classify splice variants (PMIDs 35484034, 38444278).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion tests are not indicated except to rule out other conditions.
- **Differential diagnosis:**
  - *FLNB*-related SCTS.
  - Escobar variant multiple pterygium syndrome (*CHRNG*); CPSFS1B can mimic it (PMID 32902138).
  - Lethal multiple pterygium / fetal akinesia.
  - Dominant *MYH3* disorders: CPSFS1A, Freeman–Sheldon syndrome (DA2A) and Sheldon–Hall syndrome (DA2B) ([Toydemir et al. 2006, PMID 16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/); [Chong et al. 2015, PMID 25957469](https://pubmed.ncbi.nlm.nih.gov/25957469/)). These show dominant transmission and typically missense variants.
  - Klippel–Feil syndrome.
- **Diagnostic criteria:** No formal criteria exist.
- **Screening:** No newborn screening. Cascade and carrier testing are possible once familial variants are known.

## 11. Outcome/Prognosis

- **Survival:**
  - Null/hypomorph patients survive into childhood and adulthood. Long-term survival data are lacking.
  - Biallelic loss of function can be lethal in the fetal period (PMID 35484034).
- **Morbidity:** Joint contractures, progressive spinal deformity, short stature, and in some cases developmental delay (2/7, PMID 35169139).
- **Recovery:** Deformity can be partly corrected with surgery. In one patient, scoliosis improved from 100° to 54° after halo traction and osteotomy, with good correction at 2 years (PMID 40848153).
- **Prognostic factors:** The main one is genotype severity, with two null alleles linked to lethality. No biomarkers exist.
- **QoL instrument data:** None.

## 12. Treatment

No disease-modifying or approved drug therapy exists, and no gene, cell or RNA therapies or clinical trials (NCT) for CPSFS1B were found. Management is supportive and orthopedic:
- **Physical therapy:** NCIT:C15302 (Physical Therapy).
- **Occupational therapy:** NCIT:C121351 (Occupational Therapy).
- **Orthopedic surgery** for contractures and spinal deformity: NCIT:C16186 (Orthopedic Surgical Procedure); NCIT:C157986 (Spinal Fusion); NCIT:C51903 (Osteotomy).
- **Preoperative halo traction** for rigid curves: NCIT:C219974 (Halo Traction). Reported outcome: correction from 100° to 54° plus a Smith-Petersen osteotomy (PMID 40848153).
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
- **Preclinical:** The YAP inhibitor CA3 in Myh3-knockout mice gave "increased muscle fiber size… increased grip strength, reduced fibrosis, and decline in scoliosis" (PMID 37492882). This is mouse evidence only and has not been tested in humans.
- **Pharmacogenomics:** Not applicable.
- **Allelic note:** IncobotulinumtoxinA plus physiotherapy has been reported in a child with an *MYH3* variant and paraparesis (PMID 39590565). This is not CPSFS1B-specific, and the abstract was not reviewed.

## 13. Prevention

- **Primary prevention:** None beyond reproductive options.
- **Genetic counseling:** Recurrence risk is 25% for carrier parents. Offer carrier testing that explicitly includes the 5′-UTR hypomorphic variant, prenatal diagnosis or preimplantation genetic testing for known familial variants, and ultrasound surveillance (vertebral density and segmentation, fetal movement) (PMIDs 40600006, 35484034).
- **Tertiary prevention:** Monitor for scoliosis progression and start physiotherapy early to limit contractures. This is inferred from SCTS practice; no guideline exists.
- **Not applicable:** vaccines, prophylaxis, and public-health measures.

## 14. Other Species / Natural Disease

- **Cattle (NCBITaxon:9913, *Bos taurus*), Limousine breed:** Recessive non-syndromic cleft palate is caused by "two fully linked mutations in exon 24 of the MYH3" (BTA19:g.29609623A>G and g.29609605-29609615del). The frameshift leads "to the loss-of-function of the MYH3 protein," with reduced mRNA and absent protein (Vaiman et al. 2022, PMID 36309651).
  - **Comparison with humans:** The cattle disease is also a recessive *MYH3* loss of function. Its phenotype is cleft palate rather than SCTS, which suggests species differences in craniofacial versus axial vulnerability (interpretive).
  - Not checked: a VBO ID for the breed and the OMIA entry.
- **Mouse ortholog:** *Myh3*, NCBI Gene 17883 (MGI:1339709) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/17883); [MGI](https://www.informatics.jax.org/marker/MGI:1339709)).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

- **Mouse (NCBITaxon:10090), germline *Myh3* knockout:**
  - Neonatal: altered muscle fiber size, number and type.
  - Partial embryonic lethality: Δ/Δ pups occurred at about 14% (17/126) rather than the expected 25%.
  - Non-cell-autonomous, FGF-mediated effects on the myogenic progenitor pool.
  - Adult scoliosis: "Adult Myh3 null mice exhibit scoliosis" (Agarwal et al. 2020, *Development* 147:dev184507, PMC7157585; the PMID in the PMC record is 32094117).
  - Adult knockouts "display SCTS phenotypes such as scoliosis and vertebral fusion," together with fibrosis and YAP activation that the inhibitor CA3 rescued (Bharadwaj et al. 2023, PMID 37492882).
- **How well the mouse models the disease:** It reproduces the axial features (scoliosis, vertebral fusion) and the muscle defects. Pterygia and carpal/tarsal fusion in mice were not reported in the abstracts. Complete knockout corresponds more closely to the human null/null genotype than to the null/hypomorph genotype.
- **Cellular models:**
  - Minigene splicing assays (PMIDs 35484034, 38444278).
  - Translation reporter assays (PMID 29805041).
  - Cell-based TGF-β/SMAD3/p38 phosphorylation assays (PMID 35169139).
- **Zebrafish:** No *myh3*-specific model for CPSFS1B was retrieved. A 2026 zebrafish Yap1 study links Yap1 to vertebral development and kyphoscoliosis (PMID 42207799); this is indirect evidence that was not reviewed.
- **Resources:** MGI (MGI:1339709).

---

### Key references (PMIDs)
- 29805041: Cameron-Christie et al., *Am J Hum Genet* 2018, the defining report
- 32902138: Hakonen et al., *Am J Med Genet A* 2020
- 35169139: Zhao et al., *NPJ Genom Med* 2022
- 35484034: Kamien et al., *Neuromuscul Disord* 2022
- 38444278: He et al., *Mol Genet Genomic Med* 2024
- 38856159: Morali et al., *Clin Genet* 2024
- 41180161: Mouraux et al., *Tremor Other Hyperkinet Mov* 2025
- 40600006: Blasi et al., *Australas J Ultrasound Med* 2025
- 40848153: Zhang et al., *Eur Spine J* 2026
- 41562327: Zgheib et al., *Clin Genet* 2026
- 37492882: Bharadwaj et al., *EMBO Mol Med* 2023
- 32094117: Agarwal et al., *Development* 2020 (PMID as given in the PMC record)
- 36309651: Vaiman et al., *Genet Sel Evol* 2022
- Dominant-form comparators: 25957469 (Chong et al. 2015); 16642020 (Toydemir et al. 2006)

**Web sources:** [OMIM 618469](https://https.ncbi.nlm.nih.gov/omim/618469) · [KEGG H02717](https://www.kegg.jp/entry/H02717) · [MGI OMIM:618469](https://www.informatics.jax.org/disease/OMIM:618469) · [bioregistry HGNC:7573](https://bioregistry.io/HGNC:7573) · [GeneCards MYH3](https://genecards.org/card/MYH3) · [MedlinePlus MYH3](https://medlineplus.gov/genetics/gene/myh3) · [GeneBe rs557849165](https://genebe.net/variant/hg38/rs557849165) · [ClinVar RCV001778906](https://ncbi.nlm.nih.gov/clinvar/RCV001778906/?cmd=HTOff) · [humandiseasegenes.nl MYH3](https://humandiseasegenes.nl/myh3-autosomal-dominant/professionals/molecular-characteristics) · [MedGen C1848934](https://ncbi.nlm.nih.gov/medgen/C1848934) · [PMC7157585](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157585) · [NCBI Gene 17883](https://www.ncbi.nlm.nih.gov/gene/17883) · [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37492882`: "increased muscle fiber size… increased grip strength, reduced fibrosis, and decline in scoliosis"
  - closest text in source: "This led to increased muscle fiber size, rescue of most muscle fiber type alterations, normalization of the satellite cell marker Pax7 levels, increased grip strength, reduced fibrosis, and decline in scoliosis in Myh3 knockout mice"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 53 |
| Terms named correctly | 53 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** Autosomal recessive"
- `MGI:1339709` - called "Mouse ortholog:** *Myh3*, NCBI Gene 17883", "Resources:** MGI"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:3275` (1 mention)
- `MGI:1339709` (4 mentions), reported as "Mouse ortholog:** *Myh3*, NCBI Gene 17883", "Resources:** MGI"
- `OMIM:618469` (3 mentions)

66 of 70 terms resolved to a current term; the rest could not be looked up either way.