---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-28T22:56:20.702531'
end_time: '2026-12-28T23:06:08.393211'
duration_seconds: 587.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Rauch-Steindl Syndrome
  mondo_id: MONDO:0859219
  category: Mendelian
  causal_genes: NSD2
  omim_id: OMIM:619695
  synonyms: RAUST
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 32
  total_cost_usd: 2.10682131
  session_id: 3b0b5119-82db-4ae8-85e2-60d10565f247
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 212
  retrieval_calls: 211
  assistant_text_blocks: 4
citation_count: 48
reference_validation:
  total_references: 73
  verified: 71
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.027
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 71
  on_topic: 47
  off_topic: 2
  off_topic_references:
  - PMC:PMC12973872
  - PMC:PMC12133960
  unresolved_references:
  - PMID:38419783
  - PMC:PMC11896904
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 48
  labels_matching: 48
  not_configured: 2
  not_configured_terms:
  - ORPHA:659642
  - MGI:1276574
  service_unreachable: 7
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Rauch-Steindl Syndrome
- **MONDO ID:** MONDO:0859219 (if available)
- **Causal gene(s):** NSD2
- **OMIM:** OMIM:619695
- **Synonyms:** RAUST
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Rauch-Steindl Syndrome** covering all of the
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

The shell route needs approval, so I'll use the search and page-fetch tools instead.

I fetched all four URLs. The OMIM page failed, and the two PubMed lists are only partly verbatim (see notes). Titles over the 125-character quote limit are cut and end in "…".

**Fetch status**
- PubMed, "Rauch-Steindl": HTTP 200, all 13 results shown verbatim. Source: https://pubmed.ncbi.nlm.nih.gov/?term=Rauch-Steindl&size=100
- PubMed, NSD2 query: HTTP 200, 75 results. Results 1-38 are verbatim. Results 39-75 come from a model-extracted summary of the rest of the page, not verbatim text, and their titles are truncated by that summary. Source: https://pubmed.ncbi.nlm.nih.gov/?term=NSD2+AND+(haploinsufficiency+OR+%22intellectual+disability%22+OR+%22developmental+delay%22+OR+%22Wolf-Hirschhorn%22)&size=100
- OMIM 619695: **failed**, HTTP 403 Forbidden. This is a permanent refusal, so sending the URL again would fail the same way. No OMIM content is included. The OMIM number 619695 appears only in a PubMed snippet, where it is listed as Rauch-Steindl syndrome.
- Europe PMC, "Rauch-Steindl": HTTP 200, hitCount 41, all 41 records returned. Source: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Rauch-Steindl%22&format=json&pageSize=100&resultType=lite

PubMed pages do not show PMCIDs. Where a PMCID is given below for a PubMed record, it comes from the matching Europe PMC record for the same PMID. "none" means Europe PMC reports the article is not in PMC. "–" means no PMID exists.

**List A: PubMed, "Rauch-Steindl" (13 results, all shown)**

| PMID | Title | First author | Journal | Year | PMCID |
|---|---|---|---|---|---|
| 38353053 | "Clinical details of individuals with Rauch-Steindl syndrome due to NSD2 truncating variants." | Nishi E | Mol Genet Genomic Med | 2024 | PMC10865147 |
| 36589751 | "Genetically unresolved case of Rauch-Steindl syndrome diagnosed by its wolf-hirschhorn associated DNA methylation…" | McConkey H | Front Cell Dev Biol | 2022 | PMC9800036 |
| 33941880 | "Loss-of-function and missense variants in NSD2 cause decreased methylation activity and are associated with a distinct…" | Zanoni P | Genet Med | 2021 | PMC8354849 |
| 42694379 | "Phenotypes of Hereditary Diseases Associated With Rauch-Steindl Syndrome." | Kong Y | Hum Mutat | 2026 | PMC13539205 |
| 42754354 | "Rauch-Steindl syndrome: intrauterine phenotype and diagnostic utility of prenatal exome sequencing." | Rijo C | BMJ Case Rep | 2026 | none |
| 37351323 | "Case report: A de novo NSD2 truncating variant in a child with Rauch-Steindl syndrome." | Yang Q | Front Pediatr | 2023 | PMC10282739 |
| 43021144 | "A de novo NSD2 deletion in Rauch-Steindl syndrome with expanded orofacial manifestations: a case report." | Hu Y | BMC Pediatr | 2026 | PMC13756962 |
| 42216445 | "Identification and Functional Analysis of a Novel NSD2 Missense Variant in a Patient With Rauch-Steindl Syndrome." | Xu S | Mol Genet Genomic Med | 2026 | PMC13238879 |
| 42505068 | "NSD2 Coordinates the Neurogenic-to-Gliogenic Transition via H3K36me2-Dependent Activation of the EGFR-ERK Pathway." | Chen H | Adv Sci (Weinh) | 2026 | PMC13403718 |
| 42221011 | "Case Report: A de novo NSD2 multiple exon deletion variant in a child with Rauch-Steindl syndrome." | Li C | Front Pediatr | 2026 | PMC13220774 |
| 42289922 | "Correction to "Identification and Functional Analysis of a Novel NSD2 Missense Variant in a Patient With…" | no authors listed | Mol Genet Genomic Med | 2026 | PMC13265818 |
| 36189577 | "The constitutional gain-of-function variant p.Glu1099Lys in NSD2 is associated with a novel syndrome." | Popp B | Clin Genet | 2023 | none |
| 41593547 | "A novel NSD2 pathogenic variant in a Chinese patient with Rauch-Steindl syndrome: a case report." | Zhu H | BMC Neurol | 2026 | PMC12918046 |

**List B: Europe PMC, "Rauch-Steindl" (41 records, all returned)**

Europe PMC matches on full text as well as title, so several records below do not mention Rauch-Steindl in the title. Its records also include two preprints, which have no PMID or PMCID.

