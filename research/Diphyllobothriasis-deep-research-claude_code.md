---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-29T05:56:13.200115'
end_time: '2026-11-29T06:00:31.761614'
duration_seconds: 258.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Diphyllobothriasis
  mondo_id: MONDO:0015260
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Diphyllobothrium disease or disorder; Diphyllobothrium infectious disease;
    Bothriocephalosis; Diphyllobothrium caused disease or disorder; Diphyllobothrium
    infection; fish tapeworm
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
  num_turns: 14
  total_cost_usd: 1.09932803
  session_id: 4789ef4a-ca1e-4585-b26d-397391a7c21e
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 24
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 7
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:30016246
  - PMID:28780153
  quotes_not_checkable: 1
  relevance_assessed: 18
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0015260
    reported_labels:
    - MONDO
    ontology_label: diphyllobothriasis
  - term_id: DOID:10075
    reported_labels:
    - Disease Ontology
    ontology_label: diphyllobothriasis
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Diphyllobothriasis
- **MONDO ID:** MONDO:0015260 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Diphyllobothrium disease or disorder; Diphyllobothrium infectious disease; Bothriocephalosis; Diphyllobothrium caused disease or disorder; Diphyllobothrium infection; fish tapeworm
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Diphyllobothriasis** covering all of the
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

I'm collecting sources (PubMed, CDC DPDx, the major reviews) for the diphyllobothriasis report, then I'll write it.

# Diphyllobothriasis (MONDO:0015260): research report

**Scope and interpretation:** Diphyllobothriasis is an intestinal infection caused by broad, or fish, tapeworms. It is not a genetic disease, and no human causal gene is recorded, which matches the "not recorded" fields in the template. The genetic sections therefore say "not applicable" rather than speculate. The disease covers intestinal infection with adult diphyllobothriid cestodes. The main species are *Dibothriocephalus latus* (formerly *Diphyllobothrium latum*), *Dibothriocephalus nihonkaiensis/nihonkaiense* and *Adenocephalus pacificus*. Infection with the larval stage (sparganosis, *Spirometra*) is a separate disease and is excluded.

**Method limits:**
- **Ontology IDs:** I could not run ontology lookups (HPO, GO, CL, UBERON, CHEBI, NCIT, NCBI Taxon) in this session. Where those vocabularies are requested, I give term **labels only**, and the IDs need to be mapped later.
- **PMIDs:** Every PMID below was retrieved through PubMed E-utilities or shown on the source page.
- **Bookshelf:** The NCBI Bookshelf StatPearls chapter (NBK540971) could not be retrieved because of a CAPTCHA.

---

## 1. Disease information

