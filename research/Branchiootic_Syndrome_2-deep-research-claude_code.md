---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-17T02:19:51.422405'
end_time: '2026-12-17T02:22:56.928519'
duration_seconds: 185.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Branchiootic Syndrome 2
  mondo_id: MONDO:0007360
  category: Genetic
  causal_genes: not recorded
  omim_id: OMIM:120502
  synonyms: branchiootic syndrome type 2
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
  num_turns: 15
  total_cost_usd: 0.73746428
  session_id: 055de935-8832-475e-b1df-e04ccd1be7db
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 55
  retrieval_calls: 53
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 4
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 21
  not_configured: 1
  not_configured_terms:
  - OMIM:120502
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Branchiootic Syndrome 2
- **MONDO ID:** MONDO:0007360 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:120502
- **Synonyms:** branchiootic syndrome type 2
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Branchiootic Syndrome 2** covering all of the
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

I'm checking the full Kumar 2000 linkage paper and later literature to see whether anyone has identified the BOS2 gene.

# Branchiootic Syndrome 2 (BOS2; OMIM:120502; MONDO:0007360) — research report

**Scope.** This report covers the disease identified by MONDO:0007360 / OMIM:120502. **No causal gene has been identified for this disease.** BOS2 is defined only by a genetic **locus on chromosome 1q31**. That locus was found by linkage in one large autosomal dominant family (Kumar et al. 2000, PMID 10762556). Linkage to the EYA1 region at 8q13 had been excluded in that family (Kumar et al. 1998, PMID 9556298). BOS2 is a different disease from two similarly named ones:
- **BOS1** (OMIM 602588, caused by **EYA1**)
- **BOS3** (OMIM 608389, caused by **SIX1**)

