---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-07T20:29:54.121724'
end_time: '2026-12-07T20:35:01.368728'
duration_seconds: 307.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Foveal Hypoplasia 3
  mondo_id: MONDO:0975805
  category: Mendelian
  causal_genes: AHR
  omim_id: OMIM:620958
  synonyms: FVH3; AHR-related foveal hypoplasia and infantile nystagmus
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
  web_search_requests: 2
  num_turns: 10
  total_cost_usd: 0.9137824900000001
  session_id: 67638536-9d3f-4f07-be58-55e98a32b92c
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 124
  retrieval_calls: 123
  assistant_text_blocks: 2
citation_count: 7
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 11
  relevance_assessed: 12
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 39
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0005737
    reported_labels:
    - cytoplasm
    - Subcellular:** AHR shuttles between the cytoplasm
    ontology_label: cytoplasm
  not_configured: 2
  not_configured_terms:
  - OMIM:620958
  - OMIM:618345
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Foveal Hypoplasia 3
- **MONDO ID:** MONDO:0975805 (if available)
- **Causal gene(s):** AHR
- **OMIM:** OMIM:620958
- **Synonyms:** FVH3; AHR-related foveal hypoplasia and infantile nystagmus
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Foveal Hypoplasia 3** covering all of the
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

I'm collecting short exact quotes from the key abstracts and looking up the ontology IDs.

# Foveal Hypoplasia 3 (FVH3; MONDO:0975805, OMIM:620958): research report

**How I approached this:** I researched the disease with the identifiers given: MONDO:0975805 (foveal hypoplasia 3), OMIM:620958, and the gene **AHR** (HGNC:348 (AHR), aryl hydrocarbon receptor, 7p21.1).

**Limits on retrieval and quoting**
- **Pages I could not open:**
  - PubMed, PMC and the OMIM site refused automated access.
  - The ClinicalTrials.gov page for NCT03566745 showed a bot check, so I could not read the record.
- **Where the abstracts and quotes come from:** I read abstracts through the Europe PMC REST API.
- **Length of quotes:** The fetch tool would only return short exact excerpts, under 125 characters each. Every quote below is character-for-character from the Europe PMC `abstractText`. No full abstract is reproduced.
- **Claims I did not check:** I did not query ClinVar, gnomAD, ClinGen, Orphanet or ICD directly. Statements that depend on those sources are marked as gaps.

**Lump/split decision for you to make.** AHR has two OMIM disease links:
- **FVH3 (620958):** autosomal recessive foveal hypoplasia with or without infantile nystagmus.
- **Retinitis pigmentosa 85 (RP85; OMIM:618345, MONDO:0032689 (retinitis pigmentosa 85)):** a progressive photoreceptor degeneration, reported in a different family (PMID 29726989).

The FVH3 families had normal ERGs, and the 2024 case had no retinal degeneration after 11 years. These are therefore treated here as **separate entities**, with RP85 out of scope. Genomics England PanelApp has currently attached AHR in its nystagmus panel to the RP85 phenotype, which mixes the two.

---

## 1. Disease information

**Overview.** The MedGen record (UID 1874935, C5975405) reproduces OMIM's description of FVH3 (a structured database):
- It is an autosomal recessive disorder of reduced vision with an absent foveal light reflex.
- Optical coherence tomography (OCT) confirms that the foveal pit is absent.
- Infantile nystagmus is present in most patients. The supporting references are Mayer et al. 2019 and AlMoallem & Alharthi 2022.
- Source: https://www.ncbi.nlm.nih.gov/medgen/?term=620958

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0975805 (foveal hypoplasia 3). Its parent is MONDO:0044203 (foveal hypoplasia). | Monarch API and OLS4 |
| OMIM | 620958. The gene entry is 600253 (AHR). | MedGen, PanelApp |
| MedGen / UMLS | 1874935 / C5975405 | Monarch xrefs |
| Orphanet | No FVH3-specific ORPHA code was found. Not checked directly. | — |
| ICD-10/11, MeSH | No disease-specific code. Not checked directly. | — |

- **Synonyms:** FVH3 and "Foveal hypoplasia 3" (MedGen). MONDO lists no synonyms (OLS4). "AHR-related foveal hypoplasia and infantile nystagmus" is a descriptive label from the template and is not an indexed synonym.
- **Type of evidence:** Everything comes from aggregated case reports and database curation. No EHR or registry data exist.

## 2. Etiology