**Overview.** Diphyllobothriasis (also spelled diphyllobothriosis) is a fish-borne zoonotic infection of the small intestine. It is acquired by eating raw, undercooked or lightly processed fish that contain plerocercoid larvae.
- A major review calls it "the most important fish-borne zoonosis caused by a cestode parasite". The same review estimates up to 20 million people are infected worldwide and notes "D. latum and D. nihonkaiense being the most important pathogens" (Scholz et al., 2009, *Clin Microbiol Rev*, **PMID 19136438**; https://pmc.ncbi.nlm.nih.gov/articles/PMC2620636/).
- A 2019 update says it "is usually not a life-threatening disease" and describes the causative tapeworms as "predominantly large-bodied parasites of wildlife capable of infecting humans" (Scholz, Kuchta & Brabec, 2019, **PMID 31341771**).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0015260 | GARD mapping (https://rarediseases.info.nih.gov/assets/singles/942.json) |
| Orphanet | ORPHA:128 | GARD mapping, same record |
| ICD-10 | B70.0 Diphyllobothriasis. B70.1 (sparganosis) is excluded | https://www.unboundmedicine.com/icd/view/ICD-10-CM/896416/all/B70_0___Diphyllobothriasis; https://gesund.bund.de/en/icd-code-suche/b70-0 |
| MeSH | D004169, tree number C01.610.335.190.304 | https://meshb.nlm.nih.gov/record/ui?ui=D004169 |
| Disease Ontology | DOID:10075 | https://disease-ontology.org/term/DOID:10075 |
| GARD | 942 | as above |
| UMLS | C0012561 | DO cross-references |
| KEGG DISEASE | H01085 | https://www.kegg.jp/entry/H01085 |
| OMIM | none (not a Mendelian disorder) | not applicable |
| ICD-11 | not retrieved in this session | — |

**Synonyms:** fish tapeworm infection; broad tapeworm infection; bothriocephalosis; diphyllobothriosis; *Diphyllobothrium* infection; dibothriocephaliasis (species-specific, e.g. "*D. nihonkaiense* diphyllobothriasis").

**Nature of the data:** The information here is aggregated disease-level knowledge from reviews, CDC and DPDx pages, and case series. One example of a case series is the 958 laboratory-confirmed cestode cases from Japan (Ikuno et al., 2018, **PMID 30016246**). None of it comes from EHR-level data.

## 2. Etiology

**Causal factors (infectious).** The cause is intestinal infection with adult diphyllobothriid tapeworms (class Cestoda, order Diphyllobothriidea).
- **Species pathogenic to humans (CDC DPDx, https://www.cdc.gov/dpdx/diphyllobothriasis/index.html):** *Dibothriocephalus latus* (= *Diphyllobothrium latum*), *D. nihonkaiense*, *D. dendriticus*, *Diphyllobothrium stemmacephalum*, *Diphyllobothrium balaenopterae* (= *Diplogonoporus balaenopterae*) and *Adenocephalus pacificus* (= *D. pacificum*). DPDx adds that "Sporadic case reports exist involving several other diphyllobothriid species."
- **Taxonomy:** A molecular phylogeny "resurrected genus Dibothriocephalus" for *D. latum*, *D. nihonkaiense* and *D. dendriticum*. It also found that "Diplogonoporus is determined to be the junior synonym of Diphyllobothrium" (Waeschenbach et al., 2017, **PMID 28780153**).
- **Number of species:** Scholz et al. (2009) list up to 14 valid species that can infect humans (**PMID 19136438**).

**Risk factors (environmental and behavioral).** All risk is exposure-driven.
- **Diet:** The main risk is eating raw or undercooked fish (sushi, sashimi, ceviche, carpaccio, cold-smoked or lightly salted fish).
  - Brazil: "All patients who became infected ate raw fish in sushi or sashimi" (Sampaio et al., 2005, **PMID 16318703**).
  - Japan: "12 of 15 patients replied that they had eaten dishes containing raw salmon, such as sushi and sashimi" (Ikuno et al., 2018, **PMID 30016246**).
- **Fish sources:**
  - *D. latus*: freshwater perch and pike (DPDx).
  - *D. nihonkaiense*: Pacific salmon, namely "cherry salmon (Oncorhynchus masou), chum salmon (O. keta), and pink salmon (O. gorbuscha)" (Ikuno et al., 2018).
  - *A. pacificus*: marine fish in Peru, e.g. jurel (*Trachurus murphyi*) eaten as ceviche (Jimenez et al., 2012, **PMID 22987655**).
- **Geography and trade:** Living in circumpolar lake regions, Pacific coastal South America or the Japanese and Russian Far East raises risk. So does importing chilled, never-frozen salmon into non-endemic countries (Kuchta et al., 2017, **PMID 28098540**). Robert-Gangneux et al. (2019) discuss "an emerging concern in western countries" (**PMID 31498709**).
- **Occupation and culture:** Fishermen and cooks who taste fish dishes during preparation, such as gefilte fish, are traditional risk groups (Scholz 2009 review; detailed data not retrieved).
- **Season:** In Japan "a predominance of cases during March–July" coincides with the salmon fishing season (Ikuno 2018).

**Host factors that raise the risk of B12-deficient disease:** Pre-existing gastric atrophy or low B12 reserves. The only *A. pacificus* patient with megaloblastic anemia was a 66-year-old with diabetes and gastric atrophy (Jimenez 2012, **PMID 22987655**).

**Genetic risk and protective factors:** No germline susceptibility loci, GWAS hits or modifier genes are reported. This is not applicable and I found no data.

**Environmental protective factors:**
- Cooking fish to an internal temperature of ≥63 °C (145 °F).
- Freezing at −20 °C for 7 days, or at −35 °C until solid and then storing for 15 h.
- CDC states that "salting, smoking, or pickling fish does not kill the parasite" (https://www.cdc.gov/diphyllobothrium/about/index.html).
- For salmon, "cooked at 55°C or frozen at either −8°C for 12 hours or −10°C for 6 hours" kills plerocercoids (Ikuno 2018).

**Gene-environment interactions:** None described. One interaction of note is host-acquired, not genetic: the anemia phenotype depends on an existing low B12 or gastric (intrinsic factor) reserve combined with the worm's B12 uptake (Jimenez 2012; see §6).

## 3. Phenotypes

The infection is mostly asymptomatic or mild.
- "Most infections are asymptomatic but gastrointestinal symptoms may occur in some patients" (DPDx).
- **Japan, *D. nihonkaiense*, n = 78 reporting symptoms (Ikuno 2018, PMID 30016246):** "29 (37.1%) were asymptomatic"; "Light diarrhea occurred in 28 (34.0%) patients; abdominal pain in 18 (22.0%) patients; abdominal discomfort in 4 (4.9%)"; "constipation, vomiting, and weight loss in 1 patient each". "Most patients noticed they expelled strobilae when they defecated."
- **Peru, *A. pacificus*, n = 18 (Jimenez 2012, PMID 22987655):** "fatigue and mild abdominal pain (12 of 18, 66.6%)"; "constipation and diarrhea in 44% (8 of 18)"; "weight loss (3 of 18, 16%), and loss of appetite (2 of 18, 11%)".

| Phenotype | Type | Frequency | Severity / course | Suggested HPO label |
|---|---|---|---|---|
| Passage of proglottids or strobila in stool | sign, often the presenting complaint | most patients (Japan) | episodic | (no exact HPO term; consider "Abnormal stool composition") |
| Asymptomatic carriage | — | ~37% (Japan) | — | — |
| Diarrhea (mild) | symptom | 34% (Japan); 44% constipation or diarrhea (Peru) | mild, intermittent | Diarrhea |
| Abdominal pain / discomfort | symptom | 22% + 4.9% (Japan); 67% (Peru, with fatigue) | mild | Abdominal pain |
| Fatigue | symptom | ~67% (Peru) | mild | Fatigue |
| Constipation | symptom | rare (Japan) | mild | Constipation |
| Weight loss | symptom | 1/78 (Japan); 16% (Peru) | mild | Weight loss |
| Anorexia | symptom | 11% (Peru) | mild | Anorexia |
| Vomiting | symptom | rare | mild | Vomiting |
| Low serum vitamin B12 | lab | ">50% of D. latum carriers" (cited in Jimenez 2012) | variable | Decreased circulating cobalamin concentration (label to verify) |
| Megaloblastic anemia | lab / sign | "2–3% of persons harboring a D. latum tapeworm"; rare with *A. pacificus* (1/20) | can be severe; progressive with long infection | Megaloblastic anemia |
| Neurological signs of B12 deficiency (e.g. paresthesia, subacute combined degeneration) | sign | rare; frequency not retrieved | severe if present | Paresthesia (sourcing limited) |
| Cholecystitis / cholangitis from migrating proglottids | complication | rare (DPDx) | acute | Cholecystitis; Cholangitis |
| Intestinal obstruction | complication | "Rarely, massive infections" (DPDx) | acute, severe | Intestinal obstruction |
| Appendicitis-like presentation | complication | case report (Sharma 2018, **PMID 29915635**) | acute | Appendicitis |

**Onset and age:** Any age. In Japan ages ranged "from 2 years to >90 years, but most patients… in the 20–60-year age range" (Ikuno 2018).

**Quality of life:** No EQ-5D or SF-36 studies were found. The main documented burden is psychological distress at expelling the worm, plus the mild GI symptoms; this is qualitative only.

## 4. Genetic and molecular information (host)

- **Causal genes:** none. This is an infectious disease.
- **Pathogenic variants, ClinVar, gnomAD data:** not applicable.
- **Modifier genes:** none reported.
- **Epigenetic changes:** none reported.
- **Chromosomal abnormalities:** none.

**Parasite molecular markers (diagnostic, not host genetics):**
- Mitochondrial *cox1* sequencing is used for species identification. In China, "The phylogenetic analysis based on the nucleotide sequences of cytochrome c oxidase subunit 1 gene… confirmed that the 4 cases were D. nihonkaiense infection" (Chinese case series, PMC article; exact PMID not retrieved).
- DPDx states that "PCR on DNA extracted from concentrated eggs or proglottids… is usually necessary for species-level identification."

## 5. Environmental information

- **Toxins, radiation, pollution:** none relevant.
- **Lifestyle:** Eating raw fish, including the globalized sushi and sashimi trade, is the decisive factor (see §2).
- **Infectious agents:**

| Agent | Main fish source | Distribution (DPDx unless noted) |
|---|---|---|
| *Dibothriocephalus latus* | freshwater perch, pike, burbot | "most common in circumpolar regions" (Scandinavia, Baltic, Russia, North America; also the Alpine lakes and South American lakes per Scholz 2009) |
| *D. nihonkaiense* | Pacific salmon | "endemic to the northern Pacific Ocean"; exported via chilled salmon (Kuchta 2017: "plerocercoids in the musculature of wild pink salmon" from Alaska, **PMID 28098540**) |
| *D. dendriticus* | various fish | holarctic; natural host "particularly gulls" |
| *Adenocephalus pacificus* | marine fish | Pacific coast of South America; natural hosts are pinnipeds |
| *Diphyllobothrium balaenopterae* | marine fish | 32 of 958 Japanese cestode cases (Ikuno 2018); natural host is whales |
| *D. stemmacephalum* | marine fish | sporadic; natural host is dolphins |

NCBI Taxon IDs were not retrieved in this session.

## 6. Mechanism and pathophysiology

**Ordered causal chain**

1. A person eats raw, undercooked, cold-smoked or marinated fish that contains viable plerocercoid larvae. This **leads to** the larvae being delivered to the gut. The plerocercoid is "the infectious stage for the definitive host" (DPDx).
2. Gastric and bile-salt stimuli activate the larva, which **results in** excystation and attachment of the scolex. The scolex attaches by its bothria (sucking grooves) to the small-intestinal mucosa, mainly the ileum and jejunum. The trigger details are inferred from general cestode biology and were not retrieved for this species.
3. Strobilization and growth **lead to** an adult worm of 2–15 m with 2,000–5,000 proglottids. The worm makes "up to 1,000,000 eggs per day per worm", and "eggs appear in the feces 5 to 6 weeks after infection" (DPDx). The infection can persist "up to 25 years" (DPDx).
4. From here the course branches:
   - **4a. Mechanical and luminal effects.** The large worm mass and possible mild local mucosal irritation **lead to** diarrhea, abdominal pain or discomfort, and fatigue (Ikuno 2018; Jimenez 2012). That this works through mild mucosal irritation is inferred; mucosal pathology is minimal and poorly documented.
     - In rare massive infections the worm mass **results in** intestinal obstruction (DPDx).
     - Detached proglottids that migrate abnormally **result in** cholecystitis or cholangitis (DPDx), or an appendicitis-like illness (PMID 29915635).
   - **4b. Vitamin B12 competition (mostly *D. latus*).** The worm, often anchored in the proximal small bowel, takes up dietary cobalamin. Reports say the worm "absorbs approximately 80% of dietary vitamin B12" (Sharma 2018, **PMID 29915635**, quoting earlier literature). This was shown experimentally in the 1950s:
     - in vitro uptake of B12 by *D. latum* and its blockage by intrinsic factor (Brante & Ernberg, 1957, **PMID 13495354**);
     - uptake of Co-60-labelled B12 by the worm (Nyberg, 1958, **PMID 13537928**);
     - reduced absorption in carriers, shown by lower urinary excretion of radio-B12 (Nyberg et al., 1958, *NEJM*, **PMID 13566452**).
     
     A case report also proposes that the parasite dissociates the B12–intrinsic factor complex, which **leads to** less B12 reaching ileal cubam receptors (secondary source; PMID not retrieved). Reduced host absorption **leads to** low serum B12, which occurs in more than 50% of carriers. Over months to years, combined with poor host reserves such as gastric atrophy, this **results in** impaired DNA synthesis in erythroid precursors. That in turn **results in** megaloblastic anemia, which occurs in 2–3% (Jimenez 2012, **PMID 22987655**). Rare neurological deficits follow from the B12 deficiency.
     - The size of the B12 effect varies by species. "Unlike D. latum, infection with D. pacificum is seldom associated with megaloblastic anemia" (Jimenez 2012). For *D. nihonkaiense*, Ikuno 2018 gives no B12 frequency, and anemia seems uncommon (inferred).
5. Eggs shed in feces reach fresh or brackish water. There they embryonate in 18–20 days and release coracidia, which **leads to** infection of copepods (procercoid), then small fish (plerocercoid), then predatory or paratenic fish. Human or animal consumption of those fish **closes** the transmission loop (DPDx).

**Checklist detail**

- **Molecular pathways and biochemistry:** The key pathway is cobalamin absorption, involving intrinsic factor (GIF), cubilin–amnionless (CUBN/AMN) uptake in the ileum, and transcobalamin. The cobalamin-dependent enzymes methionine synthase (MTR) and methylmalonyl-CoA mutase (MMUT) are affected downstream. The worm itself does not act on host genes; the involvement of these genes is an inference from B12 physiology, not from parasite-specific studies.
  - Suggested GO process labels: "cobalamin transport", "cobalamin metabolic process", "erythrocyte differentiation", "DNA replication".
- **Chemical entities (CHEBI labels):** cyanocobalamin or hydroxocobalamin; praziquantel; niclosamide; folate; methylmalonic acid and homocysteine (as markers).
- **Immune involvement:** Responses are modest. Eosinophilia is inconsistent; no retrieved data quantify it. No immunopathology is described in the retrieved sources.
- **Cell types (CL labels):** small-intestinal enterocytes (attachment site); ileal enterocytes (B12 uptake); erythroblasts / megaloblasts (anemia); possibly eosinophils.
- **Tissue damage:** minimal mucosal damage; mechanical obstruction or migration in rare cases.
- **Omics, single-cell, CRISPR work in humans:** none found. Parasite genomes and mitogenomes exist (Scholz 2019 review, **PMID 31341771**, discusses recent progress), but host-response omics have not been reported.

## 7. Anatomical structures affected (UBERON labels)

- **Primary:** small intestine (ileum, jejunum).
- **Secondary:**
  - gallbladder and bile ducts (proglottid migration);
  - appendix;
  - bone marrow (megaloblastic hematopoiesis);
  - peripheral nerves and spinal cord dorsal and lateral columns (B12 neuropathy, rare);
  - blood.
- **Body systems:** digestive (primary); hematopoietic and nervous (secondary).
- **Subcellular (GO cellular component labels):** the brush border of the intestinal lumen is the relevant host interface. Cellular and subcellular pathology is not characterized.
- **Lateralization:** not applicable.
- The worm may also be seen incidentally at colonoscopy (Kubo et al., 2022, **PMID 35032634**).

## 8. Temporal development

- **Onset:** Eggs appear 5–6 weeks after infection (DPDx). Onset is insidious, and many patients notice the infection only when strobila pass.
- **Course:** Chronic and stable. The worm can persist up to 25 years.
  - Spontaneous expulsion happens: 7 of 20 patients (35%) in Peru (Jimenez 2012).
  - Megaloblastic anemia is a late consequence of long-standing *D. latus* infection.
- **Stages:** No formal staging exists. A practical sequence is prepatent (<5–6 weeks), patent and asymptomatic or GI-symptomatic, then the B12-deficient or complicated phase.
- **Remission:** Treatment cures the infection when the scolex is expelled. Spontaneous elimination is also possible.
- **Critical window for intervention:** Treat before B12 stores are depleted. Elderly patients and those with gastric atrophy are especially vulnerable (Jimenez 2012).

## 9. Inheritance and population

- **Inheritance pattern, penetrance, founder effects and related genetic items:** not applicable (acquired infection).
- **Burden:** Up to about 20 million people are infected worldwide (Scholz 2009, **PMID 19136438**). This is an old global estimate.
- **Japan:** *D. nihonkaiense* accounted for 825 of 958 cestode cases (86.1%) in 2001–2016, about 52 cases a year, reported from 40 of 47 prefectures. It is "the most frequently occurring foodborne parasitic infection in Japan", and "cases… are expected to rise" (Ikuno 2018, **PMID 30016246**).
- **Peru:** *A. pacificus* "prevalence may reach 2% in some coastal communities" (Jimenez 2012).
- **Emergence elsewhere:** imported or salmon-linked cases in Brazil (PMID 16318703), Europe and New Zealand (Ikuno 2018), and the USA (raw sushi case report, Ando et al., 2021, **PMID 33844646**). Galán-Puchades (2020) also commented on emergence in *The Lancet* (**PMID 32919507**).
- **Sex ratio:** 61% male and 37% female in Japan (n = 139) (Ikuno 2018). In Peru, 13 of 20 patients were women (Jimenez 2012). The pattern appears exposure-driven.
- **Age:** mostly adults aged 20–60 (Japan); mean 25 years, range 3–66 (Peru).
- **Prevalence per 100,000 and GBD estimates:** none retrieved. Diphyllobothriasis is not a separate GBD cause.

## 10. Diagnostics

- **Stool microscopy (key test).** Eggs are "oval or ellipsoidal and range in size from 55 to 75 µm by 40 to 50 µm". "There is an operculum at one end that can be inconspicuous, and at the opposite (abopercular) end is a small knob." Eggs are passed unembryonated (DPDx). More than one sample may be needed (CDC).
- **Examining expelled proglottids or strobila:** Proglottids are wider than long and have a central rosette-shaped uterus (DPDx morphology). Genus-level identification from eggs is "difficult due to overlap" (DPDx).
- **Molecular identification:** PCR and sequencing of *cox1* or other markers from eggs or proglottids "is usually necessary for species-level identification" (DPDx).
- **Hematology and biochemistry:**
  - complete blood count with MCV, and peripheral smear for macrocytosis and hypersegmented neutrophils;
  - serum B12, with methylmalonic acid and homocysteine if borderline;
  - folate.
  LOINC codes were not retrieved.
- **Endoscopy and imaging:** Incidental worms are found on colonoscopy (PMID 35032634) or capsule endoscopy. Contrast studies (e.g. Gastrografin) have been used diagnostically and therapeutically in Japan (Ikuno 2018).
- **Genetic testing of the host:** not applicable (no WES, WGS, panels, CMA or karyotype role).
- **Serology:** no established routine serology.
- **Differential diagnosis:**
  - *Taenia saginata* or *T. solium*: proglottids longer than wide, lateral genital pore, non-operculate radially striated eggs;
  - *Spirometra* (sparganosis, larval tissue disease);
  - *Hymenolepis*;
  - other causes of megaloblastic anemia: pernicious anemia, folate deficiency, malabsorption;
  - trematode eggs that are operculate (*Paragonimus*, *Fasciola*), distinguished by size and morphology.
- **Screening:** No population screening exists. Stool examination of exposed people in endemic foci is the practical option.

## 11. Outcome and prognosis

- **Mortality:** negligible. It is "usually not a life-threatening disease" (Scholz 2019, **PMID 31341771**).
- **Morbidity:** Mild GI symptoms. B12-deficiency anemia occurs in a minority of *D. latus* carriers, and neurological sequelae are rare.
- **Complications:** obstruction, cholangitis or cholecystitis, appendicitis-like presentations (DPDx; PMID 29915635).
- **Recovery:** Excellent with treatment. Anemia corrects with B12 replacement and deworming.
- **Prognostic factors:** infection duration, parasite species (*D. latus* is worse for B12), host gastric atrophy, age, and low baseline B12 (Jimenez 2012).
- **Survival statistics and QoL instruments:** none published, so these are not applicable.

## 12. Treatment

| Intervention | Regimen | Evidence and notes | NCIT label |
|---|---|---|---|
| **Praziquantel** (first line) | 5–10 mg/kg orally, single dose, adults and children; take with liquids during a meal | CDC clinical care (https://www.cdc.gov/diphyllobothrium/hcp/clinical-care/index.html). "Praziquantel is recommended as the first-choice anthelminthic drug" (Ikuno 2018). A 20 mg/kg dose plus a magnesium citrate purge has been used for *D. nihonkaiense*. Not FDA-approved for this indication; safety under 4 years not established | Praziquantel |
| **Niclosamide** (alternative) | 2 g orally once for adults; 50 mg/kg (max 2 g) once for children | CDC. Not available for human use in the USA. "Fourteen patients received treatment with niclosamide and all were cured" (Jimenez 2012) | Niclosamide |
| Older or adjunct options | bithionol, paromomycin; Gastrografin (amidotrizoate) contrast for worm expulsion | Ikuno 2018 (Japan, older cases) | Amidotrizoate |
| **Vitamin B12 replacement** | parenteral or oral cobalamin when deficiency or megaloblastic anemia is present | Merck Manual; CDC | Cyanocobalamin / Vitamin B12 supplementation |

- **Mechanisms of action:**
  - Praziquantel disrupts calcium homeostasis in the worm tegument, causing spastic paralysis and tegumental damage. The parasite TRPM channel target is established in schistosomes; I did not retrieve the primary literature for it here.
  - Niclosamide uncouples oxidative phosphorylation in the worm. General pharmacology; no primary source retrieved.
- **Confirming cure:** Look for the expelled scolex; "if not detected, observe for 2–3 more months" (Ikuno 2018). Repeat stool examination about 1 month after treatment.
- **Pharmacogenomics:** No disease-specific data. Praziquantel is metabolized by CYP enzymes, and strong inducers such as rifampin reduce its levels (general pharmacology, not retrieved here).
- **Advanced therapies (gene, cell, RNA, immunotherapy):** not applicable.
- **Clinical trials:** No NCT-registered trials for diphyllobothriasis were identified in this session.
- **Surgery:** only for complications such as obstruction or biliary disease (case-level evidence).

## 13. Prevention

- **Primary prevention (CDC/FDA):**
  - Cook fish to ≥63 °C (145 °F).
  - Or freeze it: −20 °C for 7 days; or −35 °C until solid and stored at −35 °C for 15 h; or −35 °C until solid and stored at −20 °C for 24 h.
  - "Salting, smoking, or pickling fish does not kill the parasite" (https://www.cdc.gov/diphyllobothrium/about/index.html).
- **For salmon:** heating to 55 °C, or freezing at −8 °C for 12 h or −10 °C for 6 h. "The most effective prevention method… is to avoid the consumption of raw and undercooked Pacific salmon" (Ikuno 2018).
- **Public health:**
  - sewage treatment, to stop eggs reaching lakes;
  - regulation of the fish supply chain, i.e. requirements to freeze fish intended for raw consumption;
  - health education in endemic and sushi-consuming populations (Scholz 2009; Kuchta 2017).
- **Vaccines:** none.
- **Chemoprophylaxis:** none.
- **Genetic counseling:** not applicable.
- **Secondary prevention:** stool examination of symptomatic people with risk exposure, and B12 monitoring in chronic carriers.
- **Tertiary prevention:** B12 repletion to prevent hematological and neurological sequelae.

## 14. Other species and natural disease

- **Definitive hosts:** "other carnivorous, fish-eating mammals and a few birds" (DPDx).
  - *D. latus*: bears, foxes, dogs, cats and humans.
  - *D. dendriticus*: gulls and other piscivorous birds.
  - *A. pacificus*: pinnipeds, i.e. sea lions and fur seals.
  - *D. balaenopterae* and *D. stemmacephalum*: cetaceans.
  
  Wildlife is the main reservoir (Scholz 2019, **PMID 31341771**).
- **Intermediate hosts:**
  - first: copepods; for *D. nihonkaiense*, "probably brackish zooplanktonic copepods" (Ikuno 2018);
  - second or paratenic: fish.
- **Zoonotic potential:** high. This is a classic fish-borne zoonosis. Humans are accidental or incidental definitive hosts for the marine species. Waeschenbach et al. describe "multiple routes to human infection" (PMID 28780153).
- **Veterinary relevance:** Dogs and cats fed raw fish can carry the infection and shed eggs, with minor clinical significance.
- **Plerocercoid infection of fish:** affects fish quality and the fishery economy (Scholz 2019).
- **OMIA entries, breed predispositions (VBO) and orthologous host genes:** not applicable.
- **NCBI Taxon IDs:** not retrieved in this session.

## 15. Model organisms

- **No genetic models.** Host genetic models are not relevant (no knockouts or transgenics; MGI, IMPC and similar resources do not apply).
- **Experimental infection systems (historic and laboratory):**
  - golden hamsters and other rodents for adult worm development;
  - copepods and fish for maintaining the larval stages;
  - in vitro worm cultures for B12 uptake studies (Brante & Ernberg, 1957, PMID 13495354; Nyberg, 1958, PMID 13537928).
  
  The rodent hamster model is reported in the literature, but no primary PMID was retrieved this session.
- **Recapitulation:** Rodent models reproduce adult development and egg production. They poorly reproduce the human B12-deficiency anemia and the decades-long persistence.
- **Applications:** testing anthelmintics, studying life-cycle biology, B12 competition, and species identification.

---

### Key references (PMIDs retrieved)

- 19136438: Scholz T et al. *Clin Microbiol Rev* 2009, "Update on the human broad tapeworm (genus Diphyllobothrium), including clinical relevance."
- 31341771: Scholz T, Kuchta R, Brabec J. *Int J Parasitol Parasites Wildl* 2019, "Broad tapeworms (Diphyllobothriidae), parasites of wildlife and humans."
- 28780153: Waeschenbach A et al. *Int J Parasitol* 2017, "The catholic taste of broad tapeworms – multiple routes to human infection."
- 30016246: Ikuno H et al. *Emerg Infect Dis* 2018, "Epidemiology of Diphyllobothrium nihonkaiense Diphyllobothriasis, Japan, 2001–2016."
- 22987655: Jimenez JA et al. *Am J Trop Med Hyg* 2012, "Diphyllobothrium pacificum infection is seldom associated with megaloblastic anemia."
- 28098540: Kuchta R et al. *Emerg Infect Dis* 2017, "D. nihonkaiense tapeworm larvae in salmon from North America."
- 16318703: Sampaio JL et al. *Emerg Infect Dis* 2005, "Diphyllobothriasis, Brazil."
- 31498709: Robert-Gangneux F et al. *Expert Rev Anti Infect Ther* 2019, "Dibothriocephalus nihonkaiensis: an emerging concern in western countries?"
- 29915635: Sharma K et al. *Gastroenterology Res* 2018, "D. latum mimicking subacute appendicitis."
- 13495354: Brante G, Ernberg T, 1957, "In vitro uptake of vitamin B12 by D. latum and its blockage by intrinsic factor."
- 13537928: Nyberg W, 1958, "Uptake and distribution of Co60-labeled vitamin B12 by D. latum."
- 13566452: Nyberg W et al. *N Engl J Med* 1958, "Urinary excretion of radiovitamin B12 in carriers of D. latum."
- 35032634: Kubo K et al. *Clin Gastroenterol Hepatol* 2022, colonoscopic detection.
- 33844646: Ando Y et al. *Am J Trop Med Hyg* 2021, "Diphyllobothriasis from eating sushi."
- 32919507: Galán-Puchades MT. *Lancet* 2020, "Human diphyllobothriasis."

### Web sources

- [CDC DPDx – Diphyllobothriasis](https://www.cdc.gov/dpdx/diphyllobothriasis/index.html)
- [CDC – About Diphyllobothrium](https://www.cdc.gov/diphyllobothrium/about/index.html)
- [CDC – Clinical Care](https://www.cdc.gov/diphyllobothrium/hcp/clinical-care/index.html)
- [Scholz 2009, PMC2620636](https://pmc.ncbi.nlm.nih.gov/articles/PMC2620636/)
- [Ikuno 2018, PMC6056094](https://pmc.ncbi.nlm.nih.gov/articles/PMC6056094/)
- [Jimenez 2012, PMC3516266](https://pmc.ncbi.nlm.nih.gov/articles/PMC3516266/)
- [MeSH D004169](https://meshb.nlm.nih.gov/record/ui?ui=D004169)
- [Disease Ontology DOID:10075](https://disease-ontology.org/term/DOID:10075)
- [GARD 942](https://rarediseases.info.nih.gov/assets/singles/942.json)
- [ICD-10 B70.0](https://www.unboundmedicine.com/icd/view/ICD-10-CM/896416/all/B70_0___Diphyllobothriasis)
- [KEGG H01085](https://www.kegg.jp/entry/H01085)
- [Merck Manual](https://www.merckmanuals.com/professional/infectious-diseases/cestodes-tapeworms/diphyllobothriasis-fish-tapeworm-infection)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 18 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30016246` *(abstract only)*: "12 of 15 patients replied that they had eaten dishes containing raw salmon, such as sushi and sashimi"
  - closest text in source: "Because of increased salmon trade, increased tourism in Japan, and lack of awareness of the risks associated with eating raw fish, cases of D"
- `PMID:30016246` *(abstract only)*: "cases… are expected to rise"
  - closest text in source: "nihonkaiense diphyllobothriasis are expected to rise"
- `PMID:28780153` *(abstract only)*: "multiple routes to human infection"
  - closest text in source: "The broad host spectrum and the frequency with which switching between major host groups appears to have occurred, may hold the answer as to why accidental human infection occurred multiple times across the phylogeny of diphyllobothriideans"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:31498709`: "an emerging concern in western countries"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0015260` (2 mentions) - the report calls it "MONDO"; MONDO calls it **diphyllobothriasis**
- `DOID:10075` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **diphyllobothriasis**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.