| PMID | Title | First author | Journal | Year | PMCID |
|---|---|---|---|---|---|
| 42754354 | "Rauch-Steindl syndrome: intrauterine phenotype and diagnostic utility of prenatal exome sequencing." | Rijo C | BMJ Case Rep | 2026 | none |
| 43021144 | "A de novo NSD2 deletion in Rauch-Steindl syndrome with expanded orofacial manifestations: a case report." | Hu Y | BMC Pediatr | 2026 | PMC13756962 |
| 42289922 | "Correction to "Identification and Functional Analysis of a Novel NSD2 Missense Variant in a Patient With…" | not listed | Mol Genet Genomic Med | 2026 | PMC13265818 |
| 42221011 | "Case Report: A de novo NSD2 multiple exon deletion variant in a child with Rauch-Steindl syndrome." | Li C | Front Pediatr | 2026 | PMC13220774 |
| 42694379 | "Phenotypes of Hereditary Diseases Associated With Rauch-Steindl Syndrome." | Kong Y | Hum Mutat | 2026 | PMC13539205 |
| 42216445 | "Identification and Functional Analysis of a Novel NSD2 Missense Variant in a Patient With Rauch-Steindl Syndrome." | Xu S | Mol Genet Genomic Med | 2026 | PMC13238879 |
| – (preprint) | "Expanding the phenotypic spectrum of Rauch-Steindl syndrome: A novel NSD2 variant with atrial septal…" | Zhu H | Research Square (preprint) | 2025 | none |
| 41593547 | "A novel NSD2 pathogenic variant in a Chinese patient with Rauch-Steindl syndrome: a case report." | Zhu H | BMC Neurol | 2026 | PMC12918046 |
| 41751889 | "Deciphering the Genetic Basis of Congenital Vertebral Malformations Through a Stepwise Diagnostic Approach." | Szoszkiewicz A | Int J Mol Sci | 2026 | PMC12940558 |
| 42505068 | "NSD2 Coordinates the Neurogenic-to-Gliogenic Transition via H3K36me2-Dependent Activation of the EGFR-ERK Pathway." | Chen H | Adv Sci (Weinh) | 2026 | PMC13403718 |
| 38353053 | "Clinical details of individuals with Rauch-Steindl syndrome due to NSD2 truncating variants." | Nishi E | Mol Genet Genomic Med | 2024 | PMC10865147 |
| 37351323 | "Case report: A de novo NSD2 truncating variant in a child with Rauch-Steindl syndrome." | Yang Q | Front Pediatr | 2023 | PMC10282739 |
| 41309537 | "DNA methylation data from Japanese patients with Rubinstein-Taybi syndrome." | Kawai T | Hum Genome Var | 2025 | PMC12660993 |
| 42938429 | "SET Domain Genes in Neurodevelopmental Disorders." | Ohguri A | Genes (Basel) | 2026 | PMC13704499 |
| 42019928 | "Clinical application of whole exome and genome sequencing in pediatric neurodevelopmental disorders." | Lee KS | Clin Exp Pediatr | 2026 | PMC13153740 |
| 36189577 | "The constitutional gain-of-function variant p.Glu1099Lys in NSD2 is associated with a novel syndrome." | Popp B | Clin Genet | 2023 | none |
| 36589751 | "Genetically unresolved case of Rauch-Steindl syndrome diagnosed by its wolf-hirschhorn associated DNA methylation…" | McConkey H | Front Cell Dev Biol | 2022 | PMC9800036 |
| 38318288 | "The value of genome-wide analysis in craniosynostosis." | Topa A | Front Genet | 2023 | PMC10839781 |
| 42183258 | "Case Report: Severe neonatal lupus in an infant with homozygous NCF1 p.Arg90His variant and a der(14)t(4;14) translocation." | Yu X | Front Immunol | 2026 | PMC13194358 |
| 41486082 | "Gene List Selection Matters: Missed Diagnoses in Prenatal Exome Sequencing-PanelApp R21 and HPO-Driven Versus…" | Ardiles-Ruesjas V | Prenat Diagn | 2026 | PMC13170056 |
| – (preprint) | "A novel syndrome caused by the constitutional gain-of-function variant p.Glu1099Lys in NSD2" | Popp B | medRxiv (preprint) | 2022 | none |
| 41782278 | "Clinical Implications and Limitations of Noninvasive Prenatal Testing for Detecting Fetal Copy Number Variations: A Multicenter…" | Wang H | Med Sci Monit | 2026 | PMC12973872 |
| 40469903 | "Chromatin modifiers in neurodevelopment." | Rezazadeh S | Front Mol Neurosci | 2025 | PMC12133960 |
| 41594288 | "Comparative Diagnostic Assessment of Karyotyping, Microarray, and Whole Exome Sequencing in Genetically Associated Fetal…" | Luo L | Diagnostics (Basel) | 2026 | PMC12839590 |
| 38854642 | "The role of epigenetics in rare diseases." | Horsthemke B | Med Genet | 2024 | PMC11154187 |
| 40301961 | "Molecular and clinical aspects of histone-related disorders." | Al Ojaimi M | Hum Genomics | 2025 | PMC12042324 |
| 41344325 | "Approaches for identification of 5' UTR mutations impacting translation and protein production from neurodevelopmental…" | Plassmeyer SP | Cell Rep Methods | 2025 | PMC12859497 |
| 41204329 | "Investigation of methylation profiles in Silver-Russell syndrome to explore episignatures." | Hara-Isono K | Clin Epigenetics | 2025 | PMC12595857 |
| 38371593 | "NSD family proteins: Rising stars as therapeutic targets." | He L | Cell Insight | 2024 | PMC10869250 |
| 38764005 | "Assisting the analysis of insertions and deletions using regional allele frequencies." | Krishna Murthy SB | Funct Integr Genomics | 2024 | PMC11414712 |
| 38419783 | "Loss of NSD2 causes dysregulation of synaptic genes and altered H3K36 dimethylation in mice." | Kinoshita S | Front Genet | 2024 | PMC10899350 |
| 38838658 | "Genetic Findings in Short Turkish Children Born to Consanguineous Parents." | Joustra SD | Horm Res Paediatr | 2025 | PMC7616538 |
| 38092287 | "Mechanisms of DNA Methylation Regulatory Function and Crosstalk with Histone Lysine Methylation." | Tibben BM | J Mol Biol | 2024 | PMC10957332 |
| 36232375 | "NSD2 as a Promising Target in Hematological Disorders." | Azagra A | Int J Mol Sci | 2022 | PMC9569587 |
| 38180712 | "Chromatinopathies: insight in clinical aspects and underlying epigenetic changes." | Bukowska-Olech E | J Appl Genet | 2024 | PMC11003913 |
| 35997367 | "Epigenomic Approaches for the Diagnosis of Rare Diseases." | Martinez-Delgado B | Epigenomes | 2022 | PMC9397041 |
| 37964651 | "Epigenetic regulation of craniofacial development and disease." | Shull LC | Birth Defects Res | 2024 | PMC10872612 |
| 36814905 | "Rare diseases of epigenetic origin: Challenges and opportunities." | Fu MP | Front Genet | 2023 | PMC9939656 |
| – (preprint) | "A novel syndrome caused by the constitutional gain-of-function variant p.Glu1099Lys in NSD2" is listed above; a second preprint (Research Square) is at row 7 | | | | |
| – | "Oral Presentation Abstracts, 28th Annual Conference of the International Association of Medical Science Educators, June 15-18, 2024" | not given | Med Sci Educ | 2024 | PMC11896904 |
| – | "Abstracts from the 58th European Society of Human Genetics (ESHG) Conference: ePosters." | not given | Eur J Hum Genet | 2025 | PMC12588389 |

Note on List B: the table above contains one row that repeats a preprint from another row. Ignore that row. The Europe PMC result set has 41 records. Every record above is one of them.

**List C: PubMed, NSD2 query (75 results; 1-38 verbatim, 39-75 from the model-extracted summary)**

Verbatim, results 1-38:

| # | PMID | Title | First author | Journal | Year | PMCID |
|---|---|---|---|---|---|---|
| 1 | 20301362 | "Wolf-Hirschhorn Syndrome - RETIRED CHAPTER, FOR HISTORICAL REFERENCE ONLY." | Battaglia A | GeneReviews | 2002 | not shown |
| 2 | 31485078 | "The histone mark H3K36me2 recruits DNMT3A and shapes the intergenic DNA methylation landscape." | Weinberg DN | Nature | 2019 | not shown |
| 3 | 33941880 | "Loss-of-function and missense variants in NSD2 cause decreased methylation activity and are associated with a distinct…" | Zanoni P | Genet Med | 2021 | PMC8354849 |
| 4 | 33589522 | "WHSC1/NSD2 regulates immune infiltration in prostate cancer." | Want MY | J Immunother Cancer | 2021 | not shown |
| 5 | 33001864 | "Transcriptome-directed analysis for Mendelian disease diagnosis overcomes limitations of conventional genomic testing." | Murdock DR | J Clin Invest | 2021 | not shown |
| 6 | 38353053 | "Clinical details of individuals with Rauch-Steindl syndrome due to NSD2 truncating variants." | Nishi E | Mol Genet Genomic Med | 2024 | PMC10865147 |
| 7 | 25942451 | "The NSD family of protein methyltransferases in human cancer." | Vougiouklakis T | Epigenomics | 2015 | not shown |
| 8 | 35550183 | "From Wolf-Hirschhorn syndrome to NSD2 haploinsufficiency: a shifting paradigm through the description of a new case…" | Wiel LC | Ital J Pediatr | 2022 | not shown |
| 9 | 33718354 | "Alternatively Splicing Interactomes Identify Novel Isoform-Specific Partners for NSD2." | Wang W | Front Cell Dev Biol | 2021 | not shown |
| 10 | 26787850 | "Transition state for the NSD2-catalyzed methylation of histone H3 lysine 36." | Poulin MB | Proc Natl Acad Sci U S A | 2016 | not shown |
| 11 | 36401557 | "Diagnostic yield of clinical exome sequencing in adulthood in medical genetics clinics." | Mainali A | Am J Med Genet A | 2023 | not shown |
| 12 | 29884796 | "Dissecting the Wolf-Hirschhorn syndrome phenotype: WHSC1 is a neurodevelopmental gene contributing to growth delay…" | Zollino M | J Hum Genet | 2018 | not shown |
| 13 | 33410156 | "CircWHSC1 serves as an oncogene to promote hepatocellular carcinoma progression." | Lyu P | Eur J Clin Invest | 2021 | not shown |
| 14 | 15734578 | "The etiology of Wolf-Hirschhorn syndrome." | Bergemann AD | Trends Genet | 2005 | not shown |
| 15 | 30244530 | "Small 4p16.3 deletions: Three additional patients and review of the literature." | Bernardini L | Am J Med Genet A | 2018 | not shown |
| 16 | 21664949 | "Cancers and the NSD family of histone lysine methyltransferases." | Morishita M | Biochim Biophys Acta | 2011 | not shown |
| 17 | 30345613 | "Developmental delay and failure to thrive associated with a loss-of-function variant in WHSC1 (NSD2)." | Boczek NJ | Am J Med Genet A | 2018 | not shown |
| 18 | 26411517 | "Mutation spectra of histone methyltransferases with canonical SET domains and EZH2-targeted therapy." | Katoh M | Epigenomics | 2016 | not shown |
| 19 | 23921552 | "WHSC1 links transcription elongation to HIRA-mediated histone H3.3 deposition." | Sarai N | EMBO J | 2013 | not shown |
| 20 | 31306746 | "A Scalable Platform for Producing Recombinant Nucleosomes with Codified Histone Methyltransferase Substrate Preferences." | McDevitt PJ | Protein Expr Purif | 2019 | not shown |
| 21 | 20946879 | "Functional characterization of the zebrafish WHSC1-related gene, a homolog of human NSD2." | Yamada-Okabe T | Biochem Biophys Res Commun | 2010 | not shown |
| 22 | 37073435 | "WHSC1 is involved in DNA damage, cellular senescence and immune response in hepatocellular carcinoma progression." | Yan J | J Cell Mol Med | 2023 | not shown |
| 23 | 37062069 | "NSD3, a member of nuclear receptor-binding SET domain family, is a potential prognostic biomarker for pancreatic cancer." | Xiong Q | Cancer Med | 2023 | not shown |
| 24 | 36189577 | "The constitutional gain-of-function variant p.Glu1099Lys in NSD2 is associated with a novel syndrome." | Popp B | Clin Genet | 2023 | none |
| 25 | 39669601 | "Loss of function in NSD2 causes DNA methylation signature similar to that in Wolf-Hirschhorn syndrome." | Kawai T | Genet Med Open | 2024 | not shown |
| 26 | 28260054 | "Epigenetic activation of WHSC1 functions as an oncogene and is associated with poor prognosis in cervical cancer." | Yin Z | Oncol Rep | 2017 | not shown |
| 27 | 32314642 | "WHSC1 promotes wnt/β-catenin signaling in a FoxM1-dependent manner facilitating proliferation, invasion and…" | Zhang J | J Recept Signal Transduct Res | 2020 | not shown |
| 28 | 41758961 | "Study of NSD2 using a dTAG system reveals its molecular mechanism and oncogenic implications in t(4;14) multiple myeloma." | Wang Y | Blood | 2026 | not shown |
| 29 | 37351323 | "Case report: A de novo NSD2 truncating variant in a child with Rauch-Steindl syndrome." | Yang Q | Front Pediatr | 2023 | PMC10282739 |
| 30 | 35394699 | "Activating transcription factor 2 promotes the progression of hepatocellular carcinoma by inducing the activation of the…" | Bao ZM | Kaohsiung J Med Sci | 2022 | not shown |
| 31 | 19121287 | "MMSET is overexpressed in cancers: link with tumor aggressiveness." | Kassambara A | Biochem Biophys Res Commun | 2009 | not shown |
| 32 | 42505068 | "NSD2 Coordinates the Neurogenic-to-Gliogenic Transition via H3K36me2-Dependent Activation of the EGFR-ERK Pathway." | Chen H | Adv Sci (Weinh) | 2026 | PMC13403718 |
| 33 | 18182627 | "Identification of a novel proliferation-related protein, WHSC1 4a, in human gliomas." | Li J | Neuro Oncol | 2008 | not shown |
| 34 | 39406278 | "Histone methyltransferase WHSC1 cooperate with YBX1 promote glioblastoma progression via regulating PLK1 expression." | Lu S | Cell Signal | 2024 | not shown |
| 35 | 31171569 | "De novo loss-of-function variants in NSD2 (WHSC1) associate with a subset of Wolf-Hirschhorn syndrome." | Barrie ES | Cold Spring Harb Mol Case Stud | 2019 | not shown |
| 36 | 11549311 | "WHSC1L1, on human chromosome 8p11.2, closely resembles WHSC1 and maps to a duplicated region shared with 4p16.3." | Stec I | Genomics | 2001 | not shown |
| 37 | 38419783 | "Loss of NSD2 causes dysregulation of synaptic genes and altered H3K36 dimethylation in mice." | Kinoshita S | Front Genet | 2024 | PMC10899350 |
| 38 | 31563542 | "High yield recombinant expression and purification of oncogenic NSD1, NSD2, and NSD3 with human influenza hemagglutinin tag." | Shen Y | Protein Expr Purif | 2020 | not shown |

Model-extracted summary, results 39-75 (not verbatim; titles truncated by the summary):