- **Cause:** Biallelic loss-of-function variants in AHR (primary literature, Mayer et al. 2019, PMID 31009037). The family carried "a homozygous mutation (c.1861C>T;p.Q621*) in the aryl hydrocarbon receptor (AHR) gene".
- **Genetic risk factors:**
  - Consanguinity. All reported cases are homozygous, and two families are reported as consanguineous (PMID 31009037). The consanguinity status of the Saudi and French cases was not stated in the abstracts I retrieved.
  - No modifier genes or susceptibility loci have been reported.
- **Environmental factors:**
  - AHR is a ligand-activated sensor of xenobiotics and dietary or microbial indoles. Examples of its ligands include CHEBI:28119 (2,3,7,8-tetrachlorodibenzodioxine), CHEBI:28683 (kynurenine) and CHEBI:24814 (indole-3-methanol).
  - No study links any environmental exposure to FVH3 penetrance or severity. Any gene–environment interaction is speculative (my inference).
- **Protective factors:** None reported.

## 3. Phenotypes

The phenotypes come from three molecularly confirmed families with five affected individuals.

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Foveal hypoplasia | HP:0007750 (Hypoplasia of the fovea) | 5/5. In the 2024 case it was "a grade III typical foveal hypoplasia without ocular hypopigmentation". | PMIDs 31009037, 35188035, 38922562 |
| Infantile nystagmus | HP:0000639 (Nystagmus); HP:0006934 (Congenital nystagmus) | 4/5. It was absent in the Saudi splice-variant case, described as "autosomal recessive isolated foveal hypoplasia without infantile nystagmus in the literature". | PMID 35188035 |
| Conjugate horizontal pendular nystagmus | HP:0000666 (Horizontal nystagmus); HP:0012043 (Pendular nystagmus) | Mayer family: "presents as conjugate horizontal pendular nystagmus" | PMID 31009037 |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | All cases. In the 2024 case: "Female patient of 6 years old presented a reduced best corrected visual acuity". | PMID 38922562 |
| Photophobia | HP:0000613 (Photophobia) | Saudi case: "decreased vision and photophobia since he was 1 year old" | PMID 35188035 |
| Absent foveal reflex | HP:0030825 (Absent foveal reflex) | Part of the OMIM description | MedGen |
| Abnormal foveal pit on OCT | HP:0030622 (Abnormal foveal pit on macular OCT) | Saudi case: "bilateral isolated foveal hypoplasia with the absence of the avascular zone" | PMID 35188035 |
| Chiasmal misrouting on VEP | HP:0025551 (Optic nerve misrouting); HP:0000649 (Abnormality of visual evoked potentials) | 1 case: "A crossed asymmetry was discovered on pattern onset/offset VEP." | PMID 38922562 |
| No albinism | — (pertinent negative) | "no signs of albinism" | PMID 31009037 |
| Normal ERG | — (pertinent negative) | "The patients showed normal electroretinography responses" | PMID 31009037 |

- **Other OMIM features:** The OMIM/MedGen clinical synopsis also lists HP:0000565 (Esotropia), HP:0000540 (Hypermetropia), compensatory head postures, abnormal colour vision and abnormal anterior segment morphology. I could not trace these to a primary quote, so treat them as OMIM-curated leads.
- **Onset and course:** Onset is infantile (HP:0003593 (Infantile onset)) and the course is stationary or improving. In the 2024 case, "During 11-years follow-up period, BCVA gradually improved." and "There was no evidence of retinal degeneration." (PMID 38922562).
- **Quality-of-life impact:** The effects are lifelong visual impairment and photophobia. No QoL instrument data exist.

## 4. Genetic and molecular information

**Gene:** AHR, HGNC:348 (AHR), OMIM 600253, NCBI Gene 196, at 7p21.1.

**Reported variants** (all homozygous, all presumed loss of function)

| Variant | Class | Family / origin | Phenotype | PMID |
|---|---|---|---|---|
| NM_001621.5:c.1861C>T, p.(Gln621*) | Nonsense | Consanguinous Arab family from Israel/Palestine, 3 affected children | FH plus nystagmus | 31009037; also 31896775, 33193710 |
| NM_001621.4:c.899_908+15del (p.?) | Splice-site deletion | Saudi boy aged 12 | Isolated FH, no nystagmus. The abstract says it "segregated within the family members." | 35188035 |
| c.2242del, p.(Gln748Lysfs*5) | Frameshift | French girl, 6 years at presentation | FH grade III, nystagmus, crossed VEP | 38922562. The variant name is from the web-search summary of this paper; the short abstract quotes did not include it. |

