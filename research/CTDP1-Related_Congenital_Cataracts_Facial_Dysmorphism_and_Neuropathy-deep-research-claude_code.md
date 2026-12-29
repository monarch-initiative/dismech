---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:07:35.151911'
end_time: '2026-12-04T14:16:28.963786'
duration_seconds: 533.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CTDP1-Related Congenital Cataracts, Facial Dysmorphism, and Neuropathy
  mondo_id: MONDO:0011402
  category: Mendelian
  causal_genes: CTDP1
  omim_id: OMIM:604168
  synonyms: CCFDN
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
  web_search_requests: 7
  num_turns: 18
  total_cost_usd: 1.1495311000000004
  session_id: 5cae939a-25e4-40f7-af05-77428a329107
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 57
  retrieval_calls: 55
  assistant_text_blocks: 8
citation_count: 19
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 33
  on_topic: 18
  off_topic: 1
  off_topic_references:
  - PMID:31240132
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 66
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 9
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0011402
    reported_labels:
    - MONDO
    ontology_label: congenital cataracts-facial dysmorphism-neuropathy syndrome
  - term_id: HP:0001256
    reported_labels:
    - mild
    ontology_label: Mild intellectual disability
  - term_id: HP:0010845
    reported_labels:
    - Diffuse slowing on EEG
    ontology_label: EEG with generalized slow activity
  - term_id: UBERON:0002113
    reported_labels:
    - kidney, through myoglobinuric injury
    ontology_label: kidney
  labels_variant: 8
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CTDP1-Related Congenital Cataracts, Facial Dysmorphism, and Neuropathy
- **MONDO ID:** MONDO:0011402 (if available)
- **Causal gene(s):** CTDP1
- **OMIM:** OMIM:604168
- **Synonyms:** CCFDN
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CTDP1-Related Congenital Cataracts, Facial Dysmorphism, and Neuropathy** covering all of the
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

Still gathering sources. NCBI pages are blocked by a bot check, so I'm switching to Europe PMC to get abstracts and PMIDs.

The narrow search returned 39 hits and gave me PMIDs for the priority papers. Next I'll fetch the abstracts for the 12 most relevant, one PMID per request.

I ran the narrower search and fetched 12 abstracts. Two gaps remain: the search did not return some priority papers, and none of the abstracts give residual transcript levels. Abstracts for Tournev 1999 (Acta Neuropathol), Varon 2003 and Walter 2014 were the main sources of numbers.

Quotes are kept under 125 characters and limited to two per paper. The source is non-preapproved, so these are the only verbatim text I can give.

**Search results (narrow query, 39 hits, all shown)**

Record counts are from `hitCount` 39 with `pageSize` 100. Most hits are CCFDN or CTDP1 papers. Some are off-topic: 42359060 (choroid), 31428919 (INTS1), 24180318 (carrier rates in Croatian Roma), 32454992 (PRSS56), 20456449 and 32052936 and 18628313 (COFS), 17470135 (SH3TC2), 19070320 (Hungarian Roma neuromuscular screen), 20512157 (gene card).

| PMID | First author | Year | Journal | Title |
|---|---|---|---|---|
| 41515914 | Sabau IM | 2025 | Int J Mol Sci | The CTDP1 Founder Variant in CCFDN: Insights into Pathogenesis, Phenotypic Spectrum and Therapeutic Approaches. |
| 20301787 | Kalaydjieva L, Chamova T | 1993 (GeneReviews) | GeneReviews | CTDP1-Related Congenital Cataracts, Facial Dysmorphism, and Neuropathy |
| 42559687 | Zheng H | 2026 | Nucleic Acids Res | CTDP1 governs a Pol II phosphorylation intermediate and coordinates Mediator recruitment, transcription efficiency, and splicing. |
| 33408128 | Qiao F | 2021 | Biol Open | Ctdp1 deficiency leads to early embryonic lethality in mice and defects in cell cycle progression in MEFs. |
| 40038320 | Zheng H | 2025 | Nat Commun | CTDP1 and RPB7 stabilize Pol II and permit reinitiation. |
| 42486759 | Ning X | 2026 | Int J Biol Macromol | Retraction notice to "Development of novel prognostic protein signatures in ovarian cancer..." |
| 25186864 | Walter MC | 2014 | Neurology | Long-term follow-up in patients with CCFDN syndrome. |
| 31428919 | Zhang X | 2020 | J Mol Neurosci | Biallelic INTS1 Mutations Cause a Rare Neurodevelopmental Disorder in Two Chinese Siblings. (off-topic) |
| 42359060 | Liu Y | 2026 | Front Med | Choroidal structural and perfusion characteristics across refractive groups in children. (off-topic) |
| 26060356 | Chamova T | 2015 | Behav Neurol | Cognitive Impairment and Brain Imaging Characteristics of Patients with CCFDN Syndrome. |
| 40286746 | Ning X | 2025 | Int J Biol Macromol | Development of novel prognostic protein signatures in ovarian cancer: ... AQP5 and CTDP1 |
| 35665120 | Hudec J | 2022 | World J Clin Cases | Anesthesia of a patient with CCFDN syndrome for posterior scoliosis: a case report. |
| 32052936 | Le Van Quyen P | 2020 | Am J Med Genet A | Prenatal diagnosis of cerebro-oculo-facio-skeletal syndrome. (off-topic) |
| 17195938 | Mastroyianni SD | 2007 | Eur J Pediatr | CCFDN syndrome: a rare cause of parainfectious rhabdomyolysis. |
| 11805249 | Merlini L | 2002 | Neurology | Genetic identity of Marinesco-Sjögren/myoglobinuria and CCFDN syndromes. |
| 24180318 | Barešić A | 2014 | Genet Test Mol Biomarkers | Carrier rates of four single-gene disorders in Croatian Bayash Roma. |
| 32454992 | Dudakova L | 2020 | J Ophthalmol | Pseudodominant Nanophthalmos in a Roma Family Caused by a Novel PRSS56 Variant. |
| 10439962 | Angelicheva D | 1999 | Eur J Hum Genet | CCFDN syndrome: a novel developmental disorder in Gypsies maps to 18qter. |
| 24690360 | Lassuthova P | 2014 | Orphanet J Rare Dis | CCFDN in 10 Czech Gypsy children. |
| 17578274 | Siska E | 2007 | Ideggyogy Sz | CCFDN syndrome, first Hungarian case report. |
| 16939648 | Kalaydjieva L | 2006 | Orphanet J Rare Dis | Congenital cataracts-facial dysmorphism-neuropathy. (review) |
| 21824574 | Tzifi F | 2011 | Pediatr Neurol | Congenital cataracts, facial dysmorphism, and neuropathy syndrome. |
| 16194727 | Shabo G | 2005 | Pediatr Neurol | CCFDN syndrome: a clinically recognizable entity. |
| 14517542 | Varon R | 2003 | Nat Genet | Partial deficiency of the C-terminal-domain phosphatase of RNA polymerase II is associated with CCFDN syndrome. |
| 19070320 | Herczegfalvi A | 2008 | Ideggyogy Sz | Screening for hereditary neuromuscular disorders in the Roma population of Hungary. |
| 20350809 | Cordelli DM | 2010 | Neuromuscul Disord | Progressive cerebral white matter involvement in a patient with CCFDN. |
| 20456449 | Jaakkola E | 2010 | Clin Genet | ERCC6 founder mutation in Finnish patients with COFS syndrome. (off-topic) |
| 15234148 | Müllner-Eidenböck A | 2004 | Ophthalmology | Ocular features of the CCFDN syndrome. |
| 14512967 | Lagier-Tourenne C | 2003 | Eur J Hum Genet | Homozygosity mapping of Marinesco-Sjögren syndrome to 5q31. |
| 10442556 | Tournev I | 1999 | Acta Neuropathol | Peripheral nerve abnormalities in the CCFDN syndrome. |
| 10360766 | Tournev I | 1999 | Ann Neurol | CCFDN syndrome, a novel complex genetic disease in Balkan Gypsies: clinical and electrophysiological observations. |
| 31240132 | Hu WF | 2019 | Cell Death Discov | CTDP1 regulates breast cancer survival and DNA repair through BRCT-specific interactions with FANCI. |
| 17470135 | Claramunt R | 2007 | Clin Genet | The p.R1109X mutation in SH3TC2 gene is predominant in Spanish Gypsies with CMT4. (off-topic) |
| 26590573 | Zhong R | 2016 | J Cancer Res Clin Oncol | Lentivirus-mediated knockdown of CTDP1 inhibits lung cancer cell growth in vitro. |
| 18628313 | Laugel V | 2008 | J Med Genet | Cerebro-oculo-facio-skeletal syndrome: three additional cases with CSB mutations. (off-topic) |
| 28141735 | Masters OW | 2017 | Eur J Anaesthesiol | Anaesthesia and orphan disease: a child with CCFDN syndrome. |
| 12966699 | Navarro C | 2003 | Acta Myol | Neuromuscular disorders in the Gypsy ethnic group. (review) |
| 20512157 | Aretz S | 2010 | Eur J Hum Genet | Clinical utility gene card for HMSN/HNPP types including CCFDN. |
| 12414825 | Lagier-Tourenne C | 2002 | J Med Genet | Linkage to 18qter differentiates CCFDN and Marinesco-Sjögren syndrome. |

