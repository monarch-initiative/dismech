---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-23T12:24:16.551263'
end_time: '2026-12-23T12:34:03.110847'
duration_seconds: 586.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spinocerebellar Ataxia, Autosomal Recessive 23
  mondo_id: MONDO:0014846
  category: Mendelian
  causal_genes: TDP2
  omim_id: OMIM:616949
  synonyms: SCAR23; autosomal recessive cerebellar ataxia - epilepsy - intellectual
    disability syndrome due to TUD deficiency; spinocerebellar ataxia autosomal recessive
    type 23; spinocerebellar ataxia, autosomal recessive type 23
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
  web_search_requests: 6
  num_turns: 25
  total_cost_usd: 3.9537251599999994
  session_id: f38d3eb3-c305-412e-89d4-da52016e252d
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 76
  retrieval_calls: 75
  assistant_text_blocks: 7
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
citation_count: 20
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:24658003
  quotes_not_checkable: 2
  relevance_assessed: 13
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 27
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 26
  labels_matching: 26
  not_configured: 3
  not_configured_terms:
  - ORPHA:404493
  - DOID:0111613
  - OMIM:616949
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spinocerebellar Ataxia, Autosomal Recessive 23
- **MONDO ID:** MONDO:0014846 (if available)
- **Causal gene(s):** TDP2
- **OMIM:** OMIM:616949
- **Synonyms:** SCAR23; autosomal recessive cerebellar ataxia - epilepsy - intellectual disability syndrome due to TUD deficiency; spinocerebellar ataxia autosomal recessive type 23; spinocerebellar ataxia, autosomal recessive type 23
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spinocerebellar Ataxia, Autosomal Recessive 23** covering all of the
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

I'll research SCAR23 (TDP2-related autosomal recessive spinocerebellar ataxia 23). Let me load the search tool and begin gathering sources.

Good start. Now I'll fetch the key primary papers and database entries in parallel to get PMIDs, variant details, and phenotype data.

Key papers identified with PMIDs. Now I'll retrieve full abstracts via Europe PMC, the Orphanet entry, HPO annotations, and gene/protein identifiers.

Now I'll pull the abstracts directly from NCBI E-utilities, and fetch the full-text PMC copy of the 2023 Fanconi-overlap paper.

All six abstracts are now sourced. Two final gaps: the mouse model phenotype details and the Ciaccio 2019 variant. Let me search for those.

One more targeted retrieval for the OMIM clinical description (Irish family details) and the LOVD variant listing.

All retrieval is complete. Here is the full research report.

---

# Disease Characteristics Research Report: Spinocerebellar Ataxia, Autosomal Recessive 23 (SCAR23)

**Scope note:** This report covers MONDO:0014846 (spinocerebellar ataxia, autosomal recessive 23), OMIM #616949, caused by biallelic loss-of-function variants in **TDP2** (HGNC:17768, tyrosyl-DNA phosphodiesterase 2) on chromosome 6p22.3. SCAR23 is an ultra-rare disorder known from roughly a dozen published patients worldwide; everything below derives from aggregated disease-level resources (OMIM-derived MedGen/HPO annotations, Orphanet, MGI, UniProt) plus the small set of primary case reports, each of which is cited by PMID. The MONDO label "spinocerebellar ataxia, autosomal recessive 23" was verified via the EBI Ontology Lookup Service. OMIM's own entry page and LOVD could not be fetched directly (HTTP 403), so OMIM-derived content is cited via MedGen and the HPO annotation API.

---

## 1. Disease Information

