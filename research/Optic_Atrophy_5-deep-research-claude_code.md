---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:59:50.370098'
end_time: '2026-12-24T17:11:55.656049'
duration_seconds: 725.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Optic Atrophy 5
  mondo_id: MONDO:0012543
  category: Mendelian
  causal_genes: DNM1L
  omim_id: OMIM:610708
  synonyms: OPA5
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
  - claude-opus-4-8
  web_search_requests: 3
  num_turns: 26
  total_cost_usd: 2.12352698
  session_id: 361473ac-e3b0-4899-ae01-d2798b256b38
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 94
  retrieval_calls: 91
  assistant_text_blocks: 10
citation_count: 3
reference_validation:
  total_references: 21
  verified: 20
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.048
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 20
  on_topic: 14
  unresolved_references:
  - DOI:10.3390/biom15091230
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 27
  not_configured: 3
  not_configured_terms:
  - DOID:0111438
  - GARD:0010201
  - OMIM:610708
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Optic Atrophy 5
- **MONDO ID:** MONDO:0012543 (if available)
- **Causal gene(s):** DNM1L
- **OMIM:** OMIM:610708
- **Synonyms:** OPA5
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Optic Atrophy 5** covering all of the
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

I'll research Optic Atrophy 5 (OPA5, caused by DNM1L). Let me begin retrieving sources.

Let me get primary literature. I'll load WebFetch and pull key papers.

I'll use web-fetch agents to read the key primary sources in parallel.

PMC is blocking; let me try open-access mirrors and Europe PMC.

The Europe PMC EBI REST API worked. Let me query it directly via curl.

curl needs approval; I'll route Europe PMC API calls through the web-fetch agent (ebi.ac.uk worked earlier).

Good leads. Let me fetch full text of the key open-access papers and find the Gerber 2017 paper.

I have strong material. Let me get the foundational Gerber 2017 paper and look up ontology term IDs via EBI OLS.

Let me try to get the Gerber variant specifics and the original 2005 mapping paper.

I have enough well-sourced material to write the report. A few primary sources (notably the variant-level tables in the paywalled Gerber 2017 paper) could not be retrieved through the proxy, and I flag those gaps in the relevant sections rather than filling them from memory.

---

# Optic Atrophy 5 (OPA5) — Disease Characteristics Research Report

**Scope note / interpretation.** This report concerns `MONDO:0012543 (optic atrophy 5)`, OMIM 610708, caused by heterozygous variants in **DNM1L** (dynamin-1-like; `HGNC:2973 (DNM1L)`, NCBI Gene 10059, locus 12p11.21, gene MIM 603850), which encodes the mitochondrial/peroxisomal fission GTPase **DRP1 (DLP1)**. OPA5 is the *isolated, non-syndromic, autosomal-dominant optic atrophy* end of a wider **DNM1L allelic spectrum** whose severe end is **encephalopathy due to defective mitochondrial and peroxisomal fission-1 (EMPF1, OMIM 614388)**. Because the two conditions share one gene, most recent cohort literature pools them under "DNM1L-related disorders" and explicitly *excludes* the isolated-optic-atrophy (OPA5) patients from analysis (Manting et al. 2025, PMID 41244260; Xu et al. 2026, PMID 42687971). I therefore draw OPA5-specific clinical facts chiefly from Gerber et al. 2017 (PMID 28969390), Barbet et al. 2005 (PMID 15635063) and Nasca et al. 2025 (PMID 41008537), and use the DNM1L-spectrum cohorts for mechanism, genetics and population data while flagging where a statement describes the broader spectrum rather than OPA5 proper.

**Retrieval limitation.** The full text of the defining paper (Gerber et al. 2017, *Brain*) is paywalled and could not be fetched through the environment proxy; only its indexed abstract was retrievable. Consequently the exact HGVS c./p. nomenclature, per-family segregation counts and penetrance figures for the three original OPA5 families are **not available** in this report and are marked as such below.

---

## 1. Disease Information

