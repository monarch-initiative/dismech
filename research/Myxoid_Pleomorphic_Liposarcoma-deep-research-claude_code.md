---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-04T12:39:13.892355'
end_time: '2026-12-04T13:00:53.394195'
duration_seconds: 1299.5
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Myxoid Pleomorphic Liposarcoma
  mondo_id: ''
  category: ''
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: pleomorphic myxoid liposarcoma; MPLPS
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 11
  num_turns: 99
  total_cost_usd: 7.809212500000002
  session_id: 3d6b2cbc-0f41-4a0f-a0b3-3304c7d07942
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 97
  retrieval_calls: 95
  assistant_text_blocks: 2
citation_count: 58
reference_validation:
  total_references: 76
  verified: 76
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 76
  on_topic: 24
  off_topic: 1
  off_topic_references:
  - PMID:39473659
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 46
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 8
  labels_variant: 3
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myxoid Pleomorphic Liposarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** pleomorphic myxoid liposarcoma; MPLPS
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myxoid Pleomorphic Liposarcoma** covering all of the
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

I'll load my research tools and begin retrieving sources on myxoid pleomorphic liposarcoma.

**Scope note / interpretation of the request.** The template left the MONDO ID, OMIM ID and causal gene blank, so I resolved the entity by name against ontology services in this session. Myxoid pleomorphic liposarcoma (MPLPS) is a **somatically driven sarcoma, not a Mendelian single-gene disorder**; its dominant recurrent driver gene is **TP53** (NCBI Gene 7157, 17p13.1 — retrieved from NCBI Gene), with near-universal co-occurring loss of **RB1** (NCBI Gene 5925, 13q14.2). A germline TP53 subset exists (Li–Fraumeni syndrome, OMIM #151623). **MONDO has no dedicated term for this entity** (verified by OLS4 query); the closest exact-match identifier is **NCIT:C176989**. I report that gap explicitly rather than assigning a MONDO ID that does not exist.

---

# Myxoid Pleomorphic Liposarcoma (MPLPS) — Comprehensive Disease Characteristics Report

*Compiled 4 December 2026. All claims below were retrieved during this session; sources are cited inline with PMIDs/DOIs/URLs.*

---

## 1. Disease Information

### Overview

Myxoid pleomorphic liposarcoma is an exceedingly rare, highly aggressive adipocytic malignancy defined by the **admixture of areas resembling conventional myxoid liposarcoma (MLPS) with high-grade pleomorphic liposarcoma (PLPS)-like foci**, in the **absence** of the genetic hallmarks of either of those tumours — i.e. no *FUS/EWSR1::DDIT3* fusion and no *MDM2*/*CDK4* amplification.

It was first delineated as **"pleomorphic myxoid liposarcoma"** by Alaggio and colleagues in 2009, within a series of 82 liposarcomas in patients under 22 years of age (PMID [19194281](https://pubmed.ncbi.nlm.nih.gov/19194281/), Am J Surg Pathol 2009;33(5):645-58, DOI 10.1097/PAS.0b013e3181963c9c). That paper described: *"Twelve tumors consisted of conventional myxoid liposarcoma and pleomorphic liposarcoma ('pleomorphic myxoid liposarcoma'); these arose in 4 males and 8 females (10 to 22 y of age) and often involved the mediastinum… Follow-up (10 patients) showed 7 dead of disease, 1 alive with disease, and 2 disease free."* The entity was formally recognised in the **5th edition (2020) WHO Classification of Soft Tissue and Bone Tumours** (Nishio, Nakayama & Aoki, Cancer Genomics Proteomics 2026;23(1):1-11, PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/), DOI 10.21873/cgp.20557).

The current most authoritative short definition comes from the largest series to date: *"Myxoid pleomorphic liposarcoma (MPLPS), a rare, aggressive liposarcoma subtype, is thought to occur chiefly in adolescents with a mediastinal predilection. MPLPS lack DDIT3 rearrangements or MDM2 amplification; a small number have recently been shown to harbor widespread copy-neutral loss of heterozygosity (cnLOH)."* (Ozcan et al., Mod Pathol 2026;39(11):101077, PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/), DOI 10.1016/j.modpat.2026.101077)

### Key identifiers

| Resource | Identifier | Verification in this session |
|---|---|---|
| **NCI Thesaurus** | **NCIT:C176989** — "Myxoid Pleomorphic Liposarcoma"; *"An exceptionally rare, aggressive adipocytic neoplasm, typically occurring in children and adolescents"*; semantic type Neoplastic Process; NCI_META_CUI CL1642772 | ✅ Retrieved via OLS4 / NCI EVS REST API |
| **ICD-O-3.2** | **8859/3** — new code/term added effective 1 Jan 2022 from the WHO 5th-edition review; flagged for use with sites C381–C383, C388 (mediastinum) | ⚠️ Retrieved from ICD-O-3.2 implementation documentation via search ([SHRI ICD-O-3 2022 updates PDF](https://shri.public-health.uiowa.edu/wp-content/uploads/2023/03/2022-dx-ICD-O-3-Updates.pdf)); corroborated by PathologyOutlines listing |
| **MONDO** | **No dedicated term.** Nearest ancestors: MONDO:0020562 (pleomorphic liposarcoma), MONDO:0005060 (liposarcoma), MONDO:0003587 (pediatric liposarcoma), MONDO:0003594 (mixed liposarcoma) | ✅ Confirmed absent by two OLS4 queries |
| **MeSH** | No MPLPS-specific descriptor; indexed under **D008080** (Liposarcoma) | ✅ OLS4 |
| **Disease Ontology** | No dedicated DOID retrieved; DOID:5702 (pleomorphic liposarcoma), DOID:5703 (mixed liposarcoma) | ✅ OLS4 |
| **Orphanet** | No MPLPS-specific ORPHA code retrieved. Parent: **ORPHA:99969** (pleomorphic liposarcoma); ORPHA:69078 (liposarcoma) | ⚠️ Via search of Orphanet pages |
| **ICD-11** | **Not verified.** Liposarcoma is coded by site + morphology (e.g. 2B59.Y + XH3EL0 reported for *myxoid* liposarcoma); no MPLPS-specific ICD-11 morphology code could be confirmed | ❌ ICD-11 browser query failed to return codes |
| **HPO (closest)** | HP:0012034 (Liposarcoma), HP:0012268 (Myxoid liposarcoma), HP:0100242 (Sarcoma), HP:0030448 (Soft tissue sarcoma) | ✅ OLS4 |

### Synonyms and alternative names

- **Myxoid pleomorphic liposarcoma** (WHO 5th ed. preferred term)
- **Pleomorphic myxoid liposarcoma** (original Alaggio 2009 designation; NCIT-listed synonym) — PMID [19194281](https://pubmed.ncbi.nlm.nih.gov/19194281/)
- **MPLPS**, **MPL**, **PML** (abbreviations used variably across the literature; "PML" is used in PMID [38074447](https://pubmed.ncbi.nlm.nih.gov/38074447/))

### Nature of the evidence base (individual-patient vs aggregated)

**Essentially all evidence is individual-patient-derived, from pathology-department case series and single case reports.** There are **no EHR-derived cohorts, no disease registry, and no population-based registry analyses specific to MPLPS** — a direct consequence of the ICD-O code (8859/3) only existing since 2022, meaning SEER/NPCR data predating that cannot separate MPLPS from other liposarcomas. The four substantive series total **50 patients**:

| Series | n | PMID |
|---|---|---|
| Alaggio et al. 2009 (Am J Surg Pathol) | 12 | [19194281](https://pubmed.ncbi.nlm.nih.gov/19194281/) |
| Creytens et al. 2021 (Mod Pathol) | 12 | [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/) |
| Dermawan et al. 2022 (Mod Pathol) | 8 | [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/) |
| Zheng et al. 2022 (Zhonghua Bing Li Xue Za Zhi) | 6 | [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/) |
| **Ozcan et al. 2026 (Mod Pathol)** — largest | **24** | [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/) |

A PubMed search for `"myxoid pleomorphic liposarcoma" OR "pleomorphic myxoid liposarcoma"` returned **53 total records** (all publication types) as of this session.

---

## 2. Etiology

### Disease causal factors

MPLPS is a **sporadic somatic neoplasm in most cases**, with a well-defined **germline-predisposed minority** (Li–Fraumeni syndrome). Three causal components are established:

**(a) Somatic TP53 inactivation — the single most consistent driver.** Dermawan et al. found *"Recurrent TP53 mutations were present in all 8 MPLPS cases"* (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)). Xie et al. independently found somatic *TP53* mutation by WES/Sanger in both intrathoracic MPLs in their 43-case series, concluding *"Further studies are needed to explore the role of TP53 in the pathogenesis of MPL"* (PMID [36059611](https://pubmed.ncbi.nlm.nih.gov/36059611/)). The 2026 review states: *"The most common genetic alteration is TP53 mutation in MPLPS… detected in an entire series of eight cases"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).

**(b) RB1 loss.** *"Deletions of RB transcriptional co-repressor 1 (RB1) have been observed in 25-67% of cases. RB1, located at chromosome 13q14.2, is an important tumor suppressor gene involved in the cell cycle"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). Creytens et al. reported *"Loss of nuclear RB expression… in 12/12 of cases"* by immunohistochemistry. Ozcan et al. found specific losses/gains involving the *RB1* locus in 12 of 24 cases (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)). Hofvander et al. documented *"homozygous loss of the RB1 locus"* in a paediatric case (PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/)).

**(c) Genome-wide loss of heterozygosity arising from near-haploidization.** This is the defining genomic signature. Hofvander et al. (Histopathology 2016;69(1):141-147, PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/)) described *"a hyperdiploid/hypotriploid karyotype"* originating from a **near-haploid ancestral clone**, concluding that development may be *"initiated by haploidization."* Dermawan et al. confirmed at scale: *"allele-specific copy number analysis revealed widespread loss of heterozygosity (80% of the genome on average) in MPLPS, but not in PLPS or MRLPS"* (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)). Ozcan et al.: *"Single-nucleotide polymorphism testing (n = 22) demonstrated cnLOH of >50% in 19 cases (86%), often with pseudohyperdiploidy"* (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)).

### Risk factors

**Genetic risk factors**

| Factor | Evidence |
|---|---|
| **Germline TP53 pathogenic/likely pathogenic variants (Li–Fraumeni syndrome, OMIM #151623)** — the only established heritable predisposition | Multiple independent reports: Sinclair et al. 2017, 15-year-old female with perineal tumour and pathogenic *TP53* (PMID [28160093](https://pubmed.ncbi.nlm.nih.gov/28160093/)); Zare et al. 2020, 34-year-old man with LFS and prior lymphoma (PMID [31559875](https://pubmed.ncbi.nlm.nih.gov/31559875/)); Watanabe et al. 2022, LFS patient with prior bilateral HER2-amplified breast cancers and anterior mediastinal MPLPS (PMID [36514176](https://pubmed.ncbi.nlm.nih.gov/36514176/)); Tseng et al. 2024, woman in her 20s with LFS and intra-abdominal sarcomatosis (PMID [38232999](https://pubmed.ncbi.nlm.nih.gov/38232999/)); Zheng et al. 2022, germline *TP53* p.R248W in 1/6 (PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)); Rodriguez et al. 2022, pleomorphic myxoid liposarcoma among head-and-neck LFS tumours in children (PMID [33971750](https://pubmed.ncbi.nlm.nih.gov/33971750/)). Ozcan et al.: *"Two patients had clinical features of Li-Fraumeni syndrome or a germline TP53 mutation"* (2/24, 8%) (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)). The 2026 review tabulates **7 reported MPLPS patients with LFS** (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). |
| **Germline RB1** | **No evidence.** A ClinVar query for `RB1[gene] AND "Li-Fraumeni"` returned **0 records**. *RB1* involvement in MPLPS is somatic only. |
| **Susceptibility loci / GWAS** | **None.** No GWAS, PheGenI or polygenic risk data exist for this entity — it is far too rare. |
| **Modifier genes** | **None identified.** |

**Environmental risk factors**

- **Age:** historically a disease of children and young adults (<30 years), but the age range is now known to be far wider — Ozcan et al. report **5 to 85 years, median 46** (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)).
- **Sex:** direction of effect is **unsettled** — see §9.
- **No established exogenous risk factor.** No toxin, radiation, occupational, dietary or infectious exposure has been linked to MPLPS in any retrieved report. For liposarcoma generally, Bock et al. (Int J Environ Res Public Health 2020;17(8):2710, PMID [32326423](https://pubmed.ncbi.nlm.nih.gov/32326423/)) found incidence rising 19% nationally 2001–2016 (annual percent change 1.43%, 95% CI 1.12–1.74), steeper in males (1.67% vs 0.89%) and retroperitoneal sites (1.94% vs 0.58%), and concluded *"genetic and environmental factors may contribute to disease development"* — but named no specific exposure.
- **Prior therapeutic radiation** is a general risk factor for soft tissue sarcoma and is of special concern in *TP53* carriers (Achatz et al. 2025, PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)) — see §13. **No radiation-induced MPLPS case was retrieved.**

### Protective factors

**No genetic or environmental protective factors have been identified for MPLPS.** No gnomAD-based protective-allele analysis, dietary study, or chemopreventive intervention exists for this entity. This is a true evidence gap, not a negative finding.

### Gene–environment interactions

**No MPLPS-specific GxE data exist.** The one mechanistically relevant interaction, inferred from the parent syndrome rather than demonstrated in MPLPS, is **germline *TP53* × ionising radiation**: Achatz et al. state that in *TP53* P/LP carriers *"efforts should be made to avoid exposure where feasible,"* citing *"Trp53-mutant mouse models of LFS by Kasper and colleagues suggest accelerated tumor formation upon exposure to genotoxic agents, and platinum-induced genomic signatures have been observed in secondary tumor tissues of patients with LFS previously treated with these agents"* (PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)). **Applying this to MPLPS is inference, not observation.** CTD and PheGenI contain no MPLPS entries.

---

## 3. Phenotypes

MPLPS produces **no systemic or syndromic phenotype**; its clinical manifestations are entirely those of a large, rapidly growing, deep soft-tissue mass plus the consequences of its anatomic location and metastases.

### Core phenotypes

| Phenotype | Type | HPO suggestion | Onset | Severity | Progression | Frequency | QoL impact |
|---|---|---|---|---|---|---|---|
| **Deep soft-tissue mass (liposarcoma)** | Physical manifestation / neoplasm | **HP:0012034** (Liposarcoma); **HP:0012268** (Myxoid liposarcoma); **HP:0030448** (Soft tissue sarcoma); **HP:0100242** (Sarcoma) | Childhood to late adulthood (5–85 y) | Severe | Progressive | **100%** (defining) | Dominant; drives all downstream morbidity |
| **Mediastinal mass** | Clinical sign / imaging | **HP:0033823** (Mediastinal mass); **HP:0033827** (Anterior mediastinal mass); **HP:0033829** (Posterior mediastinal mass); **HP:0033822** (Mass on thoracic imaging); **HP:0034501** (Widened mediastinum) | As above | Severe | Progressive | **~50%** (12/24 mediastinum/thorax, Ozcan 2026, PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/); 7/8 in Dermawan 2022, PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)) | Severe — airway/cardiac compression |
| **Respiratory distress / noisy breathing** | Symptom | **HP:0002098** (Respiratory distress) | Variable; reported in infancy | Severe when present | Progressive | Not quantified; documented in mediastinal/thoracic cases | Severe |
| **Pericardial effusion / cardiac compression** | Clinical sign | **HP:0001698** (Pericardial effusion) | Adult | Life-threatening | Acute-on-progressive | Rare (single case) | Severe |
| **Painless palpable mass** | Symptom | ID not retrieved | Any | Mild at presentation | Progressive | Common in extremity/trunk cases | Moderate (delays diagnosis) |
| **Abdominal pain / increased girth** | Symptom | ID not retrieved | Adult | Moderate–severe | Progressive | Seen in intra-abdominal/retroperitoneal cases | Moderate–severe |
| **Distant metastasis (lung, bone, soft tissue)** | Clinical sign | ID not retrieved (no suitable HPO metastasis term found) | Months–years post-diagnosis | Severe | Progressive | **33% (8/24)** Ozcan 2026; **50% (4/8)** Dermawan 2022; **100% (6/6 with follow-up)** Creytens 2021 | Severe; terminal |

### Supporting clinical detail

- **Tumour size at presentation is large.** *"The median tumor size is 12.5 cm, with a range from 4.8 to 18.0 cm"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). Zheng et al. report 3.8–16.0 cm (mean 11.8 cm) in 6 cases (PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)).
- **Symptoms are site-determined.** *"The presenting symptoms are typically related to the location of origin"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).
- **Infant presentation:** a 12-month-old presented with *"insidious onset of noisy breathing and respiratory distress not relieved by supplemental oxygen via face mask,"* with *"dullness and decreased air entry on the left chest"* and CT showing *"a large solid mass occupying the left hemithorax and displacing the mediastinum to the right"* (Gami et al., Int J Surg Case Rep 2021;87:106365, PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/)).
- **Pericardial presentation:** a 56-year-old man presented with pleuritic chest pain, initially diagnosed as acute pericarditis with presumed traumatic haemorrhagic effusion; repeat imaging revealed *"an encasing pericardial mass causing severe left atrial compression and functional mitral stenosis"* (Lo et al., JACC Case Rep 2026;31(16):107415, PMID [41854570](https://pubmed.ncbi.nlm.nih.gov/41854570/)).
- **Extremity/trunk presentation:** painless progressively enlarging masses — e.g. a 24-year-old woman with *"a painless palpable mass in her right shoulder"* (9.0 × 7.0 × 4.0 cm, teres minor muscle; PMID [36343027](https://pubmed.ncbi.nlm.nih.gov/36343027/)); a 35-year-old man with *"a 5-month history of a painless, progressively enlarging mass on the right posterior aspect of chest"* (PMID [40129807](https://pubmed.ncbi.nlm.nih.gov/40129807/)); an 83-year-old man with *"a two-year history of progressive cervical-thoracic swelling"* and an 8.6 × 6.4 × 7.6 cm paravertebral mass infiltrating trapezius, rhomboid, subscapularis and latissimus dorsi (PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/)).

### Laboratory abnormalities

MPLPS has **no diagnostic serum biomarker**. One paraneoplastic laboratory abnormality is documented: **acquired isolated factor VII deficiency** in a 21-year-old man with mediastinal MPLPS, with *"elevated International normalized ratio (INR) and a severe reduction in FVII coagulant activity"* and exclusion of an acquired inhibitor; coagulation normalised after resection and FVII declined again at recurrence (Aljabry et al., Medicine 2023;102(52):e36621, PMID [38206721](https://pubmed.ncbi.nlm.nih.gov/38206721/)). **LOINC/SNOMED coding and a reported frequency are not available — this is a single case.**

A second laboratory/pathology finding: **bone marrow metastasis** detectable on marrow examination (Sung et al., Int J Lab Hematol 2026, PMID [43004780](https://pubmed.ncbi.nlm.nih.gov/43004780/) — no abstract available).

### Behavioural phenotypes

**Not applicable.** No DSM/RDoC-codable behavioural phenotype is associated with MPLPS.

### Quality of life

**No MPLPS-specific QoL data exist.** No EQ-5D, SF-36, PROMIS or EORTC QLQ-C30/QLQ-SARC results for this entity were retrieved. The only functional-outcome statements available are narrative single-case reports — e.g. after en bloc resection and pedicled flap reconstruction, an 83-year-old patient *"was discharged with preserved functional mobility and no wound complications"* (PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/)). **Treat the QoL field as empty for this entity.**

---

## 4. Genetic / Molecular Information

### Causal genes

| Gene | HGNC-style symbol | NCBI Gene ID | Locus | Role in MPLPS |
|---|---|---|---|---|
| **TP53** | TP53 | **7157** | **17p13.1** | Dominant somatic driver; germline in LFS subset. NCBI Gene summary: *"This gene encodes a tumor suppressor protein containing transcriptional activation, DNA binding, and oligomerization domains."* |
| **RB1** | RB1 | **5925** | **13q14.2** | Near-universal somatic loss. NCBI Gene summary: *"The protein encoded by this gene is a negative regulator of the cell cycle and was the first tumor suppressor gene found."* |
| *MDM2* | MDM2 | 4193 | 12q15 | **Characteristically NOT amplified** — exclusion criterion |
| *CDK4* | CDK4 | 1019 | 12q14.1 | **Characteristically NOT amplified** — exclusion criterion |
| *DDIT3* | DDIT3 | — (ID not retrieved) | 12q13.3 | **Characteristically NOT rearranged** — exclusion criterion |

*(Gene IDs and loci retrieved from NCBI Gene esummary. HGNC IDs and OMIM gene MIM numbers were not independently retrieved in this session and are therefore not asserted.)*

### Pathogenic variants

**Variant classification and type**

- **TP53 — somatic, in essentially all cases.** Dermawan 2022: all 8/8. Xie 2022: both MPLs by WES/Sanger. Variant types are not systematically catalogued across the series; the one specific variant repeatedly named is the hotspot missense **p.Arg248Trp**.
- **ClinVar record for TP53 p.Arg248Trp** (retrieved via ClinVar esummary):
  - **VCV000012347.85** — `NM_000546.6(TP53):c.742C>T (p.Arg248Trp)`; single nucleotide variant; missense; **germline classification "Pathogenic," reviewed by expert panel**, last evaluated 2024-08-05; conditions include **Li-Fraumeni syndrome**, breast phyllodes tumour, SHH-activated *TP53*-mutant medulloblastoma, H3 G34-mutant diffuse glioma. **gnomAD (exomes) allele frequency 0.00000–0.00001; ExAC 0.00001.**
  - **VCV000437017.6** — `NM_000546.6(TP53):c.741_742delinsTT (p.Arg248Trp)`; indel; missense; **Likely pathogenic** (single submitter, 2017-03-31); condition: Li-Fraumeni syndrome; no frequency data.
  - This variant was reported as a **germline** finding in 1 of 6 MPLPS patients by Zheng et al.: *"TP53 (p.R248w) germline mutation was found in one case"* (PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)).
- **RB1 — somatic deletion.** Mono- and biallelic. Hofvander et al. documented *"homozygous loss of the RB1 locus"* (PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/)). Creytens et al. reported loss of 13q14 including *RB1* and flanking genes *RCBTB2*, *DLEU1*, *ITM2B*. *(The sub-counts circulating in secondary summaries — monoallelic RB1 deletion by FISH in 8/12, 13q14 loss in 4/8 analysed — were retrieved only from secondary summaries of PMID 34168281 and are flagged as unverified against the primary full text.)*

**Somatic vs germline summary**

| Origin | Genes | Frequency |
|---|---|---|
| **Somatic** | *TP53*, *RB1*, *ATRX*, *PTEN*, *CYSLTR2*, *KMT2D*; amplifications of *MYC*, *CEBPA*, *CCNE1*; rare fusions | Dominant mode |
| **Germline** | *TP53* only | ~8% in the largest series (2/24, PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)); 7 LFS-associated MPLPS patients tabulated in the 2026 review |

**Additional recurrent somatic alterations** (from the 2026 review, PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)):
- *ATRX* ~12%, *CYSLTR2* ~25%, *PTEN* ~12%
- Amplifications of *MYC*, *CEBPA*, *CCNE1* in a subset
- **c-MYC amplification** detected in an LFS-associated anterior mediastinal MPLPS, where the authors concluded *"c-myc amplification may indicate that the present liposarcoma is an LFS-related tumor"* (Watanabe et al., Diagn Pathol 2022;17(1):93, PMID [36514176](https://pubmed.ncbi.nlm.nih.gov/36514176/))
- **Rare gene fusions:** *"CREB5::TERT fusion and ETV1::LFNG rearrangement"* in one case (Shen et al., J Clin Pathol 2024;77(5):358-362, PMID [38123348](https://pubmed.ncbi.nlm.nih.gov/38123348/))
- *KMT2D* mutation in one paediatric case (PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/))

**Functional consequences:** both *TP53* and *RB1* events are **loss-of-function / tumour-suppressor inactivation**. *TP53* hotspot missense variants such as p.R248W additionally exert **dominant-negative and gain-of-function** effects in the broader p53 literature; **this was not directly demonstrated in MPLPS material in any retrieved study.**

**Allele frequencies:** gnomAD data apply only to the germline *TP53* variants (see ClinVar frequencies above). Somatic variants have no population allele frequency by definition. **A COSMIC/TCGA query specific to MPLPS was not possible — the entity is absent from TCGA.**

### Modifier genes

**None identified.**

### Epigenetic information

DNA methylation profiling is the single most informative epigenetic datum for this entity:

- Creytens et al.: *"myxoid pleomorphic liposarcomas and conventional pleomorphic liposarcomas formed a common methylation cluster, which segregated from conventional myxoid liposarcomas"* — the basis for the paper's subtitle, *"suggesting a possible relationship with conventional pleomorphic liposarcoma"* (PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/)).
- The 2026 review concurs: methylation profile *"similar to pleomorphic liposarcoma; epigenetically closely related"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).
- Methylation-based classifiers may fail on pleomorphic lipogenic tumours: Kojima et al. reported one *RB1*-deleted, Rb-null tumour that *"was unclassifiable using DNA methylation-based methods"* (PMID [37704823](https://pubmed.ncbi.nlm.nih.gov/37704823/)).

**No MPLPS-specific histone-modification, ChIP-seq, ENCODE or Roadmap Epigenomics data exist.** Liposarcoma-wide epigenetic findings (promoter hypermethylation of *KLF4*, *CEBPA*, *CDKN2A*; *HDAC1* mutations in DDLPS; *APC* CpG methylation in 45% of myxoid/round-cell liposarcomas) are reviewed by Lesovaya et al., Cancers 2024;16(2):271 (PMID [38254762](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813500/)) but **have not been tested in MPLPS**.

### Chromosomal abnormalities

This is the dominant molecular layer in MPLPS.

| Abnormality | Detail | Source |
|---|---|---|
| **Genome-wide / copy-neutral LOH** | *"widespread loss of heterozygosity (80% of the genome on average) in MPLPS, but not in PLPS or MRLPS"*; *"cnLOH of >50% in 19 cases (86%), often with pseudohyperdiploidy"* | PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/); PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/) |
| **Near-haploidization followed by genome duplication** | *"a hyperdiploid/hypotriploid karyotype"* derived from a *"near-haploid ancestral clone"*; *"numerical chromosome aberrations potentially initiated by haploidization"* | PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/) |
| **Recurrent gains** | Chromosomes **1/1q, 6–8, 18–21**; amplifications of **1, 19, 21** | PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/); PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/); PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/) |
| **Recurrent losses** | Chromosomes **13 (incl. 13q14/RB1), 16, 17**; Ozcan et al. additionally report **loss of chromosome 14** | PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/); PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/) |
| **Absent abnormalities (diagnostically decisive)** | **No** t(12;16)/t(12;22) *FUS/EWSR1::DDIT3*; **no** 12q13-15 *MDM2*/*CDK4* amplification | All series; Zheng et al. 6/6 negative (PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)) |

