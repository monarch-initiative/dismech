---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T20:25:00.635573'
end_time: '2026-12-02T20:29:48.466989'
duration_seconds: 287.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Geotrichosis
  mondo_id: MONDO:0005772
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Geotrichum infection; Saprochaete infection; Magnusiomyces infection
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
  num_turns: 17
  total_cost_usd: 1.0517077299999997
  session_id: 7bd3ede1-5266-4d7b-9e4e-5bc001cb175d
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 44
  retrieval_calls: 41
  assistant_text_blocks: 4
citation_count: 31
reference_validation:
  total_references: 51
  verified: 51
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 51
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 23
  not_found: 0
  obsolete: 1
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 5
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0005772
    reported_labels:
    - ID as you supplied it; I could not open MONDO itself to confirm it
    ontology_label: geotrichosis
  - term_id: DOID:2832
    reported_labels:
    - Disease Ontology
    ontology_label: geotrichosis
  - term_id: HP:0012557
    reported_labels:
    - verify
    ontology_label: EEG with centrotemporal focal spike waves
  labels_variant: 3
  obsolete_terms:
  - term_id: HP:0004928
    ontology_label: obsolete Peripheral arterial stenosis
    replaced_by: HP:0004950
  service_unreachable: 5
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Geotrichosis
- **MONDO ID:** MONDO:0005772 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Geotrichum infection; Saprochaete infection; Magnusiomyces infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Geotrichosis** covering all of the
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

Let me try PubMed E-utilities directly.

None of the eight PubMed pages could be read. Each URL returned the same interstitial instead of the citation and abstract.

- **Result for all eight:** HTTP 203 (Non-Authoritative Information), text/html, 249 characters. The body says "Cookies must be enabled for pubmed.ncbi.nlm.nih.gov and reload this page to continue." No article content was returned.
- **URLs read (all blocked the same way):**
  - https://pubmed.ncbi.nlm.nih.gov/34419208/
  - https://pubmed.ncbi.nlm.nih.gov/24102785/
  - https://pubmed.ncbi.nlm.nih.gov/36064299/
  - https://pubmed.ncbi.nlm.nih.gov/33171713/
  - https://pubmed.ncbi.nlm.nih.gov/32020378/
  - https://pubmed.ncbi.nlm.nih.gov/34669454/
  - https://pubmed.ncbi.nlm.nih.gov/32818391/
  - https://pubmed.ncbi.nlm.nih.gov/15815003/

I did not retry or try variant URLs, since this is a permanent block for this fetch tool. Re-sending these same URLs would return the same page.

PMIDs, citations, and abstracts are therefore unknown to me. I did not fill them from memory.

If you need these, the NCBI E-utilities API (efetch with `db=pubmed&rettype=abstract`) would likely return the records without the cookie gate. That would need a direct request from Bash, which I can't make in this session.

I could not retrieve any of the requested PubMed content. All 11 URLs returned the same interstitial page, so I have no PMIDs, citations, or abstracts to report.

Every fetch returned HTTP 203 (Non-Authoritative Information, text/html, 249 characters). The body said "Cookies must be enabled" and asked for cookies to be enabled for pubmed.ncbi.nlm.nih.gov before reloading. This is a cookie gate, not a timeout or a server error, so I did not retry or try variant URLs. Sending these URLs again would most likely return the same page.

URLs attempted, all with the same result:
- https://pubmed.ncbi.nlm.nih.gov/31736883/
- https://pubmed.ncbi.nlm.nih.gov/34930027/
- https://pubmed.ncbi.nlm.nih.gov/17869364/
- https://pubmed.ncbi.nlm.nih.gov/41760338/
- https://pubmed.ncbi.nlm.nih.gov/24696028/
- https://pubmed.ncbi.nlm.nih.gov/20970928/
- https://pubmed.ncbi.nlm.nih.gov/20881343/
- https://pubmed.ncbi.nlm.nih.gov/31365161/
- https://pubmed.ncbi.nlm.nih.gov/?term=Vaux+Saprochaete+clavata+mBio (search (a))
- https://pubmed.ncbi.nlm.nih.gov/?term=Mazzocato+Saprochaete+capitata (search (b))
- https://pubmed.ncbi.nlm.nih.gov/?term=Duran+Graeff+Saprochaete+FungiScope (search (c))