- **Not part of FVH3:** c.1160+1G>A, causing exon 9 skipping, is linked to RP85 (PMID 29726989).
- **Classification and frequency:** I did not check ACMG classifications in ClinVar or allele frequencies in gnomAD.
- **Origin:** All reported variants are germline. No somatic relevance is known.
- **Functional data in patients:**
  - Leukocytes from the Mayer family showed altered induction of AHR targets: "significant variation between mRNA and protein expression of CYP1A1, CYP1B1, and TiPARP".
  - Notably, "the heterozygous subjects demonstrate CYP1A1 and TiPARP gene and protein expression similar to homozygous patients" (PMID 33193710).
  - Heterozygous carriers are not clinically affected, so the biochemical effect in carriers does not track the clinical phenotype.
- **Gene-level curation:**
  - **Genomics England PanelApp, Albinism or congenital nystagmus panel (511):** "Amber List (moderate evidence)", biallelic.
    - The 2024 review says nystagmus was found only in carriers of p.(Gln621*), and records three homozygous variants in three unrelated foveal hypoplasia cases.
    - The 2019 review calls the Mayer variant a "missense" change, which is a curation error: the variant is a stop.
  - **Gene2Phenotype:** Per PanelApp's 2024 review, it rates AHR as "limited" for AHR-related retinitis pigmentosa.
  - **ClinGen:** No gene–disease validity record was found. Not checked directly.
- **Contribution to foveal hypoplasia overall:**
  - Kuht et al., in 907 patients across centres: "AHR variants were rare (0.4%)." (PMID 35157951).
  - In 33 Chinese families with isolated foveal hypoplasia, no AHR variants were found (Jiang et al. 2021, PMID 34415986).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental information

No environmental, lifestyle or infectious factors have been described for FVH3.

## 6. Mechanism and pathophysiology

**Causal chain** (partly inferred)
1. Biallelic truncating or splice variants in AHR lead to absence or loss of function of the AHR protein. The protein effect is inferred from variant class; no patient protein data exist apart from target-gene readouts.
2. Loss of AHR leads to dysregulated AHR target-gene transcription, shown as altered CYP1A1, CYP1B1 and TiPARP induction in patient leukocytes (PMID 33193710; human ex vivo).
3. Branch A, retina: AHR loss during development is thought to cause arrested foveal development, meaning failure of foveal pit formation and cone specialisation.
   - Kuht et al.: "arrested retinal development occurs earlier in SLC38A8, OA, HPS, and AHR variants and later in FRMD7 variants" (PMID 35157951).
   - The step from AHR target genes to foveal arrest has **not been shown mechanistically**.
4. Branch B, visual pathway: AHR loss is thought to affect retinal ganglion cell and optic-nerve development. Proposed routes are via myelination and via axon routing.
   - Mouse: "the AhR is expressed in the retinal ganglion cells during the development" (PMID 23301081).
   - Mouse: "an altered optic nerve myelin sheath" with inflammation linked to "AhR-dependent decreased expression of MAG" (PMID 28851966).
   - Human: one case had crossed VEP asymmetry, suggesting chiasmal misrouting (PMID 38922562). The mechanism is unknown.
5. Branch B then leads to an unstable visuomotor loop and infantile nystagmus.
   - Mouse: "a spontaneous pendular horizontal nystagmus"; "The OKR is less effective in the AhR-/- mice suggesting a deficit in the visuo-motor circuitry" (PMID 23301081).
6. Foveal hypoplasia and nystagmus together result in lifelong reduced visual acuity. Visual acuity may improve during childhood, and no degeneration occurs (PMID 38922562).

**Ontology terms for the mechanism**
- **GO, AHR molecular function and location:** GO:0034753 (nuclear aryl hydrocarbon receptor complex); GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific); GO:0006805 (xenobiotic metabolic process); GO:0005737 (cytoplasm); GO:0005634 (nucleus).
- **GO, processes implicated:** GO:0060041 (retina development in camera-type eye); GO:0042552 (myelination); GO:0061360 (optic chiasma development); GO:0007411 (axon guidance).
- **CL:** CL:0000573 (retinal cone cell); CL:0000740 (retinal ganglion cell); CL:0000128 (oligodendrocyte), based on mouse myelin data.
- **No suitable term found:** I found no GO term for "aryl hydrocarbon receptor activity" and no CL term for foveal cones.
- **Molecular profiling:** No transcriptomic, proteomic or single-cell studies exist for FVH3. The 2025–2026 genome-wide studies of foveal development (PMID 40923693; preprint PPR1251578) were found but not read.

## 7. Anatomical structures