**Important caveat on uniformity:** Ozcan et al. found *"2 otherwise-typical tumors did not have widespread cnLOH"* and one with 38% — so **cnLOH is a strong but not absolute criterion** (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)). Intratumoural genetic heterogeneity has also been documented (Tan et al., Pathology 2024;56(1):138-141, PMID [37657991](https://pubmed.ncbi.nlm.nih.gov/37657991/) — orbital MPLPS, "intratumoural genetic similarities and heterogeneity"; no abstract available).

---

## 5. Environmental Information

- **Environmental factors:** **None identified for MPLPS.** CTD, TOXNET and EPA databases contain no entry for this entity. No toxin, radiation, pollution or occupational exposure has been reported in any of the ~50 published patients.
- **Lifestyle factors:** **None identified.** No smoking, diet, alcohol or exercise association has been reported. (One case report incidentally notes the patient was a gym trainer — PMID [40129807](https://pubmed.ncbi.nlm.nih.gov/40129807/) — which carries no etiologic weight.)
- **Infectious agents:** **Not applicable.** MPLPS has no known infectious etiology or trigger.

**The honest summary for this section: MPLPS has no established environmental etiology. Its causation, as currently understood, is entirely genomic.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain: initiating lesion → clinical manifestation

The chain below is assembled from the genomic data in Hofvander 2016 (PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/)), Creytens 2021 (PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/)), Dermawan 2022 (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)) and Ozcan 2026 (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)). **Steps marked [INFERRED] are reconstructions of event order from cross-sectional genomic snapshots; no longitudinal or functional study of MPLPS tumorigenesis exists.**