| # | PMID | Title | First author | Journal | Year | PMCID |
|---|---|---|---|---|---|---|
| 39 | 42216445 | "Identification and Functional Analysis of a Novel NSD2 Missense Variant in a Patient With Rauch-Steindl Syndrome." | Xu S | Mol Genet Genomic Med | 2026 | PMC13238879 |
| 40 | 19483677 | "A histone H3 lysine 36 trimethyltransferase links Nkx2-5 to Wolf-Hirschhorn syndrome." | Nimura K | Nature | 2009 | not shown |
| 41 | 31092221 | "The histone methyltransferase WHSC1 is regulated by EZH2 and is important for ovarian clear cell carcinoma…" | Kojima M | BMC Cancer | 2019 | not shown |
| 42 | 29760529 | "De novo nonsense mutation in WHSC1 (NSD2) in patient with intellectual disability and dysmorphic features." | Lozier ER | J Hum Genet | 2018 | not shown |
| 43 | 29892088 | "De novo truncating variants in WHSC1 recapitulate the Wolf-Hirschhorn (4p16.3 microdeletion) syndrome phenotype." | Derar N | Genet Med | 2019 | not shown |
| 44 | 31382906 | "De novo truncating variant in NSD2gene leading to atypical Wolf-Hirschhorn syndrome phenotype." | Jiang Y | BMC Med Genet | 2019 | not shown |
| 45 | 42694379 | "Phenotypes of Hereditary Diseases Associated With Rauch-Steindl Syndrome." | Kong Y | Hum Mutat | 2026 | PMC13539205 |
| 46 | 11152655 | "A unique mRNA initiated within a middle intron of WHSC1/MMSET encodes a DNA binding protein that suppresses…" | Garlisi CG | Am J Respir Cell Mol Biol | 2001 | not shown |
| 47 | 11374904 | "NSD3, a new SET domain-containing gene, maps to 8p12 and is amplified in human breast cancer cell lines." | Angrand PO | Genomics | 2001 | not shown |
| 48 | 30430034 | "Prioritization of Candidate Genes for Congenital Diaphragmatic Hernia in a Critical Region on Chromosome 4p16…" | Callaway DA | J Pediatr Genet | 2018 | not shown |
| 49 | 19729912 | "Submicroscopic duplication of the Wolf-Hirschhorn critical region with a 4p terminal deletion." | Roselló M | Cytogenet Genome Res | 2009 | not shown |
| 50 | 21815251 | "A novel 4p16.3 microduplication distal to WHSC1 and WHSC2 characterized by oligonucleotide array with new…" | Cyr AB | Am J Med Genet A | 2011 | not shown |
| 51 | 25280969 | "WHSC1 promotes oncogenesis through regulation of NIMA-related kinase-7 in squamous cell carcinoma of the head and neck." | Saloura V | Mol Cancer Res | 2015 | not shown |
| 52 | 23241889 | "The histone methyltransferase MMSET regulates class switch recombination." | Pei H | J Immunol | 2013 | not shown |
| 53 | 33276791 | "The first familial NSD2 cases with a novel variant in a Chinese father and daughter with atypical WHS facial features…" | Hu X | BMC Med Genomics | 2020 | not shown |
| 54 | 12715353 | "[Genetic determination of Wolf-Hirschhorn syndrome ]" (Polish) | Gutmajster E | Wiad Lek | 2002 | not shown |
| 55 | 21788515 | "Wolf-Hirschhorn syndrome candidate 1 is involved in the cellular response to DNA damage." | Hajdu I | Proc Natl Acad Sci U S A | 2011 | not shown |
| 56 | 36589751 | "Genetically unresolved case of Rauch-Steindl syndrome diagnosed by its wolf-hirschhorn associated DNA methylation…" | McConkey H | Front Cell Dev Biol | 2022 | PMC9800036 |
| 57 | 41593547 | "A novel NSD2 pathogenic variant in a Chinese patient with Rauch-Steindl syndrome: a case report." | Zhu H | BMC Neurol | 2026 | PMC12918046 |
| 58 | 11252005 | "First known microdeletion within the Wolf-Hirschhorn syndrome critical region refines genotype-phenotype correlation." | Rauch A | Am J Med Genet | 2001 | not shown |
| 59 | 32416892 | "Wolf-Hirschhorn syndrome: Prenatal diagnosis and molecular cytogenetic characterization of a de novo distal deletion…" | Chen CP | Taiwan J Obstet Gynecol | 2020 | not shown |
| 60 | 20974671 | "The MMSET histone methyl transferase switches global histone methylation and alters gene expression in t(4;14)…" | Martinez-Garcia E | Blood | 2011 | not shown |
| 61 | 34428935 | "Wolf-Hirschhorn syndrome candidate 1 facilitates alveolar macrophage pyroptosis in sepsis-induced acute lung injury…" | Liu C | Innate Immun | 2021 | not shown |
| 62 | 23963300 | "Deletions involving genes WHSC1 and LETM1 may be necessary, but are not sufficient to cause Wolf-Hirschhorn Syndrome." | Andersen EF | Eur J Hum Genet | 2014 | not shown |
| 63 | 21150881 | "Clinical utility gene card for: Wolf-Hirschhorn (4p-) syndrome." | Battaglia A | Eur J Hum Genet | 2011 | not shown |
| 64 | 22028615 | "Histone lysine methyltransferase Wolf-Hirschhorn syndrome candidate 1 is involved in human carcinogenesis…" | Toyokawa G | Neoplasia | 2011 | not shown |
| 65 | 22438245 | "A microdeletion proximal of the critical deletion region is associated with mild Wolf-Hirschhorn syndrome." | Hannes F | Am J Med Genet A | 2012 | not shown |
| 66 | 23637096 | "109 kb deletion of chromosome 4p16.3 in a patient with mild phenotype of Wolf-Hirschhorn syndrome." | Okamoto N | Am J Med Genet A | 2013 | not shown |
| 67 | 39509040 | "A familial chromosome 4p16.3 terminal microdeletion that does not cause Wolf-Hirschhorn (4p-) syndrome." | Osundiji MA | Chromosome Res | 2024 | not shown |
| 68 | 18830230 | "Wolf-Hirschhorn syndrome facial dysmorphic features in a patient with a terminal 4p16.3 deletion telomeric to the…" | Engbers H | Eur J Hum Genet | 2009 | not shown |
| 69 | 20358621 | "Interstitial microdeletion of 4p16.3: contribution of WHSC1 haploinsufficiency to the pathogenesis of developmental…" | Izumi K | Am J Med Genet A | 2010 | not shown |
| 70 | 42754354 | "Rauch-Steindl syndrome: intrauterine phenotype and diagnostic utility of prenatal exome sequencing." | Rijo C | BMJ Case Rep | 2026 | none |
| 71 | 34906509 | "Correspondence on 'Loss-of-function and missense variants in NSD2 cause decreased methylation activity…'" | Cueto-González AM | Genet Med | 2022 | not shown |
| 72 | 23955539 | "Lung tumor-associated dendritic cell-derived resistin promoted cancer progression by increasing Wolf-Hirschhorn syndrome…" | Kuo CH | Carcinogenesis | 2013 | not shown |
| 73 | 43021144 | "A de novo NSD2 deletion in Rauch-Steindl syndrome with expanded orofacial manifestations: a case report." | Hu Y | BMC Pediatr | 2026 | PMC13756962 |
| 74 | 42221011 | "Case Report: A de novo NSD2 multiple exon deletion variant in a child with Rauch-Steindl syndrome." | Li C | Front Pediatr | 2026 | PMC13220774 |
| 75 | 15713198 | "Wolf-Hirschhorn syndrome--two case-study reports focusing particularly on long-term survival." | Lopes O | J Intellect Disabil Res | 2005 | not shown |

**Notes**
- PubMed's NSD2 query page gives no total count beyond "75 results" in its header. Its pager shows "Page 1 of 1", so the page should hold all results. Only items 1-38 were read in full text.
- Several PubMed titles in lists A and C were cut by the 125-character rule and are marked "…". The full titles are available on PubMed.
- Europe PMC's List B includes records that match the query only through full text. Some, such as the Rubinstein-Taybi and craniosynostosis papers, are not about Rauch-Steindl syndrome.
- Fetch failed: OMIM 619695 at https://omim.org/entry/619695, HTTP 403 Forbidden. Sending this URL again would fail the same way. OMIM content is not included.

Europe PMC's public API is reachable, so I'll take full text and abstracts from there.

# Rauch-Steindl Syndrome (RAUST): Disease Characteristics Report