- **Primary structures:** UBERON:0001786 (fovea centralis); UBERON:0000053 (macula lutea); UBERON:0000966 (retina); UBERON:0000970 (eye).
- **Visual pathway:** UBERON:0000959 (optic chiasma); UBERON:0000941 (cranial nerve II).
- **Iris:** UBERON:0001769 (iris) is unaffected; no hypopigmentation was seen.
- **Laterality:** Bilateral ("bilateral isolated foveal hypoplasia", PMID 35188035).
- **Subcellular:** AHR shuttles between the cytoplasm (GO:0005737) and the nucleus (GO:0005634). This is general AHR biology, not studied in FVH3.

## 8. Temporal development

- **Onset:** Congenital or infantile. In the Saudi case, symptoms dated from age 1 (PMID 35188035).
- **Course:** Non-progressive, with visual acuity possibly improving over 11 years (PMID 38922562).
- **Critical period:** Inferred to be foveal development in late gestation and early infancy. In the Kuht et al. grading, AHR falls among the genes with earlier arrest (PMID 35157951).
- **Pediatric note:** Patients present in infancy with nystagmus or poor vision. Consider amblyopia and refractive management during the window when the visual system is still developing (clinical inference, no FVH3-specific data).

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance), per OMIM, MONDO and PanelApp.
- **Penetrance and expressivity:** All biallelic individuals had foveal hypoplasia. Expressivity varies, since nystagmus was absent in 1 of 3 families (PMID 35188035). Heterozygotes are unaffected (PMID 33193710).
- **Prevalence:** Unknown. Five patients in three families have been published. Of 907 patients with molecularly diagnosed foveal hypoplasia, 0.4% had AHR variants (PMID 35157951).
- **Populations:** Arab families from Israel and the Palestinian Authority (PMIDs 31009037, 31896775); Saudi Arabia (PMID 35188035); France (PMID 38922562).
- **Not checked:** Founder effects and carrier frequency in gnomAD.
- **Sex:** Both sexes are affected, as expected for autosomal recessive inheritance.
- **Anticipation and mosaicism:** None reported.

## 10. Diagnostics

**Clinical tests**
- Fundoscopy for an absent foveal reflex.
- OCT, NCIT:C20828 (Optical Coherence Tomography), with structural grading of foveal hypoplasia.
- Pattern onset/offset VEP to look for misrouting, as in PMID 38922562.
- Full-field ERG, which is normal (PMID 31009037). This helps separate FVH3 from achromatopsia and from RP85.
- Eye-movement recording.

**Genetic testing**
- Exome sequencing, NCIT:C101295 (Whole Exome Sequencing), identified all three families.
- AHR is on the Genomics England albinism/congenital nystagmus panel (Amber) and its retinal disorders panel.

**Differential diagnosis** (what the main alternatives look like on testing)

| Condition | Term | Distinguishing features |
|---|---|---|
| Albinism | MONDO:0043209 (albinism); MONDO:0018910 (oculocutaneous albinism) | Hypopigmentation and misrouting |
| PAX6-related foveal hypoplasia / aniridia | MONDO:0007628 (foveal hypoplasia 1); MONDO:0019172 (aniridia) | Iris changes (PMID 34415986) |
| SLC38A8-related FHONDA | MONDO:0012216 (foveal hypoplasia - optic nerve decussation defect - anterior segment dysgenesis syndrome) | Misrouting without albinism; the closest mimic, since the AHR case also showed crossed VEP |
| FRMD7 infantile nystagmus | — | Usually milder foveal changes |
| Achromatopsia | — | Atypical foveal hypoplasia and abnormal ERG; "Atypical FH was seen in 67.4% of achromatopsia cases." (PMID 35157951) |

- **Screening:** No newborn screening exists. Cascade carrier testing is possible in families with a known variant.

## 11. Outcome and prognosis

- Normal life expectancy is expected, and no systemic involvement has been reported.
- Visual impairment is lifelong. Visual acuity may improve in childhood (PMID 38922562).
- Kuht et al. note "Atypical FH is associated with a worse prognosis than all other forms of FH." (PMID 35157951). The AHR form is typical foveal hypoplasia.
- No QoL or mortality data are available.

## 12. Treatment