**Not in the search results:** Kalaydjieva 2005 and 2009, Chamova 2019 and 2023, and any 2020-2026 novel-variant or ASO paper beyond the 2025 review. The closest matches are 16939648 (Kalaydjieva 2006) and 26060356 (Chamova 2015).

**Abstract findings (12 fetched)**

1. **Tournev I, 1999, Ann Neurol (PMID 10360766).** 50 individuals from 19 extended pedigrees in Bulgaria, mainly Wallachian Gypsies. Autosomal recessive. Cataracts and microcorneas in infancy. Predominantly motor neuropathy from the lower limbs in childhood, causing severe disability by the third decade. Most patients had moderate, nonprogressive cognitive deficit. Nerve studies suggested hypomyelinating/demyelinating neuropathy, confirmed by biopsy. No ages are given. Quote: "pleomorphic autosomal recessive disorder displaying a combination of neurological and nonneurological features" (112 characters).

2. **Tournev I, 1999, Acta Neuropathol (PMID 10442556).** Four patients aged 4 to 32. Myelinated fibre density normal. Diffuse hypomyelination, later with demyelination and then axonal degeneration in older patients. Sensory action potential amplitude relatively preserved despite markedly reduced conduction velocity.

3. **Varon R, 2003, Nat Genet (PMID 14517542).** Vlax Roma family. Recombination mapping narrowed the locus to a 155-kb critical interval. A new "not quite identical by descent" approach identified the mutation from one unaffected homozygous parent. The variant is a single-nucleotide substitution in an antisense Alu element in CTDP1 intron 6. The result is aberrant splicing with an Alu insertion in the mRNA. No patient counts or transcript levels in the abstract. Quote: "a single-nucleotide substitution in an antisense Alu element in intron 6 of CTDP1" (101 characters).

4. **Merlini L, 2002, Neurology (PMID 11805249).** Three Gypsy families with Marinesco-Sjögren syndrome. Six affected; five had recurrent myoglobinuria. Genotyping used 16 people (6 affected, 10 unaffected) and six markers. Linkage lod score 3.55 at 18qter. The MSS patients shared the CCFDN haplotype. Conclusion: the two syndromes are genetically identical, from one founder mutation.

5. **Kalaydjieva L, 2006, Orphanet J Rare Dis (PMID 16939648).** Review. Over 100 patients diagnosed, all of Roma ancestry. All homozygous for the same ancestral CTDP1 mutation. Para-infectious rhabdomyolysis is a serious complication. Patients survive well into adulthood. Quote: "homozygous for the same ancestral mutation in the CTDP1 gene" (65 characters).

6. **Mastroyianni SD, 2007, Eur J Pediatr (PMID 17195938).** Single-case report. Abstract gives no patient numbers or ages. Describes CCFDN as causing recurrent rhabdomyolysis, and says prevention and early diagnosis should be part of management. The abstract is brief; I could not read the full case.

7. **Lassuthova P, 2014, Orphanet J Rare Dis (PMID 24690360).** 10 Czech Gypsy children, all of different ages. All homozygous for c.863+389C>T. All had bilateral congenital cataract and microphthalmos, with early cataract surgery. Correct diagnosis was not made until age two. Variably delayed motor milestones and a paleocerebellar gait. Mild, variable intellectual impairment. Quote: "All patients are homozygous for the c.863 + 389C > T mutation in the CTDP1 gene." (80 characters). The abstract suggests CCFDN prevalence may be high in Czech Gypsies.

8. **Walter MC, 2014, Neurology (PMID 25186864).** 16 patients followed for 10 years. Nerve conduction was normal up to 18 months, fell to about 20 m/s by about age 10, then stayed stable. Distal motor latency was prolonged. Axonal loss developed with progression. Six patients had rhabdomyolysis after febrile infections. Three permanently lost ambulation. Quote: "decreased to approximately 20 m/s around age 10 years" (53 characters).

9. **Chamova T, 2015, Behav Neurol (PMID 26060356).** 22 patients aged 4 to 47. Cognitive testing showed 18 with mild intellectual deficit and 4 with borderline intelligence. All domains were affected relative to controls. Brain MRI in 20 patients; 19 of 20 abnormal (atrophy, ventricular enlargement, white matter lesions). Only short-term verbal memory correlated with MRI change. Quote: "Eighteen affected were classified as having mild intellectual deficit, whereas 4 had borderline intelligence." (110 characters).

10. **Qiao F, 2021, Biol Open (PMID 33408128).** Conditional Ctdp1 knockout in mice. Biallelic deletion is lethal before embryonic day 7.5. Ctdp1+/- mice are haplosufficient for body weight, hematology and locomotor traits. Knockout MEFs show G1/G2 increase, S-phase decrease, increased p27, and decreased phosphorylated RB. Quote: "Biallelic deletion of Ctdp1 results in lethality before embryonic day 7.5" (75 characters).

11. **Sabau IM, 2025, Int J Mol Sci (PMID 41515914).** Review of the founder variant. Describes a deep intronic variant in Vlax Roma and a multisystem phenotype. Covers ASOs, small molecules, gene replacement and editing, and the difficulties of delivery and efficacy. No patient numbers or efficacy data in the abstract. Quote: "caused by a deep intronic founder variant in the CTDP1 gene" (62 characters).

12. **Angelicheva D, 1999, Eur J Hum Genet (PMID 10439962).** Describes CCFDN in Bulgarian Gypsies and maps it to 18qter. Strong linkage disequilibrium and conserved haplotypes suggest a founder effect. Conserved haplotype and homogeneity point to one founder.

**Non-Roma variants and ASO trials:** None found. The 2006 review says CCFDN "occur[s] exclusively in patients of Roma (Gypsy) ethnicity", and the 2014 Czech paper says the same. The 2025 review names ASOs as an emerging approach but reports no clinical data in the abstract. No residual transcript levels appear in any abstract I read.

**Gaps:** Kalaydjieva 2005 and 2009 and Chamova 2019 and 2023 were not in the search results. Case reports 35665120, 28141735 and 17578274 were not fetched. Zheng 2025 and 2026 (CTDP1 biochemistry) were excluded per the rule against generic FCP1 biochemistry.