**Overview.** OPA5 is defined by MedGen (quoting OMIM) as: *"OPA5 is an autosomal dominant form of nonsyndromic optic atrophy, manifest as slowly progressive visual loss with variable onset from the first to third decades. Additional ocular abnormalities may include central scotoma and color vision defects. The pathogenesis is related to defective mitochondrial fission (summary by Gerber et al., 2017)"* (MedGen C1853139, https://www.ncbi.nlm.nih.gov/medgen/C1853139). The Disease Ontology/Monarch summary attributes the vision loss to degeneration of retinal ganglion cells. It is a primary optic neuropathy clinically resembling OPA1-related dominant optic atrophy.

**Key identifiers** (all retrieved from MedGen C1853139 and from the EBI OLS MONDO record for MONDO:0012543):
- OMIM: **610708**
- MONDO: **MONDO:0012543 (optic atrophy 5)**
- Disease Ontology: **DOID:0111438**
- MedGen / UMLS: MedGen UID **377837**; UMLS **C1853139**
- MeSH: **C537126** (supplementary concept, via MONDO xref)
- GARD: **GARD:0010201** (via MONDO xref)
- Orphanet: **no dedicated ORPHA code** is cross-referenced in the MONDO record (not found)
- ICD-10/ICD-11: **no specific code** cross-referenced (not found); clinically coded under hereditary optic atrophy (ICD-10 H47.2 family, not specific to OPA5 — not independently verified here)
- Causal gene: DNM1L, `HGNC:2973 (DNM1L)`, gene MIM 603850, 12p11.21

**Synonyms / alternative names.** OPA5; optic atrophy 5; "atrophy, optic, type 5 (OPA-5)" (LOVD disease #05499). In the broader literature, DNM1L-related isolated optic atrophy is sometimes written "autosomal dominant optic atrophy" or grouped with "ADOA+"/"optic neuropathy plus" when accompanied by other neurological signs (Nasca et al. 2025, PMID 41008537).

**Nature of the information.** Evidence is derived from **aggregated, disease-level resources** (OMIM, MedGen, MONDO) and from **individual-patient primary literature** — a small number of multigenerational families and case reports rather than large registries. The anchor dataset is three large families (Gerber et al. 2017, PMID 28969390).

---

## 2. Etiology

**Primary cause (genetic).** OPA5 is a monogenic, autosomal-dominant disorder caused by **heterozygous variants in DNM1L/DRP1**. Gerber et al. (2017) *"identified dominant mutations in DNM1L on chromosome 12p11.21 in three large families"* with isolated optic atrophy, noting these families *"include the two families that originally defined the OPA5 locus"* (Gerber et al. 2017 abstract, PMID 28969390). DNM1L encodes DRP1, described in the review literature as *"a highly conserved GTPase that is the primary mediator of mitochondrial and peroxisomal fission"* (Manting et al. 2025, PMID 41244260).

**Genetic risk factors.**
- *Causal variants:* heterozygous (usually missense) DNM1L variants. The causal/recurrent variants best characterised across the DNM1L spectrum are reviewed in §4.
- *Susceptibility loci / modifier genes:* none established specifically for OPA5 (not found). The partial overlap with OPA1-related optic atrophy and the shared retinal-ganglion-cell vulnerability suggest the mitochondrial-dynamics network itself is the relevant biological context (Gerber et al. 2017, PMID 28969390).

**Environmental / lifestyle risk factors.** No environmental, occupational, infectious or lifestyle risk factor is established for OPA5 (not found). By analogy to other mitochondrial optic neuropathies, agents that stress mitochondrial function (e.g., tobacco, certain drugs) are theoretically relevant but are **not documented** for OPA5 specifically.

**Protective factors.** None identified (genetic or environmental) — not found.

**Gene–environment interactions.** In the DNM1L spectrum, several reports note that neurodevelopmental regression was *triggered by fever, infection, vaccination or status epilepticus* (Xu et al. 2026, PMID 42687971) — a gene–stressor interaction relevant to the severe (EMPF1) end rather than to isolated OPA5. No analogous trigger is documented for isolated optic atrophy (not found).

---

## 3. Phenotypes

OPA5 is an **isolated (non-syndromic) optic neuropathy**. The phenotype list below combines the MedGen "From HPO" clinical-feature list for OMIM:610708 with primary descriptions; HPO IDs/labels were verified via EBI OLS. **No per-phenotype frequency annotations were retrievable** for OMIM:610708 (the HPO annotation API was proxy-blocked), so frequencies are qualitative unless a cohort value is cited.

| Phenotype | Type | HPO term (verified via OLS) | Characteristics |
|---|---|---|---|
| Optic atrophy | Clinical sign (fundoscopic/structural) | `HP:0000648 (Optic atrophy)` | Core feature; bilateral; due to retinal ganglion cell loss |
| Slowly progressive decrease in visual acuity | Symptom | `HP:0007663 (Reduced visual acuity)` | Onset 1st–3rd decade; slowly progressive (MedGen C1853139) |
| Central scotoma | Clinical sign (visual field) | `HP:0000603 (Central scotoma)` | Variable; characteristic of optic neuropathy |
| Color vision defect / dyschromatopsia | Symptom/lab (color testing) | `HP:0000551 (Color vision defect)`; tritan type `HP:0000552 (Tritanomaly)` | Blue-yellow (tritan) defect noted in MedGen feature list |
| Visual field constriction | Clinical sign | `HP:0001133 (Constriction of peripheral visual field)` | Listed MedGen feature |
| Optic disc pallor | Clinical sign (fundoscopic) | `HP:0000543 (Optic disc pallor)` | Listed MedGen feature |
| Abnormal pattern visual evoked potentials | Laboratory/electrophysiology | `HP:0030455 (Abnormality of pattern visual evoked potentials)` | Listed MedGen feature |

**Characteristics (consolidated).**
- *Age of onset:* "variable onset from the first to third decades" (MedGen C1853139). In the Nasca twins case the symptomatic proband showed *"progressive decline in visual acuity in her late twenties"* (Nasca et al. 2025, PMID 41008537) — i.e., adult onset is possible.
- *Severity:* variable, generally mild-to-moderate relative to the severe EMPF1 end; isolated optic atrophy without neurological involvement is the defining feature (Gerber et al. 2017; Manting et al. 2025, PMID 41244260: *"16 patients presented with isolated dominant optic atrophy without neurological manifestations"*).
- *Progression:* slowly progressive.
- *Frequency among affected:* optic atrophy is obligate in OPA5 by definition; across the pooled DNM1L spectrum optic atrophy is uncommon (≈7.6–7.7%: 7/91 in Xu et al. 2026, PMID 42687971; ~5 cases in Manting et al. 2025, PMID 41244260), underscoring that isolated optic atrophy is a distinct, milder presentation.

**"Optic neuropathy plus" variant.** A minority of DNM1L optic-atrophy patients have additional neurological signs. In the twins reported by Nasca et al. (2025), the proband had *"a severe bilateral, asymmetric optic neuropathy"* plus later *"spastic paraparesis"* (`HP:0002313 (Spastic paraparesis)`) and psychiatric features, while her twin had paraparesis without visual impairment (PMID 41008537) — illustrating variable expressivity even within one family.

**Quality-of-life impact.** No OPA5-specific QoL instrument data (EQ-5D/SF-36) were found. Impact is that of a bilateral progressive optic neuropathy: reduced acuity, central field loss and dyschromatopsia impairing reading, driving and fine visual tasks; management centres on low-vision aids (Hereditary Ocular Diseases, University of Arizona, https://disorders.eyes.arizona.edu/print/971).

---

## 4. Genetic / Molecular Information

**Causal gene.** DNM1L (`HGNC:2973 (DNM1L)`; NCBI Gene 10059; 12p11.21; gene MIM 603850), encoding DRP1/DLP1 (UniProt O00429, not independently re-verified here).

**Gene/protein domain architecture** (from Manting et al. 2025, PMID 41244260, verbatim): *"The GTPase domain binds outer membrane receptors, the middle domain facilitates DRP1 oligomerization, and the GED enhances GTPase activity while stabilizing the DRP1 homodimer complex."* Approximate domain boundaries given in that review's figure: GTPase 1–302, middle (stalk) 344–480, GED ~637–736.

**Pathogenic variants.**
- *OPA5 (isolated optic atrophy):* heterozygous, predominantly missense DNM1L variants segregating dominantly in three large families (Gerber et al. 2017, PMID 28969390). **The exact c./p. nomenclature for these OPA5 families could not be retrieved** (paywalled full text) and is not stated here to avoid an uncited claim.
- *Optic-neuropathy-plus case:* **c.121G>A, p.(Val41Met)** in the GTPase domain, transcript NM_012062.5, a *de novo* heterozygous VUS reclassified to likely pathogenic (Nasca et al. 2025, PMID 41008537, verbatim: *"The heterozygous variant c.121G > A p.Val41Met was confirmed by Sanger and found to be present in the twin sister"*; *"a de novo variant in DNM1L in the GTPase domain"*).
- *Broader DNM1L spectrum (for context):* 38 distinct pathogenic/likely-pathogenic variants across 82 cases, *"predominantly missense"* (Manting et al. 2025, PMID 41244260). Recurrent hotspots: **p.Arg403Cys** (middle/stalk domain; 21–33 patients; associated with status epilepticus/EMPF1) and **Gly362** (p.Gly362Ser, p.Gly362Asp) (Manting et al. 2025, PMID 41244260; Xu et al. 2026, PMID 42687971). A de novo GTPase-domain **p.(Thr59Asn)** with markedly reduced DNM1L expression is reported in Lhuissier et al. 2022 (PMID 36212643). Functionally characterised EMPF1 variants include stalk-domain **p.Gly401Ser**, **p.Gly363Asp**, GTPase-domain **p.Leu230dup**, and GED/BSE **p.Arg710Gly** (Nolden, Egner et al. 2022, PMID 35914810).
- *Variant classification (ACMG/AMP):* example — the p.Val41Met variant was initially *"Variant of Uncertain Significance–VUS (criteria PM2, PP3, PM1, PP2)"* then reclassified likely pathogenic after functional work (Nasca et al. 2025, PMID 41008537).
- *Variant type/class:* overwhelmingly **missense**; frameshift/truncating variants also occur across the spectrum (e.g., AR biallelic truncating variants causing neonatal death; Manting et al. 2025, PMID 41244260).
- *Allele frequency:* OPA5 variants are private/rare; the p.Val41Met variant met ACMG PM2 (absent/rare in population databases) (Nasca et al. 2025, PMID 41008537). gnomAD-level numbers for the specific OPA5 family variants were not retrieved (not found).
- *Somatic vs germline:* **germline** (constitutional). De novo events arising from **paternal germline mosaicism** are inferred in at least one family: *"The nucleotide change c.121G > A was likely a de novo event due to paternal germline mosaicism"* (Nasca et al. 2025, PMID 41008537) — mosaicism inferred, not directly demonstrated.
- *Functional consequence:* for isolated optic atrophy, a **dominant-negative** effect "restricted to mitochondrial fission impairment" is proposed (see §6); across the spectrum, both dominant-negative and loss-of-function mechanisms occur (Nolden/Egner et al. 2022, PMID 35914810; Nasca et al. 2025, PMID 41008537).

**Modifier genes.** None established (not found).

**Epigenetic information.** No DNA-methylation/histone data specific to OPA5 were found (not applicable / not reported).

**Chromosomal abnormalities.** None; OPA5 is a point-mutation disorder. Historically the locus was **mis-mapped**: Barbet et al. (2005) placed a third dominant optic atrophy locus on chromosome **22q** ("A third locus for dominant optic atrophy on chromosome 22q," J Med Genet 42:e1, PMID 15635063). Gerber et al. (2017) then located the causal gene DNM1L on **12p11.21**, stating the original locus (reported in the abstract as 19q12.1–13.1) was *"denied by the present study"* (PMID 28969390). The "19q" in the Gerber abstract and the "22q" in the Barbet title are inconsistent in the indexed records; the historical linkage region should be treated as the superseded, now-invalid OPA5 locus, with the true gene at 12p11.21.

---

## 5. Environmental Information

No environmental toxin, radiation, pollution, occupational, lifestyle or infectious agent is established as a cause or trigger of OPA5 (not found). OPA5 is a purely Mendelian, constitutional-genetic disorder. In the severe DNM1L/EMPF1 spectrum, febrile illness, infection and vaccination can precipitate encephalopathic regression (Xu et al. 2026, PMID 42687971), but this is not documented for isolated optic atrophy. Infectious agents: not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (OPA5)

1. A **heterozygous DNM1L missense variant** is inherited (autosomal dominant) → produces a mutant DRP1 subunit expressed alongside wild-type DRP1. *(Demonstrated: segregation in 3 families, Gerber et al. 2017, PMID 28969390.)*
2. Mutant DRP1 retains "physiological abundance and homo-polymerization" but assembles abnormally → it forms **aggregates on the mitochondrial outer membrane** rather than productive fission complexes. *(Demonstrated in patient fibroblasts: Gerber et al. 2017 abstract describes "physiological abundance and homo-polymerization of DNM1L" forming aggregates "on a highly tubulated mitochondrial network.")*
3. Because DRP1 functions as an oligomer, the mutant subunit exerts a **dominant-negative** effect, impairing GTPase-dependent membrane constriction → **reduced mitochondrial fission** (`GO:0000266 (mitochondrial fission)`). *(Inferred mechanism; Nasca et al. 2025 state the OPA5 variants "have been supposed to act with a dominant-negative effect restricted to mitochondrial fission impairment," PMID 41008537.)*
4. With fission reduced while fusion continues, the fission/fusion balance shifts toward fusion → an **elongated/hypertubulated mitochondrial network** (`GO:0008053 (mitochondrial fusion)` relatively unopposed; `GO:0007005 (mitochondrion organization)`). *(Demonstrated: "highly tubulated mitochondrial network," Gerber et al. 2017.)* — This is the mechanistic mirror-image of OPA1 disease, where excess fission/reduced fusion produces fragmented mitochondria; the title's thesis is that **opposite** perturbations of the same balance converge on the same clinical outcome.
5. Impaired mitochondrial dynamics compromises mitochondrial distribution/quality control in the metabolically demanding, long-axon **retinal ganglion cells (RGCs)** (`CL:0000740 (retinal ganglion cell)`), which strongly express DRP1 in the retina. *(Demonstrated: mouse retina shows strong DNM1L expression in the ganglion cell layer and axons; Dnm1l+/− mice show "increased mitochondrial length in retinal ganglion cell soma and axon, but no degeneration," Gerber et al. 2017.)*
6. Chronic RGC dysfunction → **RGC degeneration and optic nerve axon loss** → **optic atrophy** → progressive visual acuity loss, central scotoma, dyschromatopsia. *(RGC loss inferred for human disease; not reproduced in the heterozygous mouse, indicating additional/human-specific factors.)*

**Branch (severe DNM1L spectrum / EMPF1).** When a variant causes a stronger loss-of-function or more disruptive dominant-negative effect (often **middle/stalk-domain** variants), fission failure extends to **peroxisomes** and to neurons broadly, producing the encephalopathy phenotype rather than isolated optic atrophy. Nasca et al. (2025) found in patient fibroblasts *"the DNM1L variant disrupts DRP1 processing, leading to defective fission of both mitochondria and peroxisomes"* with "larger and more elongated peroxisomes" (PMID 41008537); peroxisomes were "more fused and fewer" in the four EMPF1 patients of Nolden/Egner et al. (2022, PMID 35914810).

### Supporting detail by category

- **Molecular pathways.** DRP1-mediated membrane fission; GTP binding/hydrolysis (`GO:0003924 (GTPase activity)`; substrate `CHEBI:15996 (GTP)`). Distinct variants perturb this differently: *"distinct DNM1L variants either increased or diminished GTPase activity, altered protein stability and impaired oligomerisation"* and *"a p.Arg710Gly variant uncouples DRP1 assembly from assembly-stimulated GTP hydrolysis"* (Nolden/Egner et al. 2022, PMID 35914810, abstract). Stalk-domain variants (G363D, G401S) increased GTP turnover but were mainly dimeric (impaired higher-order assembly).
- **Cellular processes.** Mitochondrial fission/fusion dynamics; mitochondrial network morphology; peroxisomal fission (`GO:0016559 (peroxisome fission)`). Downstream RGC apoptosis is the presumed effector of optic atrophy (inferred).
- **Protein dysfunction.** Altered DRP1 oligomerization/self-assembly and GTPase cycle; dominant-negative poisoning of mixed wild-type/mutant oligomers (Nolden/Egner 2022, PMID 35914810). In one GTPase variant, abnormal DRP1 processing generated lower-MW DRP1-immunoreactive bands despite normal total DRP1 (Nasca et al. 2025, PMID 41008537).
- **Metabolic changes.** Gerber et al. reported mitochondrial *respiratory machinery was not altered* in OPA5 fibroblasts (PMID 28969390), distinguishing OPA5 from classic OXPHOS defects; hyperlactataemia occurs in the severe spectrum (~49%, Manting et al. 2025, PMID 41244260) but not characteristically in isolated OPA5.
- **Immune involvement.** None intrinsic (not applicable).
- **Tissue damage mechanism.** RGC/axonal degeneration from chronic mitochondrial-dynamics dysfunction (inferred; the heterozygous mouse shows the morphological change without degeneration at 3 months, Gerber et al. 2017).
- **Omics.** Nasca et al. (2025) RNA-seq of patient fibroblasts found no aberrant splicing and *"retained approximately 98% of DNM1L transcript levels,"* consistent with a dominant (not haploinsufficient) mechanism (PMID 41008537). No OPA5-specific proteomic/metabolomic/single-cell datasets were found.

**Upstream vs downstream.** Upstream = DNM1L mutation → DRP1 assembly/GTPase defect → fission impairment → network hyperfusion. Downstream = RGC dysfunction/degeneration → optic atrophy → visual symptoms.

**Suggested ontology terms:** processes `GO:0000266 (mitochondrial fission)`, `GO:0016559 (peroxisome fission)`, `GO:0008053 (mitochondrial fusion)`, `GO:0003924 (GTPase activity)`, `GO:0007005 (mitochondrion organization)`; cell type `CL:0000740 (retinal ganglion cell)`; chemical `CHEBI:15996 (GTP)`.

---

## 7. Anatomical Structures Affected

- **Organ level.** Primary: the **eye / visual system**, specifically the **optic nerve** and **retina**. Body system: **nervous system** (afferent visual pathway). Secondary organ involvement is absent in isolated OPA5; in "optic-neuropathy-plus"/EMPF1, the CNS (brain, corticospinal tracts → spastic paraparesis) is involved (Nasca et al. 2025, PMID 41008537).
- **Tissue/cell level.** Nervous tissue; the targeted cell population is the **retinal ganglion cell** (`CL:0000740 (retinal ganglion cell)`), with loss in the RGC layer and optic nerve axons (Gerber et al. 2017, PMID 28969390).
- **Subcellular level.** **Mitochondria** (outer membrane fission machinery) and, in the severe spectrum, **peroxisomes**. Suggested GO cellular-component concepts: mitochondrion / mitochondrial outer membrane; peroxisome (specific GO:CC IDs not separately verified here).
- **Localization.** `UBERON:0000966 (retina)`; retinal ganglion cell layer `UBERON:0001792 (ganglionic layer of retina)`; optic nerve = `UBERON:0000941 (cranial nerve II)` (OLS returns "optic nerve" only as a synonym of cranial nerve II — flagged as an imperfect label match).
- **Lateralization.** **Bilateral**, though it may be **asymmetric** — Nasca et al. describe *"a severe bilateral, asymmetric optic neuropathy"* (PMID 41008537).

---

## 8. Temporal Development

- **Onset.** Childhood-to-adult; *"variable onset from the first to third decades"* (MedGen C1853139), with adult (late-20s) onset documented (Nasca et al. 2025, PMID 41008537). Onset pattern: **insidious/chronic**.
- **Progression.** **Slowly progressive**; no discrete clinical staging system exists for OPA5. Course is chronic/lifelong; not episodic or relapsing-remitting.
- **Duration.** Chronic, lifelong.
- **Remission.** No spontaneous or treatment-induced remission is documented (not found).
- **Critical periods.** None defined for isolated OPA5. (In the severe DNM1L spectrum, infancy/early childhood is the vulnerable window for encephalopathic regression, often triggered by fever/infection — Xu et al. 2026, PMID 42687971.)

---

## 9. Inheritance and Population

- **Epidemiology.** No OPA5-specific prevalence or incidence figures were found (rare; "GARD/NORD rare" subsets flag it as a rare disease in the MONDO record). Dominant optic atrophy overall (predominantly OPA1) is the commonest hereditary optic neuropathy, but OPA5's share is very small and not separately quantified (not found).
- **Inheritance pattern.** **Autosomal dominant** (`HP:0000006 (Autosomal dominant inheritance)`) — MedGen C1853139; LOVD #05499. (The wider DNM1L spectrum also includes rare **autosomal recessive** biallelic GTPase-domain disease — Manting et al. 2025, PMID 41244260; Xu et al. 2026, PMID 42687971.)
- **Penetrance.** Barbet et al. (2005) performed linkage assuming **100% penetrance** (per the indexed abstract; PMID 15635063). The exact penetrance estimate for the confirmed DNM1L families is not retrievable from the available abstracts (not found); variable expressivity is evident (symptomatic vs asymptomatic-for-vision co-twin, Nasca et al. 2025, PMID 41008537).
- **Expressivity.** **Variable** — within one family, optic neuropathy, spastic paraparesis and psychiatric features segregate differently (Nasca et al. 2025, PMID 41008537).
- **Genetic anticipation.** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism.** Documented/inferred: **paternal germline mosaicism** underlying an apparently de novo variant (Nasca et al. 2025, PMID 41008537).
- **Founder effects / consanguinity.** No founder effect reported for OPA5 (not found). Consanguinity is relevant only to the rare AR DNM1L form (asymptomatic heterozygous parents of biallelic cases; Manting et al. 2025, PMID 41244260).
- **Carrier frequency.** Not applicable to a dominant disorder; not reported.
- **Population demographics.** No ethnic predisposition established for OPA5 specifically. Across the broader DNM1L spectrum, the hotspot **p.Arg403Cys** shows regional skew (e.g., 54.5% of carriers Chinese in one cohort; *"73.5% (25/34) of GD variants were identified in Europeans"*) — Xu et al. 2026 (PMID 42687971) — but this concerns EMPF1, not OPA5.
- **Sex ratio.** No sex bias reported for OPA5 (not found).
- **Age distribution.** Affected individuals present across the first to third decades (MedGen C1853139).

---

## 10. Diagnostics

- **Ophthalmic clinical tests.** Best-corrected visual acuity; **fundoscopy** (optic disc pallor, `HP:0000543`); **automated/kinetic perimetry** (central scotoma `HP:0000603`, peripheral constriction `HP:0001133`); **color vision testing** (tritan/dyschromatopsia, `HP:0000551`/`HP:0000552`); **OCT** of the retinal nerve fibre layer/ganglion cell complex (standard for optic neuropathy; OPA5-specific OCT data not separately retrieved).
- **Electrophysiology.** **Pattern visual evoked potentials** are abnormal (`HP:0030455 (Abnormality of pattern visual evoked potentials)`, MedGen feature list).
- **Laboratory/biomarkers.** No specific blood/CSF biomarker for OPA5. Lactate may be elevated in the severe spectrum but is not an OPA5 marker (not found). Mitochondrial respiratory chain studies in OPA5 fibroblasts are typically normal (Gerber et al. 2017, PMID 28969390).
- **Biopsy / functional cell studies.** Skin-fibroblast studies showing an **elongated/hypertubulated mitochondrial network** (and abnormal DRP1 assembly) support the diagnosis mechanistically (Gerber et al. 2017, PMID 28969390; Nasca et al. 2025, PMID 41008537) — research/confirmatory rather than routine.
- **Genetic testing (definitive).**
  - Approach: molecular confirmation of a heterozygous DNM1L variant. **Whole-exome sequencing** identified DNM1L as the OPA5 gene (Gerber et al. 2017, PMID 28969390) and remains the typical route when single-gene optic-atrophy panels are negative.
  - **Gene panels:** DNM1L is included on hereditary optic neuropathy / "optic neuropathy" panels (Genomics England PanelApp rates DNM1L **green/high-evidence** for optic neuropathy, https://panelapp.genomicsengland.co.uk/panels/186/gene/DNM1L/).
  - **Single-gene / Sanger** testing is used for familial-variant confirmation and segregation (Nasca et al. 2025, PMID 41008537).
  - WGS, CMA, karyotyping, FISH, mtDNA testing, repeat-expansion testing: **not indicated/not applicable** (point-mutation nuclear-gene disorder) — though mtDNA (LHON) and OPA1 testing are used to *exclude* mimics (Nasca et al. 2025 excluded LHON mtDNA mutations and OPA1 variants, PMID 41008537).
- **Differential diagnosis.** OPA1-related dominant optic atrophy (clinically very similar; Gerber et al. frame OPA5 as OPA1-like), **Leber hereditary optic neuropathy (LHON)**, other mitochondrial/toxic/nutritional optic neuropathies. Distinguishing features: autosomal-dominant pedigree, normal respiratory chain, and the characteristic **hypertubulated** (vs OPA1/LHON-associated fragmented) mitochondrial network plus a DNM1L variant.
- **Screening.** No population or newborn screening for OPA5. **Cascade genetic testing** of at-risk relatives after a familial variant is identified is appropriate (standard practice for AD disorders; no OPA5-specific program found).

---

## 11. Outcome / Prognosis

- **Survival/mortality.** Isolated OPA5 is **not life-limiting**; it affects vision, not survival (Gerber et al. 2017 describe isolated optic atrophy without systemic disease, PMID 28969390). (By contrast, the severe DNM1L/EMPF1 spectrum carries high mortality — roughly one-third of patients died at last follow-up, with a 4.2-fold higher mortality for middle/stalk-domain variants; Manting et al. 2025, PMID 41244260; pooled mortality 27.5% (25/91) in Xu et al. 2026, PMID 42687971. These figures do **not** apply to isolated OPA5.)
- **Morbidity/function.** Chronic bilateral visual impairment (reduced acuity, central scotoma, dyschromatopsia) causing low-vision disability; variable severity. Where "optic-neuropathy-plus" features occur, added motor disability (spastic paraparesis) and neuropsychiatric morbidity are described (Nasca et al. 2025, PMID 41008537).
- **Quality-of-life measures.** No OPA5-specific EQ-5D/SF-36/PROMIS data found.
- **Complications.** Progressive central vision loss; no systemic complications in isolated disease.
- **Recovery potential.** None established; vision loss is not known to reverse (no disease-modifying therapy exists).
- **Prognostic factors.** For the broader DNM1L spectrum, **variant domain** is prognostic (**middle/stalk-domain** variants = more severe, earlier death; GTPase-domain variants "comparatively stable… milder"; Manting et al. 2025, PMID 41244260; Xu et al. 2026, PMID 42687971). Functionally, **stalk-domain variants correlate with greater severity and earlier age of death** (Nolden/Egner et al. 2022, PMID 35914810, abstract: *"Single-nucleotide DRP1 stalk domain variants were found to correlate with more severe clinical phenotypes"*). These correlations frame why isolated optic atrophy (milder end) tends to arise from variants with limited, fission-restricted dominant-negative effects.
- **Prognostic biomarkers.** None validated for OPA5 (not found).

---

## 12. Treatment

- **Disease-specific/curative therapy.** **None exists.** For the optic atrophy itself, "no treatment… exists, though low vision aids can help patients use remaining sight" (Hereditary Ocular Diseases, University of Arizona, https://disorders.eyes.arizona.edu/print/971). Across the DNM1L spectrum: *"Currently, there are no targeted therapies for DNM1L-related mitochondrial disorders, and management remains supportive"* (Xu et al. 2026, PMID 42687971).
- **Pharmacotherapy / supportive agents (spectrum, limited/anecdotal evidence).** Mitochondrial "support" cocktails have been used empirically; one AD-GED patient improved on **L-carnitine** (`NCIT:C26657 (Levocarnitine)`; `CHEBI:17126 (carnitine)`) and **coenzyme Q10** (`NCIT:C916 (Coenzyme Q10)`; class `CHEBI:16389 (ubiquinones)`) (Xu et al. 2026, PMID 42687971, single case). By analogy to OPA1/mitochondrial optic neuropathy, **idebenone** (`NCIT:C74158 (Idebenone)`; `CHEBI:31687 (idebenone)`) is a candidate class, but **no OPA5-specific efficacy data were found**.
- **Experimental / mechanism-directed.** Pharmacological DRP1 inhibition with **Mdivi-1** has been explored to *"correct mitochondrial abnormalities in ADOA+ syndrome"* (PMID 38916953) — preclinical, relevant to DRP1 gain-of-fission contexts (note: OPA5 involves reduced fission, so target direction matters). A 2026 study addresses *"Reversibility and therapeutic feasibility of DNM1L-associated neurodevelopmental disorders"* (So KH et al., PMC13049093) — preclinical/proof-of-concept.
- **Advanced therapeutics (gene/cell/RNA).** No approved gene therapy (`NCIT:C15238 (Gene Therapy)`), cell therapy, or RNA therapy for OPA5 (not found); none in registered trials identified for OPA5 specifically.
- **Immunotherapy (spectrum only).** IVIG, corticosteroids and tocilizumab were tried for encephalopathic/status-epilepticus presentations with *"limited efficacy"* (Xu et al. 2026, PMID 42687971) — not relevant to isolated optic atrophy.
- **Surgical/rehabilitative.** No surgery for the optic neuropathy; **low-vision rehabilitation** and visual aids are the mainstay.
- **Treatment outcomes.** No response-rate data for any intervention in OPA5 (none efficacious/none found).
- **Pharmacogenomics / personalized medicine.** Domain-based genotype may guide prognosis and trial eligibility (stalk vs GTPase; §11), but no genotype-directed therapy is established (not found).
- **Suggested NCIT terms:** `NCIT:C74158 (Idebenone)`, `NCIT:C916 (Coenzyme Q10)`, `NCIT:C26657 (Levocarnitine)`, `NCIT:C15238 (Gene Therapy)`.

---

## 13. Prevention

- **Primary prevention.** None possible for a constitutional genetic disorder (no vaccine/behavioral intervention; not applicable).
- **Secondary prevention / early detection.** No population or newborn screening. **Cascade genetic testing** and ophthalmologic surveillance of at-risk relatives in known OPA5 families allow earlier diagnosis and low-vision support (standard AD-disorder practice; no OPA5-specific program found).
- **Genetic/reproductive options.** Once a familial DNM1L variant is identified, **genetic counseling** (50% transmission risk for an AD variant), **prenatal diagnosis** and **preimplantation genetic testing** are theoretically available (standard for AD monogenic disease; not OPA5-specific in the retrieved literature). Counseling should address variable expressivity and the small possibility of a more severe (EMPF1-type) outcome depending on the variant, and the possibility of apparently de novo variants arising from parental germline mosaicism (Nasca et al. 2025, PMID 41008537).
- **Tertiary prevention.** Low-vision rehabilitation to preserve function; avoidance of additional mitochondrial stressors (e.g., tobacco) is prudent by analogy to other mitochondrial optic neuropathies (not OPA5-evidenced).
- **Immunization / public-health / environmental interventions.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy.** Human disease, `NCBITaxon:9606 (Homo sapiens)` (label not separately re-verified via OLS). DRP1/DNM1L is deeply conserved (yeast Dnm1, worm DRP-1, etc.), per the review description of DRP1 as "a highly conserved GTPase" (Manting et al. 2025, PMID 41244260).
- **Orthologous genes.** Mouse **Dnm1l** is the direct ortholog used to model the disease (Gerber et al. 2017, PMID 28969390). (Specific NCBI Gene IDs for orthologs were not separately retrieved.)
- **Natural disease in other species.** No naturally occurring DNM1L optic atrophy in companion animals/wildlife was found (OMIA not retrievable here; not found).
- **Comparative biology / evolutionary conservation.** The fission/fusion balance is conserved across eukaryotes; the OPA5 concept — that opposite perturbations of fusion vs fission both injure RGCs — rests on comparison with OPA1 biology (Gerber et al. 2017, PMID 28969390).
- **Transmission / zoonotic potential.** Not applicable (genetic disease).

---

## 15. Model Organisms

- **Mouse (primary model).** **Dnm1l heterozygous knockout (Dnm1l+/−)** mice are the key OPA5 model. Gerber et al. (2017) report **strong DNM1L expression in the retinal ganglion cell layer and axons**, and that Dnm1l+/− mice show *"increased mitochondrial length in retinal ganglion cell soma and axon, but no degeneration"* (abstract, PMID 28969390). An independent search summary similarly notes *"heterozygous knockdown of the Dnm1l gene in mice lengthened the mitochondrial network in retinal ganglion cells without optic nerve axonal degeneration."*
  - *Phenotype recapitulation:* the model reproduces the **cell-type-relevant mitochondrial morphological change** (elongated network in RGCs) but **not** the degenerative/visual phenotype — a notable limitation, suggesting haploinsufficiency alone is insufficient and supporting a dominant-negative mechanism in human disease.
  - *Applications:* studying DRP1 expression in RGCs and the consequences of altered fission/fusion balance on mitochondrial morphology in the visual pathway.
- **Patient-derived cell models.** **Dermal fibroblasts** from affected individuals are the workhorse in vitro system, demonstrating the hypertubulated/elongated mitochondrial network, abnormal DRP1 assembly, peroxisomal changes and (by RNA-seq) retained DNM1L transcript levels consistent with a dominant mechanism (Gerber et al. 2017, PMID 28969390; Nasca et al. 2025, PMID 41008537).
- **In vitro biochemistry.** Recombinant DRP1 variant proteins assayed for GTPase activity, thermostability (melting temperature) and oligomerization by SEC-MALS (Nolden/Egner et al. 2022, PMID 35914810) — used to assign loss-of-function vs dominant-negative/assembly-uncoupling mechanisms.
- **Invertebrate/other genetic models (zebrafish, Drosophila, C. elegans, yeast).** DRP1/Dnm1 orthologs are extensively studied for fission biology generally, but **no OPA5-specific optic-atrophy model** in these organisms was retrieved (not found).
- **Model databases/resources.** MGI (mouse Dnm1l), Alliance of Genome Resources — not directly queried here; IDs not verified.

---

## Evidence Source Summary & Key Citations

**Evidence types:** human clinical/genetic (Gerber 2017; Barbet 2005; Nasca 2025; cohort reviews Manting 2025, Xu 2026); in vitro/biochemical (Nolden/Egner 2022); model organism (Dnm1l+/− mouse, Gerber 2017); aggregated knowledge bases (MedGen, MONDO/OLS, PanelApp).

- Gerber S, Charif M, Chevrollier A, et al. **Mutations in DNM1L, as in OPA1, result in dominant optic atrophy despite opposite effects on mitochondrial fusion and fission.** *Brain* 2017;140(10):2586–2596. PMID **28969390**; DOI 10.1093/brain/awx219. *(Defining OPA5 paper; full text not retrievable — abstract only.)*
- Barbet F, Hakiki S, Orssaud C, et al. **A third locus for dominant optic atrophy on chromosome 22q.** *J Med Genet* 2005;42(1):e1. PMID **15635063**; PMCID PMC1735912; DOI 10.1136/jmg.2004.025502. *(Original — now superseded — OPA5 locus.)*
- Nolden KA, Egner JM, Collier JJ, et al. **Novel DNM1L variants impair mitochondrial dynamics through divergent mechanisms.** *Life Sci Alliance* 2022;5(12):e202101284. PMID **35914810**; PMCID PMC9354038; DOI 10.26508/lsa.202101284.
- Nasca A, Catania A, Legati A, et al. **A De Novo DNM1L Mutation in Twins with Variable Symptoms, Including Paraparesis and Optic Neuropathy.** *Biomolecules* 2025;15(9):1230. PMID **41008537**; PMCID PMC12467091; DOI 10.3390/biom15091230.
- Manting X, Hua L, Sheng H, et al. **Clinical and genetic characterization of DNM1L-related disorders: insights into genotype–phenotype correlations.** *Front Pediatr* 2025;13:1672700. PMID **41244260**; PMCID PMC12611810; DOI 10.3389/fped.2025.1672700.
- Xu H, Xu C, Zou Y, et al. **Clinical phenotype spectrum and prognostic analysis of DNM1L-related disorders: a single-center cohort study of 18 patients.** *Front Neurol* 2026;17:1791244. PMID **42687971**; PMCID PMC13533661; DOI 10.3389/fneur.2026.1791244.
- Lhuissier et al. *Front Neurol* 2022, de novo DNM1L p.(Thr59Asn). PMID **36212643**; PMCID PMC9538651.
- Targeting DRP1 with Mdivi-1 (ADOA+). PMID **38916953**.
- MedGen C1853139 (https://www.ncbi.nlm.nih.gov/medgen/C1853139); MONDO:0012543 via EBI OLS; Genomics England PanelApp DNM1L (https://panelapp.genomicsengland.co.uk/panels/186/gene/DNM1L/); Hereditary Ocular Diseases, University of Arizona (https://disorders.eyes.arizona.edu/print/971).

**Principal gaps (not retrievable this session):** exact HGVS variant nomenclature/penetrance/segregation for the three original OPA5 families (Gerber 2017 full text paywalled); OPA5-specific prevalence/incidence, QoL metrics, OCT quantification, and any Orphanet/ICD-specific code (none cross-referenced in MONDO). HPO per-phenotype frequency annotations for OMIM:610708 could not be fetched (HPO API proxy-blocked); HPO term IDs above were verified individually via EBI OLS.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 14 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3390/biom15091230` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 27 |
| Terms named correctly | 27 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0111438` (1 mention)
- `GARD:0010201` (1 mention)
- `OMIM:610708` (3 mentions)

29 of 33 terms resolved to a current term; the rest could not be looked up either way.