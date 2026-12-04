---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T20:25:24.212073'
end_time: '2026-12-02T20:44:23.952433'
duration_seconds: 1139.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ascariasis
  mondo_id: MONDO:0005654
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Ascaris lumbricoides disease or disorder; Ascaris lumbricoides infectious
    disease; Ascaris lumbricoides caused disease or disorder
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
  web_search_requests: 29
  num_turns: 49
  total_cost_usd: 3.897520880000001
  session_id: 86c0dd20-2ad9-45ff-ac48-766a78b8ba31
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 143
  retrieval_calls: 136
  assistant_text_blocks: 4
citation_count: 126
reference_validation:
  total_references: 70
  verified: 70
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 37
  quotes_valid: 17
  quotes_unsupported: 20
  unsupported_quote_references:
  - PMID:32467581
  - PMID:36401308
  - PMC:PMC5043414
  - PMC:PMC10241531
  - PMC:PMC2850184
  - PMID:11293175
  - PMC:PMC8496844
  - PMC:PMC10258144
  - PMC:PMC3079579
  - PMC:PMC11116563
  - PMC:PMC3605247
  - PMC:PMC187325
  - PMC:PMC7017989
  - PMC:PMC6737502
  - PMC:PMC11460046
  quotes_not_checkable: 10
  relevance_assessed: 70
  on_topic: 47
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 86
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 84
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  service_unreachable: 84
  obsolescence_unchecked: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ascariasis
- **MONDO ID:** MONDO:0005654 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Ascaris lumbricoides disease or disorder; Ascaris lumbricoides infectious disease; Ascaris lumbricoides caused disease or disorder
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ascariasis** covering all of the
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

Bash and file writes are blocked here, so I'm switching to web search to gather the sources.

I've launched a background lookup to pull exact HPO/UBERON/CL/GO/NCIT/CHEBI term IDs from the EBI OLS API while I continue gathering clinical sources.

All 73 labels were queried against the OLS4 search endpoint (`https://www.ebi.ac.uk/ols4/api/search?q=<label>&ontology=<ontology>&exact=true&fieldList=iri,label,obo_id,ontology_name`). Eleven needed follow-up, listed under "Flagged" below. The IDs are from the JSON responses, not from memory.

**HP (24 of 25 resolved)**
- Abdominal pain — HP:0002027
- Diarrhea — HP:0002014
- Nausea and vomiting — HP:0002017
- Malnutrition — HP:0004395
- Growth delay — HP:0001510
- Intestinal obstruction — HP:0005214
- Cough — HP:0012735
- Dyspnea — HP:0002094
- Wheezing — HP:0030828
- Fever — HP:0001945
- Cholangitis — HP:0030151
- Pancreatitis — HP:0001733
- Abnormal circulating IgE concentration — HP:0410241
- Weight loss — HP:0001824
- Appendicitis — HP:6000143
- Hepatomegaly — HP:0002240
- Urticaria — HP:0001025
- Anemia — HP:0001903
- Abdominal distention — HP:0003270
- Intussusception — HP:0002576
- Volvulus — HP:0002580
- Peritonitis — HP:0002586
- Failure to thrive — HP:0001508
- Eosinophilia — NOT FOUND as an exact label (see Flagged)

**UBERON (14 exact, 2 best matches)**
- small intestine — UBERON:0002108
- jejunum — UBERON:0002115
- ileum — UBERON:0002116
- duodenum — UBERON:0002114
- lung — UBERON:0002048
- liver — UBERON:0002107
- bile duct — UBERON:0002394
- common bile duct — UBERON:0001174
- pancreatic duct — UBERON:0007329
- intestinal mucosa — UBERON:0001242
- gallbladder — UBERON:0002110
- peritoneum — UBERON:0002358
- hepatic portal vein — UBERON:0001639
- cecum — UBERON:0001153 (exact label is "caecum"; see Flagged)
- appendix — UBERON:0001154 (exact label is "vermiform appendix"; see Flagged)
- pulmonary alveolus — UBERON:0002299 (exact label is "alveolus of lung"; see Flagged)

**CL (7 exact, 1 best match)**
- eosinophil — CL:0000771
- goblet cell — CL:0000160
- mast cell — CL:0000097
- alveolar macrophage — CL:0000583
- intestinal tuft cell — CL:0019046
- group 2 innate lymphoid cell — CL:0001069
- intestinal epithelial cell — CL:0002563
- type 2 T helper cell — CL:0000546 (exact label is "T-helper 2 cell"; see Flagged)

**GO (6 exact, 1 not found)**
- type 2 immune response — GO:0042092
- eosinophil chemotaxis — GO:0048245
- mucus secretion — GO:0070254
- microtubule — GO:0005874
- microtubule polymerization — GO:0046785
- inflammatory response to antigenic stimulus — GO:0002437
- immunoglobulin E production — NOT FOUND (see Flagged)

**NCIT (9 of 9)**
- Albendazole — NCIT:C47384
- Mebendazole — NCIT:C47595
- Ivermectin — NCIT:C61796
- Pyrantel Pamoate — NCIT:C75232
- Levamisole — NCIT:C61609
- Piperazine — NCIT:C61892
- Nitazoxanide — NCIT:C47637
- Endoscopic Retrograde Cholangiopancreatography — NCIT:C16430
- Laparotomy — NCIT:C15266

**CHEBI (8 exact, 1 flagged, 1 not found)**
- albendazole — CHEBI:16664
- mebendazole — CHEBI:6704
- ivermectin — CHEBI:6078
- pyrantel — CHEBI:8654
- levamisole — CHEBI:6432
- piperazine — CHEBI:28568
- emodepside — CHEBI:78739
- nitazoxanide — CHEBI:94807 (label is a systematic name, not "nitazoxanide"; see Flagged)
- tribendimidine — NOT FOUND

**Flagged (verify before use)**
- **Eosinophilia (HP):** The exact=true search returned "Increased total eosinophil count" — HP:0001880. That is a non-matching label, most likely matched through a synonym. The non-exact search has no term labelled "Eosinophilia". Top non-exact hits were "Gastrointestinal eosinophilia" (HP:0032064) and "Sputum eosinophilia" (HP:0032017), which are not the same concept. I did not assign an ID.
- **cecum (UBERON):** Best match is "caecum" — UBERON:0001153. The non-exact search also returned "cecum mucosa" (UBERON:0000314), which is a different structure.
- **appendix (UBERON):** Best match is "vermiform appendix" — UBERON:0001154. The non-exact search also returned "mucosa of appendix" (UBERON:0004989), a different structure.
- **pulmonary alveolus (UBERON):** Best match is "alveolus of lung" — UBERON:0002299. Alternative: "pulmonary alveolus epithelium" (UBERON:0004821), which is a different concept.
- **pancreatic duct (UBERON):** The exact result is correct, but "ventral pancreatic duct" (UBERON:0001064) was also returned. It is a different structure.
- **type 2 T helper cell (CL):** No exact match. Best match is "T-helper 2 cell" — CL:0000546. This is the standard term, but confirm it is acceptable.
- **immunoglobulin E production (GO):** NOT FOUND. Candidates returned, none an exact match: "immunoglobulin production" (GO:0002377), "positive regulation of immunoglobulin production" (GO:0002639). Neither is equivalent to "IgE production". Do not substitute either without review.
- **nitazoxanide (CHEBI):** The exact search returned "acetic acid [2-[[(5-nitro-2-thiazolyl)amino]-oxomethyl]phenyl] ester" — CHEBI:94807. The label is the systematic name, not "nitazoxanide". Check the term's synonyms before relying on it.
- **tribendimidine (CHEBI):** NOT FOUND. Both the exact and non-exact searches returned zero results.
- **Appendicitis (HP:6000143):** The ID uses the newer HP:6xxxxxx range. The label matched exactly, but check that this is the term you want.

No other fetches were made. The final URLs read were the OLS4 search URLs listed above, with the query pattern shown at the top.

# Comprehensive Disease Research Report: Ascariasis (MONDO:0005654)

**Interpretation note (stated up front, per ambiguity in the template):** The template asks for "causal gene(s)" and Mendelian-genetics fields (OMIM allelic variants, ACMG variant classification, inheritance pattern, penetrance, carrier frequency, PGx). **Ascariasis has no human causal gene.** It is an infectious disease of the human small intestine caused by the nematode *Ascaris lumbricoides* (and, zoonotically, *Ascaris suum*). The MONDO record for MONDO:0005654 confirms this: its only logical relation is `disease_has_infectious_agent` (RO_0014001) pointing to the parasite, and it carries no causal-gene axiom and no OMIM xref ([OLS4/MONDO record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?short_form=MONDO_0005654)). Accordingly, Sections 4 and 9's Mendelian subfields are answered as **"not applicable — infectious etiology"**, and are replaced with what the human-genetics literature *does* support: quantitative-trait susceptibility loci on **chromosomes 8, 11, and 13** from the Jirel (Nepal) pedigree studies (PMID 18171287), with **no causal gene identified at any locus**. Where the parasite's own genes are relevant (β-tubulin isotype-1 for benzimidazole resistance; *aba-1*/ABA-1 allergen), I flag them explicitly as *parasite* genes, not human genes.

A second interpretation note: the template's suggested resources include many that return nothing for this disease (ClinVar, gnomAD, DECIPHER, COSMIC, PharmGKB, MITOMAP, GTR, OMIA, MGI knockouts for a "disease gene"). I say so in each section rather than filling the space.

---

## 1. Disease Information

### Overview

Ascariasis is the infection of the human gastrointestinal tract by the large intestinal roundworm *Ascaris lumbricoides*, the most prevalent of the soil-transmitted helminthiases (STH). The MONDO definition, retrieved verbatim from OLS4, reads:

> "An infection that is caused by the roundworm Ascaris lumbricoides, many cases of which remain asymptomatic. During the transient larval migratory phase, shortness of breath, fever, and eosinophilia can occur. Depending on the intestinal worm burden, a spectrum of gastrointestinal tract symptoms can occur."
> — [MONDO:0005654, OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?short_form=MONDO_0005654)

The authoritative modern clinical synthesis is the *Nature Reviews Disease Primers* primer by Else et al. (PMID 32467581, DOI 10.1038/s41572-020-0171-3), which pairs ascariasis with trichuriasis as "neglected tropical diseases caused by the gastrointestinal dwelling nematodes," and describes the distinguishing feature of *Ascaris*: unlike *Trichuris*, *A. lumbricoides* larvae "penetrate the gut mucosa and migrate through the liver and lungs before returning to the small intestine." The primer notes that both species "elicit type 2 anti-parasite immunity," that diagnosis rests on "detection of eggs or parasite DNA in faeces," and that "drug effectiveness is very high for *A. lumbricoides* but cure rates for *T. trichiura* are low" ([Europe PMC core record, PMID 32467581](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/s41572-020-0171-3%22&resultType=core&format=json)). The earlier canonical *Lancet* seminar is Bethony et al., "Soil-transmitted helminth infections: ascariasis, trichuriasis, and hookworm" (PMID 16679166), which frames these as "common clinical disorders in humans" and raises concern about "periodic benzimidazole deworming and the emergence of resistance."

The disease is clinically bimodal in a way that matters for knowledge-base modeling: a **transient early migratory (pulmonary/hepatic) phase**, days 4–14 post-ingestion, and a **chronic intestinal phase** driven by adult worm burden, lasting 1–2 years per worm generation.

### Key Identifiers (all retrieved from the MONDO record via OLS4)

| Resource | Identifier |
|---|---|
| **MONDO** | MONDO:0005654 (`label: "ascariasis"`; `is_obsolete: false`; `in_subset: ["gard_rare","otar","rare"]`) |
| **ICD-10-CM** | B77 (also ICD10WHO:B77) |
| **ICD-9** | 127.0 |
| **ICD-11 Foundation** | icd11.foundation:17842540 → `http://id.who.int/icd/entity/17842540` |
| **MeSH** | D001196 |
| **SNOMED CT** | SCTID:2435008 |
| **NCIT** | NCIT:C128392 |
| **DOID** | DOID:456 |
| **UMLS** | C0003950 |
| **EFO** | EFO:0007154 |
| **GARD** | GARD:0027724 |
| **MedGen** | 2087 |
| **CSP** | 1248-7284 |
| **OMIM** | *Absent from the MONDO record* — consistent with non-Mendelian etiology |
| **Orphanet** | *Absent from the MONDO record* |

