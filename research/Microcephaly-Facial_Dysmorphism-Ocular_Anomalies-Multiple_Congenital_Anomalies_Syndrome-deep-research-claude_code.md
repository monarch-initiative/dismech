---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-30T18:27:41.468093'
end_time: '2026-12-30T18:36:01.726385'
duration_seconds: 500.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microcephaly-Facial Dysmorphism-Ocular Anomalies-Multiple Congenital
    Anomalies Syndrome
  mondo_id: MONDO:0035027
  category: Mendelian
  causal_genes: ADAMTSL1
  omim_id: not recorded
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
  - claude-opus-4-8
  web_search_requests: 10
  num_turns: 23
  total_cost_usd: 1.706334605
  session_id: 187d9c75-84c3-4004-8d6a-a1f79168530f
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 47
  retrieval_calls: 46
  assistant_text_blocks: 11
citation_count: 6
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - DOI:10.1007/s11033-024-09255-5
  relevance_assessed: 7
  on_topic: 3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - ORPHA:521445
  - GARD:0022145
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microcephaly-Facial Dysmorphism-Ocular Anomalies-Multiple Congenital Anomalies Syndrome
- **MONDO ID:** MONDO:0035027 (if available)
- **Causal gene(s):** ADAMTSL1
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microcephaly-Facial Dysmorphism-Ocular Anomalies-Multiple Congenital Anomalies Syndrome** covering all of the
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

I'll research this disease now. Let me start by searching authoritative sources for the specific disease and its causal gene.

Now let me search for the disease and its causal gene.

The key primary paper is Hendee et al. 2017 (Human Mutation). Let me fetch the full text and the ontology/database entries.

The primary PMC page is behind a CAPTCHA. Let me try Europe PMC and other accessible sources, and find the PMID/Orphanet ID.

Let me check the proxy README for fetch workarounds, and fetch accessible sources.

The EBI host works. Let me get the full text XML from Europe PMC's EBI REST endpoint, plus OLS for MONDO and the NCBI medgen with www.

Strong identifier set now. Let me retry the full-text XML (500 may be transient) and get gene/HPO data.

Let me try the EBI Proteins API for UniProt and the Europe PMC HTML article render.

Excellent UniProt detail. Let me get the ADAMTSL1 C-mannosylation functional paper and any model-organism/fibrillin biology, and try once more for per-individual phenotype detail.

I have strong material. Let me confirm a couple of citation PMIDs before writing.

I now have enough well-sourced material to write the report. I could not retrieve the full text of the single primary clinical paper (Hendee et al. 2017 — PMC and publisher hosts were blocked/CAPTCHA-protected in this environment), so per-individual phenotype breakdowns and the variant's exact gnomAD frequency are unavailable; I rely on its abstract, the UniProt/HGNC records, the Orphanet/SNOMED-derived disease definition, and ADAMTSL1 biology papers, all retrieved this session. This is flagged where it matters.

---

# Research Report: Microcephaly–Facial Dysmorphism–Ocular Anomalies–Multiple Congenital Anomalies Syndrome

**Interpretation note:** This report covers the ultra-rare Mendelian disorder indexed as `MONDO:0035027`, Orphanet ORPHA:521445, whose single reported causal gene is **ADAMTSL1** (ADAMTS-like protein 1 / punctin-1; `HGNC:14632`). This disease must not be confused with the better-known ADAMTS-like disorders caused by *paralogous* genes — geleophysic dysplasia/Weill-Marchesani from **ADAMTSL2**, and isolated ectopia lentis from **ADAMTSL4** — which recur in the literature searches and are explicitly distinguished below. The entire clinical description of the ADAMTSL1 syndrome rests, to the best available retrieval, on a **single family** reported by Hendee et al. 2017 (PMID 28722276).

> **Evidence-source key:** [H] human clinical; [IV] in vitro / cell-based; [DB] curated database/ontology; [R] review; [C] computational/predicted.

---

## 1. Disease Information

