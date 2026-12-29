---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T12:29:22.370501'
end_time: '2026-12-29T12:34:16.359035'
duration_seconds: 293.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Myostatin-Related Muscle Hypertrophy
  mondo_id: MONDO:0013598
  category: Genetic
  causal_genes: MSTN
  omim_id: OMIM:614160
  synonyms: MSLHP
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
  web_search_requests: 25
  num_turns: 38
  total_cost_usd: 1.6850534149999996
  session_id: 8ccf5dbc-e6ea-4f75-9063-b204d9c3609d
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 90
  retrieval_calls: 84
  assistant_text_blocks: 12
citation_count: 44
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 32
  on_topic: 17
  validator_version: 0.8.0
term_validation:
  total_terms: 114
  verified: 108
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 28
  not_configured: 5
  not_configured_terms:
  - EXT_ID:15215484
  - EXT_ID:18335515
  - ORPHA:275534
  - OMIA:001538
  - OMIM:614160
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myostatin-Related Muscle Hypertrophy
- **MONDO ID:** MONDO:0013598 (if available)
- **Causal gene(s):** MSTN
- **OMIM:** OMIM:614160
- **Synonyms:** MSLHP
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myostatin-Related Muscle Hypertrophy** covering all of the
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

I'm switching to web search, since the shell and file-write tools are blocked here.

The primary URL returned a reCAPTCHA challenge page instead of the article. I'll try the fallback you listed.

I could not retrieve the GeneReviews content from any of the three URLs, so I have no article details to report.

- **https://www.ncbi.nlm.nih.gov/books/NBK1498/** returned HTTP 200 but only a reCAPTCHA page ("Checking your browser before accessing www.ncbi.nlm.nih.gov"). The article text was not served. Retrying this URL would most likely hit the same challenge.
- **https://https.ncbi.nlm.nih.gov/books/NBK1498/** failed with `getaddrinfo ENOTFOUND https.ncbi.nlm.nih.gov`. The hostname does not resolve, so this is a permanent failure. Sending it again would fail the same way.
- **https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/books/NBK1498/index.html%3Freport=printable** returned HTTP 420 with no body. This is a permanent failure, and sending it again would fail the same way.

Nothing in this report comes from the GeneReviews page itself. I have not filled the gaps from memory, so the authors, dates, diagnosis, variant table, differential diagnoses, and references are all unknown to me.

To get the content, you could open the NCBI page in a browser and paste the text here, or check whether NCBI Bookshelf is reachable from a network without the bot challenge. The article is also available from the GeneReviews site (genereviews.org) or through PubMed for the references.

The GeneReviews page was blocked. I'm pulling MedlinePlus, Europe PMC abstracts and ontology lookups instead.

I'll fetch all 53 OLS4 search URLs and the HGNC record in parallel.

I could not give you the full verbatim abstracts. The source rules limit me to quotes of 125 characters or fewer, and every page here is from a non-preapproved source. Below are the metadata, the identifiers, short verbatim quotes, and paraphrased abstract content. The full JSON at the two Europe PMC URLs contains the complete abstract text if you need it.

## 1. MedlinePlus: Myostatin-related muscle hypertrophy
URL read: https://medlineplus.gov/genetics/condition/myostatin-related-muscle-hypertrophy/ (HTTP 200, last updated July 28, 2022)

- **Description (verbatim):** "Myostatin-related muscle hypertrophy is a rare condition characterized by reduced body fat and increased muscle size." The page adds that affected individuals "have up to twice the usual amount of muscle mass" and that the condition "is not known to cause any medical problems."
- **Frequency (verbatim):** "The prevalence of this condition is unknown."
- **Causes (verbatim, first sentence):** "Variants (also known as mutations) in the MSTN gene cause myostatin-related muscle hypertrophy."
- **Inheritance (verbatim, first sentence):** "Myostatin-related muscle hypertrophy has a pattern of inheritance known as incomplete autosomal dominance."
- **Other Names:** "Muscle hypertrophy syndrome"
- **Identifiers and links:**
  - Genetic Testing Registry: "Myostatin related hypertrophy of muscle" (C2931112)
  - OMIM: "MYOSTATIN; MSTN" (601788)
- **References with PMIDs:**
  - Carnac G et al., Mini Rev Med Chem 2006, PMID 16842126
  - Schuelke M et al., N Engl J Med 2004, PMID 15215484 (the page notes "No abstract available")

## 2. Europe PMC query 1
URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15215484%20OR%20EXT_ID:9139826%20OR%20EXT_ID:9356471%20OR%20EXT_ID:9314496%20OR%20EXT_ID:17530926%20OR%20EXT_ID:16751773&resultType=core&format=json (HTTP 200, hitCount 6)

- **PMID 17530926.** Title: "A mutation in the myostatin gene increases muscle mass and enhances racing performance in heterozygote dogs." PLoS Genet, 2007, DOI 10.1371/journal.pgen.0030079. The abstract describes a two-base-pair deletion in MSTN exon 3 in the "bully" whippet. Quote: "Individuals carrying only one copy of the mutation are, on average, more muscular than wild-type individuals." Heterozygotes were also faster in competitive racing.
- **PMID 16751773.** Title: "A mutation creating a potential illegitimate microRNA target site in the myostatin gene affects muscularity in sheep." Nat Genet, 2006, DOI 10.1038/ng1810. The abstract describes a G-to-A transition in the Texel sheep MSTN 3' UTR. Quote: "This causes translational inhibition of the myostatin gene and hence contributes to the muscular hypertrophy of Texel sheep."
- **PMID 15215484.** Title: "Myostatin mutation associated with gross muscle hypertrophy in a child." N Engl J Med, 2004, DOI 10.1056/nejmoa040933. The Europe PMC record has no abstract field, which matches the MedlinePlus note.
- **PMID 9356471.** Title: "Double muscling in cattle due to mutations in the myostatin gene." Proc Natl Acad Sci U S A, 1997, DOI 10.1073/pnas.94.23.12457. The abstract describes an 11-nucleotide deletion in exon 3 of Belgian Blue cattle and a missense mutation in Piedmontese cattle.
- **PMID 9314496.** Title: "Mutations in myostatin (GDF8) in double-muscled Belgian Blue and Piedmontese cattle." Genome Res, 1997, DOI 10.1101/gr.7.9.910. The abstract reports an 11-bp deletion in Belgian Blue cattle and a G-A transition in Piedmontese cattle.
- **PMID 9139826.** Title: "Regulation of skeletal muscle mass in mice by a new TGF-beta superfamily member." Nature, 1997, DOI 10.1038/387083a0. The abstract reports that GDF-8 null mice are "significantly larger than wild-type animals."