ICD-10 subcode structure (verified against [ICD-10-CM listings](https://icdlist.com/icd-10/B77) and [AAPC](https://www.aapc.com/codes/icd-10-codes/B77)): B77 is a non-billable header with inclusion terms "ascaridiasis, roundworm infection." Children: **B77.0** ascariasis with intestinal complications; **B77.81** ascariasis pneumonia; **B77.89** ascariasis with other complications; **B77.9** ascariasis, unspecified. The code structure has been unchanged FY2016–FY2026 — useful stability for EHR-based cohort definitions.

### Synonyms

From MONDO (exact synonyms): "Ascaris lumbricoides disease or disorder"; "Ascaris lumbricoides infectious disease"; "Ascaris lumbricoides caused disease or disorder." From ICD-10 inclusion terms: **ascaridiasis**, **roundworm infection**. Clinically used entity-level synonyms not in MONDO but well attested in the literature retrieved here: **biliary/hepatobiliary ascariasis**, **pancreatic ascariasis** (PMID 11293175), **appendiceal ascariasis** ([PMC2850184](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2850184/)), and **Löffler syndrome** for the pulmonary phase (see §3).

### Information provenance

Essentially **all quantitative disease-level information for ascariasis is aggregated/population-derived, not EHR-derived.** The two dominant data-generating designs are (i) community-based cross-sectional parasitological surveys pooled into meta-analyses — e.g. 758 prevalence estimates from 616 studies in 81 countries, 4,923,876 participants (PMID 36401308) — and (ii) cluster-randomized and individually-randomized drug trials. Hospital-based case series supply the complication-rate and case-fatality data, and these are explicitly *not* population-representative (see §11). ICD-coded EHR data on B77 exists in high-income settings but captures almost exclusively imported/complicated disease, so it is a biased sampling frame for this condition.

---

## 2. Etiology

### 2.1 Disease causal factor: an obligate infectious agent

The sole necessary cause is ingestion of embryonated (infective) *A. lumbricoides* eggs, almost always via faecally contaminated soil, hands, water, or raw produce. Causality is essentially deterministic at the level of exposure: there is no latent non-infectious form of this disease.

Key life-cycle parameters (from [CDC DPDx — Ascariasis](https://www.cdc.gov/dpdx/ascariasis/index.html), with WHO corroboration):

- Eggs passed in faeces are **not** immediately infective; larvae "develop to infectivity within fertile eggs after 18 days to several weeks," optimally in moist, warm, shaded soil (CDC DPDx). WHO states the maturation requirement as "eggs passed in faeces need about 3 weeks to mature in the soil before they become infective" ([WHO fact sheet, 18 January 2023](https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections)).
- There is **no direct person-to-person and no autoinfective transmission**, and "*A. lumbricoides*, *T. trichiura*, and hookworms do not multiply in the human host" (WHO fact sheet). This is mechanistically decisive: **worm burden is a pure function of cumulative environmental exposure**, which is why intensity (not just prevalence) tracks sanitation so tightly.
- Lung phase: "the larvae mature further in the lungs (10 to 14 days)" before tracheal migration and swallowing (CDC DPDx).
- Prepatent period: "between 2 and 3 months are required from ingestion of the infective eggs to oviposition by the adult female" (CDC DPDx).
- Fecundity: a female "may produce approximately 200,000 eggs/day" ([MSD/Merck Manuals life-cycle figure](https://www.msdmanuals.com/professional/multimedia/image/ascaris-lumbricoides-life-cycle)).
- Adult lifespan: "1 to 2 years" (CDC DPDx).

**Environmental egg persistence is a core etiologic feature.** The Public Health Agency of Canada pathogen safety data sheet states that eggs are "highly resistant to environmental conditions" and can survive outside the host "up to about six years in mild climates," and that *Ascaris* eggs "appear to be resistant to some strong acids, strong base oxidants, and synthetic detergents" ([PHAC Ascaris PSDS](https://www.canada.ca/en/public-health/services/laboratory-biosafety-biosecurity/pathogen-safety-data-sheets-risk-assessment/ascaris-pathogen-safety-data-sheet.html)). Review literature cites up to 15 years viability under favourable conditions; treat that upper bound cautiously as it traces to a single citation. In wastewater engineering, *Ascaris* eggs "are usually present in the highest concentrations in wastewater and sludges and are also the most resistant to inactivation" ([UNAM Helminth Eggs resource](https://sitios.iingen.unam.mx/HEAD/aboutHelminths.html)), which is why they are the regulatory indicator organism for agricultural sludge reuse. A laboratory inactivation study reported "remarkable resistance of *A. lumbricoides* eggs to laboratory fixatives and disinfectants" ([Kines et al. 2021](https://researchonline.jcu.edu.au/83225/1/kines-et-al-2021-inactivating-effects-of-common-laboratory-disinfectants-fixatives-and-temperatures-on-the-eggs-of-soil.pdf)).

CHEBI/exposure entities relevant here: not well-represented; the exposure is a biological particle, not a chemical.

### 2.2 Risk factors — genetic (human host)

This is the one genuinely "genetic" dimension of ascariasis, and it concerns **susceptibility to heavy infection, not susceptibility to infection per se.** The evidence base is dominated by one extraordinary resource: a single large pedigree from the Jirel population of eastern Nepal.

**Heritability of worm burden (human).** Williams-Blangero et al., *Am J Trop Med Hyg* 1999;60(6):921–926 (PMID 10403321, DOI 10.4269/ajtmh.1999.60.921) studied **1,261 individuals from a single Jirel pedigree**, phenotyping worm burden three independent ways — eggs per gram of faeces, direct expelled-worm counts, and worm biomass. Variance-component analysis attributed **"between 30% and 50% of the variation in worm burden"** to additive genetic effects, with shared household environment accounting for only **"between 3% and 13%"** of phenotypic variance. The use of direct worm counts and biomass (not just egg counts) is what makes this estimate credible — it is not confounded by density-dependent fecundity.

**Linkage/QTL mapping (human).** Williams-Blangero et al., *J Infect Dis* 2008;197(1):66–71 (PMID 18171287, DOI 10.1086/524060) performed a genome-wide linkage scan in **1,258 members of one Jirel pedigree**, identifying **six potential QTLs**, three reaching genome-wide significance:

| Locus | LOD | Genome-wide *P* |
|---|---|---|
| Chromosome **13** | 3.37 | 0.013 |
| Chromosome **11** | 3.19 | 0.020 |
| Chromosome **8** | 3.03 | 0.031 |
| Chromosome 1 | 2.72 | 0.067 (approaching significance) |

Two further loci on chromosomes 1 and 13 showed suggestive linkage. An earlier scan in **444 Jirel individuals** from 98 households, recruited 1995–1996, had already localized effects to chromosomes 1 and 13 ([PNAS 2002, PMC122804](https://pmc.ncbi.nlm.nih.gov/articles/PMC122804)). Secondary literature reports the **13q33** region as subsequently confirmed as an *Ascaris*-susceptibility QTL "although underlying genes are still unknown," with *LIG4* and *TNFSF13B* (BAFF) named as positional candidates associated with *Ascaris*-specific IgE/IgG in a separate tropical population.

**Critical caveat for knowledge-base entry:** no gene at any of these loci has been functionally validated. There are **no ClinVar entries, no ACMG-classifiable variants, no gnomAD allele-frequency annotations, and no pathogenic/likely-pathogenic variant set** for ascariasis susceptibility. Any KB field expecting an HGNC-anchored causal gene should be left empty with an explicit "infectious etiology; susceptibility QTLs only, genes unidentified" annotation.

**Animal-model heritability, which strongly corroborates the human estimate.** Nejsum et al., *Heredity* 2009;102(4):357–364 (PMID 19142203, DOI 10.1038/hdy.2008.131) infected **195 piglets from 19 sows and 13 Duroc boars** with *A. suum* and *T. suis*. Heritability of log(FEC+1) for *A. suum* was **0.29–0.31** at weeks 7–14 post-infection; heritability of log worm counts was **0.45**; the genetic correlation between *T. suis* and *A. suum* egg counts was **0.75–0.89**. That cross-species genetic correlation implies shared host genetic machinery governing resistance to multiple GI nematodes — biologically the most interesting finding in this literature and a strong argument that the human chromosome 8/11/13 loci are immune-regulatory rather than *Ascaris*-specific.

**The predisposition controversy.** "Predisposition" — the reproducible tendency of the same individuals to reacquire heavy burdens after chemotherapy — is real but its *individual* component is contested. Walker, Hall & Basáñez (*PLoS Negl Trop Dis* 2011, DOI [10.1371/journal.pntd.0001047](https://dx.doi.org/10.1371/journal.pntd.0001047); [PMC3082514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3082514)) reanalysed chemo-expulsion data and concluded that "individual predisposition is extremely weak once the clustering effect of the household has been accounted for. This suggests that predisposition is of limited importance to the epidemiology of roundworm infection." An independent family study found that "if there is a genetic basis for predisposition, then the data suggest that the effects of this genetic basis are overwhelmed by other, environmental or behavioural features of the family household." Household size strongly shaped burden: "the number of family members living in the house strongly influenced the mean *Ascaris* burden and proportion of relatively heavy infections within adults and children." A Bangladeshi analysis attributed **more than half** the variability in household clustering to household exposure risk factors.

**Resolution for the KB:** the Jirel pedigree (where household effects were explicitly modelled and found small, 3–13%) and the household-clustering analyses are not strictly contradictory — they are measuring different partitions in different transmission settings. The honest summary is: heritability of *Ascaris* burden is substantial where measured with direct worm counts in a structured pedigree, but in most community settings household-level exposure dominates observed clustering.

### 2.3 Risk factors — environmental, behavioural, demographic

- **Inadequate sanitation and water** — the dominant modifiable factor; quantified in §13.
- **Age.** Peak prevalence and intensity in school-age children. WHO's at-risk denominators: "Over 260 million preschool-age children, 654 million school-age children, 108 million adolescent girls and 138.8 million pregnant and lactating women" live in areas of intense transmission (WHO fact sheet). A systematic review confirmed prevalence "higher in children, in rural communities, and in countries or regions with lower income and human development indices" (PMID 36401308).
- **Rural residence; low socioeconomic status; low maternal education.** Severe pediatric obstruction series repeatedly note disease "more so in children of low socioeconomic status" ([Wardhan et al., 33 pediatric cases](https://link.springer.com/article/10.1007/BF00181840)).
- **Climate.** PMID 36401308 found "a trend toward higher prevalence with higher mean annual relative humidity, precipitation and environmental temperature" — consistent with the egg's requirement for moist warm soil to embryonate.
- **Use of untreated human excreta ("night soil") as fertiliser; open defecation; geophagia; contaminated raw vegetables.**
- **Pig contact / pig farming** — occupational risk for zoonotic *A. suum*, including a documented pediatric Löffler syndrome case following pig-farm exposure with "markedly elevated serum *Ascaris*-specific IgE" ([PMC5043414](https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414)).
- **Household crowding** (see above).
- **Sex.** No consistent large sex differential in infection is established in the sources retrieved; see §9.
- **Iatrogenic/anatomical risk for the biliary complication:** "predisposing factors for recurrent worm invasion include previous cholecystectomy or sphincterotomy or even prolonged fasting" ([Insights into Imaging review, DOI 10.1007/s13244-015-0428-7](https://link.springer.com/article/10.1007/s13244-015-0428-7)). This is an important, often-missed risk factor: sphincter of Oddi incompetence converts an intestinal infection into a hepatobiliary emergency.

### 2.4 Protective factors

**Environmental/behavioural (quantified).** Strunz et al., *PLoS Med* 2014;11(3):e1001620 (PMID 24667810, [PMC3965411](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3965411/)) meta-analysed WASH exposures against STH:

> "A lower odds of infection with any STH was observed for those people who use treated water (odds ratio [OR] of 0.46), have access to sanitation (OR of 0.66), wear shoes (OR of 0.30), and use soap or have soap availability (OR of 0.53)."

Treated water: **OR 0.46 (95% CI 0.36–0.60)**. *Ascaris*-specific: "Piped water access was associated with lower odds of *A. lumbricoides* (OR 0.40, 95% CI 0.39–0.41) and *T. trichiura* infection (OR 0.57, 95% CI 0.45–0.72), but not any STH infection (OR 0.93, 95% CI 0.28–3.11)." The authors caution: "Overall quality of evidence was low due to the preponderance of observational studies," and results "reflect an average of many potentially distinct effects." Note the *Ascaris*-specific piped-water CI (0.39–0.41) is implausibly tight, suggesting it is driven by one or two very large surveys — flag this if the number is entered into a KB.

Note also that **shoe-wearing (OR 0.30)** is a hookworm-driven effect and should not be propagated as an *Ascaris* protective factor; *Ascaris* transmission is oral, not percutaneous.

**Nutritional.** A Malaysian randomized trial in vitamin-A-deficient schoolchildren found that "red palm olein-enriched biscuit supplementation lowers *Ascaris lumbricoides* reinfection at 6 months after treatment," and a related review states "vitamin A supplementation in conjunction with deworming treatment was found to reduce *A. lumbricoides* reinfection in children, but the effect was less evident in stunted children" ([review, PMC10241531](https://pmc.ncbi.nlm.nih.gov/articles/PMC10241531)). This is a genuine bidirectional relationship (see §6.5) and one of the few *host-nutrition-as-protection* signals in STH.

**Dietary fermentable fibre (experimental, pig).** A recent *Frontiers in Immunology* study reported that fermentable fibre impaired parasite development alongside immune changes: "Small intestinal Th2 responses, goblet cell expansion and the production of the anti-helminth effector molecules Arg1 and RELM-β were increased, along with elevated peripheral eosinophil counts" ([Front Immunol 2026;1788681](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1788681/full)). Evidence class: **model organism (pig), not human.**

**Genetic protective factors.** None identified. There is no *Ascaris* analogue of the sickle-trait/malaria or FUT2/norovirus protective paradigm in the retrieved literature. The chromosome 8/11/13 QTLs are susceptibility signals of unknown direction at the allele level.

### 2.5 Gene–environment interactions

Mechanistically, the G×E structure of ascariasis is unusually clean and worth modelling explicitly:

**Exposure (environmental, from sanitation/soil) sets the *mean* worm burden; host genetics (30–50% heritable) sets the *distribution* around that mean; the product determines who crosses the morbidity threshold.** Because *Ascaris* cannot replicate in the host and morbidity is strictly burden-dependent, this is a dose-response disease in which the dose has an environmental numerator and a genetic denominator. A corollary, supported by Nejsum's cross-species genetic correlation of 0.75–0.89 (PMID 19142203), is that host genetic resistance is likely a general anti-nematode type-2-immunity trait rather than an *Ascaris*-specific one.

No formal statistical G×E interaction tests for ascariasis were retrieved; CTD, PheGenI, and GxE databases return no curated *Ascaris* G×E content. The nutrition–infection interaction (vitamin A status × reinfection) is the best-documented candidate but has been analysed as a main effect, not an interaction.

---

## 3. Phenotypes

Ascariasis has **no HPO disease annotation.** I attempted the HPO/Monarch annotation endpoints for MONDO:0005654 directly: `hpo.jax.org/api/network/annotation/MONDO:0005654` and `ontology.jax.org/api/network/annotation/MONDO:0005654` both returned HTTP 404, and the Monarch page returned an empty JS shell. The OLS4 MONDO record contains no phenotype axioms. **The HP terms below are my mappings of literature-described manifestations onto HP terms whose IDs I verified individually against the EBI OLS4 search API in this session; they are proposals for curation, not existing HPO annotations.**

Frequencies below are literature-derived and heterogeneous; I give the source class for each.

### 3.1 Asymptomatic / subclinical infection — the modal phenotype

MONDO's own definition notes "many cases of which remain asymptomatic." WHO states: "People with infections of light intensity (few worms) usually do not suffer from the infection" (WHO fact sheet). This is the single most important epidemiological fact about ascariasis phenotype: with ~732 million infected (PMID 36401308) but only ~3,205 attributable deaths in 2017, the overwhelming majority of infections are clinically silent or minimally symptomatic. **Any KB frequency field must therefore be explicit about denominator: "% of infected persons" vs "% of symptomatic/hospitalized persons."** Hospital series massively over-represent obstruction.

### 3.2 Phase 1 — Larval migratory phenotypes (days ~4–14; "Löffler syndrome")

| Phenotype | Proposed HP term | Type | Characteristics |
|---|---|---|---|
| Cough (typically dry) | **HP:0012735** | symptom | acute, self-limited, resolves ≤1 month |
| Dyspnoea | **HP:0002094** | symptom | mild; "absent or mild respiratory symptoms" |
| Wheezing | **HP:0030828** | clinical sign | episodic |
| Fever | **HP:0001945** | clinical sign | low-grade, transient |
| Increased total eosinophil count (eosinophilia) | **HP:0001880** | laboratory abnormality | marked; peaks during migration |
| Urticaria | **HP:0001025** | physical manifestation | hypersensitivity-mediated |
| Abnormal circulating IgE concentration | **HP:0410241** | laboratory abnormality | *Ascaris*-specific IgE markedly elevated |
| Migratory pulmonary opacities | *no satisfactory HP term found* | imaging/radiographic | "fleeting migratory pulmonary opacities" |

Merck Manuals (professional) characterizes Löffler syndrome as "absent or mild respiratory symptoms (most often dry cough), fleeting migratory pulmonary opacities, and peripheral blood eosinophilia," and "the disease usually resolves within 1 month" ([Merck Manual, Löffler Syndrome](https://www.merckmanuals.com/professional/pulmonary-disorders/interstitial-lung-diseases/l%C3%B6ffler-syndrome)). Historically, "in Löffler's original series, most of the cases described were due to *Ascaris* infections," and the *Ascaris*-related form "is self-limited, so specific therapy at the time of symptoms is generally not necessary." Severe cases exist: in the pig-farm-exposure *A. suum* pediatric case, "systemic corticosteroids were effective in treating the patient's acute respiratory compromise" ([PMC5043414](https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414)).

**Progression:** episodic/self-limited, non-recurrent per exposure cohort. **Onset:** childhood predominantly (reflecting exposure); any age on first heavy exposure. **QoL impact:** low and transient for most; occasionally requires hospitalization. Note that in non-endemic settings this phase is the commonest *diagnosed* presentation and is frequently misattributed to asthma — a differential-diagnosis flag.

### 3.3 Phase 2 — Intestinal phenotypes (chronic, burden-dependent)

| Phenotype | Proposed HP term | Type | Frequency/severity notes |
|---|---|---|---|
| Abdominal pain | **HP:0002027** | symptom | commonest symptomatic complaint; mild-moderate; fluctuating |
| Abdominal distention | **HP:0003270** | clinical sign | with heavy burden |
| Diarrhea | **HP:0002014** | symptom | WHO: heavier infections cause diarrhoea |
| Nausea and vomiting | **HP:0002017** | symptom | prominent in obstruction |
| Malnutrition | **HP:0004395** | physical manifestation | burden-dependent; see §6.5 |
| Failure to thrive | **HP:0001508** | physical manifestation | young children |
| Growth delay | **HP:0001510** | physical manifestation | "impaired growth" (WHO) |
| Weight loss | **HP:0001824** | physical manifestation | |
| Anemia | **HP:0001903** | laboratory abnormality | **weakly/not causally linked to *Ascaris*** — see caveat |
| Passage of worm per rectum/mouth | *no satisfactory HP term found* | clinical sign | pathognomonic when it occurs |

WHO's morbidity statement: heavier infections "can cause diarrhoea, abdominal pain, malnutrition, malaise, and impaired growth," and "very high-intensity infections can cause intestinal obstruction that requires surgery" (WHO fact sheet).

**Anemia caveat (important for KB accuracy):** anaemia is a *hookworm* phenotype, driven by intestinal blood loss — WHO attributes "chronic intestinal blood loss, which can lead to anaemia" specifically to hookworm. The 2019 Cochrane review found that deworming "probably has no effect on height, haemoglobin, cognition, and mortality" (PMID/Cochrane CD000371.pub7). Anaemia should be annotated to ascariasis only as a weak/co-infection-confounded association, not as a disease phenotype.

### 3.4 Phase 2 complications — severe/surgical phenotypes

| Phenotype | Proposed HP term | Notes |
|---|---|---|
| Intestinal obstruction | **HP:0005214** | the dominant severe complication |
| Volvulus | **HP:0002580** | 31% in one 16-child series |
| Intussusception | **HP:0002576** | reported |
| Peritonitis | **HP:0002586** | from perforation |
| Appendicitis | **HP:6000143** | appendiceal ascariasis |
| Cholangitis | **HP:0030151** | hepatobiliary ascariasis |
| Pancreatitis | **HP:0001733** | pancreatic duct invasion |
| Hepatomegaly | **HP:0002240** | with hepatic abscess |

**Quantified frequencies (hospital-based denominators only).** The most-cited pooled analysis (de Silva et al., 1997; accessed here via secondary citation — [Scilit record](https://scilit.com/publications/81f4875e1d00e3908be2c7bc6a290764) and [wikidoc summary](https://wikidoc.org/index.php/Ascariasis_natural_history)) found intestinal obstruction "accounted for 38–87.5% of all complications (weighted mean 72%) among hospitalized patients," with "the mean age of obstruction patients at or below 5 years in most studies." I was unable to retrieve the primary de Silva paper directly in this session; treat these as secondary-sourced.

Single-centre series: a 16-child series (2008–2011) found 6 with acute obstruction from an ileal worm bolus and **volvulus in 31%**; the authors note "most series report intestinal luminal occlusion as the most common presentation ranging from 50% to 65%," while their own rate was 35% ([PMC3409899](https://pmc.ncbi.nlm.nih.gov/articles/PMC3409899)). An 11-patient appendiceal-ascariasis series from Kobe reported "intestinal obstruction by worms was observed in seven patients (63.6%)" ([PMC2850184](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2850184/)). A Kashmiri tertiary centre described *Ascaris* as "the most common cause of bowel obstruction among children" at their hospital ([Pediatr Surg Int, DOI 10.1007/s00383-009-2486-8](https://link.springer.com/doi/10.1007/s00383-009-2486-8)).

Hepatobiliary presentations: worms "can cause biliary colic, cholangitis, cholecystitis, acute pancreatitis, and hepatic abscess," and with repeated traversal "ascarides traverse the ducts repeatedly, get trapped and die, leading to formation of hepatolithiasis" (PMID 11293175; [Insights Imaging](https://link.springer.com/article/10.1007/s13244-015-0428-7)). In a 42-case Indian-subcontinent biliary series, "conservative management was successful in 83.3% (35 patients)" ([PMC2702965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2702965/)).

### 3.5 Extra-intestinal / immunological phenotypes

**Bronchial hyperreactivity and atopy.** A 2022 JACI meta-analysis of 80 studies/99,967 participants found **no overall association** between helminth infections and allergic disease, but *Ascaris* specifically was associated with increased bronchial hyperreactivity in children (**RR 1.41, 95% CI 1.17–1.70**) and atopy in infected adults (**RR 1.37**); the authors rated evidence "low to moderate" and found "no study that addressed the association between helminth infection and clinical outcomes of allergic diseases" ([redi.cedia.edu.ec record](https://redi.cedia.edu.ec/document/263792)). An earlier meta-analysis (PMID 16778161) reported *A. lumbricoides* associated with significantly increased odds of asthma (**OR 1.34, 95% CI 1.05–1.71; 20 studies**), while concluding "parasite infections do not in general protect against asthma, but infection with hookworm may reduce the risk of this disease." A Bangladeshi cohort found anti-*Ascaris* IgE associated with ever-asthma (**OR 1.86, 95% CI 1.14–3.04**, highest vs lowest quartile) ([PMC4139537](https://pmc.ncbi.nlm.nih.gov/articles/PMC4139537)), and another study concluded "anti-*A. lumbricoides* IgE antibodies, but not active *Ascaris* infections, are associated with wheezing and atopy." **Mechanistic reading: it is sensitization (IgE to ABA-1/Asc l 1), not current worm carriage, that tracks with airway phenotype** — a distinction a KB should preserve, as it means the "hygiene hypothesis protective helminth" narrative does not hold for *Ascaris*.

### 3.6 Quality-of-life impact

No EQ-5D, SF-36, or PROMIS data specific to ascariasis were retrievable in this session; this is a genuine evidence gap. The available QoL proxy is the DALY burden (§11) and the growth/cognition literature, which is largely null for population deworming (§12). Per-phenotype qualitative assessment:

- Asymptomatic/light infection: negligible.
- Chronic abdominal pain + malnutrition in children: moderate, sustained, with plausible educational knock-on (claimed but not demonstrated — see §12).
- Intestinal obstruction: severe, acute, with surgical risk and 2.6–9.7% case fatality.
- Hepatobiliary ascariasis: severe, recurrent, with hepatolithiasis as a chronic sequela.
- Löffler syndrome: mild and self-limited.

---

## 4. Genetic/Molecular Information

### 4.1 Causal genes — not applicable

**There is no human causal gene for ascariasis.** No OMIM entry, no ClinVar submissions, no HGMD entries, no ACMG/AMP-classifiable variant set, no germline/somatic distinction, no gnomAD allele frequencies, no modifier-gene catalogue, no chromosomal abnormalities, and no DECIPHER/dbVar structural variants pertain to this disease. The MONDO record's only relation is `disease_has_infectious_agent`. KB fields for causal gene, variant classification, variant type, allele frequency, somatic-vs-germline, and functional consequence should be populated as **"N/A — infectious disease"** rather than left ambiguously blank.

### 4.2 Human susceptibility loci (the correct substitute content)

As detailed in §2.2: genome-wide-significant QTLs on **chr13 (LOD 3.37, P=0.013)**, **chr11 (LOD 3.19, P=0.020)**, **chr8 (LOD 3.03, P=0.031)**, and near-significant **chr1 (LOD 2.72, P=0.067)** in 1,258 Jirel pedigree members (PMID 18171287); heritability 30–50% (PMID 10403321). Positional candidates at 13q33 reported in secondary literature: ***LIG4***, ***TNFSF13B*** — associated with anti-*Ascaris* IgE/IgG in an independent tropical cohort, but **not established as causal.** No fine-mapping, no eQTL colocalization, no functional follow-up was retrievable.

### 4.3 Parasite genomics (the substantive molecular content for this disease)

**The *A. suum* reference genome.** Jex et al., *Nature* 2011;479(7374):529–533 (DOI [10.1038/nature10553](https://www.doi.org/10.1038/nature10553)): "a 273 megabase draft genome of *A. suum*, which has low repeat content (4.4%) and encodes about 18,500 protein-coding genes," sequenced at ~80× coverage on Illumina HiSeq 2000 with companion RNA-seq of adults and larvae from pig tissues. Comparatively, *A. suum* showed greatest genome synteny with *Brugia malayi*. Drug-discovery relevance: the authors identified a homologue of the *C. elegans* monepantel receptor, implying monepantel susceptibility ([GenomeWeb coverage](https://www.genomeweb.com/node/256141)).

**The human-derived *Ascaris* genome and the species question.** A 2020 *eLife* study ([eLife 61562](https://elifesciences.org/articles/61562)) assembled a reference from a human-derived worm and found "an exceptionally high-sequence similarity (>99% identity)" between human *Ascaris* reads and the *A. suum* reference. Of 68 additional worms, "the majority of these worms (63/68) possessed mitochondrial genomes that clustered closer to the pig parasite *Ascaris suum* than to *A. lumbricoides*," leading the authors to conclude that "*A. suum* and *A. lumbricoides* form a genetic complex that is capable of interbreeding." Molecular evidence of hybridization is independently reported ([PMC7647404](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7647404/)). Note the UniProt taxonomy record for *A. suum* (taxon 6253) itself lists "*Ascaris lumbricoides*" as a synonym. **KB implication: the taxonomic boundary between MONDO:0005654's infectious agent and the pig parasite is not clean, which has direct consequences for how zoonotic transmission is modelled (§14).**

**β-tubulin and benzimidazole resistance — the one clinically actionable parasite-gene locus.** The F200Y SNP in β-tubulin isotype-1 was first reported in *A. lumbricoides* across seven populations ([PLOS One 2019, PMC6797262](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6797262/)), though without treatment history to link SNP to drug exposure. F167Y, E198A, and F200Y have since been screened in South African isolates ([Braz J Infect Dis, PMC12266506](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12266506/)). But the picture is unresolved and the complications are instructive:

- "Resistance has never been confirmed in *Ascaris* spp., but reduced efficacy has been observed" ([PMC8496844](https://pmc.ncbi.nlm.nih.gov/articles/PMC8496844)).
- A Rwandan study found reduced albendazole efficacy with **no** mutations at codons 167, 198, or 200.
- "This study demonstrated the presence of at least seven β-tubulin genes in *Ascaris* worms," and deep amplicon sequencing of the two most highly expressed genes found no resistance-associated SNPs ([PMC9143322](https://pmc.ncbi.nlm.nih.gov/articles/PMC9143322)).
- A review argues "the sole focus on the codon 167, 198, or 200 β-tubulin mutations has likely contributed to the failure to diagnose resistance in ascarids" ([PMC10258144](https://pmc.ncbi.nlm.nih.gov/articles/PMC10258144)).
- Functional support comes from heterologous competitive-fitness assays: "all parasite β-tubulin alleles conferred BZ resistance as shown by an increase in allele frequency when competed against a wild-type control strain" — in *C. elegans*, not *Ascaris*.
- Molecular docking work has modelled the key interactions of these mutations in *Ascaris* β-tubulins ([PMC9374697](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9374697/)).

**Conclusion for the KB:** F200Y is a *validated* resistance marker in veterinary nematodes, *detected* in *A. lumbricoides*, and *not yet linked* to human treatment failure. Surveillance should cover the whole β-tubulin family, not the three canonical codons.

**ABA-1 / Asc l 1 — the major allergen.** ABA-1 is a nematode polyprotein allergen (NPA), synthesized as a long repeating precursor "translated as a polyprotein which is then processed into 14 kDa monomers," with cleaved units of ~15 kDa falling into classes A and B ([Glasgow thesis](https://theses.gla.ac.uk/75608/1/13833412.pdf); [Xia et al. 2000](https://www.chem.gla.ac.uk/staff/alanc/Xia-etal2000.pdf)). It is a fatty-acid-binding protein forming a dimer. A structural analysis notes nematodes "cannot synthesize these lipids," so NPAs "may also be crucial for extracting nutrients from their hosts," and "may also alter immune responses by controlling the lipids by which the immune and inflammatory cells communicate" ([PMC3079579](https://pmc.ncbi.nlm.nih.gov/articles/PMC3079579)). The IgE response to ABA-1 is MHC-restricted in rat ("only RT1u strains were found to respond following infection"), and a 2002 study concluded "the allergic responses to ABA-1 are not a result of an intrinsic allergenicity of the protein but are more a reflection of the wider induction of a Th2 response by the infection" (PMID 12379682). Registered allergen designation: **Asc l 1** ([ThermoFisher allergen encyclopedia](https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/p1.html)).

### 4.4 Epigenetics

No human epigenetic data for ascariasis were retrievable (ENCODE, Roadmap, MethBase, DiseaseMeth return nothing disease-specific). This is a genuine gap, not a negative finding.

---

## 5. Environmental Information

**Environmental factors.** The operative environmental agent is faecally contaminated soil containing embryonated eggs. Determinants of local force-of-infection: absence of improved sanitation; open defecation; use of untreated human excreta as fertiliser; warm, moist, shaded clay-rich soils; high relative humidity, precipitation, and temperature (PMID 36401308). Egg ecology: eggs "tend to stay near the surface," and "faecal material commonly disperses, due to for instance leaching, over a short period in soil"; survival "varies with soil composition and climate, as well as other abiotic and biotic factors." A noted knowledge gap is "a lack of understanding of *Ascaris* spp. survival and inactivation in arid and semi-arid climates," and "the effect of UV on *Ascaris* eggs has not been adequately studied yet." Chemical/radiation/occupational toxicant exposures play **no established role**; CTD and EPA databases contribute nothing here.

**Lifestyle factors.** Geophagia; hand hygiene and soap availability (OR 0.53 for any STH, PMID 24667810); consumption of raw unwashed vegetables; barefoot play (relevant to co-infecting hookworm, not *Ascaris* itself); pig husbandry. Smoking, alcohol, and exercise have no established relationship.

**Infectious agents.**
- ***Ascaris lumbricoides*** — **NCBI Taxon 6252**, rank species, common name "Giant roundworm," parent *Ascaris* (6251); lineage Nematoda > Chromadorea > Rhabditida > Spirurina > Ascaridomorpha > Ascaridoidea > Ascarididae > *Ascaris* ([UniProt Taxonomy](https://rest.uniprot.org/taxonomy/search?query=%22Ascaris%20lumbricoides%22&format=json)).
- ***Ascaris suum*** — **NCBI Taxon 6253**, rank species, common name "Pig roundworm," listing "*Ascaris lumbricoides*" as a synonym.
- Genus ***Ascaris*** — **NCBI Taxon 6251** (parent Ascarididae, 6250; 67 reviewed and 91,973 unreviewed UniProt proteins).
- Also catalogued: *Ascaris lumbricoides* Tas virus (taxon 324916) and *Ascaris suum* RNA Virus 1 (taxon 3157773) — parasite-infecting viruses of unknown clinical relevance.

Co-infection context: *Ascaris* commonly co-occurs with *T. trichiura*, hookworms (*Necator americanus*, *Ancylostoma duodenale*), *Strongyloides stercoralis*, and *Giardia*; the pig-heritability data show *Ascaris* and *Trichuris* resistance are genetically correlated (r_g 0.75–0.89, PMID 19142203), which likely explains much observed co-infection clustering beyond shared exposure.

---

## 6. Mechanism / Pathophysiology

### 6.0 The causal chain, as an ordered sequence

Steps marked **[D]** are demonstrated in humans; **[M]** demonstrated in model organisms (pig/mouse) and inferred for humans; **[I]** inferred/hypothesized.

1. **Faecal deposition of unembryonated eggs onto soil** by an infected human (or pig, for *A. suum*) **leads to** environmental contamination with a non-infective stage. **[D]**
2. **Soil embryonation over ~18 days to 3 weeks** (temperature-, moisture-, and shade-dependent) **converts** the egg to the infective L3-containing stage; the chitin/ascaroside-rich eggshell **confers** multi-year environmental persistence and chemical resistance, **which results in** a reservoir that is not cleared by chemotherapy of humans alone. **[D]** — *This step is why MDA cannot interrupt transmission by itself (see §13 and the DeWorm3 result).*
3. **Ingestion of embryonated eggs** (hand-to-mouth, contaminated produce/water) **leads to** gastric passage and **hatching in the small intestine**, releasing L3 larvae. **[D]**
4. **L3 penetrate the intestinal mucosa** (caecum/proximal colon is a principal entry site in the pig model) **and enter** the portal venous system / mesenteric lymphatics. **[M]** — Urban et al. demonstrated that a **pre-hepatic gut barrier** exists by showing that "*in vitro* hatched larvae injected in the mesenteric veins caused white spots, while orally administered eggs did not," i.e. immune animals block larvae *before* the portal circulation ([PMC11116563](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11116563/)).
   - **Branch 4a (immune host):** a local caecal response — "eosinophilia, mastocytosis and goblet cell hyperplasia" at the site of larval entry — **leads to** antibody-dependent eosinophil-mediated larval killing: "eosinophils were efficient in killing the larvae *in vitro* when incubated together with serum from immune animals." **This results in** aborted infection, the basis of acquired resistance. **[M]**
5. **Portal transit carries L3 to the liver**, where mechanical traversal of hepatic parenchyma **causes** focal eosinophilic granulomatous inflammation — the "milk spot"/white-spot lesion. **[M, D in pig]** In pigs these appear within ~7–14 days and regress over 1–4 weeks ([Merck Vet Manual](https://www.merckvetmanual.com/en-ca/digestive-system/gastrointestinal-parasites-of-pigs/ascaris-suum-in-pigs); [Iowa State](https://vetmed.iastate.edu/node/7705)).
   - **Branch 5a (host-genetic modulation):** in mice, CBA/Ca (resistant) vs C57BL/6 (susceptible) differ at this step. "An earlier intense inflammatory response coupled with more rapid tissue repair in the hepatic lobes was observed in CBA/Ca mice," which the authors propose **limits onward migration to the lungs** ([Parasitology, Cambridge](https://cambridge.org/core/journals/parasitology/article/genetic-influence-on-the-kinetics-and-associated-pathology-of-the-early-stage-intestinalhepatic-migration-of-ascaris-suum-in-mice/30D7980D47180F2E0F5100A4CD430FFB)). **[M, mechanism inferred]** Note the liver-stage strain difference is inconsistent across studies (see §15).
6. **L3 reach the pulmonary capillaries and break into alveoli**, where they **mature for 10–14 days** (CDC DPDx) — **[D]** — and this traversal **causes** a marked eosinophilic alveolitis with IgE-mediated hypersensitivity, **producing** the clinical syndrome of cough, wheeze, transient migratory infiltrates, and peripheral eosinophilia (**Löffler syndrome**). **[D]** In mice, "the passage of the larval stages through the mouse lungs was associated with a marked inflammatory response in both strains. C57BL/6j mice exhibited increased inflammation relative to CBA/Ca mice." A 2024 study makes the key point that this type-2 response is **pathogenic, not protective** at this stage: "a strong local and systemic type 2 immune response during hepato-tracheal helminth larval migration is associated with pathology rather than protection" ([PMC, pmid 38942904](https://pmc.ncbi.nlm.nih.gov/articles/pmid/38942904)). **[M]**
7. **Larvae ascend the bronchial tree, are swallowed, and re-enter the small intestine**, where they **moult to L4 and then to adults** over a total prepatent period of **2–3 months**. **[D]**
8. **Arrival of L4 in the small-intestinal lumen triggers** local Th2 accumulation: "we observed an accumulation of Th2 cells upon the arrival of fourth-stage larvae (L4) to the small intestinal lumen. Significant Th2 cell accumulation in the small intestine occurs only when L4 complete the body migration" ([PMC11116563](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11116563/)). **[M, pig]** Notably, in juvenile pigs this occurs "in a setting of ongoing Th1 expansion," which **may blunt** the protective Th2 program in growing animals — a plausible mechanistic explanation for the age-prevalence peak in children. **[I]**
9. **Type-2 effector cytokines IL-4, IL-5, IL-13 drive** eosinophil recruitment, goblet-cell hyperplasia, mucus hypersecretion, and Arg1/RELM-β production, **which interferes with** worm establishment and may expel luminal stages: "these cytokines induce eosinophil recruitment, goblet cell hyperplasia, and mucus hypersecretion." **[M]** Whether IL-4 acts directly on expulsion or only via eosinophils/goblet cells is **unresolved**; one source states plainly that regarding the gut barrier, "little is known of what immunological factors are associated with this protective immune mechanism." **[gap]**
10. **Surviving adults (up to 20–35 cm) occupy the jejunum/ileum**, feeding on luminal contents, each female shedding **~200,000 eggs/day**, closing the cycle at step 1. **[D]**
11. **From adult burden, three divergent morbidity branches:**
    - **11a — Nutritional branch.** Adult worms **compete for and impair absorption of** nutrients; luminal/mucosal effects **produce** lactose maldigestion and impaired vitamin A absorption, **leading to** growth faltering. Demonstrated: "*Ascaris*-infected children showed a significantly poorer degree of lactose digestion following a test oral load than uninfected children," and crucially "lactose digestion was still not fully complete for at least 3 weeks following anthelmintic treatment" — i.e. a **persistent mucosal lesion, not mere luminal competition** ([Parasitology, Panama studies](https://www.cambridge.org/core/journals/parasitology/article/contributions-of-ascariasis-to-poor-nutritional-status-in-children-from-chiriqui-province-republic-of-panama/211D7EFC235D690DE65339DD6F135E5F)). Proposed downstream: "growth retardation, undernutrition, impaired cognitive functions and low educational outcomes" ([Galgamuwa et al., BMC Pediatrics 2018;18:13](https://bmcpediatr.biomedcentral.com/track/pdf/10.1186/s12887-018-0984-3)) — **[I; and the cognitive/growth link is NOT supported at population level by Cochrane CD000371.pub7 — see §12]**. Earlier work on *Ascaris* and malabsorption "has, however, yielded some contradictions."
    - **11b — Mechanical obstructive branch.** High burden **leads to** formation of a worm bolus, typically in the narrow terminal ileum, **causing** luminal occlusion → intestinal obstruction → and in a substantial minority, **volvulus** (bolus acts as a lead point/fulcrum), **intussusception**, ischaemia, **perforation**, **peritonitis**, and death. **[D]** Note the paediatric age concentration (mean age ≤5 y) reflects the ratio of worm volume to intestinal lumen diameter — a purely geometric mechanism, and the clearest example in this disease of burden-threshold morbidity.
    - **11c — Migratory/ectopic branch.** Adult worms exhibit **aberrant migration** into the ampulla of Vater and biliary tree (facilitated by prior sphincterotomy/cholecystectomy or prolonged fasting, which **reduce** sphincter of Oddi tone), **causing** biliary colic, obstructive cholangitis, cholecystitis, hepatic abscess, and pancreatic-duct obstruction → **acute pancreatitis**. Chronically, "ascarides traverse the ducts repeatedly, get trapped and die, leading to formation of hepatolithiasis" — dead worm fragments **act as** nidus for stone formation (PMID 11293175). Also appendiceal lumen entry → **appendicitis**. **[D]**
12. **Parallel immunological branch (independent of burden):** larval antigens — principally the polyprotein allergen **ABA-1/Asc l 1** — **drive** parasite-specific IgE, **which results in** systemic type-2 sensitization. This sensitization, rather than current infection, **is associated with** bronchial hyperreactivity and atopy (RR 1.41 in children; anti-*Ascaris* IgE OR 1.86 for ever-asthma). **[D, association only; causality unresolved]** Mechanistic candidate: ABA-1's lipid-binding function may "alter immune responses by controlling the lipids by which the immune and inflammatory cells communicate." **[I]**

### 6.1 Molecular pathways

The pathways with actual evidence here are host-immune and parasite-pharmacological, not classical oncogenic/metabolic cascades. Wnt, MAPK, mTOR, PI3K-AKT have **no established disease-specific role** in ascariasis — a KB should not populate these fields by analogy.

- **Type-2 immune signalling.** IL-4/IL-13 → IL-4Rα → STAT6 → goblet-cell differentiation, mucus (Muc2) secretion, RELM-β, Arg1; IL-5 → eosinophilopoiesis and chemotaxis; IL-25/IL-33/TSLP → ILC2 activation (the ILC2 and tuft-cell upstream arm is inferred from the broader nematode literature rather than demonstrated for *Ascaris* specifically). GO: **type 2 immune response (GO:0042092)**, **eosinophil chemotaxis (GO:0048245)**, **mucus secretion (GO:0070254)**, **inflammatory response to antigenic stimulus (GO:0002437)**. For IgE production, no exact GO term was found; the nearest retrieved terms are **immunoglobulin production (GO:0002377)** and **positive regulation of immunoglobulin production (GO:0002639)**, neither equivalent — flag for a possible new-term request.
- **Benzimidazole target pathway (parasite).** Albendazole/mebendazole bind parasite β-tubulin → inhibit **microtubule polymerization (GO:0046785)** → disrupt the **microtubule (GO:0005874)** cytoskeleton → block glucose uptake and secretory vesicle transport in the worm's tegument/intestine → energy depletion → immobilization and death. Resistance maps to β-tubulin isotype-1 codons 167/198/200 (§4.3).
- **Nicotinic cholinergic pathway (parasite).** Pyrantel and levamisole are L-subtype nAChR agonists causing depolarizing neuromuscular blockade → spastic paralysis → expulsion by peristalsis. Piperazine is a GABA-A receptor agonist → hyperpolarization → **flaccid** paralysis. (Mechanistic pharmacology; see §12 for the clinically important corollary that piperazine's flaccid paralysis is theoretically preferable in partial obstruction while spastic agents are avoided.)
- **Glutamate-gated chloride channel pathway (parasite).** Ivermectin targets GluCl channels — the basis of its activity against *Trichuris*/*Strongyloides* and its relative weakness as *Ascaris* monotherapy relative to benzimidazoles.
- **SLO-1 potassium channel pathway (parasite).** Emodepside acts on the SLO-1 calcium-activated potassium channel — the mechanistic rationale for its activity against benzimidazole-recalcitrant species (§12).

### 6.2 Cellular processes and cell types

| Process | Cell types (Cell Ontology, IDs verified via OLS4) |
|---|---|
| Antibody-dependent larval cytotoxicity (gut barrier) | **eosinophil (CL:0000771)** |
| Mucus hypersecretion / barrier | **goblet cell (CL:0000160)**, **intestinal epithelial cell (CL:0002563)** |
| Immediate hypersensitivity, caecal mastocytosis | **mast cell (CL:0000097)** |
| Type-2 polarization | **T-helper 2 cell (CL:0000546)**, **group 2 innate lymphoid cell (CL:0001069)** |
| Type-2 initiation (inferred, not demonstrated for *Ascaris*) | **intestinal tuft cell (CL:0019046)** |
| Pulmonary larval-transit inflammation | **alveolar macrophage (CL:0000583)**, eosinophil |

Processes: granuloma formation (hepatic milk spots), goblet-cell hyperplasia, mastocytosis, alveolar epithelial injury and repair, hepatic tissue repair/fibrosis (CBA/Ca "more rapid tissue repair"), mechanical ischaemia and necrosis in obstruction/volvulus.

### 6.3 Protein dysfunction

No host protein misfolding/aggregation/LOF mechanism. The relevant protein-level events are: (i) parasite β-tubulin structural alteration at F167/E198/F200 reducing benzimidazole binding affinity, modelled by docking ([PMC9374697](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9374697/)); (ii) ABA-1/Asc l 1 as a dimeric fatty-acid-binding polyprotein, processed from a repeating precursor into ~14–15 kDa monomers — a *gain* of immunomodulatory and nutrient-scavenging function for the parasite, not a host dysfunction.

### 6.4 Metabolic changes

Parasite side: *Ascaris* adults are facultative anaerobes relying on fermentative carbohydrate metabolism; benzimidazole-induced microtubule disruption blocks glucose uptake. Host side: see §6.5. HMDB/MetaboLights/Metabolomics Workbench yielded **no ascariasis-specific metabolomic signature** in this session.

### 6.5 Host metabolic/nutritional derangement (the best-characterized host "biochemical abnormality")

- **Lactose maldigestion**, demonstrated by oral-load testing, persisting ≥3 weeks post-deworming — implying brush-border lactase deficiency from mucosal injury rather than transient luminal competition (Panama studies, Cambridge/*Parasitology*).
- **Impaired vitamin A absorption**, proposed to arise from small-intestinal and occasionally pancreatic/biliary duct obstruction (Galgamuwa et al., BMC Pediatrics 2018;18:13). Bidirectionality is the notable feature: vitamin A supplementation reduces *A. lumbricoides* reinfection, "but the effect was less evident in stunted children" — suggesting retinoid-dependent mucosal immunity is itself a determinant of susceptibility, a feed-forward loop between malnutrition and infection. **[I, but supported by one RCT]**
- Protein-energy malnutrition and growth faltering: associated in observational data; "in certain communities *Ascaris* infection is associated with poor growth in malnourished children and that deworming improves growth," with the same review conceding "more experimental research is needed."

### 6.6 Immune system involvement — summary and the central paradox

Ascariasis is neither autoimmune nor an immunodeficiency; it is a chronic type-2-skewing infection. The mechanistically important and clinically underappreciated paradox is that **the type-2 response is protective in the gut (step 4a/9) and pathogenic in the lung (step 6)**, and the sensitization it establishes carries a durable cost in airway hyperreactivity (step 12) that is detectable by anti-*Ascaris* IgE even in the absence of current infection. Immunity to *Ascaris* is "dominated by a Th2 response" as evidenced by "*Ascaris*-induced immunoglobulin E (IgE) production, localized eosinophilia, and increased *ex vivo* T-helper-2 (Th2) cytokine production" ([PMC3605247](https://pmc.ncbi.nlm.nih.gov/articles/PMC3605247)). Partial acquired immunity accumulates with age/exposure (consistent with the pig pre-hepatic barrier and the childhood prevalence peak) but is never sterilizing.

### 6.7 Tissue damage mechanisms

Mechanical laceration (larval traversal of gut wall, liver, alveolar septa); eosinophilic granulomatous inflammation; IgE/mast-cell-mediated hypersensitivity; pressure necrosis and ischaemia from worm bolus; volvulus-induced strangulation; obstructive cholestasis and pancreatic autodigestion; chronic hepatolithiasis from dead-worm nidus. No role for oxidative stress, ischaemia-reperfusion, or fibrosis as *primary* mechanisms beyond the local hepatic repair response.

### 6.8 Molecular profiling, advanced technologies

- **Transcriptomics:** parasite-side RNA-seq accompanied the *A. suum* genome (Jex 2011, adults and larvae from pig tissues). No human host transcriptomic signature of ascariasis was retrievable from GEO/ArrayExpress in this session.
- **Proteomics / metabolomics / lipidomics:** no ascariasis-specific human datasets retrieved (PRIDE, MetaboLights, LIPID MAPS). Given ABA-1's fatty-acid-binding function, host lipidomics is a conspicuous unexplored avenue — stated as a gap, not a finding.
- **Single-cell / spatial transcriptomics:** none retrieved for *Ascaris* infection.
- **Functional genomics screens:** no *Ascaris* CRISPR/RNAi screens retrieved; *C. elegans* competitive-fitness assays with parasite β-tubulin alleles serve as the functional surrogate (§4.3).
- **Genomic structural features (parasite):** 273 Mb, 4.4% repeat content, ~18,500 protein-coding genes, greatest synteny with *B. malayi* (Jex 2011); ≥7 β-tubulin genes ([PMC9143322](https://pmc.ncbi.nlm.nih.gov/articles/PMC9143322)).

---

## 7. Anatomical Structures Affected

All UBERON IDs below were verified individually against the EBI OLS4 search API in this session.

### 7.1 Organ level

**Primary (definitive-stage habitat):**
- **small intestine — UBERON:0002108**; specifically **jejunum — UBERON:0002115** and **ileum — UBERON:0002116** (terminal ileum is the site of obstructive bolus formation)
- **intestinal mucosa — UBERON:0001242** (larval penetration; chronic maldigestion)
- **caecum — UBERON:0001153** (principal larval entry site in the pig model; "the caecum, identified eosinophilia, mastocytosis and goblet cell hyperplasia")

**Primary (migratory-phase transit organs):**
- **liver — UBERON:0002107** (milk-spot granulomas)
- **lung — UBERON:0002048**, **alveolus of lung — UBERON:0002299** (Löffler syndrome)
- **hepatic portal vein — UBERON:0001639** (transit route)

**Secondary / ectopic-migration organs:**
- **common bile duct — UBERON:0001174**, **bile duct — UBERON:0002394** (cholangitis, hepatolithiasis)
- **gallbladder — UBERON:0002110** (cholecystitis)
- **pancreatic duct — UBERON:0007329** (acute pancreatitis)
- **duodenum — UBERON:0002114** (ampullary approach; ERCP visualization site)
- **vermiform appendix — UBERON:0001154** (appendiceal ascariasis)
- **peritoneum — UBERON:0002358** (peritonitis after perforation)

**Body systems:** digestive (primary), respiratory (migratory phase), hepatobiliary and exocrine pancreatic (ectopic), immune/haematopoietic (eosinophilia, IgE), and secondarily growth/nutritional. Cardiovascular involvement is limited to the portal/pulmonary vascular transit route, not disease of the vessels themselves. **Nervous system: not involved** — do not populate.

### 7.2 Tissue and cell level

Tissues: simple columnar intestinal epithelium with brush border (injured; lactase deficiency); intestinal lamina propria (eosinophil/mast-cell infiltrate); hepatic parenchyma and portal tracts (granulomas); alveolar epithelium and interstitium (eosinophilic alveolitis); biliary ductal epithelium; smooth muscle of the intestinal wall (functionally compromised in obstruction/volvulus).

Cell populations: see the CL table in §6.2 — eosinophil (CL:0000771), goblet cell (CL:0000160), mast cell (CL:0000097), T-helper 2 cell (CL:0000546), group 2 innate lymphoid cell (CL:0001069), intestinal epithelial cell (CL:0002563), alveolar macrophage (CL:0000583), intestinal tuft cell (CL:0019046, inferred).

### 7.3 Subcellular level

For the **host**, no specific organelle pathology is established — this field should be marked N/A rather than populated speculatively. The only well-supported subcellular compartment in this disease is the **parasite** cytoskeleton: **microtubule (GO:0005874)**, the benzimidazole target. Brush-border membrane (host) is implicated functionally via lactase deficiency, though not demonstrated ultrastructurally in the sources retrieved.

### 7.4 Localization and lateralization

Luminal/intraluminal localization is the defining spatial feature: adults are **not tissue-invasive** at the definitive stage (unlike *Trichuris*, whose larvae "moult within intestinal epithelial cells," PMID 32467581). Larval localization is transient and sequential: gut wall → portal vein → liver → right heart → pulmonary capillary bed → alveolus → bronchial tree → pharynx → small intestine.

**Lateralization: bilateral** for pulmonary involvement (migratory opacities are bilateral and fleeting, by definition "migratory" — an important imaging discriminator from focal pneumonia). Hepatic milk spots are **multifocal and bilobar**, though the mouse data note differential lobe involvement ("hepatic lobes" differing in inflammatory kinetics). Intestinal and biliary involvement is **midline/non-lateralized**.

---

## 8. Temporal Development

### 8.1 Onset

- **Age of onset:** childhood-predominant, driven by exposure and incomplete acquired immunity — not by developmental biology. First infection typically in the toddler/preschool years in endemic areas; peak prevalence and intensity in school-age children. **Not congenital; no neonatal form; no vertical transmission.** Adult-onset occurs on first exposure (travellers, migrants, occupational pig contact).
- **Onset pattern:** biphasic. The migratory phase is **acute**, beginning ~4–5 days post-ingestion and clinically manifest days ~7–14, resolving "within 1 month" (Merck). The intestinal phase is **insidious/chronic**, becoming patent at **2–3 months** post-ingestion (CDC DPDx) and persisting as long as adult worms live.

### 8.2 Progression and staging

There is **no formal staging system** for ascariasis (no AJCC/WHO classification applies). The functionally meaningful stratification is **WHO infection-intensity classes based on eggs per gram of faeces** (light / moderate / heavy), because morbidity is burden-dependent. WHO's programmatic impact indicators are "the prevalence of any STH and the prevalence of moderate and heavy intensity infection" (WHO fact sheet) — i.e. intensity, not mere positivity, is the operative severity axis. The global burden of *high-intensity* infection is regionally skewed: "Latin America and the Caribbean had a higher prevalence of high-intensity infection (8.4%, 3.9–14.1%)" (PMID 36401308).

A practical stage scheme for KB use, derived from the literature retrieved:
1. **Exposure/prepatent** (0–2 months): larval migration; Löffler syndrome possible; stool-negative (diagnostically important — ova absent during the symptomatic pulmonary phase).
2. **Patent light infection**: asymptomatic; eggs detectable.
3. **Patent moderate–heavy infection**: abdominal pain, diarrhoea, growth faltering, lactose maldigestion.
4. **Complicated**: obstruction, volvulus, perforation, hepatobiliary/pancreatic ascariasis, appendicitis.
5. **Post-complication chronic sequelae**: hepatolithiasis, recurrent cholangitis, post-surgical adhesions.

### 8.3 Progression rate, course, duration

- **Self-limiting at the individual-worm level:** adults live **1–2 years** and cannot replicate in the host (CDC DPDx; WHO). **An untreated infection in a non-re-exposed host resolves spontaneously within ~2 years.** This single fact distinguishes ascariasis from most chronic diseases in a KB and should be stated explicitly.
- **Chronic only through continual reinfection:** in endemic settings the clinical picture is one of continuous reacquisition, producing an apparently lifelong condition that is in fact a series of overlapping 1–2-year infections.
- **Course pattern:** **episodic/relapsing by reinfection** at the individual level; **fluctuating** worm burden; the complications are **acute-on-chronic** events.
- **Rate:** rapid for complications (obstruction develops over hours to days); slow for nutritional sequelae (months to years).

### 8.4 Remission patterns

- **Treatment-induced remission:** near-complete and rapid; single-dose benzimidazole cure rates ~88–95% (§12).
- **Spontaneous remission:** occurs by worm senescence within 1–2 years absent reinfection.
- **Relapse (reinfection) is the norm in endemic settings** and is the central problem of control. The predisposition literature shows reinfection is non-random: "individuals demonstrate consistency in the pattern of re-infection with ascariasis" — though whether this reflects individual or household determinants is contested (§2.2). Reinfection rates are such that WHO structures programmes around **periodic retreatment**, not cure.
- Partial conservative "remission" of complications: in biliary ascariasis, conservative management succeeded in **83.3%** of a 42-case series ([PMC2702965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2702965/)).

### 8.5 Critical periods

- **Soil embryonation window (~3 weeks):** the intervention window for sanitation — faeces safely contained during this period are non-infectious. This is the conceptual basis of latrine-based prevention.
- **Prepatent period (2–3 months):** a diagnostic blind spot. Stool microscopy is **negative** during the symptomatic larval phase, so Löffler syndrome cannot be confirmed by ova detection; serology/IgE or empiric treatment with later stool confirmation is required.
- **Preschool/school-age years:** the window of maximal intensity and maximal nutritional vulnerability — hence WHO's targeting of children 1–15 years.
- **Pregnancy (2nd/3rd trimester) and lactation:** a WHO-designated at-risk treatment window (138.8 million pregnant and lactating women in endemic areas).
- **Post-sphincterotomy/post-cholecystectomy state:** a permanent window of vulnerability to hepatobiliary ascariasis in endemic residents.

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**Prevalence.** The authoritative modern estimate is the systematic review and meta-analysis by Chen et al., *Infect Dis Poverty* 2022;11(1):113 (**PMID 36401308**, PMC9673379, DOI 10.1186/s40249-022-01038-z), pooling **758 prevalence estimates from 616 studies in 81 countries, 4,923,876 participants** (2010–2021):

> "The global prevalence estimated was 11.01% (95% confidence interval: 10.27–11.78%)"
> "with regional prevalences ranging from 28.77% (7.07–57.66%) in Melanesia (Oceania) to 1.39% (1.07–1.74%) in Eastern Asia"
> "We estimated that ~ 732 (682–782) million people harboured *Ascaris* worldwide in 2021."

Converted to the template's requested unit: **~11,010 cases per 100,000 population** globally, ranging **~28,770/100,000 (Melanesia)** to **~1,390/100,000 (Eastern Asia)**.

Older/other figures for context: WHO's fact sheet gives "an estimated 1.5 billion infected people or 24% of the world's population" **for all STH combined**, not *Ascaris* alone (a frequent citation error — WHO's 1.5 billion is the STH aggregate; the *Ascaris*-specific figure is ~732 million). CDC has put *Ascaris* alone at 772–892 million.

**Incidence.** True incidence (new infections per 100,000 per year) is **not reported** in any source retrieved, and is arguably not a well-defined quantity for this disease: infection is continuous and repeated, worms do not replicate, and surveys measure prevalence/intensity. KB incidence fields should be marked "not meaningfully estimated; prevalence-based surveillance only."

**Burden (GBD).** A GBD 2021-based analysis reports that in 2021 there were "an estimated 642.72 million cases and 1.38 million DALYs caused by STH infections, among which, 293.80 million cases and 647.53 thousand DALYs caused by ascariasis" ([MDPI *Pathogens* 2025;14:1114](https://www.mdpi.com/2076-0817/14/11/1114)). Note the sizeable discrepancy with the meta-analytic 732 million — GBD's modelled 293.8 million cases and the survey-based 732 million are not reconcilable and should both be recorded with their provenance. GBD 2010 attributed **1.3148 million DALYs** to ascariasis out of 5.184 million for intestinal nematodes ([LSHTM analysis](https://researchonline.lshtm.ac.uk/1229391)); a 1990 figure quoted as "4.2173 billion DALYs" in one secondary source is clearly an order-of-magnitude transcription error and should not be propagated. WHO reports that "between 2010 and 2019, DALYs lost each year from STH fell by more than 50%" (WHO fact sheet) — the single most encouraging trend statistic in this disease.

### 9.2 For genetic etiology — not applicable, with the correct substitutions

| Template field | Status for ascariasis |
|---|---|
| Inheritance pattern | **N/A — infectious.** The disease is not inherited. *Susceptibility to heavy burden* is **multifactorial/polygenic**, h² ≈ **0.30–0.50** (PMID 10403321) |
| Penetrance | N/A. (The analogous concept is exposure-dependent: infection is near-universal under sufficient exposure) |
| Expressivity | N/A. (Analogue: highly **variable** clinical expression at equal exposure, per QTL evidence) |
| Genetic anticipation | **N/A** — no repeat-expansion mechanism |
| Germline mosaicism | **N/A** |
| Founder effects | **N/A** for host. (Parasite population-genetic structure exists but is a different concept) |
| Consanguinity | **N/A** as a risk mechanism |
| Carrier frequency | **N/A** — no carrier state; gnomAD/GeneReviews/GTR contribute nothing |

### 9.3 Population demographics

- **Geographic distribution.** Highest prevalence "reported from sub-Saharan Africa, China, South America, and Asia" (WHO fact sheet). Meta-analytic regional ranking places **Melanesia (Oceania) highest at 28.77%** and **Eastern Asia lowest at 1.39%**; **Latin America and the Caribbean** carry the heaviest high-intensity burden (8.4%) (PMID 36401308).
- **Ethnic/demographic groups.** No intrinsic ethnic predisposition is established; the apparent ethnic patterning is socioeconomic and environmental. Prevalence is "higher in children, in rural communities, and in countries or regions with lower income and human development indices" (PMID 36401308). The one population with documented host-genetic susceptibility structure is the **Jirel of eastern Nepal**, but this reflects where pedigree research was conducted, not unusual susceptibility.
- **Geographic distribution of specific variants.** Not applicable for host variants. For the *parasite*, β-tubulin F200Y has been reported from seven populations ([PMC6797262](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6797262/)) and screened in South African isolates ([PMC12266506](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12266506/)); comprehensive geographic resistance-allele mapping does not yet exist.
- **Sex ratio.** **No consistent sex differential in infection** is established in the sources retrieved; I did not find a reliable M:F ratio and recommend leaving this field empty rather than guessing. WHO's at-risk framing singles out females for *treatment* reasons tied to anaemia and pregnancy (108 million adolescent girls; 138.8 million pregnant/lactating women), not because of higher *Ascaris* susceptibility. The DeWorm3 coverage analysis found treatment-access inequity rather than infection-risk differences: "belonging to a less wealthy or minority language-speaking household was associated with non-treatment among both adults and children" ([PMC11460046](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11460046/)).
- **Age distribution.** Prevalence and intensity peak in **school-age children (5–14 y)**, with substantial preschool burden; adults maintain lower-intensity infection. Critically, the **complication age distribution is younger than the infection age distribution** — obstruction patients had mean age "at or below 5 years in most studies" (de Silva, via secondary sources) — because the obstructive mechanism is geometric (worm mass vs lumen calibre).

---

## 10. Diagnostics

### 10.1 Clinical/laboratory tests

**Stool microscopy (reference standard in practice).** Detection of characteristic thick-shelled, mammillated fertilized eggs. **Kato-Katz** is the WHO-standard quantitative method, giving eggs per gram for intensity classification. Its performance is modest and intensity-dependent:

| Setting | Kato-Katz sensitivity for *Ascaris* | qPCR sensitivity | Source |
|---|---|---|---|
| Bangladesh (low-intensity) | **49%**, specificity **68%** | **79%** | [PMC7202662](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7202662/) |
| Kenya (vs qPCR reference) | 63.8% (KK), 53.5% (mini-FLOTAC) | reference | [edoc.unibas.ch](https://edoc.unibas.ch/91175/1/20221208104320_6391b1b8e4e09.pdf) |
| Kenya (multi-parallel qPCR) | **70%** | **98%** | [PMC4729172](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4729172/) |
| Kenya (deworming-impact) | **30.3%** | **89.9%** | [PMC4729172-related](https://pmc.ncbi.nlm.nih.gov/articles/5703569) |
| Meta-analytic (double-slide KK) | **64.6%** | — | cited in PMC7202662 |

A crucial and underappreciated finding: Kato-Katz produces **false positives** for *Ascaris*. In the Bangladesh study, "26% of samples classified as *A. lumbricoides* positive by Kato-Katz were negative by qPCR," and sequencing confirmed that "*A. lumbricoides* was absent in samples classified as positive by Kato-Katz and negative by qPCR" — i.e. morphological misidentification, not qPCR failure. Counterbalancing considerations: repeated Kato-Katz sampling raises sensitivity but is "often logistically prohibitive"; qPCR has "lower test result reproducibility compared to Kato-Katz" in one study; and quantitatively "qPCR provides approximately 3.6 times more precision in estimating *A. lumbricoides* egg intensity than KK" ([PMC5445470](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5445470/)). qPCR has now been used as the primary outcome measure in both the DeWorm3 trial and emodepside trials ([PMC11835329](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11835329/)).

**Other laboratory tests.** Peripheral eosinophil count (elevated, chiefly during migration); total and *Ascaris*-specific IgE (markedly elevated; "markedly elevated serum *Ascaris*-specific IgE level" in the *A. suum* Löffler case, [PMC5043414](https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414)); liver function tests and amylase/lipase in hepatobiliary/pancreatic disease; CBC. **Diagnostic pitfall worth flagging in the KB: stool microscopy is negative during the symptomatic pulmonary phase** (prepatent period 2–3 months), so a negative stool does not exclude ascariasis in a patient with eosinophilia and migratory infiltrates. Larvae may occasionally be found in sputum or gastric aspirate during this phase.

**Biomarkers.** No FDA-qualified biomarker exists for ascariasis. *Ascaris*-specific IgE (anti-ABA-1/Asc l 1) functions as an exposure/sensitization marker rather than a diagnostic for current infection — and as noted in §3.5 it is the marker that tracks with airway phenotype. No circulating antigen test in routine use.

**Imaging.** Ultrasound is central for the hepatobiliary form: it is "the modality of choice for diagnosis of hepatobiliary ascariasis," with the characteristic **"spaghetti" sign** — "straight or curved non-shadowing echoic cord-like structures." Pancreatic involvement shows a dilated main pancreatic duct with **"triple line sign," "strip sign," or "inner tube sign"** and occasional pancreatic oedema ([Insights Imaging, DOI 10.1007/s13244-015-0428-7](https://link.springer.com/article/10.1007/s13244-015-0428-7); PMID 11293175). Ultrasound is also valuable longitudinally — one series found it "effective in confirming the diagnosis and monitoring management" (PMID 17568166). Plain radiography is unhelpful for biliary worms: "conventional methods of radiographic examination are often unsatisfactory for identifying worms in the biliary tract" (PMID 17568166), though abdominal films in obstruction may show the "whirlpool"/worm-mass appearance and air-fluid levels. **MRCP** is non-invasive and useful; **ERCP** is both diagnostic and therapeutic, able to identify "*Ascaris* in the duodenum" as well as ductal worms. Chest radiography in Löffler syndrome shows "fleeting migratory pulmonary opacities" (Merck). Barium studies may outline worms as linear filling defects. RadLex terms were not retrievable in this session.

**Functional tests / electrophysiology.** Not applicable. Spirometry may be abnormal during the pulmonary phase but has no diagnostic role. No EEG/EMG/ECG relevance — these fields should be marked N/A.

**Biopsy/pathology.** Rarely required. When tissue is obtained: hepatic "milk spot" lesions show eosinophilic granulomatous inflammation; lung shows eosinophilic alveolitis/interstitial infiltrate; appendix specimens may contain adult worms ([PMC2850184](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2850184/)); resected bowel in obstruction shows the worm bolus with ischaemic/necrotic change. Definitive diagnosis is frequently made by **gross identification of an expelled or surgically retrieved adult worm** — 20–35 cm, cream-coloured, with three anterior lips.

### 10.2 Genetic testing — not applicable to the host

**No human genetic testing is indicated or available for ascariasis.** WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mtDNA testing, and repeat-expansion testing all have **no role**; GTR lists no test for this condition and ClinGen has no gene-disease validity curation. These KB fields should be explicitly N/A.

**Parasite genotyping, by contrast, is a live research and surveillance activity:** β-tubulin isotype-1 genotyping (codons 167/198/200, with the caveat that ≥7 β-tubulin genes exist and canonical-codon-only screening may miss resistance); mitochondrial marker typing to distinguish/relate *A. lumbricoides* and *A. suum* lineages and to detect hybridization ([PMID 41777021](https://pubmed.ncbi.nlm.nih.gov/41777021/), [PMC7647404](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7647404/)); and multi-parallel/multiplex qPCR for species-specific diagnosis.

### 10.3 Omics-based diagnostics

- **DNA-based:** qPCR on stool is now the de facto research reference standard and a trial endpoint (above). This is the one omics modality with real diagnostic traction.
- **RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy:** no validated diagnostic application for ascariasis was retrieved. Mark as not applicable/not developed.

### 10.4 Clinical criteria and differential diagnosis

There are **no formal society diagnostic criteria** (no DSM/NCCN analogue). Diagnosis is operational: compatible clinical picture plus eggs or parasite DNA in faeces, or direct worm visualization/retrieval. Else et al. summarize: "diagnosis is usually based on clinical presentation and detection of eggs or parasite DNA in faeces" (PMID 32467581). ICD-10 B77 subcodes provide the administrative classification (§1).

**Differential diagnosis by phase:**
- *Pulmonary phase:* acute and chronic eosinophilic pneumonia, other larval migration syndromes (hookworm, *Strongyloides*, *Toxocara*/visceral larva migrans, schistosomiasis Katayama), asthma exacerbation, drug reaction with eosinophilia, EGPA/hypereosinophilic syndrome, tropical pulmonary eosinophilia (filarial). Merck notes "an identifiable etiologic agent may not be found in up to one-third of patients" with pulmonary eosinophilia, and that diagnosis "requires excluding other eosinophilic lung diseases." *Discriminators for ascariasis:* fleeting/migratory rather than fixed opacities; resolution within a month; epidemiological exposure; later stool positivity at 2–3 months.
- *Intestinal phase:* other STH, giardiasis, irritable bowel syndrome, functional abdominal pain, lactose intolerance (note *Ascaris* can *cause* secondary lactose maldigestion — a diagnostic trap), coeliac disease, tropical enteropathy, malnutrition of other cause.
- *Obstruction:* intussusception, adhesive obstruction, appendicitis, intestinal tuberculosis, bezoar, typhoid perforation, malrotation/volvulus of other cause.
- *Hepatobiliary:* choledocholithiasis (the principal mimic — distinguished on ultrasound by the non-shadowing, mobile, cord-like worm vs the shadowing stone), cholangiocarcinoma, *Clonorchis*/*Opisthorchis* and *Fasciola* infection, sclerosing cholangitis, gallstone pancreatitis.

### 10.5 Screening

**Population screening of asymptomatic individuals is explicitly NOT the recommended strategy.** WHO recommends "periodic treatment without prior individual diagnosis for all at-risk people in endemic areas" (WHO fact sheet) — i.e. presumptive mass treatment replaces screening, on cost-effectiveness grounds given the drugs' safety and the low sensitivity of single-sample microscopy. Where diagnostics are deployed, it is for **programmatic mapping and impact evaluation**, not individual case-finding: WHO's impact indicators are population prevalence of any STH and of moderate/heavy-intensity infection, assessed after "5 to 6 years of PC implementation" at "effective treatment coverage of ≥75%."

**Newborn screening, carrier screening, cascade screening, PGD/prenatal testing: all N/A** (no heritable Mendelian basis). Targeted individual screening is appropriate in specific clinical contexts: unexplained eosinophilia, migrants/refugees and returning travellers from endemic areas, pre-transplant or pre-immunosuppression workup, and pre-corticosteroid evaluation (chiefly because of co-endemic *Strongyloides* hyperinfection risk rather than *Ascaris* itself).

---

## 11. Outcome/Prognosis

### 11.1 Survival and mortality

**Prognosis for uncomplicated ascariasis is excellent**: self-limiting within 1–2 years even untreated (absent reinfection), and ~90% curable with a single oral dose. 5-year and 10-year survival framing is not applicable; this is not a progressive fatal disease.

**Disease-specific mortality.** "Current estimates for deaths attributable to ascariasis were 3,205 worldwide in 2017 while no deaths were considered attributable to trichuriasis" ([STH review, core.ac.uk/download/326711674.pdf](https://core.ac.uk/download/326711674.pdf)). Earlier modelled estimates: ~2,700 deaths in 2010, down from ~3,400 in 1990 ([Wikipedia, citing GBD](https://www.wikipedia.org/wiki/Ascariasis)). **A figure of "60,000 deaths per year" circulates widely in case reports and on wikidoc — it is not supported by GBD-based sources and appears to be a decades-old estimate propagated uncritically. KB entries should use ~3,200/year (2017) and explicitly flag the 60,000 figure as unsupported.**

Setting the mortality against prevalence: **~3,205 deaths among ~732 million infected is an infection fatality ratio on the order of 4 per million per year** — vanishingly small, which is precisely why this is a disease of disability rather than death.

**Case fatality in the complicated subset is a different matter.** From the de Silva pooled analysis (accessed via secondary sources — [Scilit](https://scilit.com/publications/81f4875e1d00e3908be2c7bc6a290764), [wikidoc](https://wikidoc.org/index.php/Ascariasis_natural_history)): among hospitalized obstruction patients across 12 studies with ≥30 patients, "case fatality rates ranged from 0 to 8.6% (weighted mean 5.7%)"; a country-level table gives 2.6–9.7% in studies of >100 patients, and ~4.6% of hospitalized complicated cases died overall. Reviews note that "despite the apparent rarity of acute ascariasis, such complications might have a high fatality rate." I was unable to retrieve the de Silva primary article directly; these figures should carry a secondary-source flag.

**Life expectancy** with or without treatment is essentially unaffected at the population level for uncomplicated infection.

### 11.2 Morbidity and function

The burden is overwhelmingly **non-fatal and disability-weighted**: **647.53 thousand DALYs** attributed to ascariasis in GBD 2021 ([MDPI *Pathogens* 2025;14:1114](https://www.mdpi.com/2076-0817/14/11/1114)), against 1.3148 million DALYs in GBD 2010 — and WHO reports STH DALYs fell "by more than 50%" between 2010 and 2019. Morbidity components: abdominal pain, diarrhoea, malnutrition, impaired growth, malaise (WHO), plus the surgical complications and their sequelae.

**Disability outcomes.** No ICF-coded disability data for ascariasis were retrievable. Long-term functional impairment arises mainly from (i) surgical sequelae (short bowel after extensive resection, adhesive obstruction), (ii) recurrent cholangitis/hepatolithiasis, and (iii) the contested growth/cognition pathway. On (iii), the honest position is that the **2019 Cochrane review (Taylor-Robinson et al., CD000371.pub7; 50 trials, 84,336 participants, plus one trial of ~1 million children) found that "regularly deworming children probably has no effect on height, haemoglobin, cognition, and mortality," and "quite substantial evidence of no benefit in terms of haemoglobin, cognition, school performance, and mortality for regular programmes"** ([PMC6737502](https://pmc.ncbi.nlm.nih.gov/articles/PMC6737502); [Cochrane plain-language summary](https://www.cochrane.org/evidence/CD000371_deworming-school-children-low-and-middle-income-countries)). The exception noted is "a large effect detected from one study area in Kenya, reported in two trials carried out over 30 years ago." This null result constrains how much long-term disability can legitimately be attributed to light/moderate ascariasis at the population level — while leaving open that heavy individual infections do cause measurable harm.

**Quality-of-life measures.** No EQ-5D/SF-36/PROMIS/disease-specific instrument data for ascariasis were retrievable in this session. Genuine gap.

### 11.3 Complications

Intestinal obstruction (the dominant one, 38–87.5% of complications among hospitalized patients, weighted mean 72%); volvulus (31% in one 16-child series); intussusception; perforation and peritonitis; appendicitis; biliary colic; acute cholangitis; cholecystitis; hepatic abscess; acute pancreatitis; hepatolithiasis from retained dead worms; Löffler syndrome/respiratory compromise; malnutrition, growth faltering, vitamin A deficiency, lactose maldigestion; recurrent worm invasion after sphincterotomy/cholecystectomy; anaesthetic/surgical complications; and (debated) asthma/atopy.

### 11.4 Recovery potential

Excellent. With treatment, parasitological cure in ~88–95% after a single dose, and clinical resolution of uncomplicated disease within days to weeks. Mucosal recovery is slower than parasitological cure — recall that "lactose digestion was still not fully complete for at least 3 weeks following anthelmintic treatment," which argues for nutritional follow-up rather than assuming instant functional recovery. Hepatobiliary disease resolves conservatively in **83.3%** of cases ([PMC2702965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2702965/)). Obstruction resolves without surgery in a majority of paediatric cases, though "many patients still need surgical intervention" ([Pediatr Surg Int](https://link.springer.com/doi/10.1007/s00383-009-2486-8)). Without treatment but without reinfection, spontaneous recovery within 1–2 years. **With continued exposure and no control programme, reinfection is near-certain — this, not treatment failure, is the practical limit on recovery.**

### 11.5 Prognostic factors

- **Worm burden/infection intensity** — the single dominant prognostic variable; all serious morbidity is burden-dependent.
- **Age ≤5 years** — strongest predictor of obstruction and of obstruction-related death (mean age of obstruction patients ≤5 y in most series).
- **Baseline nutritional status** — stunted children showed less benefit from vitamin A co-supplementation; malnutrition and infection are mutually reinforcing.
- **Prior biliary instrumentation** (sphincterotomy, cholecystectomy) or prolonged fasting — predicts hepatobiliary invasion and recurrence.
- **Delay to presentation/surgery in obstruction** — mechanistically determines ischaemia, perforation, and mortality (inferred from the surgical series; not formally quantified in the sources retrieved).
- **Co-infection** with other STH and concurrent anaemia.
- **Access to care and ongoing transmission intensity** — determine reinfection and cumulative morbidity.
- **Possible parasite genotype** (β-tubulin resistance alleles) as a future predictor of treatment failure — not yet validated.

**Prognostic biomarkers:** none validated. Egg counts per gram (Kato-Katz) or qPCR Cq values serve as intensity surrogates and are the closest thing to a prognostic measure; qPCR offers "approximately 3.6 times more precision" in intensity estimation.

---

## 12. Treatment

### 12.1 Pharmacotherapy

**First-line: benzimidazoles.** WHO-recommended medicines are "albendazole (400 mg) and mebendazole (500 mg)" as single doses, and both "are donated to national health ministries through WHO in all endemic countries for school-age children" (WHO fact sheet). Mechanism: β-tubulin binding → inhibition of microtubule polymerization (GO:0046785) → disruption of the parasite microtubule cytoskeleton (GO:0005874) → impaired glucose uptake and vesicular transport → worm death.

**Efficacy against *Ascaris* is the best of any STH** — this is the key comparative fact. Else et al. state "drug effectiveness is very high for *A. lumbricoides* but cure rates for *T. trichiura* are low" (PMID 32467581). Quantitatively:

| Regimen | Cure rate (*Ascaris*) | Source |
|---|---|---|
| Albendazole 400 mg single dose | **88% (95% CI 79–93%), n=557** | Keiser & Utzinger, *JAMA* 2008 (**PMID 18430913**) |
| Mebendazole 500 mg single dose | **95% (95% CI 91–97%), n=309** | PMID 18430913 |
| Albendazole single dose (illustrative control rate) | ~93% | Cochrane CD010599.pub2 ([PMC7156140](https://pmc.ncbi.nlm.nih.gov/articles/PMC7156140)) |
| Mebendazole single dose (illustrative) | ~97% | Cochrane CD010599.pub2 |

The Cochrane review of anthelmintics for ascariasis (CD010599.pub2) found "no difference in ascariasis cure was found in comparisons between single dose albendazole with single doses of either mebendazole or ivermectin" ([Cochrane](https://cochranelibrary.com/es/cdsr/doi/10.1002/14651858.CD010599.pub2); [plain-language summary](https://www.cochrane.org/evidence/CD010599_comparing-effect-medications-treating-ascaris-infection)). Moser et al.'s network meta-analysis of 55 RCTs for cure rate and 46 for egg-reduction rate (*BMJ* 2017, [PMC5611648](https://pmc.ncbi.nlm.nih.gov/articles/PMC5611648)) is the most rigorous comparative source; its headline figures concern hookworm (albendazole 79.5%) and *Trichuris* (mebendazole 42.1%), and I was unable to extract its *Ascaris*-specific point estimates from the retrievable material — flagged as a gap; the full text (PMC5611648) would resolve it.

**Suggested NCIT terms (all verified via OLS4 in this session):**

| Agent / intervention | NCIT | CHEBI |
|---|---|---|
| Albendazole | **NCIT:C47384** | **CHEBI:16664** |
| Mebendazole | **NCIT:C47595** | **CHEBI:6704** |
| Ivermectin | **NCIT:C61796** | **CHEBI:6078** |
| Pyrantel Pamoate | **NCIT:C75232** | pyrantel **CHEBI:8654** |
| Levamisole | **NCIT:C61609** | **CHEBI:6432** |
| Piperazine | **NCIT:C61892** | **CHEBI:28568** |
| Nitazoxanide | **NCIT:C47637** | CHEBI:94807 (label is the systematic name "acetic acid [2-[[(5-nitro-2-thiazolyl)amino]-oxomethyl]phenyl] ester" — verify synonyms before use) |
| Emodepside | *no NCIT term retrieved* | **CHEBI:78739** |
| Tribendimidine | *no NCIT term retrieved* | **not found in CHEBI** |
| ERCP | **NCIT:C16430** | — |
| Laparotomy | **NCIT:C15266** | — |

**Alternative/second-line agents.** Pyrantel pamoate and levamisole (L-type nicotinic acetylcholine receptor agonists → depolarizing block → spastic paralysis); piperazine (GABA-A agonist → hyperpolarization → **flaccid** paralysis); ivermectin (GluCl channels), equivalent to albendazole for *Ascaris* in the Cochrane comparison; nitazoxanide. **Clinically important mechanistic distinction:** in partial intestinal obstruction, agents causing *spastic* paralysis (pyrantel, levamisole) are theoretically undesirable, whereas piperazine's flaccid paralysis facilitates passage of a relaxed worm bolus — this is pharmacological reasoning well grounded in the mechanisms above, and the reason piperazine retains a niche despite being otherwise obsolete.

**Combination therapy.** Ivermectin–albendazole co-administration has been extensively trialled, principally to rescue *Trichuris* efficacy. A phase 3 trial across Côte d'Ivoire, Laos, and Pemba Island (722 albendazole vs 733 ivermectin–albendazole) found "treatment with ivermectin–albendazole resulted in higher efficacy against trichuriasis than albendazole alone in Laos and Pemba Island but not in Côte d'Ivoire" ([PMID 34856181](https://pubmed.ncbi.nlm.nih.gov/34856181/)), with benefits persisting at all follow-up time points in the two responding sites ([PMID 39805305](https://pubmed.ncbi.nlm.nih.gov/39805305/)). A fixed-dose co-formulation phase 2/3 trial in Ethiopia, Kenya, and Mozambique concluded that "an FDC of albendazole plus ivermectin has a similar safety profile but superior efficacy to albendazole alone against *T. trichiura* infection and hookworms" (NCT03527732; [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03527732)). **For *Ascaris* specifically, combination therapy offers little or no incremental benefit** — albendazole monotherapy already achieves ~88–95% cure — and *Ascaris* appears as a secondary outcome in these trials, with results I could not extract. This asymmetry matters programmatically: combinations are adopted for *Trichuris*, and *Ascaris* control is a free rider.

**Pharmacogenomics.** **No human pharmacogenomic associations are established for anthelmintics in ascariasis**; PharmGKB, CPIC, and the FDA PGx biomarker table contain nothing relevant. The pharmacogenetics that matters here is the **parasite's** (β-tubulin genotype), an inversion of the usual PGx framing worth noting in the KB.

**Resistance and reduced efficacy.** See §4.3. Summary: no confirmed benzimidazole resistance in *Ascaris*, but documented reduced efficacy (e.g. Rwanda) sometimes without canonical β-tubulin mutations; F200Y detected in *A. lumbricoides*; ≥7 β-tubulin genes complicate marker-based surveillance. Bethony et al. flagged this risk in 2006 (PMID 16679166), and it remains the principal long-term threat to the current control paradigm.

### 12.2 Advanced therapeutics

**Gene therapy, cell therapy, RNA-based therapy, targeted molecular therapy, immune checkpoint/monoclonal immunotherapy: all not applicable.** No such modality exists or is in development for ascariasis. These KB fields should be explicitly N/A.

**Vaccines (experimental; pre-clinical).** This is the one "advanced therapeutic" with genuine activity, all directed at *A. suum* antigens:

- **As16.** Yeast-expressed rAs16 with ISA720 or alum "elicited 99.6% protection against *A. suum* re-infection" in mice and was "highly recognized by immune sera from mice infected with *A. suum* eggs" ([PMC5529013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5529013/)). Earlier *E. coli*-expressed rAs16 given intranasally with cholera toxin B subunit (CTB) also protected, with "fewer larvae recovered from the lung" ([PMC187325](https://pmc.ncbi.nlm.nih.gov/articles/PMC187325)). One review reports rAs16 "induced protection in a pig animal model." The protective mechanism is described as Th2-skewed.
- **As37.** "An immunodominant antigen of *Ascaris suum*... recognized by protective immune sera from *A. suum* infected mice," which "elicited significant protective immunity in mice when formulated with AddaVax"; the authors propose it "could be developed as a pan-helminth vaccine, since it is conserved in other soil-transmitted helminths but not in humans" ([PMC7017989](https://pmc.ncbi.nlm.nih.gov/articles/PMC7017989)).
- **As14.** Negative: "the same immunization regime for rAs14 did not induce any protection in mice," and "without CTB as the adjuvant, neither As16 nor As14 were able to induce protective immunity in any model" — a clean demonstration that protection here is adjuvant-dependent, not antigen-intrinsic.
- **ASCVac-1**, a multi-peptide chimeric vaccine built from B-cell epitopes: "mice immunized with ASCVac-1/MPLA showed around 50% reduced larvae" ([UFMG repository](https://repositorio.ufmg.br/bitstream/1843/54592/2/ASCVac-1%2c%20a%20multi-peptide%20chimeric%20vaccine%2c%20protects%20mice%20against%20Ascaris%20suum%20infection.pdf); [Front Immunol 2021;12:788185](https://www.frontiersin.org/articles/10.3389/fimmu.2021.788185/full)).

**Status caveat:** a 2023 analysis states plainly that there is "no vaccine that has gone through human clinical trials or that has been approved for commercial use in pigs." Evidence class throughout: **model organism (mouse, some pig); no human data.**

### 12.3 Surgical and interventional

- **Conservative management first** in most complicated cases: nasogastric decompression, IV fluids, antispasmodics, and anthelmintic once obstruction is relieved (giving a paralysing agent into a complete obstruction risks converting it to a fixed bolus). Success rates: **83.3% (35/42)** in biliary ascariasis ([PMC2702965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2702965/)); majority of paediatric intestinal obstruction.
- **ERCP (NCIT:C16430)** with basket/balloon extraction for biliary and pancreatic ascariasis — both diagnostic and definitive; the intervention of choice when conservative management fails. Note the iatrogenic trade-off: sphincterotomy predisposes to future worm re-entry.
- **Laparotomy (NCIT:C15266)** with enterotomy and worm extraction, milking of the bolus distally, resection for gangrene/perforation, and derotation for volvulus. Indications: failure of conservative management, peritonitis, perforation, gangrene, volvulus.
- Appendicectomy for appendiceal ascariasis; cholecystectomy/choledocholithotomy for hepatolithiasis.
- **Management framework:** options span "conservative, endoscopic, and surgical approach" ([Insights Imaging](https://link.springer.com/article/10.1007/s13244-015-0428-7)), with escalation driven by failure to resolve and by signs of ischaemia.

### 12.4 Supportive and rehabilitative

Nutritional rehabilitation (protein-energy, vitamin A — with the caveat that vitamin A also reduces reinfection); management of secondary lactose intolerance, recognizing it persists ≥3 weeks post-cure; analgesia and antispasmodics; fluid/electrolyte resuscitation; antibiotics for cholangitis/peritonitis; corticosteroids for severe pulmonary compromise in Löffler syndrome (effective in the documented *A. suum* case, [PMC5043414](https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414)) — although the routine pulmonary phase "is self-limited, so specific therapy at the time of symptoms is generally not necessary." Post-surgical rehabilitation as per general paediatric surgery; no disease-specific PT/OT/speech therapy indication.

### 12.5 Experimental treatments in clinical trials

**Emodepside** is the significant new entrant — a SLO-1 calcium-activated potassium channel modulator repurposed from veterinary medicine:

- **Phase 2a (Tanzania):** first human trial in STH, 442 participants with whipworm, hookworm, or *Ascaris*; well tolerated; published in *NEJM*. Against *Trichuris*, "the lowest dose tested (5 mg) cured 83% of patients, and 15 mg achieved complete cure" ([EurekAlert](https://www.eurekalert.org/news-releases/989453); [Univ. of Basel](https://www.unibas.ch/en/News-Events/News/Uni-Research/New-treatment-for-human-parasitic-worm-infections.html)).
- **Phase 2b (*Lancet*):** 96.6% cure vs 81.2% for albendazole; 15 mg selected for phase 3 ([Swiss TPH](https://www.swisstph.ch/fr/news-detail/news/new-study-confirms-efficacy-of-emodepside-against-parasitic-worm-infections)).
- **Phase 3 — TREMO-Pemba, NCT06736691:** emodepside vs mebendazole, ~315 participants aged ≥12 with *T. trichiura* alone or with hookworm and/or *Ascaris*; listed as invitation-only ([registry record](https://ctv.veeva.com/study/efficacy-and-safety-of-emodepside-in-participants-with-soil-transmitted-helminth-infections)).
- Diagnostic-companion work used qPCR and Kato-Katz to evaluate emodepside efficacy, with Bayesian latent-class modelling giving qPCR higher sensitivity ([PMC11835329](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11835329/)).

**Again note the strategic asymmetry:** emodepside is being developed for *Trichuris*, where current drugs cure only ~17% in one cited study, not for *Ascaris*, which is already well served. **Oxantel pamoate** and drug combinations are the other advanced candidates ([Front Trop Dis 2023;4:1282725](https://www.frontiersin.org/journals/tropical-diseases/articles/10.3389/fitd.2023.1282725/pdf)). **Tribendimidine:** I found no current trial data in this session — a gap, not a negative. The monepantel receptor homologue identified in the *A. suum* genome (Jex 2011) remains an unexploited target lead.

### 12.6 Treatment outcomes and adverse events

Response rates as above (~88–95% single-dose cure). Benzimidazoles at single MDA doses are notably well tolerated; adverse events are mild, transient, and mostly gastrointestinal (abdominal pain, nausea, diarrhoea), with headache and dizziness reported; rare hepatotoxicity and cytopenias with prolonged high-dose courses (as used for echinococcosis, not ascariasis). Paradoxical worsening — drug-induced worm migration precipitating biliary or obstructive complications — is a recognized though uncommon concern. The emodepside trials reported the drug as "well tolerated"; the albendazole–ivermectin FDC had "a similar safety profile" to albendazole alone. I did not retrieve FAERS-level quantitative adverse-event data in this session; WHO's willingness to treat hundreds of millions of children annually without individual diagnosis is itself the strongest available safety statement.

### 12.7 Treatment strategy and algorithms

**Individual clinical algorithm (synthesized from the sources above):**
1. Uncomplicated, confirmed or presumed → single-dose albendazole 400 mg (or mebendazole 500 mg) → clinical and/or parasitological follow-up; retreat on reinfection.
2. Pulmonary/Löffler phase → supportive care (self-limited); corticosteroids only for significant respiratory compromise; **defer anthelmintic and re-check stool at 2–3 months**, since larvae are poorly drug-susceptible and stool is prepatent.
3. Partial/incomplete intestinal obstruction → NG decompression, IV fluids, NPO, antispasmodics; avoid spastic-paralysis agents; anthelmintic once passage restored → surgery for failure, peritonitis, perforation, gangrene, or volvulus.
4. Hepatobiliary/pancreatic → ultrasound (look for the "spaghetti" sign) → conservative management with anthelmintic and antibiotics (succeeds in ~83%) → ERCP extraction for failure or cholangitis → surgery for hepatolithiasis/abscess.
5. Endemic-area child with no diagnostics → presumptive treatment per WHO (no individual diagnosis needed).

**Population algorithm:** see §13.

**Personalized/genotype-guided treatment: not applicable to the host.** The nearest analogue is *parasite*-genotype-guided surveillance — monitoring β-tubulin resistance alleles to inform drug choice at a programme level. This is research-stage.

---

## 13. Prevention

### 13.1 Primary prevention

The causal chain in §6.0 identifies exactly two interruptible primary-prevention points: **step 1–2** (faecal containment before the ~3-week embryonation window) and **step 3** (blocking oral ingestion). Hence:

- **Sanitation (faecal containment):** access to sanitation associated with **OR 0.66** for any STH (PMID 24667810). WHO's 2030 target includes "ensur[ing] universal access to at least basic sanitation and hygiene in STH-endemic areas by 2030" (WHO fact sheet).
- **Safe water:** treated water **OR 0.46 (0.36–0.60)**; piped water and *A. lumbricoides* specifically **OR 0.40** (PMID 24667810).
- **Hygiene:** soap use/availability **OR 0.53**; handwashing before eating and after defecation.
- **Food safety:** washing/peeling/cooking raw produce; avoiding untreated night soil as fertiliser; wastewater and sludge treatment to meet helminth-egg standards (the regulatory basis for which rests on *Ascaris* eggs being "the most resistant to inactivation" — [UNAM](https://sitios.iingen.unam.mx/HEAD/aboutHelminths.html)).
- **Health education** on faecal-oral transmission, hand hygiene, and latrine use.
- **Veterinary/One Health:** pig management and manure handling to limit zoonotic *A. suum*, argued for on the basis that "the zoonotic properties of *A. suum* is evident from cross infection studies and transmission under natural settings," supporting "a 'one health' approach to control *Ascaris* infections" ([PLOS NTD 2016, PMC5008633](https://pmc.ncbi.nlm.nih.gov/articles/5008633)).

**Preventive chemotherapy (PC/MDA) — the dominant current strategy.** WHO "recommends periodic medicinal treatment" without prior individual diagnosis for all at-risk groups in endemic areas: preschool children, school-age children, women of reproductive age (including pregnant women in the 2nd/3rd trimesters and breastfeeding women), and adults in high-risk occupations such as tea-pickers and miners (WHO fact sheet). Albendazole 400 mg or mebendazole 500 mg, donated via WHO. The commonly cited operational threshold is treatment of children 1–15 years where baseline STH prevalence exceeds 20%; note that the current fact sheet "does not give a numeric prevalence threshold for starting or stopping treatment," so threshold statements should be attributed to the specific WHO guideline document rather than the fact sheet.

Coverage achieved: "In 2021, over 500 million children were treated in endemic countries," corresponding to 62% of at-risk children; "more than 99 million women of reproductive age were treated with albendazole through lymphatic filariasis programmes" (WHO fact sheet). WHO's Global Health Observatory reports that "more than 883 million children worldwide required preventive chemotherapy for soil-transmitted helminthiases in 2024" ([WHO GHO](https://www.who.int/data/gho/data/themes/topics/soil-transmitted-helminthiases)).

**The two hard findings that should temper any MDA-centric framing:**

1. **MDA does not deliver the growth/cognition benefits long claimed for it.** Cochrane CD000371.pub7: "regularly deworming children probably has no effect on height, haemoglobin, cognition, and mortality"; the authors caution against "relying on older studies to justify mass treatment, since that ignores the recent studies that have not shown benefit" ([PMC6737502](https://pmc.ncbi.nlm.nih.gov/articles/PMC6737502)). The case for MDA rests on reducing infection and heavy-intensity morbidity — a real but narrower claim.
2. **MDA does not interrupt transmission at programmatic scale.** The **DeWorm3** cluster-randomized trial (120 clusters, 40 per country, **357,716 individuals** in Benin, India, and Malawi; Oct 2017–Feb 2023) compared community-wide albendazole MDA against school-based deworming, with the primary outcome cluster-level interruption defined as weighted qPCR prevalence of the predominant species ≤2% at 24 months post-MDA. Conclusion: "transmission interruption might be possible in focal geographies but does not appear to be programmatically feasible within the evaluated timeframe," while also finding that "community-wide MDA should be considered as an alternative strategy to school-based deworming programmes to improve equity and outcomes in helminth-endemic areas" ([*Lancet* 2025, DOI 10.1016/S0140-6736(25)00766-4](https://researchonline.lshtm.ac.uk/id/eprint/4677145/1/Ajjampur-etal-2025-Feasibility-of-interrupting-the-transmission.pdf)). This was not a coverage failure: "coverage exceeded the WHO target of 75% in all sites and across all rounds (78% to 95%)" ([PMC11460046](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11460046/)). **Mechanistically this is exactly what step 2 of the causal chain predicts: drugs clear worms from people, not eggs from soil, and the soil reservoir persists for years.** Sustained control therefore requires WASH, and the Strunz ORs are the relevant effect sizes.

### 13.2 Secondary prevention

Early detection and treatment of infection before heavy burden accumulates — operationally delivered through MDA rather than screening (WHO explicitly substitutes presumptive treatment for individual diagnosis). Programmatic monitoring serves this function: WHO advises assessing programme success after "5 to 6 years of PC implementation" at "effective treatment coverage of ≥75%," then adjusting treatment frequency, using prevalence of any STH and of moderate/heavy-intensity infection as impact indicators (WHO fact sheet). Targeted case detection is appropriate for migrants/refugees, returning travellers, unexplained eosinophilia, and pre-immunosuppression workup. For individuals with prior biliary complications or sphincterotomy, periodic surveillance and prompt treatment constitute meaningful secondary prevention.

### 13.3 Tertiary prevention

Preventing complications and their recurrence in those already infected: prompt deworming of heavily infected children (the group at risk of obstruction, mean age ≤5 y); nutritional rehabilitation including vitamin A, which additionally reduces reinfection; avoidance of spastic-paralysis anthelmintics in partial obstruction; post-ERCP/post-sphincterotomy vigilance and anthelmintic prophylaxis in endemic residents given that "predisposing factors for recurrent worm invasion include previous cholecystectomy or sphincterotomy or even prolonged fasting"; follow-up ultrasound for monitoring in hepatobiliary disease (PMID 17568166); and surveillance for hepatolithiasis.

### 13.4 Immunization

**No licensed human or veterinary vaccine exists.** Candidates are pre-clinical (§12.2): As16 (99.6% protection in mice; protection reported in a pig model), As37 (significant protection with AddaVax; proposed pan-helminth candidate given conservation across STH "but not in humans"), ASCVac-1 (~50% larval reduction), with As14 negative. "No vaccine... has gone through human clinical trials or... been approved for commercial use in pigs." Standard childhood immunization schedules contain nothing relevant; CDC/WHO immunization fields should be marked N/A.

### 13.5 Screening and early detection

As in §10.5: **population screening is explicitly not the strategy**; presumptive periodic treatment replaces it. **Genetic screening — carrier screening, PGD, prenatal testing — is wholly inapplicable.** Risk stratification is geographic and demographic (endemic area, age 1–15 y, rural, low SES, poor sanitation access) rather than individual-biomarker-based. No validated individual risk-prediction model for ascariasis morbidity was retrieved.

### 13.6 Behavioural interventions

Handwashing with soap at critical times; latrine use and elimination of open defecation; nail hygiene; discouraging geophagia in children; washing/peeling raw produce; boiling or treating drinking water; footwear (for co-endemic hookworm, not *Ascaris*); safe composting of human waste; pig-contact hygiene. Evidence class: the WASH ORs (PMID 24667810) are observational with "low" GRADE quality — behavioural intervention *trials* with infection endpoints remain the weak link in this evidence base.

### 13.7 Counselling

**Genetic counselling is not applicable** (no heritable Mendelian basis; no recurrence risk to communicate; no carrier testing). NSGC/ACMG/GeneReviews fields should be N/A. The relevant counselling is **health education and household-level advice**: because household clustering dominates observed risk ("household exposure risk factors accounted for more than half of the variability in household clustering"), treating and educating the whole household — not the index child alone — is the rational unit of intervention. Families with a child who has had obstruction warrant specific counselling on reinfection and prompt re-presentation.

### 13.8 Public health and environmental interventions

Sanitation infrastructure and sewerage; safe water supply; wastewater and faecal-sludge treatment meeting helminth-egg standards (*Ascaris* eggs as the regulatory indicator organism); regulation of night-soil use in agriculture; school-based WASH; health education; integrated NTD programmes co-delivering albendazole with lymphatic filariasis MDA (the mechanism by which >99 million women of reproductive age were reached); One Health pig-management measures; and routine monitoring/evaluation. **Equity is a documented programme weakness:** "belonging to a less wealthy or minority language-speaking household was associated with non-treatment among both adults and children" ([PMC11460046](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11460046/)) — i.e. the people at highest risk are the hardest to reach, which both DeWorm3 papers address directly.

WHO's six 2030 targets (fact sheet): "achieve and maintain elimination of STH morbidity in pre-school and school age children" (quoted); plus reduce the number of tablets needed for PC; increase domestic financial support; establish control programmes for adolescent, pregnant, and lactating women; establish a strongyloidiasis control programme for school-age children; and ensure universal access to at least basic sanitation and hygiene in STH-endemic areas by 2030.

### 13.9 Prophylaxis

No chemoprophylaxis regimen exists in the usual sense; **periodic preventive chemotherapy is the functional equivalent** and is population- rather than individual-directed. Pre-travel prophylaxis is not recommended. Empiric albendazole for refugees and immigrants from endemic areas before resettlement is practised in some programmes (supported by the general STH literature retrieved here, not by an ascariasis-specific guideline I could retrieve).

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy (NCBI Taxon IDs verified via UniProt Taxonomy)

| Organism | NCBI Taxon | Notes |
|---|---|---|
| *Ascaris lumbricoides* | **6252** | species; "Giant roundworm"; human parasite |
| *Ascaris suum* | **6253** | species; "Pig roundworm"; **lists "*Ascaris lumbricoides*" as a synonym** |
| *Ascaris* (genus) | **6251** | parent Ascarididae (6250) |
| *Parascaris equorum* | 6256 | horse ascarid (related genus) |
| *Toxocara vitulorum* | 62080 | related ascaridoid |
| *Ascaris lumbricoides* Tas virus | 324916 | parasite-infecting virus |
| *Ascaris suum* RNA Virus 1 | 3157773 | parasite-infecting virus |

Host species: *Homo sapiens* (NCBI Taxon 9606) for *A. lumbricoides*; *Sus scrofa domesticus* for *A. suum*, with documented cross-infection in both directions.

### 14.2 The species boundary — unresolved, and consequential

This is the most scientifically interesting comparative question in ascariasis, and the evidence has shifted substantially:

- **Genomic near-identity:** "an exceptionally high-sequence similarity (>99% identity)" between human-derived *Ascaris* and the *A. suum* reference; "the majority of these worms (63/68) possessed mitochondrial genomes that clustered closer to the pig parasite *Ascaris suum* than to *A. lumbricoides*"; conclusion that "*A. suum* and *A. lumbricoides* form a genetic complex that is capable of interbreeding" ([eLife 2020;9:e61562](https://elifesciences.org/articles/61562)).
- **Hybridization:** "Molecular evidence of hybridization between pig and human *Ascaris* indicates an interbred species complex infecting humans" ([PMC7647404](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7647404/)); a recent mitochondrial-marker study from India reports "intra-species variability and supports earlier evidence of potential hybridization" ([PMID 41777021](https://pubmed.ncbi.nlm.nih.gov/41777021/)).
- **Counter-evidence for reproductive isolation:** a 2016 PLOS NTD analysis describes the two as showing "reproductive isolation with little gene flow," while simultaneously affirming that "the zoonotic properties of *A. suum* is evident from cross infection studies and transmission under natural settings" ([PMC5008633](https://pmc.ncbi.nlm.nih.gov/articles/5008633)).
- **Geographic heterogeneity in zoonotic transmission:** in Denmark, "worms from humans and pigs... were assigned to the same cluster," concluding "ascariasis may therefore be considered a zoonotic disease in Denmark"; whereas in Ecuador, one study "found no evidence to suggest zoonotic transmission."

**Synthesis for the KB:** the two taxa are best modelled as an interbreeding species complex in which the *relative* contribution of pig-derived worms to human infection is geographically variable — dominant in low-prevalence industrialized settings with pig farming (Denmark, Japan, USA), negligible in high-prevalence human-to-human transmission settings (Ecuador, much of sub-Saharan Africa). This predicts, correctly, that *A. suum*-attributed human cases in high-income countries present as isolated Löffler syndrome in pig-exposed individuals ([PMC5043414](https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414)) rather than as chronic heavy intestinal burden. Note that this ambiguity also means MONDO:0005654's definition (naming only *A. lumbricoides*) under-specifies the real agent set.

### 14.3 Breed

No VBO-identified breed predisposition to ascariasis is established. The Nejsum heritability study used **Duroc** boars crossed onto commercial sows (PMID 19142203), demonstrating substantial additive genetic variance in *A. suum* resistance **within** commercial pig populations (h² 0.29–0.45) — which implies breed/line differences almost certainly exist and are selectable, but no specific resistant breed has been characterized. This is a concrete, under-exploited opportunity for genetic control in swine production.

### 14.4 Orthologous genes

**Not applicable in the usual sense** — there is no human disease gene to find orthologs of. The relevant comparative-genomics relationships are between parasite genes: *A. suum* β-tubulin isotype-1 and its orthologs in *C. elegans* (*ben-1*) and veterinary nematodes (*Haemonchus contortus*), the basis for the cross-species transfer of the F167Y/E198A/F200Y resistance paradigm and for the *C. elegans* competitive-fitness validation assays; the ABA-1/NPA family across nematodes; and the monepantel receptor homologue identified by Jex et al. 2011. For the human susceptibility QTLs, orthology analysis is impossible without identified genes. NCBI Gene IDs for these parasite genes were not retrieved in this session.

### 14.5 Natural disease in other species

***A. suum* in pigs is the major naturally occurring counterpart** and is a disease of real economic significance:

- **Pathology — hepatic "milk spots"/white spots:** the direct animal correlate of human hepatic larval migration. These appear within ~7–14 days of exposure and "can later merge or resolve" ([Iowa State](https://vetmed.iastate.edu/node/7705)); another source gives a visible window of 7–10 days with regression over 1–4 weeks, "so the spots mainly indicate recent infection" ([Merck Vet Manual](https://www.merckvetmanual.com/en-ca/digestive-system/gastrointestinal-parasites-of-pigs/ascaris-suum-in-pigs)). Minor scarring can heal within 30–60 days, so "a clean liver at slaughter doesn't rule out past infection."
- **Economic impact:** affected livers "are rejected for human food, which costs the processing industry money" ([Redalyc study](https://www.redalyc.org/pdf/3978/397841537019.pdf)); organic pig farms show the same commercial-value loss ([Front Vet Sci 2022;9:911561](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2022.911561/pdf)). Production losses include "reduced feed efficiency, longer time to market, and lower carcass value," with roughly **70–80% of facilities infected** ([Purdue Pork](https://www.ansc.purdue.edu/pork-archive/pubs/ParasitesSwine.htm)). A 2025 Italian abattoir study uses milk-spot data "as a tool for tracking prevalence and planning control" ([Allievi et al.](https://air.unimi.it/retrieve/e918198d-9cff-4339-9ec2-07f7ccdc5049/1-s2.0-S0167587725001382-main.pdf)). I did not find a single authoritative industry-wide monetary figure for liver-condemnation losses — a gap.
- **Important methodological caveat (and a nice illustration of acquired immunity):** Merck notes that "resistant pigs can have few spots despite repeated reinfection, so spot counts and condemnation rates are poor measures of herd severity." This is precisely the pre-hepatic gut barrier of §6.0 step 4a operating in the natural host — immune pigs stop larvae before the liver, so the liver looks clean.

Related ascarids cause analogous natural disease: *Parascaris equorum* (taxon 6256) in foals, with ascarid impaction colic closely paralleling human obstruction; *Toxocara canis*/*cati* in dogs and cats, causing human visceral larva migrans by a mechanistically similar migratory route. OMIA contains no entry for ascariasis as a heritable animal trait (it is infectious), though the Nejsum data would support an OMIA-style "resistance to *A. suum*" quantitative trait.

### 14.6 Comparative pathology and evolutionary conservation

**Conserved across host species:** the faecal-oral→intestinal hatching→mucosal penetration→hepato-tracheal migration→intestinal maturation itinerary; hepatic eosinophilic granuloma ("milk spot"/white spot) formation; pulmonary eosinophilic inflammation during transit; type-2 immune polarization with IgE, eosinophilia, mastocytosis, and goblet-cell hyperplasia; a pre-hepatic gut barrier mediating acquired resistance; substantial host genetic control of burden (h² 0.30–0.50 human, 0.29–0.45 pig).

**Divergent:** adult worm establishment and fecundity are host-species-restricted — *A. suum* in humans typically produces self-limited larval disease without patent intestinal infection, which is why human *A. suum* cases present as Löffler syndrome rather than chronic ascariasis. Mice do not support development beyond L4 at all (§15). The obstruction phenotype is human-prominent and relates to lumen calibre in small children; equine ascarid impaction is the closest animal analogue.

**Evolutionary conservation of mechanism** is strong for the type-2 anti-helminth module, and the As37 work exploits it directly: the antigen "is conserved in other soil-transmitted helminths but not in humans," making it a pan-helminth vaccine candidate. The 0.75–0.89 genetic correlation between *A. suum* and *T. suis* resistance in pigs is the cleanest evidence that host anti-nematode resistance is a conserved general trait rather than a parasite-specific one.

### 14.7 Transmission — zoonotic potential and cross-species susceptibility

**Zoonotic potential: confirmed but geographically variable in importance** — see §14.2. *A. suum* infects humans (cross-infection studies, natural transmission, Danish cluster analysis, the Japanese pig-farm Löffler case), and human-derived *Ascaris* can infect pigs. The eLife and hybridization data indicate ongoing gene flow. Operational implication, in the authors' words: a "'one health' approach to control *Ascaris* infections" ([PMC5008633](https://pmc.ncbi.nlm.nih.gov/articles/5008633)). **Where human prevalence has been driven low by MDA and sanitation, a persistent pig reservoir plausibly becomes the rate-limiting barrier to elimination** — an inference consistent with, though not directly demonstrated by, the DeWorm3 failure to interrupt transmission. No arthropod vector exists; no intermediate host; transmission is strictly environmental via embryonated eggs.

---

## 15. Model Organisms

### 15.1 The defining limitation, stated first

**No model organism reproduces complete human ascariasis.** This is the central fact about the field. Mice — the most-used model — do not support the parasite past the larval stages: "the mouse model does not permit the development of *Ascaris* to the fourth larval stage" ([Parasitology/Cambridge](https://www.cambridge.org/core/journals/parasitology/article/development-of-a-mouse-model-to-explore-resistance-and-susceptibility-to-early-ascaris-suum-infection/D207E45994D404C3F8499796EFFABA29)). Consequently **the entire chronic intestinal phase — adult worms, egg production, nutritional morbidity, obstruction, biliary invasion — is inaccessible in mice.** Mouse models study steps 3–6 of the causal chain (hatching through pulmonary migration) and nothing beyond.

### 15.2 Model types and systems

**Mammalian — mouse (*Mus musculus*), the larval-migration model.** Used to dissect host genetic control of early migration:
- Strain dichotomy: "Based on the numbers of third stage *Ascaris* larvae (L3) found in the lungs, C57BL/6 and CBA mice are considered susceptible and resistant, respectively" ([Cambridge/*Parasitology*](https://www.cambridge.org/core/journals/parasitology/article/abs/migration-of-ascaris-suum-larvae-and-the-associated-pulmonary-inflammatory-response-in-susceptible-c57bl6j-and-resistant-cbaca-mice/180303533380F24356C2C0FA073144CA)).
- Pulmonary phenotype: "The passage of the larval stages through the mouse lungs was associated with a marked inflammatory response in both strains. C57BL/6j mice exhibited increased inflammation relative to CBA/Ca mice." Importantly, lung inflammation tracks larval burden rather than constituting an independent resistance mechanism: "histopathological examination of lung sections did not reveal any evidence of a pulmonary mechanism."
- Hepatic phenotype is **inconsistent across studies** — a genuine unresolved discrepancy that a KB should record rather than smooth over: one study reports "total lung larval recoveries significantly differed between mouse strains, while a difference in liver larval burdens was not observed," whereas another found "C57BL/6 mice had significantly higher numbers of *Ascaris* L3 in the liver at day 4 p.i. compared with CBA mice."
- Proposed resistance mechanism: "an earlier intense inflammatory response coupled with more rapid tissue repair in the hepatic lobes was observed in CBA/Ca mice" ([Cambridge](https://cambridge.org/core/journals/parasitology/article/genetic-influence-on-the-kinetics-and-associated-pathology-of-the-early-stage-intestinalhepatic-migration-of-ascaris-suum-in-mice/30D7980D47180F2E0F5100A4CD430FFB)) — i.e. resistance is hepatic, not pulmonary, and the lung difference is downstream.
- A 2024 study reframes the type-2 response as pathogenic at this stage: "a strong local and systemic type 2 immune response during hepato-tracheal helminth larval migration is associated with pathology rather than protection" ([PMID 38942904](https://pmc.ncbi.nlm.nih.gov/articles/pmid/38942904)).
- Mice are also the standard vaccine-challenge host (As16, As37, As14, ASCVac-1; §12.2), with readouts of lung/liver larval recovery.

**Mammalian — pig (*Sus scrofa*), the natural-host model and the only complete one.** The pig supports the full life cycle and is therefore the only system in which adult-stage immunity, the pre-hepatic gut barrier, and host genetics of patent infection can be studied:
- Heritability: *A. suum* log(FEC+1) h² **0.29–0.31**; log worm count h² **0.45**; genetic correlation with *T. suis* **0.75–0.89**; 195 piglets from 19 sows × 13 Duroc boars (PMID 19142203).
- Gut barrier: demonstrated by the mesenteric-vein larval injection experiment (§6.0 step 4a).
- Mucosal immunology: caecal "eosinophilia, mastocytosis and goblet cell hyperplasia"; antibody-dependent eosinophil killing of larvae *in vitro*; "accumulation of Th2 cells upon the arrival of fourth-stage larvae (L4) to the small intestinal lumen," occurring "in a setting of ongoing Th1 expansion" ([PMC11116563](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11116563/)).
- Dietary intervention: fermentable fibre increased "small intestinal Th2 responses, goblet cell expansion and the production of the anti-helminth effector molecules Arg1 and RELM-β... along with elevated peripheral eosinophil counts" with impaired parasite development ([Front Immunol 2026;1788681](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1788681/full)).
- Slaughterhouse milk-spot scoring as a population-level phenotype ([Allievi et al. 2025](https://air.unimi.it/retrieve/e918198d-9cff-4339-9ec2-07f7ccdc5049/1-s2.0-S0167587725001382-main.pdf)).

**Invertebrate — *C. elegans*, the pharmacology/resistance surrogate.** Used because *Ascaris* is not genetically tractable: parasite β-tubulin alleles expressed in *C. elegans* showed that "all parasite β-tubulin alleles conferred BZ resistance as shown by an increase in allele frequency when competed against a wild-type control strain." The *A. suum* genome's identification of a monepantel receptor homologue also relies on *C. elegans* orthology (Jex 2011).

**Rat.** Used historically for the MHC-restriction of anti-ABA-1 IgE: "only RT1u strains were found to respond following infection with the parasite."

**In vitro / cellular.** *In vitro* egg hatching and larval culture; antibody-dependent eosinophil cytotoxicity assays with immune serum; β-tubulin molecular docking simulations (computational, [PMC9374697](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9374697/)); recombinant antigen expression in *E. coli* and yeast for vaccine work. **No *Ascaris*-specific organoid, iPSC, or Cellosaurus cell-line model was retrieved** — intestinal organoid models of *Ascaris* larval penetration would be an obvious and apparently unexploited avenue.

**Induced models.** Infection is itself the induction: oral embryonated-egg challenge (physiological route), *in vitro*-hatched larvae injected into mesenteric veins (bypasses the gut barrier — the key experimental manipulation proving where resistance acts), intraperitoneal or intravenous larval injection, and dietary manipulation (fermentable fibre, vitamin A).

### 15.3 Genetic models

**No knockout, knock-in, transgenic, conditional, or humanized mouse exists "for ascariasis"**, because there is no disease gene to target. MGI, IMPC, KOMP, EuMMCR, and IMSR contain no ascariasis disease models in the Mendelian sense. The genetic models actually used are:
- **Inbred strain panels** (C57BL/6J vs CBA/Ca) as naturally occurring susceptibility/resistance genotypes — the mouse analogue of the human QTL work.
- **Immune-pathway knockouts** (IL-4/IL-13/STAT6/eosinophil-deficient lines) are the logical tools for testing steps 6 and 9 of the causal chain; I found no *Ascaris*-specific studies using them in this session, which is a notable gap given how central the type-2 module is to the proposed mechanism.
- **Outbred/pedigreed pig populations** for quantitative genetics (PMID 19142203).
- ***C. elegans* transgenics** expressing parasite β-tubulin alleles.

### 15.4 Phenotype recapitulation

| Human feature | Mouse | Pig (*A. suum*) |
|---|---|---|
| Egg hatching, mucosal penetration | ✔ | ✔ |
| Hepatic migration + granuloma/milk spot | ✔ | ✔ (gold standard) |
| Pulmonary migration + eosinophilic inflammation (Löffler) | ✔ (best-modelled feature) | ✔ |
| Host-genetic control of larval burden | ✔ (C57BL/6 vs CBA) | ✔ (h² 0.29–0.45) |
| Type-2 immunity, IgE, eosinophilia | ✔ | ✔ |
| Pre-hepatic acquired gut barrier | ✘ | ✔ |
| L4 → adult development | **✘** | ✔ |
| Patent egg-producing infection | **✘** | ✔ |
| Chronic nutritional morbidity / growth faltering | **✘** | partial |
| Intestinal obstruction / volvulus | **✘** | ✘ |
| Hepatobiliary / pancreatic ascariasis | **✘** | ✘ |

### 15.5 Model limitations

- **Mouse:** no development past L4; no adult stage, no patency, hence no chronic intestinal, nutritional, obstructive, or biliary phenotypes; inconsistent hepatic strain differences across studies; the resistance mechanism is inferred from inflammation kinetics rather than demonstrated causally.
- **Pig:** species-correct and complete, but costly, low-throughput, genetically and immunologically less tractable, with fewer reagents; and the pig's body size means the geometric obstruction phenotype of small children is not reproduced.
- **Both:** use *A. suum*, not *A. lumbricoides* — defensible given >99% sequence identity and probable conspecificity, but a caveat worth recording.
- **No model exists for the two most lethal human presentations** (obstruction/volvulus and hepatobiliary ascariasis). Knowledge of these comes exclusively from human surgical series — which explains why their quantitative basis (de Silva 1997) is hospital-based and decades old.
- ***C. elegans*:** free-living, non-parasitic; informative for drug-target and resistance-allele function only.

### 15.6 Research applications

Larval migration kinetics and host genetics of early resistance (mouse); mucosal and systemic type-2 immunology and the gut barrier (pig); vaccine antigen discovery and challenge testing (mouse, with some pig confirmation for As16); anthelmintic discovery and resistance-allele functional validation (*C. elegans*, docking); allergen biology and IgE regulation (rat, mouse); diet–immunity–parasite interactions (pig); parasite genomics and transcriptomics (Jex 2011); and slaughterhouse epidemiology (pig populations).

### 15.7 Resources

**Relevant:** NCBI Taxonomy (6251/6252/6253); WormBase and WormBase ParaSite for *Ascaris* genome and gene annotation; the Jex et al. 2011 *A. suum* assembly and the 2020 eLife human-derived assembly; UniProt (genus *Ascaris*: 67 reviewed, 91,973 unreviewed proteins); Alliance of Genome Resources and WormBase for *C. elegans* orthologs; IMSR/JAX for the C57BL/6J and CBA/Ca inbred strains; MSD/Merck Veterinary Manual and abattoir surveillance datasets for pig natural disease.

**Not applicable / empty for this disease:** MGI and IMPC disease-model records, RGD, ZFIN, FlyBase, SGD, Cellosaurus, MMRRC, EMMA, KOMP, DepMap, GenomeRNAi, BioGRID ORCS.

---

## Summary of Evidence Gaps and Data-Quality Flags

Recorded explicitly so the KB entry does not imply coverage it lacks:

1. **No HPO disease annotation exists** for MONDO:0005654; the HPO/Monarch annotation endpoints returned 404/empty. All HP terms in §3 are verified-ID *proposals* for curation, not existing annotations.
2. **"Eosinophilia" has no exact HP label**; OLS4 returns HP:0001880 "Increased total eosinophil count" via synonym. Use HP:0001880 but record the label mismatch.
3. **No exact GO term for "immunoglobulin E production"** — a plausible new-term request given its centrality here.
4. **No NCIT term retrieved for emodepside or tribendimidine; no CHEBI entry for tribendimidine**; CHEBI:94807 (nitazoxanide) carries a systematic rather than common-name label.
5. **Moser 2017 (*BMJ*) *Ascaris*-specific cure/egg-reduction estimates not extracted** — requires PMC5611648 full text.
6. **de Silva 1997 complication and case-fatality figures are secondary-sourced** (Scilit/wikidoc), not retrieved from the primary article.
7. **The "60,000 deaths/year" figure circulating in case reports is unsupported** by GBD-based sources (~3,205 in 2017) and should be flagged as erroneous wherever encountered.
8. **A secondary source quotes "4.2173 billion DALYs" for ascariasis in 1990** — an obvious order-of-magnitude error; do not propagate.
9. **GBD 2021 modelled cases (293.8 million) and survey-based meta-analytic estimates (732 million) differ by ~2.5×**; both should be recorded with provenance rather than averaged.
10. **Strunz's *Ascaris*-piped-water CI (OR 0.40, 95% CI 0.39–0.41) is implausibly narrow** — likely driven by one or two very large surveys; flag before reuse.
11. **No sex ratio, no QoL instrument data (EQ-5D/SF-36/PROMIS), and no ICF disability coding** for ascariasis were retrievable.
12. **No incidence estimates** exist, and incidence is arguably not well-defined for this disease.
13. **No human transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, or epigenomic dataset** specific to ascariasis was retrievable — a striking omics gap for a disease affecting ~732 million people.
14. **No organoid or iPSC model; no immune-pathway-knockout mouse studies of *Ascaris*** were found, despite the type-2 module being the proposed core mechanism.
15. **No model organism reproduces obstruction or hepatobiliary ascariasis**, the two lethal presentations.
16. **CDC ascariasis topic pages returned HTTP 404** at both the new and legacy paths during this session; CDC DPDx was retrievable and is cited instead. PubMed record pages were blocked by a cookie wall, so PMIDs and abstract content were obtained via Europe PMC and OLS4 APIs.
17. **No ascariasis-specific tribendimidine trial data** retrieved.
18. **Human susceptibility QTLs (chr 8/11/13) have no identified causal genes**; *LIG4* and *TNFSF13B* are positional candidates only.

---

## Sources

- [MONDO:0005654 record, EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?short_form=MONDO_0005654)
- [EBI OLS4 search API (HP/UBERON/CL/GO/NCIT/CHEBI term ID verification)](https://www.ebi.ac.uk/ols4/api/search)
- [Else et al. 2020, Nat Rev Dis Primers, PMID 32467581 — Europe PMC core record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/s41572-020-0171-3%22&resultType=core&format=json) / [PubMed](https://pubmed.ncbi.nlm.nih.gov/32467581/) / [DOI](https://www.doi.org/10.1038/S41572-020-0171-3)
- [Bethony et al. 2006, Lancet, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/)
- [Global prevalence of Ascaris infection in humans (2010–2021), PMID 36401308, PMC9673379](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9673379/) / [Springer PDF](https://link.springer.com/content/pdf/10.1186/s40249-022-01038-z.pdf)
- [WHO fact sheet, Soil-transmitted helminth infections (18 January 2023)](https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections) / [WHO Global Health Observatory](https://www.who.int/data/gho/data/themes/topics/soil-transmitted-helminthiases)
- [CDC DPDx — Ascariasis](https://www.cdc.gov/dpdx/ascariasis/index.html)
- [Williams-Blangero et al. 2008, J Infect Dis, PMID 18171287](https://zendy.io/pdf-viewer/10.1086/524060) / [JCI reference record](https://www.jci.org/references/scholar/25779/B42)
- [Williams-Blangero et al. 1999, Am J Trop Med Hyg, PMID 10403321](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Genetic%20analysis%20of%20susceptibility%20to%20infection%20with%20Ascaris%20lumbricoides%22&resultType=core&format=json)
- [Williams-Blangero et al. 2002, PNAS, PMC122804](https://pmc.ncbi.nlm.nih.gov/articles/PMC122804)
- [Nejsum et al. 2009, Heredity, PMID 19142203](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Ascaris%22%20AND%20TITLE%3A%22heritability%22&resultType=core&format=json)
- [Walker, Hall & Basáñez 2011, PLoS NTD (predisposition)](https://dx.doi.org/10.1371/journal.pntd.0001047) / [PMC3082514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3082514) / [Predisposition to ascariasis: patterns, mechanisms and implications](https://resolve.cambridge.org/core/journals/parasitology/article/abs/predisposition-to-ascariasis-patterns-mechanisms-and-implications/30A4F32A509626B4645B1AB3E961147F)
- [Strunz et al. 2014, PLoS Med, PMID 24667810, PMC3965411](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3965411/) / [GOV.UK summary](https://www.gov.uk/research-for-development-outputs/water-sanitation-hygiene-and-soil-transmitted-helminth-infection-a-systematic-review-and-meta-analysis)
- [Keiser & Utzinger 2008, JAMA, PMID 18430913](https://pubmed.ncbi.nlm.nih.gov/18430913/)
- [Moser et al. 2017, BMJ network meta-analysis, PMC5611648](https://pmc.ncbi.nlm.nih.gov/articles/PMC5611648)
- [Cochrane CD010599.pub2 — Anthelmintic drugs for treating ascariasis](https://cochranelibrary.com/es/cdsr/doi/10.1002/14651858.CD010599.pub2) / [PMC7156140](https://pmc.ncbi.nlm.nih.gov/articles/PMC7156140) / [plain-language summary](https://www.cochrane.org/evidence/CD010599_comparing-effect-medications-treating-ascaris-infection)
- [Taylor-Robinson et al. 2019, Cochrane CD000371.pub7, PMC6737502](https://pmc.ncbi.nlm.nih.gov/articles/PMC6737502) / [Cochrane summary](https://www.cochrane.org/evidence/CD000371_deworming-school-children-low-and-middle-income-countries) / [LSTM archive full text](https://archive.lstmed.ac.uk/12426/1/Taylor-Robinson_et_al-2019-Cochrane_Database_of_Systematic_Reviews.pdf)
- [DeWorm3 primary results, Ajjampur et al. 2025, Lancet (LSHTM repository)](https://researchonline.lshtm.ac.uk/id/eprint/4677145/1/Ajjampur-etal-2025-Feasibility-of-interrupting-the-transmission.pdf) / [DeWorm3 coverage paper, PMC11460046](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11460046/) / [DeWorm3 baseline, PMC7673551](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7673551/)
- [Jex et al. 2011, Nature — Ascaris suum draft genome](https://www.doi.org/10.1038/nature10553) / [GenomeWeb coverage](https://www.genomeweb.com/node/256141) / [ScienceDaily](https://sciencedaily.com/releases/2011/10/111026143725.htm)
- [eLife 2020;9:e61562 — human-derived Ascaris genome and species complex](https://elifesciences.org/articles/61562) / [PDF](https://elifesciences.org/articles/61562.pdf)
- [Molecular evidence of hybridization between pig and human Ascaris, PMC7647404](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7647404/) / [PLOS NTD 2016, PMC5008633](https://pmc.ncbi.nlm.nih.gov/articles/5008633) / [mitochondrial markers, PMID 41777021](https://pubmed.ncbi.nlm.nih.gov/41777021/)
- [First identification of F200Y in A. lumbricoides β-tubulin, PMC6797262](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6797262/) / [South African SNP survey, PMC12266506](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12266506/) / [β-tubulin gene family, PMC9143322](https://pmc.ncbi.nlm.nih.gov/articles/PMC9143322) / [resistance diagnosis review, PMC10258144](https://pmc.ncbi.nlm.nih.gov/articles/PMC10258144) / [docking study, PMC9374697](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9374697/) / [PMC8496844](https://pmc.ncbi.nlm.nih.gov/articles/PMC8496844)
- [Ascaris suum infection in juvenile pigs elicits a local Th2 response, PMC11116563](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11116563/) / [PMC3605247](https://pmc.ncbi.nlm.nih.gov/articles/PMC3605247) / [Front Immunol 2026;1788681 (fermentable fibre)](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1788681/full)
- Mouse model: [Migration of A. suum larvae in C57BL/6J vs CBA/Ca](https://www.cambridge.org/core/journals/parasitology/article/abs/migration-of-ascaris-suum-larvae-and-the-associated-pulmonary-inflammatory-response-in-susceptible-c57bl6j-and-resistant-cbaca-mice/180303533380F24356C2C0FA073144CA) / [Genetic influence on intestinal–hepatic migration](https://cambridge.org/core/journals/parasitology/article/genetic-influence-on-the-kinetics-and-associated-pathology-of-the-early-stage-intestinalhepatic-migration-of-ascaris-suum-in-mice/30D7980D47180F2E0F5100A4CD430FFB) / [Development of a mouse model](https://www.cambridge.org/core/journals/parasitology/article/development-of-a-mouse-model-to-explore-resistance-and-susceptibility-to-early-ascaris-suum-infection/D207E45994D404C3F8499796EFFABA29) / [Type 2 response and pathology, PMID 38942904](https://pmc.ncbi.nlm.nih.gov/articles/pmid/38942904) / [Lewis et al. 2007 histology](https://nottingham-repository.worktribe.com/preview/1016673/Lewis%20R%20et%20al%202007%20Parasitology%20134%201301%20A.suum%20histology.pdf)
- Vaccines: [As16 yeast-expressed, PMC5529013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5529013/) / [As37, PMC7017989](https://pmc.ncbi.nlm.nih.gov/articles/PMC7017989) / [As16/As14 with CTB, PMC187325](https://pmc.ncbi.nlm.nih.gov/articles/PMC187325) / [ASCVac-1, Front Immunol 2021;12:788185](https://www.frontiersin.org/articles/10.3389/fimmu.2021.788185/full) / [ASCVac-1 UFMG PDF](https://repositorio.ufmg.br/bitstream/1843/54592/2/ASCVac-1%2c%20a%20multi-peptide%20chimeric%20vaccine%2c%20protects%20mice%20against%20Ascaris%20suum%20infection.pdf) / [PMC9981566](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981566)
- Diagnostics: [Kato-Katz vs qPCR Bangladesh, PMC7202662](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7202662/) / [multi-parallel qPCR, PMC4729172](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4729172/) / [sources of variability, PMC5445470](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5445470/) / [qPCR vs KK in emodepside trials, PMC11835329](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11835329/) / [Kenya mini-FLOTAC comparison](https://edoc.unibas.ch/91175/1/20221208104320_6391b1b8e4e09.pdf) / [PMC5703569](https://pmc.ncbi.nlm.nih.gov/articles/5703569)
- Hepatobiliary/surgical: [Hepatobiliary and pancreatic ascariasis, PMID 11293175](https://pubmed.ncbi.nlm.nih.gov/11293175/) / [Biliary ascariasis ultrasound, PMID 17568166](https://pubmed.ncbi.nlm.nih.gov/17568166/) / [Insights into Imaging review](https://link.springer.com/article/10.1007/s13244-015-0428-7) / [42-case series, PMC2702965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2702965/) / [16-child obstruction series, PMC3409899](https://pmc.ncbi.nlm.nih.gov/articles/PMC3409899) / [Kashmir series, Pediatr Surg Int](https://link.springer.com/doi/10.1007/s00383-009-2486-8) / [Wardhan 33 cases](https://link.springer.com/article/10.1007/BF00181840) / [appendiceal ascariasis, PMC2850184](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2850184/) / [PMC4602685](https://pmc.ncbi.nlm.nih.gov/articles/PMC4602685) / [de Silva 1997 record](https://scilit.com/publications/81f4875e1d00e3908be2c7bc6a290764) / [wikidoc natural history](https://wikidoc.org/index.php/Ascariasis_natural_history)
- Löffler syndrome: [Merck Manual professional](https://www.merckmanuals.com/professional/pulmonary-disorders/interstitial-lung-diseases/l%C3%B6ffler-syndrome) / [A. suum pediatric case, PMC5043414](https://pmc.ncbi.nlm.nih.gov/articles/PMC5043414) / [LITFL history](https://litfl.com/loeffler-syndrome/) / [MSD life cycle figure](https://www.msdmanuals.com/professional/multimedia/image/ascaris-lumbricoides-life-cycle)
- Allergy/atopy: [PMID 16778161](https://www.pubmed.gov/16778161/) / [2022 JACI meta-analysis record](https://redi.cedia.edu.ec/document/263792) / [anti-Ascaris IgE and asthma, PMC4139537](https://pmc.ncbi.nlm.nih.gov/articles/PMC4139537) / [PMC6563446](https://pmc.ncbi.nlm.nih.gov/articles/PMC6563446)
- ABA-1/Asc l 1: [NPA structure, PMC3079579](https://pmc.ncbi.nlm.nih.gov/articles/PMC3079579) / [Xia et al. 2000](https://www.chem.gla.ac.uk/staff/alanc/Xia-etal2000.pdf) / [Glasgow thesis](https://theses.gla.ac.uk/75608/1/13833412.pdf) / [PMID 12379682](https://pubmed.ncbi.nlm.nih.gov/12379682/) / [ThermoFisher allergen encyclopedia](https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/p1.html) / [PMID 2335378](https://pubmed.ncbi.nlm.nih.gov/2335378/)
- Nutrition: [Galgamuwa et al., BMC Pediatrics 2018;18:13](https://bmcpediatr.biomedcentral.com/track/pdf/10.1186/s12887-018-0984-3) / [Panama lactose/nutrition studies](https://www.cambridge.org/core/journals/parasitology/article/contributions-of-ascariasis-to-poor-nutritional-status-in-children-from-chiriqui-province-republic-of-panama/211D7EFC235D690DE65339DD6F135E5F) / [Contribution of A. lumbricoides to malnutrition](https://resolve.cambridge.org/core/journals/parasitology/article/contribution-of-ascaris-lumbricoides-to-malnutrition-in-children/63C0FEACBD00C54D17654F54B445824E) / [vitamin A and reinfection review, PMC10241531](https://pmc.ncbi.nlm.nih.gov/articles/PMC10241531)
- Treatment trials: [Ivermectin–albendazole phase 3, PMID 34856181](https://pubmed.ncbi.nlm.nih.gov/34856181/) / [long-term follow-up, PMID 39805305](https://pubmed.ncbi.nlm.nih.gov/39805305/) / [NCT03527732](https://clinicaltrials.gov/study/NCT03527732) / [emodepside phase 2a coverage](https://www.eurekalert.org/news-releases/989453) / [Univ. Basel](https://www.unibas.ch/en/News-Events/News/Uni-Research/New-treatment-for-human-parasitic-worm-infections.html) / [Swiss TPH phase 2b](https://www.swisstph.ch/fr/news-detail/news/new-study-confirms-efficacy-of-emodepside-against-parasitic-worm-infections) / [TREMO-Pemba NCT06736691](https://ctv.veeva.com/study/efficacy-and-safety-of-emodepside-in-participants-with-soil-transmitted-helminth-infections) / [Front Trop Dis 2023 drug pipeline](https://www.frontiersin.org/journals/tropical-diseases/articles/10.3389/fitd.2023.1282725/pdf)
- Environmental persistence: [PHAC Ascaris pathogen safety data sheet](https://www.canada.ca/en/public-health/services/laboratory-biosafety-biosecurity/pathogen-safety-data-sheets-risk-assessment/ascaris-pathogen-safety-data-sheet.html) / [UNAM Helminth Eggs](https://sitios.iingen.unam.mx/HEAD/aboutHelminths.html) / [Kines et al. 2021 disinfectants](https://researchonline.jcu.edu.au/83225/1/kines-et-al-2021-inactivating-effects-of-common-laboratory-disinfectants-fixatives-and-temperatures-on-the-eggs-of-soil.pdf) / [PMC93329](https://pmc.ncbi.nlm.nih.gov/articles/PMC93329)
- Veterinary: [Merck Vet Manual — Ascaris suum in pigs](https://www.merckvetmanual.com/en-ca/digestive-system/gastrointestinal-parasites-of-pigs/ascaris-suum-in-pigs) / [MSD Vet Manual](https://www.msdvetmanual.com/digestive-system/gastrointestinal-parasites-of-pigs/ascaris-suum-ascarid-or-roundworm-in-pigs) / [Iowa State](https://vetmed.iastate.edu/node/7705) / [Purdue Pork Page](https://www.ansc.purdue.edu/pork-archive/pubs/ParasitesSwine.htm) / [Front Vet Sci 2022;9:911561](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2022.911561/pdf) / [Allievi et al. 2025 abattoir study](https://air.unimi.it/retrieve/e918198d-9cff-4339-9ec2-07f7ccdc5049/1-s2.0-S0167587725001382-main.pdf) / [Redalyc liver condemnation](https://www.redalyc.org/pdf/3978/397841537019.pdf)
- Burden/GBD: [MDPI Pathogens 2025;14:1114 (GBD 2021)](https://www.mdpi.com/2076-0817/14/11/1114) / [LSHTM GBD 2010 analysis](https://researchonline.lshtm.ac.uk/1229391) / [STH review PDF](https://core.ac.uk/download/326711674.pdf) / [StatPearls Ascariasis](https://www.ncbi.nlm.nih.gov/books/NBK430796/)
- Taxonomy/identifiers: [UniProt Taxonomy — A. lumbricoides](https://rest.uniprot.org/taxonomy/search?query=%22Ascaris%20lumbricoides%22&format=json) / [A. suum](https://rest.uniprot.org/taxonomy/search?query=%22Ascaris%20suum%22&format=json) / [ICD-10-CM B77](https://icdlist.com/icd-10/B77) / [AAPC B77](https://www.aapc.com/codes/icd-10-codes/B77) / [gesund.bund.de B77](https://gesund.bund.de/en/icd-code-suche/b77)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 70 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 37 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 20 |
| Quoted claims with nothing to check against | 10 |
| References weighed for topical relevance | 70 |
| On topic | 47 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

17 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32467581`: "drug effectiveness is very high for *A. lumbricoides* but cure rates for *T. trichiura* are low"
  - closest text in source: "The effectiveness of drug treatment is very high for A"
- `PMID:36401308` *(abstract only)*: "higher in children, in rural communities, and in countries or regions with lower income and human development indices"
  - closest text in source: "Prevalence estimates were higher in children, and people in rural communities or in countries or regions with lower income and human development indices"
- `PMC:PMC5043414` *(abstract only)*: "markedly elevated serum *Ascaris*-specific IgE"
  - closest text in source: "Serum Ascaris-specific IgE was markedly elevated and he was treated with albendazole"
- `PMC:PMC10241531` *(abstract only)*: "vitamin A supplementation in conjunction with deworming treatment was found to reduce *A. lumbricoides* reinfection in children, but the effect was less evident in stunted children"
  - closest text in source: "A double-blinded, randomized controlled trial was conducted on 343 primary schoolchildren (8-12 years old) with vitamin A deficiency (VAD) in rural areas of Malaysia to investigate the effects of red palm olein (RPO)-enriched biscuits on STH reinfection rates and infection intensities"
- `PMC:PMC2850184` *(abstract only)*: "intestinal obstruction by worms was observed in seven patients (63.6%)"
  - closest text in source: "It was incidentally found that 8/11 (72.7%) patients had worms inside their vermiform appendix but not appendicitis, whereas the remaining three patients (27.2%) were found to have Ascaris-associated appendicitis"
- `PMID:11293175` *(abstract only)*: "ascarides traverse the ducts repeatedly, get trapped and die, leading to formation of hepatolithiasis"
  - closest text in source: "Also, ERCP can be used to extract worms from the biliary and pancreatic ducts when indicated"
- `PMC:PMC8496844` *(abstract only)*: "Resistance has never been confirmed in *Ascaris* spp., but reduced efficacy has been observed"
  - closest text in source: "This is the first comprehensive description of the β-tubulin gene family in Ascaris and provides a framework to investigate the prevalence and potential role of β-tubulin sequence polymorphisms in BZ resistance in a more systematic manner than previously possible."
- `PMC:PMC10258144` *(abstract only)*: "the sole focus on the codon 167, 198, or 200 β-tubulin mutations has likely contributed to the failure to diagnose resistance in ascarids"
  - closest text in source: "Models such as Caenorhabditis elegans were essential in developing our current understanding of BZ resistance, but more closely related model nematodes are needed to understand resistance in ascarids"
- `PMC:PMC3079579` *(abstract only)*: "may also alter immune responses by controlling the lipids by which the immune and inflammatory cells communicate"
  - closest text in source: "Immune responses to NPAs have been associated with naturally-acquired resistance to infection in humans, and the immune repertoire to them is under strict genetic control"
- `PMC:PMC11116563` *(abstract only)*: "we observed an accumulation of Th2 cells upon the arrival of fourth-stage larvae (L4) to the small intestinal lumen. Significant Th2 cell accumulation in the small intestine occurs only when L4 complete the body migration"
  - closest text in source: "In the small intestine, we observed an accumulation of Th2 cells upon the arrival of fourth-stage larvae (L4) to the small intestinal lumen"
- `PMC:PMC3605247` *(abstract only)*: "*Ascaris*-induced immunoglobulin E (IgE) production, localized eosinophilia, and increased *ex vivo* T-helper-2 (Th2) cytokine production"
  - closest text in source: "Increased local transcription levels of genes for IL5, IL13, eosinophil peroxidase and eotaxin further supported the observed eosinophil influx"
- `PMID:36401308` *(abstract only)*: "Latin America and the Caribbean had a higher prevalence of high-intensity infection (8.4%, 3.9–14.1%)"
  - closest text in source: "The infected people in Latin America and the Caribbean region had a higher prevalence of high intensity infection (8.4%, 3.9-14.1%)"
- `PMID:36401308` *(abstract only)*: "higher in children, in rural communities, and in countries or regions with lower income and human development indices"
  - closest text in source: "Prevalence estimates were higher in children, and people in rural communities or in countries or regions with lower income and human development indices"
- `PMID:32467581`: "diagnosis is usually based on clinical presentation and detection of eggs or parasite DNA in faeces"
  - closest text in source: "Diagnosis is typically based on clinical presentation (gastrointestinal symptoms and inflammation) and the detection of eggs or parasite DNA in the faeces"
- `PMID:32467581`: "drug effectiveness is very high for *A. lumbricoides* but cure rates for *T. trichiura* are low"
  - closest text in source: "The effectiveness of drug treatment is very high for A"
- `PMC:PMC187325` *(abstract only)*: "fewer larvae recovered from the lung"
  - closest text in source: "The vaccinated mice showed a reduction by 58% in the recovery of challenged larvae compared to a nonvaccinated control"
- `PMC:PMC7017989` *(abstract only)*: "could be developed as a pan-helminth vaccine, since it is conserved in other soil-transmitted helminths but not in humans"
  - closest text in source: "As37 is highly conserved in other STHs, but not in humans, suggesting it could be further developed as a pan-helminth vaccine against STH co-infections."
- `PMC:PMC6737502` *(abstract only)*: "relying on older studies to justify mass treatment, since that ignores the recent studies that have not shown benefit"
  - closest text in source: "We would caution against selecting only the evidence from these older studies as a rationale for contemporary mass treatment programmes as this ignores the recent studies that have not shown benefit.The conclusions of the 2015 edition have not changed in this update."
- `PMC:PMC11460046` *(abstract only)*: "coverage exceeded the WHO target of 75% in all sites and across all rounds (78% to 95%)"
  - closest text in source: "RESULTS: Coverage was high across all clusters and rounds, exceeding the WHO target of 75% in all sites and across all rounds (78% to 95%); cluster-level coverage tended to increase over time"
- `PMC:PMC11116563` *(abstract only)*: "in a setting of ongoing Th1 expansion"
  - closest text in source: "In parallel, we noticed robust and increasing Th1 responses in circulation, migration-affected organs, and draining lymph nodes"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/BF00181840`: "more so in children of low socioeconomic status"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s13244-015-0428-7`: "predisposing factors for recurrent worm invasion include previous cholecystectomy or sphincterotomy or even prolonged fasting"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s13244-015-0428-7`: "ascarides traverse the ducts repeatedly, get trapped and die, leading to formation of hepatolithiasis"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s00383-009-2486-8`: "many patients still need surgical intervention"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1002/14651858.CD010599.pub2`: "no difference in ascariasis cure was found in comparisons between single dose albendazole with single doses of either mebendazole or ivermectin"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s13244-015-0428-7`: "conservative, endoscopic, and surgical approach"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC5008633`: "a 'one health' approach to control *Ascaris* infections"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/S0140-6736(25)00766-4`: "community-wide MDA should be considered as an alternative strategy to school-based deworming programmes to improve equity and outcomes in helminth-endemic areas"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC5008633`: "the zoonotic properties of *A. suum* is evident from cross infection studies and transmission under natural settings"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC5008633`: "'one health' approach to control *Ascaris* infections"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 86 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 84 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CHEBI:94807` - called "label is a systematic name, not "nitazoxanide"; see Flagged", "nitazoxanide"

### Terms the ontology service could not be reached for

84 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002017` (2 mentions)
- `HP:0004395` (2 mentions)
- `HP:0001510` (2 mentions)
- `HP:0005214` (2 mentions)
- `HP:0012735` (2 mentions)
- `HP:0002094` (2 mentions)
- `HP:0030828` (2 mentions)
- `HP:0001945` (2 mentions)
- `HP:0030151` (2 mentions)
- `HP:0001733` (2 mentions)
- `HP:0410241` (2 mentions)
- `HP:0001824` (2 mentions)
- `HP:6000143` (3 mentions)
- `HP:0002240` (2 mentions)
- `HP:0001025` (2 mentions)
- `HP:0001903` (2 mentions)
- `HP:0003270` (2 mentions)
- `HP:0002576` (2 mentions)
- `HP:0002580` (2 mentions)
- `HP:0002586` (2 mentions)
- `HP:0001508` (2 mentions)
- `UBERON:0002108` (2 mentions)
- `UBERON:0002115` (2 mentions)
- `UBERON:0002116` (2 mentions)
- `UBERON:0002114` (2 mentions)
- `UBERON:0002048` (2 mentions)
- `UBERON:0002107` (2 mentions)
- `UBERON:0002394` (2 mentions)
- `UBERON:0001174` (2 mentions)
- `UBERON:0007329` (2 mentions)
- `UBERON:0001242` (2 mentions)
- `UBERON:0002110` (2 mentions)
- `UBERON:0002358` (2 mentions)
- `UBERON:0001639` (2 mentions)
- `UBERON:0001153` (3 mentions)
- `UBERON:0001154` (3 mentions)
- `UBERON:0002299` (3 mentions)
- `CL:0000771` (3 mentions)
- `CL:0000160` (3 mentions)
- `CL:0000097` (3 mentions)
- `CL:0000583` (3 mentions)
- `CL:0019046` (3 mentions)
- `CL:0001069` (3 mentions)
- `CL:0002563` (3 mentions)
- `CL:0000546` (4 mentions)
- `GO:0042092` (2 mentions)
- `GO:0048245` (2 mentions)
- `GO:0070254` (2 mentions)
- `GO:0005874` (4 mentions)
- `GO:0046785` (3 mentions)
- `GO:0002437` (2 mentions)
- `NCIT:C47384` (2 mentions)
- `NCIT:C47595` (2 mentions)
- `NCIT:C61796` (2 mentions)
- `NCIT:C75232` (2 mentions)
- `NCIT:C61609` (2 mentions)
- `NCIT:C61892` (2 mentions)
- `NCIT:C47637` (2 mentions)
- `NCIT:C16430` (3 mentions)
- `NCIT:C15266` (3 mentions)
- `CHEBI:16664` (2 mentions)
- `CHEBI:6704` (2 mentions)
- `CHEBI:6078` (2 mentions)
- `CHEBI:8654` (2 mentions)
- `CHEBI:6432` (2 mentions)
- `CHEBI:28568` (2 mentions)
- `CHEBI:78739` (2 mentions)
- `CHEBI:94807` (4 mentions)
- `HP:0001880` (4 mentions)
- `HP:0032064` (1 mention)
- `HP:0032017` (1 mention)
- `UBERON:0000314` (1 mention)
- `UBERON:0004989` (1 mention)
- `UBERON:0004821` (1 mention)
- `UBERON:0001064` (1 mention)
- `GO:0002377` (2 mentions)
- `GO:0002639` (2 mentions)
- `MONDO:0005654` (11 mentions)
- `ICD10WHO:B77` (1 mention)
- `SCTID:2435008` (1 mention)
- `NCIT:C128392` (1 mention)
- `DOID:456` (1 mention)
- `EFO:0007154` (1 mention)
- `GARD:0027724` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002014` (2 mentions)

2 of 86 terms resolved to a current term; the rest could not be looked up either way.