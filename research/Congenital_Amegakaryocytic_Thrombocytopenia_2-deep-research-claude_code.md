---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-07T14:28:10.078773'
end_time: '2026-12-07T14:30:28.679779'
duration_seconds: 138.6
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Amegakaryocytic Thrombocytopenia 2
  mondo_id: MONDO:0957575
  category: Mendelian
  causal_genes: THPO
  omim_id: OMIM:620481
  synonyms: THPO-related congenital amegakaryocytic thrombocytopenia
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
  web_search_requests: 12
  num_turns: 17
  total_cost_usd: 0.7945435000000001
  session_id: ae8b4a40-d2f5-4874-8ecd-81b7709cc377
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 16
  retrieval_calls: 13
  assistant_text_blocks: 2
citation_count: 20
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 21
  not_found: 0
  obsolete: 1
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0061002
    reported_labels:
    - Disease Ontology
    ontology_label: congenital amegakaryocytic thrombocytopenia 2
  labels_variant: 3
  obsolete_terms:
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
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
- **Disease Name:** Congenital Amegakaryocytic Thrombocytopenia 2
- **MONDO ID:** MONDO:0957575 (if available)
- **Causal gene(s):** THPO
- **OMIM:** OMIM:620481
- **Synonyms:** THPO-related congenital amegakaryocytic thrombocytopenia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Amegakaryocytic Thrombocytopenia 2** covering all of the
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

I'm checking the primary literature on THPO-related CAMT2. Next I'll look up the first case report, the promoter variant paper, mouse models and treatment.

**Scope note:** This report covers **congenital amegakaryocytic thrombocytopenia 2 (CAMT2; OMIM 620481)**. It is caused by **biallelic (two-copy) loss-of-function variants in *THPO***, the gene on chromosome 3q27 that encodes thrombopoietin. CAMT1 is a different disease, caused by *MPL* and listed as OMIM 604498. Where this report draws on CAMT1 or general thrombopoietin biology, it says so.

**Limits of this run:** I could not query PubMed, ClinVar, gnomAD, Orphanet or HPO directly, because the command-line requests were blocked. All evidence comes from web searches that returned abstracts, PMC records and database summaries. The MONDO ID (MONDO:0957575) is the one you supplied; I did not verify it. HPO, GO, CL, UBERON and NCIT terms are **suggestions** and their IDs were not checked against the ontologies. I give PMIDs only where a search result showed them. Sections where I found little are marked as such.

---

## 1. Disease Information

