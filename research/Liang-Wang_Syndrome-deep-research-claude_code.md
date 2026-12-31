---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T09:46:56.839851'
end_time: '2026-12-31T09:54:11.646031'
duration_seconds: 434.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Liang-Wang Syndrome
  mondo_id: MONDO:0032886
  category: Mendelian
  causal_genes: KCNMA1
  omim_id: OMIM:618729
  synonyms: LIWAS; KCNMA1-related multiple malformation syndrome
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
  web_search_requests: 5
  num_turns: 18
  total_cost_usd: 1.3139083900000004
  session_id: c39d0d63-eeba-4284-b890-35d7d01c2036
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 155
  retrieval_calls: 153
  assistant_text_blocks: 2
citation_count: 5
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 2
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:31152168
  - DOI:10.1093/hmg/ddz117
  - PMC:PMC6735855
  relevance_assessed: 17
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 91
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 81
  labels_matching: 81
  not_configured: 1
  not_configured_terms:
  - ORPHA:664438
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Liang-Wang Syndrome
- **MONDO ID:** MONDO:0032886 (if available)
- **Causal gene(s):** KCNMA1
- **OMIM:** OMIM:618729
- **Synonyms:** LIWAS; KCNMA1-related multiple malformation syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Liang-Wang Syndrome** covering all of the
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

Status: I've fetched the core papers (Liang 2019, Geng 2023, Liang 2022, MedGen). Next I'm getting PubMed abstracts for follow-up case reports and model data.

# Liang-Wang Syndrome (LIWAS; MONDO:0032886; OMIM #618729): Research Report

**Scope and interpretation.** This report covers **Liang-Wang syndrome**, MONDO:0032886 (Liang-Wang syndrome), OMIM #618729. It is caused by heterozygous, mostly de novo variants in **KCNMA1**, HGNC:6284. KCNMA1 encodes the pore-forming α subunit of the large-conductance Ca²⁺- and voltage-activated K⁺ (BK) channel. The "core" form of the syndrome is a polymalformation phenotype tied to the recurrent variant **c.1123G>A, p.(Gly375Arg)** (NM_002247.3). OMIM and the Wang group also file a wider set of loss-of-function (LOF) KCNMA1 variants under the same name; their phenotypes are mainly neurodevelopmental. Both groups are covered below and kept apart.

**Retrieval limits.**
- OMIM returned HTTP 403, so the OMIM clinical synopsis was read only as mirrored by NCBI MedGen.
- PubMed pages were blocked by a cookie gate. Abstracts came from the Europe PMC API instead.
- Several full texts were read only in part, as noted where relevant.
- Short verbatim quotes are given where they were retrieved.

---

## 1. Disease information