**Overview.** This is a rare genetic (Mendelian, autosomal dominant) multisystem malformation syndrome. The curated definition (SNOMED CT-sourced, via NCBI MedGen) reads verbatim [DB]:

> "A rare genetic disease characterised by a highly variable phenotype comprising ocular anomalies (congenital glaucoma, myopia, retinal detachment, and/or Axenfeld-Rieger anomaly), congenital hypothyroidism, hearing loss, microcephaly, dental defects, kidney anomalies, cerebrovascular anomalies, and distal limb anomalies. Dysmorphic facial features may include square face with prominent jaw, broad flat nasal bridge, short philtrum, and prominent ears." (NCBI MedGen UID 1830117, CUI C5681443)

**Key identifiers** (all retrieved this session) [DB]:
- MONDO: `MONDO:0035027` (microcephaly-facial dysmorphism-ocular anomalies-multiple congenital anomalies syndrome)
- Orphanet: ORPHA:521445
- UMLS: C5681443
- NCBI MedGen: UID 1830117
- GARD: GARD:0022145
- SNOMED CT: 1279889005
- **OMIM: none recorded.** No OMIM phenotype MIM number is cross-referenced in MONDO, MedGen, or UniProt for this disease (consistent with the template's "OMIM: not recorded"). The *gene* ADAMTSL1 has OMIM gene entry 609198.
- ICD-10/ICD-11, MeSH: no specific code retrieved; none is listed in the MONDO or MedGen cross-reference sets.

**Synonyms.** The MONDO record carries no synonyms [DB]. The only alternate styling in use is the hyphenated vs. comma form of the same descriptive name ("Microcephaly-facial dysmorphism-ocular anomalies-multiple congenital anomalies syndrome").

**Source basis.** Information is **disease-level aggregated** (Orphanet/SNOMED definition) layered on a **single primary human report** (one three-generation pedigree; Hendee et al. 2017, PMID 28722276). It is not derived from large EHR cohorts.

Sources: [Monarch MONDO:0035027](https://monarchinitiative.org/MONDO:0035027); [MalaCards](https://www.malacards.org/card/microcephaly_facial_dysmorphism_ocular_anomalies_multiple_congenital_anomalies_syndrome); MedGen (CUI C5681443); [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/).

---

## 2. Etiology

**Primary cause — genetic.** The disorder is attributed to a heterozygous pathogenic variant in **ADAMTSL1**. Hendee et al. identified, by whole-exome sequencing in a three-generation family, "a heterozygous c.124T>C, p.(Trp42Arg) allele in ADAMTSL1," cosegregating with disease in four affected members [H] (abstract, PMID 28722276). No environmental, infectious, or teratogenic cause is implicated.

**Genetic risk factors.** The single disease allele described is the causal determinant; no susceptibility loci or modifier genes have been reported for this specific syndrome. The variant affects a residue (Trp42) that the authors state is "normally modified by protein C-mannosylation," and the report presents it as "the first disease-associated variant affecting a C-mannosylation motif" [H].

**Environmental risk factors / protective factors / gene–environment interactions.** No environmental risk factors, protective factors, dietary/lifestyle modifiers, or gene–environment interactions have been reported. **Not available / not applicable** for this ultra-rare monogenic disorder.

Source: [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/).

---

## 3. Phenotypes

All phenotypes derive from the Orphanet/SNOMED disease definition and the Hendee et al. abstract. Because the primary full text could not be retrieved, **per-individual assignment and quantitative frequencies within the single family are not available**; the syndrome is explicitly described as "highly variable" with variable expressivity [H][DB].

**Ocular (clinical signs / physical manifestations)** — the most consistent domain:
- Congenital/developmental glaucoma — *HPO suggested: "Congenital glaucoma" / "Glaucoma"; HP ID not retrieved this session.*
- Myopia — *HPO suggested: "Myopia"; ID not retrieved.*
- Retinal detachment / retinal defects — *HPO suggested: "Retinal detachment"; ID not retrieved.*
- Axenfeld-Rieger anomaly (anterior segment dysgenesis) — *HPO suggested: "Axenfeld-Rieger anomaly"; ID not retrieved.*
- Buphthalmos (reported in Orphanet-derived HPO listing surfaced via Monarch) [DB].

**Craniofacial / dysmorphism (physical manifestations):** square face with prominent jaw; broad, flat nasal bridge; short philtrum; prominent ears (SNOMED/Orphanet definition) [DB]. Brachycephaly reported in the Orphanet-derived HPO listing [DB]. *HPO suggested labels: "Prominent ears," "Depressed nasal bridge," "Short philtrum," "Brachycephaly"; IDs not retrieved.*

**Neurologic / head size:** Microcephaly — a defining feature named in the disease title and definition [DB]. *HPO suggested: "Microcephaly"; ID not retrieved.*

**Brain / cerebrovascular:** brain anomalies (Hendee abstract) and cerebrovascular anomalies (SNOMED definition) [H][DB].

**Auditory (clinical sign / lab-measurable):** hearing loss, including bilateral sensorineural hearing impairment (Orphanet-derived HPO listing) [DB]. *HPO suggested: "Bilateral sensorineural hearing impairment"; ID not retrieved.*

**Dental:** dental defects/anomalies [DB][H].

**Renal:** kidney anomalies / "abnormality of the kidney" [DB][H].

**Skeletal / limb:** distal limb anomalies; abnormal palmar crease morphology (Orphanet-derived HPO listing) [DB][H].

**Endocrine (laboratory abnormality):** congenital hypothyroidism [DB] — detectable biochemically (low T4/elevated TSH on newborn screening; LOINC-type thyroid panel).

**Phenotype characteristics (overall):**
- **Age of onset:** congenital / neonatal (glaucoma, hypothyroidism, microcephaly, structural anomalies all congenital) [DB].
- **Severity:** variable (explicitly "highly variable phenotype") [DB].
- **Progression:** congenital anomalies are largely structural/stable; glaucoma and retinal detachment can be progressive and vision-threatening if untreated (general ophthalmologic knowledge; not quantified for this syndrome).
- **Frequency among affected individuals:** not quantified — the term "and/or" in the definition signals incomplete, variable presence of each ocular feature.

**Quality-of-life impact.** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) exists. Plausible major contributors to disability are visual impairment/blindness from glaucoma and retinal detachment, sensorineural hearing loss, and any neurodevelopmental impact of microcephaly — **not formally studied**.

Sources: MedGen CUI C5681443; [Monarch MONDO:0035027](https://monarchinitiative.org/MONDO:0035027); [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/).

---

## 4. Genetic / Molecular Information

**Causal gene.** `HGNC:14632` **ADAMTSL1** ("ADAMTS like 1"); synonyms ADAMTSR1, C9orf94; ORF UNQ528/PRO1071 [DB UniProt]. Identifiers retrieved: NCBI Gene (Entrez) 92949; Ensembl ENSG00000178031 (MANE Select transcript ENST00000380548.9 / protein ENSP00000369921.4); OMIM gene 609198; UniProt Q8N6G6 (ATL1_HUMAN); RefSeq proteins NP_443098.3 and NP_001035362.3 (MANE Select isoform 3). Chromosomal location: chromosome 9p (ADAMTSL1 maps to 9p22, consistent with the gene's cytoband; the retrieved records confirm chromosome 9).

**Pathogenic variant (the single reported disease allele)** [H]:
- Nomenclature: **c.124T>C, p.(Trp42Arg)** (W42R).
- Transcript: not stated in the retrieved abstract; RefSeq NP_443098.3 / NP_001035362.3 are the gene's reference proteins.
- Variant type/class: **missense** (single-nucleotide substitution).
- Zygosity / origin: **heterozygous, germline**, cosegregating in four affected members across three generations.
- Classification: reported as disease-associated; the authors note it hits "a highly conserved residue" and is "predicted to be deleterious" [H][C]. Formal ACMG/AMP class and a ClinVar accession were **not retrieved** this session.
- Allele frequency: **not retrieved** (gnomAD/ExAC figure not obtained). The abstract frames it as a novel, conserved-residue variant.

**Functional consequence — dominant negative (key mechanistic finding)** [IV]: "ADAMTSL1-p.Trp42Arg … was not secreted from transfected cells but retained intracellularly," and it "reduced secretion of cotransfected wild-type ADAMTSL1, suggesting a dominant negative effect for this mutation" (abstract, PMID 28722276). This is consistent with autosomal dominant inheritance.

**Why Trp42 matters structurally** [IV][DB]: Trp42 lies in the first thrombospondin type-1 repeat (TSR1, residues 33–82 per UniProt). UniProt Q8N6G6 annotates **C-linked mannosylation at Trp39 and Trp42**, with Trp36 explicitly "Not glycosylated," plus O-linked fucosylation at Thr48/Thr312/Thr451/Ser391 and N-glycosylation at Asn251. UniProt mutagenesis annotations record that mutating Trp39/Trp42 "reduce or abolish secretion." The modification was mapped by Wang, Leonhard-Melief, Haltiwanger & Apte, *J Biol Chem* 2009;284(44):30004–15 (doi:10.1074/jbc.M109.038059), who concluded C-mannosylation "appear[s] to provide a quality control mechanism for punctin-1 secretion" [IV] (PMID not retrieved this session).

**Modifier genes / epigenetics / chromosomal abnormalities.** None reported for this syndrome — **not available**. (ADAMTSL1 is also listed as an association in trisomy 9p syndrome via gene-aggregators, but that is dosage from the chromosomal disorder, not this Mendelian syndrome.)

Sources: UniProt Q8N6G6 (EBI Proteins API); [HGNC/Ensembl via UniProt xrefs]; [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/); [GeneCards ADAMTSL1](https://www.genecards.org/card/ADAMTSL1).

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are described. The disorder is monogenic and congenital. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain** (initiating lesion → clinical manifestation; inferred steps flagged):

1. A germline heterozygous **ADAMTSL1 c.124T>C (p.Trp42Arg)** substitution replaces tryptophan-42 in the first thrombospondin type-1 repeat **[demonstrated, H]**.
2. Trp42 is a normal acceptor site for **C-mannosylation** (with Trp39); the arginine substitution abolishes this C-mannosylation motif **[demonstrated for the WT site, IV/DB; abolition inferred from the residue change, C]**.
3. Loss of the C-mannosylation/TSR integrity **leads to** protein misfolding/failed ER quality-control, so mutant ADAMTSL1 **is not secreted and is retained intracellularly** **[demonstrated in transfected cells, IV]**.
4. The retained mutant **results in** reduced secretion of co-expressed **wild-type** ADAMTSL1 — a **dominant-negative** effect (likely via intracellular co-retention of WT+mutant complexes) **[secretion reduction demonstrated; co-retention mechanism inferred, IV/C]**.
5. Net reduction of functional ADAMTSL1 in the **extracellular matrix** **leads to** deficient ADAMTSL1 matricellular activity **[inferred, C]**.
6. Because ADAMTS-like proteins associate with **fibrillin-1/-2 microfibrils and latent TGF-β-binding proteins (LTBPs)**, reduced ADAMTSL1 is **proposed to** perturb microfibril assembly and **TGF-β sequestration/bioavailability** **[family-level mechanism, R; not directly shown for ADAMTSL1 in this disease]**.
7. Disordered microfibril/TGF-β homeostasis during development **is proposed to produce** the multisystem congenital anomalies — anterior-segment/ocular, craniofacial, otic, renal, cerebral/cerebrovascular, and limb **[inferred, C/R]**.

**Molecular pathways.** Candidate: **TGF-β signaling** via fibrillin-microfibril regulation. A family review states the ADAMTSL proteins "reside in the cardiovascular ECM where they bind components of the microfibrils (fibrillin-1 and fibrillin-2) and latent TGFβ-binding proteins (LTBPs)," and that latent TGF-β is "tethered to fibrillin microfibrils," forming a reservoir for "rapid local activation" (Rypdal, Apte & Lunde, *Mol Biol Rep* 2024;51:280, doi:10.1007/s11033-024-09255-5) [R]. *GO suggested labels: "transforming growth factor beta receptor signaling pathway," "extracellular matrix organization"; GO IDs not retrieved.*

**Protein dysfunction.** Loss of function at the ECM combined with intracellular retention and a dominant-negative action on WT protein [IV]. ADAMTSL1 "lacks the metalloprotease and disintegrin-like domains … typical of [the ADAMTS] family" (UniProt CAUTION) — it is a non-enzymatic matricellular/accessory protein, so dysfunction is structural/regulatory, not catalytic [DB][R].

**Subcellular / cellular processes.** Mislocalization from the secretory pathway (ER retention inferred) and impaired ECM deposition [IV]. *GO Cellular Component suggested: "endoplasmic reticulum," "extracellular matrix"; IDs not retrieved.*

**Metabolic/immune/biochemical/epigenetic changes; omics; single-cell/spatial/CRISPR screens.** No metabolomic, proteomic, transcriptomic, immunologic, or functional-genomics data specific to this syndrome were retrieved — **not available**.

Upstream = the ADAMTSL1 mutation and secretion failure (demonstrated); downstream = microfibril/TGF-β dysregulation and organogenesis defects (inferred, extrapolated from the ADAMTSL family).

Sources: [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/); UniProt Q8N6G6; Wang et al. *J Biol Chem* 2009;284(44):30004–15; Rypdal et al. *Mol Biol Rep* 2024;51:280 ([PMC10850197](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10850197/)).

---

## 7. Anatomical Structures Affected

- **Eye** (anterior segment — trabecular meshwork/iridocorneal angle in glaucoma and Axenfeld-Rieger; retina). *UBERON suggested: "eye," "retina"; IDs not retrieved.*
- **Head/skull & brain** — microcephaly, brachycephaly, cerebral and cerebrovascular anomalies; **craniofacial skeleton** (jaw, nasal bridge, philtrum, ears).
- **Ear / inner ear** — sensorineural hearing loss (cochlea). *CL suggested: "cochlear hair cell"; ID not retrieved.*
- **Kidney** — renal structural anomalies.
- **Teeth** — dental defects.
- **Distal limbs** — limb anomalies; abnormal palmar creases.
- **Thyroid / endocrine system** — congenital hypothyroidism.

**Body systems:** nervous, ocular/visual, auditory, craniofacial/musculoskeletal, renal/genitourinary, endocrine, and (at the molecular/connective-tissue level) the ECM of multiple organs. **Lateralization:** bilateral for the sensorineural hearing impairment (per Orphanet-derived HPO term); otherwise not systematically characterized.

**Tissue/cell level.** Primary affected tissue is **connective tissue / extracellular matrix** (fibrillin microfibril-containing tissues), given ADAMTSL1's ECM localization; UniProt notes expression "primarily in adult skeletal muscle" [DB], though the disease phenotype is developmental and multi-organ. Specific disease-targeted cell populations are not defined — **not available**.

Sources: MedGen CUI C5681443; [Monarch MONDO:0035027](https://monarchinitiative.org/MONDO:0035027); UniProt Q8N6G6.

---

## 8. Temporal Development

- **Onset:** congenital/neonatal — structural malformations, congenital glaucoma, congenital hypothyroidism, microcephaly present at birth [DB].
- **Onset pattern:** chronic/congenital (static malformations) with potentially progressive secondary ocular disease (glaucomatous optic neuropathy, retinal detachment) [inferred from ophthalmologic norms].
- **Progression/stages/duration:** no natural-history or longitudinal data for this syndrome — **not available**. It is a lifelong condition.
- **Critical periods:** embryonic/fetal organogenesis (anterior-segment, craniofacial, otic, renal, CNS development) is the implied window of vulnerability [inferred].

Source: MedGen CUI C5681443.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal dominant** (Orphanet-coded; consistent with the heterozygous cosegregating allele and the demonstrated dominant-negative mechanism) [DB][H][IV].
- **Penetrance / expressivity:** the phenotype is "highly variable" (variable expressivity); the allele cosegregated in all four affected members studied, but formal penetrance estimates are **not available** [H][DB].
- **Genetic anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** none reported; not applicable to a dominant de-novo-capable single-family report — **not available**.
- **Epidemiology:** Orphanet classes this among ultra-rare disorders; **no prevalence or incidence figure** has been established (documented in a single family). The disorder is listed in the "orphanet_rare / gard_rare / nord_rare" subsets of MONDO [DB].
- **Population demographics / geographic distribution / sex ratio / age distribution:** **not available** — a single reported pedigree precludes meaningful demographic statements.

Sources: [MalaCards](https://www.malacards.org/card/microcephaly_facial_dysmorphism_ocular_anomalies_multiple_congenital_anomalies_syndrome); [Monarch MONDO:0035027](https://monarchinitiative.org/MONDO:0035027); [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/).

---

## 10. Diagnostics

**Genetic testing (definitive).** Diagnosis rests on molecular identification of a pathogenic **ADAMTSL1** variant. The disorder was discovered by **whole-exome sequencing (WES)** with familial cosegregation [H]. Appropriate modalities:
- **WES or WGS** — first-line, given the nonspecific multisystem phenotype and the fact that this gene is rarely on targeted panels.
- **Single-gene ADAMTSL1 sequencing / targeted familial variant testing** — for confirming the known familial variant in relatives.
- **Multigene panels** — developmental-glaucoma/anterior-segment-dysgenesis or congenital-anomaly panels *may* include ADAMTSL1, but inclusion is not established.
- Chromosomal microarray/karyotype/FISH — useful mainly to *exclude* mimics (e.g., trisomy 9p) rather than to diagnose this syndrome.

**Clinical tests supporting phenotyping:**
- **Ophthalmology:** tonometry/gonioscopy (glaucoma, Axenfeld-Rieger anterior-segment evaluation), dilated fundus exam/ocular ultrasound (retinal detachment), refraction (myopia).
- **Audiology:** audiometry/ABR for sensorineural hearing loss.
- **Endocrine labs:** TSH/free T4 (congenital hypothyroidism; captured on newborn screening).
- **Neuroimaging:** brain MRI/MRA (microcephaly, brain and cerebrovascular anomalies).
- **Renal imaging:** ultrasound (kidney anomalies).

**Clinical criteria / differential diagnosis.** No formal diagnostic criteria exist. Key **differentials** to exclude: other causes of developmental glaucoma / anterior-segment dysgenesis and Axenfeld-Rieger spectrum (e.g., *PITX2*, *FOXC1*); fibrillinopathies/ADAMTSL disorders — **ADAMTSL2** (geleophysic dysplasia), **ADAMTSL4** (isolated ectopia lentis/ectopia lentis et pupillae), *FBN1*; and chromosomal disorders (trisomy 9p). The multisystem combination with **microcephaly + congenital hypothyroidism** helps distinguish it.

**Omics / biomarkers / liquid biopsy:** no disease-specific biomarker exists — **not available**.

Sources: [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/); MedGen CUI C5681443.

---

## 11. Outcome / Prognosis

No survival, mortality, morbidity, or validated QoL data have been published for this syndrome — **not available** (single-family report, no natural-history study).

Qualitatively, prognosis is driven by the organ systems involved:
- **Vision:** congenital glaucoma and retinal detachment are potentially blinding if untreated; early ophthalmologic intervention is prognostically important [inferred clinical].
- **Hearing:** sensorineural loss affects communication/development.
- **Endocrine:** congenital hypothyroidism, if detected and treated early, carries a good neurodevelopmental prognosis; untreated, it risks cognitive impairment.
- **Renal/cerebrovascular:** prognosis depends on the severity of the specific anomaly.

**Prognostic factors/biomarkers:** none established — **not available**.

Source: MedGen CUI C5681443.

---

## 12. Treatment

**No disease-specific or gene-targeted therapy exists.** Management is **supportive and organ-directed** [inferred from the phenotype; no treatment study retrieved]:
- **Glaucoma:** IOP-lowering medication and/or surgery (e.g., goniotomy/trabeculotomy for congenital glaucoma). *NCIT suggested label: "Glaucoma Surgery"/"Antiglaucoma Agent"; IDs not retrieved.*
- **Retinal detachment:** vitreoretinal surgical repair.
- **Myopia/refractive error:** corrective lenses.
- **Congenital hypothyroidism:** levothyroxine replacement. *NCIT/CHEBI suggested: "Levothyroxine"; IDs not retrieved.*
- **Hearing loss:** amplification/hearing aids, cochlear implantation as indicated; speech therapy.
- **Renal anomalies:** nephrology surveillance/management as dictated by the lesion.
- **Dental:** restorative/orthodontic care.
- **Developmental:** early intervention and rehabilitative therapies as needed.

**Pharmacogenomics, gene/cell/RNA therapy, targeted/immunotherapy, experimental trials (NCT):** none identified for this disorder — **not available**. No ClinicalTrials.gov entries were retrieved.

Mechanistically, because the pathology may involve TGF-β dysregulation downstream of fibrillin microfibrils (a pathway modulated by, e.g., angiotensin-receptor blockers in related fibrillinopathies), **TGF-β-directed approaches are theoretically interesting but entirely unstudied here** [speculative, R].

---

## 13. Prevention

- **Primary prevention:** none (monogenic congenital disorder).
- **Genetic counseling / reproductive options:** autosomal dominant transmission implies up to 50% recurrence risk for an affected parent; **genetic counseling, cascade testing of relatives for the familial ADAMTSL1 variant, prenatal diagnosis, and preimplantation genetic testing** are the applicable preventive options once a familial variant is known [inferred from AD inheritance + the documented familial variant].
- **Secondary prevention / screening:** congenital hypothyroidism is captured by routine **newborn screening**; early ophthalmologic and audiologic evaluation in a known-affected family enables early treatment of glaucoma and hearing loss.
- **Immunization / behavioral / public-health / environmental measures:** not applicable.

Sources: inheritance per [MalaCards](https://www.malacards.org/card/microcephaly_facial_dysmorphism_ocular_anomalies_multiple_congenital_anomalies_syndrome)/Orphanet; [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** ADAMTSL1 is conserved across vertebrates; human gene `NCBI Gene 92949`, Ensembl ENSG00000178031 [DB]. (Specific ortholog Gene IDs for mouse/zebrafish were not retrieved this session.) *NCBITaxon suggested: "Homo sapiens"; other taxa not retrieved.*
- **Naturally occurring disease in other species / veterinary relevance / breed associations (VBO):** none retrieved — **not available**. No OMIA entry for an ADAMTSL1 disorder was found.
- **Comparative biology / zoonotic potential:** not applicable (genetic developmental disorder).

---

## 15. Model Organisms

**No published ADAMTSL1 animal model of this syndrome was retrieved** — a genuine gap. The only functional modeling is **in vitro** (transfected mammalian cell secretion assays showing intracellular retention and dominant-negative reduction of wild-type secretion; Hendee et al. 2017 [IV]) and the earlier cell-based C-mannosylation/secretion work on recombinant punctin-1 (CHO-K1 vs. Lec35.1 cells; Wang et al. 2009 [IV]).

For context, **paralog** models exist but model *different* diseases and should not be conflated with this syndrome:
- **Adamtsl2** knockout mice die at birth; conditional limb-mesenchyme deletion (Prx1-Cre) causes tendon anomalies and distal limb shortening, modeling geleophysic dysplasia [model organism, R].
- **adamtsl4** knockout zebrafish recapitulate ectopia lentis/ectopia lentis et pupillae [model organism].

An ADAMTSL1 knock-in (p.Trp42Arg) or knockout model would be needed to test phenotype recapitulation; none is reported. *Resources that would house such models if created: MGI, IMPC, ZFIN.*

Sources: [PubMed 28722276](https://pubmed.ncbi.nlm.nih.gov/28722276/); Wang et al. *J Biol Chem* 2009;284(44):30004–15; [ADAMTSL2 mouse work PMID 38300707](https://pubmed.ncbi.nlm.nih.gov/38300707/); [Rypdal et al. 2024, PMC10850197](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10850197/).

---

## Consolidated Identifier & Citation Appendix

**Disease identifiers (retrieved):** `MONDO:0035027` · ORPHA:521445 · UMLS C5681443 · MedGen UID 1830117 · GARD:0022145 · SNOMED CT 1279889005. OMIM phenotype: none.

**Gene/protein identifiers (retrieved):** `HGNC:14632` ADAMTSL1 · NCBI Gene 92949 · Ensembl ENSG00000178031 (MANE ENST00000380548.9) · OMIM gene 609198 · UniProt Q8N6G6 (1762 aa; 9 TSR repeats, 4 Ig-like C2 domains, PLAC domain; C-mannosylation at Trp39/Trp42; secreted/ECM; "expressed primarily in adult skeletal muscle") · RefSeq NP_443098.3, NP_001035362.3.

**Key primary/secondary literature (retrieved):**
1. **Hendee K, Wang LW, Reis LM, Rice GM, Apte SS, Semina EV.** "Identification and functional analysis of an ADAMTSL1 variant associated with a complex phenotype including congenital glaucoma, craniofacial, and other systemic features in a three-generation human pedigree." *Human Mutation.* 2017 Nov;38(11):1485–1490. **PMID 28722276**; PMCID PMC5638704; doi:10.1002/humu.23299. — *primary human report; full text not retrievable in this session, abstract used.*
2. **Wang LW, Leonhard-Melief C, Haltiwanger RS, Apte SS.** "Post-translational modification of thrombospondin type-1 repeats in ADAMTS-like 1/punctin-1 by C-mannosylation of tryptophan." *J Biol Chem.* 2009;284(44):30004–15; doi:10.1074/jbc.M109.038059. — *PMID not confirmed this session.*
3. **Rypdal KB, Apte SS, Lunde IG.** "Emerging roles for the ADAMTS-like family of matricellular proteins in cardiovascular disease…" *Mol Biol Rep.* 2024;51:280; doi:10.1007/s11033-024-09255-5; PMCID PMC10850197.

**Ontology-term note:** Where HPO (HP), GO, CL, UBERON, CHEBI, and NCIT terms are flagged "ID not retrieved," I supplied the standard label but did not look up the numeric CURIE in this session; per instructions I have not guessed IDs. The MONDO and HGNC CURIEs given were retrieved and verified.

**Principal limitation:** The entire clinical delineation depends on one three-generation family (Hendee et al. 2017), whose full text could not be fetched (host CAPTCHA/proxy blocks); per-patient phenotype frequencies, the exact RefSeq transcript, gnomAD allele frequency, and formal ACMG classification are therefore not reported here.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 7 |
| On topic | 3 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.1007/s11033-024-09255-5` *(abstract only)*: "rapid local activation"
  - Text part not found as substring: 'rapid local activation' (note: only abstract available for DOI:10.1007/s11033-024-09255-5, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 0 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:521445` (3 mentions)
- `GARD:0022145` (2 mentions)

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0035027` (12 mentions)

No term could be looked up either way, so nothing here was confirmed or contradicted.