- **Disease-modifying therapy:** None. There are no gene, RNA or targeted therapies.
- **Supportive care:** Refractive correction (NCIT:C87148 (Glasses), NCIT:C50031 (Contact Lens)), tinted lenses for photophobia, low-vision support, and nystagmus or strabismus management. These are standard care for foveal hypoplasia and nystagmus; I retrieved no FVH3-specific evidence. I found no NCIT term for low-vision aids or strabismus surgery.
- **Trials:** NCT03566745, "Elucidating the Molecular and Biochemical Basis of the Human AhR-mutation Disease", appeared in search results. I could not retrieve its record, so its status and design are not verified. It appears to be a mechanistic study, not a treatment trial.
- **Pharmacogenomics:** None established. AHR loss could in theory change CYP1A1/1B1 induction and xenobiotic metabolism (PMID 33193710 shows altered induction ex vivo). The clinical relevance is unassessed.

## 13. Prevention

- Genetic counseling (NCIT:C15240 (Genetic Counseling)) for consanguineous families.
- Carrier testing and prenatal or preimplantation testing once familial variants are known.
- No primary prevention exists.
- Tertiary prevention covers amblyopia and refractive care, as an inference from general pediatric ophthalmology.

## 14. Other species

- I found no naturally occurring animal disease. I did not query OMIA.
- AHR is conserved across vertebrates. The mouse orthologue *Ahr* (NCBITaxon:10090 (Mus musculus)) is the relevant model. I did not retrieve its NCBI Gene ID.

## 15. Model organisms

**Ahr−/− mouse (constitutive knockout)**
- **Nystagmus:** "the constitutive absence of the AhR in adult mice (AhR-/-) leads to abnormal eye movements", with "a spontaneous pendular horizontal nystagmus".
- **Retina:** "electroretinograms revealed no impairment of retinal cell function" (PMID 23301081).
- **Timing and optic nerve:** "the AhR-knockout phenotype develops during early infancy together with deficits in visual-information-processing", with optic-nerve myelin lipid changes and inflammation (PMID 28851966).

**How well the mouse matches the human disease**
- The nystagmus phenotype is recapitulated well.
- **The key limitation is that mice have no fovea,** so foveal hypoplasia cannot be modelled.
- Separately, retina-specific and older Ahr-knockout mice show "reduced electroretinogram responses at 9 months of age" and photoreceptor degeneration (PMID 29726989). This is relevant to RP85, not FVH3.

**Human-derived systems**
- Patient leukocytes have been used to measure induction of AHR targets (PMID 33193710).

**Not found or not read**
- No zebrafish, organoid or iPSC model specific to FVH3 was found.
- A 2025 review, "Molecular insights into foveal hypoplasia: development, genetics, mechanisms, and models" (PMID 41867365), may discuss models. I found it but did not read it.

---

### Evidence summary

| PMID | Study | Evidence type |
|---|---|---|
| 31009037 | Mayer 2019, *Brain* | Human, defining family |
| 35188035 | AlMoallem & Alharthi 2022, *Ophthalmic Genet* | Human case report |
| 38922562 | Smirnov 2024, *Doc Ophthalmol* | Human case report |
| 35157951 | Kuht 2022, *Ophthalmology* | Human cohort |
| 34415986 | Jiang 2021, *IOVS* | Human cohort; negative for AHR |
| 31896775 | Mayer 2020, *EJHG* | Human cohort |
| 33193710 | Borovok 2020, *Front Genet* | Human ex vivo |
| 23301081 | Chevallier 2013, *PLoS One* | Mouse |
| 28851966 | Juricek 2017, *Sci Rep* | Mouse |
| 29726989 | Zhou 2018, *HMG* | Human and mouse; RP85, out of scope |

**Database sources (structured databases)**
- MedGen 1874935
- Monarch / OLS4 entries for MONDO:0975805
- Genomics England PanelApp, panel 511 (AHR)

**Sources**
- https://www.ncbi.nlm.nih.gov/medgen/?term=620958
- https://api.monarchinitiative.org/v3/api/entity/MONDO:0975805
- https://panelapp.genomicsengland.co.uk/panels/511/gene/AHR/
- https://www.ebi.ac.uk/europepmc/webservices/rest/search (queries by PMID, as above)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8383911
- https://figshare.le.ac.uk/articles/journal_contribution/Homozygous_stop_mutation_in_AHR_causes_autosomal_recessive_foveal_hypoplasia_and_infantile_nystagmus_/10233233/1
- https://clinicaltrials.gov/study/NCT03566745 (not retrievable)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 12 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 40 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0005737` (2 mentions) - the report calls it "cytoplasm", "Subcellular:** AHR shuttles between the cytoplasm"; GO calls it **cytoplasm**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005737` - called "cytoplasm", "Subcellular:** AHR shuttles between the cytoplasm"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620958` (2 mentions)
- `OMIM:618345` (1 mention)