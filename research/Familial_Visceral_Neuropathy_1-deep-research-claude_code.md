---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T08:25:28.943857'
end_time: '2026-12-08T08:31:52.639438'
duration_seconds: 383.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Visceral Neuropathy 1
  mondo_id: MONDO:8000011
  category: Mendelian
  causal_genes: ERBB3
  omim_id: OMIM:243180
  synonyms: VSCN1; ERBB3-related enteric neuropathy; ERBB3-related neurocristopathy
    with gastrointestinal dysmotility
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
  web_search_requests: 21
  num_turns: 32
  total_cost_usd: 1.3391798100000005
  session_id: f97187f2-afbd-4fa0-837e-9166c2b64145
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 49
  retrieval_calls: 47
  assistant_text_blocks: 3
citation_count: 22
reference_validation:
  total_references: 15
  verified: 12
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.2
  relevance_assessed: 12
  on_topic: 8
  unresolved_references:
  - DOI:10.1172/JCI145837
  - DOI:10.1038/39593
  - "DOI:10.1186/s13023\u2011019\u20111241\u2011z"
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 15
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 10
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:99811
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Visceral Neuropathy 1
- **MONDO ID:** MONDO:8000011 (if available)
- **Causal gene(s):** ERBB3
- **OMIM:** OMIM:243180
- **Synonyms:** VSCN1; ERBB3-related enteric neuropathy; ERBB3-related neurocristopathy with gastrointestinal dysmotility
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Visceral Neuropathy 1** covering all of the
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

I'm still gathering sources. PMC and OMIM blocked the fetches, so I'm trying the journal site and some other sources.

Most source pages are blocked, so I'm using web search to fill in the case-level details and ontology IDs.

# Familial Visceral Neuropathy 1 (VSCN1; OMIM 243180; MONDO:8000011): research report on the ERBB3-related disease

## How this report was made and where it falls short