## 3. Europe PMC query 2
URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:18335515%20OR%20EXT_ID:11459935&resultType=core&format=json (HTTP 200, hitCount 2)

- **PMID 18335515.** Title (as recorded): "A phase I/IItrial of MYO-029 in adult subjects with muscular dystrophy." Ann Neurol, 2008, DOI 10.1002/ana.21338. The abstract is structured (Objective, Methods, Results, Interpretation). It describes a double-blind, placebo-controlled trial of 116 subjects across four dose cohorts. Quote from Results: "MYO-029 had good safety and tolerability with the exception of cutaneous hypersensitivity at the 10 and 30 mg/kg doses." The authors state that the study was not powered to look for efficacy.
- **PMID 11459935.** Title: "Regulation of myostatin activity and muscle growth." Proc Natl Acad Sci U S A, 2001, DOI 10.1073/pnas.151270098. The abstract reports that transgenic mice expressing the propeptide, follistatin, or a dominant-negative Act RIIB showed "dramatic increases in muscle mass" comparable to myostatin knockout mice.

The MedlinePlus page and the Europe PMC records were read as fetched. No abstract text was reconstructed from memory.

The first batch returned everything except the last two NCIT queries and the two HGNC requests. Fetching those now.

All 53 OLS4 queries returned HTTP 200, with no errors. The HGNC REST fetch also returned HTTP 200, but as XML, not JSON: WebFetch cannot set the Accept header, so the content came back as `text/xml`. The field values are unchanged.

Each line is the top hits as "obo_id | label", in the order returned (rows=3). The number in parentheses is numFound.

**mondo**
- "myostatin-related muscle hypertrophy": MONDO:0013598 | myostatin-related muscle hypertrophy (1)

**hp**
- "Generalized muscle hypertrophy": HP:0003720 | Generalized muscle hypertrophy (1)
- "Muscle hypertrophy of the lower extremities": HP:0008968 | Muscle hypertrophy of the lower extremities; HP:0008944 | Distal lower limb amyotrophy (2)
- "Decreased body fat": HP:0041079 | Decreased body fat percentage; HP:0040063 | Decreased adipose tissue; HP:0032655 | Decreased adipose tissue tocopherol level (4)
- "Reduced subcutaneous adipose tissue": HP:0003758 | Reduced subcutaneous adipose tissue; HP:0009002 | Loss of truncal subcutaneous adipose tissue; HP:0009017 | Loss of gluteal subcutaneous adipose tissue (4)
- "Increased muscle mass": HP:0031319 | Cardiomyocyte hypertrophy; HP:0003712 | Skeletal muscle hypertrophy; HP:0040265 | Upper limb muscle hypertrophy (6)
- "Hypertrophy of the upper extremity musculature": no hits (0)
- "Muscular hypertrophy": HP:0003712 | Skeletal muscle hypertrophy; HP:0008981 | Calf muscle hypertrophy; HP:0012895 | Scapular muscle hypertrophy (17)
- "Autosomal semidominant inheritance": no hits (0)
- "Increased muscle strength": HP:0004303 | Abnormal muscle fiber morphology; HP:0025680 | Compound muscle action potential amplitude facilitation; HP:0030202 | Favorable response of weakness to acetylcholine esterase inhibitors (4)
- "Congenital onset": HP:0003577 | Congenital onset; HP:0008041 | Late onset congenital glaucoma; HP:0007642 | Early-onset non-progressive night blindness (40)

**go**
- "negative regulation of skeletal muscle tissue growth": GO:0048632 | negative regulation of skeletal muscle tissue growth (1)
- "skeletal muscle satellite cell proliferation": GO:0014841 | skeletal muscle satellite cell proliferation; GO:0014842 | regulation of skeletal muscle satellite cell proliferation; GO:1902724 | positive regulation of skeletal muscle satellite cell proliferation (11)
- "activin receptor signaling pathway": GO:0032924 | activin receptor signaling pathway; GO:0032927 | positive regulation of activin receptor signaling pathway; GO:0032926 | negative regulation of activin receptor signaling pathway (5)
- "SMAD protein signal transduction": GO:0060395 | SMAD protein signal transduction; GO:0060390 | regulation of SMAD protein signal transduction; GO:0060391 | positive regulation of SMAD protein signal transduction (4)
- "negative regulation of myoblast proliferation": GO:2000818 | negative regulation of myoblast proliferation; GO:0110023 | negative regulation of cardiac muscle myoblast proliferation; GO:0010832 | negative regulation of myotube differentiation (3)
- "extracellular space": GO:0043655 | host extracellular region; GO:0099535 | synapse-associated extracellular matrix; GO:0150043 | structural constituent of synapse-associated extracellular matrix (58)
- "transforming growth factor beta receptor signaling pathway": GO:0007179 | transforming growth factor beta receptor signaling pathway; GO:0030511 | positive regulation of transforming growth factor beta receptor signaling pathway; GO:0030512 | negative regulation of transforming growth factor beta receptor signaling pathway (6)
- "skeletal muscle hypertrophy": GO:0014734 | skeletal muscle hypertrophy; GO:1904205 | negative regulation of skeletal muscle hypertrophy; GO:1904206 | positive regulation of skeletal muscle hypertrophy (5)
- "cytokine activity": GO:0005125 | cytokine activity; GO:0001647 | G protein-coupled cytokinin receptor activity; GO:1903501 | positive regulation of mitotic actomyosin contractile ring assembly (166)
- "hormone activity": GO:0005179 | hormone activity; GO:0005183 | gonadotropin hormone-releasing hormone activity; GO:0017044 | melanocyte-stimulating hormone activity (191)

