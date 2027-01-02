---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T14:58:21.680318'
end_time: '2026-12-29T15:05:17.340745'
duration_seconds: 415.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Complement Factor D Deficiency
  mondo_id: MONDO:0013487
  category: Mendelian
  causal_genes: CFD
  omim_id: OMIM:613912
  synonyms: CFDD; factor D deficiency; adipsin deficiency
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
  - claude-fable-5
  - claude-haiku-5-5
  web_search_requests: 3
  num_turns: 14
  total_cost_usd: 2.909620515
  session_id: baeefd72-af1f-4589-9d5c-d85acf9f1cc4
  stop_reason: end_turn
  tool_calls: 92
  retrieval_calls: 92
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 17
reference_validation:
  total_references: 16
  verified: 15
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 24
  quotes_valid: 21
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:26673137
  - PMID:40071669
  - PMID:31700183
  quotes_not_checkable: 1
  relevance_assessed: 15
  on_topic: 7
  off_topic: 1
  off_topic_references:
  - PMID:1374388
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 40
  not_configured: 4
  not_configured_terms:
  - OMIM:613912
  - ORDO:169467
  - ORPHA:169467
  - MIM:613912
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Complement Factor D Deficiency
- **MONDO ID:** MONDO:0013487 (if available)
- **Causal gene(s):** CFD
- **OMIM:** OMIM:613912
- **Synonyms:** CFDD; factor D deficiency; adipsin deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Complement Factor D Deficiency** covering all of the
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

I'll research Complement Factor D Deficiency (CFD gene) now, starting with broad searches across OMIM, Orphanet, and PubMed.

I now have everything retrievable in hand. Here is the comprehensive report.

---

# Complement Factor D Deficiency — Disease Characteristics Research Report

**Scope note:** This report covers **Complement Factor D Deficiency** — MONDO:0013487 (recurrent Neisseria infections due to factor D deficiency), caused by biallelic loss-of-function variants in the **CFD** gene (HGNC:2771 (CFD); NCBI Gene 1675; chromosome 19p13.3), phenotype OMIM:613912, gene OMIM 134350. All identifiers and quotations below were retrieved during this research session; where a source could not be retrieved (OMIM full text, ClinVar, gnomAD, and the Orphanet website were bot-gated), that is stated explicitly in the relevant section.

---

## 1. Disease Information