Options for getting the content:
- Retrieve the records through the NCBI E-utilities API (for example, `efetch` with the PMIDs) from a shell, which does not use the cookie-gated web pages. I did not try this because it is a different endpoint from the one you specified.
- Open the URLs in a browser with cookies enabled and paste the abstracts back.

**Scope and interpretation:** This report covers geotrichosis as MONDO:0005772 (ID as you supplied it; I could not open MONDO itself to confirm it). The disease is invasive or superficial infection by arthroconidial yeast-like fungi. These are *Geotrichum candidum* (teleomorph *Galactomyces*) and the clinically more important *Saprochaete/Magnusiomyces* species: *M. capitatus*, formerly *Geotrichum capitatum* or *Blastoschizomyces capitatus*, and *M. clavatus*, formerly *Saprochaete clavata*. **There is no causal human gene.** This is an infectious disease, and the causal agent is the fungus. Host genetics enter only as susceptibility, with one reported case of autosomal-recessive **CARD9** deficiency (PMID 32020378).

**Evidence limits:** PubMed web pages were blocked by a cookie gate, so abstracts came through NCBI E-utilities and the retrieval tool limited verbatim quotes to short fragments. Quotes below are exact but short, and other abstract content is paraphrased and labelled as such. HPO, GO, CL, UBERON, CHEBI and NCIT IDs are my suggestions; I did not look them up in the ontologies. Check them before loading them into the knowledge base.

---

## 1. Disease information