Rauch-Steindl syndrome (MONDO:0859219, OMIM 619695) is an autosomal dominant neurodevelopmental and growth disorder. It is caused by heterozygous germline loss-of-function variants in ***NSD2*** (HGNC:12766; formerly *WHSC1*/*MMSET*) at 4p16.3. This report uses that MONDO/gene definition.

**Entities kept separate throughout**
- **Wolf-Hirschhorn syndrome (WHS)**, MONDO:0008684 (Wolf-Hirschhorn syndrome): the 4p16.3 contiguous-gene deletion.
- **The germline NSD2 p.Glu1099Lys gain-of-function (GoF) syndrome.**
- **Somatic NSD2 activation in cancer.**

**How to read the evidence**
- Sources were read through the Europe PMC API. Long papers were often truncated, with the remainder returned as a machine summary.
- **†** marks a value taken only from such a summary. Check these against the paper before curating them.
- Text in quotation marks was returned as verbatim source text. Many quotes are fragments, so confirm the exact string before using one as a `snippet`.
- The OMIM, Orphanet and GeneReviews web pages were blocked. Orphanet data come from the ORDO release in OLS.
- The published literature is about 40 individuals. Pooled reviews reuse the same patients, so their counts must not be added together.

---

## 1. Disease Information

**Overview.** The defining paper pooled 18 new and 10 published patients. It concluded that "NSD2 loss-of-function variants lead to a distinct, rather mild phenotype partially overlapping with WHS" and proposed the name (Zanoni 2021, primary cohort, [PMID:33941880](https://pubmed.ncbi.nlm.nih.gov/33941880/)). The core phenotype is mostly mild developmental delay, prenatal-onset growth restriction, low BMI, and facial features distinct from WHS.

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0859219 (Rauch-Steindl syndrome) | [OLS/Mondo](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0859219) |
| OMIM (phenotype / gene) | 619695 / 602952 | Mondo xref; [HGNC](https://rest.genenames.org/fetch/symbol/NSD2) |
| Orphanet | ORPHA:659642 | [OLS/ORDO](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http://www.orpha.net/ORDO/Orphanet_659642) |
| ICD-10 | Q87.0 (ORDO cross-reference) | OLS/ORDO |
| UMLS / MedGen / GARD | C5562061 / 1794271 / 0027076 | Mondo xrefs |
| ICD-11, MeSH | No specific code found; neither database was searched directly | – |

**Synonyms:** RAUST; NSD2-related syndrome (ORDO, MedGen).

**Evidence base:** Individually reported patients in case reports and small series, plus literature aggregation. I found no registry or EHR-derived cohort.

**Lump/split points for the curator**
- ClinGen's gene-disease validity assertion is **Definitive** (AD, 2 June 2021). It is filed under "syndromic intellectual disability" (MONDO:0000508), not under RAUST ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12766)).
- Early reports labelled NSD2-only patients as WHS. For example, two patients were described as "consistent with WHS" (Derar 2019, [PMID:29892088](https://pubmed.ncbi.nlm.nih.gov/29892088/)).
- Small interstitial 4p16.3 deletions that include *NSD2* plus neighbouring genes sit on the boundary between RAUST and WHS (§4).

---

## 2. Etiology

**Cause.** Heterozygous germline *NSD2* loss of function. ClinGen dosage sensitivity is haploinsufficiency score 3 (sufficient evidence) and triplosensitivity score 0, both dated 25 October 2023 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12766)). The same page lists pLI 1 and LOEUF 0.14 (gnomAD v4.0).

**Genetic risk factors**
- The only established risk factor is a pathogenic *NSD2* variant, either de novo or inherited from an affected parent.
- No susceptibility loci or validated modifier genes were found.
- Zanoni et al. considered possible second hits in individual patients. A 9p13.3 deletion in one patient could not be excluded as a modulator†.

**Environmental, protective and gene-environment factors**
- No supported environmental risk factor, protective factor or gene-environment interaction was found.
- One patient had documented prenatal alcohol exposure (McConkey 2022, [PMID:36589751](https://pubmed.ncbi.nlm.nih.gov/36589751/)). That is a potential diagnostic confounder, not evidence of causation.

---

## 3. Phenotypes

### Frequencies

Columns are three overlapping literature aggregations:
- **Zanoni 2021**: n=28, [PMID:33941880](https://pubmed.ncbi.nlm.nih.gov/33941880/). Percentages are verbatim, but most denominators are not stated.
- **Xu 2026**: up to 40 previously reported patients, [PMID:42216445](https://pubmed.ncbi.nlm.nih.gov/42216445/), Table 3.
- **Other**: as cited in the cell.

| Phenotype (HPO) | Zanoni | Xu | Other / notes |
|---|---|---|---|
| HP:0001263 (Global developmental delay) | core (>50%) | 93% (26/28)† with ID | Mostly mild |
| HP:0000750 (Delayed speech and language development) | core (>50%) | – | Speech-motor delay 27/32 (84%)†, Kong 2026 [PMID:42694379](https://pubmed.ncbi.nlm.nih.gov/42694379/) |
| HP:0001256 (Mild intellectual disability) | "commonly"; only 3 severe | – | ID 22/32 (69%)†, Kong 2026 |
| HP:0010864 (Severe intellectual disability) | 3 individuals | – | All three had truncating variants† |
| HP:0001511 (Fetal growth restriction) | core (>50%) | 84% (26/31)†, intrauterine/postnatal combined | All 6 fetuses in Kong 2026, by ascertainment |
| HP:0004322 (Short stature) | core (<5th centile) | – | Worse with truncating variants |
| HP:0000252 (Microcephaly) | core (<5th centile) | 63% (19/30) | Can be absent; one patient showed relative macrocephaly (Nishi 2024) |
| HP:0001508 (Failure to thrive) | core (>50%) | – | – |
| HP:0045082 (Decreased body mass index) | characteristic | – | BMI rises with age†; one child later became obese (Barrie 2019) |
| HP:0011968 (Feeding difficulties) | 52% | 60% (18/30)† | Neonatal or infantile onset |
| HP:0001252 (Hypotonia) | core (>50%) | 76% (22/29)† | – |
| Behavioural/psychological issues | 44% | – | All missense carriers vs 29% truncating/deletion, p=0.0031 |
| HP:0000729 (Autistic behavior) | 33% | – | 7/17† (Wiel 2022, [PMID:35550183](https://pubmed.ncbi.nlm.nih.gov/35550183/)) |
| HP:0000752 (Hyperactivity) | 22% | – | ADHD 6/17† (Wiel 2022) |
| HP:0000739 (Anxiety) | 15% | – | – |
| HP:0000718 (Aggressive behavior) | 11% | – | – |
| HP:0002019 (Constipation) | 26% (any GI 43%) | – | – |
| Skeletal/limb anomalies | 39% | 54% (13/24)† | Usually minor (e.g. clinodactyly) |
| HP:0002750 (Delayed skeletal maturation) | 6 individuals (22%) | – | Both Nishi patients |
| HP:0000164 (Abnormality of the dentition) | 32% | 50% (13/26) | Severe agenesis in one 17-year-old |
| Eye anomalies | 29%, no coloboma | 29% (6/21)† | Xu lists iris coloboma in 1/20†, which conflicts with Zanoni |
| Brain/spinal cord malformation | 5 individuals (18%) | 22% (5/23)† | Includes HP:0007099 (Chiari type I malformation) in one patient (Nishi 2024) |
| Heart defects | "minority" | 29% (8/28)† | HP:0001631 (Atrial septal defect) in one patient (Zhu 2026) |
| Genitourinary anomalies | uncommon | 24% (6/25)† | HP:0000089 (Renal hypoplasia) in 2 of 6 fetuses (Kong 2026) and one child (Barrie 2019) |
| HP:0001250 (Seizure) | 1 of the series | 11% (3/27)†, includes EEG abnormalities | Uncommon; see below |
| Hearing loss | uncommon | 10% (2/21)† | – |

### Facial features

- Zanoni et al. describe a triangular face, broad forehead, deep-set eyes, a thin elevated nasal bridge and a prominent cupid's bow, with a gestalt that changes with age.
- Xu et al. tabulate typical facial features in 79% (23/29), abnormal ears 59% (16/27), hypertelorism 44% (11/25) and high forehead 37% (10/27).
- HPO terms: HP:0000325 (Triangular face); HP:0000337 (Broad forehead); HP:0000490 (Deeply set eye); HP:0000316 (Hypertelorism); HP:0000348 (High forehead); HP:0000377 (Abnormal pinna morphology).
- The WHS "Greek warrior helmet" appearance is typically absent (Nishi 2024, [PMID:38353053](https://pubmed.ncbi.nlm.nih.gov/38353053/)).

### Less common or emerging features (single reports unless stated)

- **Epilepsy.** In Zanoni et al., seizures "were reported only in individual 10-I." In 2026, a girl with p.Gly713Arg had neonatal seizures and epilepsy diagnosed at 3 years (Xu 2026). Seizures are therefore uncommon rather than excluded.
- **Infections.** HP:0002205 (Recurrent respiratory infections).
  - A 16-month-old had six episodes of bronchopneumonia with normal immune studies (Zhu 2026, [PMID:41593547](https://pubmed.ncbi.nlm.nih.gov/41593547/)).
  - A 17-year-old had recurrent febrile respiratory infections and one episode of sepsis, with raised IgM (3.57 g/L) and a low CD4+ percentage (Hu Y 2026, [PMID:43021144](https://pubmed.ncbi.nlm.nih.gov/43021144/)).
  - Xu et al. tabulate antibody deficiency in 1/6†.
- **Formal autism diagnosis.** Zhu et al. claimed the "first reported case of a definitive ASD in RSS." An autism spectrum diagnosis had already been reported in 2019 (Barrie, Patient 3, [PMID:31171569](https://pubmed.ncbi.nlm.nih.gov/31171569/)), so I would not repeat the priority claim.
- **Renal function.** One child had bilateral renal hypoplasia with stage 2 chronic kidney disease (Barrie 2019). This child also carried unrelated variants of uncertain significance.

### Onset, severity and quality of life

- Onset is antenatal per Orphanet.
- Severity is mostly mild to moderate. The published descriptions suggest a non-progressive developmental course; this is my inference, because no natural history study exists.
- I found no study using EQ-5D, SF-36, PROMIS or another quality-of-life instrument.
- Adaptive scores of 55–58 were recorded in one 6-year-old (Li 2026, [PMID:42221011](https://pubmed.ncbi.nlm.nih.gov/42221011/)).

---

## 4. Genetic/Molecular Information

**Gene.** *NSD2*, HGNC:12766, NCBI Gene 7468, UniProt O96028, MANE Select NM_001042424.3 ([HGNC](https://rest.genenames.org/fetch/symbol/NSD2)). The protein has 1,365 residues, with PWWP, HMG-box, PHD, AWS, SET (1063–1180) and post-SET domains ([UniProt](https://rest.uniprot.org/uniprotkb/O96028.json)).

**Variant spectrum**
- Hu Y et al. (2026) count 43 reported variants: 29 truncating, 6 missense, 4 splice and 4 exon deletions.
- Xu et al. count 17 frameshift, 10 missense, 9 nonsense and 2 splice. The two reviews used different inclusion rules.
- A ClinVar query for *NSD2* plus "Rauch-Steindl" returned 116 records ([NCBI E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NSD2[gene]+AND+%22Rauch-Steindl%22&retmode=json)). I did not retrieve their classifications.
- All variants in the 18 new Zanoni patients were absent from gnomAD.

| Variant (as reported) | Type | Origin | Source |
|---|---|---|---|
| c.4028del, p.Pro1343Glnfs*49 | Frameshift, C-terminal, **recurrent** | De novo in Nishi patient 2 | Nishi 2024; McConkey 2022 (inheritance unknown); two Zanoni patients† |
| c.4029_4030insAA, p.Glu1344Lysfs*49 | Frameshift, C-terminal | De novo | Jiang 2019, [PMID:31382906](https://pubmed.ncbi.nlm.nih.gov/31382906/) |
| c.1676_1679del, p.Arg559Thrfs*38 | Frameshift, seen in two reports | De novo in Boczek | Boczek 2018, [PMID:30345613](https://pubmed.ncbi.nlm.nih.gov/30345613/); Kong 2026 |
| c.2470C>T, p.Arg824* | Nonsense, seen in two reports | De novo in Nishi patient 1 | Nishi 2024; Kong 2026 |
| c.3412C>T, p.Arg1138* | Nonsense | De novo | Lozier 2018, [PMID:29760529](https://pubmed.ncbi.nlm.nih.gov/29760529/) |
| c.1577dupG, p.Asn527Lysfs*14 | Frameshift | De novo in father, transmitted to daughter | Hu X 2020, [PMID:33276791](https://pubmed.ncbi.nlm.nih.gov/33276791/) |
| c.2721delT, p.Asn907Lysfs*5 | Frameshift | De novo | Yang 2023, [PMID:37351323](https://pubmed.ncbi.nlm.nih.gov/37351323/) |
| c.760+1G>C | Splice site | De novo | Rijo 2026, [PMID:42754354](https://pubmed.ncbi.nlm.nih.gov/42754354/) |
| c.2137G>C, p.Gly713Arg | Apparent missense that disrupts splicing | De novo | Xu 2026 |
| c.2714C>T, p.Pro905Leu | Missense (PWWP) | De novo | Kawai 2024, [PMID:39669601](https://pubmed.ncbi.nlm.nih.gov/39669601/) |
| Exons 12–14 deletion (~10.13 kb) | Intragenic deletion | Putatively de novo | Hu Y 2026 |
| Exons 6–22 deletion | Intragenic deletion | De novo | Li 2026 |

**Functional consequences**
- *Missense variants* (in vitro, Zanoni 2021): p.Ser1137Phe abolished methylation activity and failed to rescue H3K36me2. p.Lys1019Arg and p.Pro895Leu impaired it. p.Glu1091Lys had modest effects.
- p.Cys869Tyr showed **no measurable loss of activity**, so its pathogenicity rests on other evidence.
- *Splicing* (patient blood RNA, Xu 2026): p.Gly713Arg caused exon 11 skipping in 52.9% (18/34) of clones, against 0/36 in the mother. Exonic last-base substitutions therefore warrant RNA testing.
- *C-terminal truncations* fall after the SET domain, so the mechanism is not obvious from domain loss alone. Kong et al. nonetheless report them as disease-causing.
- Nonsense-mediated decay is usually predicted, not tested. Zanoni et al. state that "dominant negative effects cannot be excluded."

**Genotype-phenotype correlation**
- "Patients carrying missense variants were significantly taller and had more frequent behavioural/psychological issues compared to those harbouring truncating variants" (Zanoni 2021).
- Kong et al. associate N-terminal truncations with greater fetal growth impairment. The numbers are very small.
- Zanoni et al. caution that clinical severity "correlated only loosely" with measured enzymatic impairment.

**Gain of function is a different disease.** Germline p.Glu1099Lys was found de novo in two individuals with intellectual disability and a coarse/square facial gestalt. It is "associated with a novel phenotype different from WHS and Rauch-Steindl syndrome (RAUST)" (Popp 2023, [PMID:36189577](https://pubmed.ncbi.nlm.nih.gov/36189577/)). It should not be curated under RAUST.

**Chromosomal abnormalities (boundary cases)**
- A 109 kb 4p16.3 deletion including *WHSC1* caused growth retardation and microcephaly with a mild WHS phenotype (Okamoto 2013, [PMID:23637096](https://pubmed.ncbi.nlm.nih.gov/23637096/)).
- Three interstitial deletions of 68–166 kb support a "major role of NSD2 gene in the pathogenesis of the WHS main features" (Bernardini 2018, [PMID:30244530](https://pubmed.ncbi.nlm.nih.gov/30244530/)).
- A familial terminal 4p16.3 deletion that spares *WHSC1*, *WHSC2* and *LETM1* did not cause WHS (Osundiji 2024, [PMID:39509040](https://pubmed.ncbi.nlm.nih.gov/39509040/)).

**Epigenetic signature.** See §6 and §10.

**Somatic versus germline.** RAUST variants are germline. Somatic *NSD2* lesions in cancer are activating, such as t(4;14) in multiple myeloma ([UniProt](https://rest.uniprot.org/uniprotkb/O96028.json)) and p.Glu1099Lys in leukaemia (Popp 2023). The direction of effect is opposite.

---

## 5. Environmental Information

Not applicable as a cause. I found no toxin, lifestyle or infectious contributor. Infections in some patients are a possible consequence of the disorder, not a trigger.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A heterozygous germline *NSD2* variant** (truncating, splice, deletion or hypomorphic missense) *leads to* reduced functional NSD2. *Demonstrated* for tested missense variants in vitro (Zanoni 2021) and for p.Pro905Leu protein levels in mice (Kawai 2024). *Predicted* for most truncating variants.
2. **Reduced NSD2** *results in* less H3K36 dimethylation. *Demonstrated* in vitro (Zanoni 2021) and in knockout mouse brain (Kinoshita 2024, [PMID:38419783](https://pubmed.ncbi.nlm.nih.gov/38419783/)). *Not shown* directly in patient tissue in the text I could read.
3. **Altered H3K36me2** *leads to* a changed DNA methylation landscape. The signature is *demonstrated* in patients and mice (Kawai 2024). The molecular link is *inferred*: H3K36me2 recruits DNMT3A, but the cited experiment concerned NSD1 (Weinberg 2019, [PMID:31485078](https://pubmed.ncbi.nlm.nih.gov/31485078/)).
4. **Altered chromatin** *results in* developmental gene dysregulation. This is *demonstrated in mice*. The chain then branches:
   - **4a. Neuronal branch.** Dysregulated synaptic genes *lead to* developmental delay, intellectual disability and autistic features. The gene changes are demonstrated in knockout mice; the clinical link is *inferred*.
   - **4b. Glial branch.** Reduced EGFR-ERK activation *results in* impaired astrocyte production, and Nsd2-deficient mice show learning and memory deficits. Demonstrated in conditional-knockout mice (Chen H 2026, [PMID:42505068](https://pubmed.ncbi.nlm.nih.gov/42505068/)); relevance to heterozygous humans is *inferred*.
   - **4c. Midline/cardiac branch.** Loss of cooperation with Nkx2-5 *leads to* cardiovascular and midline defects. Demonstrated in mice, including a dosage effect (Nimura 2009, [PMID:19483677](https://pubmed.ncbi.nlm.nih.gov/19483677/)). Heart defects are only a minority finding in RAUST.
   - **4d. Growth/adipose branch.** Altered growth and adipogenic programmes *result in* prenatal-onset growth restriction and low BMI. Growth retardation is demonstrated in deficient mice. The PPARγ/adipose explanation for low BMI is a *hypothesis* from Zanoni et al.
   - **4e. Lymphoid branch.** Impaired B-cell development and class switching *may lead to* antibody abnormalities and infections. Demonstrated in B-cell models; *inferred and weakly supported* in RAUST.

### Supporting detail

- **Enzymatic activity.** UniProt describes H3K36 dimethylation as the likely physiological reaction and says NSD2 does not trimethylate. The earlier *Nature* paper described an H3K36me3-specific enzyme (Nimura 2009). I recommend curating H3K36me2 and noting the historical discrepancy.
- **Mouse brain profiling** (Kinoshita 2024, E15.5 knockout, bulk tissue):
  - H3K36me2 changed over 16.6% of the genome. Losses were mainly distal intergenic; gains were mainly at promoters and genic regions.
  - There were 321 differentially expressed genes. In males, 253 were down and 68 up, with synaptic transmission enriched among the downregulated set.
- **Transcription.** In Whsc1-/- mouse cells, interferon- or UV-triggered histone H3.3 deposition was absent. WHSC1 interacts with BRD4 and P-TEFb (Sarai 2013, [PMID:23921552](https://pubmed.ncbi.nlm.nih.gov/23921552/)).
- **DNA damage response.** WHSC1 "is required for the recruitment of 53BP1 to sites of DNA damage" (Hajdu 2011, [PMID:21788515](https://pubmed.ncbi.nlm.nih.gov/21788515/), cell work). I found no evidence of a clinical DNA-repair phenotype in RAUST.
- **Immune.**
  - MMSET knockdown impaired 53BP1 recruitment and class switch recombination (Pei 2013, [PMID:23241889](https://pubmed.ncbi.nlm.nih.gov/23241889/)).
  - Whsc1-deficient B cells show defects in lineage specification, fitness and proliferation. The authors propose a causal role in WHS immunodeficiency (Campos-Sanchez 2017, [PMID:28538178](https://pubmed.ncbi.nlm.nih.gov/28538178/)).
- **Why RAUST is milder than WHS.** "Full WHS phenotype likely arises from the cumulative effect of the combined haploinsufficiency of several causative genes" (Wiel 2022).
- **Metabolic changes, proteomics, metabolomics, lipidomics, single-cell and spatial data, CRISPR screens.** No RAUST-specific data found.

### Suggested ontology terms

- **GO function and process:** GO:0140954 (histone H3K36 dimethyltransferase activity); GO:0046975 (histone H3K36 methyltransferase activity); GO:0010468 (regulation of gene expression); GO:0007417 (central nervous system development); GO:0042063 (gliogenesis); GO:0007507 (heart development); GO:0006974 (DNA damage response); GO:0045190 (isotype switching).
- **CL:** CL:0000540 (neuron); CL:0000127 (astrocyte); CL:0011020 (neural progenitor cell); CL:0000746 (cardiac muscle cell); CL:0000236 (B cell). All are inferred from model systems, not from patient tissue.
- **CHEBI:** CHEBI:15414 (S-adenosyl-L-methionine), the expected methyl donor for this enzyme class. This is general biochemistry, not a claim from a RAUST source.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary | UBERON:0000955 (brain); UBERON:0001456 (face); whole-body growth |
| Secondary, variable | UBERON:0001434 (skeletal system); UBERON:0000948 (heart); teeth; gastrointestinal tract; eye; kidney |
| Tissue | UBERON:0000956 (cerebral cortex), slightly thinner in knockout mice (Kinoshita 2024) |
| Subcellular | GO:0005634 (nucleus); GO:0000785 (chromatin) |

- **Imaging.** Brain MRI is often normal (Yang 2023, Zhu 2026, Li 2026, Hu Y 2026). Reported exceptions are Chiari I with white-matter T2 signal change (Nishi 2024) and a 4 mm subependymal heterotopia (Barrie 2019).
- **Lateralisation.** No consistent asymmetry. Renal hypoplasia has been bilateral where reported.

---

## 8. Temporal Development

- **Onset:** congenital, with an antenatal growth phenotype. In Kong et al., fetal growth restriction was diagnosed at 20.6 ± 2.8 weeks.
- **Infancy:** feeding difficulty, poor weight gain, hypotonia.
- **Early childhood:** motor and especially speech delay. Reported walking ages include 18, 20, 24 and 28 months.
- **Later childhood:** persistent short stature and low weight, with learning and behavioural difficulties. One child's developmental quotient rose from 53 to 72 between 17 and 31 months during rehabilitation (Zhu 2026, uncontrolled).
- **Adulthood:** very sparse data. An affected father had a height of 167 cm (−0.95 SD) with intellectual disability (Hu X 2020).
- **Course:** chronic and lifelong. No formal staging, remission pattern or proven critical window exists.

---

## 9. Inheritance and Population

- **Prevalence:** <1/1,000,000, with 28 cases/families listed (Orphanet via [ORDO](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http://www.orpha.net/ORDO/Orphanet_659642)). Zhu et al. (2026) state "only 41 individuals have been reported." Under-ascertainment is likely (my inference). No incidence estimate was found.
- **Inheritance:** autosomal dominant.
- **Origin of variants:** 75% de novo, 14% inherited from an affected parent and 11% undetermined (Zanoni 2021, n=28). A later review found "87.5% (28/32) are de novo" (Yang 2023).
- **Penetrance:** appears high, since transmitting parents were reported as affected. No formal estimate exists, and no confirmed unaffected carrier was found in the text I read.
- **Expressivity:** variable, including within families. Zanoni's Family 6 had seven clinically similar affected members, four of them molecularly confirmed. In Hu X et al. the father was near average height while the daughter was short.
- **Germline mosaicism:** no documented case found. Zhu et al. could not exclude mosaicism in their family.
- **Anticipation, founder effects, consanguinity, carrier frequency:** no evidence, or not applicable to this dominant, mostly de novo disorder.
- **Sex:** 18 male, 10 female (Zanoni); 19 male, 11 female, 10 unknown (Xu). A real sex bias cannot be inferred from these numbers.
- **Geography:** no population enrichment shown. Many recent reports are from China, which probably reflects ascertainment (my inference).

---

## 10. Diagnostics

**When to suspect:** prenatal-onset growth restriction, low BMI, feeding difficulty, small head and mild developmental or speech delay, **without** the classic WHS face, seizures or clefts. No formal diagnostic criteria exist.

**Genetic testing (suggested approach; my synthesis, not a guideline)**
1. NCIT:C101295 (Whole Exome Sequencing) or genome sequencing, preferably as a trio.
2. **Exon-level copy-number analysis.** Intragenic deletions were found by exome-based CNV calling in two 2026 cases (Hu Y; Li).
3. **Chromosomal microarray** to detect 4p16.3 deletions and separate WHS. A normal array does not exclude RAUST; both Nishi patients had normal arrays.
4. **RNA analysis** for splice-region and exon-boundary variants (Xu 2026).
5. **Reanalysis of negative exomes** plus DNA methylation testing.

**DNA methylation episignature**
- An unsolved patient showed "an episignature consistent with WHS." Reanalysis then found c.4028del in *NSD2* (McConkey 2022).
- Kawai et al. selected 280 probes from WHS patients. All three undiagnosed cases with *NSD2* variants classified with WHS (support vector machine scores >0.9).
- **Implication:** the signature supports NSD2 loss of function but does not by itself separate RAUST from WHS. Copy-number testing is needed for that.

**Prenatal**
- Rijo et al. (2026) reported severe microcephaly, growth restriction and temporal polar cysts at 24 weeks, with normal microarray. Trio exome sequencing made the diagnosis.
- Kong et al. (2026) add bilateral renal hypoplasia as a prenatal sign.

**Laboratory, imaging and electrophysiology**
- There is no diagnostic blood biomarker. Growth hormone testing was normal in the patients where I found it reported (Nishi patient 1; Zhu; Hu X, stimulated peak 10.02 ng/ml).
- EEG may be abnormal without clinical seizures (Nishi 2024).

**Differential diagnosis**

| Condition | Distinguishing points |
|---|---|
| MONDO:0008684 (Wolf-Hirschhorn syndrome) | 4p16.3 deletion; seizures, clefts, coloboma, "Greek helmet" face; ID severe in 76% of the comparison series |
| NSD2 p.Glu1099Lys GoF syndrome | Specific variant; coarse/square face (Popp 2023) |
| MONDO:0008394 (Silver-Russell syndrome) | Overlapping prenatal growth restriction and feeding difficulty. This is my suggestion, not drawn from a retrieved RAUST source |

**Screening:** no newborn or population screening found. Parental testing is appropriate once a variant is identified.

---

## 11. Outcome/Prognosis

- **Survival and life expectancy:** no data. I found no report of death attributed to RAUST in the reviewed text. Follow-up is short and adults are few, so this should not be read as normal life expectancy. Five of the six pregnancies in Kong et al. were terminated.
- **Function:** most have mild intellectual disability. Reported full-scale IQs include 65 (Hu Y 2026), 75 (Hu X 2020) and 85 (Yang 2023).
- **Complications reported:** undernutrition, recurrent infections, dental disease, and rarely epilepsy or chronic kidney disease.
- **Prognostic factors:** truncating variants associate with shorter stature and missense variants with behavioural problems (Zanoni 2021). No prognostic biomarker is validated.

**Tumour risk (germline)**
- I found **no report of childhood malignancy in a patient with RAUST** and no RAUST tumour-surveillance recommendation. This was a limited search, and about 40 patients is too few to exclude a modest risk.
- The WHS signal comes from case reports of patients with larger deletions:
  - Hepatic malignancy with a 9.8 Mb terminal deletion ([PMID:28266898](https://pubmed.ncbi.nlm.nih.gov/28266898/)).
  - Myelodysplastic syndrome in two girls ([PMID:12749063](https://pubmed.ncbi.nlm.nih.gov/12749063/)).
- Homozygous *whsc1*-null zebrafish developed swim bladder tumours ([PMID:28654864](https://pubmed.ncbi.nlm.nih.gov/28654864/)). This does not model human haploinsufficiency.
- I would not transfer WHS tumour associations to a RAUST entry on this evidence.

---

## 12. Treatment

There is no disease-modifying therapy. Care is supportive, and no management guideline was found.

**Growth hormone, NCIT:C837 (Somatropin)**
- **Best evidence is a single patient** (Hu X 2020). Treatment began at 5 years 2 months at 0.15–0.17 IU/kg/day and continued for 7.5 years.
- Height SDS improved from −2.25 to −0.03. Height velocity rose from 5.52 to 12.5 cm in the first year. "No obvious negative effects were observed."
- Li et al. (2026) note that "Three cases received growth hormone treatment," with slight gains described.
- **Contrasting opinion:** Barrie et al. wrote of their Patient 1 that "he will not likely benefit from growth hormone treatment or attempts to increase his caloric load."
- Efficacy is unproven, with no controlled data. Being born small for gestational age was the stated indication in Nishi patient 2.

**Supportive care (inferred from the phenotype unless cited)**

| Need | Intervention |
|---|---|
| Feeding, low weight | NCIT:C15433 (Nutritional Support); NCIT:C52006 (Gastrostomy) only if clinically required, with no RAUST outcome data |
| Motor delay, hypotonia | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Speech delay | Speech and language therapy (no exact NCIT term confirmed) |
| Learning, autism | NCIT:C159269 (Special Education) |
| Epilepsy | Standard treatment; levetiracetam was used in one patient (Xu 2026) |
| Dental, eye, cryptorchidism, strabismus | Specialist referral; orchidopexy (Nishi 2024) and strabismus surgery (McConkey 2022) are reported |

**Baseline evaluation to consider (my suggestion, not a guideline):** echocardiogram, renal ultrasound, eye, hearing and dental review, and developmental and autism assessment. Immunoglobulins are reasonable if infections recur.

**Experimental therapy**
- ClinicalTrials.gov returned **no studies** for "Rauch-Steindl" ([query](https://clinicaltrials.gov/api/v2/studies?query.term=Rauch-Steindl)).
- The two *NSD2* trials are in cancer: NCT07103018 (KTX-2001, prostate cancer) and NCT05651932 (an MMSET inhibitor, multiple myeloma).
- Inhibiting NSD2 would be expected to worsen a loss-of-function disorder (inference), so these should not be listed as RAUST treatments.
- I found no gene, cell or RNA therapy programme and no relevant pharmacogenomic data.

---

## 13. Prevention

- **Primary prevention:** not possible for de novo variants.
- **NCIT:C15240 (Genetic Counseling):**
  - An affected individual has a 50% transmission risk per pregnancy (standard dominant inheritance).
  - For apparently de novo cases, recurrence risk is low but not zero because of possible parental germline mosaicism. No RAUST-specific figure exists.
  - Parents should be examined as well as tested, since mildly affected transmitting parents occur.
- **Reproductive options:** prenatal or preimplantation testing once the familial variant is known. Prenatal exome diagnosis has been achieved (Rijo 2026; Kong 2026).
- **Secondary and tertiary prevention:** early developmental intervention, nutritional monitoring and dental care, by extrapolation from general practice.
- **Immunisation:** no RAUST-specific guidance found.
- **Environmental, behavioural and public health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologue:** mouse *Nsd2*, NCBI Gene 107823, MGI:1276574, NCBITaxon:10090 (Mus musculus) ([MGI](https://www.informatics.jax.org/marker/MGI:1276574)). A zebrafish homologue has been characterised in NCBITaxon:7955 (Danio rerio) (Yamada-Okabe 2010, [PMID:20946879](https://pubmed.ncbi.nlm.nih.gov/20946879/)).
- **Naturally occurring disease:** none encountered. OMIA was not searched directly, so this is not a confirmed absence.
- **Conservation:** growth and neural or cardiac roles recur in mouse and zebrafish models.
- **Transmission:** not applicable.

---

## 15. Model Organisms

| Model | Key findings | Relevance and limits |
|---|---|---|
| *Whsc1*-deficient mouse (Nimura 2009) | "growth retardation and various WHS-like midline defects"; haploinsufficiency effects "were increased in Nkx2-5 heterozygous mutant hearts" | The only retrieved mouse study with an explicit haploinsufficiency effect; framed as a WHS model |
| Homozygous null mouse (MGI summary) | "reduced fetal size, failed sternum ossification, cleft palate, atrial and ventricular septal defects, stunted growth and postnatal death" | Far more severe than human RAUST |
| Full coding-sequence *Nsd2* knockout (Kinoshita 2024) | Low body weight, death "within 1 day of birth", reduced brain H3K36me2, synaptic gene dysregulation | Zygosity not stated in the text read; embryonic bulk tissue; no behaviour data |
| p.Pro905Leu knock-in mouse (Kawai 2024) | Reduced Nsd2 protein, altered H3K36me2, DNA methylation changes shared with knockout | Carries a patient missense variant; the closest genetic match |
| Conditional cortical knockout (Chen H 2026) | Impaired astrocyte production; learning and memory deficits | Conditional loss exceeds human haploinsufficiency |
| Zebrafish morpholino (Yamada-Okabe 2010) | Disturbed early embryogenesis | Knockdown specificity limits |
| Zebrafish *whsc1*-/- (Yu 2017) | Reduced H3K36 di-/trimethylation, growth retardation, neural defects, heart failure, swim bladder tumours | Homozygous null |
| Patient-derived iPSCs (Kawai 2024) | Used to test loss of function | Few lines |
| HEK293T and NSD2-depleted HT1080 cells (Zanoni 2021) | Quantified missense effects on H3K36me2 | Not developmental cells |

**Main gap.** I found no detailed behavioural or growth study of **heterozygous** *Nsd2* mice, which would be the best genetic match to patients. MGI lists mouse models for WHS but not for RAUST.

---

## Priority gaps and curation cautions

1. **Verify † values** against Xu 2026 Table 3, Kong 2026 and Wiel 2022 before entering frequencies. Use one denominator source per phenotype.
2. **Do not merge** the GoF syndrome or WHS-only features (common seizures, clefts, coloboma, "Greek helmet" face, tumour reports) into RAUST.
3. **Seizures:** record as uncommon, not absent.
4. **Immune phenotype:** mechanistically plausible but clinically thin.
5. **Missing entirely:** natural history, adult outcomes, quality of life, controlled treatment data and penetrance estimates.
6. **Not reviewed:** full OMIM text, individual ClinVar classifications, and the 2022 correspondence on the Zanoni paper ([PMID:34906509](https://pubmed.ncbi.nlm.nih.gov/34906509/)), which has no abstract. PubMed marks the WHS GeneReviews chapter as "RETIRED CHAPTER, FOR HISTORICAL REFERENCE ONLY" ([PMID:20301362](https://pubmed.ncbi.nlm.nih.gov/20301362/)).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 73 |
| Resolved | 71 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 71 |
| On topic | 47 |
| Off topic | 2 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:38419783` (3 mentions) - Identifier did not resolve to a record
- `PMC:PMC11896904` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC12973872` (1 mention) - Clinical Implications and Limitations of Noninvasive Prenatal Testing for Detecting Fetal Copy Number Variations: A Multicenter Study in Shaanxi Province, China.
  - shared terms: none
- `PMC:PMC12133960` (1 mention) - Chromatin modifiers in neurodevelopment.
  - shared terms: function, disease

Weighed against this report's own most characteristic terms: `patient`, `variant`, `nsd2`, `growth`, `zanoni`, `found`, `gene`, `raust`, `whs`, `deletion`, `developmental`, `phenotype`, `syndrome`, `individual`, `kong`, `loss`, `function`, `low`, `nishi`, `disease`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 48 |
| Terms named correctly | 48 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:659642` (1 mention), reported as "Orphanet"
- `MGI:1276574` (3 mentions)

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001256` (1 mention)
- `HP:0000252` (1 mention)
- `HP:0002205` (1 mention)
- `GO:0140954` (1 mention)
- `GO:0006974` (1 mention)
- `CL:0011020` (1 mention)
- `NCIT:C15302` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0011968` (1 mention)
- `HP:0000337` (1 mention)
- `UBERON:0001434` (1 mention)
- `GO:0000785` (1 mention)
- `MONDO:0008394` (1 mention)
- `NCIT:C15433` (1 mention)

57 of 67 terms resolved to a current term; the rest could not be looked up either way.