**Overview.** Complement factor D deficiency (CFDD) is an ultra-rare, autosomal recessive primary immunodeficiency in which absence of factor D — the rate-limiting serine protease of the alternative complement pathway — abolishes alternative-pathway (AP) activity and confers susceptibility to severe, often fulminant infections with encapsulated bacteria, classically *Neisseria meningitidis* (NCBITaxon:487 (Neisseria meningitidis)). The Orphanet/GARD definition states the disease "is a rare, genetic, primary immunodeficiency disorder characterized by an increased susceptibility to Neisseria bacterial infections, resulting from complement factor D deficiency," with patients typically presenting "fever, purpuric rash, arthralgia, myalgia and undetectable complement factor D plasma concentrations" ([GARD 17055](https://rarediseases.info.nih.gov/assets/singles/17055.json); ORDO:169467 definition via [EBI OLS4](https://www.ebi.ac.uk/ols4)). Complete FD deficiency is extraordinarily rare: a March 2025 report states, "Complete factor D (FD) deficiencies have been reported in only seven families in the literature" (Puel M et al., *Eur J Immunol* 2025;55(3):e202451536, PMID 40071669, [PMC11898537](https://pmc.ncbi.nlm.nih.gov/articles/PMC11898537/)).

**Identifiers** (all cross-references retrieved from the Monarch Initiative API record for MONDO:0013487 and GARD JSON):

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0013487 (recurrent Neisseria infections due to factor D deficiency) |
| OMIM (phenotype) | 613912 |
| OMIM (gene, CFD) | 134350 (per UniProt P00746 DR lines) |
| Orphanet | ORPHA:169467 |
| GARD | 0017055 |
| UMLS | C0398764 |
| MedGen | 97989 |
| MeSH | C565027 |
| SNOMED CT | 234607008 |
| ICD-9 | 279.8 |
| ICD-11 | foundation entity 528757185 (no dedicated category code retrieved) |
| Parent disease class | MONDO:0003832 (complement deficiency) |

**Synonyms:** complement factor D deficiency; CFDD; factor D deficiency; adipsin deficiency; "Recurrent Neisseria infections due to factor D deficiency" (Orphanet/Monarch preferred label); properdin factor D deficiency (UniProt lists "Properdin factor D" as a protein alternative name).

**Information provenance:** All information below is from aggregated disease-level resources (OMIM-derived annotations, Orphanet/GARD, UniProt) and primary case-report/case-series literature (the entire clinical evidence base is individual case reports of roughly 7–9 kindreds worldwide). No EHR-derived or registry-level patient data were found.

---

## 2. Etiology

**Disease causal factors.** Purely genetic (Mendelian, monogenic): biallelic loss-of-function variants in **CFD** (HGNC:2771 (CFD)), encoding complement factor D (UniProt P00746, EC 3.4.21.46). UniProt's disease annotation: CFDD "[MIM:613912]" is an immunologic disorder with "increased susceptibility to bacterial infections, particularly Neisseria infections, due to a defect in the alternative complement pathway" ([UniProt P00746](https://rest.uniprot.org/uniprotkb/P00746.txt)). The founding molecular study reported: "The gene encoding factor D was found to contain a point mutation that changed the TCG codon for serine 42 into a TAG stop codon" (Biesma DH et al., *J Clin Invest* 2001;108(2):233-40, PMID 11457876).

**Genetic risk factors.** Homozygosity or compound heterozygosity for CFD null/missense variants (detailed in §4). Consanguinity is a documented risk context: patient P1 in the 2025 series was "born to consanguineous parents" of Pakistani descent (PMID 40071669), and the Sprong 2006 family was a Turkish family with homozygous variants (PMID 16527897).

**Environmental risk factors.** No environmental cause exists, but **exposure to Neisseria meningitidis and other encapsulated bacteria** is the proximate trigger of disease manifestations — the genetic lesion is clinically silent until infection (the 4-year-old variant-carrying cousin in family B of the 2025 report "was asymptomatic, and still asymptomatic at 6"; PMID 40071669). No toxin, occupational, or lifestyle risk factors were found in the retrieved literature.

**Protective factors.** Heterozygous (partial) deficiency appears benign: "Increased susceptibility for infections in individuals with a partial factor D deficiency is unlikely" (Biesma 2001, PMID 11457876). Vaccination against encapsulated organisms and antibiotic prophylaxis are protective interventions (see §13). Notably, trace restoration of FD suffices to normalize AP function in vitro: "Addition to the patient's serum of purified factor D to a final concentration of 1 microgram/ml resulted in full restoration of the activity of the alternative pathway" (Hiemstra PS et al., *J Clin Invest* 1989;84(6):1957-61, PMID 2687330).

**Gene–environment interaction.** The essential interaction is genotype × pathogen exposure: penetrance of the infection phenotype depends on encountering virulent encapsulated bacteria (and possibly on herd immunity/vaccination coverage). Notably, in the 2025 series both affected girls had been fully vaccinated per French guidelines (MenC, Hib, PCV7) yet still developed *H. influenzae* pleuropneumonia and group B meningococcal septic shock respectively — serogroup B was not covered by their MenC vaccine (PMID 40071669). No CTD-style chemical–gene interaction data for CFD in this disease context were retrieved.

---

## 3. Phenotypes

The formal HPO annotation set for OMIM:613912 (retrieved from the JAX HPO annotation API, both annotations sourced to PMID 11457876, listed as "Very frequent (80–99%)" in GARD's rendering) is small — two phenotype terms plus inheritance:

| Phenotype | HPO term | Type | Frequency (annotated) |
|---|---|---|---|
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | clinical sign | 1/1 annotated; GARD "Very frequent (80–99%)" |
| Absent/deficient factor D activity | HP:0008338 (Partial functional complement factor D deficiency) | laboratory abnormality | 1/1; GARD "Very frequent (80–99%)" |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — |

The case literature supports a richer phenotype list (suggested terms, all IDs verified via OLS this session):

- **Invasive Neisseria infection / meningococcal disease** — HP:0005430 (Recurrent Neisserial infections). First complete deficiency: "A complement factor D deficiency was found in a young woman who had experienced a serious Neisseria meningitidis infection" (PMID 11457876). "We describe 2 cases of meningococcal septic shock, 1 of them fatal, in 2 children of a Turkish family" (Sprong T et al., *Blood* 2006;107(12):4865-70, PMID 16527897).
- **Meningitis** — HP:0001287 (Meningitis); GARD lists "recurrent meningitis" among typical presentations.
- **Sepsis/septic shock with purpura fulminans and DIC** — HP:0100806 (Sepsis). Patient P2 (2025) "developed septic shock, purpura and DIC," with skin necrosis requiring debridement, grafting, "amputation of fingers and right leg," and calcaneal osteitis (PMID 40071669).
- **Severe non-Neisseria encapsulated-bacteria infection** — HP:0020097 (Infection due to encapsulated bacteria). P1 (2025) had ICU-level *Haemophilus influenzae* pleuropneumonia with 18 days of intubation and ventilator dependence up to 22 months (PMID 40071669).
- **Recurrent respiratory infections** — HP:0002788 (Recurrent upper respiratory tract infections); GARD lists "recurrent respiratory infections" as a typical presentation.
- **Laboratory: absent alternative-pathway hemolytic activity (AP50 ~0) with normal CH50, C3, C4 and undetectable plasma factor D** — closest HPO terms: HP:0005482 (Abnormality of the alternative complement pathway) and HP:0008338 (Partial functional complement factor D deficiency). (An OLS search of all 19 HP hits for "complement factor D" found no dedicated "Decreased circulating complement factor D concentration" term; HP:0008338 is the closest available.) 2025 values: P1 CH50 74%, AP50 <10%, FD <0.15 µg/mL; P2 CH50 60%, AP50 <10%, FD <0.15 µg/mL (normal pool FD 5 µg/mL) (PMID 40071669). "AP50 activity was undetectable (<10% of normal values)" (PMID 40071669).

**Phenotype characteristics.** Onset of infections ranges from childhood through young adulthood (index cases at ages 8, 13, early 20s; the 1984 index was an adult twin — "An adult twin with recurrent bacterial infections was found to have a partial functional deficiency of complement factor D," Kluin-Nelemans HC et al., *Clin Exp Immunol* 1984;58(3):724-30, PMID 6568950). Severity is episodic and can be catastrophic (fatal in one Sprong 2006 sibling) but inter-episode health is normal; some genotype-positive individuals remain asymptomatic for years (the family B cousin, PMID 40071669). Progression is **episodic, not progressive**: the underlying immunodeficiency is stable and lifelong.

**Quality of life.** No published EQ-5D/SF-36 data specific to CFDD were found (expected, given <20 reported patients). QoL impact is driven by infection sequelae: amputation and skin grafting (P2) and prolonged ventilator dependence (P1) in the 2025 series indicate potentially severe, permanent functional impact of individual episodes (PMID 40071669).

---

## 4. Genetic/Molecular Information

**Causal gene.** **CFD** — HGNC:2771 (CFD); NCBI Gene 1675; Ensembl ENSG00000197766; chromosome 19p13.3 (NC_000019.10: 859,663–863,640); MANE Select transcript NM_001928.4 / NP_001919.2; aliases ADIPSIN, ADN, DF, PFD (NCBI Gene esummary, retrieved via E-utilities). The NCBI RefSeq summary describes an S1-family (chymotrypsin) serine peptidase whose cleavage of factor B is "the rate-limiting step of the alternative complement pathway," which also acts as an adipokine, and whose mutations cause complement factor D deficiency linked to recurrent bacterial meningitis. Protein: UniProt P00746, 253 aa, secreted, EC 3.4.21.46.

**Pathogenic variants reported in the retrieved literature** (all germline; ACMG classifications and ClinVar accessions could not be retrieved this session — ClinVar and gnomAD were bot-blocked — so classifications below are as described by the papers/UniProt):

| Variant (NM_001928) | Protein | Type | Zygosity/context | Source |
|---|---|---|---|---|
| TCG→TAG at codon Ser42 | p.Ser42* | nonsense | homozygous; Dutch family | Biesma 2001, PMID 11457876 |
| c.T638>G | p.Val213Gly (rs267606720) | missense | homozygous (with Cys214Arg) in Turkish family; "both in homozygous form" | Sprong 2006, PMID 16527897; UniProt FT "in CFDD" |
| c.T640>C | p.Cys214Arg (rs267606721) | missense | as above | Sprong 2006, PMID 16527897; UniProt FT "in CFDD" |
| c.119T>G | p.Met40Arg | missense | homozygous, consanguineous Pakistani-descent family | Puel 2025, PMID 40071669 |
| c.212+2T>G | — | essential splice-site | compound heterozygous with c.444C>A, French family | Puel 2025, PMID 40071669 |
| c.444C>A | p.Cys148* | nonsense (stop-gain) | as above | Puel 2025, PMID 40071669 |
| (c.602G>C per earlier search snippet) | p.Arg176Pro | missense, "functionally inert but normally expressed" | homozygous; described as "type III" deficiency (normal antigen, absent function) | Sng CCT et al., *J Allergy Clin Immunol* 2018;142(1):311-314.e6, PMID 29522842 — title retrieved via E-utilities ("A type III complement factor D deficiency: Structural insights for inhibition of the alternative pathway"); the record has no abstract, so the c.602G>C/R176P details rest on a search snippet of the [article](https://discovery-pp.ucl.ac.uk/10054102/15/Sng_1-s2.0-S0091674918303270-main.pdf) and should be verified against the full text |

**Functional consequence:** complete loss of function — either absent protein (nonsense/splice variants; FD antigen undetectable, <0.15 µg/mL in 2025 cases) or antigen-positive but catalytically/functionally dead protein (Sng 2018 "type III" pattern). In vitro complementation is diagnostic of the mechanism: AP50 "restored by addition of purified factor D" (PMID 11457876); "The defect was restored after supplementation with factor D" (PMID 16527897); adding recombinant FD at 2 µg/mL (but not factor B) restored AP50 (PMID 40071669).

**Allele frequencies:** gnomAD could not be queried this session; no population frequency data retrieved. Given ≤9 kindreds reported, all causal alleles are presumed ultra-rare.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported in the retrieved literature; no epigenetic disease mechanism is described, and no structural chromosomal lesions have been associated. One 2025 patient had trisomy 21 (Down syndrome) as a comorbidity, "the first [FD deficiency] in a Down syndrome patient" (search result describing PMID 40071669); whether trisomy 21 modified her presentation is not established.

---

## 5. Environmental Information

- **Environmental/lifestyle factors:** none identified as causal or modifying in any retrieved source; this is a fully penetrant biochemical deficiency at the laboratory level (AP50 ≈ 0 in all homozygotes tested).
- **Infectious agents (triggers of clinical disease):** *Neisseria meningitidis* NCBITaxon:487 (Neisseria meningitidis) — including serogroup B (P2, 2025); *Haemophilus influenzae* (P1, 2025, blood and BAL cultures; PMID 40071669); *Streptococcus pneumoniae* NCBITaxon:1313 (Streptococcus pneumoniae) is mechanistically implicated (impaired opsonization in FD-deficient mouse serum, PMID 11724962) and is covered by recommended vaccination; *Neisseria gonorrhoeae* NCBITaxon:485 (Neisseria gonorrhoeae) is the other classic complement-deficiency pathogen genus member (the disease label itself is "recurrent Neisseria infections"), though no retrieved case report documented gonococcal disease specifically.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. Biallelic CFD loss-of-function variants (nonsense, splice-site, or inactivating missense) **lead to** absent or functionally inert factor D protein in plasma (demonstrated: FD antigen <0.15 µg/mL, PMID 40071669; or normal antigen with absent function, PMID 29522842 title).
2. Loss of factor D's catalytic activity — "Selective cleavage of Arg-|-Lys bond in complement factor B when in complex with complement subcomponent C3b" (UniProt P00746, EC 3.4.21.46) — **results in** failure to cleave C3b-bound factor B into Bb, so the alternative-pathway C3 convertase (C3bBb) cannot form. Factor D "is required for the formation of C3 convertase" and "is the rate-limiting enzyme" of the AP (Barratt J, Weitz I, *Front Immunol* 2021;12:712572, PMID 34566967).
3. Absent C3 convertase formation **results in** loss of the AP amplification loop and absent AP activity, measured as AP50 <10% with preserved classical-pathway CH50 and normal C3/C4 (PMID 40071669; mouse parallel: "Complement activation could not be initiated in the serum of deficient mice by the alternative pathway activators rabbit erythrocytes and zymosan," PMID 11724962).
4. Loss of AP amplification **leads to** slowed and reduced C3-fragment opsonization of bacteria (demonstrated in the mouse model: "Kinetics of opsonization of Streptococcus pneumoniae by C3 fragments was much slower in factor D-deficient serum," PMID 11724962 — GO:0008228 (opsonization)) and, downstream, reduced C5 convertase generation and membrane attack complex (GO:0005579 (membrane attack complex)) deposition on serum-sensitive bacteria. (The MAC step is inferred from complement biology plus the Neisseria-restricted clinical pattern shared with terminal-pathway deficiencies; it was not directly measured in the retrieved patient studies.)
5. Impaired opsonophagocytosis and bactericidal activity **result in** failure to contain encapsulated bacteria, **leading to** invasive meningococcal disease, sepsis/septic shock with purpura and DIC, meningitis, and severe *H. influenzae* disease (PMIDs 16527897, 40071669, 11457876). Sprong 2006 concludes the deficiency "leads to an increased susceptibility to invasive meningococcal disease" (PMID 16527897).

**Branch — upstream activation of factor D itself:** Factor D circulates and must be matured from pro-factor D; "activated MASP-3 is the exclusive pro-FD activator in resting blood" (Dobó J et al., *Sci Rep* 2016;6:31877, PMID 27535802; see also Oroszlán G et al., *J Immunol* 2016;196(2):857-65, PMID 26673137: MASP-1/MASP-2 proenzymes "lacked such activity"). This links the lectin and alternative pathways and explains why MASP-3 deficiency can phenocopy aspects of FD deficiency; the 2025 authors advise infection-prevention measures for patients on "MASP-3 or FD inhibitors" (PMID 40071669).

**Branch — metabolic arm (factor D = adipsin):** "Human adipsin is identical to complement factor D and is expressed at high levels in adipose tissue" (White RT et al., *J Biol Chem* 1992;267(13):9210-3, PMID 1374388). Via AP activity, adipsin/FD generates C3a: "We identify C3a, a peptide generated by adipsin, as a potent insulin secretagogue," and "Animals genetically lacking adipsin have glucose intolerance due to insulinopenia" (Lo JC et al., *Cell* 2014;158(1):41-53, PMID 24995977); in humans, "higher concentrations of circulating adipsin are associated with a significantly lower risk of developing future diabetes" (Gómez-Banoy N et al., *Nat Med* 2019;25(11):1739-47, PMID 31700183). Whether human CFD-deficient patients have metabolic abnormalities is **not demonstrated** in the retrieved case literature (no metabolic phenotype reported in any kindred); this branch is mouse/association evidence.

**Checklist mapping:** molecular pathway — complement alternative pathway, GO:0006957 (complement activation, alternative pathway), within GO:0006956 (complement activation); molecular function lost — GO:0004252 (serine-type endopeptidase activity); cellular compartment — the protein is secreted, acting in GO:0005576 (extracellular region) / blood plasma UBERON:0001969 (blood plasma); cell types — factor D/adipsin is synthesized chiefly by adipocytes CL:0000136 (adipocyte) ("Adipose tissue is a major site of synthesis of human adipsin/complement factor D mRNA," PMID 1374388), with effector consequences for phagocytes such as CL:0000235 (macrophage) and CL:0000576 (monocyte) via lost C3-fragment opsonins (opsonization step, PMID 11724962). Tissue damage in clinical episodes is septic/ischemic (purpura fulminans, necrosis, DIC; PMID 40071669), i.e., damage from uncontrolled infection rather than from complement-mediated autologous injury. No transcriptomic, proteomic, metabolomic, single-cell, or CRISPR-screen studies of the human deficiency were found.

---

## 7. Anatomical Structures Affected

- **Primary compartment:** blood/plasma — UBERON:0000178 (blood), UBERON:0001969 (blood plasma) — the deficiency is of a circulating plasma protease; systemic host defense is what fails.
- **Organs affected during infectious episodes:** meninges (meningitis; the OLS-retrieved term is UBERON:0010743 (meningeal cluster), for which "meninges" is an exact synonym); lungs/pleura (pleuropneumonia, P1 2025); skin (purpuric rash, necrosis requiring grafting); distal limbs (digit and leg amputation, P2); bone (calcaneal osteitis, P2) (PMID 40071669). Multi-organ involvement in septic shock/DIC.
- **Source tissue of the protein:** adipose tissue UBERON:0001013 (adipose tissue) is a major synthesis site (PMID 1374388); hepatocytes CL:0000182 (hepatocyte) and liver UBERON:0002107 (liver) synthesize most other complement components, but hepatic synthesis of FD specifically was not documented in the retrieved sources.
- **Subcellular:** none — factor D is secreted (UniProt "SUBCELLULAR LOCATION: Secreted"); the pathology is extracellular (GO:0005576 (extracellular region)).
- **Lateralization:** not applicable (systemic disease); infection sequelae can be focal/asymmetric (e.g., right lung, right leg in the 2025 patients) but this reflects infection site, not disease biology.

---

## 8. Temporal Development

- **Onset:** congenital at the biochemical level (lifelong absent AP activity); clinical onset is at first severe encapsulated-bacteria infection — reported index ages span 8 years (P2), 13 years (P1, with no infections before then; PMID 40071669), young adulthood (Biesma 2001 "young woman," PMID 11457876), and adulthood (1984 twin, PMID 6568950). Onset of episodes is **acute/fulminant** (septic shock evolving over hours–days).
- **Progression:** no progressive organ degeneration; the course is **episodic** on a stable lifelong substrate. There are no defined disease stages. Between episodes patients are typically well ("No recurrent infections before age 13" for P1; the genotype-positive cousin asymptomatic at 6; PMID 40071669).
- **Remission/critical periods:** each infectious episode either resolves with treatment (potentially with permanent sequelae) or is fatal (1 of 2 siblings in Sprong 2006; PMID 16527897). The critical intervention window is (a) pre-exposure — diagnosis, vaccination, and prophylaxis before the first invasive episode (the rationale for family cascade testing emphasized by Puel 2025: AP evaluation and family studies after severe meningococcal disease lead to "vaccination for encapsulated bacteria and prophylactic antibiotics"), and (b) the first hours of any febrile illness, when empiric antibiotics are lifesaving. Childhood through young adulthood appears to be the highest-risk window, mirroring meningococcal epidemiology, though the case numbers are too small for formal age-risk estimates.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive — HP:0000007 (Autosomal recessive inheritance), annotated by HPO/Monarch (source PMID 11457876: "The mode of inheritance of factor D deficiency is autosomal recessive"). All reported probands are homozygous or compound heterozygous; parents are healthy heterozygotes (both parents of P1 heterozygous for c.119T>G; each parent of P2 carrying one of her two variants; PMID 40071669).
- **Penetrance:** biochemical penetrance (AP50 ≈ 0) appears complete in biallelic individuals; **clinical** penetrance of invasive infection is incomplete and age-dependent — the biallelic cousin in family B remained asymptomatic at age 6 (PMID 40071669), and P1 had no infections before 13. Heterozygotes (partial deficiency, ~half-normal FD) are clinically unaffected (PMID 11457876; the 1984/1989 Dutch family also contained partial-deficiency relatives, PMIDs 6568950, 2687330).
- **Expressivity:** variable — from asymptomatic through recurrent respiratory infection to fatal meningococcal septic shock, within and between families.
- **Anticipation, germline mosaicism, founder effects:** none reported in the retrieved literature. **Consanguinity** contributes (Pakistani-descent consanguineous family A, PMID 40071669; homozygous variants in the Turkish family, PMID 16527897).
- **Epidemiology:** no prevalence or incidence figures exist. GARD's record carries null USA and world estimates, and Orphanet's prevalence-class field could not be retrieved (site bot-gated). The best available quantification is the case count: "Complete factor D (FD) deficiencies have been reported in only seven families in the literature" (abstract) / "only 14 individuals from seven kindreds" (introduction) prior to the two new 2025 kindreds — the paper's internal counts vary slightly (its discussion says "twelve patients in six kindreds" since 1984) (PMID 40071669). Roughly 15–18 reported individuals worldwide as of 2025.
- **Demographics:** reported kindreds are Dutch (PMIDs 6568950, 2687330, 11457876), Turkish (PMID 16527897), Pakistani-descent and French (PMID 40071669); both sexes affected (both 2025 probands were girls; the Biesma proband was a woman). No sex ratio, geographic clustering, or carrier-frequency data exist.

---

## 10. Diagnostics

**Laboratory tests (the diagnostic core):**
- **Hemolytic complement screening:** markedly reduced/absent **AP50** (alternative-pathway hemolytic activity, <10% of normal) with normal or near-normal **CH50**, **C3**, and **C4** — the signature pattern isolating the defect to the AP-specific proteins (factor D, factor B, properdin). 2025 values: P1 CH50 74%/AP50 <10%; P2 CH50 60%/AP50 <10%, C3 and C4 normal (PMID 40071669).
- **Factor D antigen quantification:** undetectable plasma FD (<0.15 µg/mL vs ~5 µg/mL normal pool; PMID 40071669); Orphanet's definition itself includes "undetectable complement factor D plasma concentrations" (ORDO:169467). Caveat: antigen can be normal in "type III" functional deficiency (PMID 29522842 title), so functional assays matter.
- **Complementation/add-back assay:** restoration of AP50 by purified or recombinant factor D (1–2 µg/mL) but not by factor B confirms FD as the missing component (PMIDs 2687330, 11457876, 16527897, 40071669).

**Genetic testing:** CFD sequencing (single-gene or as part of complement/primary-immunodeficiency gene panels — Genomics England PanelApp lists CFD on relevant panels, e.g. [panel 111](https://panelapp.genomicsengland.co.uk/panels/111/gene/CFD) and [panel 398](https://panelapp.genomicsengland.co.uk/panels/398/gene/CFD/)); whole-exome sequencing NCIT:C101295 (Whole Exome Sequencing) identified the 2025 variants. Karyotype/CMA/FISH/mtDNA/repeat testing: not applicable. A locus-specific variant database exists (CFDbase/LOVD, listed by UniProt: https://databases.lovd.nl/shared/genes/CFD).

**Differential diagnosis:** other isolated AP defects with the same AP50-low/CH50-normal pattern — properdin deficiency (X-linked) and factor B deficiency; terminal-pathway (C5–C9) deficiencies also cause Neisseria susceptibility but lower CH50 as well; MASP-3 defects impair pro-FD activation (PMID 27535802). Distinguishing feature: which purified protein restores AP50, plus genetics.

**Screening:** no newborn or population screening exists. **Cascade/family screening after an index case is the key actionable recommendation** — the 2025 authors advocate AP evaluation and family studies after severe meningococcal disease, which in family B found the presymptomatic 4-year-old cousin, who then received prophylaxis and vaccination (PMID 40071669). Clinicians are also advised to screen complement (AP50/CH50) in any patient with invasive meningococcal disease, recurrent Neisseria infection, or infection with an unusual serogroup.

**Biomarkers/imaging/electrophysiology/biopsy:** no disease-specific imaging or histopathology; imaging is that of the presenting infection (e.g., pleuropneumonia).

---

## 11. Outcome / Prognosis

- **Mortality:** case-fatality of individual episodes is substantial — one of two affected siblings died of meningococcal septic shock in the Sprong family (PMID 16527897). No aggregate survival statistics exist (≤18 reported patients).
- **Morbidity/disability:** survivors can carry severe permanent sequelae: finger and leg amputation, skin grafts, osteitis (P2); ~22 months of ventilator dependence (P1) (PMID 40071669).
- **Recovery potential:** full recovery from episodes is possible with prompt treatment; between episodes patients are healthy. With diagnosis, vaccination, and prophylaxis, long asymptomatic intervals are documented (family B cousin; PMID 40071669).
- **Prognostic factors:** speed of recognition and treatment of septic episodes; prior diagnosis of the deficiency (enabling prophylaxis) is plausibly the dominant modifiable prognostic factor, though no formal prognostic studies exist. No validated prognostic biomarkers; FD level itself is diagnostic, not prognostic (heterozygous ~50% levels are not deleterious, PMID 11457876).
- **Quality of life measures:** no disease-specific QoL studies retrieved.

---

## 12. Treatment

No curative or FD-replacement therapy is approved. Management is that of the acute infections plus lifelong infection prevention:

- **Acute episodes:** empiric then culture-directed intravenous antibiotics — NCIT:C15620 (Antibiotic Therapy) — plus source control and critical care (pleural drainage for P1; surgical debridement, grafting, and amputation for P2's necrosis) (PMID 40071669).
- **Prophylaxis (standard of care by analogy with other complement deficiencies and as practiced in the 2025 kindreds):**
  - **Vaccination** against encapsulated bacteria — NCIT:C15346 (Vaccination), NCIT:C96397 (Meningococcal Vaccine): quadrivalent meningococcal ACYW135 conjugate (given to P2 and the cousin), pneumococcal conjugate (20-valent given to the cousin), Hib; "adequate preventive measures including vaccination for encapsulated bacteria and prophylactic antibiotics" (PMID 40071669). Serogroup B meningococcal vaccination is logically indicated (P2's episode was group B despite MenC vaccination) though the paper's quoted text names ACYW135.
  - **Antibiotic chemoprophylaxis** — NCIT:C51993 (Antibiotic Prophylaxis): prescribed to P2 and to the asymptomatic cousin after diagnosis (PMID 40071669).
- **Protein replacement (physiologic rationale, not an established therapy):** trace FD restores AP function in vitro — "full restoration" at 1 µg/mL purified FD (PMID 2687330); "The defect was restored after supplementation with factor D" (PMID 16527897); recombinant FD 2 µg/mL restored AP50 (PMID 40071669). Fresh frozen plasma — NCIT:C89783 (Fresh Frozen Plasma) / NCIT:C140042 (Plasma Transfusion) — would supply FD transiently, but no retrieved source documented FFP use in a CFDD patient, and FD's rapid turnover would limit durability; the 2025 paper describes no FD or plasma replacement for its patients. This should be recorded as *potential/unproven*.
- **Gene therapy / cell therapy / RNA therapy / targeted therapy:** none exists or is in trials for CFDD; no CFDD-specific entries were identified on ClinicalTrials.gov in the retrieved material (no search of the registry returned CFDD trials; stated as a gap rather than verified absence).
- **Pharmacogenomics:** none applicable.
- **Pharmacologic mirror-image (context, not treatment):** therapeutic **inhibition** of factor D recapitulates the deficiency — the oral FD inhibitor **danicopan** (CHEBI:231416 (danicopan); Voydeya) was FDA-approved March 2024 as add-on to ravulizumab/eculizumab for extravascular hemolysis in PNH, and its label carries a boxed warning for "serious and life-threatening infections caused by encapsulated bacteria, including *Neisseria meningitidis*, *Streptococcus pneumoniae*, and *Haemophilus influenzae* type B," with REMS-mandated vaccination ([DailyMed label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ab8d1cbd-a28b-4d49-82ab-5c7460719ac7); [ASCO Post](https://ascopost.com/articles/2024/04-april/danicopan-approved-as-add-on-therapy-to-ravulizumab-or-eculizumab-for-extravascular-hemolysis-in-adults-with-paroxysmal-nocturnal-hemoglobinuria/); [AJMC](https://ajmc.com/view/factor-d-inhibitor-danicopan-approved-as-add-on-therapy-for-pnh); [Drugs.com](https://drugs.com/newdrugs/fda-approves-voydeya-danicopan-add-therapy-extravascular-hemolysis-adults-paroxysmal-nocturnal-6235.html); review of FD as a drug target: PMID 34566967; danicopan PNH review: [PMID 39258779](https://pubmed.ncbi.nlm.nih.gov/39258779/)). This pharmacology independently validates the causal chain in §6, and the 2025 authors explicitly extend their preventive recommendations to "patients on MASP-3 or FD inhibitors" (PMID 40071669).

---

## 13. Prevention

- **Primary prevention of the disease:** not possible (genetic); **genetic counseling** — NCIT:C15240 (Genetic Counseling) — for autosomal recessive recurrence risk (25% per pregnancy for carrier couples), with attention to consanguinity. Carrier and prenatal/preimplantation testing are technically feasible once family variants are known (standard AR-disease practice; no CFDD-specific guideline retrieved).
- **Primary prevention of manifestations (the clinically crucial layer):** vaccination against *N. meningitidis* (ACYW and, by extension, serogroup B), *S. pneumoniae*, and *H. influenzae* type b, plus antibiotic chemoprophylaxis, per the 2025 series' practice and recommendation (PMID 40071669). Prompt empiric antibiotics for any febrile illness.
- **Secondary prevention:** complement screening (CH50 + AP50) of patients with invasive meningococcal/encapsulated-organism disease, and **cascade family testing** of relatives of probands — this identified a presymptomatic child in 2025 who was then vaccinated and given prophylaxis (PMID 40071669).
- **Tertiary prevention:** aggressive management of septic episodes to limit necrosis/amputation and other sequelae; rehabilitation after limb loss or prolonged ventilation.
- **Public health:** routine population meningococcal immunization programs indirectly protect these patients; no CFDD-specific public-health measures exist.

---

## 14. Other Species / Natural Disease

- **Orthologs:** mouse *Cfd* (NCBI Gene ID 11537, chromosome 10; aliases Adn, DF — retrieved via NCBI E-utilities). "Adipsin is the homologue of factor D in rodents" (PMID 1374388). Species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus).
- **Naturally occurring disease in animals:** no naturally occurring factor D deficiency in companion animals or wildlife was found in the retrieved material (OMIA was not successfully queried this session; stated as a search gap rather than verified absence).
- **Comparative biology:** the mouse engineered knockout reproduces the biochemical lesion faithfully (§15), and the adipsin/FD dual identity (complement protease + adipokine) is conserved between human and rodent (PMIDs 1374388, 24995977).
- **Zoonosis/transmission:** not applicable — non-infectious genetic disease (its *triggers* are human-adapted pathogens like *N. meningitidis*).

---

## 15. Model Organisms

- **Mouse knockout (the principal model):** "factor D-deficient mice were generated by gene targeting" (Xu Y et al., *PNAS* 2001;98(25):14577-82, PMID 11724962). Phenotype recapitulation is strong for the biochemistry: "Complement activation could not be initiated in the serum of deficient mice by the alternative pathway activators rabbit erythrocytes and zymosan," and "Kinetics of opsonization of Streptococcus pneumoniae by C3 fragments was much slower in factor D-deficient serum," while "The mutant mice have no apparent abnormality in development and their body weights are similar to those of factor D-sufficient littermates" (PMID 11724962) — mirroring the human pattern of isolated AP failure in otherwise healthy individuals. (The correct MGI accession for mouse *Cfd* could not be confirmed this session — the candidate ID checked resolved to a different gene — so only the NCBI Gene ID 11537 is given.)
- **Metabolic applications of the same knockout:** adipsin-null mice "have glucose intolerance due to insulinopenia," and adipsin-derived C3a is "a potent insulin secretagogue" acting on β cells (Lo JC et al., *Cell* 2014, PMID 24995977); adipsin "preserves beta cells in diabetic mice" (Gómez-Banoy N et al., *Nat Med* 2019, PMID 31700183). These mouse metabolic phenotypes have **no counterpart yet documented in human CFDD patients** — a model-vs-human discordance (or an unexamined human phenotype) worth flagging in the knowledge base.
- **MASP knockout mice** contributed to the pro-FD activation story ("knock-out mice experiments suggested that MASP-1 and/or MASP-3 play important roles in complement pro-factor D (pro-FD) maturation," PMID 27535802; see also Ruseva MM et al. 2014, PMID 24279761).
- **Limitations:** mouse infection-susceptibility to *Neisseria* is a poor model (human-restricted pathogen); the knockout models the biochemical and metabolic consequences rather than the clinical meningococcal phenotype.
- **Other systems:** no zebrafish, Drosophila, C. elegans, organoid, or iPSC disease models were found for CFDD.

---

## Key evidence base (PMIDs retrieved and used)

| PMID | Citation | Role |
|---|---|---|
| 6568950 | Kluin-Nelemans HC et al., Clin Exp Immunol 1984 | first (partial/functional) FD deficiency, adult twin |
| 2687330 | Hiemstra PS et al., J Clin Invest 1989 | "first complete deficiency of factor D"; FD add-back restores AP |
| 11457876 | Biesma DH et al., J Clin Invest 2001 | first CFD mutation (Ser42→stop); AR inheritance; benign heterozygotes; source of the HPO annotations |
| 16527897 | Sprong T et al., Blood 2006 | Turkish family; V213G + C214R; fatal and non-fatal meningococcal septic shock |
| 29522842 | Sng CCT et al., J Allergy Clin Immunol 2018 | "type III" (functionally inert) FD deficiency (no abstract in PubMed record) |
| 40071669 | Puel M et al., Eur J Immunol 2025 | two new kindreds (M40R; c.212+2T>G + C148*); Down-syndrome patient; management details; worldwide case counts |
| 11724962 | Xu Y et al., PNAS 2001 | FD-knockout mouse |
| 1374388 | White RT et al., J Biol Chem 1992 | adipsin = factor D; adipose expression |
| 24995977 | Lo JC et al., Cell 2014 | adipsin/C3a–β-cell axis |
| 31700183 | Gómez-Banoy N et al., Nat Med 2019 | adipsin and human T2D protection |
| 27535802 / 26673137 | Dobó 2016 / Oroszlán 2016 | MASP-3 as exclusive pro-FD activator |
| 34566967 | Barratt & Weitz, Front Immunol 2021 | FD as rate-limiting AP enzyme and drug target |
| 39258779 | danicopan PNH review | FD inhibition pharmacology |

Database sources: [Monarch Initiative API (MONDO:0013487)](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO%3A0013487), [JAX HPO annotations (OMIM:613912)](https://ontology.jax.org/api/network/annotation/OMIM%3A613912), [GARD 17055](https://rarediseases.info.nih.gov/assets/singles/17055.json), [UniProt P00746](https://rest.uniprot.org/uniprotkb/P00746.txt), NCBI Gene via E-utilities (IDs 1675, 11537), EBI OLS4 (all ontology CURIEs), [GeneCards CFD](https://www.genecards.org/card/CFD), [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/111/gene/CFD), [JCI 12023 (Biesma 2001 full text)](https://www.jci.org/articles/view/12023), [PMC11898537 (Puel 2025 full text)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11898537/), [DailyMed Voydeya label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ab8d1cbd-a28b-4d49-82ab-5c7460719ac7).

**Known gaps from this session (not fillable from the sources I could reach):** OMIM full-text entry, ClinVar variant classifications/accessions, gnomAD allele frequencies, Orphanet prevalence class, OMIA animal records, and the MGI accession for mouse *Cfd* were all behind bot-gates or not retrieved; claims in those areas are marked accordingly above rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 24 |
| Quoted claims found in source | 21 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 15 |
| On topic | 7 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26673137` *(abstract only)*: "activated MASP-3 is the exclusive pro-FD activator in resting blood"
  - closest text in source: "Combining our quantitative data, MASP-1 and MASP-2 can be ruled out as direct pro-FD activators in resting blood; however, active MASP-3 is a very likely physiological activator."
- `PMID:40071669`: "patients on MASP-3 or FD inhibitors"
  - closest text in source: "The natural history of patients with inherited complete FD deficiency underscores the necessity of preventive measures against encapsulated bacteria for those receiving therapeutic MASP-3 or FD inhibitors"
- `PMID:31700183` *(abstract only)*: "preserves beta cells in diabetic mice"
  - closest text in source: "In contrast, pharmacological inhibition of DUSP26 improves hyperglycemia in diabetic mice and protects human islet cells from cell death"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:1374388` (4 mentions) - Human adipsin is identical to complement factor D and is expressed at high levels in adipose tissue.
  - shared terms: complement

Weighed against this report's own most characteristic terms: `deficiency`, `complement`, `patient`, `disease`, `infection`, `meningococcal`, `gene`, `cfd`, `family`, `septic`, `neisseria`, `ap50`, `recurrent`, `variant`, `shock`, `episode`, `vaccination`, `found`, `type`, `clinical`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC11898537`: "Complete factor D (FD) deficiencies have been reported in only seven families in the literature"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 40 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613912` (3 mentions)
- `ORDO:169467` (2 mentions), reported as "undetectable complement factor D plasma concentrations"
- `ORPHA:169467` (1 mention), reported as "Orphanet"
- `MIM:613912` (1 mention)

40 of 45 terms resolved to a current term; the rest could not be looked up either way.