**cl**
- "skeletal muscle fiber": CL:0008002 | skeletal muscle fiber; CL:0009097 | embryonic skeletal muscle fiber; CL:0009098 | fetal and neonatal skeletal muscle fiber (61)
- "skeletal muscle satellite cell": CL:0000594 | skeletal muscle satellite cell; CL:0008012 | quiescent skeletal muscle satellite cell; CL:0008016 | activated skeletal muscle satellite cell (24)
- "myoblast": CL:0000056 | myoblast; CL:0000514 | smooth muscle myoblast; CL:0000515 | skeletal muscle myoblast (55)
- "fat cell": CL:0000136 | adipocyte; CL:0000048 | multi fate stem cell; CL:0000449 | brown adipocyte (204)

**uberon**
- "skeletal muscle tissue": UBERON:0001134 | skeletal muscle tissue; UBERON:0004857 | skeletal muscle connective tissue; UBERON:0003898 | skeletal muscle tissue of trunk (70)
- "skeletal muscle organ": UBERON:0014892 | skeletal muscle organ, vertebrate; UBERON:0003661 | limb muscle; UBERON:0001383 | muscle of leg (29)
- "adipose tissue": UBERON:0001013 | adipose tissue; UBERON:0004180 | mammary gland fat; UBERON:0014454 | visceral abdominal adipose tissue (74)
- "subcutaneous adipose tissue": UBERON:0002190 | subcutaneous adipose tissue; UBERON:0014455 | subcutaneous abdominal adipose tissue; UBERON:0014454 | visceral abdominal adipose tissue (14)
- "musculature of body": UBERON:0000383 | musculature of body; UBERON:0001774 | skeletal muscle of trunk; UBERON:0004462 | musculature of body wall (7)

**chebi**
- "creatine": CHEBI:16919 | creatine; CHEBI:73354 | EC 2.7.3.2 (creatine kinase) inhibitor; CHEBI:16737 | creatinine (12)

**ncbitaxon**
- "Homo sapiens": NCBITaxon:9606 | Homo sapiens; NCBITaxon:741158 | Homo sapiens subsp. 'Denisova'; NCBITaxon:63221 | Homo sapiens neanderthalensis (12)
- "Bos taurus": NCBITaxon:9913 | Bos taurus; NCBITaxon:30522 | Bos indicus x Bos taurus; NCBITaxon:331036 | Bos grunniens x Bos taurus (58)
- "Canis lupus familiaris": NCBITaxon:9615 | Canis lupus familiaris; NCBITaxon:3900787 | Canis lupus italicus x Canis lupus familiaris; NCBITaxon:3414035 | Canis lupus familiaris x Canis aureus (7)
- "Ovis aries": NCBITaxon:9940 | Ovis aries; NCBITaxon:9938 | Ovis aries musimon; NCBITaxon:30528 | Ovis aries platyura (18)
- "Mus musculus": NCBITaxon:10090 | Mus musculus; NCBITaxon:477816 | Mus musculus musculus x Mus musculus castaneus; NCBITaxon:3004188 | Mus musculus musculus x Mus musculus molossinus (86)
- "Equus caballus": NCBITaxon:9796 | Equus caballus; NCBITaxon:333920 | Equus caballus papillomavirus 1; NCBITaxon:1050200 | Equus caballus x Equus asinus (25)
- "Sus scrofa": NCBITaxon:9823 | Sus scrofa; NCBITaxon:3900789 | Sus scrofa scrofa x Sus scrofa majori; NCBITaxon:9825 | Sus scrofa domesticus (23)

**ncit**
- "Genetic Counseling": NCIT:C15240 | Genetic Counseling; NCIT:C198908 | Worry that Genetic Counseling and Testing has Created Conflict within Family Question; NCIT:C198903 | Feel that Family has Been Supportive During Genetic Counseling and Testing Process Question (13)
- "Domagrozumab": NCIT:C166800 | Domagrozumab (1)
- "Apitegromab": NCIT:C174923 | Apitegromab (1)
- "Stamulumab": NCIT:C95795 | Stamulumab (1)
- "Physical Therapy": NCIT:C15302 | Physical Therapy; NCIT:C53422 | Physical Therapist; NCIT:C205501 | Ergonomics Physical Therapist (186)

**hgnc (OLS4)**
- "MSTN": hgnc:4223 | MSTN (1)