**Overview.** SCAR23 is an autosomal recessive neurological disorder characterized by the triad of **epilepsy, intellectual disability, and progressive gait ataxia**, caused by homozygous or compound heterozygous mutations in *TDP2*. It was first delineated in 2014, when Gómez-Herreros and colleagues identified a homozygous *TDP2* splice-site mutation in three Irish siblings with "intellectual disability, seizures and ataxia" ([Gómez-Herreros et al., Nat Genet 2014;46(5):516–521, PMID 24658003, DOI 10.1038/ng.2929](https://www.nature.com/articles/ng.2929)). The Orphanet definition (retrieved from the Orphadata API, record dated 2026-12-14) describes "a rare hereditary ataxia with early-onset symptomatic generalized epilepsy, progressive cerebellar ataxia that can lead to difficulty walking or wheelchair dependence, and intellectual disability" (paraphrased; [api.orphadata.com, ORPHA:404493](https://api.orphadata.com/rd-cross-referencing/orphacodes/404493)).

**Identifiers** (all cross-references verified via [MedGen C4750914](https://www.ncbi.nlm.nih.gov/medgen/C4750914/) and the Orphadata API):

| System | Identifier |
|---|---|
| MONDO | MONDO:0014846 (spinocerebellar ataxia, autosomal recessive 23) |
| OMIM | 616949 (disease); 605764 (TDP2 gene) |
| Orphanet | ORPHA:404493 |
| UMLS | C4750914 (MedGen UID 1667331) |
| SNOMED CT | 773498006 |
| ICD-10 | G11.1 (Orphanet-attributed code; the ORPHA code is narrower than the ICD-10 code). No ICD-11 mapping is listed in Orphadata. |
| Disease Ontology | DOID:0111613 (per [MGI](https://www.informatics.jax.org/disease/OMIM:616949)) |
| GARD | 17677 |

**Synonyms:** SCAR23; "Spinocerebellar ataxia autosomal recessive type 23"; "Autosomal recessive cerebellar ataxia, epilepsy, intellectual disability syndrome due to TUD deficiency" (TUD = tyrosyl-DNA phosphodiesterase 2 deficiency; MedGen title). MedGen's parent term is "Autosomal recessive cerebellar ataxia – epilepsy – intellectual disability syndrome."

**Data provenance:** Disease-level knowledge is aggregated from individual published case reports (~11–12 patients from ~7 families as of the end of 2025), not from EHR-scale data. There is **no GeneReviews chapter** for SCAR23 (none linked from MedGen).

---

## 2. Etiology

**Disease causal factors.** SCAR23 is a purely **genetic (Mendelian, monogenic)** disorder: biallelic loss-of-function variants in *TDP2*. The founding study reported: "Here we identify homozygous mutations in the TDP2 gene encoding tyrosyl DNA phosphodiesterase-2, an enzyme that repairs 'abortive' TOP2-induced DSBs, in individuals with intellectual disability, seizures and ataxia" (abstract, PMID 24658003). Causation was independently confirmed when an unrelated US patient with the same homozygous c.425+1G>A splice variant and the same cellular repair defect was identified: "These data confirm the *TDP2* mutation as causative for SCAR23" (abstract, [Zagnoli-Vieira et al., Neurol Genet 2018;4(4):e262, PMID 30109272, DOI 10.1212/NXG.0000000000000262](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089694/)).

**Genetic risk factors.** Carrying two pathogenic *TDP2* alleles. Parental consanguinity is a risk factor for homozygosity: the US patient's parents were possibly third cousins (PMID 30109272); other families (e.g., the Belgian sibship of PMID 37558815) had unrelated parents. No susceptibility loci or validated modifier genes are known. The *ZNF193* missense change c.914A>G (p.His305Arg) co-segregating in the Irish family was **excluded** as a contributor because the US patient lacked it (PMID 30109272).

**Environmental risk factors.** None are known to cause the disease. However, **topoisomerase II poisons are a mechanistically predicted iatrogenic hazard**: Zagnoli-Vieira et al. advise avoiding chemotherapeutic TOP2 poisons such as etoposide (CHEBI:4911 (etoposide); NCIT:C491 (Etoposide)) in affected individuals and carriers' affected relatives, or using them with "extreme caution," because patient cells are hypersensitive to them (Discussion, PMID 30109272).

**Protective factors.** None reported, genetic or environmental.

**Gene–environment interactions.** The only documented interaction is cellular: *TDP2*-deficient cells are selectively hypersensitive to TOP2-targeting agents (etoposide) but show **normal** sensitivity and repair after ionizing radiation (PMID 30109272; PMID 37558815). No CTD-style exposure data exist for this disease.

---

## 3. Phenotypes

Official HPO annotations for OMIM:616949 (retrieved from the JAX HPO annotation API, [ontology.jax.org](https://ontology.jax.org/api/network/annotation/OMIM%3A616949); sources are OMIM:616949 and PMID:24658003; no frequency metadata is recorded for any term):

| Phenotype | HPO term | Type | Notes from case literature |
|---|---|---|---|
| Seizures/epilepsy | HP:0001250 (Seizure) | clinical sign | Core feature; annotated onset HP:0011463 (Childhood onset). Onset ranges from <6 months to ~15 years across reported patients (Table 1 of PMID 37558815). Often **drug-resistant** (Ciaccio et al., Cerebellum 2019, PMID 31410782; Colona et al., Neurol Sci 2025, PMID 41457191); in other patients well controlled (PMID 37558815). Frequently precedes the ataxia. EEG in the US patient showed right posterior slowing/spikes and generalized 4–5 Hz polyspike-and-slow-wave bursts in drowsiness (PMID 30109272). |
| Ataxia | HP:0001251 (Ataxia) | clinical sign | Core feature; progressive gait ataxia, can lead to walking difficulty or wheelchair dependence (Orphanet definition). Onset pediatric in most; as late as age 21 in one sibling, and absent at age 19–20 in her sister (PMID 37558815). Downbeat nystagmus documented by video-oculography in one patient (PMID 41457191). |
| Intellectual disability | HP:0001249 (Intellectual disability) | cognitive/behavioral | Core feature; typically mild–moderate (IQ 47 and 51 in the Belgian siblings, PMID 37558815; "mild" in PMID 41457191); developmental delay and speech delay common (talked at 3 years, PMID 30109272). |
| Cerebellar atrophy | HP:0001272 (cerebellar atrophy; listed for this disease in [LOVD #05685](https://databases.lovd.nl/shared/diseases/05685)) | imaging finding | Progressive cerebellar atrophy on serial MRI in the Ciaccio patient, supporting a degenerative process (PMID 31410782). Notably, brain MRI was **normal** in the US patient at age 6 (PMID 30109272) — imaging is variable. |
| Microcephaly | HP:0000252 (Microcephaly) | physical sign | OMIM-derived (US patient, PMID 30109272); also −2.2 SD head circumference in a Belgian sibling (PMID 37558815). |
| Generalized hypotonia | HP:0001290 (Generalized hypotonia) | clinical sign | OMIM-derived; US patient (PMID 30109272); "hypotonia common" across prior patients (PMID 37558815, Table 1). |
| Easy fatigability | HP:0003388 (Easy fatigability) | symptom | US patient: low energy, fatigability (PMID 30109272). |
| Excessive daytime somnolence | HP:0001262 (Excessive daytime somnolence) | symptom | US patient had hypersomnia episodes lasting up to 2 weeks (PMID 30109272). |
| Cardiac arrhythmia | HP:0011675 (Arrhythmia) | clinical sign | US patient only (PMID 30109272). |
| Neutropenia | HP:0001875 (Decreased total neutrophil count) | laboratory abnormality | US patient only (PMID 30109272). |
| Hyponatremia | HP:0002902 (Hyponatremia) | laboratory abnormality | US patient only (PMID 30109272). |
| Autosomal recessive inheritance | HP:0000007 (Autosomal recessive inheritance) | inheritance | PMID 24658003. |

**Phenotype expansion in later reports (not yet in HPO annotations):** short stature, failure to thrive, G-tube feeding, gastric dysmotility, idiopathic fevers (PMID 30109272); **Fanconi-anemia-like congenital skeletal anomalies** — bilateral radial-ray defects with hypoplastic thumbs, humero-radial synostosis, hip dysplasia, small dysplastic ears, short stature −2.7 to −3.3 SD — in the Belgian missense sibship, without hematological abnormality and with negative DEB chromosome-breakage testing ([Zagnoli-Vieira et al., Hum Genet 2023;142(9):1417–1427, PMID 37558815, PMC10449949](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10449949/)); pituitary tumor and hyperhidrosis in a Chinese patient (Zheng et al., Neurol Sci 2024;45(6):2881–2885, PMID 38433132); pituitary hamartoma and polycythemia in the 2025 Italian patient (PMID 41457191). Mitochondrial dysfunction features (muscle ETC complex I+III and II+III deficiency, CoQ10 deficiency, elevated lactate) were present in the US patient, although his fibroblast respiratory-chain activities were normal and the authors judged mitochondrial involvement indirect (PMID 30109272).

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36) have been applied in any published SCAR23 patient. Functionally, the disease imposes special-education needs (PMIDs 30109272, 37558815), progressive gait impairment up to wheelchair dependence (Orphanet), and the burden of chronic epilepsy, which is drug-resistant in several patients (PMIDs 31410782, 41457191). The 2025 case used longitudinal stabilometry and video-oculography as quantitative functional measures (PMID 41457191).

---

## 4. Genetic/Molecular Information

**Causal gene.** *TDP2* — HGNC:17768 (tyrosyl-DNA phosphodiesterase 2); previous symbol *TTRAP*; aliases EAP2; NCBI Gene 51567; Ensembl ENSG00000111802; UniProt O95551; OMIM gene 605764; MANE Select transcript ENST00000378198.9 / NM_016614.3; location 6p22.3 (all from the [HGNC REST record](https://rest.genenames.org/fetch/symbol/TDP2)).

**Pathogenic variants reported** (germline in all cases; all loss-of-function):

| Variant (NM_016614) | Type | Families/patients | Evidence |
|---|---|---|---|
| c.425+1G>A (IVS3+1G>A; rs372245668) | Splice-donor, intron 3 → nonsense-mediated decay, TDP2 mRNA <20% of normal; no detectable protein or 5′-TDP activity | 3 Irish siblings (PMID 24658003) + 1 US boy (PMID 30109272), all homozygous | ClinVar VariationID 226424, Pathogenic, no assertion criteria (0 stars) per [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/18446/gene/TDP2); gnomAD frequency ~3–9 × 10⁻⁵ depending on dataset (genomes 0.000039, exomes 0.000089 per [GeneBe mirror](https://genebe.net/variant/hg38/rs372245668); gnomAD v2.1.1 average 6.0 × 10⁻⁵ per [LOVD](https://databases.lovd.nl/shared/variants/0000869262)); 0 homozygotes in gnomAD. Values are from third-party mirrors, not gnomAD directly. |
| c.636+3_636+6del | Splice-site deletion, intron 5 → exon 5 skipping, NMD | 2 Italian siblings, homozygous (Errichiello et al., J Hum Genet 2020;65(12):1135–1141, PMID 32651480) | Defective repair of TOP2-induced DSBs in patient fibroblasts (abstract summary via Europe PMC/eutils retrieval) |
| c.400C>T (p.Arg134Ter) | Nonsense | Listed among prior-patient variants in Table 1 of PMID 37558815 | — |
| c.4G>T (p.Glu2*) | Nonsense (start-proximal) | Listed among prior-patient variants in Table 1 of PMID 37558815 | — |
| c.454G>A (p.Glu152Lys; rs754324675) | **Missense** — the first and so far only missense; Glu152 coordinates the catalytic Mg²⁺ | 2 Belgian siblings, homozygous (PMID 37558815) | Residual TDP2 protein but **no detectable catalytic activity**; failure of mCherry-TDP2^E152K to complement TDP2⁻/⁻ RPE-1 cells; seen once (heterozygous) in gnomAD v3; absent from ClinVar at publication |
| c.650del (p.Gly217GlufsTer7) | Frameshift | 1 Chinese patient (PMID 38433132) | Novel variant; the paper states nine patients with five other variants were previously reported |
| Two novel nonsense variants (compound heterozygous; nomenclature not retrieved) | Nonsense | 1 Italian male, 20 y (PMID 41457191) | No functional validation performed (per abstract) |

**Functional consequence class:** complete **loss of function** of TDP2 5′-tyrosyl-DNA phosphodiesterase activity — by protein ablation (splice/nonsense/frameshift alleles) or catalytic inactivation with retained protein (p.Glu152Lys). The retained-but-inactive protein genotype correlates with the expanded skeletal (Fanconi-like) phenotype, with the authors speculating that inactive TDP2 trapped on TOP2-induced breaks may impede alternative repair pathways (Discussion, PMID 37558815) — this is explicitly labeled speculative.

**Benign/functional polymorphism:** UniProt annotates natural variant p.Ile307Val (rs77273535) with slightly decreased phosphodiesterase activity ([UniProt O95551](https://rest.uniprot.org/uniprotkb/O95551.json)); it is not disease-associated.

**Modifier genes:** none established (ZNF193 excluded, PMID 30109272). **Epigenetics:** no disease-specific epigenetic data exist. **Chromosomal abnormalities:** none causal; karyotype and array-CGH were normal in tested patients (PMIDs 30109272 — 180K oligoarray; 37558815). The 2025 patient incidentally carried a *SHOX* deletion (Léri-Weill) judged unrelated (PMID 41457191).

---

## 5. Environmental Information

Not applicable as etiology — SCAR23 is purely monogenic. No environmental, lifestyle, or infectious triggers are described in any report. The one clinically important environmental interaction is pharmacological: predicted severe toxicity from TOP2-poison chemotherapy (etoposide, CHEBI:4911 (etoposide)) based on cellular hypersensitivity (PMIDs 30109272, 37558815). As a biological curiosity relevant to infection (not to this disease), TDP2 moonlights as the picornaviral "VPg unlinkase," removing the VPg protein from viral RNA (UniProt O95551 function annotation); no infectious phenotype has been reported in patients.

---

## 6. Mechanism / Pathophysiology

**Causal chain (numbered; inferential steps flagged):**

1. Biallelic *TDP2* mutation **leads to** absent TDP2 protein (splice/nonsense alleles: NMD, mRNA <20% of normal, no protein on western blot — PMIDs 24658003 via 30109272; 30109272) or catalytically dead protein (p.Glu152Lys disrupting Mg²⁺ coordination — PMID 37558815).
2. Loss of TDP2's 5′-tyrosyl-DNA phosphodiesterase activity (GO:0070260 (5'-tyrosyl-DNA phosphodiesterase activity)) **results in** failure to remove topoisomerase II (TOP2) that has become covalently trapped on the 5′ termini of DNA double-strand breaks during "abortive" TOP2 catalysis — demonstrated directly in patient cell extracts, which have zero 5′-tyrosyl processing activity with normal TDP1 (3′) activity (PMIDs 30109272, 37558815).
3. Unresolved TOP2–DNA adducts **result in** slow, error-prone repair of TOP2-induced double-strand breaks (GO:0006302 (double-strand break repair); GO:0006281 (DNA repair)): γH2AX foci induced by etoposide persist for 8–24 h in patient fibroblasts versus rapid clearance in controls, and re-expression of wild-type TDP2 restores normal kinetics; repair of ionizing-radiation breaks is normal, establishing specificity (PMID 30109272; replicated for the missense allele in PMID 37558815).
4. Persistent protein-blocked DSBs **lead to** cellular hypersensitivity to TOP2 poisons (clonogenic hypersensitivity to etoposide in patient fibroblasts and CRISPR TDP2⁻/⁻ A549 cells; increased etoposide-induced chromosome breakage — PMIDs 30109272, 37558815).
5. In neurons, abortive TOP2 activity occurs during normal transcription; without TDP2, these breaks **interfere with TOP2-dependent gene transcription** (GO:0006366 (transcription by RNA polymerase II)) — "loss of TDP2 inhibits TOP2-dependent gene transcription in cultured human cells and in mouse post-mitotic neurons following abortive TOP2 activity" (abstract, PMID 24658003). *This neuronal-transcription step is demonstrated in cell and mouse models and inferred for patients.*
6. In the developing brain, transcriptional interference **results in** reduced expression of many neurological genes: "TDP2 is also required for normal levels of many gene transcripts in developing mouse brain" (abstract, PMID 24658003). *Model-organism evidence.*
7. Transcriptional dysregulation plus unrepaired neuronal DSBs **lead to** abnormal cerebellar circuitry — Tdp2-deficient mice show reduced interneuron (CL:0000099 (interneuron)) density in the cerebellum (UBERON:0002037 (cerebellum)) (abstract, PMID 24658003) — and, in humans, to progressive cerebellar degeneration (progressive cerebellar atrophy on serial imaging, PMID 31410782). *The bridge from mouse interneuron loss to human cerebellar atrophy is inferred.*
8. Cerebellar dysfunction/degeneration **manifests as** progressive ataxia and nystagmus; cortical/network involvement **manifests as** epilepsy and intellectual disability. *The precise circuit basis of the epilepsy and cognitive phenotype is not demonstrated.*
9. **Branch (missense genotype only, speculative):** catalytically dead TDP2 retained on TOP2 adducts may sterically block alternative (nuclease-mediated, possibly Fanconi-pathway) repair **leading to** developmental skeletal defects reminiscent of Fanconi anemia; consistent with etoposide-induced (but not DEB-induced) chromosome breakage shared by TDP2-mutant and FANCC/FANCG cells (PMID 37558815, explicitly hypothetical).
10. **Branch (secondary, single patient):** mitochondrial respiratory-chain deficiency in muscle (complexes I+III, II+III) with CoQ10 deficiency; because TDP2 is barely detectable in mitochondria and fibroblast respiration was normal, the authors conclude the disease is "most likely the result of a defect in nuclear DSB repair," with mitochondrial findings indirect or secondary (PMID 30109272).

**Supporting molecular detail (UniProt O95551, reviewed entry):** TDP2 is a Mg²⁺/Mn²⁺-dependent hydrolase (Km 8 µM, kcat 3 s⁻¹ on single-stranded 5′-tyrosyl DNA) that cleaves the 5′-phosphotyrosyl bond leaving a ligatable 5′-phosphate, enabling error-free, nuclease-independent repair of TOP2-induced DSBs; it is the "major, if not only" cellular 5′-tyrosyl-DNA phosphodiesterase; active site Asp262; Mg²⁺-binding Asn122 and Glu152 (hence the pathogenicity of Glu152Lys); localizes to the nucleus (GO:0005634 (nucleus)), PML bodies, nucleolus, and cytoplasm; additional roles include 5′-phosphoglycolate processing at radical-induced DSBs, ribosome-biogenesis regulation after stress, TGF-β/TAK1 signaling adaptor functions, and picornaviral VPg unlinkase activity.

**Cell types:** cerebellar interneurons CL:0000099 (interneuron) are the demonstrated vulnerable population in the mouse (PMID 24658003 abstract). Purkinje cells (CL:0000121 (Purkinje cell)) are plausibly involved in human cerebellar atrophy but no SCAR23-specific Purkinje data were retrieved. **No transcriptomic, proteomic, metabolomic, single-cell, or spatial profiling of patient tissue has been published**, beyond the targeted mouse-brain transcript analysis in PMID 24658003.

---

## 7. Anatomical Structures Affected

- **Primary organ:** brain, specifically the **cerebellum** — UBERON:0002037 (cerebellum) — with the OMIM/UniProt disease description noting "cerebellar degeneration with variable brainstem and spinal cord involvement" (UniProt O95551 DISEASE comment, citing PMID 24658003). Progressive cerebellar atrophy on MRI (PMID 31410782); normal MRI in at least one young patient (PMID 30109272).
- **Body systems:** nervous system (primary); variably musculoskeletal (radial-ray defects, hip dysplasia, scoliosis, short stature — PMID 37558815), endocrine (pituitary tumor/hamartoma in two unrelated patients — PMIDs 38433132, 41457191), cardiovascular (arrhythmia), hematologic (neutropenia, polycythemia), gastrointestinal (dysmotility, feeding difficulty), and muscle (hypotonia; mitochondrial ETC deficiency in one biopsy) — each of these from single patients.
- **Tissue/cell level:** nervous tissue; cerebellar interneurons CL:0000099 (interneuron) reduced in density in the mouse model (PMID 24658003).
- **Subcellular:** the defect is in the **nucleus** GO:0005634 (nucleus) — nuclear DSB repair; TDP2 also occupies PML bodies and the nucleolus (UniProt O95551). Mitochondria are at most secondarily involved (PMID 30109272).
- **Lateralization:** disease is bilateral/symmetric overall; one patient's EEG abnormality was right-posterior-quadrant predominant, and the Belgian brother's radial defects were worse on the left (PMIDs 30109272, 37558815) — incidental asymmetries, not a disease pattern.

---

## 8. Temporal Development

- **Onset:** pediatric. Seizures are usually the first manifestation, from the first months of life (5 months in the US patient, PMID 30109272; 6 months in a Belgian sibling, PMID 37558815) up to adolescence (~15 years; range per Table 1 of PMID 37558815). Ataxia typically emerges later in childhood or even early adulthood (age 21 in one patient, PMID 37558815). HPO annotates seizure onset as HP:0011463 (Childhood onset).
- **Progression:** the ataxia is **progressive**; serial neuroimaging showing progressive cerebellar atrophy supports a **neurodegenerative** course (PMID 31410782). Epilepsy is chronic, drug-resistant in several patients but reduced in frequency or controlled in others (PMIDs 30109272, 31410782, 37558815, 41457191). Intellectual disability is static rather than regressive, per the case descriptions retrieved.
- **Course/duration:** chronic and lifelong; no remission pattern described. The oldest reported patients were Italian siblings aged **40 and 45** at publication, demonstrating survival well into adulthood (PMID 32651480).
- **Critical periods:** not formally defined. Mouse data placing TDP2's requirement in the **developing** brain and in post-mitotic neurons (PMID 24658003) suggest both developmental and ongoing degenerative components (inference).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive — HP:0000007 (Autosomal recessive inheritance) (PMID 24658003); affected individuals are homozygous or compound heterozygous, parents are healthy heterozygous carriers (Sanger-confirmed carrier parents in PMID 37558815).
- **Prevalence/incidence:** not formally established; Orphanet's epidemiology class could not be retrieved (page blocked). With ~11–12 patients from ~7 families reported worldwide 2014–2025 (counts assembled from PMIDs 24658003, 30109272, 31410782, 32651480, 37558815, 38433132, 41457191 — Zheng 2024 calls theirs the tenth patient), prevalence is well below 1 per million (inference from case counts).
- **Penetrance/expressivity:** biallelic LoF appears fully penetrant in reported families, but expressivity is strikingly variable even within sibships — one Belgian sibling had ataxia from 21 and IQ 47; her sister had no ataxia at 19–20 and IQ 51 (PMID 37558815). No anticipation (not a repeat disorder); no germline mosaicism reported.
- **Founder effect:** the Irish and US c.425+1G>A families share a homozygous haplotype of ~15.1 Mb, consistent with a shared ancestral allele, though the authors state the connection between families is "not clear" and do not formally claim a founder effect (PMID 30109272).
- **Consanguinity:** possible distant consanguinity (third cousins) in the US family (PMID 30109272); other families unrelated.
- **Carrier frequency:** not established; the c.425+1G>A allele frequency in gnomAD is ~3–9 × 10⁻⁵ (mirror sources above), implying a very low carrier rate.
- **Demographics:** reported patients are of Irish, US Caucasian, Italian (two families), Belgian Caucasian, and Chinese origin — no population concentration. Both sexes affected (e.g., brother–sister pair, PMID 37558815); numbers are far too small for a sex ratio.

---

## 10. Diagnostics

- **Genetic testing (the diagnostic cornerstone):** trio **whole-exome sequencing** identified the variant in the US patient (GeneDx; Sanger confirmation) (PMID 30109272); WES in the Italian siblings (PMID 32651480); **clinical exome sequencing** in the 2025 case (PMID 41457191). MedGen/GTR lists 4 sequence-analysis tests and 1 deletion/duplication test for this condition ([MedGen C4750914](https://www.ncbi.nlm.nih.gov/medgen/C4750914/)). Single-gene testing and ataxia/epilepsy gene panels containing *TDP2* are appropriate where available; CMA/karyotype are useful mainly to exclude other causes (both normal in tested patients). No repeat-expansion, FISH, or mtDNA testing is relevant to primary diagnosis — though the mitochondrial-mimic presentation of the US patient (muscle ETC deficiency meeting major Walker criteria, elevated lactate/pyruvate ratio, suggested CoQ10 deficiency) shows SCAR23 can masquerade as mitochondrial disease and be solved only by exome sequencing (PMID 30109272).
- **Functional/research assays (used to establish variant pathogenicity):** 5′-tyrosyl-DNA phosphodiesterase activity assay on cell extracts (fluorescent 5′-tyrosyl oligonucleotide substrate); TDP2 western blot; γH2AX foci kinetics after etoposide; clonogenic etoposide-survival assay (PMIDs 30109272, 37558815). Etoposide-induced (not DEB-induced) chromosome breakage distinguishes TDP2 deficiency from Fanconi anemia (PMID 37558815).
- **Imaging:** brain MRI — may show progressive cerebellar atrophy (PMID 31410782) or be normal early (PMID 30109272).
- **Electrophysiology:** EEG shows focal slowing/spikes and generalized polyspike-and-slow-wave discharges (PMID 30109272); video-oculography can quantify downbeat nystagmus and stabilometry can track postural progression (PMID 41457191).
- **Laboratory:** no disease-specific biomarker. Reported laboratory abnormalities (neutropenia, hyponatremia, lactate elevation) are inconstant single-patient findings.
- **Diagnostic criteria:** none published; diagnosis rests on the clinical triad plus biallelic *TDP2* variants.
- **Differential diagnosis** (from the retrieved literature): other autosomal recessive cerebellar ataxias with epilepsy — especially other DNA-repair ataxias; mitochondrial disease (PMID 30109272); **Fanconi anemia** for the missense presentation with radial-ray defects — distinguished by negative DEB/MMC chromosome breakage and exclusion of the 23 FA genes (PMID 37558815); Léri-Weill dyschondrosteosis arose as a coincidental comorbidity (PMID 41457191).
- **Screening:** no newborn or population screening exists; carrier testing is possible once the familial variants are known (standard practice; cascade testing of the Belgian family confirmed carrier parents and a non-carrier sibling, PMID 37558815).

---

## 11. Outcome/Prognosis

- **Survival:** no mortality data; no reported disease-attributable deaths. Survival at least into the fifth decade is documented (patients aged 40 and 45, PMID 32651480).
- **Morbidity/function:** lifelong intellectual disability (moderate in formally tested patients: IQ 47/51, PMID 37558815), special-education placement, progressive gait impairment potentially reaching wheelchair dependence (Orphanet definition), chronic epilepsy that is drug-resistant in a subset (PMIDs 31410782, 41457191).
- **Complications:** recurrent infections, feeding problems requiring gastrostomy, gastric dysmotility and idiopathic fevers in the severe US case (PMID 30109272); orthopedic surgery for hip dysplasia/genua valga in the skeletal phenotype (PMID 37558815); pituitary lesions in two patients warranting endocrine surveillance (PMIDs 38433132, 41457191).
- **Recovery potential:** the neurodegenerative cerebellar component is progressive and irreversible (PMID 31410782); developmental gains are possible — the US child showed anecdotal improvement in energy, development, gait stability, and seizure frequency on mitochondrial-support supplements (PMID 30109272).
- **Prognostic factors/biomarkers:** none validated. Genotype–phenotype correlation is emerging but unproven: the catalytically-dead-missense genotype associates with skeletal/FA-like features (PMID 37558815), and intra-familial variability limits prediction.

---

## 12. Treatment

There is **no disease-modifying or curative therapy**. All management is supportive and symptomatic:

- **Pharmacotherapy:** antiseizure medications (NCIT:C264 (Anticonvulsant Agent)) are the mainstay; response ranges from good control (partial complex seizures "well controlled with medication," PMID 37558815; seizure-free on medication, same paper) to drug resistance (PMIDs 31410782, 41457191). Specific drug names were not retrievable from the sources accessed. In the single mitochondrial-phenotype patient, **ubiquinol (CoQ10), carnitine, and leucovorin** produced anecdotal improvement — "especially to liposomal ubiquinol" — in energy, development, and gait (PMID 30109272); this is uncontrolled single-patient evidence tied to that patient's biochemical findings, not a general SCAR23 therapy.
- **Pharmacogenomic caution:** avoid **TOP2 poisons (etoposide (CHEBI:4911), NCIT:C491 (Etoposide))** and related chemotherapeutics in patients, whose cells are profoundly hypersensitive; use with "extreme caution" if oncologically unavoidable (PMID 30109272).
- **Advanced therapeutics:** no gene therapy, ASO, cell therapy, or targeted therapy exists or is in trials; no SCAR23 interventional trials were identified (ClinicalTrials.gov is linked from MedGen but no trial was surfaced in any retrieved source).
- **Surgery:** orthopedic correction of skeletal anomalies (dysplastic hips, genua valga) where present (PMID 37558815).
- **Supportive/rehabilitative:** gastrostomy feeding and GI management where needed (PMID 30109272); by extrapolation from the ataxia literature, physical/occupational/speech therapy and special education are the standard framework (patients attend special schooling — PMIDs 30109272, 37558815).
- **Treatment outcomes/algorithms:** no treatment algorithm, response-rate data, or guideline exists (MedGen lists no professional guidelines).

---

## 13. Prevention

- **Primary prevention:** none possible for the disorder itself. **Genetic counseling** of affected families is the key preventive intervention: autosomal recessive inheritance means a 25% recurrence risk per pregnancy for carrier couples; carrier testing, prenatal diagnosis, and preimplantation genetic testing become feasible once the familial variants are known (standard AR-disease practice; family segregation testing performed in PMID 37558815).
- **Secondary prevention:** none (no screening program; not on newborn-screening panels).
- **Tertiary prevention:** optimizing seizure control; **avoiding etoposide/TOP2-poison exposure** (PMID 30109272); surveillance for the rarer associated findings (endocrine/pituitary, orthopedic) as suggested by the expanding phenotype (PMIDs 38433132, 41457191, 37558815); infection and nutrition management in severely affected children (PMID 30109272).
- Immunization, public-health, and behavioral measures: no disease-specific recommendations exist.

---

## 14. Other Species / Natural Disease

- **No naturally occurring TDP2-deficiency disease** is reported in companion animals or wildlife in any source retrieved; OMIA was not searchable in this session, and no veterinary case appeared in any search.
- **Orthologs/conservation:** the disease-relevant biology is conserved in mouse (Mus musculus, NCBITaxon:10090 (Mus musculus)): mouse Tdp2 is required for normal neural transcript levels and cerebellar interneuron density (PMID 24658003). Human: NCBITaxon:9606 (Homo sapiens). (Specific ortholog gene IDs for other species were not retrieved this session.)
- **Zoonotic transmission:** not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

- **Mouse:** Gómez-Herreros et al. used Tdp2-deficient mice, in which "TDP2 is also required for normal levels of many gene transcripts in developing mouse brain and for normal interneuron density in mouse cerebellum" (abstract, PMID 24658003). This recapitulates a cerebellar-interneuron and neural-transcription phenotype relevant to the human ataxia; detailed behavioral data were in the paywalled full text and were not retrievable this session. Notably, the **MGI disease page for OMIM:616949 currently lists zero mouse models formally annotated to the disease** ([MGI, DOID:0111613](https://www.informatics.jax.org/disease/OMIM:616949), page dated 2026-12-15) — i.e., the published Tdp2 mouse has not been curated as a SCAR23 model in MGI.
- **Human cellular models (the workhorses of SCAR23 research):**
  - Patient-derived primary fibroblasts (line 850-BR from the US c.425+1G>A patient) and lymphoblastoid lines from the Irish and Belgian families — showing absent/inactive TDP2, slow TOP2-DSB repair, etoposide hypersensitivity, all rescued by wild-type TDP2 re-expression (PMIDs 30109272, 37558815).
  - CRISPR **TDP2⁻/⁻ A549** cells reproducing the repair defect (PMID 30109272) and **TDP2⁻/⁻ RPE-1** cells used for complementation testing of p.Glu152Lys (PMID 37558815).
- **Model limitations:** no mouse behavioral ataxia/epilepsy model is curated; cellular models capture the DNA-repair and transcription defects but not circuit-level epilepsy, cognition, or skeletal development; the FA-overlap mechanism rests on two-experiment chromosome-breakage data and is hypothesis-level (PMID 37558815). No zebrafish, Drosophila, C. elegans, organoid, or iPSC SCAR23 model appeared in any retrieved source.
- **Research applications:** these models support mechanism dissection (TOP2-adduct repair, transcriptional protection), variant-pathogenicity testing by complementation, and preclinical screening for TOP2-poison toxicity.

---

## Key Evidence Base (primary literature)

1. Gómez-Herreros F, et al. *Nat Genet* 2014;46(5):516–521. **PMID 24658003**, DOI 10.1038/ng.2929 — founding gene-discovery paper (Irish family; mouse and cell mechanism). Accompanying commentary: McKinnon PJ, "TDP2 keeps the brain healthy," *Nat Genet* 2014;46(5):419–421, PMID 24769717.
2. Zagnoli-Vieira G, et al. *Neurol Genet* 2018;4(4):e262. **PMID 30109272**, PMC6089694 — US patient confirming causality; mitochondrial-mimic phenotype; etoposide warning.
3. Ciaccio C, et al. *Cerebellum* 2019;18(5):972–975. **PMID 31410782** — fifth patient; drug-resistant epilepsy; progressive cerebellar atrophy establishing degeneration.
4. Errichiello E, et al. *J Hum Genet* 2020;65(12):1135–1141. **PMID 32651480** — c.636+3_636+6del; oldest patients (40, 45).
5. Zagnoli-Vieira G, et al. *Hum Genet* 2023;142(9):1417–1427. **PMID 37558815**, PMC10449949 — first missense (p.Glu152Lys); Fanconi-anemia-like skeletal phenotype expansion.
6. Zheng Y, et al. *Neurol Sci* 2024;45(6):2881–2885. **PMID 38433132** — c.650del; pituitary tumor, hyperhidrosis.
7. Colona VL, et al. *Neurol Sci* 2025;47(1):58. **PMID 41457191** — compound heterozygous nonsense variants; quantitative oculographic/stabilometric follow-up.

**Gaps explicitly noted:** OMIM's entry page, LOVD detail pages, Orphanet's epidemiology fields, and the full texts of PMIDs 24658003, 31410782, 32651480, 38433132, and 41457191 could not be retrieved directly (paywalls/403s); their content is cited from abstracts, the open-access papers that tabulate them, and database mirrors. No QoL-instrument data, treatment trials, epidemiological estimates, veterinary disease, or omics profiling exist for SCAR23.

**Sources:**
- [Gómez-Herreros et al. 2014, Nat Genet (ng.2929)](https://www.nature.com/articles/ng.2929)
- [Zagnoli-Vieira et al. 2018, Neurol Genet, PMC6089694 (full text)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089694/)
- [Zagnoli-Vieira et al. 2023, Hum Genet, PMC10449949 (full text)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10449949/)
- [Errichiello et al. 2020, J Hum Genet](https://www.nature.com/articles/s10038-020-0800-4)
- [2023 Hum Genet PDF record](https://link.springer.com/article/10.1007/s00439-023-02589-3)
- [NCBI E-utilities abstracts (PMIDs 24658003, 32651480, 31410782, 38433132, 41457191, 37558815)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24658003,32651480,31410782,38433132,41457191,37558815&rettype=abstract&retmode=text)
- [MedGen C4750914](https://www.ncbi.nlm.nih.gov/medgen/C4750914/) · [MGI disease page OMIM:616949](https://www.informatics.jax.org/disease/OMIM:616949) · [Orphadata API ORPHA:404493](https://api.orphadata.com/rd-cross-referencing/orphacodes/404493)
- [HPO annotation API for OMIM:616949](https://ontology.jax.org/api/network/annotation/OMIM%3A616949) · [EBI OLS4 API (ontology term verification)](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0014846)
- [HGNC REST: TDP2](https://rest.genenames.org/fetch/symbol/TDP2) · [UniProt O95551](https://rest.uniprot.org/uniprotkb/O95551.json)
- [LOVD TDP2 disease page #05685](https://databases.lovd.nl/shared/diseases/05685) · [LOVD variant 0000869262 (c.425+1G>A)](https://databases.lovd.nl/shared/variants/0000869262) · [ClinVar Miner, TDP2/MONDO condition](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/18446/gene/TDP2) · [GeneBe rs372245668](https://genebe.net/variant/hg38/rs372245668)
- [PMC10449949 search trail (aminer record)](https://www.aminer.cn/pub/64d5d3f83fda6d7f0638c4ce/inactivating-tdp-missense-mutation-in-siblings-with-congenital-abnormalities-reminiscent-of-fanconi) · [Sussex repository record](https://sro.sussex.ac.uk/id/eprint/48329/) · [McKinnon commentary context via PubMed search](https://pubmed.ncbi.nlm.nih.gov/?term=TDP2+ataxia+intellectual+disability)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 13 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:24658003` *(abstract only)*: "cerebellar degeneration with variable brainstem and spinal cord involvement"
  - Text part not found as substring: 'cerebellar degeneration with variable brainstem and spinal cord involvement' (note: only abstract available for PMID:24658003, full text may contain this excerpt)
- `PMID:24658003` *(abstract only)*: "TDP2 is also required for normal levels of many gene transcripts in developing mouse brain and for normal interneuron density in mouse cerebellum"
  - closest text in source: "Notably, TDP2 is also required for normal levels of many gene transcripts in developing mouse brain, including numerous gene transcripts associated with neurological function and/or disease, and for normal interneuron density in mouse cerebellum"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/ng.2929`: "intellectual disability, seizures and ataxia"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1212/NXG.0000000000000262`: "These data confirm the *TDP2* mutation as causative for SCAR23"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 26 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:404493` (3 mentions), reported as "Orphanet"
- `DOID:0111613` (2 mentions)
- `OMIM:616949` (9 mentions)

27 of 31 terms resolved to a current term; the rest could not be looked up either way.