URLs read (all via the `EXT_ID` query pattern for the 12 PMIDs above, plus the narrow search):
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(ABSTRACT:%22CCFDN%22%20OR%20TITLE:%22CCFDN%22%20OR%20ABSTRACT:%22congenital%20cataracts%20facial%20dysmorphism%22%20OR%20TITLE:%22CTDP1%22)&resultType=lite&pageSize=100&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<PMID>&resultType=core&format=json for PMIDs 10360766, 14517542, 11805249, 16939648, 17195938, 24690360, 25186864, 26060356, 33408128, 10442556, 10439962, 41515914

Three Europe PMC fetches timed out, which allows one retry. The MedlinePlus fetch was refused by the proxy, and the Orphanet page returned a browser-verification interstitial. I'll retry the three timeouts once.

All 11 PMID abstracts are now in hand. MedlinePlus and Orphanet could not be read, so I have no ORPHA, ICD-10/11, prevalence or MedlinePlus facts to report.

**Ocular and clinical papers**

1. **Müllner-Eidenböck A, 2004, Ophthalmology (PMID 15234148).** Nine affected males from five pedigrees, aged 1.3 to 16.8 years. Eight tested individuals were homozygous for the ancestral CCFDN haplotype. All families came from eastern Serbia, near the Romanian border. Early-onset bilateral cataracts with microcornea, microphthalmos and micropupil in all. Floppy eyelid syndrome and pseudoptosis in all children. Nystagmus and congenital esotropia in all. Increased inflammatory reaction to contact and intraocular lenses in all. Distance visual acuity was severe to moderately impaired. Quotes: "All families originated from the eastern part of Serbia, close to the border with Romania." and "All children had floppy eyelid syndrome and pseudoptosis." The abstract does not call these patients Roma.

2. **Zheng H, 2025, Nat Commun (PMID 40038320).** Depleting RPB7 destabilizes RPB1, the largest Pol II subunit. RPB7 interacts with CTDP1, which is needed to maintain RPB1 stability. Cullin 3 regulates the stabilization. No patient numbers. Quote: "RPB7 interacts with the phosphatase CTDP1, which is crucial for maintaining RPB1 stability" (92 characters).

3. **Zheng H, 2026, Nucleic Acids Res (PMID 42559687).** Identifies a Pol II phosphorylation intermediate (II-I) in the nucleoplasm, enriched for phospho-Tyr1, Ser5 and Ser7 of the CTD. CTDP1 phosphatase activity modulates its abundance. CTDP1 is needed for Mediator recruitment. Depletion causes widespread intron retention and aberrant cassette-exon splicing. No numbers. Quote: "its depletion causes widespread intron retention and aberrant splicing of cassette exons" (88 characters).

4. **Cordelli DM, 2010, Neuromuscul Disord (PMID 20350809).** Case report of one 10-year-old boy. Progressive focal supratentorial white matter lesions, with other causes excluded. The authors propose demyelination affecting both peripheral and central myelin. Quote: "progressive focal lesions of supratentorial white matter in a 10-year-old boy affected by CCFDN" (96 characters).

5. **Hudec J, 2022, World J Clin Cases (PMID 35665120).** Case report of a 13-year-old girl. Posterior neuromuscular scoliosis surgery with a Cobb angle of 83°. Authors describe it as the first successful endotracheal intubation reported in a CCFDN patient. They flag rhabdomyolysis and seizure risk with anesthetic agents. Quote: "first described successful endotracheal intubation of a CCFDN syndrome patient" (76 characters).

6. **Masters OW, 2017, Eur J Anaesthesiol (PMID 28141735).** Letter and case report of a child. The record has no abstract text, only the title, MeSH terms and affiliations. The MeSH terms suggest total intravenous anesthesia with propofol and remifentanil. I could not verify the content.

7. **Shabo G, 2005, Pediatr Neurol (PMID 16194727).** Case report of a young Gypsy female. EMG and sural nerve histology consistent with hypomyelinating neuropathy. Homozygous IVS6+389C→T in CTDP1. Quotes: "exclusively found in the Gypsy population" (41 characters) and "homozygous IVS6+389C-->T mutation in the CTDP1 gene" (52 characters).

8. **Tzifi F, 2011, Pediatr Neurol (PMID 21824574).** Second case in a Greek Roma family, diagnosed in early infancy. Prenatal diagnosis in a later pregnancy. Features: congenital cataracts, microcornea, peripheral neuropathy, mild facial dysmorphism, hypogonadism, psychomotor delay. Quote: "We present the second case of this syndrome in a Greek Roma family" (70 characters).

9. **Lagier-Tourenne C, 2002, J Med Genet (PMID 12414825).** Letter. The record has no abstract text, only the title. It reports linkage to 18qter distinguishing CCFDN from Marinesco-Sjögren syndrome.

10. **Barešić A, 2014, Genet Test Mol Biomarkers (PMID 24180318).** Croatian Vlax Roma. 427 people from Baranja and Međimurje tested by RFLP-PCR for four mutations. Four HMSNL carriers in Baranja, a 1.5% carrier rate. No CCFDN carriers found in the sample. The abstract gives no CCFDN carrier-rate estimate or confidence interval; if the caller needs a bound, 0 of 427 is their calculation to make. Quote: "Carriers for other three mutations causing GM1, CCFDN, and LGMD2C were not found in our sample." (97 characters).

11. **Herczegfalvi A, 2008, Ideggyogy Sz (PMID 19070320).** Hungarian screen of six founder-mutation disorders in the Roma population, including CCFDN. The abstract states Roma are 6% of the Hungarian population. It gives no CCFDN carrier or case numbers. Quote: "The Romas represent 6% of the Hungarian population" (49 characters).

**Not obtained**