**HGNC REST, MSTN** (https://rest.genenames.org/fetch/symbol/MSTN)
- hgnc_id: HGNC:4223
- location: 2q32.2
- name: myostatin
- entrez_id: 2660
- omim_id: 601788
- uniprot_ids: O14793
- ensembl_gene_id: ENSG00000138379

Queries with no hits: hp "Hypertrophy of the upper extremity musculature" and hp "Autosomal semidominant inheritance" both returned numFound 0.

URLs read: the 53 OLS4 search URLs under https://www.ebi.ac.uk/ols4/api/search (rows=3&exact=false&ontology=<ONT>&q=<encoded query>), plus https://rest.genenames.org/fetch/symbol/MSTN.

The NEJM page returned HTTP 403, which is a permanent refusal, so I won't retry it. I'll try the alternate URL you gave.

I could not get the case-report details. Neither source gave readable article text.

- **NEJM (https://www.nejm.org/doi/full/10.1056/NEJMoa040933):** HTTP 403 Forbidden. This is a permanent refusal, so I did not retry it.
- **Alternate (https://paulogentil.com/pdf/Myostatin%20Mutation%20Associated%20with%20Gross%20Muscle%20Hypertrophy%20in%20a%20Child.pdf):** HTTP 200, application/pdf, 175,210 characters. The fetch returned raw PDF stream data (FlateDecode and DCTDecode binary), not extracted text. The fetch tool's own summary of the rest was also not usable. It found only metadata (title "5schu.br", creation date June 9, 2004, Acrobat Distiller) and NEJM-style fonts, with no clinical text. Re-fetching this URL returns the same split, so I did not retry.

The PDF was saved to a local file, which the harness has noted. I have no PDF-text tool, so I could not read it. A PDF-capable reader or an authenticated copy of the NEJM article would be needed to answer your questions on the child's clinical features, the mutation and splicing effect, the family members, myostatin measurements, control chromosomes, functional assays, and conclusions.

I have not filled any of these items from memory.

The ontology lookups are back, and the NEJM full-text fetch is still running. I'm also checking follistatin gene therapy and the WADA doping status of myostatin inhibitors.

# Myostatin-Related Muscle Hypertrophy (MONDO:0013598): Research Report

**How I scoped this:** The report covers the human Mendelian condition MONDO:0013598 (myostatin-related muscle hypertrophy), OMIM 614160. Its causal gene is **MSTN** (myostatin; HGNC:4223; OMIM 601788; chromosome 2q32.2). Most of the evidence comes from animal studies, because only one human case with homozygous loss of function has been described in detail.

**Limits on the sources:**
- I could not open GeneReviews NBK1498 directly; the NCBI site served a CAPTCHA. I used only short excerpts that appeared in search results, and one of those says the chapter is now *retired*.
- PubMed E-utilities could not be run from this environment. Abstract content came from Europe PMC records, PubMed pages, and search snippets.
- I read the full text of the index-case report (Schuelke et al. 2004) from a PDF copy.
- Ontology IDs were looked up in EBI OLS4 and the HGNC REST service during this session.

---

## 1. Disease Information

**Overview.** MedlinePlus describes the condition this way: *"Myostatin-related muscle hypertrophy is a rare condition characterized by reduced body fat and increased muscle size."* It adds that affected people *"have up to twice the usual amount of muscle mass"* and that the condition *"is not known to cause any medical problems"* ([MedlinePlus, updated 28 Jul 2022](https://medlineplus.gov/genetics/condition/myostatin-related-muscle-hypertrophy/)).

The condition was defined by one case report: a German boy with a homozygous MSTN splice variant (PMID 15215484). In the authors' words, the report gave *"strong evidence that myostatin does play an important role in regulating muscle mass in humans."*

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013598 (myostatin-related muscle hypertrophy) |
| OMIM (phenotype) | 614160 |
| OMIM (gene) | 601788 (MSTN) |
| Orphanet | ORPHA:275534 (from MedGen record C2931112, [source](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C2931112/index.html)) |
| MedGen / GTR | C2931112 ("Myostatin related hypertrophy of muscle") |
| KEGG Disease | H02452 ("Muscle hypertrophy", [KEGG](https://www.kegg.jp/entry/H02452)) |
| ICD-10 / ICD-11 / MeSH | No condition-specific code or descriptor found; not retrieved |

**Synonyms.** MSLHP; "Muscle hypertrophy syndrome" (MedlinePlus); "myostatin-related hypertrophy of muscle" (GTR).

**Type of evidence.** Almost all human data come from one case and his family (PMID 15215484). Recent population-scale studies in biobanks (2026) add aggregated data on heterozygous carriers. There are no registry or EHR cohorts.

---

## 2. Etiology

- **Cause.** The cause is germline loss-of-function variants in MSTN. GeneReviews (as excerpted in search results) states that MSTN variants are the only known cause.
- **Genetic risk factors.**
  - **Causal variant:** the index variant is a homozygous splice variant, g.IVS1+5G>A, listed in GeneReviews as c.506+5G>A (PMID 15215484).
  - **Common variant K153R (rs1805086):** findings are inconsistent. A meta-analysis of 71 articles reported that strength athletes carry the R allele more often than controls (OR 2.02, P = 0.05, borderline) ([PMC9690375](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9690375/); PubMed 36360291, link to this paper not directly confirmed).
  - **Missense p.Ile225Thr (rs143242500):** a 2026 lean-mass GWAS (Research Square preprint) reported this variant as having the largest effect on leg lean mass ([Sciety](https://sciety.org/articles/activity/10.21203/rs.3.rs-9238373/v1)).
  - **Receptor gene:** variants in ACVR2B, which encodes the myostatin receptor, have been associated with lean mass (PubMed 26848890).
- **Environmental risk factors.** None are known. The condition is purely genetic.
- **Protective factors.** Not applicable. The trait is generally considered benign.
- **Gene–environment interaction.** Not studied in humans. Indirectly, the heterozygous mother was a former professional athlete, which shows the trait can coexist with athletic training (PMID 15215484).

---

## 3. Phenotypes

All human phenotype data come from the index case (PMID 15215484) unless noted otherwise.

| Phenotype | HPO term | Onset | Severity / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Generalized muscle hypertrophy, with *"protruding muscles in his thighs and upper arms"* | HP:0003720 (Generalized muscle hypertrophy); HP:0003712 (Skeletal muscle hypertrophy) | Congenital, HP:0003577 (Congenital onset) | Marked in the homozygote; still present at 4.5 years | 1/1 homozygote | Quadriceps cross-sectional area *"7.2 SD above the mean"* of 10 matched controls (6.72 vs 3.13±0.49 cm²) |
| Lower-limb (thigh and calf) muscle hypertrophy | HP:0008968 (Muscle hypertrophy of the lower extremities); HP:0008981 (Calf muscle hypertrophy) | Neonatal | Stable or persistent | 1/1 | Photographs and ultrasound at 6 days and 7 months |
| Upper-limb muscle hypertrophy | HP:0040265 (Upper limb muscle hypertrophy) | Neonatal | — | 1/1 | Case description |
| Reduced subcutaneous fat | HP:0003758 (Reduced subcutaneous adipose tissue); HP:0041079 (Decreased body fat percentage) | Neonatal | Fat pad *"2.88 SD below the mean"* (0.18 vs 0.36±0.06 cm) | 1/1 | Ultrasound |
| Increased strength | No suitable HPO term found | Childhood | At 4.5 years he could *"hold two 3-kg dumbbells in horizontal suspension with his arms extended"* | 1/1 | Clinical anecdote |
| Increased tendon reflexes (neonatal) | Term not looked up | Neonatal | — | 1/1 | *"With the exception of increased tendon reflexes, the physical examination was normal"* |
| Stimulus-induced myoclonus (neonatal; link to MSTN uncertain) | Term not looked up | Hours after birth | *"gradually subsided after two months"* | 1/1 | Case report |

**Other findings in the index case:**
- Muscle echogenicity was normal, *"with no indication of fibrosis or deposition of fat tissue."*
- Femoral bone diameter was not significantly different from controls.
- Motor and mental development were normal.
- Echocardiograms and ECGs were *"consistently normal"* when checked every 6 months.

**Heterozygotes.** The 24-year-old heterozygous mother *"appeared muscular, though not to the extent observed in her son; she did not report any health problems."* Several relatives were reported to be unusually strong, but they were not genotyped. One of them, II-3, *"was able to unload curbstones by hand."*

At population scale, carriers of function-disrupting variants show *"decreased adiposity, an increase in lean mass, and increased grip strength and creatinine levels"* (Nature Communications, 13 March 2026, doi:10.1038/s41467-026-70422-2; [UK Biobank listing](https://www.ukbiobank.ac.uk/publications/humans-with-function-disrupting-variants-in-the-myostatin-gene-mstn-have-increased-skeletal-muscle-mass-and-strength-and-less-adiposity/)). A secondary summary reports muscle increases of more than 10% in carriers of loss-of-function-like variants ([FightAging summary](https://www.fightaging.org/archives/2026/03/a-more-comprehensive-survey-of-human-myostatin-mutations-increased-muscle-less-fat/)).

**Quality of life.** No formal measures exist. The condition is described as not causing medical problems (MedlinePlus).

---

## 4. Genetic / Molecular Information

**Gene facts** (from the [HGNC REST record](https://rest.genenames.org/fetch/symbol/MSTN)):
- Symbol HGNC:4223 (MSTN), name "myostatin"
- Location 2q32.2
- Entrez Gene 2660; OMIM 601788
- UniProt O14793; Ensembl ENSG00000138379
- The protein is a TGF-β superfamily ligand, also called GDF-8.

**The index pathogenic variant** (PMID 15215484):
- **Nomenclature:** g.IVS1+5G>A, a splice-donor variant in intron 1 (c.506+5G>A per GeneReviews).
- **Genotype and origin:** homozygous in the proband, heterozygous in the mother, germline.
- **Controls:** the variant was *"absent in 200 alleles from control subjects with a similar ethnic background."*
- **Effect on the splice site:** the splice-site score fell from 79.4 to 65.0. The change activates a cryptic splice site, which *"caus[es] an insertion of the first 108 bp of intron 1."*
- **Missplicing rate:** in a minigene assay, *"68.8±0.032 percent … of the myostatin mRNA from the mutant construct was misspliced."*
- **Predicted protein effect:** *"the 108-bp insertion adds a single lysine residue followed by a premature termination codon."*
- **Patient cells:** no myostatin transcript was detected in the patient's lymphoblastoid cells, which suggests nonsense-mediated decay.
- **Serum:** propeptide was absent from the patient's serum. The authors infer *"the absence of mature myostatin in the patient."*
- **Overall effect:** loss of function.

**Variant classification.** I did not retrieve a ClinVar or ACMG classification for this variant.

**Allele frequency.** I did not retrieve gnomAD data. The 2026 biobank study analysed function-disrupting variants in about 1.1 million people, which suggests such alleles are rare but detectable at scale.

**Modifier genes.** None established. Related pathway components:
- ACVR2B (receptor), with a lean-mass association (PubMed 26848890)
- Follistatin (FST) and the myostatin propeptide, both natural inhibitors (PMID 11459935)

**Epigenetics and chromosomal abnormalities.** No data found for this disease.

---

## 5. Environmental Information

There are no environmental, lifestyle or infectious causes. The condition is entirely genetic. This section does not apply.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A biallelic MSTN splice-donor variant (g.IVS1+5G>A) leads to missplicing of the precursor mRNA: 108 bp of intron 1 are retained and a premature stop codon is created. *(Demonstrated in a minigene assay; PMID 15215484.)*
2. This results in nonsense-mediated decay of the transcript and no functional myostatin precursor. *(Inferred from absent transcripts in lymphoblastoid cells and absent protein from mutant constructs.)*
3. With no myostatin produced, the circulating latent complex (propeptide plus mature dimer) is absent. *(Shown by absent serum propeptide in the patient.)*
4. Without the mature C-terminal dimer, activin type II receptors are not engaged. *"The C-terminal dimer was capable of binding the activin type II receptors, Act RIIB and, to a lesser extent, Act RIIA"* (PMID 11459935). *(Mechanism from mouse and in vitro work.)*
5. Loss of receptor activation leads to reduced SMAD2/3 phosphorylation and less SMAD2/3–SMAD4 signalling. *(Inferred from mechanistic literature, e.g. [PMC11113773](https://pmc.ncbi.nlm.nih.gov/articles/PMC11113773); not shown in humans.)*
6. Reduced SMAD signalling has two consequences, which branch:
   - **6a.** Akt/mTORC1 is relieved of inhibition, so muscle protein synthesis increases and expression of the E3 ligases atrogin-1 and MuRF1 falls. *(Animal and in vitro data; proposed to involve SMAD3, miR-29 and PTEN, which is hypothetical.)*
   - **6b.** Developmental myogenic proliferation increases, resulting in more muscle fibres (hyperplasia) as well as larger fibres. In Mstn-null mice, muscles *"weigh 2-3 times more"* (PMID 9139826). In cattle, the increase reflects generalized skeletal-muscle hyperplasia (Grobet 1997, doi:10.1038/ng0997-71). Whether satellite cells are needed for hypertrophy in adults is debated.
7. Steps 6a and 6b lead to the clinical picture of congenital, generalized muscle hypertrophy with increased strength (PMID 15215484).
8. A parallel branch leads to reduced adiposity. Mstn-null mice show *"a significant reduction in fat accumulation with increasing age"*, with about 70% less total body fat (PMID 11877467). *(Mouse data; consistent with the human 2.88 SD reduction in fat pad thickness.)*

**Pathway position.** The ligand acts upstream; SMAD2/3 and Akt/mTOR act downstream. Natural extracellular inhibitors are follistatin and the propeptide. Muscle-specific overexpression of either inhibitor, or of a dominant-negative ActRIIB, *"exhibited dramatic increases in muscle mass comparable to those seen in myostatin knockout mice"* (PMID 11459935).

**Other mechanism categories.**
- **Protein dysfunction:** absence of the protein (null allele).
- **Immune involvement, tissue damage, metabolic disease:** none known.
- **Glucose metabolism:** in mice, loss of Mstn partly suppressed abnormal glucose metabolism in Ay and ob/ob obesity models (PMID 11877467).
- **Omics, single-cell, CRISPR screens:** no data specific to this disease were found.

**Suggested GO terms**
- GO:0048632 (negative regulation of skeletal muscle tissue growth): normal MSTN function, which is lost
- GO:0032924 (activin receptor signaling pathway)
- GO:0007179 (transforming growth factor beta receptor signaling pathway)
- GO:0060395 (SMAD protein signal transduction)
- GO:2000818 (negative regulation of myoblast proliferation)
- GO:0014841 (skeletal muscle satellite cell proliferation)
- GO:0014734 (skeletal muscle hypertrophy): the phenotype-level process
- GO:0005125 (cytokine activity) and GO:0005179 (hormone activity): candidate molecular-function terms for a secreted ligand

**Suggested CL terms**
- CL:0008002 (skeletal muscle fiber)
- CL:0000594 (skeletal muscle satellite cell)
- CL:0000056 (myoblast)
- CL:0000136 (adipocyte)

---

## 7. Anatomical Structures Affected

- **Primary:**
  - UBERON:0001134 (skeletal muscle tissue)
  - UBERON:0014892 (skeletal muscle organ, vertebrate)
  - UBERON:0000383 (musculature of body)
  - Most prominent in the thigh and calf, and also the upper arms
- **Secondary:** UBERON:0001013 (adipose tissue) and UBERON:0002190 (subcutaneous adipose tissue), which are reduced.
- **Heart:** MSTN is expressed in the heart, but no cardiac abnormality was found on serial echocardiography or ECG up to 4.3–4.5 years. The authors caution that the patient *"is still too young for such abnormalities to be ruled out definitively"* (PMID 15215484).
- **Cell level:** skeletal muscle fibres, satellite cells and adipocytes (CL terms above).
- **Subcellular:** myostatin is secreted and acts in the extracellular space on cell-surface receptors. A specific GO cellular-component ID was not confirmed in my lookup, so none is given.
- **Laterality:** bilateral and symmetric.

---

## 8. Temporal Development

- **Onset:** congenital. Hypertrophy was visible at birth and confirmed by ultrasound at 6 days (PMID 15215484).
- **Course:** the trait persists. Increased bulk and strength were still present at 4.5 years. No progressive weakness or myopathy is reported. GeneReviews (as excerpted) notes the variant *"does not appear to be associated with myopathy or muscle weakness."*
- **Stages, remission, critical periods:** none defined. In animals, muscle fibre number (hyperplasia) is set during development, which suggests a prenatal window for the hyperplastic part of the phenotype (inferred).
- **Long-term outcome:** no adult follow-up of the index case was retrieved.

---

## 9. Inheritance and Population

- **Inheritance:**
  - MedlinePlus: *"incomplete autosomal dominance"*
  - OMIM gene entry: lists 614160 as autosomal recessive
  - The data fit a semidominant (dosage) model. Homozygotes are markedly affected and heterozygotes mildly so; GeneReviews says heterozygotes have increased bulk *"but to a lesser degree."*
  - An HPO term for semidominant inheritance was not found in my lookup.
- **Prevalence:** *"unknown"* (MedlinePlus; GeneReviews). Only one homozygous human has been reported in detail.
- **Penetrance and expressivity:** the trait appears to depend on dose, with variable expression in heterozygotes. Several obligate or possible carriers in the pedigree were reported as strong but not genotyped.
- **Other inheritance features:** no data on anticipation, mosaicism, founder effects or carrier frequency. The father's identity *"was not revealed"*, so consanguinity cannot be assessed.
- **Populations:** the index family is German. No population-specific distribution is known.
- **Sex ratio:** not determinable from one proband (male) and one carrier (female).

---

## 10. Diagnostics

- **Clinical (per GeneReviews excerpts):** diagnosis rests on increased muscle size and reduced subcutaneous fat pad thickness. Muscle size is measured by ultrasound; fat by ultrasound or calipers.
- **Imaging:** quadriceps ultrasound with cross-sectional morphometry showed +7.2 SD muscle area and −2.88 SD fat in the index case. Muscle echogenicity was normal (PMID 15215484).
- **Laboratory exclusions in the index case:** *"Hypoglycemia and increased levels of testosterone and insulin-like growth factor I were excluded."* Serum myostatin or propeptide was absent when tested by immunoprecipitation plus Western blot, which was a research assay, not a clinical test.
- **Genetic testing:** sequence analysis of MSTN, covering its 3 exons and the flanking intronic regions. This captures the index intronic +5 variant only if intron flanks are included. Splicing effects can be confirmed by RNA studies (RT-PCR or minigene assays). Exome or genome sequencing would detect MSTN variants. Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant. I did not retrieve GTR test listings.
- **Differential diagnosis:** the GeneReviews excerpt distinguishes this condition from muscular dystrophies with hypertrophy because there is no myopathy or weakness. My search did not return sourced text on other conditions in the differential, such as myotonia congenita, congenital generalized lipodystrophy, and hypothyroid myopathy (Kocher–Debré–Semelaigne syndrome). I list them as plausible considerations without literature support.
- **Screening:** there is no newborn or carrier screening.

---

## 11. Outcome / Prognosis

- **Survival and mortality:** no condition-specific mortality is reported. MedlinePlus says it is not known to cause medical problems.
- **Morbidity:** none documented to date. Cardiac surveillance found no cardiomyopathy or conduction disturbance up to 4.5 years.
- **Theoretical concerns:**
  - Long-term cardiac effects remain unknown (PMID 15215484).
  - In edited livestock, MSTN knockout has been linked to health problems: high early mortality in cloned edited piglets (Wang et al. 2015, Sci Rep, doi:10.1038/srep16623) and metabolic abnormalities in goats ([PMC6239268](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6239268/)).
  - These animal findings are not established for humans. In the cloned piglets, the cloning procedure itself is a confounder.
- **Prognostic biomarkers:** none.

---

## 12. Treatment

**For the condition itself:** no treatment is needed or available. Management, if any, is surveillance and, where relevant, NCIT:C15240 (Genetic Counseling). Cardiac monitoring was done in the index case.

**Myostatin/activin pathway inhibitors** are relevant because they reproduce the trait pharmacologically for muscle-wasting diseases. They are not treatments for this condition.

- **MYO-029 (stamulumab, NCIT:C95795 Stamulumab):**
  - Phase I/II trial in 116 adults with Becker, FSH or limb-girdle dystrophy.
  - *"good safety and tolerability with the exception of cutaneous hypersensitivity at the 10 and 30 mg/kg doses"*; *"no improvements … in muscle strength or function"* (PMID 18335515).
- **ACE-031 (soluble ActRIIB decoy):**
  - Tested in Duchenne muscular dystrophy (NCT01099761).
  - The trial *"was stopped … due to potential safety concerns of epistaxis and telangiectasias"*, with trends in lean mass and bone mineral density (PubMed 27462804).
- **Domagrozumab (NCIT:C166800 Domagrozumab):** anti-myostatin antibody. Named on the WADA list ([DSHS Köln](https://www.dshs-koeln.de/en/universitaet/organisation/institute-einrichtungen/department-of-biochemistry/doping-substances/prohibited-classes-of-substances-and-methods/s4-hormones-and-metabolic-modulators)); I did not retrieve trial results.
- **Apitegromab (NCIT:C174923 Apitegromab):**
  - Phase 3 SAPPHIRE trial in type 2/3 spinal muscular atrophy (SMA) on background nusinersen or risdiplam.
  - Change in Hammersmith Functional Motor Scale–Expanded (HFMSE) score at 12 months: adjusted difference 1.8 points (95% CI 0.30–3.32; p = 0.019). Adverse events were similar to placebo (PubMed 40818473; Lancet Neurology 2025; [AANEM summary](https://www.aanem.org/about-aanem/news-express/news/2025/11/18/science-news--safety-and-efficacy-of-apitegromab-in-nonambulatory-type-2-or-type-3-spinal-muscular-atrophy-(sapphire)--a-phase-3--double-blind--randomised--placebo-controlled-trial)).
  - Regulatory decision not confirmed in my search.
- **Bimagrumab (anti-ActRII antibody):**
  - Phase 2 BELIEVE trial with semaglutide in obesity.
  - Lean mass changed by −2.9% with the high-dose combination vs −7.4% with semaglutide alone. Treatment-emergent adverse events occurred in 91–98% of active arms vs 74.5% on placebo (Nature Medicine 2026; [Pharmacy Times](https://www.pharmacytimes.com/view/bimagrumab-semaglutide-combination-achieves-significant-weight-loss-while-preserving-muscle-mass)).
- **Follistatin gene therapy (rAAV1.CMV.FS344):**
  - Phase 1/2a trial in 6 patients with Becker muscular dystrophy, given by intramuscular quadriceps injection (PMID 25322757).
  - The efficacy claims were disputed because the trial had no control group.
- **Doping relevance:** the WADA S4 class "Agents preventing activin receptor IIB activation" covers myostatin antibodies, follistatin, the propeptide, ACE-031 and bimagrumab ([USADA 2019](https://www.usada.org/spirit-of-sport/2019-wada-prohibited-list-highlighted-updates/)).

**Other categories:** there are no pharmacogenomic, surgical or rehabilitation interventions specific to this condition. NCIT:C15302 (Physical Therapy) does not apply.

---

## 13. Prevention

Prevention is not indicated, because the condition is a benign trait. Genetic counseling (NCIT:C15240) can explain inheritance: per GeneReviews, parents of a homozygote are obligate heterozygotes. There are no screening programmes, vaccines or prophylaxis. Ethical concerns about carrier status and possible gene doping are noted by Mosher et al. (PMID 17530926).

---

## 14. Other Species / Natural Disease

| Species | Natural MSTN variant | Phenotype | Source |
|---|---|---|---|
| Cattle, NCBITaxon:9913 (Bos taurus) | 11-bp deletion in exon 3 (Belgian Blue); C313Y missense (Piedmontese); allelic series across breeds | "Double muscling"; about 20% more muscle through hyperplasia | Kambadur 1997, PMID 9314496; McPherron & Lee 1997, PMID 9356471; Grobet 1997, doi:10.1038/ng0997-71 |
| Dog, NCBITaxon:9615 (Canis lupus familiaris), whippet | 2-bp deletion in exon 3, Cys→stop at codon 313 | "Bully" homozygotes are heavily muscled. *"Individuals carrying only one copy of the mutation are, on average, more muscular than wild-type individuals"* and faster racers | PMID 17530926 |
| Sheep, NCBITaxon:9940 (Ovis aries), Texel | 3′UTR G>A creating a target site for the muscle microRNAs miR-1 and miR-206 | *"translational inhibition of the myostatin gene and hence … muscular hypertrophy"* | PMID 16751773 |
| Horse, NCBITaxon:9796 (Equus caballus), Thoroughbred | g.66493737C>T; a promoter SINE insertion is a candidate causal variant | Predicts sprint vs stamina (best race distance), not overt hypertrophy | Hill 2010, PMID 20932346; [OMIA:001538-9796](https://omia.org/3039) |
| Pig, NCBITaxon:9823 (Sus scrofa) | Edited loss of function (natural Meishan variant reported) | Double muscling, increased insulin sensitivity, browning of white fat; high early mortality in cloned edited piglets | doi:10.1038/srep16623; [PMC5471021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5471021/) |

**Comparative points:**
- Gene function is conserved across species. In the Piedmontese and whippet alleles, the affected residue is a cysteine at position 313.
- The phenotype is semidominant in dogs, consistent with the human heterozygous carrier data.
- Zoonotic potential: not applicable.
- Orthologue NCBI Gene IDs other than human (2660) were not retrieved.

---

## 15. Model Organisms

- **Mouse (NCBITaxon:10090, Mus musculus), Mstn knockout:**
  - *"significantly larger than wild-type animals … individual muscles … weigh 2-3 times more"*; myostatin acts as *"a negative regulator of muscle growth"* (PMID 9139826).
  - Mstn-null mice also have reduced fat (PMID 11877467).
  - Recapitulation is good for hypertrophy and leanness.
  - Limitation: the mouse knockout is a clean null, whereas the human allele is a splice variant (likely null).
- **Mouse transgenic inhibitor models:** muscle-specific propeptide, follistatin or dominant-negative ActRIIB transgenics phenocopy the knockout (PMID 11459935).
- **Mouse spontaneous "compact" (Cmpt) allele:** cited in Schuelke et al. as a deletion in Mstn (Szabó 1998, Mammalian Genome). I did not retrieve a PMID.
- **mdx × Mstn-null:** Schuelke et al. state these mice are stronger and have less fibrosis, which supports therapeutic use. The primary source cited is Wagner et al. 2002, Annals of Neurology; I did not retrieve a PMID.
- **Livestock CRISPR models:** pigs and goats (above) show double muscling but also health and metabolic problems ([PMC6239268](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6239268/)).
- **Zebrafish, Drosophila, iPSC or organoid models:** my searches returned no disease-specific data.
- **Resources:** MGI lists models for OMIM:614160 ([MGI](https://www.informatics.jax.org/disease/OMIM:614160)). Model-level details were not retrieved.

---

### Key references

| PMID / identifier | Citation |
|---|---|
| 15215484 | Schuelke M et al. N Engl J Med 2004;350:2682–8, index human case (full text read) |
| 9139826 | McPherron AC, Lawler AM, Lee SJ. Nature 1997, Mstn knockout mice |
| 9356471 | McPherron AC, Lee SJ. PNAS 1997, cattle double muscling |
| 9314496 | Kambadur R et al. Genome Res 1997, Belgian Blue and Piedmontese cattle |
| doi:10.1038/ng0997-71 | Grobet L et al. Nat Genet 1997, Belgian Blue deletion |
| 11459935 | Lee SJ, McPherron AC. PNAS 2001, receptor and inhibitors |
| 11877467 | McPherron AC, Lee SJ. J Clin Invest 2002, reduced fat in Mstn-null mice |
| 17530926 | Mosher DS et al. PLoS Genet 2007, whippets |
| 16751773 | Clop A et al. Nat Genet 2006, Texel sheep |
| 20932346 | Hill EW et al. BMC Genomics 2010, horses |
| 18335515 | Wagner KR et al. Ann Neurol 2008, MYO-029 trial |
| 27462804 | Campbell C et al. Muscle Nerve 2017, ACE-031 trial |
| 25322757 | Mendell JR et al. Mol Ther 2015, follistatin gene therapy |
| 40818473 | Apitegromab SAPPHIRE trial, Lancet Neurol 2025 (PubMed record returned in search; title not seen) |
| doi:10.1038/s41467-026-70422-2 | Nat Commun 2026, human MSTN function-disrupting variant carriers |

**Sources:** [PubMed 15215484](https://pubmed.ncbi.nlm.nih.gov/15215484/) · [MedlinePlus](https://medlineplus.gov/genetics/condition/myostatin-related-muscle-hypertrophy/) · [PubMed 9139826](https://pubmed.ncbi.nlm.nih.gov/9139826/) · [PubMed 9356471](https://pubmed.ncbi.nlm.nih.gov/9356471/) · [PubMed 9314496](https://pubmed.ncbi.nlm.nih.gov/9314496/) · [Grobet 1997](https://www.doi.org/10.1038/NG0997-71) · [PubMed 11459935](https://pubmed.ncbi.nlm.nih.gov/11459935/) · [PubMed 11877467](https://pubmed.ncbi.nlm.nih.gov/11877467/) · [PubMed 17530926](https://pubmed.ncbi.nlm.nih.gov/17530926/) · [PubMed 16751773](https://www.pubmed.gov/16751773/) · [PMC3091701 (Hill 2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3091701) · [OMIA 3039](https://omia.org/3039) · [PubMed 18335515 record](https://www.qxmd.com/r/18335515) · [PubMed 27462804](https://pubmed.ncbi.nlm.nih.gov/27462804/) · [NCT01099761](https://clinicaltrials.gov/study/NCT01099761) · [PubMed 25322757](https://pubmed.ncbi.nlm.nih.gov/25322757/) · [PubMed 40818473](https://pubmed.ncbi.nlm.nih.gov/40818473/) · [AJMC SAPPHIRE](https://ajmc.com/view/muscle-directed-therapy-apitegromab-meets-primary-end-point-in-phase-3-sapphire-trial-of-sma) · [UK Biobank 2026](https://www.ukbiobank.ac.uk/publications/humans-with-function-disrupting-variants-in-the-myostatin-gene-mstn-have-increased-skeletal-muscle-mass-and-strength-and-less-adiposity/) · [Sciety preprint](https://sciety.org/articles/activity/10.21203/rs.3.rs-9238373/v1) · [PMC9690375](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9690375/) · [PubMed 26848890](https://pubmed.ncbi.nlm.nih.gov/26848890/) · [PMC11113773](https://pmc.ncbi.nlm.nih.gov/articles/PMC11113773) · [PMC6239268](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6239268/) · [Sci Rep pig](https://link.springer.com/article/10.1038/srep16623) · [PMC5471021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5471021/) · [DSHS Köln WADA S4](https://www.dshs-koeln.de/en/universitaet/organisation/institute-einrichtungen/department-of-biochemistry/doping-substances/prohibited-classes-of-substances-and-methods/s4-hormones-and-metabolic-modulators) · [USADA 2019](https://www.usada.org/spirit-of-sport/2019-wada-prohibited-list-highlighted-updates/) · [Pharmacy Times BELIEVE](https://www.pharmacytimes.com/view/bimagrumab-semaglutide-combination-achieves-significant-weight-loss-while-preserving-muscle-mass) · [MedGen C2931112](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C2931112/index.html) · [KEGG H02452](https://www.kegg.jp/entry/H02452) · [MGI](https://www.informatics.jax.org/disease/OMIM:614160) · [HGNC](https://rest.genenames.org/fetch/symbol/MSTN) · [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 32 |
| On topic | 17 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 114 |
| Resolved | 108 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 28 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:15215484` (2 mentions)
- `EXT_ID:18335515` (2 mentions)
- `ORPHA:275534` (1 mention)
- `OMIA:001538` (1 mention)
- `OMIM:614160` (4 mentions)

108 of 114 terms resolved to a current term; the rest could not be looked up either way.