**Overview.** MedGen, summarising OMIM, describes LIWAS as a "polymalformation syndrome apparent from birth" with large variability in phenotype and severity. All patients have some degree of neurologic dysfunction ([MedGen C5231479](https://www.ncbi.nlm.nih.gov/medgen/C5231479)).
- **Most severely affected:** severe global developmental delay, impaired intellectual development, poor or absent speech, marked craniofacial dysmorphism, and visceral and connective-tissue abnormalities of bones and vessels.
- **Least severely affected:** no seizures, significant dysmorphism or visceral involvement; instead speech delay, strabismus and/or ataxia.
- **Brain imaging:** abnormal in about half of patients (cerebral and cerebellar atrophy, thin corpus callosum) and normal in the other half (summary by Liang et al., 2019).

**Origin of the name.** The original paper reported that patients with the recurrent de novo p.(Gly375Arg) variant had "a novel syndromic neurodevelopmental disorder associated with severe developmental delay" with visceral and cardiac malformations. It concluded that "LoF KCNMA1 variants cause a new syndrome distinctly different from gain-of-function variants in the same gene" (Liang et al., *Hum Mol Genet* 2019;28(17):2937–2951, **PMID 31152168**, DOI 10.1093/hmg/ddz117, [PMC6735855](https://pmc.ncbi.nlm.nih.gov/articles/PMC6735855)). OMIM named the syndrome on 7 January 2020 (search-result summary of the Leiden thesis record, [Leiden repository](https://scholarlypublications.universiteitleiden.nl/handle/1887/3561450)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0032886 (Liang-Wang syndrome), confirmed via OLS |
| OMIM (phenotype) | #618729 |
| OMIM (gene) | *600150 (KCNMA1), per MedGen |
| Orphanet | ORPHA:664438, per MedGen |
| MedGen / UMLS | UID 1684847 / C5231479 |
| GARD | 27058 |
| LOVD disease | 06100 ([LOVD](https://databases.lovd.nl/shared/diseases/06100)) |
| ICD-10 / ICD-11 / MeSH | No specific code or descriptor was retrieved. None appears on MedGen. |
| Gene | KCNMA1, HGNC:6284 ("potassium calcium-activated channel subfamily M alpha 1"); NCBI Gene 3778; 10q22.3 |

**Synonyms:** Liang-Wang syndrome; LIWAS; KCNMA1-related multiple malformation syndrome (synonym as supplied in the request).

**Data source type.** All knowledge comes from individual case reports and small case series (human clinical data), plus in-vitro electrophysiology. There are no registries, EHR cohorts or natural-history studies.

---

## 2. Etiology

**Causal factors.** The disease is genetic and monogenic. Heterozygous germline KCNMA1 variants, nearly always de novo, change BK channel function.
- **Recurrent variant p.(Gly375Arg):** found de novo in three unrelated families in the index paper (PMID 31152168). It has since been reported in further patients:
  - A newborn with neonatal diabetes (Mameli et al., *Curr Issues Mol Biol* 2021, **PMID 34563042**, PMC8928946).
  - An 8-year-old boy with severe aortic dilatation, facial dysmorphism and overgrowth at birth (Rodrigues Bento et al., *Mol Genet Genomic Med* 2021, **PMID 34499417**).
- **Other variants the Wang group calls LIWAS-associated (all LOF):**
  - p.(Ala172Thr) and p.(Ala314Thr) (Liang et al., *Acta Physiol* 2022, **PMID 35156297**: "Our findings identified two new loss-of-function mutations of KCNMA1 associated with Liang-Wang syndrome").
  - p.W268R, p.M578T and p.A664T (Zhang et al., *J Biol Chem* 2026, **PMID 42874923**: "The three variants act by a loss-of-function mechanism (LOF)").

**Genetic risk factors.** The only established risk factor is carrying a pathogenic KCNMA1 variant. No susceptibility loci or GWAS associations specific to LIWAS were found.

**Environmental risk factors, protective factors and gene–environment interactions.** None reported. Parents in the index series were non-consanguineous (PMID 31152168), as were the parents of the Mameli case (PMID 34563042). Parental age, exposures and protective alleles have not been studied. There are no CTD or GxE data specific to this disease.

---

## 3. Phenotypes

**Sources and denominators.** Frequencies are counted from the individually described p.(Gly375Arg) carriers:
- Liang 2019: P1–P3 (PMID 31152168).
- Mameli 2021: one infant (PMID 34563042).
- Rodrigues Bento 2021: one boy, abstract only (PMID 34499417).

The total is n = 5, and the denominators differ by feature. HPO terms were checked in OLS. MedGen's HPO-derived feature list for OMIM 618729 includes macrostomia, diastema, downturned mouth corners, downslanting palpebral fissures, enlarged tongue, everted lower lip, gingival enlargement, thin upper lip, wide nasal bridge, hypertelorism, megalocornea, nystagmus, strabismus, synophrys, axial hypotonia, laryngomalacia, ataxia, cerebellar and cerebral atrophy, speech delay, dystonia, absence seizures and status epilepticus ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5231479)).

### 3a. Gly375Arg core phenotype (congenital onset; severe; mostly static malformations with progressive connective-tissue and gingival features)

| Phenotype | HPO | Frequency | Notes / source |
|---|---|---|---|
| Severe global developmental delay | HP:0001263 (Global developmental delay) | 3/3 (Liang) | Sitting unstable at 3 y 4 m (P1); sitting at 2.5 y and not walking (P3) |
| Intellectual disability | HP:0001249 (Intellectual disability) | 2/2 assessable | P2, P3 |
| Axial hypotonia | HP:0008936 (Axial hypotonia) | 3/3 | Severe in P2 and P3. Mameli infant: hypotonia and poor spontaneous movement |
| Speech delay / few words | HP:0000750 (Delayed speech and language development) | 2/2 assessable | |
| Hypertelorism | HP:0000316 (Hypertelorism) | 4/4 | Liang P1–3 and Mameli |
| Downslanting palpebral fissures | HP:0000494 (Downslanted palpebral fissures) | 3/3 | |
| Broad nasal root | HP:0000431 (Wide nasal bridge) | 3/3 | |
| Thin upper lip | HP:0000219 (Thin upper lip vermilion) | 3/3 | |
| Wide mouth | HP:0000154 (Wide mouth) | 2/3 | |
| Everted lower lip | HP:0000232 (Everted lower lip vermilion) | 3/3 | |
| Downturned mouth corners | HP:0002714 (Downturned corners of mouth) | 1/3 | |
| Synophrys | HP:0000664 (Synophrys) | 1/3 | |
| Gingival hypertrophy (progressive) | HP:0000212 (Gingival overgrowth) | 3/3 (Liang) | "Massive progressive" in P2. P3 needed four reduction surgeries |
| Macroglossia | HP:0000158 (Macroglossia) | 2/3 | Two-lobed tongue in P1 |
| Diastema | HP:0000699 (Diastema) | 1/3 | |
| Aortic root dilatation | HP:0002616 (Aortic root aneurysm); the label match is inexact, broad synonym "aortic root dilatation" | 4/4 assessed beyond infancy | Severe, moderate and mild in P1–P3; ascending aorta 38–39 mm at 26 y in P2. Rodrigues Bento: "confirms the specific association of the p.Gly375Arg variant with early onset aortic root dilatation" |
| Tortuosity / ectasia of large and medium arteries | HP:0005116 (Arterial tortuosity) | 2/3 (P1, P2) | Imaging |
| Patent ductus arteriosus | HP:0001643 (Patent ductus arteriosus) | 2/4 | P2; Mameli infant (large PDA with pulmonary hypertension) |
| Omphalocele | HP:0001539 (Omphalocele) | 1/3 | P1 |
| Megabladder / megacystis | HP:0000021 (Megacystis) | 2/3 | P1; P3 (prenatal megacystis, chronic retention) |
| Intestinal malrotation | HP:0002566 (Intestinal malrotation) | 2/4 | P2; Mameli (complete malrotation) |
| Intestinal atresia | HP:0011100 (Intestinal atresia) | 1/3 | P2 |
| Intestinal pseudo-obstruction / dysmotility | HP:0004389 (Intestinal pseudo-obstruction) | 2/3 | P2; P3 (abnormal bowel motility) |
| Umbilical hernia | HP:0001537 (Umbilical hernia) | 1/3 | |
| Neonatal diabetes | HP:0000857 (Neonatal insulin-dependent diabetes mellitus) | 2/4 | Liang P1; Mameli. Mameli: "ND occurred in only 1 of the 3 LIWAS patients" previously reported |
| Generalised bone thickening / sclerosis / dysplasia | HP:0005789 (Generalized osteosclerosis) | 2/3 | P1, P2. Also kyphosis HP:0002808 (Kyphosis) in P1; vertebral collapses and mandibular exostosis in P2 |
| Joint hyperlaxity (fingers) | HP:0001382 (Joint hypermobility) | 1/3 | P2 |
| Absence epilepsy | HP:0002121 (Generalized non-motor (absence) seizure) | 2/3 | P2 on valproate, P3 on lamotrigine. P1 seizure status differs between the paper's text and its table |
| Strabismus / nystagmus | HP:0000486 (Strabismus); HP:0000639 (Nystagmus) | 1/3 | P1 (vertical nystagmus) |
| Megalocornea | HP:0000485 (Megalocornea) | 1/3 | P2 |
| Laryngomalacia | HP:0001601 (Laryngomalacia) | 1/3 | Severe in P1; contributed to death |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | 1/3 | |
| Hepatomegaly / splenomegaly | HP:0002240 (Hepatomegaly); HP:0001744 (Splenomegaly) | 1/3 | P2 (liver 20 cm, spleen 17 cm) |
| Recurrent UTIs / pyelonephritis | HP:0000010 (Recurrent urinary tract infections) | 2/3 | Probably secondary to bladder dysfunction (inferred) |
| Clitoral hypertrophy | HP:0008665 (Clitoral hypertrophy) | 2/3 females | P2; Mameli (prenatal) |
| Hirsutism | HP:0001007 (Hirsutism) | 1/3 | Mild, P1 |
| Cerebral / cerebellar atrophy | HP:0002059 (Cerebral atrophy); HP:0001272 (Cerebellar atrophy) | 1/4 imaged | Mild in P2. MRI normal in P1, P3 and Mameli |
| Overgrowth at birth | Not mapped | Birth weight at the 98th and 93rd centiles in P1 and P3; overgrowth at birth in the Rodrigues Bento case | |

Further features seen in single cases:
- Mameli infant: prenatal polyhydramnios, bilateral hydronephrosis and microphthalmia; microcephaly; prepyloric antral membrane; urogenital sinus.
- Liang P1: frontal haemangioma.

### 3b. Neurodevelopmental phenotype of other LIWAS-labelled LOF variants

- **A172T:** developmental delay, cognitive impairment, ataxia.
- **A314T:** developmental delay, intellectual disability, cognitive impairment, mild ataxia, generalised epilepsy (PMID 35156297).
- **W268R:** developmental delay, seizures, hypotonia, abnormal MRI, nasogastric feeding.
- **M578T:** global developmental delay, intellectual disability, seizures, obesity.
- **A664T:** developmental delay (PMID 42874923).

None of these patients was described as having the visceral or connective-tissue malformations seen with Gly375Arg. The Miller review notes that "Neurodevelopmental and structural brain abnormalities were prevalent in patients with LOF mutations" (Miller et al., *Channels* 2021, **PMID 34224328**). Other HPO terms that apply here: HP:0001251 (Ataxia), HP:0001332 (Dystonia), HP:0002133 (Status epilepticus), HP:0033725 (Thin corpus callosum).

**Quality of life.** No EQ-5D, SF-36 or disease-specific quality-of-life data exist. The impact can be inferred from case reports only: non-ambulation, minimal speech, repeated gum surgery, gastrointestinal and bladder dysfunction, and life-threatening airway and cardiac complications.

---

## 4. Genetic / molecular information

**Causal gene.** KCNMA1, HGNC:6284, OMIM *600150, 10q22.3.

**Key variant: NM_002247.3 c.1123G>A, p.(Gly375Arg)**
- **ClinVar:** VCV000521128 ("NM_001161352.2(KCNMA1):c.1123G>A (p.Gly375Arg)"), classified **Pathogenic/Likely pathogenic**, "criteria provided, multiple submitters, no conflicts". GRCh38 chr10:77110181 C>T.
  - Conditions listed: Liang-Wang syndrome; generalized epilepsy-paroxysmal dyskinesia syndrome; KCNMA1-related disorder.
  - Isoform aliases include **G356R**, G321R and G195R ([ClinVar via E-utilities](https://www.ncbi.nlm.nih.gov/clinvar/variation/521128/)).
  - Caution: "G356R" in some papers, such as the Mameli abstract, may be the same residue under another isoform's numbering. Liang 2019 separately reports a different p.(Gly356Arg) in patient P5 (inference from the ClinVar alias; not resolved in the sources).
- **Population frequency:** absent from gnomAD (PMID 31152168).
- **Type:** missense, germline, de novo.

**Other LIWAS-associated variants**

| Variant | Type | Origin | Functional effect | Source |
|---|---|---|---|---|
| p.(Ser351Tyr) | missense | de novo | abolished current | PMID 31152168 |
| p.(Gly356Arg) | missense | de novo | abolished current | PMID 31152168 |
| p.(Cys413Tyr) + p.(Asn449fs) | missense + frameshift | compound heterozygous, not de novo | reduced current with positive G-V shift; abolished current | PMID 31152168 |
| p.(Ile663Val) | missense | de novo | abolished current | PMID 31152168 |
| p.(Pro805Leu) | missense | de novo | reduced current and expression, positive G-V shift | PMID 31152168. Also a 30-week fetus with growth restriction and duodenal atresia, PMID 34499417 |
| p.(Asp984Asn) | missense | de novo | reduced current amplitude | PMID 31152168 |
| p.(Ala172Thr) | missense | de novo | abolished current; inhibits Mg²⁺-dependent gating; positive G-V shift with WT | PMID 35156297 |
| p.(Ala314Thr) | missense | de novo | reduced current; positive G-V shift; reduced total and membrane protein | PMID 35156297 |
| p.W268R | missense | parents not tested | reduced trafficking; reduced Ca²⁺/Mg²⁺ sensitivity; heterozygous current about 50% of WT; G-V shift +23 mV (het) / +42 mV (hom) | PMID 42874923 |
| p.M578T | missense | de novo (from a partly read summary) | shorter open dwell time; reduced Ca²⁺/Mg²⁺ sensitivity | PMID 42874923 |
| p.A664T | missense | — | shorter open dwell time; reduced Ca²⁺ sensitivity; increased Mg²⁺ sensitivity | PMID 42874923 |

**Functional consequence of Gly375Arg is disputed**
- **Loss of function:** Liang 2019 found that homomeric G375R channels in HEK293T cells abolished BK current (inside-out patches, 10 µM Ca²⁺). Bailey 2019 lists G375R as "No current", mechanism "Not determined" (Bailey et al., *J Gen Physiol* 2019, **PMID 31427379**).
- **Gain of function:** Geng et al. (*J Gen Physiol* 2023, **PMID 36995317**, DOI 10.1085/jgp.202213302) co-expressed mutant and WT subunits 1:1 in *Xenopus laevis* oocytes (NCBITaxon:8355 (Xenopus laevis)) and HEK293 cells.
  - Single channels: "3% were consistent with WT, 12% with homotetrameric mutant, and 85% with three different types of hybrid (heterotetrameric) channels."
  - "All channel types except WT showed a marked gain-of-function in voltage activation" together with a smaller decrease in single-channel conductance.
  - The net effect was "a shift of −120 mV in the voltage required to activate half of the maximal current," which the authors read as "a pronounced gain-of-function (GOF) mutation at the cellular level causing the channels to open inappropriately at negative membrane voltages."
  - They describe the inheritance as codominance for homotetramers and partial dominance for hybrids.
- **Reading for curation:** in the heterozygous state that patients actually carry, the best current evidence points to a dominant GOF in voltage activation. The other LIWAS-labelled variants (A172T, A314T, W268R, M578T, A664T) are LOF even when co-expressed with WT. "LIWAS" therefore currently groups alleles with different mechanisms.

**Modifier genes, epigenetics, chromosomal abnormalities**
- No modifier genes or epigenetic findings have been reported.
- A related but distinct case: a de novo balanced translocation t(9;10)(q23;q22) that disrupts KCNMA1 caused haploinsufficiency, with autism, severe ID and visual deficits, but was not called LIWAS (Perche et al., *J Med Case Rep* 2022, **PMID 35509069**).
- A KCNMA1 VUS was found in one family in a visceral myopathy / Prune Belly cohort (Geraghty et al., 2023, **PMID 37288276**). This is relevant to the megacystis and pseudo-obstruction phenotype, but the variant was not named in the abstract.

---

## 5. Environmental information

No environmental, lifestyle or infectious causes or triggers have been reported. Infections in reported patients (Serratia sepsis in the Mameli case, *S. epidermidis* bacteraemia and recurrent UTIs in Liang P2/P3) were complications, not causes.

---

## 6. Mechanism / pathophysiology

### Causal chain

1. **A heterozygous de novo KCNMA1 missense variant** (e.g., p.Gly375Arg, in the S6/pore-gate region; the location is inferred and was not stated in the retrieved text) **leads to** altered BK α subunits that assemble at random with WT subunits into tetramers. About 85% are hybrid channels (Geng 2023, PMID 36995317; in vitro).
2. **Branch A (Gly375Arg):** the hybrid and mutant channels **result in** a strong hyperpolarising shift of voltage activation (about −120 mV), a smaller loss of single-channel conductance, and channels that open at resting potentials. This is net GOF (in vitro, demonstrated).
   **Branch B (A172T, A314T, W268R, M578T, A664T and others):** these variants **result in** reduced current density, positive G-V shifts, lower open probability and/or less trafficking to the membrane. This is LOF (in vitro, demonstrated; PMIDs 35156297, 42874923).
3. **Either branch leads to** abnormal K⁺ efflux and disturbed membrane-potential control, GO:0042391 (regulation of membrane potential), in excitable cells that express BK channels. This step is inferred from channel function.
4. **In neurons** (CL:0000540 (neuron); Purkinje cells CL:0000121 (Purkinje cell) proposed for ataxia), abnormal repolarisation and afterhyperpolarisation **lead to** altered firing and neurotransmitter release, GO:0007269 (neurotransmitter secretion). This **results in** developmental delay, ID, seizures and ataxia. Inferred: Liang 2019 suggested prolonged action potentials disturb neurotransmitter release (a hypothesis), and the knockout mouse gives cerebellar ataxia (Sausbier 2004, cited in PMID 31427379).
5. **In smooth muscle** (CL:0000192 (smooth muscle cell); vascular CL:0000359 (vascular associated smooth muscle cell)), BK dysfunction **leads to** abnormal tone and contractility, GO:0006939 (smooth muscle contraction). This **may result in** megacystis and bladder retention, intestinal dysmotility or pseudo-obstruction, and arterial dilatation or tortuosity. Inferred: BK-null mice have overactive bladder and incontinence (Meredith 2004) and raised blood pressure with impaired vasodilation (Sausbier 2005), both cited in PMID 31427379.
6. **In pancreatic β cells** (CL:0000169 (type B pancreatic cell)), altered BK activity **may impair** insulin secretion, GO:0050796 (regulation of insulin secretion). This **leads to** neonatal diabetes. This is speculative: Mameli 2021 notes knowledge of BK channels in insulin secretion is "very poor."
7. **Developmental malformations** (omphalocele, malrotation, atresia, bone sclerosis, gingival overgrowth) **arise through unknown mechanisms.** The resemblance to Zimmermann-Laband syndrome, a K⁺-channel GOF disorder of KCNH1, was noted in Liang 2019 and gives indirect support to a GOF mechanism for Gly375Arg (inferred).

**Upstream vs downstream.** The upstream defect is a biophysical lesion of the ion channel. Excitability changes in specific cell types are downstream. Tissue malformation and dysfunction are furthest downstream.

**Relevant GO terms:** GO:0060072 (large conductance calcium-activated potassium channel activity); GO:0015269 (calcium-activated potassium channel activity); GO:0005249 (voltage-gated potassium channel activity); GO:0071805 (potassium ion transmembrane transport); GO:0098900 (regulation of action potential).

**Chemical entities:** CHEBI:29103 (potassium(1+)); CHEBI:29108 (calcium(2+)); CHEBI:18420 (magnesium(2+)). The A172T and other variants alter Mg²⁺-dependent gating.

**Not studied:** metabolic, immune, transcriptomic, proteomic, metabolomic, single-cell, spatial and CRISPR-screen data specific to LIWAS.

---

## 7. Anatomical structures affected

- **Nervous system:** UBERON:0000955 (brain); UBERON:0002037 (cerebellum), with atrophy in a subset.
- **Cardiovascular:** UBERON:0000947 (aorta); UBERON:0010172 (bulb of aorta), the aortic root; UBERON:0000948 (heart), for PDA.
- **Gastrointestinal:** UBERON:0000160 (intestine); abdominal wall (omphalocele).
- **Urinary:** UBERON:0001255 (urinary bladder).
- **Oral:** UBERON:0001828 (gingiva); tongue; teeth.
- **Skeletal:** UBERON:0001434 (skeletal system), with generalised sclerosis.
- **Endocrine:** UBERON:0000006 (islet of Langerhans), for neonatal diabetes.
- **Tissues:** UBERON:0001135 (smooth muscle tissue); neural tissue; connective tissue of vessels.
- **Subcellular:** GO:0005886 (plasma membrane); GO:0008076 (voltage-gated potassium channel complex). W268R reduces membrane trafficking (PMID 42874923).
- **Lateralisation:** the malformations are midline or bilateral (e.g., bilateral hydronephrosis and microphthalmia in the Mameli case). No asymmetry has been described.

---

## 8. Temporal development

- **Onset:** congenital, often detectable before birth.
  - Megacystis on prenatal scan (Liang P3).
  - Polyhydramnios, hydronephrosis and dilated bowel at 31 weeks (Mameli).
  - Fetal growth restriction with duodenal atresia at 30 weeks, for P805L (PMID 34499417).
  - Neonatal diabetes appeared on day 3 of life (Mameli).
- **Course:** lifelong.
  - Malformations are static.
  - Some features progress: "massive progressive" gingival hypertrophy, aortic root dilatation (38–39 mm by 26 y), and in one LOF case (G356R) "progressive cerebellar atrophy" (PMID 31152168).
  - Epilepsy, when present, is absence-type and starts in childhood.
- **Stages, remission, critical periods:** not defined. Mameli proposes endocrine evaluation in the first days of life for suspected LIWAS. Surveillance of the aortic root is implied by the early-onset dilatation.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance), per LOVD. Nearly all cases are de novo. Gly375Arg was de novo in every tested family. The C413Y/N449fs case was compound heterozygous and not de novo, so recessive or biallelic mechanisms may exist for some LOF alleles.
- **Penetrance and expressivity:** expressivity is highly variable, even among Gly375Arg carriers: one died in infancy and another is an adult of about 27. Penetrance cannot be estimated because almost all cases are de novo.
- **Anticipation, founder effects, carrier frequency:** none reported. Carrier frequency does not apply.
- **Germline mosaicism:** not reported, but it is theoretically relevant for recurrence counselling.
- **Prevalence:** unknown and ultra-rare. At least 5 published Gly375Arg individuals and about 10 further LIWAS-labelled LOF patients were found. Miller 2021 counted 69 patients across all KCNMA1 channelopathies (PMID 34224328). No Orphanet prevalence figure was retrieved.
- **Demographics:** patients have been reported from France and Europe, Italy, Belgium, Turkey, Poland and China (the latter as the authors' institution). Sex ratio: Gly375Arg carriers so far are 2 males and 3 females. There is no ethnic predilection.

---

## 10. Diagnostics

- **Genetic testing is the cornerstone.** Every case was diagnosed by exome sequencing, NCIT:C101295 (Whole Exome Sequencing), or genome sequencing, with variants matched through Matchmaker Exchange (PMID 31152168). Trio testing confirms de novo status. Gene panels for epilepsy, neurodevelopmental disorders, aortopathy and visceral myopathy that include KCNMA1 are applicable. Chromosomal microarray or karyotype can detect KCNMA1-disrupting rearrangements (PMID 35509069).
- **Prenatal presentation:** first antenatal detection of a pathogenic KCNMA1 variant was reported in PMID 34499417.
- **Functional classification:** patch-clamp testing has been needed to tell GOF from LOF and is research-only.
- **Supporting clinical tests:**
  - Echocardiography, NCIT:C16525 (Echocardiography Test), for aortic root and PDA.
  - Vascular imaging for arterial tortuosity.
  - Skeletal radiographs for sclerosis.
  - Brain MRI (abnormal in about half).
  - EEG for absence epilepsy (normal in Liang P2/P3 between seizures).
  - Glucose and HbA1c in neonates (Mameli: >250 mg/dL, HbA1c 6.8%).
  - Abdominal and renal imaging.
- **Biomarkers / omics:** none.
- **Clinical criteria:** no formal criteria exist.
- **Differential diagnosis:**
  - Zimmermann-Laband syndrome (KCNH1), which shares gingival overgrowth and dysmorphism; noted by Liang 2019.
  - KCNMA1 GOF disorders such as generalized epilepsy-paroxysmal dyskinesia / PNKD3 (D434G, N999S), which lack malformations.
  - Megacystis-microcolon / visceral myopathy (e.g., ACTG2; PMID 37288276).
  - Other heritable aortopathies.
  - Other monogenic neonatal diabetes. Mameli did not report testing of other neonatal diabetes genes.
- **Screening:** no newborn or carrier screening exists.

---

## 11. Outcome / prognosis

- **Mortality:** early deaths are documented.
  - Liang P1 died on day 6 after a second adenoid and tonsil surgery, following severe laryngomalacia and failure to wean from ventilation, at about 2–3 years.
  - The Mameli infant died of Serratia sepsis at 3 months after respiratory failure and three surgeries.
  - Zhang 2026 notes Gly375Arg "is associated with severe disease phenotypes in multiple families, including premature death."
  - Survival into adulthood is possible (P2, about 27 y).
  - There are no survival statistics.
- **Morbidity:** severe ID, non-ambulation, minimal speech, progressive aortic dilatation (a risk of dissection, inferred), gastrointestinal and urinary dysfunction with infections, repeated gingival surgery, airway compromise.
- **Prognostic factors (tentative):** genotype. Gly375Arg gives the multisystem severe form, while other LOF alleles give mainly neurodevelopmental disease. Neonatal airway, cardiac and intestinal malformations predict early mortality, judged from the case reports. No biomarkers exist.

---

## 12. Treatment

There is no disease-specific approved therapy. Management is supportive and organised by symptom:
- **Seizures:** valproate, CHEBI:39867 (valproic acid), in P2, and lamotrigine, CHEBI:6367 (lamotrigine), in P3, for absence epilepsy. Efficacy was not reported. NCIT:C264 (Anticonvulsant Agent).
- **Neonatal diabetes:** IV insulin 0.01–0.05 U/kg/h with continuous glucose monitoring (Mameli). CHEBI:145810 (insulin); NCIT:C581 (Therapeutic Insulin).
- **Surgery:**
  - Gingival reduction, four times in P3. NCIT:C82090 (Gingivectomy).
  - Repair of cardiac and intestinal malformations (PDA, malrotation, omphalocele).
  - Adenotonsillectomy and airway surgery. Note the perioperative death of P1.
- **Aortic dilatation:** no specific medical therapy reported in the retrieved text. Monitoring by echocardiography is implied.
- **Rehabilitation:** NCIT:C15302 (Physical Therapy), plus speech and feeding support. A nasogastric tube was used for the W268R patient.
- **Experimental and preclinical:** the BK opener **NS11021** reversed the electrophysiological abnormalities of the LOF variants W268R, M578T and A664T in tsA-201 cells ("NS11021 reversed the electrophysiological abnormalities associated with three KCNMA1 variants"; PMID 42874923; in vitro only). Effects reported in a partly read summary: at 3–10 µM it restored heterozygous currents, and homozygous mutants responded poorly. No CHEBI term was found for NS11021.
  - **Genotype-guided caveat:** because Gly375Arg looks GOF in the heterozygous state (PMID 36995317), a BK opener could in theory be harmful for Gly375Arg. BK inhibition is the strategy proposed for GOF channelopathy (Meredith 2024 review, **PMID 37906945**). The editorial "The long and winding road to personalized medicine in KCNMA1-linked channelopathies…" (Soldovieri & Taglialatela, *Acta Physiol* 2022, **PMID 35730691**) addresses this; no abstract was available.
- **Clinical trials, gene therapy, ASO and cell therapy:** none identified. No ClinicalTrials.gov search specific to LIWAS was completed.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** not applicable, since cases are de novo.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)):
  - Recurrence risk for parents of a de novo case is low but not zero, because of possible germline mosaicism (general principle; not quantified for LIWAS).
  - An affected individual has a 50% transmission risk (autosomal dominant).
  - Prenatal or preimplantation testing is possible once the familial variant is known.
  - Prenatal ultrasound findings (megacystis, polyhydramnios, hydronephrosis, bowel dilatation, fetal growth restriction with duodenal atresia) may prompt fetal exome sequencing (PMIDs 31152168, 34563042, 34499417).
- **Tertiary prevention:**
  - Early glucose monitoring in neonates (recommended by Mameli).
  - Serial aortic imaging.
  - Airway assessment before anaesthesia.
  - Monitoring of urinary retention and infection.
  - Dental and gingival care.
- **Vaccines and public health measures:** not applicable.

---

## 14. Other species / natural disease

- No naturally occurring LIWAS-like disease was found in animals. OMIA was not searched successfully.
- KCNMA1 is highly conserved. Orthologue IDs were not retrieved: mouse *Kcnma1* exists, but no NCBI Gene ID was looked up. Species with a looked-up taxon ID: NCBITaxon:10090 (Mus musculus); NCBITaxon:7955 (Danio rerio); NCBITaxon:7227 (Drosophila melanogaster).
- Zoonotic transmission: not applicable.

---

## 15. Model organisms

- **No Gly375Arg knock-in animal model has been published** (search found none).
- ***Kcnma1*⁻/⁻ mice** (global knockout): reviewed in PMID 31427379, which notes "BK channel knockout mice (KCNMA1−/−) show a wider range of pathophysiology compared with human KCNMA1 patients with LOF mutations." Phenotypes:
  - Cerebellar ataxia and Purkinje cell dysfunction (Sausbier et al., *PNAS* 2004).
  - Overactive bladder and incontinence (Meredith et al., *J Biol Chem* 2004).
  - Cochlear and hearing deficits (Pyott et al., 2007).
  - Raised blood pressure with hyperaldosteronism and impaired vasodilation (Sausbier et al., *Circulation* 2005).
  - Altered circadian rhythm, vision, glucose homeostasis and bone.
  - The ataxia, bladder, vascular and glucose phenotypes partly match LIWAS features. Knockouts do not model the dominant malformations or the possible GOF of Gly375Arg.
- **GOF knock-in mice** (*Kcnma1*^N999S/WT^, ^D434G/WT^) and **LOF H444Q/WT mice:** CRISPR-generated in C57BL/6J. N999S and D434G mice show increased BK currents and lower seizure thresholds; H444Q mice showed neither change (Park et al., *eLife* 2022, **PMID 35819138**). These model PNKD3, not LIWAS, but they give a template for a G375R knock-in.
- **In-vitro systems used for LIWAS variants:**
  - HEK293T cells (Liang 2019).
  - *Xenopus* oocytes and HEK293 cells (Geng 2023).
  - tsA-201 cells (Zhang 2026).
  - Limitation: these express only the α subunit, without β or γ subunits, as Zhang 2026 acknowledges.
- **Not yet available:** patient iPSC, organoid or zebrafish models.

---

## Key evidence summary

| PMID | Type | Key point |
|---|---|---|
| 31152168 | Human clinical + in vitro | Defines the syndrome; 3 G375R patients; 8 LOF variants |
| 34563042 | Human case | G375R with neonatal diabetes; death at 3 months |
| 34499417 | Human cases | G375R with early-onset aortic root dilatation; antenatal P805L |
| 35156297 | Human + in vitro | A172T and A314T LOF, labelled LIWAS |
| 36995317 | In vitro | Heterozygous G375R is GOF in voltage activation (−120 mV) |
| 42874923 | Human + in vitro | W268R, M578T, A664T LOF; rescued by NS11021 in vitro |
| 31427379, 34224328, 37906945 | Reviews | Context on KCNMA1 channelopathy and models |
| 35819138 | Mouse | KCNMA1 knock-in channelopathy models (GOF N999S, D434G; LOF H444Q) |

**Gaps:** no prevalence data, natural-history cohort, trials, quality-of-life measures, OMIM synopsis text, or Orphanet or ICD codes were retrieved. The Rodrigues Bento full text was not retrieved (server error), so aortic Z-scores and management details for that case are missing.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 17 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31152168`: "LoF KCNMA1 variants cause a new syndrome distinctly different from gain-of-function variants in the same gene"
  - closest text in source: "LoF variants of KCNMA1 cause a new syndrome distinctly different from gain-of-function variants in the same gene"
- `DOI:10.1093/hmg/ddz117` *(abstract only)*: "LoF KCNMA1 variants cause a new syndrome distinctly different from gain-of-function variants in the same gene"
  - closest text in source: "LoF variants of KCNMA1 cause a new syndrome distinctly different from gain-of-function variants in the same gene."
- `PMC:PMC6735855`: "LoF KCNMA1 variants cause a new syndrome distinctly different from gain-of-function variants in the same gene"
  - closest text in source: "LoF variants of KCNMA1 cause a new syndrome distinctly different from gain-of-function variants in the same gene"
- `PMID:31152168`: "progressive cerebellar atrophy"
  - Text part not found as substring: 'progressive cerebellar atrophy'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 91 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 81 |
| Terms named correctly | 81 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:664438` (1 mention)

91 of 93 terms resolved to a current term; the rest could not be looked up either way.