- **Which disease this covers.** This report is about the disease identified by MONDO:8000011 / OMIM 243180. Its causal gene is **ERBB3** (erb‑b2 receptor tyrosine kinase 3), HGNC:3431 (ERBB3), on chromosome 12q13.2. It is a different condition from VSCN2 (ERBB2, OMIM 619465) and VSCN3 (autosomal dominant, OMIM 609629) ([MedGen 340946](https://ncbi.nlm.nih.gov/medgen/340946)).
- **Related condition from the same gene.** "Lethal congenital contracture syndrome 2" (LCCS2, OMIM 607598) is also caused by ERBB3. It is covered here only as a related condition, because it has a separate OMIM entry.
- **How sources were reached.** The site blocked most direct page and database requests: PMC, OMIM, MedGen, the JCI full text, PanelApp, ClinVar, and the PubMed E-utilities. The evidence therefore comes mainly from web-search excerpts and from Europe PMC abstract metadata.
  - Direct quotes are limited to short excerpts that appeared in those retrieved records.
  - The patient-level table of the key paper (Le et al. 2021) could not be read in full. Per-patient frequencies are therefore approximate.
- **Ontology identifiers.** Only identifiers confirmed in this session are given. Concepts whose identifiers could not be confirmed are left without a term.

---

## 1. Disease information

**Overview.** VSCN1 is an autosomal recessive developmental disorder caused by biallelic loss-of-function variants in **ERBB3**.
- MedGen describes it as "a broad spectrum of developmental anomalies associating neural crest and extraneural crest features, including intestinal dysmotility" ([MedGen 340946](https://ncbi.nlm.nih.gov/medgen/340946)).
- The bowel problem can be aganglionosis (Hirschsprung disease), hypoganglionosis and/or chronic intestinal pseudo-obstruction (CIPO).
- Some patients develop a progressive peripheral neuropathy, and arthrogryposis has been seen.
- The name of OMIM 243180 is older than the gene discovery. OMIM-derived features list "myenteric and other neurons contain round, eosinophilic intranuclear proteinaceous inclusions" ([PhenoDis 10049](https://iegext02.helmholtz-munich.de/phenodis/disease/show/10049)). This reflects historical familial visceral neuropathy reports, and an OMIM-derived MedGen entry cites a 1976 report (Tanner et al.) ([MedGen C0266834](https://ncbi.nlm.nih.gov/medgen/C0266834)). The entry was later linked to ERBB3 through Le et al. 2021.
  - **Open question:** whether the historical families with intranuclear inclusions actually carry ERBB3 variants is not shown in any retrieved source.

**Identifiers** ([MedGen](https://ncbi.nlm.nih.gov/medgen/340946); [GTR C1855733](https://ncbi.nlm.nih.gov/gtr/conditions/C1855733); [SAIL concept library MONDO:8000011](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:8000011/)):

| System | Identifier |
|---|---|
| MONDO | MONDO:8000011 (visceral neuropathy, familial, 1, autosomal recessive) |
| Parent MONDO term | MONDO:0023961 (familial visceral neuropathy), as listed by MedGen |
| OMIM | 243180 (phenotype); 190151 (ERBB3 gene) ([OMIM 190151](https://omim.org/entry/190151)) |
| Orphanet | ORPHA:99811 |
| UMLS CUI | C1855733 |
| ICD-10/ICD-11, MeSH | No disease-specific codes were found. In practice, codes for intestinal pseudo-obstruction or Hirschsprung disease would apply. |

**Synonyms:** VSCN1; neuronal intestinal dysplasia type A and familial visceral neuropathy (as listed by PhenoDis/Orphanet); ERBB3-related enteric neuropathy / neurocristopathy (from the request).

**Source type:** all of the information is at the disease level, drawn from aggregated resources and published case series. No EHR-derived data were found.

## 2. Etiology

- **Causal factor.** The cause is genetic: biallelic germline ERBB3 variants that reduce or abolish receptor signaling.
  - Le et al. (2021) used trio exome sequencing and identified "biallelic variants in ERBB3 and ERBB2 in 8 individuals" from 5 families ([PMID 33497358](https://pmc.ncbi.nlm.nih.gov/articles/PMC7954599); DOI 10.1172/JCI145837).
  - Search excerpts of the abstract state that the variants "resulted in loss of function with decreased expression or aberrant phosphorylation of the ERBB3/ERBB2 receptors".
- **Genetic risk factors**
  - The only established risk factor is biallelic ERBB3 pathogenic variants.
  - Consanguinity raises the risk of homozygosity. The c.3297delG family was consanguineous and Egyptian ([ClinVar VCV001188813 snippet](https://ncbi.nlm.nih.gov/clinvar/variation/1188813/)), and the LCCS2 kindreds were consanguineous Israeli‑Bedouin ([Narkis 2007, PMID 17701904](https://pmc.ncbi.nlm.nih.gov/articles/pmid/17701904)).
  - The NRG1/ERBB pathway also contributes to ordinary Hirschsprung disease. For example, NRG1 alleles are associated with Hirschsprung disease ([Espinosa‑Medina 2017, PMID 29078343](https://pmc.ncbi.nlm.nih.gov/articles/PMC5692562)). This raises the possibility of modifier effects, but none has been shown for VSCN1.
- **Environmental risk factors, protective factors and gene–environment interactions:** none reported. Nothing was found in CTD, the GWAS Catalog or PubMed.

## 3. Phenotypes

Frequencies come from the roughly 6 reported ERBB3 VSCN-spectrum individuals across about 4 families: the ERBB3 subset of Le 2021 plus Liu 2024, as summarised by the PanelApp Australia review "6 individuals from 4 unrelated families" ([PanelApp AU](https://panelapp-aus.org/panels/3087/gene/ERBB3/)). Exact per-feature counts could not be checked against the full patient table.

| Phenotype | HPO | Onset / course | Frequency (qualitative) | Source |
|---|---|---|---|---|
| Hirschsprung disease (aganglionosis), including skip-segment | HP:0002251 (Aganglionic megacolon) | Neonatal/infancy | Common | Le 2021; Liu 2024 ([PMID 38009810](https://www.zfin.org/ZDB-PUB-231128-3)) |
| Intestinal hypoganglionosis | — (term not confirmed) | Congenital | Common | Le 2021 |
| Chronic intestinal pseudo-obstruction | HP:0004389 (Intestinal pseudo-obstruction) | Infancy/childhood; chronic | Frequent | Le 2021 |
| Intestinal smooth muscle abnormalities (on histology) | — | Congenital | Reported | Le 2021 |
| Severe constipation that improved after age 5 (c.3297delG proband) | — | Childhood; improving | One patient | Le 2021, via search excerpt |
| Axonal peripheral neuropathy, progressive in some | HP:0003477 (Peripheral axonal neuropathy) | Childhood; progressive | Variable | MedGen; Le 2021 |
| Ptosis | HP:0000508 (Ptosis) | — | At least 1 | Le 2021 |
| Sensorineural ("perceptive") hearing loss | HP:0000407 (Sensorineural hearing impairment) | — | At least 1 | Le 2021 |
| Clubfoot | HP:0001762 (Talipes equinovarus) | Congenital | At least 2 (Le 2021 c.3297delG proband; Liu 2024, bilateral) | Le 2021; Liu 2024 |
| Arthrogryposis / congenital contractures | — (HP ID not confirmed) | Congenital | Variable. Severe in the allelic LCCS2 | Le 2021; Narkis 2007 |
| Congenital heart defect | — | Congenital | Liu 2024 (unspecified defect); Li 2019 (atrioventricular canal) | Liu 2024; Li 2019 |
| Hypoplasia or aplasia of the olfactory bulb and external auditory canal; microtia/anotia; facial dysmorphism | — | Congenital | Variable | GeneCards / OMIM gene-level summary ([GeneCards](https://www.genecards.org/card/ERBB3)) |

**Broader ERBB3 spectrum (related conditions, not VSCN1 itself)**
- **Li et al. 2019:** a Chinese girl with developmental delay, growth retardation, facial malformations, atrioventricular canal defect and immunodeficiency, without contractures ([Li 2019, Orphanet J Rare Dis 14:265; PMC6868814](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6868814/)).
- **LCCS2:** multiple contractures, micrognathia, a distended urinary bladder and usually neonatal death ([NORD](https://rarediseases.org/?p=263686); Narkis 2007).

**Quality of life:** no EQ‑5D, SF‑36 or disease-specific quality-of-life data were found. The impact can be inferred to come from intestinal failure (parenteral nutrition, repeated surgery) and from neuropathy-related motor disability, but this has not been measured.

## 4. Genetic and molecular information

**Gene:** ERBB3 / HER3, HGNC:3431 (ERBB3), NCBI Gene 2065, Ensembl ENSG00000065361, 12q13.2 ([NCBI Gene 2065](https://www.ncbi.nlm.nih.gov/gene/2065)).
- It belongs to the EGFR family and binds neuregulins.
- Its kinase domain is impaired, so it signals by heterodimerising with ERBB2, which has kinase activity.

**Reported variants:**

| Variant (NM_001982.3 unless stated) | Type | Zygosity | Phenotype | Functional effect | Source |
|---|---|---|---|---|---|
| c.3297delG, p.(His1100MetfsTer2) | Frameshift | Homozygous (consanguineous Egyptian family) | Severe constipation that eased after age 5, axonal neuropathy, ptosis, hearing loss, clubfeet | Lower ERBB3 mRNA in patient fibroblasts by RT‑qPCR | Le 2021; ClinVar VCV001188813 |
| c.2359A>C, p.(Thr787Pro) + c.2695G>A, p.(Val899Met) | Missense ×2, in the kinase domain region | Compound heterozygous | Gut dysmotility spectrum | Aberrant phosphorylation (abstract level) | Le 2021 (search excerpt) |
| c.1914‑7C>G + c.2942_2945del | Splice + frameshift | Compound heterozygous | Skip-segment HSCR, bilateral clubfoot, cardiac defect | Abnormal splicing shown by RT‑PCR and minigene. Both alleles create premature stop codons, described as "complete loss of ERBB3 function" | Liu 2024 ([PMID 38009810](https://busqueda.bvsalud.org/portal/resource/es/mdl-38009810)) |
| c.1253T>C, p.(Ile418Thr) + c.3182dupA, p.(Asn1061LysfsTer16) | Missense + frameshift | Compound heterozygous | Multisystem syndrome without contractures (related condition) | p.I418T: normal expression and ERBB2 binding, but reduced phosphorylation and no AKT/ERK activation | Li 2019 |
| IVS10‑8A>G (predicted 395FS399Stop) | Splice | Homozygous (Israeli‑Bedouin) | LCCS2 (related condition) | Aberrant splicing leading to a truncated protein | Narkis 2007 ([PMID 17701904](https://pmc.ncbi.nlm.nih.gov/articles/pmid/17701904)) |

- **ACMG classification:** c.3297delG appears in ClinVar as VCV001188813, but its classification could not be retrieved. No other ClinVar or ClinGen classifications could be retrieved.
- **Gene-level curation:** PanelApp Australia rates ERBB3 green (diagnostic grade) for gastrointestinal neuromuscular disease, with biallelic inheritance.
- **Allele frequencies:** gnomAD was not reachable. No frequencies are reported here.
- **Origin of variants:** all germline. Somatic ERBB3 variants and overexpression occur in cancers but are not relevant here.
- **Mechanism class:** loss of function, which is consistent with recessive inheritance. No dominant-negative or gain-of-function mechanism has been shown.
- **Modifier genes, epigenetics and chromosomal abnormalities:** none reported.
  - A 2025 report placed ERBB3 among HSCR-related genes in discussing two cri‑du‑chat (5p deletion) patients with HSCR ([Luan 2025, PMID 39959475](https://www.ebi.ac.uk/europepmc/)). ERBB3 lies on 12q, not 5p, so this is not a VSCN1 mechanism.
  - ERBB3 expression is lower in aganglionic HSCR tissue ([Elkrewi 2024, PMID 39199380](https://www.ebi.ac.uk/europepmc/)). This is a secondary expression finding.

## 5. Environmental information

- No environmental, lifestyle or infectious factors are known. The disease is purely genetic.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic ERBB3 loss-of-function variants (frameshift, splice or missense) lead to absent or low ERBB3 protein, or to a receptor that is expressed but phosphorylates poorly. *Shown* in patient fibroblasts and overexpression assays (Le 2021; Li 2019; Liu 2024).
2. Loss of ERBB3 results in failure of neuregulin‑1 (NRG1)-driven ERBB2/ERBB3 heterodimer signaling. In Li 2019, this specifically blocked downstream **PI3K–AKT and ERK/MAPK** activation (*shown in vitro*).
3. **Enteric branch:** reduced ERBB3 signaling in enteric neural crest progenitors and Schwann cell precursors leads to fewer enteric neurons and glia.
   - *Shown in mouse:* Wnt1::Cre; Erbb3^lox/lox mice have 50–70% fewer Phox2b⁺ enteric cells along the gut ([Espinosa‑Medina 2017, PMID 29078343](https://pmc.ncbi.nlm.nih.gov/articles/PMC5692562)).
   - Le 2021 used a conditional ErbB3-deficient mouse and single-cell RNA-seq (embryonic days E15.5 and E18.5) and concluded there is "a primary role for ERBB3 in enteric progenitors".
   - *Shown in zebrafish:* reduced distal enteric neurons after erbb3b knockdown (Liu 2024).
4. This leads to aganglionosis or hypoganglionosis of the bowel, which results in loss of coordinated peristalsis, i.e. functional obstruction (HSCR or CIPO). Gershon's commentary notes that the CIPO here appears **neurogenic** rather than myogenic ([Gershon 2021, PMID 33720042](https://jci.org/articles/view/146389)). Smooth muscle abnormalities on histology may be a secondary or additional contributor (*inferred*).
5. **Peripheral nerve branch:** loss of ERBB3 in Schwann cell lineage cells leads to defective Schwann cell support of axons, which results in axonal peripheral neuropathy and possibly ptosis.
   - *Supported by mouse data:* ErbB3-null embryos lack Schwann cell precursors and Schwann cells, and later lose about 79% of motor neurons and about 82% of DRG sensory neurons ([Riethmacher 1997, Nature 389:725, DOI 10.1038/39593](https://edoc.mdc-berlin.de/id/eprint/1676/)).
   - The link to the human phenotype is *inferred*.
6. **Motor neuron / muscle branch:** loss of anterior horn cells and/or disordered myotube development leads to fetal akinesia, which results in arthrogryposis and clubfoot. At the severe end, this gives the LCCS2 phenotype.
   - Anterior horn cell degeneration is reported in LCCS2.
   - Gershon raises disordered myotube development as a possibility. This is *hypothesised*.
7. **Extra–neural crest branch:** ERBB3 is needed for endocardial cushion and valve formation, so its loss results in cardiac defects such as an atrioventricular canal defect.
   - *Shown in mouse:* ErbB3⁻/⁻ embryos die around E13.5 with cushion and valve defects ([Erickson 1997, Development 124:4999](https://jci.org/references/scholar/36267/B42)).
   - ERBB3–PI3K signaling to AKT/ERK is essential for atrioventricular cushion development ([Kim & Lee 2021, PMC8555822](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8555822/)).

**Checklist summary**

| Category | Finding |
|---|---|
| Molecular pathway | NRG1–ERBB2/ERBB3 receptor tyrosine kinase signaling, which feeds PI3K–AKT and MAPK/ERK |
| Cellular processes | Proliferation, survival and differentiation of enteric progenitors; Schwann cell precursor development; enteric nervous system development, GO:0048484 (enteric nervous system development) |
| Protein dysfunction | Loss of function through nonsense-mediated decay or truncation, or missense changes that impair phosphorylation |
| Immune, metabolic and tissue-damage mechanisms | Not part of the core mechanism. Immunodeficiency was reported in one related case (Li 2019). |
| Omics | Mouse enteric single-cell RNA-seq (Le 2021) showed Erbb3/Erbb2 expression across progenitors, Schwann cell precursors, glia and neurons. No human omics data. |
| Cell types | CL:0002607 (enteric neural crest cell); CL:0007011 (enteric neuron). Schwann cell precursors and enteric glia are involved, but their CL IDs were not confirmed. |

## 7. Anatomical structures affected

- **Primary site:** the gastrointestinal tract, especially the colon (including skip segments), and the intrinsic innervation of the gut: UBERON:0000429 (enteric plexus of the gut wall) and UBERON:0002439 (myenteric nerve plexus).
- **Other organs and systems**
  - Peripheral nervous system: peripheral nerves.
  - Musculoskeletal: joints and feet (contractures, clubfoot).
  - Ear: hearing loss, external auditory canal anomalies.
  - Eye: eyelid (ptosis).
  - Heart: atrioventricular canal / cushion defects.
  - Olfactory bulb.
  - Urinary bladder: megacystis in LCCS2.
- **Tissue level:** nervous tissue (enteric ganglia, peripheral nerve) and intestinal smooth muscle.
- **Subcellular level:** the plasma membrane, where the receptor sits. Le 2021 studied where the mutant receptors localise, but the results could not be retrieved.
- **Lateralization:** bilateral for clubfoot (Liu 2024). Otherwise not applicable.

## 8. Temporal development

- **Onset:** congenital. Gut dysmotility appears in the neonatal period or infancy; contractures are present at birth.
- **Course:** chronic and lifelong. The peripheral neuropathy can be progressive (MedGen).
  - The bowel course varies. The c.3297delG proband's constipation improved after age 5.
  - LCCS2 is usually lethal in the neonatal period.
- **Critical period:** embryonic colonisation of the gut by enteric neural crest cells. This is inferred from the mouse data.
- **Staging and remission patterns:** none defined.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM and Orphanet, per PhenoDis; PanelApp: biallelic).
- **Penetrance and expressivity:** expressivity is highly variable. The spectrum ranges from isolated dysmotility with neuropathy to lethal arthrogryposis, and Liu 2024 notes variability between individuals. Carrier parents were unaffected in the reported families.
- **Anticipation and mosaicism:** none reported.
- **Prevalence:** unknown. Fewer than about 10 individuals with the VSCN phenotype have been published (Le 2021; Liu 2024).
- **Populations**
  - VSCN1: Egyptian (c.3297delG) and Chinese (Liu 2024) patients, plus others in Le 2021 whose ancestry was not retrieved.
  - LCCS2: Israeli‑Bedouin, with a founder splice variant. The Le 2021 discussion notes a consanguineous family with 29 affected individuals.
- **Sex ratio:** no data. Both sexes are affected.

## 10. Diagnostics

- **Histopathology:** full-thickness or suction rectal and colonic biopsies with ganglion cell assessment can show aganglionosis, hypoganglionosis or smooth muscle abnormalities (Le 2021). Historical OMIM descriptions mention eosinophilic intranuclear inclusions in neurons (PhenoDis).
- **Function tests and imaging:** contrast studies, manometry, nerve conduction studies (axonal neuropathy) and audiometry. These are standard clinical tests; none is ERBB3-specific.
- **Genetic testing**
  - Trio exome sequencing identified every reported case (Le 2021; Li 2019; Liu 2024).
  - Recommended approach: exome or genome sequencing, or a gastrointestinal neuromuscular / pseudo-obstruction / Hirschsprung panel that includes ERBB3 and ERBB2. ERBB3 is green on PanelApp Australia's gastrointestinal neuromuscular disease panel.
  - RNA studies (RT‑PCR, minigene) help with splice variants (Liu 2024).
  - CMA, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not relevant.
- **Differential diagnosis**
  - RET/EDNRB/SOX10-related HSCR and Waardenburg–Shah syndrome (pigmentation and hearing loss suggest SOX10).
  - FLNA X-linked CIPO.
  - Myopathic CIPO: ACTG2, MYH11.
  - Mitochondrial neurogastrointestinal encephalomyopathy (MNGIE): TYMP.
  - VSCN2 (ERBB2), which also includes ptosis and sensorineural hearing loss.
  - VSCN3 (autosomal dominant).
  - Other forms of lethal congenital contracture syndrome.
- **Screening:** no newborn screening exists. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known. LCCS2 has been considered in prenatal megacystis ([Hatjis 2024, PMID 40321344](https://www.ebi.ac.uk/europepmc/); its link to ERBB3 is unconfirmed).

## 11. Outcome and prognosis

- No natural-history or survival data exist for VSCN1.
- Morbidity comes from intestinal failure, neuropathy and contractures.
- The allelic LCCS2 is usually lethal in the neonatal period, although survival into adolescence has been reported (NORD).
- No prognostic biomarkers have been described.

## 12. Treatment

No disease-specific therapy, clinical trial (no NCT identifiers found) or pharmacogenomic guidance exists. Management is supportive and draws on general care for HSCR and CIPO; this is not ERBB3-specific evidence.
- **Surgery:** resection of the aganglionic segment with a pull-through, decompressive ostomies, and in severe CIPO, intestinal transplantation.
- **Nutrition:** enteral or parenteral nutrition.
- **Medication:** prokinetics and laxatives as needed.
- **Neuropathy and contractures:** orthopaedic and physiotherapy care, including clubfoot correction; hearing aids.
- **Experimental:** nothing reported. In principle, NRG1/ERBB pathway modulation or enteric neural cell therapy have been discussed for HSCR generally, but nothing has been studied for VSCN1.
- **NCIT intervention terms:** none could be confirmed in this session.

## 13. Prevention

- **Primary prevention:** genetic counselling. The recurrence risk is 25% for carrier parents, and carrier testing can be offered to relatives. Prenatal diagnosis or preimplantation genetic testing (PGT‑M) is possible once the variants are known. This is especially relevant for consanguineous families and Bedouin LCCS2 kindreds.
- **Secondary prevention:** early rectal biopsy and genetic diagnosis in infants with dysmotility.
- **Tertiary prevention:** monitoring for neuropathy, hearing loss and cardiac defects (inferred from the phenotypic spectrum).
- **Not applicable:** vaccines, behavioural interventions and public health measures.

## 14. Other species and natural disease

- No naturally occurring ERBB3 disease has been found in animals; OMIA was not reachable to confirm.
- The NRG1–ERBB pathway is conserved across vertebrates. Mouse Erbb3 and zebrafish erbb3b are the orthologues used in disease modelling. NCBI Gene IDs for these orthologues were not retrieved.
- Zoonotic potential: not applicable.

## 15. Model organisms

| Model | Phenotype | How well it matches the human disease | Source |
|---|---|---|---|
| Mouse, Erbb3 constitutive knockout | Death around E13.5 with cardiac cushion and valve defects; no Schwann cell precursors or Schwann cells; loss of motor and sensory neurons; cerebellar defects | Models the neuropathy and cardiac components; too lethal to study the gut | Riethmacher 1997; Erickson 1997 |
| Mouse, neural crest conditional (Wnt1::Cre; Erbb3^lox/lox) | 50–70% fewer Phox2b⁺ enteric neurons; atrophic sympathetic ganglia; about half of oesophageal ganglia depend on nerve-associated ErbB3 | Models hypoganglionosis, but not complete aganglionosis | Espinosa‑Medina 2017 (PMID 29078343) |
| Mouse, conditional ErbB3 deficiency plus single-cell RNA-seq | Primary role of ERBB3 in enteric progenitors | Gut phenotype | Le 2021 |
| Mouse, ERBB3 p85-binding-site knock-in | Atrioventricular cushion defects through loss of PI3K–AKT/ERK signaling | Models the cardiac component | Kim & Lee 2021 |
| Zebrafish, erbb3b knockdown | Fewer distal enteric neurons; craniofacial cartilage defects; micrognathia | Models both the enteric and the LCCS-like features | Liu 2024 (ZFIN ZDB‑PUB‑231128‑3) |
| Patient fibroblasts and overexpression cell systems | Reduced expression and phosphorylation of the receptor; loss of AKT/ERK signaling | Shows the molecular mechanism | Le 2021; Li 2019 |

- **Limitations of the models**
  - Mice do not reproduce the progressive human neuropathy or the CIPO in a viable adult.
  - Zebrafish morpholino knockdown has off-target caveats.
  - No iPSC-derived enteric neuron model or gut organoid has been reported.
- **Model resources:** MGI, ZFIN and IMPC (not queried directly).

---

### Key references (PMIDs confirmed in this session)
- **Le TL et al.** *J Clin Invest.* 2021;131(6):e145837. **PMID 33497358**. https://pmc.ncbi.nlm.nih.gov/articles/PMC7954599
- **Gershon MD.** Commentary. *J Clin Invest.* 2021. **PMID 33720042**. https://jci.org/articles/view/146389
- **Liu K et al.** *Clin Genet.* 2024;105(3):283–293. **PMID 38009810**
- **Narkis G et al.** *Am J Hum Genet.* 2007;81(3):589–595. **PMID 17701904**
- **Espinosa‑Medina I et al.** *PNAS.* 2017;114(45):11980–11985. **PMID 29078343**
- **Li et al.** *Orphanet J Rare Dis.* 2019;14:265. DOI 10.1186/s13023‑019‑1241‑z; PMC6868814 (PMID not retrieved)
- **Riethmacher D et al.** *Nature.* 1997;389:725–730. DOI 10.1038/39593 (PMID not confirmed)
- **Erickson SL et al.** *Development.* 1997;124:4999–5011 (PMID not confirmed)
- **Kim & Lee.** *PLoS ONE.* 2021. PMC8555822
- **Database records:** MedGen 340946 / C1855733; PanelApp Australia ERBB3; ClinVar VCV001188813

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1172/JCI145837` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/39593` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1186/s13023‑019‑1241‑z` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 15 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 11 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000429` (1 mention) - the report calls it "enteric plexus of the gut wall"; UBERON calls it **enteric plexus**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:99811` (1 mention), reported as "Orphanet"

13 of 15 terms resolved to a current term; the rest could not be looked up either way.