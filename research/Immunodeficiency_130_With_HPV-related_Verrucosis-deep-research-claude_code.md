---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-11T21:01:32.650635'
end_time: '2026-12-11T21:06:59.161493'
duration_seconds: 326.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 130 With HPV-related Verrucosis
  mondo_id: MONDO:0032667
  category: Mendelian
  causal_genes: IL7
  omim_id: OMIM:618309
  synonyms: EV5; IL7 deficiency; IMD130; combined immunodeficiency due to IL7 deficiency;
    epidermodysplasia verruciformis, susceptibility to, 5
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
  num_turns: 15
  total_cost_usd: 0.874955675
  session_id: 8a952db8-1af8-4f09-ad42-03a1dbdf66a2
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 87
  retrieval_calls: 84
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderBillingError
  status_code: 402
  remedy: the account is out of credits
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 8
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  relevance_assessed: 8
  on_topic: 4
  unresolved_references:
  - DOI:10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 3
  not_configured_terms:
  - DOID:0061171
  - OMIM:618309
  - DOID:0061095
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 130 With HPV-related Verrucosis
- **MONDO ID:** MONDO:0032667 (if available)
- **Causal gene(s):** IL7
- **OMIM:** OMIM:618309
- **Synonyms:** EV5; IL7 deficiency; IMD130; combined immunodeficiency due to IL7 deficiency; epidermodysplasia verruciformis, susceptibility to, 5
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 130 With HPV-related Verrucosis** covering all of the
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

I'm pulling up the key primary sources: the 2024 JCI Insight paper and the database entries.

# Immunodeficiency 130 with HPV-related verrucosis (IL7 deficiency): research report

**How I interpreted the request and what I could retrieve.** This report covers MONDO:0032667 (immunodeficiency 130 with HPV-related verrucosis), OMIM 618309. It is caused by biallelic loss-of-function variants in **IL7**, which encodes interleukin‑7 (HGNC:6023, OMIM 146660, NCBI Gene 3574, 8q21.13). It is not caused by *IL7R*, which gives T−B+NK+ SCID. I could not query PubMed directly. Two papers carry all of the human evidence:

- **Horev et al. 2015**, PMID 25981006. Only the citation was available; PubMed shows no abstract.
- **Arango‑Franco et al. 2024**, PMID 39352394 / PMC11444196. I read short verbatim fragments of the full text. Some per‑patient details came only from a model‑generated summary of parts I could not read, and they are marked **[summary, unverified]**.

Ontology IDs were checked against EBI OLS4.

---

## 1. Disease information

**What it is.** An autosomal recessive (AR) combined immunodeficiency (CID). Adults with complete IL‑7 deficiency have:
- profound T‑cell lymphopenia;
- persistent, disseminated, treatment‑refractory cutaneous warts caused by human papillomavirus (HPV);
- in some patients, invasive fungal (cryptococcal), mycobacterial and varicella‑zoster virus (VZV) infections, plus HPV‑associated skin squamous cell carcinoma.

