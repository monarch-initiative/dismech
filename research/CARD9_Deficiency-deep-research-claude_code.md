---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2027-01-01T19:40:53.900948'
end_time: '2027-01-01T19:50:30.761267'
duration_seconds: 576.86
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: CARD9 Deficiency
  mondo_id: MONDO:0008905
  category: Mendelian
  causal_genes: CARD9
  omim_id: OMIM:212050
  synonyms: candidiasis, familial, 2, autosomal recessive; candidiasis, familial,
    type 2; invasive candidiasis-deep dermatophytosis syndrome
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
  web_search_requests: 2
  num_turns: 28
  total_cost_usd: 1.95823617
  session_id: d27b78bd-0488-49bc-b830-c0869d9a3307
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__get_article_metadata
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 260
  retrieval_calls: 252
  assistant_text_blocks: 1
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
citation_count: 44
reference_validation:
  total_references: 65
  verified: 65
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 17
  relevance_assessed: 65
  on_topic: 58
  validator_version: 0.8.0
term_validation:
  total_terms: 108
  verified: 104
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 71
  labels_matching: 71
  not_configured: 3
  not_configured_terms:
  - OMIM:212050
  - ORPHA:457088
  - MGI:2685628
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CARD9 Deficiency
- **MONDO ID:** MONDO:0008905 (if available)
- **Causal gene(s):** CARD9
- **OMIM:** OMIM:212050
- **Synonyms:** candidiasis, familial, 2, autosomal recessive; candidiasis, familial, type 2; invasive candidiasis-deep dermatophytosis syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CARD9 Deficiency** covering all of the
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

# CARD9 Deficiency (MONDO:0008905; OMIM:212050): Disease Characteristics Report

## Scope and evidence notes

**Summary.** CARD9 deficiency is an autosomal recessive inborn error of immunity caused by biallelic germline variants in **CARD9** (HGNC:16391). It causes severe, persistent or relapsing fungal disease of the skin, central nervous system (CNS), lymph nodes, gut and other organs in otherwise healthy children and adults.

- **Interpretation used.** The disease is defined by MONDO:0008905 and the gene CARD9. The older names ("familial candidiasis type 2") describe only part of the phenotype.
- **How sources were read.**
  - Most evidence comes from PubMed abstracts.
  - Full or partial text was read for PMID:40740345, 30369919, 42346581, 40424070, 26679537 and 30127791.
  - Papers with no PubMed abstract are marked "title only".
- **Quotes** are short fragments from abstracts unless noted. Pages were read through a fetch tool, so check quotes against the source before automated exact matching.
- **Not retrievable.** The OMIM entry, Orphanet epidemiology, the full text of PMID:29890237 (GM-CSF therapy) and the full text of PMID:38758287 (East Asian founder variant).

---

## 1. Disease Information

**Overview.** Inherited CARD9 deficiency underlies invasive fungal disease in people with no other known immune defect. A 2018 review counted 58 patients from 39 kindreds in 14 countries (PMID:30136218). Case-report reviews have since reached 89 patients (PMID:40740345) and 102 patients (PMID:41688856). These reviews overlap and must not be added together.

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0008905 (predisposition to invasive fungal disease due to CARD9 deficiency) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008905) |
| OMIM phenotype / gene | 212050 / 607212 | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/CARD9) |
| Orphanet | ORPHA:457088 | OLS |
| GARD / UMLS / MedGen | 0017795 / C1859353 / 347128 | OLS |
| ICD-10 | D84.8 (narrower mapping) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/457088) |
| MedDRA | 10083959 | Orphadata |
| ICD-11, dedicated MeSH ID | Not retrieved | – |

