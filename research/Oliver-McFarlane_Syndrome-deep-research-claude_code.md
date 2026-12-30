---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:29:07.973742'
end_time: '2026-12-03T15:33:58.633771'
duration_seconds: 290.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Oliver-McFarlane Syndrome
  mondo_id: MONDO:0010152
  category: Mendelian
  causal_genes: PNPLA6
  omim_id: OMIM:275400
  synonyms: long eyelashes-intellectual disability syndrome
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
  total_cost_usd: 0.9068603399999998
  session_id: 31c4ea59-05ab-46e6-80fc-c1d56cf8eaf6
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 37
  retrieval_calls: 34
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 20
  on_topic: 12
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
  - term_id: MONDO:0010152
    reported_labels:
    - MONDO
    ontology_label: trichomegaly-retina pigmentary degeneration-dwarfism syndrome
  - term_id: DOID:0111271
    reported_labels:
    - Disease Ontology
    ontology_label: Oliver-McFarlane syndrome
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Oliver-McFarlane Syndrome
- **MONDO ID:** MONDO:0010152 (if available)
- **Causal gene(s):** PNPLA6
- **OMIM:** OMIM:275400
- **Synonyms:** long eyelashes-intellectual disability syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Oliver-McFarlane Syndrome** covering all of the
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

Bash is blocked; I'll use WebSearch.

Searching is done; I'm now writing the report from the sources I retrieved (PubMed and GeneReviews pages were blocked, so I relied on Europe PMC, an OMIM mirror, and full-text copies).

# Oliver-McFarlane Syndrome (OMCS): Disease Characteristics Report

**How this report was built.** It covers MONDO:0010152 / OMIM #275400, Oliver-McFarlane syndrome. The disease is caused by **biallelic (mostly compound heterozygous) pathogenic variants in *PNPLA6*** (OMIM *603197, chromosome 19p13.2). *PNPLA6* encodes neuropathy target esterase (NTE). NCBI PubMed, PMC, GeneReviews and the Orphanet pages returned bot-check pages, so I could not read them. Abstract facts therefore come from the Europe PMC API, an OMIM mirror, publisher and repository copies, and search-engine snippets. Quoted text is verbatim only where marked as a quote. Ontology terms are given as **labels only**: I did not retrieve HPO, GO, CL, UBERON or NCIT IDs in this session, so they need to be mapped and checked before loading. Sections with no retrievable data say so.

---

## 1. Disease Information

**Overview.** OMIM summarises Hufnagel et al. 2015 (PMID 25480986). OMCS is "a rare congenital disorder characterized by trichomegaly, severe chorioretinal atrophy, and multiple pituitary hormone deficiencies" (GH, gonadotropins, TSH). OMIM also states that it is "caused by compound heterozygous mutation in the PNPLA6 (603197) gene on chromosome 19p13," and that "Laurence-Moon syndrome (LNMS; 245800) is an allelic disorder with overlapping features" ([OMIM 275400 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/275400)).

OMCS is one of five named *PNPLA6* disorders in GeneReviews "PNPLA6 Disorders" (NBK247161; PMID 25299038). The other four are Boucher-Neuhäuser syndrome, Gordon Holmes syndrome, Laurence-Moon syndrome and spastic paraplegia type 39 (SPG39). GeneReviews describes them as a continuum of overlapping clusters, and lists OMCS features as trichomegaly, chorioretinal dystrophy, short stature, intellectual disability and hypopituitarism ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK247161/), via search snippet).

**Identifiers**
| System | ID | Source |
|---|---|---|
| OMIM | #275400 (phenotype); gene *603197 | OMIM mirror |
| MONDO | MONDO:0010152 | GARD record ([rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/5266.json)) |
| Orphanet | ORPHA:3363 | OMIM mirror; GARD |
| SNOMED CT | 719944006 | OMIM mirror |
| Disease Ontology | DOID:0111271 | OMIM mirror |
| ICD-10 / ICD-11 / MeSH | Not retrieved. Q87.2 belongs to "Oliver syndrome", a **different** disorder, and should not be used. | search result |