The Disease Ontology describes it (DOID:0061171, via [MGI](https://www.informatics.jax.org/disease/OMIM:618309)) as *"A primary immunodeficiency disease that is characterized mainly by the onset of warts and verrucous or plaque-like skin lesions associated with HPV infection, usually in the first 3 decades of life and that has_material_basis_in homozygous mutation in the IL7 gene on chromosome 8q21."*

**Identifiers**

| Source | Identifier |
|---|---|
| MONDO | MONDO:0032667 (immunodeficiency 130 with HPV-related verrucosis) |
| Broader MONDO class | MONDO:0015131 (combined immunodeficiency) |
| OMIM | 618309 |
| Disease Ontology | DOID:0061171. The older term DOID:0061095 is obsolete and was merged into it. |
| Orphanet, ICD‑10/11, MeSH | Not found in my searches. ICD‑10 D81.x (combined immunodeficiencies) would apply generically, but I did not confirm a specific code. |

**Synonyms.** IMD130; EV5 (epidermodysplasia verruciformis, susceptibility to, 5); IL7 deficiency; combined immunodeficiency due to IL7 deficiency.

One OMIM search snippet still showed the older title, "EV5", for #618309. The naming has evidently changed over time.

**Source of the information.** Everything is from individual patient case reports and a single case series (7 genotyped individuals, 6 affected). There are no aggregated registry data.

## 2. Etiology

**Cause.**
- Homozygous IL7 loss‑of‑function variants.
- All patients' plasma lacked IL‑7. The authors state: *"no IL-7 was detectable in plasma samples from any of the patients (P1–P6)"* and conclude that *"the 6 patients have AR complete IL-7 deficiency"* (PMID 39352394).

**Genetic risk factors.**
- The only established risk factor is biallelic IL7 pLOF variants.
- Consanguinity: Kindred D was *"born to a consanguineous Arab family"* (PMID 39352394).
- Founder haplotype: P1 and P2 share a ~21.67 Mb haplotype [summary, unverified].

**Environmental and infectious risk factors.**
- HPV exposure, which is ubiquitous, is needed for the cutaneous phenotype.
- Exposure to *Cryptococcus* and mycobacteria drives the opportunistic infections.

**Protective factors and gene–environment interactions.**
- No genetic or environmental protective factors are documented.
- The only interaction described is between host genotype and HPV.
- One modifier is reported: P2 also carried neutralizing anti‑IFN‑α autoantibodies [summary, unverified]. These could add to susceptibility to viral infection.

## 3. Phenotypes

All frequencies below are out of the 6 patients in PMID 39352394. Items marked † come from the unverified summary.

| Phenotype | HPO term | Frequency | Onset, course and notes |
|---|---|---|---|
| Disseminated, refractory cutaneous warts / verrucosis | HP:0200043 (Verrucae); HP:0032215 (Disseminated cutaneous warts); HP:5210306 (Chronic warts) | 6/6 † ("persistent, disseminated, and treatment-refractory HPV-driven cutaneous warts") | Usually starts in the first 3 decades (DO definition); chronic and progressive. HPV‑3 is named in the Horev title (PMID 25981006). Large effect on quality of life (disfiguring, refractory); no formal QoL data. |
| Combined immunodeficiency | HP:0005387 (Combined immunodeficiency) | 6/6 | Lifelong |
| T‑cell lymphopenia | HP:0005403 (Decreased total T cell count) | 6/6 | Profound |
| CD4 lymphopenia | HP:5210418 (Decreased total CD4+ T cell count) | 6/6 | — |
| CD8 lymphopenia | HP:5210426 (Decreased total CD8+ T cell count) | 6/6 † | — |
| Low naive T cells | HP:0031397 (Decreased naive T cell proportion) | 6/6 | Low TRECs and low recent thymic emigrants |
| Skin squamous cell carcinoma | HP:0006739 (Squamous cell carcinoma of the skin) | 2/6 † (P3, P4; associated with α‑HPV) | Adult |
| Invasive fungal disease | HP:0002841 (Recurrent fungal infections) | 4/6 † | Adult |
| Cryptococcal meningitis | HP:0032160 (Cryptococcal meningitis) | 3/6 † (P2, P4, P5) | Life‑threatening |
| Mycobacterial disease | HP:0011274 (Recurrent mycobacterial infections) | 2/6 † (P1 *M. tuberculosis*; P2 *Mycobacterium* spp.) | — |
| Recurrent VZV | HP:0032275 (Recurrent shingles) | 2/6 † | — |
| Antiphospholipid syndrome | HP:0003613 (Antiphospholipid antibody positivity) | 1/6 † (P3) | — |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — |

**Laboratory findings that were normal or relatively preserved** (PMID 39352394):
- NK cells, γδ T cells and myeloid cells were normal.
- B cells were normal or slightly low.
- IgG, IgA, IgM and IgE were normal, and vaccine responses were protective †.

## 4. Genetic and molecular information

**Gene.** IL7: HGNC:6023, Ensembl ENSG00000104432, 8q21.13, 11 exons, UniProt P13232 (177 amino acids) ([NCBI Gene 3574](https://www.ncbi.nlm.nih.gov/gene/3574)).

**Pathogenic variants (all homozygous, germline)** (PMID 39352394):

| Kindred | Patient(s) | Variant | Variant class | Expression in HEK293T † |
|---|---|---|---|---|
| A and B | P1, P2 | c.284del, p.N95Ifs*11, exon 4 (verbatim: "*Both P1 (Kindred A) and P2 (Kindred B) were homozygous for a single nucleotide deletion, c.284del, in exon 4 of IL7*") | Frameshift | Weak truncated band (~15 kDa) |
| C | P3 | c.3G>A, p.M1? | Start‑loss | No protein |
| D (consanguineous Arab family; most likely the family previously reported by Horev et al. 2015, ref. 29) | P4–P6 | c.205A>T, p.R69* | Nonsense | No protein |

**Function of the variants.** Supernatants from cells carrying the variants did not induce STAT5 phosphorylation in IL‑7‑responsive cells (TAIL7, Ba/F3) †. All three are complete loss‑of‑function alleles.

**ACMG classification.** No ClinVar classifications were retrieved.

**Population frequency.**
- *"None of the 3 IL7 variants was found in the homozygous or heterozygous state in public databases"* (gnomAD v2.1.1, ExAC, 1000 Genomes, BRAVO, ATAVDB).
- gnomAD contains *"No pLOF and only 3 missense"* IL7 variants in the homozygous state (minor allele frequency 5.2×10⁻⁴ to 4×10⁻³).
- The gene is under strong purifying selection (CoNeS −1.2) (PMID 39352394).

**Other categories.** No modifier genes, epigenetic data or chromosomal abnormalities are reported. Heterozygous carriers are unaffected.

## 5. Environmental information

**Infectious agents.**
- HPV: NCBITaxon:10614 (Human papillomavirus 3) in the Horev patient (PMID 25981006). α‑HPV in the patients with squamous cell carcinoma †.
- NCBITaxon:5206 (Cryptococcus <basidiomycete fungi>).
- *Mycobacterium tuberculosis* and other mycobacteria.
- VZV.

**Toxins and lifestyle factors.** None reported. Sun exposure is plausibly relevant to HPV‑associated skin cancer, but this is not documented for this disorder.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic IL7 pLOF variants (frameshift, start‑loss or nonsense) **lead to** no IL‑7 protein being produced. This is shown in HEK293T expression studies.
2. The absent ligand **results in** undetectable IL‑7 in plasma and nasopharyngeal samples. This is shown in patients.
3. Without ligand, the IL‑7Rα/γc receptor is not engaged, which **leads to** loss of IL‑7‑driven JAK–STAT5 signalling. This is shown with patient supernatants.
4. Loss of this signal **results in** markedly reduced thymopoiesis. Thymic output is low but not absent, as shown by very low sjTRECs and recent thymic emigrants, a remnant or absent thymus, and low TCR diversity. In the authors' words, thymopoiesis is *"reduced to residual levels in AR IL-7 deficiency"* compared with *"abolished in AR IL-7R deficiency"*.
5. The defect then branches:
   - **5a.** Naive CD4⁺ and CD8⁺ αβ T cells, MAIT cells and iNKT cells **are depleted**. Naive T cells show reduced c‑Myc target expression †, and peripheral CD4⁺ T cells proliferate poorly.
   - **5b.** γδ T cells and some αβ subsets **are preserved**. Effector memory cells are enriched and Tregs are high †.
   - The authors hypothesize that this subset is supported by another IL‑7R‑binding cytokine, possibly TSLP. This is **inferred, not demonstrated**: TSLP was not measured.
6. Low naive T cells, low TCR diversity and impaired T‑cell expansion **lead to** defective T‑cell control of cutaneous HPV in keratinocytes. This step is inferred. The result is chronic disseminated warts, and in some patients α‑HPV‑associated squamous cell carcinoma.
7. The same T‑cell deficit **leads to** susceptibility to intracellular and opportunistic pathogens: *Cryptococcus* (meningitis), mycobacteria and VZV.

B, NK and myeloid lineages remain intact, unlike in mice. This means antibody responses are largely preserved.

**Suggested GO terms**
- GO:0038111 (interleukin-7-mediated signaling pathway)
- GO:0005139 (interleukin-7 receptor binding)
- GO:0097696 (cell surface receptor signaling pathway via STAT)
- GO:0033077 (T cell differentiation in thymus)
- GO:0002260 (lymphocyte homeostasis)

**Suggested CL terms**
- CL:0000898 (naive T cell)
- CL:0000624 (CD4-positive, alpha-beta T cell)
- CL:0000940 (mucosal-associated invariant T cell)
- CL:0000814 (mature NK T cell). This is the closest match for iNKT cells; there is no exact term.
- CL:0000798 (gamma-delta T cell)
- CL:0000815 (regulatory T cell)
- CL:0000312 (keratinocyte), the target cell of HPV
- CL:0002293 (epithelial cell of thymus), a known IL‑7‑producing stromal cell (general biology)

**Omics.** Deep immunophenotyping, TCR repertoire analysis and transcriptomics of naive T cells were reported. No single‑cell, spatial or CRISPR‑screen data are available.

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary | UBERON:0002097 (skin of body), especially acral sites (UBERON:0002398 (manus), UBERON:0002387 (pes)), though lesions are generalized. UBERON:0002370 (thymus), which is hypoplastic or absent. |
| Secondary | UBERON:0002360 (meninx), via cryptococcal meningitis. Lungs and other organs in mycobacterial disease †. |
| Systems | Immune and integumentary |
| Subcellular | IL‑7 is a secreted cytokine acting in the extracellular space. I found no exact GO cellular component term in OLS. |
| Lateralization | Not applicable; lesions are disseminated and bilateral. |

## 8. Temporal development

- **Onset.** Warts usually start in childhood or the first 3 decades (DO definition). The disease is insidious, with no neonatal SCID presentation.
- **Diagnosis in adulthood.** Patients were diagnosed as adults aged 22–59 (PMID 39352394). Reported ages differ slightly between sections of the paper.
- **Course.** Chronic and lifelong, with refractory warts and late complications: SCC, opportunistic infections, and possible autoimmunity.
- **Remission and stages.** No spontaneous remission or formal staging has been reported.

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive: *"asymptomatic relatives… were either heterozygous or homozygous WT, consistent with an AR trait"* (PMID 39352394).
- **Penetrance.** Appears complete for immunodeficiency in the 6 homozygotes. Expressivity of infections is variable.
- **Prevalence.** Extremely rare. About 6–7 patients in 4 kindreds have been reported worldwide, from Colombian, Israeli Arab and Japanese ancestries. There are no incidence or prevalence figures.
- **Founder effect.** A possible founder haplotype links P1 and P2 †.
- **Consanguinity.** Present in Kindred D.
- **Sex ratio.** Both sexes are affected. The study enrolled 4 women and 3 men †.

## 10. Diagnostics

**Laboratory tests**
- Lymphocyte subset flow cytometry: low CD3, CD4 and CD8, low naive and recent thymic emigrant T cells, low MAIT and iNKT cells, with normal NK, γδ T and B cells.
- TREC quantification (low).
- TCR repertoire (reduced diversity).
- Proliferation assays (poor response to PHA and anti‑CD3/CD28).
- Normal immunoglobulins.
- **Plasma IL‑7 is undetectable.** This is the key biomarker that separates IL‑7 deficiency from *IL7R* SCID. It is inferred rather than tested, but in IL‑7R deficiency IL‑7 would be expected to be present or high.

**Biopsy and pathology.** Warts or verrucous plaques, with HPV typing (HPV‑3; α‑HPV in SCC lesions).

**Genetic testing**
- Whole exome or genome sequencing, or IEI/CID panels that include IL7. Exome sequencing identified the reported variants.
- Single‑gene testing is appropriate for relatives.
- Chromosomal microarray, karyotype, FISH, mtDNA and repeat‑expansion testing are not relevant.
- The IUIS 2024 classification lists IL‑7Rα deficiency under T−B+ SCID. In my search I did not confirm a separate IL‑7 ligand entry ([IUIS 2024](https://rupress.org/jhi/article/doi/10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the)).

**Differential diagnosis**
- Other causes of persistent HPV infection: inherited persistent HPV infection has at least 83 monogenic etiologies ([review, PMC10922824](https://pmc.ncbi.nlm.nih.gov/articles/PMC10922824)). These include classic EV (TMC6, TMC8, CIB1), CXCR4 (WHIM syndrome), DOCK8, GATA2, STK4 and RHOH.
- Idiopathic CD4 lymphopenia.
- HIV infection.
- IL7R SCID (presents in infancy with absent T cells).

**Screening.** TREC‑based newborn screening may detect it, because TRECs are low. This is unproven for this disorder. Cascade carrier testing is possible in affected families.

## 11. Outcome and prognosis

- **Survival.** Patients survive into adulthood, up to their late 50s. There are no survival statistics.
- **Major morbidity.** Disfiguring, refractory warts; HPV‑associated SCC; cryptococcal meningitis; mycobacterial disease.
- **Disability and QoL.** No formal quality‑of‑life or disability data exist.
- **Prognostic factors.** Not defined. Residual thymic tissue was seen only in the youngest patient (P1) †, which suggests thymic output declines with age.

## 12. Treatment

There is no disease‑specific evidence base; management comes from case experience.

**Wart treatment.** Standard local therapies have largely failed ("treatment‑refractory"):
- NCIT:C40030 (Cryotherapy)
- NCIT:C1431 (Imiquimod)
- NCIT:C1600 (Cidofovir)

I could not confirm per‑patient therapies.

**Infections.** Treated with NCIT:C514 (Antifungal Agent) for cryptococcosis and with antimycobacterial therapy.

**Surgery.** Excision of SCC.

**Replacement therapy (proposed).** The authors suggest patients *"may benefit from replacement therapy with recombinant IL-7"* †. A candidate is NCIT:C77879 (Glycosylated Recombinant Human Interleukin-7), also called CYT107 (NCIT:C20510 is Interleukin-7). No trial in IL‑7‑deficient patients was found.

**HSCT.** The authors argue that IL‑7‑deficient patients, *"unlike IL-7R–deficient patients, will not benefit from allogenic hematopoietic stem cell transplantation"* † (NCIT:C15431, Hematopoietic Cell Transplantation). The reason is that IL‑7 is made by non‑haematopoietic stromal cells, which transplantation does not replace.

**Not reported.** Gene therapy, RNA therapies, pharmacogenomic data and registered NCT trials.

## 13. Prevention

- **Primary prevention.** Genetic counselling for an AR condition carries a 25% recurrence risk for carrier couples. Carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.
- **HPV vaccination.** Plausible, but there are no outcome data. Its effect may be limited given the T‑cell deficit, although antibody responses are preserved †.
- **Tertiary prevention.** Regular dermatological surveillance for SCC, sun protection, and vigilance for cryptococcal and mycobacterial infection. Prophylaxis is not standardized.

## 14. Other species and natural disease

- No naturally occurring IL7 deficiency was found in animals; I did not check OMIA.
- The mouse ortholog is *Il7* (NCBITaxon:10090 (Mus musculus)).
- IL‑7 signalling is conserved in mammals, but its dependence differs by species: mouse B lymphopoiesis is IL‑7‑dependent, human B lymphopoiesis is not.
- No zoonotic aspect.

## 15. Model organisms

**Il7 knockout mouse** (von Freeden‑Jeffry et al., J Exp Med 1995;181:1519–26, PMID 7699334):
- *"Mutant mice were highly lymphopenic in the peripheral blood and lymphoid organs"*.
- *"Thymic cellularity was reduced 20-fold… Splenic T cellularity was reduced 10-fold"*.
- *"Bone marrow B lymphopoiesis was blocked at the transition from pro-B to pre-B cells"* ([JEM](https://rupress.org/jem/article/181/4/1519/25262/Lymphopenia-in-interleukin-IL-7-gene-deleted-mice); I did not retrieve the PMID in this session).

**How well the mouse recapitulates the human disease.**
- It reproduces the T‑cell lymphopenia.
- It does not reproduce the preserved human B cells.
- It does not reproduce the preserved human γδ T cells: mice lacking IL‑7 or IL‑7R lose γδ T cells.
- No HPV wart phenotype has been reported, as mice are not hosts for human HPV.

**Related models.**
- *Il7r*⁻/⁻ mice show an earlier thymic block.
- *Tslp* and *Crlf2* knockout mice have normal T, B and NK counts † (PMID 39352394).
- A later study (Peschon et al.; [PMC1363799](https://pmc.ncbi.nlm.nih.gov/articles/PMC1363799)) proposed that IL‑7 mainly drives lymphocyte expansion rather than being required for maturation.

**Resources.**
- MGI lists 0 models attached to the DO term ([MGI](https://www.informatics.jax.org/disease/OMIM:618309)).
- Patient‑derived EBV‑B cells and SV40 fibroblasts exist, and IL‑7 was undetectable in their supernatants. This makes them useful in vitro models.

---

### Key citations
- Horev L, Unger S, Molho‑Pessach V, … Warnatz K, Ramot Y, Zlotogorski A. "Generalized verrucosis and HPV-3 susceptibility associated with CD4 T-cell lymphopenia caused by inherited human interleukin-7 deficiency." *J Am Acad Dermatol* 2015;72(6):1082–4. PMID 25981006; doi:10.1016/j.jaad.2015.02.1118 ([OSTI](https://www.osti.gov/pages/biblio/1460421-generalized-verrucosis-hpv-susceptibility-associated-cd4-cell-lymphopenia-caused-inherited-human-interleukin-deficiency)).
- Arango‑Franco CA, … Casanova JL, Puel A. "IL-7–dependent and –independent lineages of IL-7R–dependent human T cells." *J Clin Invest* 2024;134(19):e180251. PMID 39352394; PMC11444196; doi:10.1172/JCI180251 ([JCI](https://www.jci.org/articles/view/180251)). Abstract: *"We report 6 adults (aged 22 to 59 years) from 4 kindreds and 3 ancestries (Colombian, Israeli Arab, Japanese) carrying homozygous IL7 loss-of-function variants resulting in combined immunodeficiency (CID)… inherited IL-7 deficiency impairs T cell development less severely and in a more subset-specific manner than IL-7R deficiency."*
- von Freeden‑Jeffry U, et al. *J Exp Med* 1995;181:1519–26 ([JEM](https://rupress.org/jem/article/181/4/1519/25262/Lymphopenia-in-interleukin-IL-7-gene-deleted-mice)).
- IUIS 2024 classification of inborn errors of immunity ([J Hum Immunity](https://rupress.org/jhi/article/doi/10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the)).
- NCBI Gene IL7 ([3574](https://www.ncbi.nlm.nih.gov/gene/3574)); MGI/DO disease page ([OMIM:618309](https://www.informatics.jax.org/disease/OMIM:618309)).

**Remaining gaps**
- Per‑patient sex, HPV types and treatments (in Supplemental Table 1 of PMID 39352394).
- ClinVar classifications.
- Orphanet and ICD codes.

These are worth checking before entering the data into the knowledge base.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0061171` (2 mentions)
- `OMIM:618309` (5 mentions)
- `DOID:0061095` (1 mention)

45 of 49 terms resolved to a current term; the rest could not be looked up either way.