**Synonyms.**
- From MONDO: candidiasis, familial, 2, autosomal recessive; candidiasis, familial, type 2; CANDF2; invasive candidiasis-deep dermatophytosis syndrome; CARD9 deficiency.
- From [UniProt Q9H257](https://rest.uniprot.org/uniprotkb/Q9H257.txt): Immunodeficiency 103 (IMD103).

**Evidence base.** Disease-level knowledge here is aggregated from published case reports, family studies and case series. It does not come from electronic health records or population registries.

---

## 2. Etiology

### Causal factors
- **Genetic (necessary cause).** Biallelic germline CARD9 variants. In the first family, all four patients were homozygous for Q295X: "All four patients had a homozygous point mutation in CARD9, resulting in a premature termination codon (Q295X)." (PMID:19864672)
- **Infectious (trigger).** Exposure to commensal or environmental fungi determines which disease appears. This is inferred from the complete clinical penetrance overall but "incomplete" penetrance for each individual fungus (PMID:30136218).

### Risk factors
- **Parental consanguinity.** The index family was consanguineous (PMID:19864672). All five patients in a Candida CNS/colitis series were born to consanguineous parents (PMID:25702837).
- **Founder ancestry.** See Section 9.
- **Uniparental disomy.** One patient had segmental uniparental disomy of chromosome 9, with two copies of the maternal mutant allele (PMID:25057046).
- **Allele type and infection type** (statistical associations from small, overlapping case-report datasets):

| Allele | Association | Estimate | PMID |
|---|---|---|---|
| c.883C>T (Q295X) | Candida | OR 10.421 (95% CI 1.849–58.748) | 40740345 |
| c.883C>T (Q295X), homozygous | Candidiasis | OR 1.6 (1.18–2.15) | 30369919 |
| c.865C>T (Q289X) | Trichophyton | OR 5.760 (1.098–30.217) | 40740345 |
| c.865C>T (Q289X), homozygous | Dermatophytosis | OR 1.85 (1.47–2.37) | 30369919 |
| c.865C>T (Q289X) | Dematiaceous fungi | OR 9.653 (2.019–46.153) | 40740345 |
| D274fsX60 | Phaeohyphomycosis | Reported association | 41688856 |

These associations may be confounded by geography, because both alleles and fungi vary by region.

- **Sex and occupation.** No consistent sex effect was found (Section 9). No occupational risk data were found.

### Protective factors
- **Genetic.** No variant is established as protecting against CARD9 deficiency. A truncated CARD9 variant protects against inflammatory bowel disease and acts in a dominant-negative way (PMID:26488816). This is a separate trait.
- **Environmental.** No studies were found.

### Gene–environment interaction
Phialophora phaeohyphomycosis is common in Chinese patients but was absent in the Japanese and Korean patients studied, although they share the c.820dup founder allele. The authors suggest environmental factors as the likely reason (PMID:38758287).

---

## 3. Phenotypes

### Infection spectrum

| Review | N | Main findings |
|---|---|---|
| PMID:41688856 (2026) | 102 | "candidiasis (34.3%), dermatophytosis (27.5%) and phaeohyphomycosis (23.5%)" |
| PMID:40740345 (2025) | 89 (site and pathogen table uses N=82) | Skin 52, CNS 26, lymph nodes 24; Trichophyton 20, Candida 18, dematiaceous fungi 16 |
| PMID:30136218 (2018) | 58 | Up to 52 with invasive fungal disease, 20 of whom also had superficial infections; 6 with superficial disease only |

### Phenotype table

HPO counts come from the [JAX HPO annotation for OMIM:212050](https://ontology.jax.org/api/network/annotation/OMIM:212050). Most of them derive from the North African deep dermatophytosis cohort (PMID:24131138). **They are not representative of all patients.**

| Phenotype | HPO term | Type | Frequency or evidence | Onset, severity and course |
|---|---|---|---|---|
| Invasive fungal infection | HP:0020101 (Invasive fungal infection) | Clinical | Up to 52/58 (PMID:30136218) | Onset 3.5–52 y; severe; relapsing |
| Recurrent fungal infections | HP:0002841 (Recurrent fungal infections) | Clinical | Recurred in 44/45 treatment responders (PMID:30136218) | Chronic, relapsing |
| Mucocutaneous candidiasis | HP:0002728 (Recurrent mucocutaneous candidiasis) | Clinical | Part of core spectrum (PMID:30136218) | Often from childhood; variable |
| Oral thrush | HP:0009098 (Recurrent oral thrush) | Sign | 6/17 (HPO) | Mild to moderate |
| Fungal nail disease | HP:0012203 (Unusual fungal nail infection) | Sign | 20/20 (HPO) | Chronic |
| Deep dermatophytosis | HP:0032515 (Deep dermatophytosis) | Clinical | 13/17 (HPO); 27.5% dermatophytosis overall (PMID:41688856) | Chronic, treatment-resistant |
| Phaeohyphomycosis | HP:6000031 (Phaeohyphomycosis) | Clinical | 23.5% (PMID:41688856) | Recalcitrant; can disfigure or kill |
| Meningitis or meningoencephalitis | HP:0001287 (Meningitis); HP:0032159 (Fungal meningitis) | Clinical | "Occasional" in HPO; CNS site in 26/82 (PMID:40740345) | Severe, often subacute or relapsing |
| Brain abscess | HP:0030049 (Brain abscess) | Clinical | Case reports (PMID:28984994) | Severe |
| Lymph node involvement | HP:0002716 (Lymphadenopathy) | Sign | 24/82 (PMID:40740345) | Chronic |
| Skin nodules, plaques, ulcers | HP:0200036 (Skin nodule); HP:0200035 (Skin plaque); HP:0200042 (Skin ulcer) | Sign | Described in deep dermatophytosis, mostly lower limbs (PMID:42346581) | Progressive |
| Alopecia | HP:0001596 (Alopecia) | Sign | Scarring alopecia, case report (PMID:37426045) | Chronic |
| Colitis | HP:0002583 (Colitis) | Clinical | 2/5 in one series (PMID:25702837); also algal (PMID:29659908) | Moderate to severe |
| Osteomyelitis | HP:0002754 (Osteomyelitis) | Clinical | Case reports (PMID:26521038, 26679537) | Severe |
| Endophthalmitis | No exact HPO match found | Clinical | Case reports (PMID:28984994) | Sight-threatening |
| Sinusitis | HP:0000246 (Sinusitis) | Clinical | Case reports of Alternaria and Aspergillus (PMID:35628702, title only; 43056763) | Severe when invasive |
| Hydrocephalus | HP:0000238 (Hydrocephalus) | Imaging | Case report (PMID:39183049) | Severe |
| Headache | HP:0002315 (Headache) | Symptom | Case report (PMID:39183049) | Variable |

### Laboratory abnormalities

| Abnormality | HPO term | Evidence |
|---|---|---|
| Eosinophilia | HP:0032061 (Severely increased total eosinophil count) | 9/10 (HPO) |
| Raised IgE | HP:0003212 (Increased circulating IgE concentration) | 4/4 (HPO); median 1300 IU/mL in a 48-case review (PMID:30117151) |
| Low Th17 cells | HP:0025832 (Decreased Th17 T cell proportion) | Reported (PMID:19864672, 23335372), but **not universal**: normal in PMID:24704721, 27777981 and 25933095 |
| Low iron | HP:0040303 (Decreased circulating iron concentration) | 10/14 (HPO) |
| Routine CD4, CD8, B and NK counts | – | Abnormal in 0/17 each (HPO) |

### Quality of life
No EQ-5D, SF-36 or other standardized data were found. Likely burdens, inferred from the clinical reports, include chronic disfiguring skin disease, neurological disability, visual loss, repeated surgery and prolonged antifungal therapy.

---

## 4. Genetic/Molecular Information

### Gene
- **CARD9**, caspase recruitment domain family member 9: HGNC:16391, NCBI Gene 64170, 9q34.3, Ensembl ENSG00000187796, UniProt Q9H257 (536 aa), MANE transcript NM_052813.5 ([HGNC](https://rest.genenames.org/fetch/symbol/CARD9); [UniProt](https://rest.uniprot.org/uniprotkb/Q9H257.txt)).
- **Domains (UniProt):** CARD, residues 6–98; autoinhibitory linker, 99–116; coiled-coil regions, 117–277 and 332–419.

### Variant spectrum
- 43 distinct alterations were identified in 102 patients. "the three most frequent mutations were D274fsX60 (21.6%), Q289X (17.7%) and Q295X (12.8%)" (PMID:41688856).
- In 2018, 49 of 58 patients were homozygous and 9 were compound heterozygous, across 22 variants (PMID:30136218).
- Classes include nonsense, missense, frameshift, splice-site and in-frame deletion.

| Variant | Class | ClinVar | Frequency shown in ClinVar | Key evidence |
|---|---|---|---|---|
| c.883C>T, p.Gln295Ter | Nonsense | Pathogenic ([VCV000003406](https://www.ncbi.nlm.nih.gov/clinvar/variation/3406/)) | gnomAD exomes 0.00001; ExAC 0.00003 | Loss of protein, impaired dectin-1 signaling (PMID:19864672) |
| c.865C>T, p.Gln289Ter | Nonsense | Pathogenic ([VCV000088852](https://www.ncbi.nlm.nih.gov/clinvar/variation/88852/)) | gnomAD 0.00001; ExAC 0.00002 | North African founder (PMID:24131138) |
| c.820dup, p.Asp274fs (also written c.819_820insG, D274fsX60) | Frameshift | Pathogenic/Likely pathogenic ([VCV001698432](https://www.ncbi.nlm.nih.gov/clinvar/variation/1698432/)) | None listed | East Asian founder (PMID:38758287); no CARD9 expression (PMID:33180249) |
| c.271T>C, p.Tyr91His | Missense | Conflicting classifications ([VCV000636956](https://www.ncbi.nlm.nih.gov/clinvar/variation/636956/)) | gnomAD 0.00002 | Hypomorphic; impaired RASGRF1 binding (PMID:26521038) |
| c.1118G>C, p.Arg373Pro | Missense | Uncertain significance ([VCV000088851](https://www.ncbi.nlm.nih.gov/clinvar/variation/88851/)) | TOPMed 0.00002; the listed 1000 Genomes value (0.0006) cites a different minor allele, so it may not apply | Compound heterozygote with cytokine defect (PMID:33558980) |
| p.Arg70Trp | Missense | Not located | – | Turkish founder; blocks BCL10/MALT1 recruitment (PMID:30429846) |
| c.301C>T, p.Arg101Cys; c.302G>T, p.Arg101Leu | Missense | Not checked | – | Deep dermatophytosis (PMID:24131138, 31222666) |
| c.170G>A, p.Arg57His | Missense | Not checked | – | Candida meningoencephalitis (PMID:26679537) |
| c.1434+1G>C | Splice | Not checked | – | No functional CARD9–BCL10–MALT1 complex (PMID:34791587) |
| c.184G>A and c.288C>T | Splice-altering exonic | Not checked | – | Adult-onset endophthalmitis (PMID:28984994) |
| c.673A>T, p.Lys225Ter | Nonsense | Not checked | – | Invasive Candida; loss of Th17 immunity (PMID:42018653) |

**Curation caution.** The same duplication appears in the literature as c.820dup, c.820dupG and c.819_820insG. PMID:40740345 counts these as separate variants, which understates its frequency.

### Functional consequence
- **Origin.** All reported disease variants are germline. No somatic disease was found.
- **Mechanism.** Loss of function or hypomorphic function.
- **A caveat from experts.** The 2018 review noted: "Paradoxically, none of the mutant alleles has been experimentally demonstrated to be loss-of-function." (PMID:30136218). Later and parallel work has characterized individual alleles such as R70W (PMID:30429846), K225* (PMID:42018653) and c.1434+1G>C (PMID:34791587).
- **Possible dominant interference in vitro.** R70W "abrogated NF-κB activation by WT CARD9" in overexpression assays (PMID:30429846). Human inheritance is nevertheless recessive.

### Modifiers, epigenetics, chromosomal changes
- **Modifier genes:** none established. One patient had homozygous variants in both MYD88 and CARD9. The authors interpreted this as two monogenic disorders rather than digenic inheritance (PMID:30837984).
- **Epigenetics:** no disease-relevant data were found.
- **Chromosomal:** segmental uniparental disomy of chromosome 9 in one patient (PMID:25057046). ClinVar also lists copy-number variants that include CARD9.

---

## 5. Environmental Information

- **Toxins, lifestyle:** no established contribution was found.
- **Infectious agents:** these are the essential trigger. In 2018, 50 of 52 patients with invasive disease had a single causal fungus, and "all the causal fungi belonged to the phylum Ascomycota" (PMID:30136218). Later reports widen the range to Mucorales and algae.

| Group | Organisms | Evidence |
|---|---|---|
| Yeasts | NCBITaxon:5476 (Candida albicans); NCBITaxon:42374 (Candida dubliniensis); *C. glabrata* | PMID:19864672, 23335372, 25702837 |
| Dermatophytes | NCBITaxon:5551 (Trichophyton rubrum); other *Trichophyton* species | PMID:25372963, 37426045 |
| Dematiaceous fungi | NCBITaxon:5970 (Exophiala dermatitidis); NCBITaxon:91928 (Exophiala spinifera); NCBITaxon:39412 (Phialophora verrucosa); NCBITaxon:59586 (Corynespora cassiicola) | PMID:25057046, 29080677 |
| Molds | NCBITaxon:746128 (Aspergillus fumigatus); NCBITaxon:561152 (Scopulariopsis brevicaulis) | PMID:27777981; 42271179 and 40036705 (titles only) |
| Mucorales | NCBITaxon:713888 (Mucor irregularis) | PMID:30187457 (title only) |
| Dimorphic | NCBITaxon:37727 (Talaromyces marneffei) | PMID:34234782 (title only) |
| Algae (not fungi) | NCBITaxon:3112 (Prototheca zopfii) | PMID:29659908 |
| Mycobacteria, as co-infection | NCBITaxon:1767 (Mycobacterium intracellulare) | PMID:42068233, 41041311 |

Mycobacterial disease is not a defining feature: "Susceptibility to mycobacterial infection has not been considered a defining feature of CARD9 deficiency" (PMID:42068233).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic CARD9 variants** lead to absent, truncated or functionally impaired CARD9 protein. *Demonstrated in patients (PMID:19864672, 23335372, 27777981).*
2. **Defective CARD9** results in failed signal relay from C-type lectin receptors, such as dectin-1, that detect fungal components. *Demonstrated in reconstituted mouse cells and patient cells (PMID:19864672, 16862125).*
3. **Failed relay** leads to one or both of these downstream defects, depending on the allele:
   - **3a.** Impaired BCL10–MALT1 recruitment, resulting in reduced NF-κB activation. *Demonstrated for R70W in vitro (PMID:30429846).*
   - **3b.** Impaired RASGRF1 binding, resulting in reduced ERK activation and GM-CSF. *Demonstrated for Y91H, where BCL10/MALT1 complexing was intact (PMID:26521038).*
4. **Reduced signaling** results in low production of cytokines and chemokines by monocytes, dendritic cells and microglia. *Demonstrated in patient cells and mice (PMID:25702837, 29080677, 30996332).*
5. **The cytokine and chemokine defect** then branches:
   - **5a. CNS and deep-organ branch.** Low chemokines (CXCL1 and others) cause poor neutrophil recruitment to infected tissue. *Demonstrated in mice and in patient cerebrospinal fluid (PMID:26679537, 30996332).*
   - **5b. Mucocutaneous branch.** Low IL-6, IL-23 and IL-1β cause weak Th17 differentiation. *Shown in mice and patient cells; not present in every patient (PMID:17450144, 42018653).*
   - **5c. Neutrophil killing branch.** Intrinsic failure to kill unopsonized Candida. *Demonstrated in patient neutrophils (PMID:23335372, 25933095).*
6. **These defects** lead to uncontrolled fungal growth and persistence in tissue. *Demonstrated in mice; inferred in humans from pathology and clinical course.*
7. **Persistent fungal growth** results in chronic inflammation, granulomas, abscesses and tissue destruction, which cause meningoencephalitis, deep dermatophytosis, phaeohyphomycosis, colitis and osteomyelitis. *Partly inferred.*

### Molecular pathways
- CARD9 is a cytoplasmic adaptor held inactive by autoinhibition. Phosphorylation or TRIM62 ubiquitination activates it, and it then assembles a filament with BCL10 and MALT1 ([UniProt](https://rest.uniprot.org/uniprotkb/Q9H257.txt)).
- TRIM62 ubiquitinates CARD9 at K125. Trim62-deficient mice are also prone to fungal infection (PMID:26488816). USP15 reverses this modification (PMID:33093067).
- R101C disrupts an activation switch in which "phosphorylation of S104 releases CARD9" from autoinhibition (PMID:38489265).
- **Conflicting evidence on NF-κB.** Gross et al. found that Card9 "regulates Bcl10-Malt1-mediated NF-kappaB activation" (PMID:16862125). Jia et al. found that "CARD9 is dispensable for NF-κB activation induced by Dectin-1 ligands" and instead drives ERK via RASGRF1 and H-Ras (PMID:25267792). Different ligands, cells and alleles may explain this.

**GO terms:**
- GO:0002223 (stimulatory C-type lectin receptor signaling pathway)
- GO:0032449 (CBM complex)
- GO:0007249 (canonical NF-kappaB signal transduction)
- GO:0070374 (positive regulation of ERK1 and ERK2 cascade)
- GO:0001819 (positive regulation of cytokine production)
- GO:0061760 (antifungal innate immune response)
- GO:0050832 (defense response to fungus)
- GO:0072539 (T-helper 17 cell differentiation)
- GO:1990266 (neutrophil migration)
- GO:0070947 (neutrophil-mediated killing of fungus)

### Cell types

| Cell | CL term | Role and defect |
|---|---|---|
| Neutrophil | CL:0000775 (neutrophil) | Absent from infected tissue despite normal blood counts (PMID:27777981); selective Candida killing defect (PMID:23335372) |
| Microglia | CL:0000129 (microglial cell) | "Microglia-specific Card9 deletion impaired the production of IL-1β and CXCL1 and neutrophil recruitment" (PMID:30996332, mouse) |
| Monocyte | CL:0000576 (monocyte) | Low cytokine response to fungi (PMID:33558980) |
| Dendritic cell | CL:0000451 (dendritic cell) | Poor response to curdlan and fungi (PMID:25702837) |
| Macrophage | CL:0000235 (macrophage) | Defective conidial killing in knockout mice (PMID:27421992) |
| Th17 cell | CL:0000899 (T-helper 17 cell) | Low numbers; recent evidence suggests a CD4+ T-cell-intrinsic component (PMID:42018653) |
| Eosinophil | CL:0000771 (eosinophil) | Raised in blood; causal role unknown |

### Points of disagreement
- **Is the neutrophil defect intrinsic?** For *Candida*, patient neutrophils kill poorly, independent of reactive oxygen species (PMID:23335372). For *Aspergillus*, "Neutrophil phagocytosis, killing, and oxidative burst against Aspergillus fumigatus were intact" (PMID:27777981). The defect appears specific to fungus and opsonization state.
- **Is neutrophil migration intrinsic?** Chemotaxis itself is intact in patients (PMID:27777981) and Card9-independent in mice (PMID:26679537). Low tissue chemoattractants are the better-supported explanation.
- **Are neutrophils always absent?** In a newer mouse model, neutrophils were recruited by day 4 (PMID:40424070). The authors attribute the difference partly to sampling time.

### Tissue damage, metabolism and omics
- **Tissue damage.** Y91H mice develop cerebral multinucleated giant cells and granulomas, as humans do (PMID:40424070).
- **Transcriptomics.** One comparative study examined chromoblastomycosis and phaeohyphomycosis in CARD9-mutant settings (PMID:36159827).
- **Metabolic, epigenetic, proteomic, lipidomic, spatial and CRISPR data.** No disease-specific findings were retrieved.

---

## 7. Anatomical Structures Affected

| Level | Structure | Notes |
|---|---|---|
| Primary | UBERON:0002097 (skin of body) | Most common site: 52/82 (PMID:40740345) |
| Primary | UBERON:0001017 (central nervous system); UBERON:0000955 (brain); UBERON:0002360 (meninx) | 26/82 (PMID:40740345) |
| Primary | UBERON:0000029 (lymph node) | 24/82 (PMID:40740345) |
| Primary | UBERON:0001705 (nail) | 20/20 in HPO data |
| Secondary | UBERON:0001155 (colon) | PMID:25702837, 29659908 |
| Secondary | UBERON:0001474 (bone element) | PMID:26679537 |
| Secondary | UBERON:0000970 (eye) | PMID:28984994 |
| Secondary | UBERON:0002107 (liver) | PMID:43113858 |
| Secondary | UBERON:0002240 (spinal cord) | PMID:35794021 |
| Uncommon | UBERON:0002048 (lung) | Aspergillosis is typically extrapulmonary (PMID:27777981); a pulmonary *A. nomius* case exists (PMID:31940125) |

- **Subcellular:** GO:0005737 (cytoplasm) and GO:0032449 (CBM complex). Patient neutrophils also showed abnormal phagolysosomes (PMID:23335372).
- **Lateralization:** no consistent pattern was reported.

---

## 8. Temporal Development

- **Onset.** Invasive disease began between 3.5 and 52 years in the 2018 review (PMID:30136218). In the 2025 review, 58.43% developed disease in childhood or adolescence (PMID:40740345).
- **HPO onset terms:** HP:0011463 (Childhood onset); HP:0003621 (Juvenile onset); HP:0025708 (Early young adult onset).
- **Genotype effect.** Y91H disease presented later: "sCNSc had onset in adulthood (median, 38 years)" (PMID:26521038).
- **Onset pattern.** Usually insidious and chronic. One patient had facial lesions for 37 years before diagnosis (PMID:33180249).
- **Course.** Lifelong susceptibility with relapses. "IFD recurred in 44 of 45 patients who responded to treatment" (PMID:30136218). Recurrence has been seen five years after complete remission off therapy (PMID:43118830).
- **Stages.** No formal staging system exists. Superficial infection often precedes invasion. One patient had childhood onychomycosis and thrush before fatal Candida meningitis at 23 (PMID:39183049).
- **Remission.** Treatment-induced. No evidence of lasting spontaneous remission was found.
- **Window for intervention.** Pre-symptomatic relatives identified by family testing (PMID:33558980).

---

## 9. Inheritance and Population

- **Prevalence and incidence.** Unknown. NORD states: "The exact frequency of this condition in the general population is unknown." ([NORD](https://rarediseases.org/rare-diseases/card9-deficiency/), updated February 2025).
- **Inheritance.** HP:0000007 (Autosomal recessive inheritance) (PMID:24131138).
- **Penetrance.** "The clinical penetrance of CARD9 deficiency is complete, but penetrance is incomplete for each of the fungi concerned." (PMID:30136218). Two findings qualify this:
  - Y91H shows "variable penetrance and expressivity" (PMID:26521038).
  - Two biallelic siblings aged 8 and 10 were still asymptomatic despite the same cellular defect (PMID:33558980). Penetrance may therefore be age-dependent.
- **Expressivity.** Highly variable, from nail disease to fatal CNS infection.
- **Anticipation and germline mosaicism.** No evidence found. Anticipation is not expected for this mechanism.
- **Carrier frequency.** No direct estimate was found. ClinVar-displayed allele frequencies for Q289X and Q295X are about 0.00001–0.00003. Founder populations are likely to be higher.

### Founder effects

| Variant | Population | Evidence |
|---|---|---|
| Q289X | Algeria, Tunisia | 15 patients from 7 families; "due to a founder effect" (PMID:24131138) |
| c.820dup | Japan, Korea, China | Shared 10 kb haplotype; "estimated to have lived less than 4,000 years ago" (PMID:38758287) |
| R70W | Turkey | Common haplotype in five families (PMID:30429846) |
| Y91H | French Canadians | Founder effects with allelic imbalance (PMID:26521038) |

### Demographics
- **Geography.** China 38.20%, Algeria 13.48% and Iran 11.24% of 89 patients (PMID:40740345). Publication bias is likely.
- **Sex.** Roughly equal: 30 male and 30 female in one review (PMID:30369919), and about 54–56% male in another (PMID:40740345).
- **Age.** Mean 34.3 years, range 4–91 (PMID:30369919).

---

## 10. Diagnostics

### When to suspect
"Previously healthy patients with unexplained invasive fungal infection, at any age, should be tested" (PMID:30136218). Strong clues include:
- CNS candidiasis without the usual risk factors
- deep dermatophytosis
- *Exophiala* invasive disease (PMID:33558980)
- recalcitrant phaeohyphomycosis (PMID:36527168)
- extrapulmonary aspergillosis (PMID:27777981)
- unexplained systemic or visceral protothecosis (PMID:29659908)

### Laboratory and functional tests
- **IgE.** Serum IgE separated patients from fungal-infected controls with an AUC of 0.94 in one review (PMID:30117151). This has not been validated prospectively.
- **Eosinophil count.** Often raised (Section 3).
- **Functional assays.** Cytokine release by blood cells or monocytes after fungal stimulation. This can also help in asymptomatic carriers of two variants (PMID:33558980).
- **CARD9 protein.** May be normal. In one child "Normal CARD9 mRNA and protein expression were found" despite defective function (PMID:33558980). Normal expression does not exclude the disease.
- **Th17 count.** A normal result does not exclude the disease (PMID:24704721).
- **Cerebrospinal fluid.** One child had <1% neutrophils, 22% eosinophils, low glucose and β-D-glucan >500 (PMID:26679537, full text).

### Imaging and pathology
- Brain lesions are "often misinterpreted radiologically as brain malignancies" (PMID:26521038).
- Deep dermatophytosis needs biopsy with fungal stains (PAS, GMS), culture and, where available, molecular identification (PMID:42346581).
- Pulmonary function, cardiac and electrophysiology tests have no specific diagnostic role that was found.

### Genetic testing
- **Recommended approach (synthesis).** Sequence CARD9 directly, or use an inborn-errors-of-immunity panel or NCIT:C101295 (Whole Exome Sequencing). Confirm that variants are biallelic by testing the parents.
- **Exome sequencing** has identified CARD9 variants in atypical presentations (PMID:29659908). Genome sequencing should add value for intronic and structural variants, though no comparative yield study was found.
- **Include splice regions.** Apparently synonymous variants can alter splicing (PMID:28984994).
- **Microarray** is a secondary test for suspected uniparental disomy or deletion.
- **Karyotype, FISH, mitochondrial and repeat-expansion testing** are not indicated by the known variant spectrum.
- **Yield.** In a Turkish cohort with invasive fungal infection or chronic mucocutaneous candidiasis, "a disease-causing CARD9 mutation was identified in 2 (6.6%) patients" of 30 (PMID:41410803).

### Criteria and differential diagnosis
No dedicated society diagnostic criteria were found.

| Condition | Distinguishing point |
|---|---|
| MONDO:0015279 (chronic mucocutaneous candidiasis), from IL17RA, IL17F, STAT1 or other defects | Genetic testing separates these causes (PMID:24240291) |
| MONDO:0007818 (hyper-IgE recurrent infection syndrome 1, autosomal dominant) | STAT3 variants also predispose to deep dermatophytosis (PMID:41104791) |
| MONDO:0018305 (chronic granulomatous disease) | Oxidative burst is abnormal there, but intact in CARD9 deficiency (PMID:27777981) |
| Cutaneous tuberculosis, leishmaniasis, sporotrichosis, pyoderma gangrenosum, sarcoidosis | Mimic deep dermatophytosis; separated by histology and microbiology (PMID:42346581) |
| Brain tumor | Mimics CNS candidiasis on imaging (PMID:26521038) |

### Screening
Newborn screening for this disease was not identified. Cascade testing of siblings is supported (PMID:33558980).

---

## 11. Outcome/Prognosis

| Source | Mortality or survival |
|---|---|
| PMID:30136218 (N=58) | 10 deaths from invasive disease at ages 12–39; 81% alive at last follow-up, aged 6.5–75 |
| PMID:30369919 (45 with known outcome) | 24.4% died |
| PMID:40740345 (N=89) | 17.98% died (16 patients); 38.20% complete remission |
| PMID:24131138 (17 with deep dermatophytosis) | 4 died, aged 28, 29, 37 and 39 |
| PMID:36527168 (10 with phaeohyphomycosis) | 4 died, 2 progressed, 3 improved, 1 cured |

Five-year or ten-year survival and life expectancy have not been reported. PMID:40740345 is internally inconsistent: its Results give 16 deaths among 89 patients, while its Discussion gives 13 among 82.

**Prognostic factors**
- CNS, bloodstream and visceral infection account for most deaths (PMID:40740345).
- Q289X and Q295X carriers had higher mortality, 24% versus 0%, in a 48-case review (PMID:30117151). This is a small, confounded comparison.
- Delayed diagnosis was linked to death in one Q295X case (PMID:34666665).

**Complications**
- Necrotic myelitis and cerebral vasculitis (PMID:35794021)
- Hydrocephalus and fatal shunt infection (PMID:39183049)
- Leg amputation (PMID:37804063)

**Recovery.** Good recovery is possible. A boy with cerebral phaeohyphomycosis had "near complete neurological and radiological recovery" at one year after surgery and antifungals (PMID:33872781). Standardized disability and quality-of-life data are not available.

---

## 12. Treatment

No randomized trials were found. Treatment is "empirical and based on antifungal therapies and the surgical removal of fungal masses" (PMID:30136218).

### Antifungal drugs — NCIT:C15704 (Antifungal Therapy)

| Drug | Terms | Evidence |
|---|---|---|
| Posaconazole | NCIT:C61500 (Posaconazole); CHEBI:64355 (posaconazole) | Complete remission of extensive dermatophytosis within 3 months (PMID:25372963); suggested first-line for phaeohyphomycosis (PMID:36527168) |
| Voriconazole | NCIT:C1707 (Voriconazole); CHEBI:10023 (voriconazole) | Worked for *Phialophora* after amphotericin B failed (PMID:40289075) |
| Itraconazole | NCIT:C1138 (Itraconazole); CHEBI:6076 (itraconazole) | Used for deep dermatophytosis, with variable success (PMID:42346581) |
| Terbinafine | NCIT:C48019 (Terbinafine); CHEBI:9448 (terbinafine) | Used for deep dermatophytosis (PMID:42346581, 41104791) |
| Fluconazole | NCIT:C500 (Fluconazole); CHEBI:46081 (fluconazole) | Candida infection recurred after a 6-month course in one child (PMID:26679537) |
| Amphotericin B | NCIT:C238 (Amphotericin B); CHEBI:2682 (amphotericin B); NCIT:C1566 (Liposomal Amphotericin B) | Reserved for life-threatening or CNS disease (PMID:42346581) |
| Flucytosine | NCIT:C501 (Flucytosine); CHEBI:5100 (flucytosine) | Listed in combination regimens (PMID:40740345) |
| Caspofungin | NCIT:C28910 (Caspofungin); CHEBI:474180 (caspofungin) | Child with hepatic candidiasis improved after switching from an azole, with G-CSF added (PMID:43113858) |
| Fosmanogepix (investigational) | NCIT:C155900 (Fosmanogepix) | Radiographic improvement with posaconazole in orbital *Aspergillus* (PMID:43056763) |

**Susceptibility testing matters.** Melanized fungi from CARD9-deficient patients had higher geometric mean MICs for posaconazole, amphotericin B and fluconazole, and lower for terbinafine. The authors suggest caspofungin with amphotericin B or itraconazole as a preferred combination in refractory infection (PMID:40021530). This is laboratory evidence and sits uneasily with the clinical preference for posaconazole.

### Cytokine therapy
- **GM-CSF**, NCIT:C1492 (Sargramostim): "We report complete clinical remission with adjunctive GM-CSF therapy" in relapsing Candida meningoencephalitis (PMID:24704721). A second patient also responded (PMID:26521038).
- **G-CSF**, NCIT:C1474 (Filgrastim): remission in a Q295X patient, with improved IL-17 secretion (PMID:26658378), and in a child with D274fsX60 (PMID:32113042).
- **Limits.** A later review states that "these approaches may not be effective for all patients" and links this to variant type (PMID:30127791, full text). The underlying study (PMID:29890237) was not accessible. NORD also describes excessive inflammation with GM-CSF in one patient whose lesion had not been surgically removed.
- **Interferon gamma**, NCIT:C100089 (Interferon Gamma-1b): isolated use only. Efficacy cannot be judged.

### Hematopoietic cell transplantation — NCIT:C15431 (Hematopoietic Cell Transplantation)
- Two patients with R101L and R101C and refractory dermatophytosis were transplanted at 25 and 44 years. Both were in complete remission and off antifungals after more than three years (PMID:31222666).
- One needed a second transplant for "severe amegakaryocytic thrombocytopenia".
- One other patient, treated with double umbilical cord transplantation, died (tabulated in PMID:40740345).
- With so few cases, transplant is best reserved for selected refractory patients.

### Surgery and other measures
- NCIT:C15329 (Surgical Procedure) and NCIT:C51682 (Debridement): abscess drainage (PMID:37426045), excision of cerebral lesions (PMID:33872781), lung resection (PMID:31940125).
- NCIT:C168483 (Ventriculoperitoneal Shunt Placement): for hydrocephalus (PMID:39183049).
- Photodynamic therapy as an adjunct: one report (PMID:40922126, title only).
- **Gene therapy and RNA therapy:** none were found for this disease.
- **Rehabilitation:** no disease-specific studies. Neurorehabilitation would follow general practice.
- **Pharmacogenomics:** no CARD9-specific data were retrieved.

### Trials
- [NCT01386437](https://clinicaltrials.gov/study/NCT01386437): natural history of immune problems leading to fungal infection, including CARD9. Recruiting when checked.
- [NCT04966585](https://clinicaltrials.gov/study/NCT04966585): posaconazole in Crohn's disease with the CARD9 S12N risk allele. Terminated, and **not** a trial of CARD9 deficiency.

### Suggested strategy (synthesis of the sources above, not a published guideline)
1. Identify the fungus and test its susceptibility.
2. Start mold-active or Candida-directed therapy according to site, and remove or drain accessible foci.
3. Continue long-term maintenance, because relapse is the rule.
4. For persistent CNS Candida disease, consider adjunctive GM-CSF or G-CSF (PMID:30136218).
5. Discuss transplantation for refractory disease.

---

## 13. Prevention

- **Primary.** The genetic condition cannot be prevented after conception. Reproductive options follow general practice for autosomal recessive disease with known familial variants.
- **Secondary.** Test siblings and relatives. Authors advise testing asymptomatic relatives of all ages (PMID:33558980).
- **Tertiary.** Maintenance antifungal therapy. NORD advises treatment until a good response, "followed by maintenance (prophylactic) dosing", and notes that "The optimal duration of antifungal treatment has not been established." ([NORD](https://rarediseases.org/rare-diseases/card9-deficiency/))
- **Prophylaxis evidence.** Voriconazole was continued as prophylaxis after remission in one patient (PMID:37881270). Long-term prophylaxis was also recommended in the MYD88/CARD9 case (PMID:30837984). No controlled data exist.
- **Genetic counseling**, NCIT:C15240 (Genetic Counseling): standard autosomal recessive risk of 25% for each full sibling of an affected child. Uniparental disomy lowers the recurrence risk and should be checked when only one parent is a carrier.
- **Immunization.** No disease-specific vaccine or vaccine guidance was found.
- **Behavioral and environmental measures.** No studies were found. Prompt treatment of superficial fungal infection and care with soil- or plant-contaminated wounds are reasonable but unproven.
- **Population screening.** No program was identified.

---

## 14. Other Species / Natural Disease

- **Natural disease.** No naturally occurring CARD9 deficiency in companion animals or wildlife was found. OMIA was not searched directly. No breed (VBO) data apply.
- **Orthologs (NCBI Gene):**
  - Mouse *Card9*: 332579 (MGI:2685628), NCBITaxon:10090 (Mus musculus)
  - Rat: 64171
  - Dog: 607492
  - Zebrafish: 796425
- **Conservation.** The dectin-1–CARD9 antifungal pathway is shared by mice and humans (PMID:16862125, 19864672). Porcine CARD9, BCL10 and MALT1 have been studied in vitro (PMID:31751629).
- **Difference between species.** CARD9 regulates immunity to bacteria, fungi and viruses in animal models, but human deficiency points to "a highly specific role" in antifungal defense (PMID:30127791).
- **Transmission.** The disease is genetic and not contagious. Some dermatophytes are zoonotic, but no CARD9-specific zoonotic data were found.

---

## 15. Model Organisms

| Model | Challenge | Findings | PMID |
|---|---|---|---|
| Card9-/- mouse | Zymosan, *Candida* | Loss of dectin-1-driven myeloid activation and antifungal immunity | 16862125 |
| Card9-/- mouse | *C. albicans*, brain | Uncontrolled brain candidiasis with reduced neutrophils and chemokines | 26679537 |
| Microglia-specific *Card9* deletion | *C. albicans*, brain | Less IL-1β and CXCL1, fewer neutrophils, more fungus | 30996332 |
| Y91H knock-in and Card9-/- mice | Genotype-titrated *C. albicans* | "CARD9-deficient mice had predominantly CNS involvement, with neurological symptoms appearing late during infection"; granulomas in Y91H mice | 40424070 |
| R101C knock-in mouse | Dermatophyte, skin | "Card9 R101C mice fail to control dermatophyte infection in the skin" | 38489265 |
| Card9-/- mouse | *Phialophora verrucosa* | Higher fungal burden, dissemination, lower survival, no Th17 differentiation | 27421992 |
| Card9-/- mouse | *Aspergillus*, skin | Persistent cutaneous infection | 33180249 |
| Card9-/- mouse | Vulvovaginal *Candida* | Exacerbated disease, impaired IL-17 (title only) | 40118504 |

**Cell systems.** Patient-derived monocytes, dendritic cells, neutrophils and T cells (PMID:25702837, 23335372, 42018653), and HEK reporter cells for variant testing (PMID:30429846).

**How well models match humans.** They reproduce the brain tropism, chemokine and Th17 defects, and the susceptibility to dematiaceous fungi and dermatophytes.

**Limitations**
- Infection is usually by intravenous or local injection, not natural exposure.
- Sampling time changes the neutrophil findings (PMID:40424070).
- Some Card9-/- mice develop skull deformity, which is not a typical human feature (PMID:40424070, full text).
- Genetic background differs between strains: Y91H on C57BL/6N, knockout on C57BL/6J (PMID:40424070, full text).

**Uses.** Testing allele-specific effects, CNS immune recruitment and adjunctive cytokine therapy.

**Resources.** MGI:2685628 and the [Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/MGI:2685628).

---

## Key gaps and curation cautions

1. **Prevalence, carrier frequency and standardized quality-of-life data** are absent.
2. **Most frequencies are biased** by case-report publication and founder cohorts.
3. **PMID:40740345 has several internal inconsistencies** (N of 89 versus 82, deaths, and patient identifiers for treatments). Use its counts cautiously.
4. **ClinVar lags behind the literature** for some missense variants. Y91H is "conflicting" and R373P is "uncertain".
5. **Th17 deficiency should not be curated as universal.**
6. **The CARD9 S12N polymorphism** is linked to allergic bronchopulmonary aspergillosis (PMID:29777223) and should not be curated as causing this disease.
7. **Treatment evidence** is limited to case reports and small series.

*Session note: the tracking issue required by your global instructions was not created, because GitHub commands were not permitted in this run.*

---

## Principal references

| PMID | Citation | DOI |
|---|---|---|
| [19864672](https://pubmed.ncbi.nlm.nih.gov/19864672/) | Glocker, N Engl J Med 2009 | 10.1056/NEJMoa0810719 |
| [23335372](https://pubmed.ncbi.nlm.nih.gov/23335372/) | Drewniak, Blood 2013 | 10.1182/blood-2012-08-450551 |
| [24131138](https://pubmed.ncbi.nlm.nih.gov/24131138/) | Lanternier, N Engl J Med 2013 | 10.1056/NEJMoa1208487 |
| [24704721](https://pubmed.ncbi.nlm.nih.gov/24704721/) | Gavino, Clin Infect Dis 2014 | 10.1093/cid/ciu215 |
| [25057046](https://pubmed.ncbi.nlm.nih.gov/25057046/) | Lanternier, J Infect Dis 2015 | 10.1093/infdis/jiu412 |
| [25702837](https://pubmed.ncbi.nlm.nih.gov/25702837/) | Lanternier, J Allergy Clin Immunol 2015 | 10.1016/j.jaci.2014.12.1930 |
| [26521038](https://pubmed.ncbi.nlm.nih.gov/26521038/) | Gavino, J Allergy Clin Immunol 2016 | 10.1016/j.jaci.2015.09.016 |
| [26658378](https://pubmed.ncbi.nlm.nih.gov/26658378/) | Celmeli, Pediatr Infect Dis J 2016 | 10.1097/INF.0000000000001028 |
| [26679537](https://pubmed.ncbi.nlm.nih.gov/26679537/) | Drummond, PLoS Pathog 2015 | 10.1371/journal.ppat.1005293 |
| [27777981](https://pubmed.ncbi.nlm.nih.gov/27777981/) | Rieber, JCI Insight 2016 | 10.1172/jci.insight.89890 |
| [29080677](https://pubmed.ncbi.nlm.nih.gov/29080677/) | Wang, J Invest Dermatol 2018 | 10.1016/j.jid.2017.10.009 |
| [30117151](https://pubmed.ncbi.nlm.nih.gov/30117151/) | Quan, Br J Dermatol 2019 | 10.1111/bjd.17092 |
| [30127791](https://pubmed.ncbi.nlm.nih.gov/30127791/) | Drummond, Front Immunol 2018 | 10.3389/fimmu.2018.01836 |
| [30136218](https://pubmed.ncbi.nlm.nih.gov/30136218/) | Corvilain, J Clin Immunol 2018 | 10.1007/s10875-018-0539-2 |
| [30369919](https://pubmed.ncbi.nlm.nih.gov/30369919/) | Vaezi, Front Microbiol 2018 | 10.3389/fmicb.2018.02434 |
| [30429846](https://pubmed.ncbi.nlm.nih.gov/30429846/) | De Bruyne, Front Immunol 2018 | 10.3389/fimmu.2018.02366 |
| [30996332](https://pubmed.ncbi.nlm.nih.gov/30996332/) | Drummond, Nat Immunol 2019 | 10.1038/s41590-019-0377-2 |
| [31222666](https://pubmed.ncbi.nlm.nih.gov/31222666/) | Queiroz-Telles, J Clin Immunol 2019 | 10.1007/s10875-019-00662-z |
| [33558980](https://pubmed.ncbi.nlm.nih.gov/33558980/) | Imanaka, J Clin Immunol 2021 | 10.1007/s10875-021-00988-7 |
| [36527168](https://pubmed.ncbi.nlm.nih.gov/36527168/) | Zhang, Mycoses 2023 | 10.1111/myc.13556 |
| [38489265](https://pubmed.ncbi.nlm.nih.gov/38489265/) | Brandt, Cell Rep 2024 | 10.1016/j.celrep.2024.113944 |
| [38758287](https://pubmed.ncbi.nlm.nih.gov/38758287/) | Tomomasa, J Clin Immunol 2024 | 10.1007/s10875-024-01724-7 |
| [40021530](https://pubmed.ncbi.nlm.nih.gov/40021530/) | Ji, Mycopathologia 2025 | 10.1007/s11046-025-00936-8 |
| [40424070](https://pubmed.ncbi.nlm.nih.gov/40424070/) | Landekic, JCI Insight 2025 | 10.1172/jci.insight.176676 |
| [40740345](https://pubmed.ncbi.nlm.nih.gov/40740345/) | Tang, Front Cell Infect Microbiol 2025 | 10.3389/fcimb.2025.1615929 |
| [41410803](https://pubmed.ncbi.nlm.nih.gov/41410803/) | Guner Ozenen, Mycopathologia 2025 | 10.1007/s11046-025-01031-8 |
| [41688856](https://pubmed.ncbi.nlm.nih.gov/41688856/) | Shi, Mycopathologia 2026 | 10.1007/s11046-026-01056-7 |
| [42018653](https://pubmed.ncbi.nlm.nih.gov/42018653/) | Della Mina, JCI Insight 2026 | 10.1172/jci.insight.190875 |
| [42346581](https://pubmed.ncbi.nlm.nih.gov/42346581/) | Shaw, J Fungi 2026 | 10.3390/jof12060451 |

Other PMIDs cited inline resolve at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 65 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 65 |
| On topic | 58 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 108 |
| Resolved | 104 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 71 |
| Terms named correctly | 71 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:212050` (4 mentions)
- `ORPHA:457088` (1 mention), reported as "Orphanet"
- `MGI:2685628` (4 mentions), reported as "Mouse *Card9*: 332579"

104 of 108 terms resolved to a current term; the rest could not be looked up either way.