1. **Initiating lesion — p53 pathway inactivation.** Either (a) a **germline** *TP53* P/LP variant (LFS branch, ~8% of cases) present in every cell from conception, or (b) a **somatic** *TP53* mutation acquired in a mesenchymal/adipocytic progenitor (sporadic branch, the majority). → **leads to** loss of p53-mediated DNA-damage checkpoint arrest and apoptosis (GO:0072331 signal transduction by p53 class mediator; GO:0072332 intrinsic apoptotic signalling pathway by p53 class mediator).

2. **Loss of the p53 checkpoint permits survival of cells with catastrophic chromosome missegregation** → **results in** tolerance of massive aneuploidy that would otherwise be eliminated. **[INFERRED — the permissive role of p53 loss here is extrapolated from general cancer genomics, not demonstrated in MPLPS.]**

3. **Near-haploidization of the ancestral clone** — simultaneous or successive loss of one copy of most chromosomes → **results in** a near-haploid genome. Hofvander et al.: the hyperdiploid/hypotriploid karyotype *"originat[ed] from a near-haploid ancestral clone"* (PMID [26647907](https://pubmed.ncbi.nlm.nih.gov/26647907/)).

4. **Whole-genome duplication of the near-haploid clone** → **produces** the observed **pseudohyperdiploid / hyperdiploid-to-hypotriploid karyotype that retains genome-wide copy-neutral LOH** (~80% of the genome). This is the entity's genomic signature and the step that reconciles "near-haploid origin" with "hyperdiploid final karyotype." **[INFERRED order — supported by the co-occurrence of near-normal/elevated ploidy with pervasive cnLOH, as noted in Ozcan et al.'s "cnLOH… often with pseudohyperdiploidy."]** The same successive-WGD-plus-genome-wide-LOH pattern is described more generally for undifferentiated soft tissue sarcomas by Dermawan & Rubin, J Pathol 2023;260(5):637-648 (PMID [37345731](https://pubmed.ncbi.nlm.nih.gov/37345731/)).

5. **Branch point — genome-wide LOH unmasks recessive tumour-suppressor alleles across the genome, most consequentially *RB1* at 13q14.2** → **results in** biallelic *RB1* inactivation and **complete loss of nuclear Rb protein** (12/12 by IHC, Creytens et al.). The same LOH mechanism simultaneously fixes the *TP53* lesion in a hemizygous/homozygous state (chromosome 17 loss is recurrent).

6. **Loss of Rb de-represses E2F transcription factors** → **leads to** unrestrained **G1→S cell-cycle transition** and high proliferative index (Ki-67 50–95%, Zheng et al., PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)). The reciprocal **accumulation of p16^INK4a** — manifest as diffuse p16 immunostaining — is the futile negative-feedback signature of an Rb-null cell, since p16 acts upstream of Rb. NCBI Gene for *RB1*: *"a negative regulator of the cell cycle… The protein stabilizes chromatin structure and binds the transcription factor E2F1."*

7. **Secondary/co-operating alterations layer on.** Amplification of *MYC*, *CCNE1*, *CEBPA*; alterations in *ATRX* (telomere maintenance), *PTEN* (PI3K–AKT pathway restraint), *CYSLTR2*; rare *CREB5::TERT* fusion (telomere maintenance) → **further drive** proliferation, replicative immortality and survival signalling (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/); PMID [38123348](https://pubmed.ncbi.nlm.nih.gov/38123348/); PMID [36514176](https://pubmed.ncbi.nlm.nih.gov/36514176/)).

8. **The transformed progenitor retains a partially executed adipocytic differentiation programme** (GO:0045444 fat cell differentiation) → **produces** the defining biphasic morphology: myxoid stroma with plexiform/"chicken-wire" capillaries and univacuolated lipoblasts on one hand, and hypercellular high-grade pleomorphic foci with multivacuolated bizarre lipoblasts on the other. Dermawan: *"myxoid areas with plexiform vasculature admixed with uni- and/or multivacuolated pleomorphic lipoblasts"* (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)). **Critically, both components share the same genome:** *"both MLPS-like and PLPS-like areas showed similarly complex copy-number alteration profiles, including widespread loss of heterozygosity"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)) — i.e. the biphasic appearance is **phenotypic plasticity within one clone, not collision of two tumours.**

9. **Unrestrained clonal expansion in deep soft tissue** → **produces** a large (median 12.5 cm), ill-defined, unencapsulated, multilobulated infiltrative mass.

10. **Local mass effect and invasion** → **causes** the site-determined clinical syndrome: in the mediastinum, compression of airway, great vessels, left atrium and pericardium (*"invasion of surrounding anatomic structures, including chest wall, pleura, spine, and large vessels"*, PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)); elsewhere, muscle infiltration and painless swelling.

11. **Early haematogenous dissemination** → **leads to** metastasis to **lung, bone and soft tissue** (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)), with rare brain (PMID [40686826](https://pubmed.ncbi.nlm.nih.gov/40686826/)) and bone-marrow (PMID [43004780](https://pubmed.ncbi.nlm.nih.gov/43004780/)) involvement.

12. **Metastatic and locally destructive disease, poorly responsive to systemic therapy** → **causes death**, median survival 12 months among those dying of disease in the largest series (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)).

**Upstream vs downstream:** Steps 1–4 (p53 loss, haploidization, WGD) are **upstream initiating events**. Steps 5–7 (*RB1* loss, E2F de-repression, secondary amplifications) are **mid-stream proliferative drivers**. Steps 8–12 are **downstream phenotypic and clinical consequences**.

### Checklist of mechanistic domains

**Molecular pathways**
- **p53 tumour-suppressor pathway** — the primary lesion (GO:0072331; GO:1901797 negative regulation of signal transduction by p53 class mediator).
- **RB1–E2F / CDK4-CCND-CDKN2A cell-cycle axis** — universally disrupted. Lesovaya et al. note for pleomorphic liposarcoma: *"deletion of 13q14.2-5 (containing the tumor-suppressor gene RB1) in up to 50%"* and *"TP53 mutations are observed in 60% of PLPS patients"* (PMID [38254762](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813500/)).
- **PI3K–AKT–mTOR** — implicated only indirectly via *PTEN* alteration (~12%, PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). Lesovaya et al. note the crosstalk: *"PTEN protects p53 from MDM2-mediated degradation."*
- **MDM2–p53 axis** — notably **bypassed**: unlike WDLPS/DDLPS where *"amplification of MDM2 results in the inactivation of p53,"* MPLPS inactivates *TP53* directly by mutation (PMID [38254762](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813500/)).
- **Adipogenic transcriptional programme (PPARG / CEBPA / KLF4)** — *CEBPA* amplification is reported in a subset of MPLPS (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)); in other liposarcomas *"CCAAT/enhancer binding protein (CEBPA) and PPAR-γ are reported to be downregulated"* (PMID [38254762](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813500/)). **The direction and functional role of CEBPA alteration in MPLPS specifically are unresolved.**
- **Telomere maintenance** — *ATRX* alteration and a *CREB5::TERT* fusion suggest both ALT and telomerase routes are used, in different tumours.
- **No KEGG/Reactome/WikiPathways entry is specific to MPLPS.**

**Cellular processes**
- Cell-cycle dysregulation (G1/S checkpoint loss) — primary.
- Apoptosis evasion — secondary to p53 loss.
- Chromosomal instability / aneuploidy tolerance — the hallmark process.
- Adipocytic differentiation, partially executed (GO:0045444; GO:0045598 regulation of fat cell differentiation).
- **Autophagy, senescence and inflammation have not been studied in MPLPS.**

**Protein dysfunction**
- **p53:** loss of function by truncating/missense mutation; hotspot missense (p.R248W) in the DNA-binding domain abolishes sequence-specific DNA binding. NCBI Gene: p53 *"responds to cellular stress by regulating target genes involved in cell cycle control, programmed cell death, and DNA repair."*
- **Rb:** complete absence of nuclear protein — the most reproducible protein-level abnormality (12/12 cases by IHC).
- **No MPLPS-specific structural biology (PDB, AlphaFold, InterPro) work exists.**