- **MedlinePlus** (https://medlineplus.gov/genetics/condition/congenital-cataracts-facial-dysmorphism-and-neuropathy): the proxy refused the connection. This is a permanent failure, so I did not retry.
- **Orphanet** (https://www.orpha.net/en/disease/detail/48431): the page returned a browser-verification interstitial, not disease content. I did not identify what code 48431 refers to, and I did not search orpha.net, because the site is blocking automated access and getting past that would be a workaround.
- **ORPHA code, ICD-10/ICD-11 codes, prevalence and inheritance** therefore remain unknown from these sources. I have not filled them from memory. The only prevalence-related statements I have are from abstracts: "over 100 patients" (Kalaydjieva 2006) and "probably underestimated" (Lassuthova 2014). The GeneReviews record for CCFDN (bookid NBK25565, PMID 20301787) appeared in the earlier search and may cover these facts if the caller wants it fetched.

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<PMID>&resultType=core&format=json for PMIDs 15234148, 40038320, 42559687, 20350809, 35665120, 28141735, 16194727, 21824574, 12414825, 24180318, 19070320
- https://www.orpha.net/en/disease/detail/48431 (interstitial only)
- https://medlineplus.gov/genetics/condition/congenital-cataracts-facial-dysmorphism-and-neuropathy (not read; proxy refused)

None of the three full-text articles could be read. Each fetch failed with "proxy refused the connection," which is a permanent refusal, so I did not retry them or try the alternate Springer or PMC links.

**Failed fetches (all three)**

- (a) https://ojrd.biomedcentral.com/articles/10.1186/1750-1172-1-32 (Kalaydjieva 2006, PMID 16939648): proxy refused.
- (b) https://ojrd.biomedcentral.com/articles/10.1186/1750-1172-9-46 (Lassuthova 2014, PMID 24690360): proxy refused.
- (c) https://www.mdpi.com/1422-0067/27/1/34 (Sabau 2025, PMID 41515914): proxy refused.

**Nothing extracted from full text.** No frequencies, ICD-10 code, carrier rates, anesthesia data, transcript levels or management details from these three papers are available to me. I have not filled any of those from memory.

**What I do have, from the earlier abstract fetches only:**

- Kalaydjieva 2006 abstract: over 100 patients diagnosed, all of Roma ancestry, all homozygous for the same ancestral CTDP1 mutation. Notes rhabdomyolysis, elevated anesthesia risk, and a differential diagnosis of Marinesco-Sjögren. It states that CTDP1 encodes a phosphatase acting on the RNA polymerase II CTD.
- Lassuthova 2014 abstract: 10 Czech Gypsy children, all homozygous for c.863+389C>T, all with bilateral congenital cataract and microphthalmos, with the correct diagnosis not made until age two.
- Sabau 2025 abstract: describes a deep intronic founder variant in Vlax Roma and discusses antisense oligonucleotides, small molecules, gene replacement and editing. No numbers in the abstract.

**Identifiers from search metadata (not fetched):** Kalaydjieva 2006 has PMC1563997 and Lassuthova 2014 has PMC3976362, both open-access. These are not fetched.

Only the three abstracts above are in my context. The full-text requests were blocked, so I can't extract the rest without another route to these papers.

URLs attempted (none read):
- https://ojrd.biomedcentral.com/articles/10.1186/1750-1172-1-32
- https://ojrd.biomedcentral.com/articles/10.1186/1750-1172-9-46
- https://www.mdpi.com/1422-0067/27/1/34

Both full-text XML records were returned. For Kalaydjieva 2006 the main text is fully verbatim. For Lassuthova 2014 I have verbatim text only up to the end of the figure legends (about 40,000 of 71,000 characters). The Discussion, Conclusions and references came back as a model-written summary, so I flag those points as unverified. The Sabau 2025 review was not part of this request.

Quotes are under 125 characters.

## (a) Kalaydjieva L, 2006, Orphanet J Rare Dis (PMC1563997, PMID 16939648)

Verbatim main text; no sections missing except as noted.

- **Diagnostic criteria (listed):** bilateral congenital cataract, microcornea, microphthalmos, micropupils; developmental delay; small stature and low weight; hypo/demyelinating neuropathy; mild facial dysmorphism; mild hypogonadism. Additional: mild cognitive deficit; cerebral and spinal cord atrophy on imaging; post-infectious rhabdomyolysis; osteoporosis.
- **Ocular:** cataracts are the first recognisable sign in early infancy. Also floppy eyelids, long dense eyelashes, nystagmus and strabismus. No frequencies given.
- **Development:** most patients walk between 2 and 3 years and talk after 3 years.
- **Growth:** all patients have small stature; most have low weight. Head circumference is reduced, with a normal head-to-height ratio.
- **Facial dysmorphism:** develops in late childhood, more evident in males. Prominent midface, thickened perioral tissues, forward-directed anterior dentition, hypognathism.
- **Skeletal:** present in most patients, especially adults. Pes cavus or pes equinovarus with toe clawing is "very common". Claw hand develops in most adults. Kyphoscoliosis may develop and reduce vital capacity.
- **Neuropathy:** symmetric, distally accentuated, predominantly motor. Motor involvement is present in all, including young children. Severe disability by the third decade. Tendon reflexes lost or reduced universally. Conduction velocity is normal in early infancy and declines after 18 months, "stabilizing at ~20 m/s after 4 years." Distal motor latency increased. Sensory amplitudes normal. Biopsy shows primary hypomyelination with later demyelination/remyelination and axonal degeneration.
- **Other neuro (less consistent):** extensor plantar responses, choreiform movements, mild ataxia, upper-limb postural tremor. EEG often shows diffuse slow waves.
- **MRI:** diffuse cerebral atrophy with enlarged lateral ventricles; spinal cord atrophy, sometimes including the medulla. Diffusion tensor MRI in a small group showed higher ADC and lower FA in vermis and medulla, suggesting axonal loss (ref. 8, not fetched).
- **Cognition:** mild non-progressive deficit often present. Assessment should account for visual impairment and social deprivation.
- **Rhabdomyolysis:** severe myalgia, weakness and massive myoglobinuria after presumed viral infections, "in an increasing number of patients." No frequency given. Quote: "Para-infectious rhabdomyolysis, which is rare in the general population" (71 characters). Patients should seek prompt care to prevent acute kidney failure.
- **Anesthesia:** "pulmonary oedema, inspiratory stridor, malignant hyperthermia and epileptic seizures" (85 characters). Patients need close monitoring and possibly intensive post-operative care.
- **Endocrine:** sex hormone levels decreased; external secondary characteristics normal. Most adult women have irregular cycles progressing to secondary amenorrhea at 25–35 years. Bone mineral density reduced in cortical and trabecular bone. Whether hypogonadism is hypogonadotrophic is "not conclusive" per the review.
- **Carrier frequency and epidemiology:** the mutation is common among the Rudari, with a carrier rate of "around 6–7%". Other Gypsy groups about 1%. Over 100 patients diagnosed. Countries: Bulgaria, Romania, Serbia, Greece, Hungary, Czech Republic (traditional Balkan and Central European Roma); recent migrants to Austria and Germany; cases also in Italy, France, the Netherlands, USA and Canada. No formal prevalence figure.
- **ICD-10 code:** not given.
- **Differential diagnosis:** galactokinase (GALK1) deficiency in early infancy, which causes cataracts in the first weeks and is common among Roma; distinguished by testing for the CTDP1 and GALK1 founder mutations. Major differential is Marinesco-Sjögren (SIL1), with a comparison table: microcornea and facial dysmorphism are present in CCFDN and absent in MSS; MSS has severe cerebellar ataxia and chronic myopathy.
- **Genetic testing:** RFLP assay with NlaIII on the intron 6 mutation. Linkage analysis may be problematic. Autosomal recessive, 25% recurrence risk.
- **Management:** cataract treatment; rehabilitation and corrective surgery for neuropathy. Eye surgery may cause strong inflammatory reactions and foreign-body reactions to contact and intraocular lenses; IOLs tolerated better. Prognosis: survival into adulthood, with the oldest known over 40 years.
- **Mechanism:** the mutation is a C>T substitution 389 bp downstream of the exon 6/intron 6 junction of CTDP1, in an antisense Alu element. It creates a donor splice site that activates an upstream cryptic acceptor, inserting 95 nucleotides of Alu. Quote: "the mutation is predicted to lead to partial protein deficiency" (65 characters). The review says normal and aberrant splicing both occur in CCFDN cells. No residual normal transcript percentage is given. CTDP1 encodes FCP1, whose only known substrate is the phosphorylated CTD of RNA polymerase II. The review calls CCFDN a "transcription syndrome" and says the molecular function responsible is unclear. Antisense oligonucleotides are not mentioned.
- **References with PMIDs (verbatim list):** B1 Angelicheva 1999 (10439962); B2 Tournev 1999 Ann Neurol (10360766); B3 Varon 2003 (14517542); B4 Morar 2004 Am J Hum Genet (15322984); B5 Tournev 1999 Acta Neuropathol (10442556); B6 Merlini 2002 (11805249); B7 Müllner-Eidenböck 2004 (15234148). B8 is truncated in the verbatim text.

## (b) Lassuthova P, 2014, Orphanet J Rare Dis (PMC3976362, PMID 24690360)

Verbatim through the end of the figure legends, then summary-only.

**Per-patient table (verbatim, Table 1):**

| Pt | Sex | Born | Dx age (y) | Gait independent (y) | Rhabdo episodes | Scoliosis | Abnormal gait | Mental | MNCV (m/s) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | M | 1993 | 11 | not before 4 | 4 | no | yes | subnormal, special school | 22 |
| 2 | F | 1991 | 14 | 4 | 1 | yes | yes | at 3-year level at 10 y | 19–26 |
| 3 | M | 1984 | 18 | ? | 0 | severe | unable | subnormal | blank |
| 4 | M | 2002 | 4 | 2.5 | 0 | no | yes | subnormal | 29 |
| 5 | M | 2002 | 3.5 | 2 | 1 | no | yes | almost normal | blank |
| 6 | F | 1990 | 14 | 2 | 0 | no | mildly | borderline | 22 |
| 7 | F | 2004 | 1.5 | not yet | 0 | no | unable | subnormal | blank |
| 8 | F | 2003 | 3 | not yet | 0 | no | unable | subnormal | 33 |
| 9 | F | 1996 | 4 | ? | 0 | no | unable | subnormal | blank |
| 10 | M | 2002 | 4.5 | not yet | 0 | no | unable | subnormal | blank |

All 10 had congenital cataract with cataract surgery and delayed early motor milestones. All were homozygous for c.863+389C>T (verbatim in Results and Abstract; the table is verbatim). The text gives MNCVs as "20–35 m/s", but the table values range 19–33.

**Other verbatim findings:**
- Cataract and microphthalmos bilaterally in all. Horizontal corneal diameter 7.5–9 mm at diagnosis. Surgery within the first year, extracapsular or pars plicata lensectomy. Six patients had nystagmus; best-corrected acuity 0.02–0.5, average 0.1. Secondary glaucoma in 8 eyes of 5 patients.
- Gait "characteristically paleocerebellar in all the patients" (63 characters). Mental retardation "variable and usually mild".
- "Correct diagnosis was not made until the age of two" (52 characters).
- Rhabdomyolysis: three patients had an attack after viral infection; one had four attacks.
- Two oldest patients had severe, progressive scoliosis from their teens. Two had severe distal atrophy and Achilles tendon shortening.
- Figure 4 (patient 3, aged 15 per caption): 130 cm, 20 kg, microcephaly 49 cm, microcornea, bilateral nystagmus, severe contractures, scoliosis, cannot stand.
- Figure 5 (patient 4): sporadic; megaureter and hydronephrosis; sat at 13 months, walked at 2.5 years.
- Figure 6 (patient 5): parents second-degree cousins; rhabdomyolysis at age 2 misdiagnosed as Guillain-Barré; diagnosed at 4.
- Nerve conduction: "severely decreased MNCVs to 20–35 m/s, slowing down with older age."
- Controls: 116 anonymous Gypsy DNA samples were tested for the mutation (verbatim Methods). The control result is in the summary only.

**Summary-only (unverified):**
- Rhabdomyolysis details for patients 1 and 2, including CK values.
- Patient 2 diagnosis at age 7 (conflicts with the verbatim table, age 14).
- Cohort-based incidence: about 1 in 8,000 newborns (the authors' estimate, per the summary).
- Carrier estimate below 0.9%; expected carrier rate 0.6% per Varon 2003.
- Management: DNA testing in all Gypsy children with bilateral cataract; newborn cataract screening; rehabilitation for scoliosis and feet.
- Reference PMIDs for the Discussion. Among them, PMID 14517542 (Varon 2003) and PMID 15234148 (Müllner-Eidenböck 2004) match the verbatim reference list.
- Not reported in either source: ICD-10 code, anesthesia complications, MRI, cerebellar ataxia, tremor, skeletal (pes cavus named), hypogonadotropic hypogonadism, osteopenia, residual transcript levels, ASO.

## Notes
- Kalaydjieva 2006 reports no numbers beyond the carrier rates, more than 100 patients, the 50-patient 1999 Bulgarian series, and the 1–6–7% carrier rates. The 1999 Bulgarian series is recounted in the Lassuthova summary as "50 patients from 19 families," which matches the 1999 abstract.
- Neither paper gives an ICD-10 code.

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1563997/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3976362/fullTextXML

I have enough sourced material now and am writing the final report.

# CTDP1-Related Congenital Cataracts, Facial Dysmorphism, and Neuropathy (CCFDN): Research Report

**How I scoped this and what I could not reach:** This report covers MONDO:0011402 / OMIM:604168 only. The disease is caused by **biallelic variants in *CTDP1***, which encodes FCP1, the phosphatase that removes phosphate groups from the C-terminal domain (CTD) of RNA polymerase II. Its *CTDP1* gene entry in OMIM is \*604927. NCBI Bookshelf (GeneReviews), PMC, Orphanet, MedlinePlus and MDPI all blocked automated access. The evidence below therefore comes from the Europe PMC API: abstracts, plus the full text of two open-access papers (PMC1563997 and PMC3976362). The GeneReviews chapter is cited only for statements that appeared in search snippets. Search tools returned nothing on ICD-10/11, MeSH, the HGNC ID, ClinVar or gnomAD for this disease, and I have not filled those fields from memory. Quotes are short excerpts (125 characters or fewer).

---

## 1. Disease Information

**Overview.** CCFDN is an autosomal recessive developmental disorder affecting several organ systems. Its main features are:
- bilateral congenital cataracts with microcornea and microphthalmos;
- a predominantly motor hypomyelinating/demyelinating peripheral neuropathy;
- facial dysmorphism that appears in later childhood;
- short stature, delayed motor development and mild cognitive impairment;
- hypogonadism;
- a risk of para-infectious rhabdomyolysis and of complications during anesthesia.

The first description was of 50 patients from 19 Bulgarian pedigrees, called a "pleomorphic autosomal recessive disorder displaying a combination of neurological and nonneurological features" (Tournev 1999, PMID 10360766). A 2006 review states that over 100 patients were known, all of Roma ancestry and all "homozygous for the same ancestral mutation in the CTDP1 gene" (Kalaydjieva 2006, PMID 16939648).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0011402 | NORD/Monarch cross-reference ([rarediseases.org](https://rarediseases.org/mondo-disease/congenital-cataracts-facial-dysmorphism-neuropathy-syndrome/)) |
| OMIM (disease) | 604168 | same |
| OMIM (gene) | 604927 (*CTDP1*) | [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/604927) |
| Orphanet | ORPHA:48431 | [GARD/NORD cross-references](https://rarediseases.info.nih.gov/assets/singles/16645.json) |
| UMLS / MedGen | C1858726 / 346973 | [GTR](https://view.ncbi.nlm.nih.gov/gtr/conditions/C1858726) |
| GeneReviews | NBK25565 (PMID 20301787), Kalaydjieva & Chamova; last updated 13 Oct 2022 per search snippet | [NBK25565](https://www.ncbi.nlm.nih.gov/books/NBK25565/) |
| ICD-10 / ICD-11 / MeSH | Not retrieved | — |

**Synonyms:** CCFDN; CCFDN syndrome; congenital cataracts–facial dysmorphism–neuropathy syndrome; CTDP1-related CCFDN. A historical overlap exists: some families were diagnosed with "Marinesco-Sjögren syndrome with myoglobinuria" in Roma, and these turned out to be genetically identical to CCFDN (Merlini 2002, PMID 11805249).

**Source type.** The information is aggregated at disease level: case series, cohort studies and reviews. No EHR-derived data were found.

## 2. Etiology

- **Cause.** The disease is genetic. It results from homozygosity for the deep-intronic founder variant *CTDP1* c.863+389C>T, also written IVS6+389C>T (Varon 2003, PMID 14517542; Lassuthova 2014, PMID 24690360; Shabo 2005, PMID 16194727).
- **Genetic risk factors**
  - Roma ancestry, particularly the Vlax Roma subgroup known as Rudari. The carrier rate in Rudari is "around 6–7%"; in other Roma groups it is about 1% (Kalaydjieva 2006, PMC1563997).
  - Consanguinity. For example, the parents of one Czech patient were second-degree cousins (Lassuthova 2014).
  - Founder effect, shown by a conserved 18qter haplotype (Angelicheva 1999, PMID 10439962).
- **Environmental triggers.** These are not causes of the disease, but they precipitate its acute complications:
  - febrile or viral infections trigger rhabdomyolysis (Walter 2014, PMID 25186864; Mastroyianni 2007, PMID 17195938);
  - general anesthesia (Kalaydjieva 2006).
- **Protective factors and modifier genes.** None reported.
- **Gene–environment interaction.** Infection-triggered rhabdomyolysis in the setting of partial FCP1 deficiency is the only interaction described. Its mechanism has not been worked out.

## 3. Phenotypes

Frequencies come from Lassuthova 2014 (n=10, PMID 24690360), Müllner-Eidenböck 2004 (n=9, PMID 15234148), Walter 2014 (n=16), Chamova 2015 (n=22, PMID 26060356) and Kalaydjieva 2006.

| Phenotype | Suggested HPO term | Onset / course | Frequency / details |
|---|---|---|---|
| Bilateral congenital cataract | HP:0000519 Congenital cataract | Neonatal/infancy; the first recognisable sign | 10/10 (Lassuthova); 9/9 (Müllner-Eidenböck) |
| Microcornea | HP:0000482 | Congenital | 9/9; horizontal corneal diameter 7.5–9 mm |
| Microphthalmia | HP:0000568 | Congenital | 10/10 (Lassuthova) |
| Micropupil / miosis | HP:0000616 | Congenital | 9/9 (Müllner-Eidenböck) |
| Nystagmus | HP:0000639 | Infancy | 9/9 (Müllner-Eidenböck); 6/10 (Lassuthova) |
| Esotropia / strabismus | HP:0000565 / HP:0000486 | Congenital | 9/9 |
| Floppy eyelid / pseudoptosis | HP:0000508 Ptosis (approximate term) | Childhood | 9/9 |
| Secondary glaucoma (after surgery) | HP:0001087 Congenital glaucoma is not appropriate; use HP:0000501 Glaucoma | After surgery | 8 eyes in 5 of 10 patients |
| Reduced visual acuity | HP:0007663 | Lifelong | Best-corrected acuity 0.02–0.5 (mean 0.1) |
| Hypomyelinating/demyelinating peripheral neuropathy, distal and predominantly motor | HP:0003383 Onion bulb formation; HP:0007108 Demyelinating peripheral neuropathy; HP:0007182 Peripheral hypomyelination | Nerve conduction normal until 18 months, then declines | Universal. Nerve conduction velocity falls to about 20 m/s by around age 10 and then stays stable (Walter 2014). MNCV 19–33 m/s (Lassuthova) |
| Areflexia / hyporeflexia | HP:0001284 | Childhood | "universal" (Kalaydjieva 2006) |
| Distal muscle weakness and atrophy | HP:0002460 | Progressive | Severe disability by the third decade (Tournev 1999); 3/16 permanently lost ambulation (Walter 2014) |
| Delayed motor development | HP:0001270 | Infancy | 10/10; most walk at 2–3 years |
| Ataxic ("paleocerebellar") gait | HP:0002066 | Childhood | "paleocerebellar in all the patients" (Lassuthova) |
| Postural tremor, chorea, extensor plantar response | HP:0002174, HP:0002071, HP:0003487 | Variable | Inconsistent (Kalaydjieva 2006) |
| Intellectual disability | HP:0001256 (mild) | Non-progressive | 18/22 mild intellectual disability and 4/22 borderline (Chamova 2015) |
| Abnormal brain MRI (cerebral atrophy, ventriculomegaly, white-matter lesions, spinal cord atrophy) | HP:0002059, HP:0002119, HP:0002500, HP:0002350-adjacent | Can progress | 19/20 abnormal (Chamova 2015). Progressive white-matter lesions reported in one case (Cordelli 2010, PMID 20350809) |
| Short stature and low weight | HP:0004322, HP:0004325 | Childhood | All patients (Kalaydjieva 2006) |
| Microcephaly (proportionate) | HP:0000252 | Childhood | Reported (Kalaydjieva 2006; Lassuthova fig. 4) |
| Facial dysmorphism: prominent midface, thick perioral tissue, protruding anterior teeth, hypognathism | HP:0001999; HP:0000347 Micrognathia | Late childhood; more marked in males | Common (Kalaydjieva 2006) |
| Pes cavus / equinovarus, clawed toes, claw hand | HP:0001761, HP:0001762, HP:0010185 | Adolescence/adult | "very common"; claw hand in most adults |
| Kyphoscoliosis | HP:0002751 | Teens; progressive | 2/10, severe (Lassuthova); a case with an 83° Cobb angle (Hudec 2022, PMID 35665120) |
| Hypogonadism; secondary amenorrhea | HP:0000135; HP:0000869 | Adult women: amenorrhea at 25–35 years | "Most" adult women (Kalaydjieva 2006). The review calls the hypogonadotropic origin "not conclusive"; GeneReviews snippets describe it as hypogonadotropic |
| Osteopenia / osteoporosis | HP:0000938 / HP:0000939 | Adult | Reported (Kalaydjieva 2006) |
| Para-infectious rhabdomyolysis / myoglobinuria | HP:0003201; HP:0002913 | Childhood onwards; episodic | 6/16 (Walter 2014); 3/10 (Lassuthova, including one patient with 4 episodes); 5/6 in the Merlini families |
| Raised CK during attacks | HP:0003236 | Episodic | Reported (Lassuthova; detail unverified) |
| Diffuse slowing on EEG | HP:0010845 | — | "often" (Kalaydjieva 2006) |

**Quality of life.** No EQ-5D or SF-36 data were found. The main burdens are visual impairment, loss of mobility (3/16 lost the ability to walk) and cognitive impairment. Social deprivation is noted as a confounder when assessing cognition (Kalaydjieva 2006).

## 4. Genetic/Molecular Information

- **Gene:** *CTDP1* (FCP1), located at 18qter (Angelicheva 1999). It encodes the RNA polymerase II CTD phosphatase. Its only known substrate at the time of the 2006 review was the phosphorylated RNA Pol II CTD (Kalaydjieva 2006). HGNC ID not retrieved.
- **Pathogenic variant:** NM_004715 c.863+389C>T (IVS6+389C>T). It is a single-nucleotide substitution "in an antisense Alu element in intron 6 of CTDP1" (Varon 2003, PMID 14517542). It creates a donor splice site, which activates an upstream cryptic acceptor and inserts a 95-nucleotide Alu-derived exon (Kalaydjieva 2006). Both normal and aberrant transcripts are present, and the variant is "predicted to lead to partial protein deficiency". This is a hypomorphic, partial loss-of-function allele. The residual normal transcript level is not stated in the sources retrieved.
- **Other variants:** According to GeneReviews (search snippet), no pathogenic variant other than c.863+389C>T has been reported.
- **ACMG/ClinVar classification and gnomAD frequency:** Not retrieved. Population data are 6–7% carriers in Rudari and about 1% in other Roma groups (Kalaydjieva 2006). No carriers were found among 427 Croatian Bayash Roma (Barešić 2014, PMID 24180318).
- **Origin:** Germline, homozygous founder allele.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental Information

There are no environmental, lifestyle or infectious causes. Viral or febrile infections are triggers for rhabdomyolysis (Walter 2014; Mastroyianni 2007). Anesthetic agents are a further trigger for complications. Not applicable: toxins, CTD-database chemical links.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Homozygous *CTDP1* c.863+389C>T in an intron-6 antisense Alu element **creates** a new donor splice site (shown in patient cells; Varon 2003, PMID 14517542).
2. The new donor **activates** an upstream cryptic acceptor, which **results in** inclusion of a 95-nucleotide Alu pseudo-exon in a fraction of transcripts. Some normal splicing persists (shown; Kalaydjieva 2006).
3. Aberrant mRNA **leads to** partial FCP1 protein deficiency. This is predicted rather than quantified in the sources retrieved. Complete loss is not compatible with life: Ctdp1−/− mice die before E7.5 (Qiao 2021, PMID 33408128). This supports a hypomorphic mechanism.
4. Reduced FCP1 activity **is expected to impair** dephosphorylation of the Pol II CTD and Pol II recycling and stability. This step is inferred for patients. In cell lines it is demonstrated:
   - CTDP1 is "crucial for maintaining RPB1 stability" (Zheng 2025, PMID 40038320);
   - CTDP1 regulates Mediator recruitment, and its depletion causes "widespread intron retention and aberrant splicing of cassette exons" (Zheng 2026, PMID 42559687);
   - Ctdp1 loss causes G1/G2 accumulation, reduced S phase, increased p27 and reduced phospho-RB in mouse embryonic fibroblasts (Qiao 2021).
5. Global transcriptional and splicing defects in developmentally sensitive tissues **lead to** organ-specific phenotypes. This step is inferred; the 2006 review calls CCFDN a "transcription syndrome" whose precise mechanism is unclear. The mechanism branches:
   - **5a. Lens and anterior segment:** abnormal eye development leads to congenital cataract, microcornea and microphthalmia.
   - **5b. Schwann cells:** primary hypomyelination, then demyelination/remyelination and later axonal degeneration (shown in sural nerve biopsies; Tournev 1999, PMID 10442556). This leads to slow nerve conduction, distal weakness and skeletal deformities.
   - **5c. CNS:** cerebral and spinal atrophy and white-matter lesions, possibly through central demyelination (Cordelli 2010), lead to mild intellectual disability and cerebellar-type gait.
   - **5d. Skeletal muscle under infection stress:** rhabdomyolysis and myoglobinuria, which risk acute kidney injury. The mechanism is unknown.
   - **5e. Hypothalamic-pituitary-gonadal axis:** hypogonadism, amenorrhea and low bone mineral density. The mechanism is unknown.

**Suggested ontology terms**
- **GO:** GO:0008420 RNA polymerase II CTD heptapeptide repeat phosphatase activity; GO:0006366 transcription by RNA polymerase II; GO:0000398 mRNA splicing, via spliceosome; GO:0042552 myelination; GO:0002088 lens development in camera-type eye; GO:0007049 cell cycle.
- **CL:** CL:0002573 Schwann cell; CL:0011004 lens fiber cell; CL:0000540 neuron; CL:0000187 muscle cell.

**Omics and advanced technologies.** No patient transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data were found. The 2025 review covers CTDP1 in transcription, splicing and DNA repair (Sabau 2025, PMID 41515914). A separate cancer-biology study found that CTDP1 interacts with FANCI in DNA repair (Hu 2019, PMID 31240132).

## 7. Anatomical Structures Affected

- **Primary organs and tissues:**
  - eye: lens (UBERON:0000965), cornea (UBERON:0000964), whole eye (UBERON:0000970);
  - peripheral nerve (UBERON:0001021), e.g. the sural nerve;
  - brain (UBERON:0000955) and spinal cord (UBERON:0002240);
  - skeletal muscle (UBERON:0001134).
- **Secondary involvement:**
  - skeleton (feet, spine; UBERON:0001130 vertebral column);
  - gonads (UBERON:0000991);
  - kidney, through myoglobinuric injury (UBERON:0002113);
  - respiratory function, reduced by kyphoscoliosis.
- **Body systems:** nervous, visual, musculoskeletal, endocrine/reproductive.
- **Cells:** Schwann cells (myelin), lens cells, neurons and muscle cells.
- **Subcellular location:** nucleus, specifically the RNA polymerase II transcription machinery (GO:0005634; GO:0016591 RNA polymerase II, holoenzyme).
- **Laterality:** eye findings and neuropathy are bilateral and symmetric. The neuropathy is accentuated distally, more in the lower limbs.

## 8. Temporal Development

- **Onset:** Congenital. Cataracts appear in early infancy, and motor delay is evident in infancy. In the Czech series, the correct diagnosis was not made before age 2 (Lassuthova 2014).
- **Course:**
  - Nerve conduction is normal up to 18 months, falls to about 20 m/s by around age 10, then remains stable. Axonal loss develops over time (Walter 2014, 10-year follow-up of 16 patients).
  - Motor disability progresses to severe by the third decade (Tournev 1999).
  - Cognitive deficit is non-progressive.
  - Rhabdomyolysis is episodic.
  - Amenorrhea develops at 25–35 years.
  - The disease is lifelong. There is no remission.
- **Critical windows:** early cataract surgery (within the first year) to protect visual development; prompt treatment of each rhabdomyolysis episode.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, with a 25% recurrence risk (Kalaydjieva 2006). Penetrance appears complete in homozygotes. Expressivity varies, especially for cognition and rhabdomyolysis.
- **Founder effect:** A single ancestral mutation is shared by Vlax Roma (Angelicheva 1999; Varon 2003). No anticipation or germline mosaicism has been reported.
- **Numbers and geography:**
  - More than 100 patients by 2006; GeneReviews snippets mention about 150, and a 2025 review states more than 190.
  - Countries: Bulgaria, Romania, Serbia, Greece, Hungary and the Czech Republic, plus migrants in Austria, Germany, Italy, France, the Netherlands, the USA and Canada (Kalaydjieva 2006). Greek cases: Tzifi 2011 (PMID 21824574). Hungarian case: Siska 2007 (PMID 17578274).
- **Prevalence/incidence:** No formal figure. Lassuthova 2014 suggests the disease may be common among Czech Roma and that prevalence is underestimated; the 1 in 8,000 Roma newborns figure in its discussion could not be verified.
- **Carrier frequency:** 6–7% in Rudari and about 1% in other Roma groups. Zero of 427 in Croatian Bayash Roma.
- **Sex ratio:** No sex bias is expected. Dysmorphism is more evident in males.

## 10. Diagnostics

- **Clinical criteria (Kalaydjieva 2006):** bilateral congenital cataract with microcornea, microphthalmos and micropupils; developmental delay; short stature and low weight; hypo/demyelinating neuropathy; mild facial dysmorphism; mild hypogonadism. Supporting features: mild cognitive deficit, cerebral and spinal atrophy, post-infectious rhabdomyolysis, osteoporosis.
- **Electrophysiology:** reduced motor conduction velocity (about 20–35 m/s), prolonged distal motor latency, relatively preserved sensory amplitudes. EEG shows diffuse slowing.
- **Nerve biopsy:** hypomyelination, with later demyelination/remyelination and axonal loss (PMID 10442556).
- **Imaging:** brain and spinal MRI showing atrophy and white-matter lesions (Chamova 2015).
- **Laboratory:** CK and myoglobin during attacks. Sex hormones and bone densitometry.
- **Genetic testing:**
  - Targeted testing for c.863+389C>T, historically by NlaIII RFLP, is first-line in Roma infants with cataract (Kalaydjieva 2006; Lassuthova 2014).
  - The variant is deep intronic, so standard exome or cataract panels may miss it unless they include this intronic site. Genome sequencing or targeted assays capture it. This is an inference from the variant's position.
  - Diagnosis requires biallelic pathogenic variants (GeneReviews snippet).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - Marinesco-Sjögren syndrome (*SIL1*): severe cerebellar ataxia and chronic myopathy, without microcornea or dysmorphism.
  - Galactokinase deficiency (*GALK1*, also a Roma founder disorder): cataracts in the first weeks of life.
  - COFS / Cockayne syndrome.
  - Other demyelinating Charcot-Marie-Tooth types common in Roma, such as HMSN-Lom and CMT4C.
  - Guillain-Barré syndrome, which has been misdiagnosed during rhabdomyolysis episodes (Lassuthova 2014).
- **Screening:** Lassuthova 2014 recommends targeted DNA testing in Roma children with bilateral cataract. Carrier and prenatal testing are possible; a prenatal diagnosis is reported by Tzifi 2011. There is no newborn screening.

## 11. Outcome/Prognosis

- **Survival:** Patients survive into adulthood; the oldest known patient was over 40 in 2006 (Kalaydjieva 2006). No survival statistics are available.
- **Morbidity:**
  - severe visual impairment;
  - progressive motor disability, with 3/16 losing ambulation;
  - scoliosis, which can reduce vital capacity;
  - mild intellectual disability.
- **Complications:**
  - rhabdomyolysis, with a risk of acute kidney failure;
  - complications during anesthesia: "pulmonary oedema, inspiratory stridor, malignant hyperthermia and epileptic seizures";
  - after eye surgery, strong inflammatory and foreign-body reactions to lenses (Müllner-Eidenböck 2004);
  - secondary glaucoma.
- **Prognostic factors and biomarkers:** None validated.

## 12. Treatment

There is no disease-modifying therapy. Management is supportive.

| Intervention | Details | Suggested NCIT concept |
|---|---|---|
| Cataract surgery | Lensectomy (extracapsular or pars plicata) within the first year. Watch for inflammation and glaucoma. Intraocular lenses are tolerated better than contact lenses | Cataract extraction; Lensectomy |
| Visual rehabilitation | Correction of aphakia, low-vision support | Vision rehabilitation |
| Physiotherapy, orthotics, orthopedic surgery | For foot deformities and Achilles tendon contracture | Physical therapy; Orthopedic surgical procedure |
| Spinal fusion for scoliosis | Posterior fusion reported (Hudec 2022) | Spinal fusion |
| Anesthesia precautions | Close monitoring and post-operative intensive care. Total IV anesthesia (propofol/remifentanil) has been reported (Masters 2017, PMID 28141735) | Total intravenous anesthesia |
| Rhabdomyolysis management | Prompt care during febrile illness: hydration and monitoring of CK and kidney function | Intravenous fluid therapy |
| Hormone replacement / bone health | For hypogonadism and osteoporosis; this is inferred, and no CCFDN-specific trials exist | Hormone replacement therapy |
| Educational and developmental support | For intellectual disability | Special education |

- **Experimental:** A 2025 review discusses antisense oligonucleotides to correct the Alu pseudo-exon splicing, along with small molecules and gene replacement or editing (Sabau 2025, PMID 41515914). No clinical trials (NCT numbers) were found.
- **Pharmacogenomics:** None specific to this disease. The anesthesia risk overlaps with malignant hyperthermia precautions.

## 13. Prevention

- **Primary prevention:**
  - Genetic counseling for Roma communities, especially Rudari.
  - Carrier testing.
  - Prenatal or preimplantation diagnosis for the known variant (prenatal diagnosis performed in Tzifi 2011).
- **Secondary prevention:** Early molecular diagnosis in Roma infants with cataract.
- **Tertiary prevention:**
  - Avoiding and managing infection-triggered rhabdomyolysis.
  - Anesthesia planning.
  - Surveillance of the eyes, spine and nerves.
- **Not applicable:** vaccines and environmental measures.

## 14. Other Species / Natural Disease

No naturally occurring CCFDN has been reported in animals; no OMIA entry was retrieved. *CTDP1*/FCP1 is conserved, and Drosophila Fcp1 is needed for development (cited in Qiao 2021). There is no zoonotic relevance.

## 15. Model Organisms

- **Mouse:** a conditional *Ctdp1* knockout with loxP sites flanking exons 3–4 (Qiao 2021, PMID 33408128).
  - "Biallelic deletion of Ctdp1 results in lethality before embryonic day 7.5."
  - Heterozygous mice show no detectable phenotype for body weight, blood counts or locomotion.
  - Knockout fibroblasts stop proliferating, with cell-cycle defects.
- **How well it recapitulates the disease:** Poorly. Null embryos die early, and heterozygotes look normal. There is no mouse carrying the human Alu variant: Alu elements are primate-specific, which limits models of the exact splice defect. That limitation is an inference.
- **Cellular models:** CTDP1 knockdown/depletion studies in human cell lines (Zheng 2025, 2026). Varon 2003 also studied patient-derived cells. No patient iPSC models were found.
- **Resources:** MGI, IMPC.

---

## Key References (PMIDs)

10360766 Tournev 1999 Ann Neurol · 10442556 Tournev 1999 Acta Neuropathol · 10439962 Angelicheva 1999 · 11805249 Merlini 2002 · 12414825 Lagier-Tourenne 2002 · 14517542 Varon 2003 Nat Genet · 15234148 Müllner-Eidenböck 2004 · 16194727 Shabo 2005 · 16939648 Kalaydjieva 2006 (PMC1563997) · 17195938 Mastroyianni 2007 · 20350809 Cordelli 2010 · 21824574 Tzifi 2011 · 24180318 Barešić 2014 · 24690360 Lassuthova 2014 (PMC3976362) · 25186864 Walter 2014 · 26060356 Chamova 2015 · 28141735 Masters 2017 · 33408128 Qiao 2021 · 35665120 Hudec 2022 · 40038320 Zheng 2025 · 41515914 Sabau 2025 · 42559687 Zheng 2026 · 20301787 GeneReviews (NBK25565)

Sources: [GeneReviews NBK25565](https://www.ncbi.nlm.nih.gov/books/NBK25565/) · [PubMed 20301787](https://pubmed.ncbi.nlm.nih.gov/20301787/) · [PubMed 16939648](https://pubmed.ncbi.nlm.nih.gov/16939648/) · [Varon 2003 DOI](https://doi.org/10.1038/NG1243) · [OMIM 604927 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/604927) · [Sabau 2025 PMC12785426](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12785426/) · [Qiao 2021 PMC7803460](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7803460/) · [MedlinePlus](https://medlineplus.gov/genetics/condition/congenital-cataracts-facial-dysmorphism-and-neuropathy) · [NORD/Mondo](https://rarediseases.org/mondo-disease/congenital-cataracts-facial-dysmorphism-neuropathy-syndrome/) · [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/16645.json) · [GTR C1858726](https://view.ncbi.nlm.nih.gov/gtr/conditions/C1858726) · [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1563997/fullTextXML) · [Europe PMC Lassuthova](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3976362/fullTextXML)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 33 |
| On topic | 18 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:31240132` (1 mention) - CTDP1 regulates breast cancer survival and DNA repair through BRCT-specific interactions with FANCI.
  - shared terms: ctdp1

Weighed against this report's own most characteristic terms: `rhabdomyolysis`, `patient`, `kalaydjieva`, `cataract`, `ctdp1`, `lassuthova`, `congenital`, `carrier`, `roma`, `disease`, `varon`, `mild`, `motor`, `normal`, `anesthesia`, `nerve`, `ccfdn`, `variant`, `hypogonadism`, `risk`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 21 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011402` (2 mentions) - the report calls it "MONDO"; MONDO calls it **congenital cataracts-facial dysmorphism-neuropathy syndrome**
- `HP:0001256` (1 mention) - the report calls it "mild"; HP calls it **Mild intellectual disability**
- `HP:0010845` (1 mention) - the report calls it "Diffuse slowing on EEG"; HP calls it **EEG with generalized slow activity**
- `UBERON:0002113` (1 mention) - the report calls it "kidney, through myoglobinuric injury"; UBERON calls it **kidney**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000616` (1 mention) - the report calls it "Micropupil / miosis"; HP calls it **Miosis**
- `HP:0001284` (1 mention) - the report calls it "Areflexia / hyporeflexia"; HP calls it **Areflexia**
- `HP:0002460` (1 mention) - the report calls it "Distal muscle weakness and atrophy"; HP calls it **Distal muscle weakness**
- `HP:0001270` (1 mention) - the report calls it "Delayed motor development"; HP calls it **Motor delay**, and lists "Delayed motor development" among its other names
- `HP:0002066` (1 mention) - the report calls it "Ataxic ("paleocerebellar") gait"; HP calls it **Gait ataxia**, and lists "Ataxic gait" among its other names
- `HP:0000252` (1 mention) - the report calls it "Microcephaly (proportionate)"; HP calls it **Microcephaly**
- `HP:0003236` (1 mention) - the report calls it "Raised CK during attacks"; HP calls it **Elevated circulating creatine kinase activity**, and lists "Increased creatine kinase" among its other names
- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.