**Overview.** Geotrichosis is a rare opportunistic mycosis. The Disease Ontology (DOID:2832) defines it as an opportunistic mycosis with material basis in *Galactomyces geotrichum* that results in systemic infection in immunocompromised people ([MGI DOID:2832](https://www.informatics.jax.org/disease/DOID:2832)). The modern clinical burden comes mainly from *Magnusiomyces/Saprochaete* species. These cause life-threatening fungaemia and disseminated infection, chiefly in patients with profound neutropenia and haematological cancer (El Zein 2020, PMID 33171713; Mazzocato 2015, PMID 25078793).

**Identifiers**
| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0005772 (as you supplied; not independently confirmed) | — |
| Disease Ontology | DOID:2832 | [MGI](https://www.informatics.jax.org/disease/DOID:2832) |
| ICD-10 / ICD-10-CM | B48.3 Geotrichosis | [AAPC](https://www.aapc.com/codes/icd-10-codes/B48.3), [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/b48-3) |
| MeSH | D005847 "Geotrichosis" | [MGI DOID xrefs](https://www.informatics.jax.org/disease/DOID:2832) |
| UMLS | C0017455 | same source |
| OMIM | none (not a Mendelian disease) | — |
| Orphanet / ICD-11 | not found in this search | — |

**Synonyms:** Geotrichum infection; Saprochaete infection; Magnusiomyces infection; *Blastoschizomyces capitatus* infection; *Dipodascus capitatus* infection (PMID 22031088 title).

**Data source type:** The evidence is aggregated from case reports, case series, multicentre registries (SEIFEM, FungiScope) and outbreak investigations. There are no randomised trials.

## 2. Etiology

**Causal factors (infectious)**
- *Magnusiomyces capitatus* (*Saprochaete capitata*, *Geotrichum capitatum*). Mazzocato 2015 reviewed 104 systemic cases (1977–2013) and concluded: "Saprochaete capitata causes life-threatening infections in neutropenic patients." (PMID 25078793)
- *Magnusiomyces clavatus* (*Saprochaete clavata*). This species causes nosocomial outbreaks (Vaux 2014, PMID 25516620; Menu 2020, PMID 32818391). It is often misidentified as *M. capitatus*, and Desnos-Ollivier 2014 proposed assimilation profiles and MALDI-TOF fingerprints to tell them apart (PMID 24696028).
- *Geotrichum candidum*. Superficial (oral, cutaneous), bronchopulmonary and occasionally disseminated disease (Bonifaz 2010, PMID 20881343; Maulhardt 2026, PMID 41760338). A 2024 review states that *G. candidum* and *G. klebahnii* are the only *Geotrichum* species reported to infect humans ([Springer 2024](https://link.springer.com/article/10.1007/s12281-024-00481-9)).

**Host risk factors**
- **Haematological cancer and neutropenia.** In the 104-case review, the patients had AML (52%), ALL (22%), other haematological cancers (13%) or non-haematological conditions (9%), and 82% were neutropenic (PMID 25078793). In an Italian multicentre study of 35 *G. capitatum* cases, AML was 65.4% of the combined *Trichosporon*/*Geotrichum* cohort (Girmenia 2005, PMID 15815003). Buchta 2019 found that all infected patients were profoundly neutropenic (PMID 31736883).
- **Breakthrough infection on echinocandins.** These organisms are intrinsically resistant to echinocandins. SEIFEM/Fungiscope (90 cases) found infections were often breakthrough infections (Del Principe 2023, PMID 36064299). Stanzani 2019 described disease that was particularly aggressive after prior echinocandin exposure (PMID 31365161).
- **Corticosteroid use for more than 14 days** was associated with mortality (PMID 36064299).
- **Other hosts:**
  - Kidney transplant recipients (PMID 29709266) and liver transplant recipients (PMID 31801448).
  - Aplastic anaemia (PMID 29739053).
  - Intensive-care patients (PMID 23977927) and polytrauma (PMID 26397299).
  - Diabetes: 66.6% of the 12 oral geotrichosis cases in PMID 20881343.
  - HIV, for oral *G. candidum* (PMID 1437044).
  - Burns and trauma, for cutaneous *G. candidum* (PMIDs 32974489, 7742459).
- **Genetic susceptibility.** One patient with a homozygous **CARD9** nonsense variant (p.Q295*) developed invasive *S. capitata* infection (Erman 2020, PMID 32020378). CARD9 (HGNC:16391) signals downstream of Dectin-1. No GWAS or ClinVar susceptibility loci are known.

**Protective factors.** Neutrophil recovery is the main factor associated with survival. It was independently linked to outcome in the 90-case cohort (PMID 36064299). No genetic protective factors are known.

**Gene–environment interaction.** Not studied, apart from the inferred interaction of CARD9 loss-of-function with environmental exposure to the fungus (single case).

## 3. Phenotypes

Frequencies are from the cited series. The HPO IDs are suggestions.

| Phenotype | Suggested HPO | Frequency / notes | Source |
|---|---|---|---|
| Fungaemia (fungal bloodstream infection) | Fungemia HP:0033578 (verify) / Sepsis HP:0100806 | 75% (104 cases); 61% (FungiScope 23); 26/30 (87%) for *S. clavata* | PMIDs 25078793, 28150341, 25516620 |
| Fever unresponsive to antibacterials | Fever HP:0001945 | typical presentation | PMID 33171713 |
| Septic shock | Septic shock (HP term to verify) | predicts mortality | PMID 36064299 |
| Pulmonary infiltrates / pneumonia | Pneumonia HP:0002090 | *S. clavata* in BAL/tracheal aspirates 12/30 (40%) | PMID 25516620 |
| Hepatosplenic lesions (chronic disseminated) | Hepatomegaly HP:0002240; Splenomegaly HP:0001744 | case reports | PMIDs 8870383, 8569813 |
| Skin lesions / rash | Abnormality of the skin HP:0000951 | disseminated paediatric case | PMID 38128321 |
| Endophthalmitis / chorioretinitis | Endophthalmitis HP:0012557 (verify) | case reports | PMIDs 31579116, 35587644 |
| Aortitis | Aortitis HP:0004928 | case report | PMID 32470823 |
| Peritonitis / intra-abdominal infection | Peritonitis HP:0002586 | case report; intra-abdominal subgroup in PMID 34669454 | PMID 37868573 |
| Oral pseudomembranous plaques (*G. candidum*) | Oral candidiasis–like lesions; HP:0000159 (abnormality of oral mucosa, verify) | most of the 12 oral cases | PMID 20881343 |
| Neutropenia (host lab finding) | Neutropenia HP:0001875 | 82% | PMID 25078793 |
| Elevated serum (1,3)-β-D-glucan | (lab) | 65% sensitivity | PMID 34669454 |

**Onset, severity and course.** Onset is acute, usually during chemotherapy-induced aplasia, in children and adults. Disease is severe and progresses quickly.

**Quality of life.** No QoL instrument data exist.

## 4. Genetic / molecular information
- **Causal human genes:** none. The pathogen is the cause.
- **Host susceptibility variant:**
  - Gene: *CARD9* (HGNC:16391).
  - Variant: homozygous p.Q295*, a nonsense, presumed loss-of-function variant.
  - Origin and inheritance: germline, autosomal recessive.
  - Evidence: a single case (PMID 32020378).
  - No ClinVar or ACMG classification specific to this phenotype was retrieved.
- **Pathogen genomics:**
  - Whole-genome sequencing separated *S. clavata* outbreak strains into clades, with clade A accounting for 16/18 outbreak cases (Vaux 2014, PMID 25516620).
  - WGS also linked clinical and environmental isolates in the Marseille outbreak (PMID 32818391).
  - The clade's mitochondrial genomes show unusual programmed translational bypassing (PMIDs 24711422, 25795412).
  - Its ribosomal expansion segments are reduced (PMID 39119893).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

## 5. Environmental information
- **Infectious agents (NCBI Taxonomy IDs not retrieved; verify):** *Magnusiomyces capitatus*, *Magnusiomyces clavatus*, *Geotrichum candidum*.
- **Environmental reservoirs:**
  - Dairy products. *G. candidum* is a cheese adjunct culture, and Pottier 2008 judged the infection risk from dairy use to be negligible (PMID 17869364). Vaux 2014 named dairy as a possible *S. clavata* reservoir (PMID 25516620).
  - Hospital fomites. A suspected blood-product storage and infusion device was implicated in the French multicentre outbreak (PMID 25516620). A dishwasher with a faulty heating system was the source in Marseille (PMID 32818391).
  - Gut colonisation precedes some infections. Buchta 2019 included carriage data for 48 patients (PMID 31736883).
- **Lifestyle:** diabetes and substance use (oral yeasts, PMID 38253731) in superficial disease.

## 6. Mechanism / pathophysiology

**Causal chain**
1. The host is exposed to the fungus: by ingestion (food, dairy, contaminated kitchen equipment), by contaminated medical devices, or by trauma or burns (cutaneous *G. candidum*). This **leads to** mucosal or skin colonisation (PMIDs 25516620, 32818391, 31736883).
2. Cytotoxic chemotherapy causes mucositis and neutropenia, and echinocandin prophylaxis selects for intrinsically resistant arthroconidial yeasts. Together these **result in** translocation through the gut barrier. The translocation step is *inferred* from the clinical setting (PMIDs 36064299, 31365161).
3. When neutrophils (CL:0000775) and Dectin-1/CARD9-mediated innate signalling are absent or impaired, the fungus **is not cleared**. This step is *inferred*; the CARD9 deficiency case is supporting evidence (PMID 32020378).
4. Hyphae and arthroconidia then disseminate through the blood (fungaemia), which **leads to** seeding of lung, liver, spleen, eye, skin and vessels (PMIDs 25078793, 8870383, 31579116, 32470823).
5. The outcome then branches:
   - (a) Systemic inflammatory response **leads to** septic shock and death (day-30 mortality 43–73%).
   - (b) After neutrophil recovery, survivors may develop chronic disseminated (hepatosplenic) disease (PMIDs 36064299, 8569813).

**Detail and evidence**
- **Immune involvement:** innate antifungal immunity, mainly phagocytic killing by neutrophils.
  - Suggested GO terms: GO:0050832 defense response to fungus; GO:0042742; GO:0006909 phagocytosis.
  - Suggested CL terms: neutrophil CL:0000775; macrophage CL:0000235.
  - The CARD9 link is from one human case only.
- **Virulence factors:** studied in vitro, including hydrolases and biofilm (Kaşaltı 2024, PMID 38233642; Ozturk 2026, PMID 41832218). These are in vitro data.
- **Omics:** no host transcriptomic, proteomic, metabolomic, single-cell or CRISPR data were found.

## 7. Anatomical structures

| Site | Suggested UBERON term | Source |
|---|---|---|
| Blood | UBERON:0000178 | PMIDs 25078793, 28150341 |
| Lung | UBERON:0002048 | PMID 25516620 |
| Liver | UBERON:0002107 | PMID 8870383 |
| Spleen | UBERON:0002106 | PMID 8569813 |
| Eye | UBERON:0000970 | PMIDs 31579116, 35587644 |
| Aorta | UBERON:0000947 | PMID 32470823 |
| Peritoneal cavity | UBERON:0001179 | PMID 37868573 |
| Oral mucosa | UBERON:0003729 | PMID 20881343 |
| Skin | UBERON:0002097 | PMIDs 32974489, 38128321 |
| Pleura | UBERON:0000977 | PMID 27284991 |
| Kidney / urinary tract | — | [Turkish case report](https://dergipark.org.tr/tr/download/article-file/409165) |
| Brain (abscess) | — | PMID 9139401 |

- **Tissue and cell level:** tissue invasion by septate hyphae and arthroconidia; abscesses.
- **Subcellular level:** not applicable to the host.
- **Laterality:** not applicable. Disseminated disease is multifocal.

## 8. Temporal development
- **Onset:** acute, during neutropenia, at any age. Paediatric cases are reported (PMIDs 41385157, 37278583, 38128321).
- **Course:** rapidly progressive fungaemia leading to dissemination. Survivors may have chronic hepatosplenic disease after marrow recovery (PMID 8569813).
- **Critical window:** the neutropenic aplasia phase, and receipt of echinocandin prophylaxis or therapy.
- **Remission:** treatment-induced, and dependent on neutrophil recovery (PMID 36064299).

## 9. Inheritance and population
- **Inheritance:** not applicable (infection). The CARD9 susceptibility case was autosomal recessive (PMID 32020378).
- **Incidence and prevalence:** no population incidence figure was retrieved; the condition is rare.
  - Germany and Austria, 2001–2020: 34 bloodstream isolates, *M. clavatus* (24) outnumbering *M. capitatus* (10) (Noster 2022, PMID 34930027).
  - Italian multicentre study: 35 *G. capitatum* infections in haematology (PMID 15815003).
- **Geographic distribution:** most cases are reported from Mediterranean Europe (Italy, France, Spain). Reports also come from the Czech Republic, Slovakia, Turkey, China, Tunisia and the Middle East (PMIDs 31736883, 28409093, 35186415, 24371748, 39155939).
- **Outbreaks:**
  - France, 2011–2012: 30 cases, including 18 cases in 10 facilities over 8 weeks (PMID 25516620). The abstract says the clustering suggested "a common source of contamination".
  - Marseille, 2016–2017: 9 cases (PMID 32818391).
  - A single-centre outbreak in Italy (PMID 31365161).
- **Sex and age:** a structured review of allogeneic transplant recipients on echinocandin prophylaxis reported mostly adult men (search snippet, [MJHID](https://www.mjhid.org/mjhid/article/download/6407/4933/54216)). There is no robust sex ratio.

## 10. Diagnostics
- **Culture and identification:** blood or sterile-site culture, then identification by MALDI-TOF MS or ITS sequencing. Biochemical methods misidentify *S. clavata* versus *M. capitatus* (PMID 24696028; molecular methods also in PMID 29070656). The Lancet ID global guideline (Chen 2021, PMID 34419208) and the ESCMID/ECMM guideline (Arendrup 2014, PMID 24102785) set out the diagnostic algorithms.
- **Antifungal susceptibility testing:** broth microdilution is preferred. Noster 2022 found gradient tests had unacceptably low agreement with microdilution (PMID 34930027).
- **Biomarkers:**
  - (1,3)-β-D-glucan sensitivity was 65% (Forster 2022, PMID 34669454).
  - In the same study no serum was galactomannan-positive, so the authors judged galactomannan unsuitable, contrary to the earlier ESCMID/ECMM guidance.
  - An older series reported galactomannan cross-reactivity (PMID 18945571). Overall, galactomannan is unreliable here.
- **Histopathology:** hyphae and arthroconidia in tissue. Jagirdar 1981 documented *G. candidum* tissue invasion (PMID 7196880).
- **Imaging:** CT of chest and abdomen for pulmonary and hepatosplenic lesions (case-based).
- **Differential diagnosis:** *Trichosporon* spp. (also arthroconidial and echinocandin-resistant; PMID 15815003), *Candida*, *Fusarium*, *Aspergillus*. For oral *G. candidum*, oral candidiasis (PMID 20881343).
- **Screening:** targeted surveillance cultures during outbreaks to predict infection in HCT recipients (Bartalucci 2026, PMID 42042349).
- **Genetic testing:** not applicable, except CARD9 testing in otherwise unexplained invasive disease (PMID 32020378).

## 11. Outcome / prognosis

| Cohort | Mortality | PMID |
|---|---|---|
| *S. capitatum*, 104 cases (review) | crude 60% | 25078793 |
| *G. capitatum*, Italy (35) | 55.7% | 15815003 |
| FungiScope (23 cases) | 65% | 28150341 |
| SEIFEM/Fungiscope (90 cases) | day-30: 43% | 36064299 |
| *S. clavata*, French outbreak | 22 deaths at day 30 among 30 cases | 25516620 |
| *S. clavata*, 6 Czech cases | 4/6 died | 31736883 |
| Geotrichum/Magnusiomyces, 38 cases | 30-day survival: 42% (fungaemia), 43% (intra-abdominal) | 34669454 |

- **Prognostic factors:** septic shock, corticosteroids for more than 14 days, and lack of neutrophil recovery predicted death (PMID 36064299). For *G. candidum*, cancer and haematological malignancy were more common among non-survivors (PMID 41760338).
- **No QoL data** are available.

## 12. Treatment

Suggested NCIT terms are given in brackets; verify them.

- **First-line, per reviews:** amphotericin B, often liposomal (NCIT "Liposomal Amphotericin B"), with or without flucytosine. Alternatives are voriconazole or high-dose azoles.
  - El Zein 2020 (PMID 33171713, paraphrased): *Saprochaete* spp. are intrinsically resistant to echinocandins and highly resistant to fluconazole. Amphotericin B ± flucytosine is suggested for initial therapy.
  - Voriconazole had the lowest MICs (PMID 34930027) and was the most frequent first-line drug in FungiScope (PMID 28150341).
  - Arendrup 2014 and Chen 2021 contain formal recommendations (PMIDs 24102785, 34419208). Chen 2021 notes that most recommendations rest on expert opinion and in vitro data.
- **Avoid echinocandins and fluconazole:**
  - Durán Graeff 2017: "Echinocandins are not an option for these infections." (PMID 28150341)
  - Stanzani 2019 found fluconazole MICs of 8 mg/L and elevated echinocandin MICs (PMID 31365161).
  - Multidrug-resistant isolates have been reported (PMID 20492528).
- **Combination therapy:** used in 58% of cases in the 104-case review, mostly amphotericin B plus an azole (PMID 25078793). Caspofungin plus voriconazole is reported (PMID 18399909).
- **Adjuncts:**
  - Catheter removal and source control (PMID 33171713).
  - Measures to speed neutrophil recovery, such as G-CSF.
  - Granulocyte transfusion (Pasqualone 2022, PMID 36185191).
  - Surgery for focal disease, such as aortitis (PMID 32470823).
- **Investigational:** manogepix (fosmanogepix active moiety) has in vitro activity against infrequent yeasts in SENTRY 2017–2022 (PMID 38205999). No NCT trials specific to geotrichosis were found.
- **Superficial *G. candidum*:** oral disease is managed like oral candidiasis (PMID 20881343). Cutaneous disease is treated with amphotericin B followed by voriconazole (PMID 17325948).
- **Pharmacogenomics:** CYP2C19 affects voriconazole exposure. I did not retrieve a CPIC source for this.
- **Gene, cell and RNA therapies:** not applicable.

## 13. Prevention
- **Primary prevention (infection control):** outbreak investigations implicated hospital kitchen equipment and dishwashers (PMID 32818391) and blood-product devices (PMID 25516620). Measures include proper thermal disinfection of dishware, device control, and food hygiene for neutropenic patients. Spruijtenburg 2026 reviews preventive measures for rare-yeast outbreaks (PMID 42184894).
- **Antifungal stewardship:** be aware that echinocandin prophylaxis selects for breakthrough infection (PMIDs 36064299, 31365161).
- **Secondary prevention:** surveillance cultures during outbreaks (PMID 42042349).
- **Vaccines:** none.
- **Genetic counselling:** only relevant for CARD9-deficient families.

## 14. Other species
- **Horses:** *G. candidum* grew from 18/64 horses (28.1%) with dermatomycosis, and 8 healed after disinfectant treatment (Figueredo 2011, PMID 20970928). A generalised fungal dermatitis case in a horse is also reported ([Animals 2020](https://doi.org/10.3390/ani10050871)).
- **Dogs:**
  - Disseminated geotrichosis with lung nodules (Lincoln & Adcock 1990, [Deakin record](https://dro.deakin.edu.au/articles/journal_contribution/DISSEMINATED_GEOTRICHOSIS_IN_A_DOG/24482146)).
  - Intestinal geotrichosis cured with ketoconazole ([Turk J Vet Anim Sci 2010](https://journals.tubitak.gov.tr/veterinary/vol34/iss5/11)).
- **Pigs:** tonsillitis (PMID 21217055).
- **Waterfowl:** esophageal mycosis (PMID 33570102).
- **Zoonotic potential:** none documented. The fungus comes from environmental and food sources and does not pass between animals and people.
- **OMIA:** not applicable (no Mendelian animal entry).

## 15. Model organisms
- I found no established mouse, *Galleria mellonella* or cell-line infection model specific to *M. capitatus* or *M. clavatus*; the search returned only *Candida* models.
- Existing experimental work is limited to in vitro virulence and susceptibility studies (PMIDs 38233642, 41832218) and pathogen genomics (PMIDs 25516620, 30975801).
- **Research gap:** a neutropenic murine model or a *G. mellonella* model would be needed to study pathogenesis. MGI and IMPC have no relevant host models.

---

**Key sources**
- PubMed (via NCBI E-utilities): PMIDs 34419208, 24102785, 36064299, 33171713, 32020378, 34669454, 32818391, 15815003, 31736883, 34930027, 17869364, 24696028, 20970928, 20881343, 31365161, 41760338, 25516620, 25078793, 28150341.
- Web: [El Zein 2020, Pathogens](https://mdpi.com/2076-0817/9/11/922/htm); [Menu 2020, EID](https://wwwnc.cdc.gov/eid/article/26/9/20-0341_article); [Santé publique France](https://www.santepubliquefrance.fr/en/node/11388); [Springer 2024 geotrichosis review](https://link.springer.com/article/10.1007/s12281-024-00481-9); [MGI DOID:2832](https://www.informatics.jax.org/disease/DOID:2832); [AAPC B48.3](https://www.aapc.com/codes/icd-10-codes/B48.3).
- PMIDs cited only from PubMed result titles (abstract not read): 29709266, 31801448, 29739053, 23977927, 26397299, 1437044, 32974489, 7742459, 8870383, 8569813, 38128321, 31579116, 35587644, 32470823, 37868573, 27284991, 9139401, 22031088, 18945571, 7196880, 29070656, 20492528, 18399909, 36185191, 38205999, 17325948, 42042349, 42184894, 41385157, 37278583, 28409093, 35186415, 24371748, 39155939, 38233642, 41832218, 39119893, 24711422, 25795412, 30975801, 21217055, 33570102, 38253731. Statements I attach to these PMIDs come from titles or search-page summaries, not from abstracts.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 51 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 51 |
| On topic | 13 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 6 |
| Terms whose name was checked | 11 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005772` (2 mentions) - the report calls it "ID as you supplied it; I could not open MONDO itself to confirm it"; MONDO calls it **geotrichosis**
- `DOID:2832` (9 mentions) - the report calls it "Disease Ontology"; DOID calls it **geotrichosis**
- `HP:0012557` (1 mention) - the report calls it "verify"; HP calls it **EEG with centrotemporal focal spike waves**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0004928` (obsolete Peripheral arterial stenosis) (1 mention) - replaced by `HP:0004950`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000159` (1 mention) - the report calls it "abnormality of oral mucosa, verify"; HP calls it **Abnormal lip morphology**, and lists "Abnormality of the lip" among its other names
- `UBERON:0003729` (1 mention) - the report calls it "Oral mucosa"; UBERON calls it **mouth mucosa**, and lists "oral mucosa" among its other names
- `UBERON:0002097` (1 mention) - the report calls it "Skin"; UBERON calls it **skin of body**, and lists "skin" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:16391` - called "CARD9", "Gene: *CARD9"

### Terms the ontology service could not be reached for

5 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002586` (1 mention)
- `CL:0000775` (2 mentions)
- `UBERON:0002048` (1 mention)
- `UBERON:0002106` (1 mention)
- `UBERON:0000970` (1 mention)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002240` (1 mention)
- `HP:0000159` (1 mention)
- `UBERON:0002107` (1 mention)