**Metabolic changes**
- **Not studied.** No metabolomics, lipidomics, HMDB or Metabolomics Workbench data exist for MPLPS. Yuan & Liu note generally for liposarcoma that *"the cellular origin—whether naive preadipocytes or dedifferentiated mature adipocytes—remains unclear, as do metabolic characteristics"* (PMID [38548619](https://pubmed.ncbi.nlm.nih.gov/38548619/)).

**Immune system involvement**
- **Minimally studied.** One imaging study inferred stromal biology: 18F-FAPI-04 PET/CT of a brain metastasis revealed *"a distinct 'Halo Sign,' reflecting the infiltration characteristics of cancer-associated fibroblasts (CAFs) within this rare tumor type"* (PMID [40686826](https://pubmed.ncbi.nlm.nih.gov/40686826/)). Immune-microenvironment characterisation exists only in mouse models of other liposarcoma subtypes (§15).

**Tissue damage mechanisms**
- Direct **compression and invasion** of adjacent structures, plus tumour necrosis within high-grade foci (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). **Not oxidative stress, ischaemia or fibrosis in the classical sense** — this is a space-occupying, invasive malignancy.

**Biochemical abnormalities**
- No enzyme deficiency, receptor defect or channelopathy. The one documented biochemical derangement is the paraneoplastic **acquired factor VII deficiency** (PMID [38206721](https://pubmed.ncbi.nlm.nih.gov/38206721/)); its mechanism was not established (acquired inhibitor was excluded).

**Molecular profiling status**

| Modality | MPLPS data available? |
|---|---|
| Genomics (SNP array, WES, targeted NGS, karyotype) | ✅ Yes — the core evidence base |
| DNA methylation / epigenomics | ✅ Yes — clusters with PLPS (PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/)) |
| Transcriptomics / RNA-seq | ❌ **No MPLPS-specific dataset in GEO/ArrayExpress retrieved** |
| Proteomics | ❌ None |
| Metabolomics | ❌ None |
| Lipidomics | ❌ None (strikingly, for an adipocytic tumour) |
| Single-cell / spatial transcriptomics | ❌ None |
| Multi-omics integration (TCGA/ICGC/cBioPortal) | ❌ Entity absent from TCGA |
| CRISPR/RNAi functional screens (DepMap) | ❌ No MPLPS cell line exists |

### Suggested ontology terms for mechanism

- **GO (biological process):** GO:0072331 (signal transduction by p53 class mediator); GO:0072332 (intrinsic apoptotic signalling pathway by p53 class mediator); GO:1901797 / GO:1901798 (negative/positive regulation of signal transduction by p53 class mediator); GO:0043517 / GO:0043518 (positive/negative regulation of DNA damage response, signal transduction by p53 class mediator); GO:0045444 (fat cell differentiation); GO:0045598 (regulation of fat cell differentiation); GO:0045599 (negative regulation of fat cell differentiation)
- **CL (cell types):** CL:0000136 (adipocyte); CL:0000448 (white adipocyte); CL:0000134 (mesenchymal stem cell)

---

## 7. Anatomical Structures Affected

### Organ level

**Primary sites** — note that the anatomic distribution is substantially broader than originally believed. Ozcan et al.'s 24-case series (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)) gives the best current distribution:

| Site | n (of 24) | UBERON |
|---|---|---|
| **Mediastinum / thorax** | **12 (50%)** | **UBERON:0003728** (mediastinum); UBERON:0008820 (anterior mediastinum); UBERON:0008822 (posterior mediastinum); UBERON:0015458 (mediastinal fat pad) |
| Trunk | 3 | UBERON:0016416 (anterior chest) and related |
| Head and neck | 3 | — |
| Intra-abdominal (various) | 3 | — |
| Retroperitoneum / pelvis | 2 | — |
| Extremity | 1 | — |

Their conclusion: *"the age range and anatomical distribution of MPLPS are considerably wider than has been previously appreciated, including tumors arising in the elderly and various nonmediastinal locations."*

Additional documented primary sites from case reports:
- **Orbit** (PMID [37657991](https://pubmed.ncbi.nlm.nih.gov/37657991/))
- **Falciform ligament** (PMID [36518639](https://pubmed.ncbi.nlm.nih.gov/36518639/))
- **Spermatic cord** — first report at this site (PMID [39192930](https://pubmed.ncbi.nlm.nih.gov/39192930/))
- **Teres minor muscle / shoulder** — first report at this site (PMID [36343027](https://pubmed.ncbi.nlm.nih.gov/36343027/))
- **Pericardium** (PMID [41854570](https://pubmed.ncbi.nlm.nih.gov/41854570/))
- **Chest wall / fifth rib** in infancy (PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/))
- **Paraspinal/cervico-thoracic muscles** (PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/))
- **Inguinal region** (PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/))
- **Perineum, back, abdomen, cheek, thigh** (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/))

**Secondary organ involvement (metastatic):** lung, bone, soft tissue (most common, PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)); **brain** (PMID [40686826](https://pubmed.ncbi.nlm.nih.gov/40686826/)); **bone marrow** (PMID [43004780](https://pubmed.ncbi.nlm.nih.gov/43004780/)); **peritoneum** as diffuse sarcomatosis (PMID [38232999](https://pubmed.ncbi.nlm.nih.gov/38232999/)).

**Body systems involved:** musculoskeletal/soft tissue (primary); respiratory and cardiovascular (secondary, via mediastinal/pericardial mass effect); digestive (intra-abdominal/retroperitoneal cases); nervous (brain metastasis); haematopoietic (marrow metastasis; paraneoplastic coagulopathy); reproductive (spermatic cord); visual (orbit).

### Tissue and cell level

- **Tissue type:** connective tissue — specifically **adipose tissue (UBERON:0001013; white adipose tissue UBERON:0001347)** and deep soft tissue, including skeletal muscle when infiltrated (UBERON:0019143 intramuscular adipose tissue).
- **Cell populations:** the neoplastic population comprises **lipoblasts** (uni- and multivacuolated), bland round-to-oval cells in the myxoid component, and markedly atypical spindle/pleomorphic cells with bizarre multinucleated forms in the high-grade component (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/); PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). A rhabdoid-cell variant is described (PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/)).
- **Suggested CL terms:** **CL:0000136** (adipocyte) — the differentiated counterpart; **CL:0000448** (white adipocyte); **CL:0000134** (mesenchymal stem cell) — candidate progenitor. **The true cell of origin is unknown**; Yuan & Liu state for liposarcoma generally that *"the cellular origin—whether naive preadipocytes or dedifferentiated mature adipocytes—remains unclear"* (PMID [38548619](https://pubmed.ncbi.nlm.nih.gov/38548619/)).
- **Stromal/accessory cells:** plexiform ("chicken-wire") capillary network — endothelial cells; cancer-associated fibroblasts inferred from FAPI-PET uptake (PMID [40686826](https://pubmed.ncbi.nlm.nih.gov/40686826/)).

### Subcellular level

- **Nucleus (GO cellular component — nucleus):** the critical compartment. Loss of *nuclear* Rb protein is the IHC readout; abnormal nuclear p53 accumulation or complete nuclear absence ("null" pattern) reflects *TP53* mutation; nuclear pleomorphism, macronucleoli and coarse chromatin define the high-grade component.
- **Cytoplasm / lipid droplets:** intracytoplasmic lipid vacuoles indenting the nucleus define lipoblasts — the morphological signature of adipocytic differentiation.
- **Extracellular myxoid matrix:** mucopolysaccharide-rich stroma (CHEBI:16336 hyaluronic acid is the canonical component; **its specific measurement in MPLPS was not retrieved**).

### Localization and lateralization

- **Unilateral and unifocal at presentation** in essentially all reported cases.
- **No lateralization preference** has been reported.
- **Deep-seated**, not superficial/cutaneous — an important distinction from myxofibrosarcoma, which is typically subcutaneous (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).

---

## 8. Temporal Development

### Onset

- **Age of onset:** historically described as children and young adults (<30 years), but **this has been substantially revised**. The authoritative current figures:
  - Alaggio 2009: 10–22 years (series restricted to <22 y by design) — PMID [19194281](https://pubmed.ncbi.nlm.nih.gov/19194281/)
  - Dermawan 2022: median 32 years, **range 10–68** — PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)
  - Zheng 2022: 26–74 years, mean 53.8 — PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)
  - **Ozcan 2026: 5–85 years, median 46** — PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)
  - Youngest reported: **12-month-old infant** — PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/)
  - Oldest reported: **85 years** (Ozcan series); an 83-year-old case is separately detailed — PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/)
- **Onset pattern:** **insidious then rapidly progressive.** Clinical histories range from 5 months (PMID [40129807](https://pubmed.ncbi.nlm.nih.gov/40129807/)) to 2 years (PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/)) of a growing mass before diagnosis; in an infant the onset was described as *"insidious"* (PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/)). Deep-seated location means tumours reach large size (median 12.5 cm) before detection.
- **Congenital cases:** none reported.

### Progression

- **Staging:** MPLPS is staged by the **AJCC soft tissue sarcoma system** and graded by **FNCLCC** (French Federation of Cancer Centers Sarcoma Group). Reported grades: Alaggio 2009 — grade 2 in 4/12, **grade 3 in 8/12** (PMID [19194281](https://pubmed.ncbi.nlm.nih.gov/19194281/)); Choi et al. — *"histologic grade of 3 according to the French Federation of Cancer Centers Sarcoma Group system"* (PMID [36343027](https://pubmed.ncbi.nlm.nih.gov/36343027/)). **MPLPS has no disease-specific staging system.**
- **Progression rate: rapid.** In an African pygmy hedgehog the lesions *"rapidly increased within a month"* (PMID [36423091](https://pubmed.ncbi.nlm.nih.gov/36423091/)); in human series the median time to death among decedents is **12 months** (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)) and median overall survival is reported as **~22.6 months** (Fadaei et al., Histol Histopathol 2024;39(9):1101-1108, PMID [38450446](https://pubmed.ncbi.nlm.nih.gov/38450446/)).
- **Course pattern: progressive, with a relapsing–progressive pattern after resection.** Local recurrence rate **40–50%** (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)); 6/24 local recurrences and 8/24 distant metastases in Ozcan et al.
- **Typical recurrence timing:** 5 months post-resection in one mediastinal case (PMID [38074447](https://pubmed.ncbi.nlm.nih.gov/38074447/)); 6 months in another (PMID [38206721](https://pubmed.ncbi.nlm.nih.gov/38206721/)); thoracic metastasis at 24 months despite adjuvant chemotherapy in a 10-year-old (PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/)).
- **Duration:** not a chronic lifelong condition — it is an **acute-trajectory malignancy**, typically fatal within 1–4 years in those who die of disease, or cured by complete resection in a minority.

### Patterns

- **Remission:** **treatment-induced only.** No spontaneous regression has been reported. Durable remission follows R0 resection in a subset — e.g. NED at 18 months after complete resection without chemotherapy or radiotherapy (PMID [38123348](https://pubmed.ncbi.nlm.nih.gov/38123348/)); NED at 7 months after R0 excision plus adjuvant RT (PMID [40129807](https://pubmed.ncbi.nlm.nih.gov/40129807/)); 6/22 alive without disease in Ozcan et al.
- **Critical window for intervention:** the only identified one is **achieving a negative-margin (R0) resection at the first operation.** *"Surgical excision with negative margins (R0, no microscopic residual tumor)"* is the stated standard (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). In LFS carriers, the surveillance window begins at birth (§13).

---

## 9. Inheritance and Population

### Epidemiology

**MPLPS-specific incidence and prevalence figures do not exist.** No Orphanet prevalence class, GBD estimate, or registry rate could be retrieved for this entity. The reasons are structural: the ICD-O code 8859/3 dates only from 2022, and roughly 50 cases are documented worldwide. The 2026 review notes only that MPLPS is *"an exceedingly rare and recently recognized adipocytic neoplasm"* and provides **no incidence or prevalence statistics** (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). One 2026 case report states *"fewer than a dozen cases have been reported"* in the context of elderly/posterior-trunk presentation (PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/)) — an undercount relative to the series above, illustrating how fragmented the literature is.

**Contextual rates for the parent categories (retrieved, but *not* MPLPS-specific):**

| Entity | Rate | Source |
|---|---|---|
| Liposarcoma (all subtypes), US | 11,162 SEER cases / 37,499 national cases 2001–2016; ~1 per 100,000 person-years; incidence rising 19% over the period (APC 1.43%, 95% CI 1.12–1.74) | Bock et al. 2020, PMID [32326423](https://pubmed.ncbi.nlm.nih.gov/32326423/) |
| Liposarcoma, SEER 2000–2021 | 12,822 patients | Zhao et al. 2025, PMID [39805922](https://pubmed.ncbi.nlm.nih.gov/39805922/) |
| Pleomorphic liposarcoma | ~1/2,000,000 per year; 5–10% of liposarcomas | Orphanet ORPHA:99969 (via search) |
| Pediatric liposarcoma, SEER 2000–2019 | 145 patients; myxoid LPS 72.5% | Wu et al. 2025, PMID [40272052](https://pubmed.ncbi.nlm.nih.gov/40272052/) |
| Adipose tumours in the young | *"Less than 10% of soft tissue neoplasms in the 1st 2 decades of life have an adipose phenotype and most are benign"* | Coffin & Alaggio 2012, PMID [22420730](https://pubmed.ncbi.nlm.nih.gov/22420730/) |

**Proportion of liposarcomas that are MPLPS, at specific sites:** 2/43 (4.7%) of primary intrathoracic liposarcomas in a large Chinese centre were MPL (PMID [36059611](https://pubmed.ncbi.nlm.nih.gov/36059611/)).

### Genetic etiology parameters

| Parameter | Status for MPLPS |
|---|---|
| **Inheritance pattern** | **Not inherited as such.** MPLPS is a somatic neoplasm. In the LFS subset, the *predisposition* is **autosomal dominant** (LFS, OMIM #151623; *"an autosomal dominant cancer predisposition condition characterized by a high lifetime risk for a wide spectrum of malignancies associated with germline pathogenic/likely pathogenic variants in the TP53 tumor suppressor gene"* — Achatz et al., PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)) |
| **Penetrance** | For LFS overall: **age-dependent and high** — *"Across all ages, overall cancer incidence is almost 24 times greater than that of the general population. The median age at first cancer diagnosis is reported to be 33.7 years for women and 45 years for men. The risk of cancer before the age of 20 is high, ranging from 20% to 40%, with sarcomas, CNS tumors, and ACT predominating"* (PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)). **Penetrance *for MPLPS specifically* is unquantifiable and effectively negligible** — MPLPS is a rare tumour even within LFS |
| **Expressivity** | Highly variable; Achatz et al.: *"in individual patients or families, it is currently impossible to predict the phenotype based on the genotype"* |
| **Genetic anticipation** | **Not applicable** (not a repeat-expansion disorder); no evidence in LFS/MPLPS |
| **Germline mosaicism** | Not reported for MPLPS. Achatz et al. discuss **constitutional mosaicism and clonal haematopoiesis** involving *TP53* as an increasingly recognised confounder in LFS diagnosis |
| **Founder effects** | None reported for MPLPS. (The Brazilian *TP53* p.R337H founder allele is discussed in LFS literature; **no MPLPS case carrying it was retrieved**) |
| **Consanguinity** | **No role** — autosomal dominant predisposition |
| **Carrier frequency** | For germline *TP53* P/LP variants: *"The birth prevalence of individuals with a germline TP53 P/LP variant is estimated to be ~1:3,000 to 1:20,000"* (PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)) |

### Population demographics

**Sex ratio — this is genuinely contested, and the knowledge base should record it as unresolved:**

| Source | Finding |
|---|---|
| Alaggio 2009 (n=12) | **4 M : 8 F** — female predominance |
| Dermawan 2022 (n=8) | **3 M : 5 F** — female predominance |
| Zheng 2022 (n=6) | **4 M : 2 F** — male predominance |
| **Ozcan 2026 (n=24)** | **14 M (58%) : 10 F (42%)** — **male predominance** |
| 2026 review summary | *"a slight female predominance"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)) |

**Pooling the four series (n=50) gives 25 M : 25 F — i.e. no sex predilection.** The "slight female predominance" in reviews reflects the early, paediatric-weighted series. For liposarcoma overall, by contrast, SEER shows *"Males comprised approximately 60% of cases"* (PMID [32326423](https://pubmed.ncbi.nlm.nih.gov/32326423/)).

**Age distribution:** bimodal-appearing in the aggregate literature — an adolescent/young-adult peak from the original series and a middle-aged/older peak from recent consultation series. **Median age in the largest series is 46 years** (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)).

**Ethnic/geographic distribution:** cases are reported from the **United States, Belgium/Netherlands, Germany, China, Japan, South Korea, Singapore, India, Saudi Arabia, Nepal, Mexico, Bulgaria, Oman and Pakistan** across the retrieved literature. **No ethnic predilection has been established, and no geographic clustering or variant-specific geography has been reported.** For liposarcoma generally, SEER reports *"82%-86% were among white populations"* with *"higher age-adjusted incidence"* in white populations but *"survival remained comparable across sex and racial groups"* (PMID [32326423](https://pubmed.ncbi.nlm.nih.gov/32326423/)) — ascertainment effects cannot be excluded.

---

## 10. Diagnostics

**Diagnosis is made by histopathology with immunohistochemistry, confirmed by the *absence* of defining molecular alterations of mimics, and increasingly supported by the *presence* of genome-wide LOH.**

### Clinical tests

**Laboratory tests and biomarkers**
- **There is no diagnostic or screening blood/urine biomarker for MPLPS.** No FDA-qualified biomarker exists.
- Routine coagulation studies may be abnormal in the rare paraneoplastic setting (elevated INR, reduced FVII activity — PMID [38206721](https://pubmed.ncbi.nlm.nih.gov/38206721/)).
- Pericardial fluid cytology is **unreliable**: in the pericardial case, pericardiocentesis yielded *"bloody, lymphocyte-predominant fluid with negative cytology,"* with the take-home message that *"Persistent or recurrent bloody pericardial effusions with atypical imaging features warrant suspicion for malignancy despite negative cytology"* (PMID [41854570](https://pubmed.ncbi.nlm.nih.gov/41854570/)).

**Imaging**
- **CT** — the primary modality for thoracic disease: *"Computed tomography usually reveals a large hypodense mass with heterogeneous enhancement"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). *"CT scan is the preferred imaging modality"* in children (PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/)).
- **MRI** — *"On MRI, MPLPS may exhibit a heterogeneous soft-tissue mass with adipocytic and myxoid components"* with *"heterogeneous enhancement of the lesion"* on contrast-enhanced sequences (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).
- **FDG PET/CT** — uptake may be **unexpectedly low**: a single case reported *"mild fluorodeoxyglucose uptake in the lesion, with the maximum standardized uptake value of 3.4"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)). PET/CT was used to exclude distant metastasis at staging (PMID [36343027](https://pubmed.ncbi.nlm.nih.gov/36343027/)).
- **18F-FAPI-04 PET/CT** — emerging; produced a distinctive *"Halo Sign"* in a brain metastasis, attributed to CAF infiltration (PMID [40686826](https://pubmed.ncbi.nlm.nih.gov/40686826/)).
- **RadLex/DICOM-coded imaging criteria specific to MPLPS do not exist.**

**Functional tests / electrophysiology** — **Not applicable** to diagnosis; used only for perioperative assessment.

**Biopsy, histopathology and immunohistochemistry — the diagnostic core**

*Gross:* *"Ill-defined, unencapsulated, multilobulated mass"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).

*Microscopic — the defining biphasic pattern:*
- **MLPS-like component (10–75% of the lesion):** bland round/oval cells, scattered lipoblasts, myxoid stroma with plexiform/"chicken-wire" vasculature, low mitotic activity.
- **PLPS-like component:** *"markedly atypical spindle/oval cells, pleomorphic lipoblasts, high mitotic activity (>10-20 per 10 high-power fields), occasional tumor necrosis."*
- Dermawan: *"myxoid areas with plexiform vasculature admixed with uni- and/or multivacuolated pleomorphic lipoblasts"*; less common features include *"well-differentiated liposarcoma-like areas, and in one case fascicular spindle cell sarcoma reminiscent of dedifferentiated LPS"* (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)).
- **Morphologic pitfalls:** rhabdoid cells (PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/)); three-component morphology with a WDLPS-like area (PMID [36514176](https://pubmed.ncbi.nlm.nih.gov/36514176/)).

*Immunohistochemistry:*

| Marker | Result | Source |
|---|---|---|
| **Rb (nuclear)** | **LOST** — *"Loss of nuclear RB expression was seen in 12/12 of cases"* | PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/) / PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/) |
| **p16** | Diffuse positive | PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/) |
| **CD34** | Diffuse positive | PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/) |
| **p53** | Abnormal (overexpression or null pattern) | PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/) |
| **S-100** | Variable — 4/6 positive | PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/) |
| **MDM2** | **Negative** | PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/); PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/) |
| **CDK4** | **Negative** | PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/) |
| **MYOD1, myogenin** | **Negative** (excludes rhabdomyosarcoma when rhabdoid cells present) | PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/) |
| **Desmin** | Inconsistent/focal | PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/) |
| **Ki-67** | High: **50–95%** | PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/) |

### Genetic testing

**Recommended approach (synthesised from the series):**

1. **FISH — mandatory exclusion testing.** *DDIT3* (CHOP) break-apart **and** *MDM2* (±*CDK4*) amplification. Both must be **negative**. *"All cases (6/6) were negative for DDIT3 (CHOP) translocation and MDM2/CDK4 amplification by FISH"* (PMID [35922164](https://pubmed.ncbi.nlm.nih.gov/35922164/)). *"FISH and IHC are essential for confirmation"* (PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/)).
2. **SNP array / chromosomal microarray — the most discriminating confirmatory test.** Demonstrates genome-wide cnLOH (>50% of genome in 86% of cases) with pseudohyperdiploidy. Ozcan et al. explicitly used SNP-array records to *find* unrecognised MPLPS: they searched for tumours with *"(1) high cnLOH frequency (>30%) and (2) 'liposarcoma' or 'pleomorphic sarcoma' diagnosis"* (PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/)). **This is the single most useful ancillary test.**
3. **Targeted NGS / WES — somatic.** Detects *TP53* mutation (near-universal), *RB1* loss, and secondary alterations. Dermawan & Rubin advise that for complex-karyotype sarcomas *"comprehensive genomic profiling, including targeted next-generation sequencing panels or whole-exome sequencing, may be incorporated into clinical workflows"* (PMID [37345731](https://pubmed.ncbi.nlm.nih.gov/37345731/)).
4. **Germline *TP53* testing — should be offered.** Given that LFS accounts for ~8% of cases in the largest series and that MPLPS is an LFS-spectrum sarcoma, germline testing with genetic counselling is warranted in any confirmed MPLPS, and especially in young patients or those with a suggestive family history.
5. **Karyotyping** — informative where available (hyperdiploid/hypotriploid with mainly numerical aberrations; near-haploid ancestral clone) but largely superseded by SNP array.
6. **DNA methylation profiling** — research/reference-centre use; MPLPS clusters with PLPS (PMID [34168281](https://pubmed.ncbi.nlm.nih.gov/34168281/)). **Caveat:** may return "unclassifiable" results (PMID [37704823](https://pubmed.ncbi.nlm.nih.gov/37704823/)).

**Not applicable:** mitochondrial DNA testing; repeat-expansion testing; newborn screening panels.

**WGS utility:** no published MPLPS WGS study was retrieved; WES and SNP-array have been the platforms used.

### Omics-based diagnostics

| Modality | Status |
|---|---|
| Epigenomics (methylation classifier) | ✅ Used, research setting |
| RNA-seq | ❌ Not established for MPLPS (useful generally for fusion detection — would confirm absence of *DDIT3* fusion and could detect *CREB5::TERT*-type events) |
| Proteomics / metabolomics | ❌ None |
| **Liquid biopsy / ctDNA** | ❌ **Not established for MPLPS.** Emerging in the LFS surveillance context: *"Liquid biopsy via the detection of ctDNA is an emerging technology that may ultimately provide an effective alternative or complementary surveillance tool"*, with changes in ctDNA levels *"observed months prior to cancer detection by conventional WBMRI"* — sensitivity and specificity are *"being evaluated in a large-scale prospective study"* (Achatz et al., PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)) |

### Clinical criteria and differential diagnosis

**There are no formal society diagnostic criteria (no DSM/ICD/NCCN-specific criteria for MPLPS).** The operational definition is the WHO 5th-edition description: biphasic MLPS-like + PLPS-like morphology **without** *DDIT3* rearrangement or *MDM2* amplification.

**Differential diagnosis** (from PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/), with molecular detail from the primary literature):

| Entity | Distinguishing features |
|---|---|
| **Myxoid liposarcoma (MLPS)** | **t(12;16) *FUS::DDIT3*** (or *EWSR1::DDIT3*); diffuse DDIT3 expression; excellent paediatric prognosis. **Critical pitfall:** MLPS can show nuclear pleomorphism. Kojima et al. found pleomorphic MLS in **2.1% of 142 MLS patients**, with histology resembling MPLPS in two tumours; *"All tumors harbored FUS::DDIT3 fusions and immunohistochemically expressed DDIT3"* and *"DDIT3 evaluation can be liberally considered in liposarcoma assessment even in the presence of nuclear pleomorphism"* (PMID [37704823](https://pubmed.ncbi.nlm.nih.gov/37704823/)). Elmoryah et al. confirmed in 11 cases: *"DDIT3 rearrangement was demonstrated in the pleomorphic component of all 11 tumours"* and methylation profiling classified all 4 tested as MLS (PMID [43071997](https://pubmed.ncbi.nlm.nih.gov/43071997/)) |
| **Pleomorphic liposarcoma (PLPS)** | Older adults; **lacks the myxoid component**; 13q loss common; shares methylation cluster and TP53 mutation profile with MPLPS — *but lacks the genome-wide cnLOH* (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)) |
| **Dedifferentiated liposarcoma (DDLPS)** | Retroperitoneal predilection; abrupt transition to non-adipocytic sarcoma; **MDM2/CDK4 amplification** (absent in MPLPS) |
| **Atypical spindle cell/pleomorphic lipomatous tumour (ASCPLT)** | **Benign, no metastatic potential**; middle-aged, male predominance; rare mitoses. **Shares CD34 and p16 positivity, loss of nuclear Rb, and RB1 deletion with MPLPS** — so IHC alone cannot separate them; morphology, mitotic rate and clinical behaviour must (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)) |
| **Myxofibrosarcoma (MFS)** | Subcutaneous, extremities, older adults; CD248 positive; rarely mediastinal |
| **Rhabdomyosarcoma** | Excluded by MYOD1/myogenin negativity when rhabdoid cells are present (PMID [38311898](https://pubmed.ncbi.nlm.nih.gov/38311898/)) |
| **Sarcomatoid carcinoma / mesothelioma / metastasis (thoracic sites)** | *"Primary thoracic sarcomas are uncommon and require differentiation from sarcomatoid carcinoma, sarcomatoid mesothelioma, and metastatic disease"* (Yoshida & Yoshida, PMID [38692808](https://pubmed.ncbi.nlm.nih.gov/38692808/)) |
| **Haemorrhagic pericardial effusion / pericarditis** | Clinical mimic in pericardial presentations (PMID [41854570](https://pubmed.ncbi.nlm.nih.gov/41854570/)) |

### Screening

**No population screening exists or is justified for MPLPS** — it is far too rare. Screening applies only to **germline *TP53* carriers** (see §13). **Cascade testing** of first-degree relatives is appropriate when a germline *TP53* variant is found in an MPLPS patient.

---

## 11. Outcome / Prognosis

### Survival and mortality

**MPLPS is among the most lethal liposarcoma subtypes, and the most lethal paediatric liposarcoma.**

| Metric | Value | Source |
|---|---|---|
| **Overall mortality** | *"Approximately 74% within a 52-month follow-up period"* | PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/) |
| **Median overall survival** | *"approximately 22.6 months"* | Fadaei et al., PMID [38450446](https://pubmed.ncbi.nlm.nih.gov/38450446/) |
| **Median survival among decedents (largest series)** | **12 months** | Ozcan et al., PMID [42660424](https://pubmed.ncbi.nlm.nih.gov/42660424/) |
| **Comparative survival** | *"Compared to PLPS and MRLPS, patients with MPLPS had worse overall and progression-free survival"* | Dermawan et al., PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/) |
| **Rank among paediatric liposarcomas** | *"MPLPS has the highest mortality rate of all pediatric LPSs"* | PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/) |

**Outcomes by series:**

| Series | Outcome |
|---|---|
| Alaggio 2009 (10 with FU) | 7 dead of disease, 1 alive with disease, 2 disease-free; *"7 of 10 patients died within 36 months"* |
| Creytens 2021 (6 with FU) | *"All six of their patients with available follow-up developed distant metastases and died of their disease within 40 months"* |
| Dermawan 2022 (8) | 4 local recurrence, 4 distant metastases, **5 died of disease** within 52 months |
| **Ozcan 2026 (22 with FU; median 16 mo, range 1–75)** | **9 dead of disease (median survival 12 months), 6 alive with disease, 6 alive without disease**; 6 local recurrences, 8 distant metastases |

**5- and 10-year survival rates specific to MPLPS have not been published.** For context, SEER data on all liposarcomas (12,822 patients, 2000–2021) show well-differentiated liposarcoma with *"5-year and 10-year survival rates of 82% and 68%, respectively,"* with *"Dedifferentiated and pleomorphic subtypes showing poorest outcomes"* (Zhao et al., PMID [39805922](https://pubmed.ncbi.nlm.nih.gov/39805922/)) — MPLPS sits at or below the pleomorphic end.

A sharp contrast illustrates the clinical stakes: among all paediatric liposarcomas (myxoid-dominant), 3- and 5-year OS are **90.5% and 86.9%** (Wu et al., PMID [40272052](https://pubmed.ncbi.nlm.nih.gov/40272052/)); and in Alaggio's original cohort, *"Thirty-seven of 38 patients [with conventional myxoid liposarcoma and] follow-up are alive without disease"* — versus 7/10 dead for the pleomorphic myxoid cases in the same series (PMID [19194281](https://pubmed.ncbi.nlm.nih.gov/19194281/)). **The diagnostic distinction is therefore prognostically decisive.**

### Morbidity and function

- **Local recurrence: 40–50%** (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).
- **Metastasis:** 33% (8/24) Ozcan 2026; 50% (4/8) Dermawan 2022; 100% (6/6 with FU) Creytens 2021. The discrepancy reflects follow-up duration and referral bias.
- **Functional morbidity** arises from radical resection: chest-wall resection with flap reconstruction, paraspinal muscle sacrifice, orchidectomy, enucleation-level orbital surgery.
- **No ICF-coded disability data, and no QoL instrument results, exist for this entity.**

### Complications

- Airway and great-vessel compression; left atrial compression with functional mitral stenosis (PMID [41854570](https://pubmed.ncbi.nlm.nih.gov/41854570/))
- Diffuse intra-abdominal sarcomatosis requiring palliative debulking (PMID [38232999](https://pubmed.ncbi.nlm.nih.gov/38232999/))
- Spontaneous tumour haemorrhage requiring emergency surgery (PMID [39473659](https://pubmed.ncbi.nlm.nih.gov/39473659/))
- Paraneoplastic acquired factor VII deficiency with bleeding risk (PMID [38206721](https://pubmed.ncbi.nlm.nih.gov/38206721/))
- Brain metastasis (PMID [40686826](https://pubmed.ncbi.nlm.nih.gov/40686826/)); bone marrow metastasis (PMID [43004780](https://pubmed.ncbi.nlm.nih.gov/43004780/))
- Second primary malignancies in LFS carriers, including radiation-field second primaries (PMID [33971750](https://pubmed.ncbi.nlm.nih.gov/33971750/))

### Recovery potential

Cure is possible with complete resection of localised disease — 6/22 alive without disease in Ozcan et al.; NED at 18 months after R0 alone (PMID [38123348](https://pubmed.ncbi.nlm.nih.gov/38123348/)). **Without complete resection, long-term disease-free survival has not been documented.**

### Prognostic factors

**No multivariable prognostic model exists for MPLPS.** Factors supported by the available evidence or by sarcoma-wide principles:

| Factor | Direction | Evidence |
|---|---|---|
| **Complete (R0) resection** | Favourable | Consistently emphasised across all series and reviews |
| **Metastatic disease at presentation** | Unfavourable | Universal in sarcoma; pediatric SEER data: *"primary site (HR 7.78, p = 0.004)"* and SEER stage independently prognostic (PMID [40272052](https://pubmed.ncbi.nlm.nih.gov/40272052/)) |
| **MPLPS histology itself** | Unfavourable | Worse OS/PFS vs PLPS and MRLPS (PMID [35672466](https://pubmed.ncbi.nlm.nih.gov/35672466/)); *"MPL is the most fatal subtype of this site"* among intrathoracic liposarcomas (PMID [36059611](https://pubmed.ncbi.nlm.nih.gov/36059611/)) |
| **High FNCLCC grade** | Unfavourable (presumed) | Most cases are grade 2–3; grade-stratified outcomes not published for MPLPS |
| **Mediastinal location** | Unfavourable (presumed) | Limits resectability; the most common site |
| **Proportion of pleomorphic vs myxoid component** | **Hypothesis only** | Proposed from a veterinary case: *"analyzing the proportion of pleomorphic area and myxoid area could be suggested as one of the ways to predict clinical outcomes"* (PMID [36423091](https://pubmed.ncbi.nlm.nih.gov/36423091/)). **Untested in humans.** |

**Prognostic biomarkers:** **none validated.** Genome-wide LOH is diagnostic, not prognostic — though Dermawan et al.'s finding that MPLPS (LOH-high) behaves worse than PLPS and MRLPS (LOH-low) makes LOH burden a **candidate** prognostic marker that has not been formally tested.

---

## 12. Treatment

**There is no MPLPS-specific clinical guideline, no completed prospective trial, and no randomised evidence. All treatment recommendations are extrapolated from soft tissue sarcoma generally, or derived from individual case reports.** The 2026 review states plainly: *"Currently, there is no standardized systemic treatment for advanced/metastatic MPLPS"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).

### Surgical and interventional (NCIT:C15329 therapeutic procedure category; specific code not retrieved)

**Surgery is the only modality with curative potential and is the cornerstone of management.**

- *"Surgical excision followed by surveillance remains the mainstay of treatment"* with *"wide excision with negative margins (R0, no microscopic residual tumor)"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).
- **Palliative debulking** for vital-organ involvement (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)); e.g. *"subtotal debulking with palliative intention"* for sarcomatosis (PMID [38232999](https://pubmed.ncbi.nlm.nih.gov/38232999/)).
- **Reconstruction** is frequently required for large trunk/chest-wall defects: en bloc excision including paraspinal muscles and partial vertebral elements with *"immediate reconstruction using regional rotational musculocutaneous flaps (latissimus dorsi and trapezius) performed by a combined oncologic and reconstructive surgical team"*; the authors conclude *"Regional pedicled options, including trapezius, latissimus dorsi, and paraspinous flaps, remain reliable strategies"* (PMID [41798523](https://pubmed.ncbi.nlm.nih.gov/41798523/)).
- **Emergency surgery** may be required for spontaneous tumour haemorrhage (PMID [39473659](https://pubmed.ncbi.nlm.nih.gov/39473659/)).
- Site-specific operations reported: high orchidectomy (spermatic cord, PMID [39192930](https://pubmed.ncbi.nlm.nih.gov/39192930/)); en bloc teres minor excision with frozen-section margin control (PMID [36343027](https://pubmed.ncbi.nlm.nih.gov/36343027/)); thoracotomy with chest-wall/rib resection in an infant (PMID [34517205](https://pubmed.ncbi.nlm.nih.gov/34517205/)).

### Radiotherapy (**NCIT:C15313** — Radiation Therapy)

- **Role is unsettled:** *"Role of radiotherapy controversial; no randomized trial data"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)).
- Used adjuvantly in several reported cases with apparent benefit at short follow-up: R0 excision + adjuvant RT, NED at 7 months (PMID [40129807](https://pubmed.ncbi.nlm.nih.gov/40129807/)); resection + adjuvant chemotherapy and radiotherapy (PMID [41854570](https://pubmed.ncbi.nlm.nih.gov/41854570/)); postoperative RT with 6-month uneventful follow-up (PMID [36343027](https://pubmed.ncbi.nlm.nih.gov/36343027/)).
- **Important caution in germline *TP53* carriers** — see §13.

### Pharmacotherapy

| Agent | NCIT | CHEBI | Class / MoA | Evidence in MPLPS |
|---|---|---|---|---|
| **Doxorubicin hydrochloride** | **C1326** | **CHEBI:28748** | Anthracycline topoisomerase II inhibitor / DNA intercalator | *"Doxorubicin-based chemotherapy (either as a single agent or with ifosfamide) is a standard first-line treatment for advanced/metastatic STS"* (PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)); used in reported MPLPS cases |
| **Ifosfamide** | **C564** | **CHEBI:5864** | Nitrogen mustard alkylator | Combined with doxorubicin; one paediatric case received *"doxorubicin and ifosfamide for 6 cycles"* |
| **Eribulin** | **C96748** | not retrieved | Microtubule dynamics inhibitor (halichondrin B analogue) | **The best-documented active agent.** Rao et al.: after trabectedin failure, eribulin produced *"partial response, which is still maintained after 7 cycles"* — *"the first report of this entity responding to a newer chemotherapy regimen"* (PMID [38074447](https://pubmed.ncbi.nlm.nih.gov/38074447/)) |
| **Trabectedin** | **C1691** | **CHEBI:84050** | Minor-groove DNA binder | **Poor activity reported:** *"disease progression after 2 cycles"* in a 32-year-old (PMID [38074447](https://pubmed.ncbi.nlm.nih.gov/38074447/)) |
| **Gemcitabine** | **C66876** | not retrieved | Nucleoside analogue | Gemcitabine/docetaxel used in an LFS-associated MPLPS, *"tolerating the treatment well and had no evidence of local recurrence or metastatic disease"* (per PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)); gemcitabine + nab-paclitaxel used as second line (PMID [41426340](https://pubmed.ncbi.nlm.nih.gov/41426340/)) |
| **Docetaxel** | code not retrieved | not retrieved | Taxane | Combination partner for gemcitabine |
| **Sintilimab** | code not retrieved | — | Anti-PD-1 monoclonal antibody | **Combination regimen with the best reported outcome:** *"a partial response (PR) was achieved and sustained for 12 months following the administration of eribulin and sintilimab combined with radiotherapy"* in a 52-year-old woman with advanced retroperitoneal MPLPS (Zhuo et al., Front Oncol 2025;15:1719603, PMID [41426340](https://pubmed.ncbi.nlm.nih.gov/41426340/)) |
| **Anlotinib** | code not retrieved | — | Multi-kinase/anti-angiogenic inhibitor | Added to first-line doxorubicin/ifosfamide in one case (PMID [41426340](https://pubmed.ncbi.nlm.nih.gov/41426340/)) |
| **AVM0703 (very-high-dose dexamethasone)** | code not retrieved | — | Investigational immunotherapy (γδ-NKT cell mobilisation) | **Failed:** the patient *"continued to have intra-abdominal disease progression"* (per PMID [41482346](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/), referring to the LFS sarcomatosis case) |

**Benchmark efficacy data for first-line STS chemotherapy (not MPLPS-specific):** the EORTC 62012 phase 3 trial of 455 patients found *"no significant difference in overall survival between groups (median overall survival 12·8 months… in the doxorubicin group vs 14·3 months… in the doxorubicin and ifosfamide group; HR 0·83…; p=0·076)"*, with PFS 4.6 vs 7.4 months (HR 0.74, p=0.003) and response rates **14% vs 26%** (p<0.0006), at the cost of febrile neutropenia in 46% vs 13%. The authors concluded combination therapy *"should not be routinely recommended unless tumor shrinkage is the specific treatment objective"* (Judson et al., Lancet Oncol 2014;15(4):415-23, PMID [24618336](https://pubmed.ncbi.nlm.nih.gov/24618336/)). **This defines the realistic expectation for MPLPS first-line therapy.**

### Targeted therapy — and why the obvious targets fail

- **MDM2 inhibitors and CDK4/6 inhibitors — the two most developed liposarcoma-targeted classes — are mechanistically inappropriate for MPLPS.** MDM2 inhibitors (RG7388, nutlin-3a/RG7112) require **wild-type p53**, which MPLPS lacks by definition. CDK4/6 inhibitors (palbociclib, ribociclib, abemaciclib) require **intact Rb**; the current review literature states that resistance *"is driven by genomic alterations including RB1 loss"* (Sha et al., Bioorg Med Chem 2026, PMID [42372629](https://pubmed.ncbi.nlm.nih.gov/42372629/)). Since MPLPS shows **loss of nuclear Rb in 12/12 cases**, intrinsic resistance to CDK4/6 inhibition should be anticipated. **This is a mechanistic inference, not a tested clinical observation in MPLPS — but it is an important negative for a knowledge base, because these agents are the default "liposarcoma-targeted" options.**
- Lesovaya et al. note that for liposarcoma broadly *"The most promising results were shown for CDK4/6 and MDM2 inhibitors as well as for the multi-kinase inhibitors anlotinib and sunitinib"* (PMID [38254762](https://pubmed.ncbi.nlm.nih.gov/38254762/)) — **but the first two classes are the ones MPLPS biology excludes**, leaving multi-kinase inhibitors as the more plausible borrowed strategy, consistent with the anlotinib use above.
- **No gene therapy, cell therapy (CAR-T), or RNA-based therapy exists or is in development for MPLPS.**

### Immunotherapy

Only one reported use with benefit (sintilimab in combination, PMID [41426340](https://pubmed.ncbi.nlm.nih.gov/41426340/)) and one without (AVM0703). **No checkpoint-inhibitor trial includes MPLPS as a defined cohort.**

### Experimental treatments / clinical trials

A ClinicalTrials.gov query for `"myxoid pleomorphic liposarcoma"` returned **no MPLPS-specific trial**. Two open trials could enrol MPLPS patients under broader eligibility:

| NCT | Title | Status / Phase | Relevance |
|---|---|---|---|
| **NCT06239272** | NRSTS2021 — risk-adapted study of maintenance pazopanib, limited-margin dose-escalated radiotherapy and selinexor in non-rhabdomyosarcoma soft tissue sarcoma | Recruiting; Phase 1/2 | Includes liposarcoma; paediatric/young-adult focused; interventions include surgical resection, proton beam RT, pazopanib, ifosfamide, doxorubicin, selinexor |
| **NCT06843967** | Mirdametinib + palbociclib in advanced dedifferentiated liposarcoma | Recruiting; Phase 1b/2 | Lists multiple liposarcoma subtypes; **note the Rb-dependence caveat above for the palbociclib component** |

Other liposarcoma trials identified but not MPLPS-relevant: NCT05836571 (ipilimumab/nivolumab ± cabozantinib), NCT02275286 (trabectedin + RT), NCT01692496 (pazopanib). AVM0703's registered trial (NCT04329728, "OPAL") is in lymphoid malignancies, not sarcoma.

### Treatment algorithm (synthesised)

1. **Biopsy → expert sarcoma pathology review** (FISH for *DDIT3* and *MDM2*; Rb/p16/CD34/MDM2/CDK4 IHC; SNP array if available).
2. **Staging:** cross-sectional imaging of primary + chest CT (lung is the dominant metastatic site); consider brain imaging if symptomatic.
3. **Localised disease → wide en bloc excision aiming for R0**, with reconstruction planning for large trunk/chest-wall defects; multidisciplinary sarcoma-centre management. *"Optimal management for this typically aggressive malignancy remains undefined; sarcoma specialists should direct treatment planning"* (PMID [38232999](https://pubmed.ncbi.nlm.nih.gov/38232999/)).
4. **Consider adjuvant radiotherapy** for close/positive margins — **weighing germline *TP53* status**.
5. **Offer germline *TP53* testing and genetic counselling.**
6. **Advanced/metastatic disease →** doxorubicin ± ifosfamide first line; **eribulin** is the agent with the most convincing MPLPS-specific activity signal in later lines; gemcitabine-based regimens and checkpoint-inhibitor combinations are reasonable; trabectedin showed early progression in the one reported case.
7. **Enrol in a clinical trial wherever possible.**

### Pharmacogenomics

**No MPLPS-specific pharmacogenomic data.** General anthracycline/ifosfamide PGx considerations (e.g. *UGT1A6*, *CBR3*, *RARG* for anthracycline cardiotoxicity) exist in PharmGKB/CPIC but **were not retrieved in this session and are not asserted here**.

### Adverse events

The dominant toxicity data are from EORTC 62012: grade 3–4 febrile neutropenia 46% (combination) vs 13% (doxorubicin alone); anaemia 35% vs 5% (PMID [24618336](https://pubmed.ncbi.nlm.nih.gov/24618336/)). One MPLPS case reported trabectedin *"caused toxicity and progression"* (PMID [38074447](https://pubmed.ncbi.nlm.nih.gov/38074447/)). **No FAERS analysis specific to MPLPS exists.**

---

## 13. Prevention

### Primary prevention

- **For sporadic MPLPS: none possible.** There is no known modifiable risk factor, no vaccine, no chemoprevention.
- **For germline *TP53* carriers:** primary prevention consists mainly of **avoiding iatrogenic genotoxic exposure**. Achatz et al.: *"efforts should be made to avoid exposure where feasible in TP53 P/LP variant carriers. However, diagnostic imaging and therapies needed for optimal assessment and survival outcomes from a current cancer should not be omitted"* (PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)). They also note that *"It has been suggested that proton therapy may reduce secondary cancer risk, but these observations have yet to be validated,"* and found *"no arguments exist in favor of altering radiotherapy fractionation in patients with heritable TP53-related cancer syndromes compared with patients with wild-type TP53."*

### Secondary prevention — screening and early detection

**This is where real prevention exists, and it applies only to the LFS subset.** The updated 2023 AACR consensus ("Toronto Protocol") was retrieved in full (Achatz et al., Clin Cancer Res 2025;31(10):1831-1840, PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/), DOI 10.1158/1078-0432.CCR-24-3301):

**Pediatric protocol (birth to 18), Table 1:**

| Target | Method | Start | Frequency |
|---|---|---|---|
| General | Complete physical exam | Birth* | Every 3–4 months |
| **Soft tissue sarcomas / osteosarcomas** | **Whole-body MRI without contrast** (upper and lower extremities included) | **Birth*** | **Every year** |
| CNS | Dedicated brain MRI (initial with IV contrast; thereafter without, if prior normal) | Birth* | Every year |
| Leukaemia | CBC with differential | Birth* | Every 3–4 months |
| Adrenocortical carcinoma | Abdominal and pelvic ultrasound (+ blood biochemistry if US unsatisfactory) | Birth* | Every 3–4 months |
| Melanoma | Skin evaluation | Birth* | Every year |
| Breast | Breast awareness/self-exam teaching | 18 | Every year |

*\*or at the time of detection of the germline TP53 P/LP variant*

**Adult protocol, Table 3:** physical exam including extremities every 6 months from birth; **breast MRI from age 20 and mammogram from age 30, annually**; **WBMRI without contrast annually from birth**; dedicated brain MRI annually; abdominal/pelvic ultrasound every 6 months; skin evaluation annually; serum PSA from 35; colonoscopy and endoscopy from 25, every 2–5 years (*"Earlier screening being recommended for patients who have received total body or abdominal therapeutic RT"*); CBC with differential every 3–4 months.

**Physical-exam features specifically flagged for STS/osteosarcoma in both children and adults (Tables 2 and 4):** *"Palpable masses, increased girth/swelling, limp/abnormal gait"* and *"Persistent or worsening pain."* **This is directly actionable for MPLPS detection in LFS carriers.**

Greer et al. provide the companion WBMRI technical update (Clin Cancer Res 2024;30(22):5021-5033, PMID [39287924](https://pubmed.ncbi.nlm.nih.gov/39287924/)), noting WBMRI is *"an essential surveillance component for detecting presymptomatic cancers"* in LFS and discussing *"liquid biopsies"* and machine learning as emerging adjuncts.

**Effectiveness evidence:** Achatz et al. state that *"Early cancer detection from surveillance enables early intervention and leads to improved clinical outcomes with reduced tumor-related mortality and treatment-related morbidity."*

### Tertiary prevention

- Continued surveillance during and after cancer treatment: *"We emphasize the need for continued surveillance during and after cancer treatment as synchronous or closely metachronous tumors may arise in TP53 P/LP variant carriers"* (PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)).
- Heightened surveillance of previously irradiated fields: *"Additional surveillance in previously radiated areas, especially for gastrointestinal cancers, should be considered."* The risk is real and documented in MPLPS-adjacent context — in the paediatric LFS head-and-neck series, *"Both second primaries within the head and neck were within the radiation fields of the first primary tumor"* (PMID [33971750](https://pubmed.ncbi.nlm.nih.gov/33971750/)).
- For MPLPS itself: post-resection surveillance imaging for the 40–50% local recurrence risk and lung metastases.

### Immunization

**Not applicable.**

### Genetic screening and counselling

- **Germline *TP53* testing should be offered to MPLPS patients**, with **cascade testing** of relatives. Achatz et al.: *"Genetic testing can be offered at any age from birth or prenatally/before conception."*
- **Preimplantation genetic testing and prenatal diagnosis** are available for known familial *TP53* variants (standard LFS practice; not MPLPS-specific).
- Psychosocial support is explicitly recommended: *"Psychosocial support during surveillance helps patients feel empowered, proactive, and positive and can improve symptoms of anxiety"* (PMID [40072304](https://pubmed.ncbi.nlm.nih.gov/40072304/)).

### Risk stratification

Achatz et al. explicitly **decline** to stratify surveillance by *TP53* genotype: *"the updated Toronto Protocol should be performed for all carriers, and surveillance should not be adjusted on the basis of the variant gene (genotype) and its perceived spectrum of disease (phenotype) until additional evidence supports modifications."* They likewise state *"Surveillance recommendations should also not be modified for moderate/lower penetrance or mosaic carriers."*

### Behavioural interventions, public health and environmental interventions

**None established for MPLPS.** No sanitation, vector-control, health-education or environmental-remediation intervention applies.

### Prophylaxis

**No prophylactic medication or procedure is indicated for MPLPS.** (Risk-reducing mastectomy is discussed in LFS for breast cancer risk, with surgical-planning complexities noted by Achatz et al., but has no bearing on sarcoma risk.)

---

## 14. Other Species / Natural Disease

### Taxonomy and natural disease

**One naturally occurring animal case of histologically defined myxoid pleomorphic liposarcoma has been reported:**

- **Species:** African pygmy hedgehog, *Atelerix albiventris* (NCBI Taxonomy ID not retrieved in this session)
- **Citation:** Lee EJ, Jeong KS. *Histopathological Features of Myxoid Pleomorphic Liposarcoma in an African Pygmy Hedgehog (Atelerix albiventris).* Vet Sci 2022;9(11):642. **PMID [36423091](https://pubmed.ncbi.nlm.nih.gov/36423091/)**, DOI 10.3390/vetsci9110642
- **Case detail:** 5-year-old male; cutaneous/subcutaneous neoformations of the caudal abdominal region and lower extremities, 1.0 × 1.0 × 0.5 cm and 1.0 × 0.7 × 0.5 cm, which *"rapidly increased within a month."*
- **Histology:** ~60% myxoid substance with stellate mesenchymal cells; ~30% pleomorphic neoplastic cells; ~10% neoplastic adipoblasts with intracytoplasmic lipid vacuoles; bizarre multinucleated giant cells; occasional mitoses.
- **Immunohistochemistry:** strongly vimentin-positive (~90% of cells); **negative** for α-SMA, CD68, desmin and S100.
- **Outcome:** extrapulmonary metastasis to the lower extremities, yet *"a good prognosis during 6 months of follow-up."*
- **Authors' hypothesis:** *"analyzing the proportion of pleomorphic area and myxoid area could be suggested as one of the ways to predict clinical outcomes."*

### Breed

**Not applicable** — no VBO-codable breed association. The hedgehog is not a breed-structured species in this context, and no companion-animal breed predisposition has been reported.

### Orthologous genes

- *TP53*: human NCBI Gene **7157**; mouse ortholog *Trp53* (used in the models in §15 — mouse Gene ID not retrieved)
- *RB1*: human NCBI Gene **5925**; mouse ortholog *Rb1* (Gene ID not retrieved)
- *PTEN*: human NCBI Gene ID not retrieved; mouse *Pten* used in models

### Veterinary relevance

**Negligible.** A single case report in an exotic pet species. **An OMIA advanced search for "liposarcoma" returned "No phene records found"** — there is no catalogued inherited liposarcoma phene in any animal species.

### Comparative biology

- **Comparative pathology:** the hedgehog tumour reproduced the defining human biphasic morphology (myxoid + pleomorphic + lipoblastic components with bizarre giant cells) but was **far smaller (~1 cm vs median 12.5 cm) and cutaneous/subcutaneous rather than deep/mediastinal**, and behaved less aggressively over short follow-up. **No molecular characterisation (TP53/RB1 status, LOH) was performed**, so whether it shares the human genomic signature is unknown.
- **Evolutionary conservation:** *TP53* and *RB1* tumour-suppressor function is deeply conserved across vertebrates, and the mouse models in §15 demonstrate that combined *Trp53*/*Rb1*/*Pten* loss in mouse mesenchyme generates liposarcomas with human-like histology — strong evidence that the core mechanism is conserved. **No formal HomoloGene/Alliance of Genome Resources analysis was performed in this session.**

### Transmission

**Not applicable.** MPLPS is a non-transmissible neoplasm with **no zoonotic potential and no cross-species transmissibility.**

---

## 15. Model Organisms

**There is no model of myxoid pleomorphic liposarcoma specifically.** No MPLPS cell line, PDX, organoid or genetically engineered animal model exists. Cellosaurus, DepMap and the model-organism databases contain no MPLPS entry. The closest available systems are **genetically engineered mouse models of pleomorphic and dedifferentiated liposarcoma** that happen to carry exactly the gene combination MPLPS loses.

### Available mammalian models

**1. RPP model — Trp53^fl/fl^; Rb1^fl/fl^; Pten^fl/fl^ (pleomorphic liposarcoma)**

- **Citation:** Brown JM, Patel R, Smith-Fry K, Ward M, Oliver T, Jones KB. *Genetically engineered mouse model of pleomorphic liposarcoma: Immunophenotyping and histologic characterization.* Neoplasia 2024;48:100956. **PMID [38199172](https://pubmed.ncbi.nlm.nih.gov/38199172/)**, DOI 10.1016/j.neo.2023.100956
- **Type:** conditional (floxed) triple knockout, immunocompetent, autochthonous
- **Phenotype:** *"mice reliably produced noticeable soft-tissue tumors in approximately 6 weeks"* with rapid growth between ~100–150 days of life, and *"histologic features… consistent with pleomorphic liposarcoma,"* including widespread pleomorphic lipoblasts
- **Applications:** tumour-infiltrating lymphocyte immunophenotyping by immunostaining and flow cytometry; the authors frame it as a platform for *"testing novel treatments, particularly immunomodulatory approaches."* Described as *"the first reported immunocompetent model of pleomorphic liposarcoma."*
- **Relevance to MPLPS:** **the highest of any available model** — it combines *Trp53* loss (MPLPS's universal driver) with *Rb1* loss (MPLPS's universal second hit). **Limitation: it does not reproduce the myxoid component, the biphasic morphology, or the genome-wide cnLOH/near-haploidization that defines MPLPS.** No author has claimed it models MPLPS.

**2. ACPP model — AAV8-Ap2.2-eGFP/Cre; Pten^f/f^; Trp53^f/f^ C57BL/6 (adipocyte-targeted)**

- **Citation:** Shafer AM, Kenna E, Golden LF, et al. *Immunocompetent Murine Models Recapitulate the Heterogeneous Tumor-Immune Microenvironment of Human Liposarcoma.* Clin Cancer Res 2025;31(23):5078-5095. **PMID [40928975](https://pubmed.ncbi.nlm.nih.gov/40928975/)**, DOI 10.1158/1078-0432.CCR-25-1628
- **Type:** autochthonous, immunocompetent, adipocyte-targeted Cre-mediated deletion of *Trp53* and *Pten*
- **Phenotype:** *"ACPP mice develop well-differentiated liposarcoma, DDLPS, and mixed tumors, mirroring human disease"*; murine and human DDLPS showed *"comparable transcriptional signatures with heterogeneous T-cell presence"*
- **Resources:** syngeneic cell lines derived from these tumours, which *"formed reliable tumors with distinct growth patterns and immune profiles"*
- **Applications:** liposarcoma immunobiology, progression mechanisms, immunotherapy testing
- **Limitation for MPLPS:** produces WDLPS/DDLPS, **not** pleomorphic or myxoid-pleomorphic histology; lacks *Rb1* deletion

### Model types not available

| Model type | Status for MPLPS |
|---|---|
| MPLPS cell line | ❌ None (confirmed by absence from the literature and from DepMap-type resources) |
| MPLPS PDX | ❌ None retrieved |
| Organoid / iPSC model | ❌ None |
| Zebrafish, *Drosophila*, *C. elegans*, yeast | ❌ None for this entity |
| Humanised mouse | ❌ None |
| Induced (chemical/radiation) model | ❌ None |

### Phenotype recapitulation and limitations (summary for the knowledge base)

| Human MPLPS feature | Recapitulated in RPP mouse? |
|---|---|
| *Trp53* loss | ✅ Yes (engineered) |
| *Rb1* loss | ✅ Yes (engineered) |
| Pleomorphic lipoblasts, high-grade morphology | ✅ Yes |
| **Biphasic myxoid + pleomorphic morphology** | ❌ **No** |
| **Genome-wide cnLOH / near-haploidization** | ❌ **No** — this is the single most important unmodelled feature |
| Mediastinal predilection | ❌ No |
| Absence of *Ddit3* fusion / *Mdm2* amplification | ✅ Implicitly (not engineered in) |
| Early metastasis to lung/bone | Not characterised in the published report |

**Research gap worth flagging:** because near-haploidization is the mechanistic signature of MPLPS and no model reproduces it, the causal contribution of genome-wide LOH to the MPLPS phenotype — as opposed to being a passenger of *TP53* loss — **remains untested.**

### Model resources

MGI, IMSR, KOMP, EuMMCR and MMRRC hold the component floxed alleles (*Trp53^fl^*, *Rb1^fl^*, *Pten^fl^*) used in both models; **specific strain accession numbers were not retrieved in this session** and the compound strains should be requested from the originating laboratories (Jones lab, University of Utah, for RPP; Angeles/Dlugosz labs, University of Michigan, for ACPP).

---

## Summary of Evidence Gaps

For knowledge-base curation, the following fields should be recorded as **genuinely empty**, not merely unfilled:

1. **MONDO ID** — no term exists; NCIT:C176989 is the only exact-match identifier
2. **ICD-11 code** — not verifiable in this session
3. **Incidence and prevalence** — no figures exist at any level
4. **5-/10-year survival** — never published
5. **Quality of life** — no instrument data
6. **Transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial** — no datasets
7. **Prognostic model / validated biomarker** — none
8. **Any prospective clinical trial** — none
9. **Protective factors (genetic or environmental)** — none
10. **Environmental/lifestyle/infectious etiology** — none
11. **Disease-specific model system** — none
12. **Sex ratio** — contested; pooled n=50 gives 1:1

---

## Source List

**Primary series and molecular studies**
- Alaggio R, et al. Am J Surg Pathol 2009;33(5):645-58. PMID 19194281. DOI 10.1097/PAS.0b013e3181963c9c
- Creytens D, et al. Mod Pathol 2021;34(11):2043-2049. PMID 34168281. DOI 10.1038/s41379-021-00862-2 — [modernpathology.org](https://www.modernpathology.org/article/S0893-3952(22)00512-9/fulltext)
- Dermawan JK, et al. Mod Pathol 2022;35(11):1644-1655. PMID 35672466. DOI 10.1038/s41379-022-01107-6
- Ozcan I, et al. Mod Pathol 2026;39(11):101077. PMID 42660424. DOI 10.1016/j.modpat.2026.101077
- Zheng XC, et al. Zhonghua Bing Li Xue Za Zhi 2022;51(8):738-742. PMID 35922164
- Hofvander J, et al. Histopathology 2016;69(1):141-147. PMID 26647907. DOI 10.1111/his.12913
- Creytens D, et al. J Clin Pathol 2014;67(9):834-5. PMID 24970901
- Xie Y, et al. Front Oncol 2022;12:949962. PMID 36059611. DOI 10.3389/fonc.2022.949962
- Kojima N, et al. Virchows Arch 2024;484(1):71-81. PMID 37704823. DOI 10.1007/s00428-023-03631-5
- Elmoryah M, et al. Histopathology 2026 (online). PMID 43071997. DOI 10.1111/his.70323
- Peng R, et al. Virchows Arch 2021;479(3):537-549. PMID 33738541

**Reviews**
- Nishio J, Nakayama S, Aoki M. Cancer Genomics Proteomics 2026;23(1):1-11. PMID 41482346. DOI 10.21873/cgp.20557 — [PMC12758651](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758651/)
- Fadaei S, et al. Histol Histopathol 2024;39(9):1101-1108. PMID 38450446
- Dermawan JK. Surg Pathol Clin 2024;17(1):25-29. PMID 38278605
- Dermawan JK, Rubin BP. J Pathol 2023;260(5):637-648. PMID 37345731. DOI 10.1002/path.6140
- Arora K, Rosenberg AE. Adv Anat Pathol 2025;32(2):147-156. PMID 39434553
- Yoshida KI, Yoshida A. Surg Pathol Clin 2024;17(2):243-255. PMID 38692808
- Lesovaya EA, et al. Cancers 2024;16(2):271. PMID 38254762 — [PMC10813500](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813500/)
- Creytens D. Virchows Arch 2020;476(1):29-39. PMID 31501988; Semin Diagn Pathol 2019;36(2):129-141. PMID 30853315
- Coffin CM, Alaggio R. Pediatr Dev Pathol 2012;15(1 Suppl):239-54. PMID 22420730
- Haddox CL, Riedel RF. Fac Rev 2021;10:1. PMID 33659920
- Yuan ZQ, Liu YB. Zhonghua Wai Ke Za Zhi 2024;62(5):472-476. PMID 38548619
- Caraban BM, et al. Med Sci (Basel) 2026;14(2):275. PMID 42346814
- De Rop P, Baekelandt F. Cent European J Urol 2025;78(3):318-322. PMID 41322459
- Lam SW, et al. Curr Opin Oncol 2022;34(4):354-361. PMID 35730501

**Case reports**
- Gami S, et al. Int J Surg Case Rep 2021;87:106365. PMID 34517205
- Sinclair TJ, et al. Pediatr Surg Int 2017;33(5):631-635. PMID 28160093
- Zare SY, et al. Int J Surg Pathol 2020;28(2):225-228. PMID 31559875
- Watanabe H, et al. Diagn Pathol 2022;17(1):93. PMID 36514176
- Tseng WW, et al. BMJ Case Rep 2024;17(1):e258407. PMID 38232999
- Rodriguez KD, et al. Ann Otol Rhinol Laryngol 2022;131(2):159-163. PMID 33971750
- Rao R, et al. Rare Tumors 2023;15:20363613231212380. PMID 38074447
- Zhuo H, et al. Front Oncol 2025;15:1719603. PMID 41426340
- Shen Y, et al. J Clin Pathol 2024;77(5):358-362. PMID 38123348
- Arai T, et al. Int J Surg Pathol 2024;32(7):1339-1344. PMID 38311898
- Choi JH, et al. Medicine (Baltimore) 2022;101(44):e31360. PMID 36343027
- AlObaid B, et al. J Surg Case Rep 2022;2022(12):rjac531. PMID 36518639
- Chandrasekaran Y, et al. Cureus 2024;16(7):e65554. PMID 39192930
- Tan GZL, et al. Pathology 2024;56(1):138-141. PMID 37657991
- Aljabry M, et al. Medicine (Baltimore) 2023;102(52):e36621. PMID 38206721
- Wang Y, et al. Nucl Med Mol Imaging 2025;59(4):269-271. PMID 40686826
- Lo SW, et al. JACC Case Rep 2026;31(16):107415. PMID 41854570
- Gonzalez-Alcocer LO, et al. Cureus 2026;18(2):e103018. PMID 41798523
- Ahmad A, et al. Radiol Case Rep 2025;20(5):2500-2508. PMID 40129807
- Sung AY, et al. Int J Lab Hematol 2026 (online). PMID 43004780
- Al Kindi AH, et al. Sultan Qaboos Univ Med J 2023;23(2):271-273. PMID 37377819
- Aleksiev V, et al. Cureus 2024;16(9):e70424. PMID 39473659

**Epidemiology, treatment benchmarks, LFS surveillance, models**
- Bock S, et al. Int J Environ Res Public Health 2020;17(8):2710. PMID 32326423
- Zhao J, et al. Sci Rep 2025;15(1):1790. PMID 39805922. DOI 10.1038/s41598-025-85937-9
- Wu Y, et al. ANZ J Surg 2025;95(6):1153-1161. PMID 40272052
- Deng H, et al. Front Med 2025;12:1642820. PMID 40842535
- Judson I, et al. Lancet Oncol 2014;15(4):415-23. PMID 24618336
- Achatz MI, et al. Clin Cancer Res 2025;31(10):1831-1840. PMID 40072304. DOI 10.1158/1078-0432.CCR-24-3301
- Greer MC, et al. Clin Cancer Res 2024;30(22):5021-5033. PMID 39287924
- Sha W, et al. Bioorg Med Chem 2026. PMID 42372629
- Brown JM, et al. Neoplasia 2024;48:100956. PMID 38199172
- Shafer AM, et al. Clin Cancer Res 2025;31(23):5078-5095. PMID 40928975
- Lee EJ, Jeong KS. Vet Sci 2022;9(11):642. PMID 36423091

**Databases and ontologies queried**
- [NCBI PubMed / E-utilities](https://eutils.ncbi.nlm.nih.gov/) · [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/) (VCV000012347, VCV000437017) · [EMBL-EBI OLS4](https://www.ebi.ac.uk/ols4) (MONDO, NCIT, HP, GO, CL, UBERON, CHEBI, DOID, EFO) · [NCI EVS REST API](https://api-evsrest.nci.nih.gov) · [ClinicalTrials.gov API v2](https://clinicaltrials.gov/) · [OMIA](https://www.omia.org/) · [gnomAD](https://gnomad.broadinstitute.org/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 76 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 76 |
| On topic | 24 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:39473659` (3 mentions) - Strategies in Surgical Salvage: Navigating a Chest Wall Sarcoma Emergency.
  - shared terms: tumor, entity

Weighed against this report's own most characteristic terms: `mplp`, `tp53`, `liposarcoma`, `pleomorphic`, `myxoid`, `disease`, `exist`, `patient`, `rb1`, `clinical`, `tumor`, `loss`, `ozcan`, `serie`, `cell`, `gene`, `tumour`, `lfs`, `germline`, `entity`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 46 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 11 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0072332` (2 mentions) - the report calls it "intrinsic apoptotic signalling pathway by p53 class mediator"; GO calls it **intrinsic apoptotic signaling pathway by p53 class mediator**
- `GO:1901798` (1 mention) - the report calls it "negative/positive regulation of signal transduction by p53 class mediator"; GO calls it **positive regulation of signal transduction by p53 class mediator**
- `GO:0043518` (1 mention) - the report calls it "positive/negative regulation of DNA damage response, signal transduction by p53 class mediator"; GO calls it **negative regulation of DNA damage response, signal transduction by p53 class mediator**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.

44 of 46 terms resolved to a current term; the rest could not be looked up either way.
