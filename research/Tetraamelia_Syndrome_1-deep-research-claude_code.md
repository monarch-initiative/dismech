---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:28:01.505090'
end_time: '2026-12-03T15:30:53.839320'
duration_seconds: 172.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Tetraamelia Syndrome 1
  mondo_id: MONDO:0060764
  category: Mendelian
  causal_genes: WNT3
  omim_id: OMIM:273395
  synonyms: not recorded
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
  web_search_requests: 9
  num_turns: 15
  total_cost_usd: 0.6721853850000001
  session_id: 6d35fd05-cd1d-4651-aa28-0d3a6de3c2c1
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 20
  retrieval_calls: 17
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 8
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 44
  not_found: 0
  obsolete: 2
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 11
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: DOID:0112191
    reported_labels:
    - Disease Ontology
    ontology_label: tetraamelia syndrome
  - term_id: UBERON:0000162
    reported_labels:
    - Anus, urethra, vagina, uterus, ovary, and cloaca
    ontology_label: cloaca
  labels_variant: 4
  obsolete_terms:
  - term_id: HP:0002744
    ontology_label: obsolete Bilateral cleft lip and palate
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  unresolvable_prefixes:
  - ORPHA
  service_unreachable: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tetraamelia Syndrome 1
- **MONDO ID:** MONDO:0060764 (if available)
- **Causal gene(s):** WNT3
- **OMIM:** OMIM:273395
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tetraamelia Syndrome 1** covering all of the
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

I'm collecting the primary sources (the Niemann 2004 WNT3 paper, the mouse Wnt3 models, and MedlinePlus/OMIM) and will then write the report.

# Tetraamelia Syndrome 1 (TETAMS1; OMIM #273395), caused by WNT3: research report