**Synonyms** (OMIM, GARD, Global Genes): trichomegaly with mental retardation, dwarfism, and pigmentary degeneration of retina; long eyelashes with mental retardation; long eyelashes–intellectual disability syndrome; trichomegaly–retina pigmentary degeneration–dwarfism syndrome; chorioretinopathy–pituitary dysfunction (CPD) syndrome (Haimi & Gershoni-Baruch 2005, Am J Med Genet 138A:268) ([Global Genes](https://globalgenes.org/disorder/trichomegaly-retina-pigmentary-degeneration-dwarfism-syndrome/)).

**Data provenance.** The knowledge is aggregated from case reports and small case series, plus one systematic review and cohort study (Liu et al. 2024, PMID 38735647). No EHR or registry data were found.

---

## 2. Etiology

- **Cause.** The disease is monogenic and autosomal recessive, caused by biallelic *PNPLA6* loss-of-function variants (OMIM). Hufnagel et al. 2015 (PMID 25480986; J Med Genet 52:85-94) found eight *PNPLA6* mutations in six families with OMCS or Laurence-Moon syndrome. Kmoch et al. 2015 (Nat Commun 6:5614, doi:10.1038/ncomms6614, PMC4356490) independently linked *PNPLA6* to retinal degeneration in seven families, including Leber congenital amaurosis and OMCS ([Nature Commun](https://www.nature.com/articles/ncomms6614)). McGill's press coverage called it the first gene associated with OMS ([McGill](https://healthenews.mcgill.ca/genetic-discovery-about-childhood-blindness/)).
- **Genetic risk factors.** The only established risk factors are the causal variants. Disease severity tracks residual NTE activity: Liu et al. 2024 reported "a striking inverse relationship between NTE activity and the presence of retinopathy and endocrinopathy" (PMID 38735647; [ESTHER abstract](https://bioweb.supagro.inrae.fr/ESTHER/paper/Liu_2024_Brain__)).
- **Environmental risk factors.** None are known to cause OMCS. NTE is the molecular target of organophosphate-induced delayed neuropathy (OPIDN) (Richardson et al. 2020, PMID 32518884). In mice, loss of NTE has been linked to organophosphate sensitivity and hyperactivity (Winrow et al. 2003, "Loss of neuropathy target esterase in mice links organophosphate exposure to hyperactivity"; title only retrieved). Organophosphate exposure might therefore plausibly worsen disease in people with reduced NTE, but this is **inferred, not shown in patients**.
- **Protective factors and gene–environment interactions.** None documented.

---

## 3. Phenotypes

**Frequencies.** The best aggregate data come from the 2025 literature review in Xiao et al. (PMID 41321566, Front Genet, 36 published OMCS cases) ([PMC12659862](https://pmc.ncbi.nlm.nih.gov/articles/PMC12659862/)). Sonmez et al. 2008 noted that across 12 earlier cases, the only consistent features were trichomegaly, chorioretinopathy, and prenatal and postnatal growth restriction (OMIM).

| Phenotype (suggested HPO label) | Type | Frequency | Onset / course | Source |
|---|---|---|---|---|
| Chorioretinal dystrophy / chorioretinal atrophy; pigmentary retinopathy; nyctalopia | sign / symptom | 36/36 (100%) | usually first 5 years; progressive | Xiao 2025; OMIM |
| Trichomegaly (long eyelashes); long or bushy eyebrows | sign | 35/36 (97%) | congenital | Xiao 2025 |
| Abnormal scalp hair: sparse hair, alopecia, blond hair | sign | 26/36 (72%) | childhood, progressive alopecia | Xiao 2025; OMIM |
| Delayed skeletal maturation | sign / imaging | 27/36 (75%) | childhood | Xiao 2025 |
| Growth hormone deficiency; short stature | lab / sign | 25/36 (69%) | may be present at birth | Xiao 2025; OMIM |
| Hypogonadotropic hypogonadism; micropenis; cryptorchidism | lab / sign | 24/36 (67%) | congenital in about half; nearly all by puberty | Xiao 2025; OMIM |
| Central hypothyroidism (TSH deficiency) | lab | 16/36 (44%) | may be present at birth | Xiao 2025 |
| Neurological involvement: ataxia, spastic paraplegia, axonal peripheral neuropathy, cerebellar atrophy | sign | 21/36 (58%); about half in OMIM's summary | later childhood to adulthood; progressive | Xiao 2025; OMIM |
| Intellectual disability | behavioural | variable; IQ 89 in one case | — | OMIM (Patton 1986) |
| Neonatal hypoglycemia | lab | case report | neonatal | OMIM (Sonmez 2008) |
| Nystagmus; strabismus | sign | case reports | childhood | OMIM; Makuloluwa |
| Small anterior pituitary or pituitary atrophy; empty sella; white-matter lesions | imaging | case reports | — | OMIM; Xiao 2025 |
| Choroidal neovascularization | sign | 1 case | age 10 | [Makuloluwa et al. (UCL eprint)](https://discovery.ucl.ac.uk/id/eprint/10104700/) |
| Secondary adrenal insufficiency | lab | 1 sibling pair, new feature | — | Du et al. 2026, PMID 41846525 |
| Insulin resistance | lab | 1 report | — | Qiu et al. 2026, PMID 42057947 (title only) |
| Obesity, gynecomastia | sign | case reports | adolescence | OMIM (Patton 1986) |

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36) have been reported. Case reports describe:
- progressive visual loss, including legal blindness in some patients;
- loss of walking, with one patient "wheelchair dependent and incontinent at 13" (Sonmez 2008, as summarised in OMIM);
- infertility (Moshe et al. 2026, PMID 42299415).

---

## 4. Genetic and Molecular Information

**Gene.** *PNPLA6* (patatin-like phospholipase domain containing 6), also called NTE, at 19p13.2 (OMIM 603197). The HGNC ID and RefSeq transcript were not retrieved; nomenclature below follows the source papers.

**Variants reported in OMCS** (all missense unless stated; none confirmed in ClinVar in this session):
| Variant | Context | Source |
|---|---|---|
| c.3241G>A p.(Gly1081Arg) + c.3461G>A p.(Arg1154His) | compound het; both in the patatin-like (NEST) catalytic domain; ACMG likely pathogenic | Xiao 2025, PMID 41321566 |
| c.3334G>A p.(Ala1112Thr) + c.3547C>T p.(Arg1183Trp) | compound het, confirmed in trans | Makuloluwa et al. (UCL eprint 10104700) |
| p.Ser997Leu + p.Gly1123Arg | compound het, sibling pair | Du 2026, PMID 41846525 |
| OMIM allelic variants .0013–.0016 | compound het in 6 patients from 5 families | Hufnagel 2015, PMID 25480986 (exact notation not retrieved) |

p.Arg1183Trp in the **homozygous** state caused isolated cerebellar ataxia without retinal or endocrine disease (Alawadhi et al. 2026, PMID 42147656). The same allele occurs compound heterozygous in an OMCS patient, which fits the activity-dosage model below.

- **Classification and functional data.** Liu et al. 2024 measured "esterase activity of 46 disease-associated and 20 common variants" and reclassified "36 variants as pathogenic and 10 variants as likely pathogenic," which gives a functional assay for VUS (PMID 38735647).
- **Variant counts.** A 2025 paper reports HGMD lists 109 pathogenic *PNPLA6* variants (search snippet).
- **Domains.** Disease mutations cluster in the C-terminal phospholipid esterase domain (Synofzik et al. 2014, PMID 24355708).
- **Variant class and mechanism.** Mostly missense, with nonsense and splice variants also reported (e.g. c.2704-18C>G). The mechanism is **loss of function / hypomorphic**. Patient fibroblasts had significantly reduced NTE activity, and in zebrafish, wild-type human *PNPLA6* mRNA rescued the pnpla6 morphant phenotype but mutant mRNAs did not (Hufnagel 2015).
- **Origin.** Germline.
- **Allele frequency.** Not retrieved from gnomAD in this session.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None established. One early case (Delleman 1975) was attributed to partial trisomy 13 before molecular diagnosis was available (OMIM). This is historical and probably a misattribution.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. The only relevant exposure biology is organophosphate inhibition of NTE, which causes OPIDN (PMID 32518884). Avoiding organophosphates in patients is a reasonable but **unvalidated** precaution.

---

## 6. Mechanism and Pathophysiology

### Causal chain
1. **Biallelic hypomorphic or null *PNPLA6* variants** (germline, in trans) **lead to** reduced NTE phospholipase/esterase activity. This is demonstrated in patient fibroblasts (PMID 25480986) and in a 66-variant assay (PMID 38735647).
2. **Reduced NTE activity results in** impaired deacylation of phosphatidylcholine (PC) to glycerophosphocholine. NTE "plays a critical role in phosphatidylcholine metabolism" (2021 Front Neurol review, via snippet). Loss of SWS/PNPLA6 in flies and mice "increases both lipids" (Sunderhaus 2019, PMID 31780887). Mutant *Drosophila* also showed elevated lysophosphatidylcholine and lysophosphatidic acid (Kmoch 2015).
3. **Disturbed membrane phospholipid homeostasis in high-demand cells leads to** cell degeneration. This is inferred in humans and shown in models:
   - **3a. Retina.** NTE localises mainly to the inner-segment plasma membrane of photoreceptors, and *sws* mutant flies show photoreceptor death (Kmoch 2015). Photoreceptor and RPE/choroidal degeneration then **results in** chorioretinal dystrophy, nyctalopia and visual loss.
   - **3b. Pituitary and hypothalamus.** *PNPLA6* is expressed during mouse pituitary development, and variants that abolish NTE activity cause combined pituitary hormone deficiency (Vishnopolska et al. 2026, PMID 42327344). Pituitary hypoplasia or dysfunction **results in** GH, gonadotropin and TSH (and occasionally ACTH) deficiency, which in turn **leads to** short stature, hypogonadism and delayed bone age. Untreated congenital hypothyroidism and GH deficiency may **lead to** intellectual impairment (OMIM). Whether the primary site is pituitary or hypothalamic is not settled.
   - **3c. Neurons (cerebellar Purkinje cells, long corticospinal and peripheral axons).** Neurodegeneration **results in** ataxia, spastic paraplegia and axonal neuropathy. Patient brain histology showed cerebellar degeneration (Hufnagel 2015), and conditional CNS knockout of NTE in mice causes vacuolation and degeneration of large neurons in the hippocampus, thalamus and cerebellum (PMID 32518884).
   - **3d. Hair follicle.** Trichomegaly and sparse scalp hair arise by an **unknown mechanism**.
4. **Dosage determines the branch.** The lowest NTE activity gives the full OMCS / Laurence-Moon picture (retinopathy + endocrinopathy ± neurodegeneration). Higher residual activity gives SPG39 or isolated ataxia. Liu 2024 calls this "a continuous spectrum of pleiotropic phenotypes defined by an NTE genotype:activity:phenotype relationship," and an allelic mouse series showed "a similar NTE threshold for retinopathy."

### Checklist detail
- **Pathways.** Glycerophospholipid metabolism (PC catabolism). No signalling cascade has been implicated.
- **Protein dysfunction.** Loss of catalytic serine-esterase function in the patatin domain. Aggregation or gain of function has not been reported.
- **Immune involvement and omics.** None reported. No single-cell, spatial, omics or CRISPR screen data are specific to OMCS.
- **Suggested GO BP labels:** phosphatidylcholine catabolic process; lysophospholipase activity (MF); phospholipid metabolic process; neuron projection maintenance; retina homeostasis; pituitary gland development; placenta development.
- **Suggested CL labels:** retinal rod cell; retinal cone cell; retinal pigment epithelial cell; Purkinje cell; somatotroph; gonadotroph; thyrotroph; motor neuron; hair follicle cell.

---

## 7. Anatomical Structures Affected

- **Primary:** retina and choroid (bilateral, symmetric chorioretinal atrophy); anterior pituitary and possibly hypothalamus; eyelash and eyebrow hair follicles; scalp hair.
- **Secondary:** gonads and genitalia (hypogonadism, micropenis, cryptorchidism, infertility); skeleton (short stature, delayed bone age); cerebellum, spinal cord tracts and peripheral nerves; brain white matter.
- **Systems:** visual, endocrine, nervous, integumentary and reproductive.
- **Subcellular:** NTE is a membrane-associated esterase at the photoreceptor inner-segment plasma membrane (Kmoch 2015). An endoplasmic reticulum location is commonly cited but was **not retrieved** here.
- **Suggested UBERON labels:** retina; choroid; retinal pigmented epithelium; adenohypophysis; hypothalamus; eyelash; eyebrow; cerebellum; peripheral nerve; testis.
- **Laterality:** bilateral. Choroidal neovascularization may be asymmetric (Makuloluwa).

---

## 8. Temporal Development

- **Onset is congenital or in infancy.** Low birth weight and neonatal hypoglycemia with micropenis have been reported, and thyroid and GH abnormalities may be present at birth. Chorioretinal atrophy is typically seen in the first 5 years (OMIM).
- **Progression is chronic and lifelong.**
  - The retina degenerates progressively; a 13-year follow-up showed "progressive retinochoroidopathy" and new pituitary deficiencies (PMID 41321566).
  - Neurological signs often appear later. In one case, ataxia, cerebellar atrophy and axonal neuropathy were noted at age 37 (Patton 1986, per OMIM).
  - Alopecia progresses (Sampson 1989).
- **Remission:** none.
- **Critical periods:**
  - infancy, to treat GH and thyroid deficiency early and prevent intellectual impairment and profound short stature (inferred from OMIM);
  - puberty, for sex-steroid induction;
  - fertility planning (PMID 42299415).
- **Formal stages:** none defined.

---

## 9. Inheritance and Population

- **Inheritance is autosomal recessive.** Haimi & Gershoni-Baruch (2005) described affected siblings born to first-cousin parents (OMIM). Most published patients are compound heterozygous.
- **Prevalence:** unknown; ultra-rare. A 2019 manuscript counted "15 reported cases ... worldwide" (Makuloluwa), and Xiao et al. 2025 reviewed 36 published OMCS cases. Liu 2024 aggregated 95 previously reported individuals with any *PNPLA6* disorder plus 23 new patients.
- **Penetrance and expressivity.**
  - Penetrance appears complete for biallelic severe-hypomorphic genotypes.
  - Expressivity varies, including within a sibship (PMID 41846525). Hufnagel 2015 noted "remarkable heterogeneity" of hair and neurological findings.
- **Not reported:** anticipation, germline mosaicism, founder alleles and carrier frequency (gnomAD not queried).
- **Consanguinity:** relevant in some families, including Arab and Emirati families.
- **Geography:** reported in European, Arab, Chinese, Japanese and other populations; no geographic clustering.
- **Sex ratio:** males and females are both affected. Kondoh 2003 counted 5 males and 2 females among early cases (OMIM).

---

## 10. Diagnostics

- **Clinical criteria.** There are no consensus criteria. GeneReviews: diagnosis is established when a proband with suggestive findings has "biallelic PNPLA6 pathogenic variants in trans configuration," and a single VUS does not confirm or exclude it ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK247161/)). The suggestive triad is trichomegaly + chorioretinal dystrophy + pituitary hormone deficiency.
- **Laboratory tests:**
  - GH stimulation testing and IGF-1;
  - LH, FSH and sex steroids (low LH and testosterone reported);
  - free T4 and TSH (central hypothyroidism);
  - cortisol and ACTH (adrenal insufficiency reported);
  - glucose in neonates.
- **Imaging:**
  - fundus imaging, OCT and fundus autofluorescence;
  - brain and pituitary MRI (small pituitary, empty sella, cerebellar atrophy, white-matter lesions);
  - bone age X-ray.
- **Electrophysiology:**
  - full-field ERG (retinal dystrophy);
  - nerve conduction studies (axonal sensory or sensorimotor neuropathy; absent sensory responses per OMIM synopsis).
- **Genetic testing:**
  - Exome sequencing or a retinal-dystrophy / hypopituitarism panel containing *PNPLA6* is the usual route; WES identified variants in most recent reports.
  - Parental testing confirms phase.
  - Deep-intronic variants such as c.2704-18C>G suggest that genome sequencing and RNA studies may help in unsolved cases (inferred).
  - CMA, karyotype, FISH, mtDNA and repeat testing are not indicated.
- **Functional biomarker.** An NTE esterase activity assay classifies variants and correlates with phenotype, and Liu 2024 proposed NTE as a trial biomarker (PMID 38735647).
- **Differential diagnosis:**
  - Laurence-Moon syndrome (allelic);
  - Boucher-Neuhäuser and Gordon Holmes syndromes (later-onset ataxia + HH ± chorioretinopathy; PMID 24355708);
  - SPG39;
  - choroideremia–hypopituitarism (a contiguous X-linked deletion, distinguished by Sonmez 2008);
  - Bardet-Biedl syndrome;
  - PHARC and PCARP (retinopathy + ataxia; PMID 38891946);
  - acquired trichomegaly from drugs.
- **Screening:** no newborn or population screening. Cascade carrier testing is possible in families.

---

## 11. Outcome and Prognosis

- **Survival:** no data. Patients survive into adulthood, with follow-up reported to ages 24, 37 and beyond (OMIM).
- **Morbidity:**
  - progressive visual loss;
  - short stature if GH is untreated (one female treated with GH reached 153 cm; Sampson 1989);
  - infertility or azoospermia (PMID 42299415);
  - progressive gait disorder in about half of patients, sometimes leading to wheelchair dependence.
- **Complications:** choroidal neovascularization; hypoglycemia; adrenal crisis risk if ACTH deficiency is missed (inferred).
- **Prognostic factors:** lower residual NTE activity predicts retinopathy and endocrinopathy (PMID 38735647). No validated prognostic biomarker exists.
- **QoL measures:** none published.

---

## 12. Treatment

No disease-modifying therapy exists, and there are no OMCS-specific trials. A ClinicalTrials.gov search was not possible in this session. Management is supportive:

| Intervention (suggested NCIT label) | Evidence |
|---|---|
| Recombinant growth hormone (somatropin) | GH treatment helped final height (Sampson 1989); both siblings responded to rhGH (PMID 41846525) |
| Levothyroxine | given for central hypothyroidism (Sonmez 2008) |
| Glucocorticoid replacement | for secondary adrenal insufficiency (PMID 41846525) |
| Testosterone or estrogen for pubertal induction | standard practice; long-term testosterone sequelae reported |
| Gonadotropin therapy + micro-TESE / ICSI | sperm retrieved in a 33-year-old azoospermic man (PMID 42299415) |
| Intravitreal anti-VEGF (bevacizumab, ranibizumab) | stabilised CNV, with recurrence after 2 years (Makuloluwa) |
| Low-vision rehabilitation; physiotherapy and mobility aids; educational support | supportive, by expert practice |

- **Pharmacogenomics:** none.
- **Gene, cell and RNA therapies:** none in development. Liu 2024 frames NTE activity as a biomarker for future trials, and Kmoch 2015 suggested phospholipid metabolism as a possible therapeutic target.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counselling:** autosomal recessive, with 25% recurrence risk for carrier parents. Carrier testing, prenatal diagnosis and PGT are possible once the familial variants are known (GeneReviews framework).
- **Secondary prevention:** early endocrine testing in infants with trichomegaly or retinal dystrophy so that GH and thyroid deficiency are treated early.
- **Tertiary prevention:**
  - regular retinal surveillance for CNV;
  - endocrine re-testing, because deficiencies evolve over time (PMID 41321566);
  - neurological surveillance;
  - fertility preservation planning.
- **Organophosphate avoidance:** a theoretical precaution only.
- **Vaccines and public health measures:** not applicable.

---

## 14. Other Species / Natural Disease

No naturally occurring animal disease was found; OMIA was not queried. The protein is evolutionarily conserved: Kretzschmar 2022 (PMID 35448471) calls it "an evolutionary conserved phospholipase," with orthologs including *Drosophila* swiss cheese (*sws*), mouse *Pnpla6* and zebrafish *pnpla6*. NCBI Gene and Taxon IDs were not retrieved. Not zoonotic.

---

## 15. Model Organisms

| Model | Phenotype | Source |
|---|---|---|
| Mouse *Pnpla6*⁻/⁻ (gene-trap at codon 397) | Embryonic lethal around E9–E10.5: placental labyrinth failure and impaired vasculogenesis. No null pups among 231 live-born. Heterozygotes have 50% NTE activity and develop normally. | Moser et al. 2004, Mol Cell Biol 24:1667 ([PMC344166](https://pmc.ncbi.nlm.nih.gov/articles/PMC344166)) |
| Mouse CNS-conditional NTE knockout | Vacuolation and degeneration of large neurons (hippocampus, thalamus, cerebellum) | PMID 32518884 (review) |
| Mouse allelic series with patient missense variants | NTE-activity threshold for retinopathy; viability depends on NTE activity | Liu 2024, PMID 38735647; [NEI release](https://www.nei.nih.gov/about/news-and-events/news/scientists-unravel-genetic-basis-neurodegenerative-disorders-affect-vision) |
| Mouse pituitary expression studies | *Pnpla6* expressed during pituitary development | PMID 42327344 |
| *Drosophila sws* mutants | Neurodegeneration, photoreceptor death, ↑LPC/LPA, locomotor deficits. Disease variants keep partial function. | Kmoch 2015; PMID 31780887 |
| Zebrafish *pnpla6* morphant | Curly tail; rescued by wild-type but not mutant human mRNA | PMID 25480986 |
| Patient fibroblasts | Reduced NTE activity | PMID 25480986 |

- **Limitations:** null mice die in utero. Fly and fish models do not reproduce the pituitary phenotype or trichomegaly. The allelic mouse series is the best model so far for the retinopathy threshold.
- **Resources:** MGI, FlyBase and ZFIN (not queried).

---

### Key sources
- Hufnagel RB et al. *J Med Genet* 2015;52:85-94. PMID 25480986
- Kmoch S et al. *Nat Commun* 2015;6:5614. doi:10.1038/ncomms6614; PMC4356490
- Synofzik M et al. *Brain* 2014. PMID 24355708
- Liu J et al. *Brain* 2024;147:2085-2097. PMID 38735647
- Liu J, Hufnagel RB. *Ophthalmic Genet* 2023. PMID 37732399
- Xiao P et al. *Front Genet* 2025;16:1693876. PMID 41321566
- Du C et al. 2026. PMID 41846525; Moshe S et al. 2026. PMID 42299415; Vishnopolska S et al. *Hum Mutat* 2026. PMID 42327344; Alawadhi A et al. 2026. PMID 42147656
- Moser M et al. *Mol Cell Biol* 2004;24:1667 (PMC344166); Richardson RJ et al. 2020. PMID 32518884; Sunderhaus ER et al. 2019. PMID 31780887; Kretzschmar D 2022. PMID 35448471
- Oliver GL, McFarlane DC. *Arch Ophthalmol* 1965;74:169. PMID 14318490
- GeneReviews "PNPLA6 Disorders", NBK247161 / PMID 25299038 (not directly readable in this session)
- Makuloluwa AK et al., "Oliver McFarlane syndrome and choroidal neovascularisation" ([UCL Discovery 10104700](https://discovery.ucl.ac.uk/id/eprint/10104700/))

**Gaps to fill before database entry:**
- Ontology IDs (HPO, GO, CL, UBERON, NCIT, HGNC);
- ICD-10, ICD-11 and MeSH codes, and the Orphanet prevalence class;
- ClinVar classifications and gnomAD frequencies;
- GeneReviews management text;
- OMIM's exact variant notations for Hufnagel 2015.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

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

- `MONDO:0010152` (2 mentions) - the report calls it "MONDO"; MONDO calls it **trichomegaly-retina pigmentary degeneration-dwarfism syndrome**
- `DOID:0111271` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **Oliver-McFarlane syndrome**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.