**Limits of what I could retrieve.** I could read only the Kumar 2000 abstract. Its full text, the original OMIM entry, the J Med Genet 2003 article and GeneReviews NBK1380 were all blocked (403 errors or a bot check). The clinical detail below comes from:
- the Kumar 2000 abstract;
- a mirror of the OMIM 120502 text on FindZebra (https://www.findzebra.com/details/P4J5B6G-branchiootic-syndrome-2), which quotes Marres & Cremers 1991 and Kumar et al. 1998/2000;
- the MONDO record in EBI OLS;
- search-result summaries of MedlinePlus, GeneReviews and NCBI MedGen pages.

Where a section has no BOS2-specific data, I say so. I do not fill those gaps with data about the BOR/BO spectrum in general.

---

## 1. Disease information

**Overview.** BOS2 is an autosomal dominant branchio-otic (BO) disorder. Affected people have:
- anomalies of the external ear;
- preauricular sinuses or cysts;
- congenital conductive or mixed hearing loss.

Cervical (branchial) fistulae and kidney anomalies were absent in the defining family. Commissural lip pits were reported in the family but may not belong to the syndrome (OMIM text via FindZebra).

Kumar 2000 describes the wider BOR/BO group this way: BOR syndrome is "characterized by ear malformations, cervical fistulas, hearing loss, and renal anomalies", and many affected people have "branchial-cleft anomalies and hearing loss but without renal anomalies" (PMID 10762556, https://pmc.ncbi.nlm.nih.gov/articles/PMC1378029/).

**Identifiers** (from the MONDO:0007360 record in EBI OLS4):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0007360 (branchiootic syndrome 2) |
| OMIM | 120502 |
| MedGen | 377737 |
| UMLS | C1852718 |
| MeSH (supplementary concept) | C565171 |
| GARD | 0015053 |
| Orphanet | No BOS2-specific ORPHA code found. It probably falls under the broader BOR/BO grouping, but I did not verify that. |
| ICD-10 / ICD-11 | No specific code retrieved |

**Parent and related MONDO terms:**
- MONDO:0018878 (branchiootic syndrome)
- MONDO:0007029 (branchio-oto-renal syndrome)

**Synonyms:**
- branchiootic syndrome type 2
- BOS2
- Historical descriptive title (Marres & Cremers 1991): "Congenital conductive or mixed deafness, preauricular sinus, external ear anomaly, and commissural lip pits"

**Data source.** All of this comes from disease-level resources (OMIM, MONDO, MedGen) built on one family pedigree. There is no EHR or cohort data.

## 2. Etiology

- **Causal factor.** The disease is genetic. It is caused by an unidentified gene in 1q31.
  - Kumar 2000 found linkage "with a maximum LOD score of 4.81 at recombination fraction 0" between the BO phenotype and marker **D1S2757** on 1q31. They called it "the first report of linkage for a second gene associated with BOR syndrome" (PMID 10762556).
  - Kumar 1998 had already shown that BO syndrome in this family "is not allelic to the BOR gene at 8q13" (PMID 9556298).
  - That conclusion applies to this family only. Other BO families do map to EYA1 (Vincent et al. 1997, https://www.nature.com/articles/BF03405924).
- **Genetic risk factor.** The only one is inheriting the 1q31 risk haplotype from an affected parent.
- **Environmental risk factors, protective factors, gene–environment interactions.** None reported.

## 3. Phenotypes

Source: the Marres & Cremers 1991 kindred (Ann Otol Rhinol Laryngol 100:928–932; PMID not retrieved), as summarised in the OMIM text. **20 of 74 family members across 3 generations** were affected, with features occurring "in combination or separately".

| Phenotype | HPO term | Frequency in the family | Notes |
|---|---|---|---|
| External ear anomaly (minor) | HP:0000356 (Abnormality of the outer ear) | 12/20 affected | Described as "relatively minor"; congenital |
| Preauricular sinus or pit, unilateral or bilateral | HP:0004467 (Preauricular pit) | 11/20 | Congenital |
| Palpable preauricular cyst without a sinus | No HPO term looked up | 2/20 | Congenital |
| Congenital conductive or mixed hearing loss | HP:0000405 (Conductive hearing impairment); HP:0000410 (Mixed hearing impairment) | 8 of the 74 family members, per a 1994 Marres et al. follow-up (J Laryngol Otol) as summarised in a search result | Congenital. Progression not documented. Ossicular involvement would fall under HP:0004452 (Abnormality of the middle ear ossicles), but this was not specifically documented. |
| Commissural lip pits | No HPO term looked up | 8 people | Had "not been noticed before the study". Kumar 2000 suggested they "may not be a true component": one person who did not carry the linked segment had only lip pits. Baker 1966 found such pits in 12% of Caucasoids and 20% of Black people in the general population. |

**Features absent in the family:**
- Branchial fistula, HP:0009795 (Branchial fistula)
- Renal anomalies

Both were absent, and their absence was the basis for treating the disorder as distinct.

**Inheritance:** HP:0000006 (Autosomal dominant inheritance).

**Severity and quality of life.** The ear findings are mild. No quality-of-life data exist; the main functional burden is presumably the hearing loss.

## 4. Genetic and molecular information

- **Causal gene.** Unknown. OMIM uses the locus symbol BOS2 (MIM 120502) at 1q31, with phenotype mapping key 2 (OMIM-derived table, https://ncbi.nlm.nih.gov/omim/113650,600963,601205,601653,602588,608389,610896). There is no HGNC gene ID.
- **Pathogenic variants, ACMG classifications, allele frequencies.** None exist, because no gene or variant has been identified.
- **Origin.** Germline.
- **Mechanism.** Unknown.
- **Critical interval.** Not available. Only marker D1S2757 is named in the retrieved text.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported.
- **Later follow-up.** A review (retrieved only as a search-result summary) notes that no linkage to this locus has been published for other BOR families and that "the gene defect is still to be identified". I found no later identification of the gene.
- **Context.** Among genetically solved BOR/BO cases, EYA1 is the main gene (about 40% of cases per MedlinePlus, https://medlineplus.gov/genetics/condition/branchiootorenal-branchiootic-syndrome) and SIX1 is a minor one. GeneReviews now states that SIX5 variants "are not currently considered a cause" of BOR spectrum disorder (NBK1380, via search summary). I did not establish whether the 1q31 locus was ever re-tested against unsolved BO cases.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious factors have been reported.

## 6. Mechanism and pathophysiology

Almost every step below is **inferred** from the broader BOR/BO biology rather than shown for BOS2:

1. A germline variant in an unidentified gene at 1q31 is inherited in an autosomal dominant way. *(Linkage evidence, LOD 4.81; PMID 10762556.)*
2. This presumably **leads to** abnormal development of the pharyngeal (branchial) arches and of the otic structures during embryogenesis. *(Inferred.)*
3. This **results in** malformation of the external ear and preauricular sinuses or cysts, which arise from defects in the first and second arches and auricular hillocks, plus middle-ear defects. *(Inferred.)*
4. These **lead to** congenital conductive or mixed hearing loss. *(Observed phenotype; the mechanism is inferred.)*
5. Branch: unlike EYA1-related BOR, this family showed no kidney involvement and no cervical fistulae. This suggests the 1q31 gene may act on a narrower set of developmental tissues, but that is speculative.

**Possibly relevant ontology terms** (all inferred):
- GO:0060037 (pharyngeal system development)
- GO:0042473 (outer ear morphogenesis)
- GO:0042474 (middle ear morphogenesis)
- GO:0048839 (inner ear development)
- CL:0011012 (neural crest cell)

No omics, single-cell or functional-screen data exist.

## 7. Anatomical structures affected

- **Affected:**
  - UBERON:0001691 (external ear)
  - UBERON:0001756 (middle ear)
  - preauricular skin, derived from UBERON:0002539 (pharyngeal arch)
- **Spared in the defining family:**
  - UBERON:0000974 (neck), meaning no cervical fistulae
  - UBERON:0002113 (kidney)
- **Laterality:** preauricular sinuses were unilateral or bilateral.
- **Cell and subcellular level:** unknown.

## 8. Temporal development

- **Onset.** Congenital.
- **Course.** The structural anomalies are stable and lifelong.
- **Hearing.** Whether the hearing loss progresses is not documented.
- **Critical period.** Embryonic arch and otic development (inferred).
- **Remission.** None.

## 9. Inheritance and population

- **Inheritance.** Autosomal dominant (PMID 10762556).
- **Expressivity.** Variable: features appeared "in combination or separately" (OMIM text).
- **Penetrance.** Not quantified in the retrieved text.
- **Anticipation, mosaicism, founder effects, consanguinity, carrier frequency.** Not reported.
- **Prevalence.**
  - BOS2 has been described in essentially one extended kindred. The patients were treated in Nijmegen in the Netherlands (Marres & Cremers), but the family's ethnicity is not stated in the retrieved text.
  - For the whole BOR/BO group, MedlinePlus gives about 1 in 40,000. That figure must not be read as the prevalence of BOS2.
- **Sex ratio.** Not reported.

## 10. Diagnostics

- **Clinical assessment:**
  - ear examination for external ear anomalies, preauricular pits or sinuses, and cysts
  - audiometry to characterise conductive versus mixed hearing loss
  - temporal-bone imaging (inferred standard practice)
  - kidney ultrasound to tell BO apart from BOR
- **Genetic testing:**
  - No clinical test exists for BOS2 itself.
  - Recommended approach: a hearing-loss or BOR gene panel, or exome sequencing, covering **EYA1** and **SIX1**. GeneReviews supports diagnosis on finding a heterozygous pathogenic variant in either gene (NBK1380, via search summary).
  - Exome or genome sequencing could find a gene at 1q31 in families whose testing is negative.
  - Chromosomal microarray can detect EYA1 deletions.
- **Differential diagnosis:**
  - BOS1 or BOR1 (EYA1)
  - BOS3 or BOR (SIX1)
  - isolated familial preauricular sinus
  - van der Woude–type lip pit disorders, if lip pits are present
  - other syndromic forms of conductive hearing loss
- **Biomarkers, omics diagnostics, newborn-screening programmes.** None.

## 11. Prognosis

- **Life expectancy.** Presumed normal. No mortality has been reported and there is no kidney disease, unlike BOR.
- **Morbidity.** Hearing loss is the main morbidity. Preauricular sinuses can become infected; this is a general complication of the sinuses, not documented for BOS2.
- **Survival or quality-of-life data.** None.

## 12. Treatment

There is no disease-specific therapy, drug, gene therapy or clinical trial for BOS2. Management is supportive and would follow BOR/BO practice:
- hearing aids: NCIT:C183182 (Hearing Aid)
- middle-ear or ossicular surgery for conductive loss, where appropriate (inferred)
- a cochlear implant (NCIT:C157820, Cochlear Implant) only if severe sensorineural loss develops, which has not been documented in BOS2
- surgical removal of recurrently infected preauricular sinuses or cysts: NCIT:C15232 (Excision)
- speech and language support for children with hearing loss

There is no pharmacogenomics information.

## 13. Prevention

- **Primary prevention.** Not applicable.
- **Secondary prevention.** Newborn hearing screening and early audiological assessment of at-risk relatives.
- **Genetic counselling.** NCIT:C15240 (Genetic Counseling). Each child of an affected person has a 50% risk of inheriting the condition.
- **Prenatal or preimplantation testing.** In principle possible only with linked-marker (haplotype) analysis inside the original family, because the gene is unknown.

## 14. Other species

No naturally occurring animal equivalent is known, because the gene is unknown. No OMIA entry was identified.

## 15. Model organisms

There are no BOS2-specific models. Eya1 and Six1 mouse models represent BOS1, BOS3 and BOR; they do not model the 1q31 locus.

---

## Key evidence

| Claim | Source | Evidence type |
|---|---|---|
| BO phenotype linked to 1q31 marker D1S2757, LOD 4.81 at θ=0 | Kumar S et al., Am J Hum Genet 2000;66:1715–20, PMID 10762556, DOI 10.1086/302890 | Human linkage |
| The family's BO syndrome is not allelic to the 8q13 BOR gene | Kumar S et al., Am J Med Genet 1998;76:395–401, PMID 9556298 | Human linkage |
| 20 of 74 relatives affected across 3 generations; ear anomalies, preauricular sinuses or cysts, commissural lip pits; no fistulae or kidney anomalies | Marres HA, Cremers CW, Ann Otol Rhinol Laryngol 1991;100:928–32 (PMID not retrieved) | Human clinical |
| MONDO term and cross-references | EBI OLS4, MONDO:0007360 | Database |

**Main open gaps:**
- the causal gene
- the critical-interval boundaries
- penetrance
- the hearing-loss audiometric profile
- whether any further families exist

A full-text read of PMID 10762556 and the original OMIM entry is needed to fill the interval and penetrance details.

Sources:
- [Kumar et al. 2000 (PMC1378029)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1378029/)
- [Kumar et al. 1998 (PMID 9556298, via QxMD)](https://read.qxmd.com/read/9556298/autosomal-dominant-branchio-otic-bo-syndrome-is-not-allelic-to-the-branchio-oto-renal-bor-gene-at-8q13)
- [FindZebra mirror of OMIM 120502](https://www.findzebra.com/details/P4J5B6G-branchiootic-syndrome-2?q=sinus)
- [OMIM phenotype table](https://ncbi.nlm.nih.gov/omim/113650,600963,601205,601653,602588,608389,610896)
- [MedGen 351307 (BOS1)](https://www.ncbi.nlm.nih.gov/medgen/351307)
- [MedlinePlus BOR/BO](https://medlineplus.gov/genetics/condition/branchiootorenal-branchiootic-syndrome)
- [GeneReviews NBK1380](https://www.ncbi.nlm.nih.gov/books/NBK1380/)
- [Vincent et al. 1997](https://www.nature.com/articles/BF03405924)
- [NORD Mondo page for BOS2](https://rarediseases.org/mondo-disease/branchiootic-syndrome-2/)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 4 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 21 |
| Terms named correctly | 21 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:120502` (2 mentions)

24 of 25 terms resolved to a current term; the rest could not be looked up either way.