**Scope and interpretation.** This report covers tetraamelia syndrome 1, the autosomal recessive form caused by biallelic loss-of-function variants in **WNT3** (chromosome 17q21). It is not about tetraamelia syndrome 2, which is caused by *RSPO2* (OMIM #618021). The causal gene is WNT3.

**How the sources were gathered and how far they go.** Direct calls to PubMed and NCBI E-utilities were blocked in this session. All evidence comes from web searches and fetched pages (the PMC full text of the founding paper, MedlinePlus, Orphanet mirrors, and abstract pages).

The human evidence is very thin. As far as these sources show, the primary human evidence is **one family** (Niemann et al., 2004). A GeneReviews-derived NCBI text states that a WNT3 pathogenic variant "has so far been demonstrated in only one family" ([NCBI mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/books/NBK1276/index.html%3Freport=printable)). Many sections therefore say "not available" rather than filling gaps from memory.

Quotes from sources outside the pre-approved list are kept short or paraphrased.

---

## 1. Disease Information

**Overview.** Tetraamelia is the congenital absence of all four limbs. Other malformations are often present, and the condition is usually lethal before or shortly after birth.
- Orphanet defines tetraamelia–multiple malformations syndrome as "an extremely rare mostly lethal congenital disorder characterized by absence of all four limbs." It adds frequent major malformations of the head, face, eyes, skeleton, heart, lungs and other organs ([Orphanet mirror – rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/5148.json); [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5028)).
- MedlinePlus says type 1 (WNT3) involves severe gastrointestinal problems (abdominal wall defect, diaphragm abnormality, imperforate anus) and frequent urinary-tract problems such as renal agenesis. Most affected children are stillborn or die shortly after birth ([MedlinePlus, updated 17 Feb 2023](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO (TETAMS1, WNT3-specific) | MONDO:0060764 (from the request; not independently retrieved) | — |
| MONDO (umbrella tetraamelia syndrome) | MONDO:0010110 | [gentest.healthdata.be](https://gentest.healthdata.be/disease/1269) |
| OMIM | #273395 (TETAMS1); #618021 (TETAMS2, RSPO2) | [MedlinePlus](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/) |
| Orphanet | ORPHA:3301 ("Tetraamelia–multiple malformations syndrome") | [gentest.healthdata.be](https://gentest.healthdata.be/disease/1269) |
| ICD-10 | Q87.8 | same |
| Disease Ontology | DOID:0112191 | [disease-ontology.org](https://disease-ontology.org/term/DOID:0112191) |
| MedGen | 860705 (from a search hit; content not verified) | [MedGen](https://ncbi.nlm.nih.gov/medgen/860705) |
| KEGG DISEASE | H00636 | [KEGG](https://www.kegg.jp/entry/H00636) |
| ICD-11, MeSH | Not retrieved | — |

**Synonyms.** TETAMS; TETAMS1; tetra-amelia syndrome; tetraamelia–multiple malformations syndrome; tetra-amelia, autosomal recessive ([DOID](https://disease-ontology.org/term/DOID:0112191)).

**Data provenance.** All information is aggregated, disease-level data from case reports and curated resources. No EHR or registry cohorts exist.

---

## 2. Etiology

**Causal factor.** The cause is genetic: homozygous loss-of-function variants in WNT3.
- Niemann et al. (2004, *Am J Hum Genet* 74:558–563, PMID **14872406**; [PubMed](https://pubmed.ncbi.nlm.nih.gov/14872406/), [PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)) studied a consanguineous Turkish family of Aramaic descent.
  - Homozygosity mapping placed the locus at 17q21. Fine mapping narrowed it to about 8.9 Mb.
  - Abstract quote: *"We identified a homozygous nonsense mutation (Q83X) in the WNT3 gene in affected fetuses of the family."*
  - Abstract quote: *"Tetra-amelia is a rare human genetic disorder characterized by complete absence of all four limbs and other anomalies."*

**Genetic risk factors**
- Biallelic WNT3 loss-of-function variants are the only established risk factor.
- Parental consanguinity raises the risk because it increases homozygosity.

**Genetic heterogeneity**
- *RSPO2* causes TETAMS2 (Szenker-Ravi et al., *Nature* 2018, PMID **29769720**; [PubMed](https://pubmed.ncbi.nlm.nih.gov/29769720/)).
- Some cases remain unexplained. A 2008 case report of tetra-amelia with lung hypoplasia/aplasia found no WNT3 mutation (identified via search; PMID not retrieved).

**Environmental risk factors.** None established for TETAMS1. Non-genetic limb-reduction defects (for example, from teratogens or vascular disruption) belong in the differential diagnosis, not the etiology.

**Protective factors and gene–environment interactions.** None known. No data in CTD, GWAS Catalog or the literature.

---

## 3. Phenotypes

The only genotyped data come from the Niemann 2004 family: four affected fetuses, three autopsied, with pregnancies terminated at 13–20 weeks ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).
- The denominators are tiny, so frequencies are stated as n/N from that family. "x/3" means x of the 3 autopsied fetuses.
- Every feature is congenital and present prenatally, and none progresses (it is a developmental malformation).

| Phenotype | HPO (suggested) | Frequency in WNT3 family | Notes |
|---|---|---|---|
| Absence of all four limbs (tetra-amelia) | HP:0010493 Tetraamelia *(verify ID)*; also HP:0009827 Amelia | 4/4 | Defining feature |
| Cleft lip and palate | HP:0002744 Bilateral cleft lip and palate / HP:0000202 Orofacial cleft | 2/3 | IV:1, IV:4 |
| Renal agenesis, unilateral | HP:0000122 Unilateral renal agenesis | 2/3 | Left kidney (IV:1, IV:7) |
| Adrenal agenesis (unilateral) | HP:0011743 Adrenal hypoplasia (closest term) | 2/3 | Left supra-adrenal |
| Pelvic hypoplasia | HP:0008839 Hypoplastic pelvis | 2/3 | IV:4, IV:7 |
| Gastroschisis | HP:0001543 | 1/3 | IV:1 |
| Diaphragmatic defect | HP:0000776 Congenital diaphragmatic hernia | 1/3 | Right lung bilobular and malpositioned |
| Abnormal lung lobation | HP:0002101 | 1/3 | |
| Asplenia | HP:0001746 | 1/3 | |
| Uterine malformation, ovarian/tubal hypoplasia | HP:0000130 Abnormality of the uterus | 1/3 | Rudimentary right ovary and salpinx only |
| Single umbilical artery | HP:0001195 | 1/3 | |
| Microphthalmia; cataract; protruding eye | HP:0000568; HP:0000518 | 1/3 | IV:4 |
| Single naris, choanal atresia | HP:0000453 Choanal atresia | 1/3 | IV:4 |
| Imperforate anus / anal atresia | HP:0002023 | 1/3 | IV:4 |
| Urethral and vaginal atresia | HP:0000068 Urethral atresia; HP:0000148 Vaginal atresia | 1/3 | IV:4 |
| Persistent cloaca | HP:0000016 *(verify)* / Cloacal malformation | 1/3 | IV:7 |
| Absent external genitalia | HP:0000041 *(verify)* | 1/3 | IV:7 (male) |

**Other sources**
- Orphanet and MedlinePlus also list nervous-system, heart and skeletal anomalies and pulmonary hypoplasia across tetraamelia families generally ([MedlinePlus](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/)). These are not documented in the WNT3 family itself.
- Niemann et al. note that nervous-system anomalies were reported in four earlier, ungenotyped families ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).

**Severity and quality of life.** Severity is extreme. All four genotyped fetuses were terminated after prenatal diagnosis. No quality-of-life data (EQ-5D, SF-36) exist.

---

## 4. Genetic / Molecular Information

**Gene.** WNT3, Wnt family member 3, on 17q21 ([MedlinePlus WNT3](https://medlineplus.gov/genetics/gene/wnt3)).
- It encodes a secreted, lipid-modified Wnt ligand that activates canonical Wnt/β-catenin signalling.
- The HGNC ID, gene OMIM number and Ensembl ID were not retrieved in this session; look them up in HGNC/OMIM.

**Pathogenic variant**
- The only variant described is **c.?C>T, p.Gln83Ter (Q83X)**: a nonsense C→T transition at nt 366 from the translation start on NM_030753.
  - The paper gives no HGVS c./p. notation, so the c. position needs checking against the current RefSeq.
  - The predicted product is 82 aa, including the 21-aa signal peptide, versus 355 aa for the full protein ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).
- **Classification.** The ClinVar status was not retrieved. With only one family, an ACMG classification would likely rest on PVS1 plus segregation.
- **Population frequency.** The variant was absent from 170 German and 176 Turkish control chromosomes ([PubMed 14872406](https://pubmed.ncbi.nlm.nih.gov/14872406/)). gnomAD data were not retrieved.
- **Germline origin.** The variant is germline. Both parents and three unaffected sibs were heterozygous and phenotypically normal ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).
- **Functional consequence.** Loss of function (inferred). The authors conclude loss of function is likely because the protein is truncated at its amino terminus ([PubMed 14872406](https://pubmed.ncbi.nlm.nih.gov/14872406/)).
- **Significance.** This was the first WNT-gene mutation linked to a Mendelian disorder (the search summary of [PubMed 14872406](https://pubmed.ncbi.nlm.nih.gov/14872406/)).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. No 17q21 CNV cases with tetraamelia were identified in this search.

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious contributors are described for TETAMS1.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Initiating lesion.** A homozygous WNT3 nonsense variant (Q83X) leads to a truncated, non-functional ligand. Loss of function is *inferred* from protein truncation; no expression study was done in the human fetuses ([PubMed 14872406](https://pubmed.ncbi.nlm.nih.gov/14872406/)).
2. **Signalling.** Absent WNT3 **results in** loss of canonical Wnt/β-catenin signalling in limb-bud ectoderm. This is *demonstrated in mouse*, not human: Wnt3 is expressed throughout limb ectoderm ([Barrow et al. 2003, PMID 12569130](https://pmc.ncbi.nlm.nih.gov/articles/PMC195987)).
3. **Cellular response.** Loss of β-catenin activity in the pre-AER ventral ectoderm **leads to** failure to induce the apical ectodermal ridge (AER).
   - Barrow et al.: *"Wnt3 signaling in the limb ectoderm is indeed required for the formation of the AER… the pre-AER ventral ectoderm is the critical target of this Wnt3 signal."*
   - Downstream, Wnt/β-catenin *"lies upstream of the Bmp signaling pathway in establishment of the AER and regulation of the dorsoventral polarity of the limb"* ([Genes Dev abstract](https://genesdev.cshlp.org/content/17/3/394.abstract)).
4. **Branch: maintenance.** Even if an AER forms, continued β-catenin signalling is needed. *"Removing β-catenin after the induction of the ridge results in the disappearance of the AER"* (same source).
5. **Tissue outcome.** Without the AER and its signals (FGFs; inferred from general limb biology, not retrieved here), limb-bud mesenchyme does not grow out. This **results in** amelia of all four limbs.
6. **Parallel branch: other organs.** WNT3 is also required for craniofacial, urogenital and body-wall development.
   - Niemann et al. conclude that WNT3 is needed in early limb formation and in craniofacial and urogenital development ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).
   - This **leads to** the cleft lip/palate, renal agenesis, cloacal and anal malformations and abdominal-wall defects.
   - The detailed mechanism in these tissues is *not demonstrated*.
7. **Clinical manifestation.** Together these produce a multiple-malformation phenotype that is lethal or leads to pregnancy termination.

**Unexplained species difference.** Complete Wnt3 knockout in mice blocks gastrulation, as covered in section 15 (Liu et al. 1999, PMID **10431240**). Human Q83X homozygotes, by contrast, survive to mid-gestation with tetraamelia. Niemann et al. explicitly note this contrast ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)). Possible explanations include species differences in redundancy with other WNTs and residual function from reinitiation, but these are speculative.

**Pathway context.** In TETAMS2, RSPO2 potentiates WNT by antagonising the RNF43/ZNRF3 ligases. Deleting rnf43/znrf3 in *Xenopus* produces supernumerary limbs ([Szenker-Ravi 2018, PMID 29769720](https://pubmed.ncbi.nlm.nih.gov/29769720/)). This places both tetraamelia genes in one Wnt-limb-induction axis.

**Not reported.** Metabolic, immune and epigenetic changes, and omics, single-cell or functional-screen data specific to TETAMS1.

**Suggested GO terms**
- GO:0016055 Wnt signaling pathway
- GO:0060070 canonical Wnt signaling pathway
- GO:0030326 embryonic limb morphogenesis
- GO:0035108 limb morphogenesis
- AER formation: GO:0035880 (embryonic nail plate…) is **incorrect**, so use "apical ectodermal ridge formation"; search GO for the exact ID
- GO:0030509 BMP signaling pathway
- GO:0007369 gastrulation
- GO:0001822 kidney development
- GO:0060021 roof of mouth development

**Suggested CL terms.** CL:0000221 ectodermal cell; limb-bud mesenchymal cell (search CL); epiblast cell (CL:0000352).

---

## 7. Anatomical Structures Affected

- **Primary structures**
  - Forelimb and hindlimb buds: UBERON:0002102 (forelimb), UBERON:0002103 (hindlimb), UBERON:0002101 (limb)
  - Apical ectodermal ridge: UBERON:0004356
  - Limb ectoderm
- **Other organs (WNT3 family)**
  - Kidney (UBERON:0002113) and adrenal gland (UBERON:0002369)
  - Lip and palate (UBERON:0001833, UBERON:0001716)
  - Eye (UBERON:0000970) and nasal cavity/choana
  - Diaphragm (UBERON:0001103) and lung (UBERON:0002048)
  - Spleen (UBERON:0002106) and abdominal wall
  - Pelvic girdle (UBERON:0001271)
  - Anus, urethra, vagina, uterus, ovary, and cloaca (UBERON:0000162)
  - External genitalia
- **Body systems.** Musculoskeletal, urogenital, gastrointestinal, respiratory, craniofacial, and ocular.
- **Subcellular.** WNT3 is a secreted ligand, so the relevant compartments are the extracellular space (GO:0005615), ER (lipidation and secretion), and the plasma-membrane Frizzled/LRP receptor complex.
- **Lateralization.** Limb absence is bilateral and symmetric. Visceral defects were often unilateral, for example left renal and adrenal agenesis in 2 of 3 fetuses ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).
- **UBERON IDs.** These are suggested and should be verified.

---

## 8. Temporal Development

- **Onset.** Embryonic. Limb-bud and AER induction happens around gestational weeks 4–5 (general embryology, not retrieved). Detection is prenatal: in the WNT3 family, affected fetuses were diagnosed by ultrasound and terminated at 13–20 weeks ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/)).
- **Course.** A static congenital malformation. There is no progression or remission.
- **Critical period.** Limb-field induction and AER establishment and maintenance in early organogenesis. In mouse, β-catenin is needed both to induce and to maintain the AER (Barrow 2003).

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive. Parents are heterozygous and unaffected ([PMC1182269](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182269/); [MedlinePlus](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/)).
- **Penetrance.** Apparently complete in homozygotes (4/4) and zero in heterozygotes. The data are very limited.
- **Expressivity.** Variable for the non-limb anomalies within the single family.
- **Consanguinity.** Central: the only WNT3 family is consanguineous.
- **Anticipation, germline mosaicism, carrier frequency.** Not reported. gnomAD data not retrieved.
- **Prevalence.** Extremely rare.
  - All tetraamelia: fewer than 20 patients described, mostly of Middle Eastern descent (Orphanet text via [rarediseases.info.nih.gov mirror](https://rarediseases.info.nih.gov/assets/singles/5148.json)).
  - MedlinePlus: described in only a few families worldwide, and at least 30 times more frequent among stillbirths than live births ([MedlinePlus](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/)).
  - TETAMS1 specifically: one family (Turkish, of Aramaic descent). A founder effect cannot be assessed.
- **Sex ratio.** The WNT3 family had 2 female and 1 male autopsied fetuses (the 4th fetus's sex was not given in the retrieved text). No meaningful ratio can be drawn.

---

## 10. Diagnostics

- **Clinical diagnosis.**
  - Usually made on routine prenatal ultrasonography ([NCBI mirror text](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/books/NBK1276/index.html%3Freport=printable)).
  - Fetal autopsy documents visceral anomalies.
  - No standardized diagnostic criteria exist.
- **Genetic testing.**
  - WNT3 sequencing, either single-gene or within exome/genome sequencing, together with RSPO2.
  - Exome or genome sequencing is reasonable given heterogeneity and unexplained cases.
  - CMA or karyotype can exclude chromosomal causes of multiple malformations.
  - Prenatal diagnosis or PGT requires the familial variants to be known first (same NCBI source).
- **Laboratory, biomarker and omics diagnostics.** None.
- **Differential diagnosis**
  - TETAMS2 (RSPO2): lung aplasia, heart defects, and facial anomalies such as fused eyelids and micrognathia ([MedlinePlus](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/)).
  - Other conditions (general clinical knowledge, not specifically retrieved here): Roberts/SC phocomelia (*ESCO2*), thalidomide-type embryopathy, amniotic band sequence, and vascular disruption.

---

## 11. Outcome / Prognosis

- **Survival.** Mostly lethal. Most affected individuals are stillborn or die shortly after birth ([MedlinePlus](https://medlineplus.gov/genetics/condition/tetra-amelia-syndrome/); [Orphanet mirror](https://rarediseases.info.nih.gov/assets/singles/5148.json)).
- **Prognostic factors.** Lung hypoplasia or aplasia and the visceral malformations are the main determinants of lethality. In the WNT3 family, all pregnancies were terminated, so no natural survival data exist.
- **Surviving tetraamelia individuals (gene not established).** A 2024 case report describes an isolated tetra-amelia birth at 36 weeks without WNT3 testing ([PMC11707176](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11707176/)).
- **Quality of life, morbidity metrics.** Not available.

---

## 12. Treatment

- **Disease-modifying, gene, cell, RNA or targeted therapy.** None exists, and no clinical trials are registered (ClinicalTrials.gov not searched directly; none are expected).
- **Supportive care for rare survivors** (general principles, not TETAMS1-specific evidence):
  - Respiratory support
  - Surgical repair of clefts, abdominal-wall and anorectal defects
  - Prosthetics, adaptive equipment, and occupational or physical therapy
- **Suggested NCIT terms** (verify the IDs):
  - Supportive Care (C15747)
  - Prosthesis (C25285)
  - Surgical Procedure (C15329)
  - Genetic Counseling (C15379)
  - Termination of Pregnancy
- **Pharmacogenomics.** Not applicable.

---

## 13. Prevention

- **Primary prevention.** Genetic counselling for consanguineous couples and carriers. The recurrence risk is 25% per pregnancy for carrier parents (autosomal recessive).
- **Secondary prevention.** Prenatal ultrasound detection; targeted prenatal diagnosis or preimplantation genetic testing once the familial WNT3 variants are known ([NCBI mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/books/NBK1276/index.html%3Freport=printable)).
- **Other measures.** No vaccine, environmental measure or prophylaxis is relevant.

---

## 14. Other Species / Natural Disease

- **Natural disease.** No WNT3-associated naturally occurring amelia in animals was retrieved; OMIA was not searched successfully.
- **Orthologues.** Mouse *Wnt3*, chicken *WNT3*, *Xenopus wnt3* and zebrafish *wnt3*. NCBI Gene IDs were not retrieved.
- **Conservation.** The Wnt/β-catenin requirement for AER formation is conserved across amniotes. The RSPO2–RNF43/ZNRF3 regulation of limb outgrowth is shown in *Xenopus* (PMID 29769720).
- **Zoonotic potential.** Not applicable.

---

## 15. Model Organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| *Wnt3*⁻/⁻ mouse (constitutive null) | Normal egg cylinder, but no primitive streak, mesoderm or node; early embryonic lethality | Poor: dies before limbs form, unlike the human disease | Liu et al., *Nat Genet* 1999;22:361–5, PMID **10431240** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/10431240/)). Quote: *"Wnt3-/- mice develop a normal egg cylinder but do not form a primitive streak, mesoderm or node."* |
| Limb-ectoderm conditional *Wnt3* knockout (Cre/loxP) | Failure of AER formation; limb defects | Good for the limb phenotype | Barrow et al., *Genes Dev* 2003;17:394–409, PMID **12569130** ([PMC195987](https://pmc.ncbi.nlm.nih.gov/articles/PMC195987)) |
| Ectoderm-specific conditional β-catenin (*Ctnnb1*) knockout | Ventral-ectoderm deletion reproduces the *Wnt3* limb phenotype; late deletion causes AER loss | Mechanistic model | same |
| Epiblast-specific *Wnt3* conditional knockout | Gastrulation starts and reaches late-streak stages; resorbed by E9.5 | Gastrulation biology | Tortelote et al. 2013 (repository record; PMID probably **23085236**, unconfirmed) |
| Posterior visceral endoderm *Wnt3* deletion | Delayed primitive streak formation; not essential for development | Gastrulation biology | *Dev Biol* 2015;403:80–88 ([PMC4469491](https://pmc.ncbi.nlm.nih.gov/articles/PMC4469491)) |
| *Xenopus* rnf43/znrf3 deletion (related pathway, TETAMS2) | Supernumerary limbs | Opposite of amelia; shows the pathway's dosage control of limb induction | PMID 29769720 |

**Limitations**
- No model carries the human Q83X allele.
- The constitutive mouse null is far more severe than the human disease.
- Conditional models reproduce the limb phenotype but not the full multi-organ human phenotype.

**Resources.** MGI (*Wnt3* alleles, including the floxed allele) and IMSR. Specific MGI allele IDs were not retrieved.

---

## Key evidence summary

| PMID | Type | Claim |
|---|---|---|
| 14872406 | Human genetic (1 family) | Homozygous WNT3 Q83X causes autosomal recessive tetraamelia with craniofacial and urogenital anomalies |
| 10431240 | Mouse knockout | Wnt3 is required for primitive streak and axis formation |
| 12569130 | Mouse conditional knockout | Ectodermal Wnt3/β-catenin is required to establish and maintain the AER; it acts upstream of BMP |
| 29769720 | Human, mouse, *Xenopus* | RSPO2 (TETAMS2) acts via RNF43/ZNRF3; WNT-potentiation pathway in limb induction |

**Gaps to fill with direct database access:**
- ClinVar and gnomAD records for WNT3
- HGNC, NCBI Gene and Ensembl identifiers
- ICD-11 and MeSH codes
- Exact HPO, UBERON and NCIT IDs (marked "verify" above)
- Confirmation that MONDO:0060764 maps to WNT3-specific TETAMS1
- Any WNT3 tetraamelia families reported after 2004, of which none were found in this search

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 5 |
| Terms whose name was checked | 17 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0112191` (4 mentions) - the report calls it "Disease Ontology"; DOID calls it **tetraamelia syndrome**
- `UBERON:0000162` (1 mention) - the report calls it "Anus, urethra, vagina, uterus, ovary, and cloaca"; UBERON calls it **cloaca**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002744` (obsolete Bilateral cleft lip and palate) (1 mention)
- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0010110` (1 mention) - the report calls it "MONDO (umbrella tetraamelia syndrome)"; MONDO calls it **tetraamelia-multiple malformations syndrome**, and lists "Zimmer Taub Sova syndrome" among its other names
- `HP:0002023` (1 mention) - the report calls it "Imperforate anus / anal atresia"; HP calls it **Anal atresia**, and lists "Imperforate anus" among its other names
- `GO:0035880` (1 mention) - the report calls it "embryonic nail plate…"; GO calls it **embryonic nail plate morphogenesis**
- `UBERON:0001271` (1 mention) - the report calls it "Pelvic girdle"; UBERON calls it **pelvic girdle region**, and lists "pelvic girdle" among its other names

### Terms the ontology service could not be reached for

4 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0060764` (2 mentions)
- `HP:0000148` (1 mention)
- `GO:0016055` (1 mention)
- `GO:0060070` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.