**Overview.** NCBI MedGen describes the disease this way: *"Congenital amegakaryocytic thrombocytopenia-2 (CAMT2) is an autosomal recessive disorder characterized by thrombocytopenia with progression to pancytopenia, aplastic anemia, and bone marrow failure."* MedGen also says serum THPO is reduced or inappropriately normal, the marrow is hypocellular with no megakaryocytes, and THPO-receptor (MPL) agonists have restored trilineage blood production ([MedGen 1848998](https://ncbi.nlm.nih.gov/medgen/1848998)).

The Disease Ontology gives a similar definition: *"…has_material_basis_in homozygous mutation in the THPO gene on chromosome 3q27"* ([DOID:0061002](https://disease-ontology.org/term/DOID:0061002)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM | 620481 | [MGI OMIM:620481](https://informatics.jax.org/disease/OMIM:620481); [LOVD #07020](https://databases.lovd.nl/shared/diseases/07020) |
| MONDO | MONDO:0957575 (as supplied; not verified) | — |
| Disease Ontology | DOID:0061002 | [DO](https://disease-ontology.org/term/DOID:0061002) |
| Orphanet | ORPHA:3319 (umbrella entry for CAMT, which lists both *MPL* and *THPO*) | [MedGen C1327915](https://ncbi.nlm.nih.gov/medgen/C1327915?cmd=HTOff) |
| KEGG | H00227 (CAMT; *MPL* for CAMT1, *THPO* for CAMT2) | [KEGG H00227](https://www.kegg.jp/entry/H00227) |
| ICD-10 / ICD-11 / MeSH | No CAMT2-specific code found. The ICD-10 group D69.4 (other primary thrombocytopenia) and the MeSH heading "Thrombocytopenia" are reasonable parent mappings, but I did not verify them. | — |

**Synonyms:** CAMT2; thrombocytopenia, megakaryocytic, congenital, type 2 ([LOVD](https://databases.lovd.nl/shared/diseases/07020)); THPO-related CAMT; familial aplastic anemia due to *THPO* mutation (wording used in [Dasouki 2013, PMID 24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117)).

**Source of evidence:** Almost everything known comes from individual case reports and small family series. About 10 families have been published. There are no registries or cohort studies.

---

## 2. Etiology

- **Cause:** Germline biallelic *THPO* variants that reduce how much thrombopoietin is made, how well it is secreted, or how well it activates MPL. Seo et al. concluded that *"biallelic loss-of-function mutations in THPO cause BMF, which is unresponsive to transplant due to a hematopoietic cell-extrinsic mechanism"* ([PMID 28559357](https://uniprot.org/citations/28559357)).
- **Genetic risk factors:** Being born to two carrier parents. Consanguinity is common in the reported families.
- **Heterozygous carriers:** Carriers can have mild thrombocytopenia. Dasouki et al. called R17C (R38C in full-length numbering) *"a partial loss-of-function allele that causes aplastic anemia when homozygous and mild thrombocytopenia when heterozygous"* ([PMID 24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117)). Carriers of the promoter variant also had mild thrombocytopenia ([Capaci 2023, PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/)).
- **Environmental risk factors, protective factors, gene–environment interactions:** None reported. There are no data in CTD or GWAS resources.

---

## 3. Phenotypes

Frequencies below are qualitative because only about 10 families have been reported.

| Phenotype | Suggested HPO term | Onset / course | Frequency | Source |
|---|---|---|---|---|
| Thrombocytopenia, often severe | HP:0001873 Thrombocytopenia | Neonatal to childhood; Capaci reports onset as late as about age 7 | All patients | [PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/); [Cureus 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11524171/) |
| Absent or reduced bone marrow megakaryocytes | HP:0001882-type term for amegakaryocytosis ("Decreased megakaryocytes"; check ID) | At diagnosis | Defining feature | [MedGen](https://ncbi.nlm.nih.gov/medgen/1848998) |
| Progression to pancytopenia / aplastic anemia | HP:0001876 Pancytopenia; HP:0001915 Aplastic anemia | Childhood, progressive | Frequent; all 5 patients in Seo 2017 | [PMID 28559357](https://uniprot.org/citations/28559357) |
| Hypocellular bone marrow | HP:0005528 Bone marrow hypocellularity | Progressive | Frequent | [MedGen](https://ncbi.nlm.nih.gov/medgen/1848998) |
| Bleeding (mucocutaneous) | HP:0001892 Abnormal bleeding | From infancy | Common; went into remission on romiplostim | [PMID 29191945](https://www.pubmed.gov/29191945/) |
| Recurrent infections (from neutropenia) | HP:0002719 Recurrent infections | With marrow failure | Reported | [PMID 29191945](https://www.pubmed.gov/29191945/) |
| Low or inappropriately normal serum THPO | Lab abnormality (no exact HPO term; "Decreased circulating thrombopoietin" proposed) | — | Characteristic; contrasts with high THPO in CAMT1 | [MedGen](https://ncbi.nlm.nih.gov/medgen/1848998); [PMID 29191945](https://www.pubmed.gov/29191945/) |
| Poor graft function after HSCT | — | After transplant | 4 of 4 transplanted patients in Seo 2017 | [PMID 28559357](https://uniprot.org/citations/28559357) |

No physical malformations have been described. **Quality of life:** patients depend on transfusions and are at risk of bleeding and infection. No published QoL instrument data exist.

---

## 4. Genetic / Molecular Information

- **Gene:** *THPO*, encoding thrombopoietin, a liver-derived cytokine. HGNC:11795 and OMIM gene 600044 are recalled IDs, not retrieved. GeneCards: *"necessary for megakaryocyte proliferation and maturation and for thrombopoiesis"*. The same gene is linked to thrombocythemia 1 (gain of function) and to thrombocytopenia 9 ([GeneCards](https://genecards.org/card/THPO)).

**Reported variants** (all germline and homozygous)

| Variant | Type | Effect | Family / ancestry | Source |
|---|---|---|---|---|
| c.112C>T, p.Arg38Cys (R17C in mature-protein numbering) | Missense | Partial loss of function; 2–3-fold lower support of UT7-TPO cells | Micronesian family | [PMID 24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117) |
| p.Arg99Trp (R99W) | Missense | Loss of function | 2 families | [PMID 28559357](https://uniprot.org/citations/28559357) |
| p.Arg157* (R157X) | Nonsense | Loss of function | 1 family | [PMID 28559357](https://uniprot.org/citations/28559357) |
| p.Arg119Cys (R119C) | Missense | Weaker MPL activation **and** impaired secretion | Italian family, 3 siblings | [PMID 29191945](https://www.pubmed.gov/29191945/) |
| c.-323C>T (reported as c.-324C>T in a 2025 report, probably a transcript-numbering difference) | Promoter, non-coding | Disrupts ETS1 and STAT4 binding, lowering transcription | — | [PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/) |
| About 2.4 kb deletion (chr3:184088108–184090520) covering part of exon 6, the stop codon and the 3′UTR | Structural / CNV | Presumed loss of function | Saudi family | [Cureus 2024, PMC11524171](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11524171/) |

- **Mechanism:** All reported variants are loss of function (hypomorphic or null). There is no dominant-negative evidence.
- **Classification and frequency:** I did not retrieve ClinVar or gnomAD data.
- **Myeloid neoplasm:** One report describes a separate heterozygous *THPO* variant in hereditary thrombocytopenia as a possible predisposition to myeloid neoplasm ([PMC9762605](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9762605/)). Its relevance to CAMT2 is unclear.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. The 2024 deletion is the only structural variant described.

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious cause or trigger is known. Infections are complications of neutropenia, not causes.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic *THPO* variants (missense, nonsense, promoter or deletion) **lead to** little or no functional thrombopoietin. Depending on the variant, this happens through less transcription (the promoter variant, through lost ETS1/STAT4 binding), impaired secretion (R119C) or weaker binding to and activation of MPL (R38C, R99W, R119C). Each of these was shown in vitro ([PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/), [29191945](https://www.pubmed.gov/29191945/), [24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117)).
2. Low circulating THPO **results in** too little MPL signalling. MPL drives the JAK2–STAT5/STAT3, MAPK and PI3K–AKT pathways; their involvement here is inferred from general THPO–MPL biology and was not shown in CAMT2 patients. Patients have low serum THPO.
3. From step 2 the mechanism branches:
   - **3a.** Megakaryocyte progenitors proliferate and mature poorly, which **leads to** amegakaryocytosis and early thrombocytopenia. Mouse support: *Thpo*-/- mice have *">80% decrease in their platelets and megakaryocytes"* ([de Sauvage 1996, J Exp Med 183:651](https://rupress.org/jem/article/183/2/651/25571/Physiological-regulation-of-early-and-late-stages)).
   - **3b.** Quiescent hematopoietic stem cells are lost over time, which **leads to** progressive trilineage marrow failure (aplastic anemia). Mouse support: *Thpo* is critical for maintaining adult quiescent HSCs ([Qian 2007, PMID 18371408](https://lup.lub.lu.se/record/1052048)). The human link is inferred from the clinical course.
4. Because the defect is **extrinsic to blood cells** (the cytokine comes mainly from the liver), donor stem cells after HSCT are also starved of THPO. This **results in** poor graft function ([PMID 28559357](https://uniprot.org/citations/28559357)).
5. Pancytopenia **results in** bleeding, anemia needing transfusion and infections.
6. Giving an MPL agonist (romiplostim) **bypasses** the missing ligand and restores trilineage blood production ([PMID 29191945](https://www.pubmed.gov/29191945/)).

**Key contrast with CAMT1:** In CAMT1 the receptor (MPL) is defective and serum THPO is **high**. In CAMT2 the ligand is defective and serum THPO is **low**.

**Suggested ontology terms**
- GO biological processes: thrombopoietin-mediated signaling pathway (GO:0038163); megakaryocyte differentiation (GO:0030219); platelet formation (GO:0030220); hematopoietic stem cell homeostasis (GO:0061484).
- GO cellular component: extracellular space (GO:0005615), where THPO is secreted.
- CL cell types: hepatocyte (CL:0000182, the main THPO source); megakaryocyte (CL:0000556); megakaryocyte progenitor (CL:0000553); hematopoietic stem cell (CL:0000037); platelet (CL:0000233).
- Omics and single-cell studies: none published for CAMT2.

---

## 7. Anatomical Structures Affected

- **Primary site:** bone marrow (UBERON:0002371) and the blood-forming system.
- **Secondary involvement:** bleeding sites in the skin and mucosa; risk of iron overload from transfusions.
- **Source organ of the defect:** liver (UBERON:0002107). It is the main site of THPO production; the liver itself is structurally normal.
- **Subcellular:** secretory pathway. R119C impairs secretion.
- **Laterality:** not applicable; the disease is systemic.

---

## 8. Temporal Development

- **Onset:** Usually neonatal or in infancy. Onset at about 7 years has been reported ([Cureus 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11524171/)), which may depend on how severe the variant is.
- **Course:** Progressive. Isolated thrombocytopenia evolves into pancytopenia and aplastic anemia during childhood ([PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/)). The disease is lifelong.
- **Remission:** No spontaneous remission has been reported. Remission depends on treatment: romiplostim responses lasted up to 6.5 years ([PMID 29191945](https://www.pubmed.gov/29191945/)).
- **Critical window:** Starting an MPL agonist early, before irreversible stem cell loss or futile HSCT, is likely important. This is inferred, not proven.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive ([MedGen](https://ncbi.nlm.nih.gov/medgen/1848998)). Heterozygous carriers may have mild thrombocytopenia, which is semidominant expression of hypomorphic alleles ([PMID 24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117)).
- **Prevalence:** Unknown. For all CAMT (*MPL* plus *THPO*), the Orphanet-derived MedGen entry says fewer than 100 cases have been reported ([MedGen C1327915](https://ncbi.nlm.nih.gov/medgen/C1327915?cmd=HTOff)). CAMT2 is a small minority of these.
- **Consanguinity and founder effects:** Families were mostly consanguinious. R99W appeared in 2 unrelated families ([PMID 28559357](https://uniprot.org/citations/28559357)), which hints at a recurrent or founder allele; this is unproven.
- **Populations reported:** Micronesian, Italian, Saudi and Indian families, among others.
- **Sex ratio:** Both sexes affected, as expected for autosomal recessive.
- **Not reported:** penetrance studies, anticipation, mosaicism, carrier frequency.

---

## 10. Diagnostics

- **Laboratory:** complete blood count; bone marrow aspirate and biopsy showing few or no megakaryocytes and, later, hypocellularity; **serum THPO by ELISA**, which is low or normal in CAMT2 versus very high in CAMT1 and is the key discriminator.
- **Genetic testing:** an inherited thrombocytopenia or marrow-failure gene panel that includes *THPO* and *MPL*, or exome/genome sequencing. Exome sequencing found the first variants ([PMID 24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117), [28559357](https://uniprot.org/citations/28559357)). Genome sequencing, or CNV/promoter analysis, is needed to find promoter variants ([PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/)) and partial-exon deletions ([Cureus 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11524171/)). Exome-only testing can miss these.
- **Differential diagnosis:**
  - CAMT1 (*MPL*; high THPO)
  - acquired aplastic anemia
  - Fanconi anemia and other inherited marrow-failure syndromes
  - *MECOM*-related and *HOXA11*-related amegakaryocytic thrombocytopenia
  - thrombocytopenia–absent radius (TAR) syndrome
  - immune thrombocytopenia (ITP)
  - *MPIG6B* deficiency
- Kim and Sankaran's commentary discusses screening patients with aplastic anemia for *THPO* variants ([PMC5760854](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5760854/)).
- **Standardized criteria and newborn screening:** none exist.

---

## 11. Outcome / Prognosis

- **Without effective therapy:** progressive marrow failure with risk of death from bleeding or infection. No survival statistics exist.
- **HSCT:** usually fails. All 4 transplanted patients had persistent severe cytopenias, even after repeat transplants from different donors ([PMID 28559357](https://uniprot.org/citations/28559357)).
- **With romiplostim:** sustained trilineage responses, transfusion independence and remission of bleeding and infections for up to 6.5 years ([PMID 29191945](https://www.pubmed.gov/29191945/)). An Indian patient stayed transfusion-free about 2.5 years after diagnosis ([Indian Pediatr Case Rep 2023](https://doaj.org/article/0ee2435a844b403898f6ad3511ad21cb)).
- **Prognostic factors:** genotype (null vs. hypomorphic) and timing of treatment, both inferred. No validated prognostic biomarkers exist.
- **Long-term questions:** myeloid malignancy risk is unknown ([PMC9762605](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9762605/) is a signal from a heterozygous variant only). No QoL data exist.

---

## 12. Treatment

- **First line: romiplostim** (NCIT term suggestion: Romiplostim). This is a peptibody MPL agonist that binds the receptor directly and so does not need the patient's own THPO. Pecci et al. report *"trilineage hematological responses, remission of bleeding and infections, and transfusion independence"* ([PMID 29191945](https://www.pubmed.gov/29191945/)). Seo et al. report response in 2 patients ([PMID 28559357](https://uniprot.org/citations/28559357)).
- **Eltrombopag** (small-molecule MPL agonist): the promoter-variant patient had a significant platelet increase and stable remission of bleeding ([PMID 36226497](https://pubmed.ncbi.nlm.nih.gov/36226497/)). A 2018 review places thrombopoietin receptor agonists as a major treatment for THPO-mutant hereditary thrombocytopenias ([PMID 29956472](https://pubmed.ncbi.nlm.nih.gov/29956472/)).
- **HSCT:** generally ineffective because the defect is extrinsic to blood cells. It should be avoided as first line in confirmed CAMT2. In theory a liver source of THPO would be needed, but this is untested.
- **Supportive care:** platelet and red-cell transfusions, iron chelation if overloaded, infection prophylaxis or treatment, and avoiding antiplatelet drugs.
- **Gene therapy, RNA therapy, pharmacogenomics:** none reported.
- **Clinical trials:** I found no CAMT2-specific trials.
- **Algorithm:** in a child with amegakaryocytic thrombocytopenia or aplastic anemia, measure serum THPO and do genetic testing. If biallelic *THPO* variants are confirmed, start an MPL agonist (romiplostim preferred) and avoid HSCT.

---

## 13. Prevention

- **Primary prevention:** none apart from reproductive options.
- **Counseling:** genetic counseling with a 25% recurrence risk per pregnancy; cascade testing of relatives (carriers may have mild thrombocytopenia); prenatal or preimplantation testing once the familial variants are known.
- **Tertiary prevention:** start an MPL agonist early to prevent bleeding, infection and progression; avoid futile HSCT.
- **Vaccines, public-health measures, environmental measures:** not applicable.

---

## 14. Other Species

- **Naturally occurring disease:** I found no OMIA entry for natural *THPO*-deficiency disease in animals.
- **Orthologs:** *Thpo* exists in the mouse (*Mus musculus*, NCBITaxon:10090) and other vertebrates. NCBI Gene IDs were not retrieved.
- **Conservation:** the THPO–MPL axis is conserved, and the mouse knockout reproduces the human disease (Section 15).
- **Zoonotic potential:** none.

---

## 15. Model Organisms

- ***Thpo*-/- knockout mouse** (gene targeting, Genentech; [de Sauvage 1996, J Exp Med 183:651–656](https://rupress.org/jem/article/183/2/651/25571/Physiological-regulation-of-early-and-late-stages)):
  - more than 80% fewer platelets and megakaryocytes
  - fewer megakaryocyte progenitors and lower megakaryocyte ploidy
  - other blood lineages normal at baseline
  - heterozygotes show a gene-dosage effect, which parallels mild thrombocytopenia in human carriers
- **Stem cell phenotype:** *Thpo* is critical for maintaining adult quiescent HSCs ([Qian 2007, PMID 18371408](https://lup.lub.lu.se/record/1052048)). This models the progression to aplasia.
- **How well the mouse fits the human disease:** it reproduces the thrombocytopenia and amegakaryocytosis well. It reproduces the progression to overt human-type aplastic anemia only partly, since mice remain largely non-pancytopenic at baseline.
- **Cellular models:** the UT7-TPO cell line and HEK293 expression of mutant THPO, used to test variant function ([PMID 24085763](https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117), [29191945](https://www.pubmed.gov/29191945/)).
- **Uses:** variant functional testing and testing MPL-agonist rescue.
- **Not found:** patient-derived iPSC or organoid models.

---

### Key references
- Dasouki MJ et al. *Blood* 2013;122:3440–9. PMID 24085763 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3829117
- Seo A et al. *Blood* 2017;130:875–80. PMID 28559357 — https://uniprot.org/citations/28559357
- Pecci A et al. *EMBO Mol Med* 2018;10:63–75. PMID 29191945 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5760853/
- Kim AR, Sankaran VG. "Thrombopoietin: tickling the HSC's fancy." *EMBO Mol Med* 2018 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5760854/
- Capaci V et al. *Haematologica* 2023;108:1385–93. PMID 36226497 — https://pubmed.ncbi.nlm.nih.gov/36226497/
- Rare *THPO* mutation in a Saudi child. *Cureus* 2024 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11524171/
- Indian Pediatrics Case Reports 2023 — https://doaj.org/article/0ee2435a844b403898f6ad3511ad21cb
- TPO-RAs in hereditary thrombocytopenias, *J Thromb Haemost* 2018. PMID 29956472 — https://pubmed.ncbi.nlm.nih.gov/29956472/
- de Sauvage FJ et al. *J Exp Med* 1996;183:651–6 — https://rupress.org/jem/article/183/2/651/25571/
- Qian H et al. *Cell Stem Cell* 2007. PMID 18371408 — https://lup.lub.lu.se/record/1052048
- MedGen — https://ncbi.nlm.nih.gov/medgen/1848998
- Disease Ontology — https://disease-ontology.org/term/DOID:0061002
- KEGG — https://www.kegg.jp/entry/H00227
- LOVD — https://databases.lovd.nl/shared/diseases/07020
- GeneCards — https://genecards.org/card/THPO

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 3 |
| Terms whose name was checked | 4 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0061002` (6 mentions) - the report calls it "Disease Ontology"; DOID calls it **congenital amegakaryocytic thrombocytopenia 2**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0038163` (1 mention) - the report calls it "GO biological processes: thrombopoietin-mediated signaling pathway"; GO calls it **thrombopoietin-mediated signaling pathway**
- `GO:0005615` (1 mention) - the report calls it "GO cellular component: extracellular space"; GO calls it **obsolete extracellular space**
- `UBERON:0002371` (1 mention) - the report calls it "Primary site:** bone marrow"; UBERON calls it **bone marrow**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.