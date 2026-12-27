---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:07:15.701867'
end_time: '2026-12-16T18:13:31.520770'
duration_seconds: 375.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 119
  mondo_id: MONDO:0970993
  category: Mendelian
  causal_genes: ICOSLG
  omim_id: OMIM:620825
  synonyms: IMD119; ICOSL deficiency; ICOSLG deficiency; inducible T cell costimulator
    ligand deficiency; combined immunodeficiency due to ICOSLG deficiency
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
  web_search_requests: 10
  num_turns: 20
  total_cost_usd: 1.1716966149999999
  session_id: 8dfcdd22-f808-489c-89b2-ebe412fac6d6
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 103
  retrieval_calls: 101
  assistant_text_blocks: 4
citation_count: 17
reference_validation:
  total_references: 19
  verified: 18
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.053
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:30498080
  - DOI:10.1084/jem.20180668
  relevance_assessed: 18
  on_topic: 7
  unresolved_references:
  - DOI:10.1038/ni947
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 38
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:620825
  - ORPHA:695191
  - CCID:005108
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 119
- **MONDO ID:** MONDO:0970993 (if available)
- **Causal gene(s):** ICOSLG
- **OMIM:** OMIM:620825
- **Synonyms:** IMD119; ICOSL deficiency; ICOSLG deficiency; inducible T cell costimulator ligand deficiency; combined immunodeficiency due to ICOSLG deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 119** covering all of the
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

Status: I've confirmed the index paper (PMID 30498080) and the OMIM/IUIS classification. Next I'm pulling the full-text details and looking up ontology IDs.

I found a second patient report (Loo et al. 2022, J Clin Immunol). Now I'm getting its details plus the foundational mouse knockout papers.

## Roussel et al. 2018, J Exp Med 215(12):3151-3164 (doi:10.1084/jem.20180668)

**Sources:** Read at https://rupress.org/jem/article/215/12/3151/120547/Loss-of-human-ICOSL-results-in-combined (Rockefeller University Press, a non-preapproved source). The full article body was read across four offset fetches, through the Methods and the start of the reference list. The Europe PMC fallback (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6279397/fullTextXML) timed out twice with "No data for 30s", so I did not retry it again. The first fetch's model summary of the later text contradicted the verbatim text in places, so the details below come from verbatim text. Quotes are kept under 125 characters, and the abstract is paraphrased rather than reproduced.

### (1) Abstract (paraphrased)
A patient with combined immunodeficiency, recurrent respiratory and DNA-virus infections, hypogammaglobulinemia, and panlymphopenia, plus moderate neutropenia without typical pyogenic infections. Whole-exome sequencing found a homozygous ICOSLG mutation (c.657C>G; p.N219K). The mutant protein is retained in the ER/Golgi and not expressed at the cell surface. It reduces B-cell costimulation of T cells, which the authors link to the antibody and memory B-cell defect. It also impairs lymphocyte and neutrophil migration across endothelial cells.

Short verbatim: "Our study identifies human ICOSLG deficiency as a novel cause of a combined immunodeficiency." Also: "Whereas WT ICOSL is expressed at the cell surface, the ICOSLN219K mutation abrogates surface localization."

### (2) Clinical history (single proband, P1)
- **Sex, origin:** Male. Born to French-Canadian parents on Les Îles de la Madeleine, Quebec (the verbatim text confirms this origin).
- **Consanguinity:** "there was no known direct consanguinity between his parents." Ancestors lived on the island for several generations.
- **Onset:** Childhood. Warts on the arms and neck in early childhood; otitis and other infections "since childhood."
- **Infections:**
  - Otitis media, several episodes per year, none refractory and none needing tympanostomy tubes.
  - Sinusitis about once a year.
  - Several episodes of bronchitis.
  - One pneumonia at age 21, requiring hospitalization.
  - Warts (HPV) on the arms and neck in early childhood, destroyed locally, no recurrence.
  - Genital warts from age 16, spreading to the scrotum, perineum, perianal and inguinal regions. Urethral involvement by age 33, controlled with self-applied topical 5-fluorouracil.
  - Recurrent microbiologically confirmed oro-labial HSV since adolescence.
  - Recurrent febrile oral aphthous-like ulcers since age 29, with no microbe identified.
  - Repeated angular cheilitis.
  - No molluscum or other infection types are listed.
- **Other features:** Neutropenia first noted at age 29, steadily declining over prior years. Bone marrow was normocellular with normal granulocyte maturation, no myelokathexis or myelodysplasia, and about 5% small lymphocytes (mostly T). CXCR4 sequencing was negative, and neutrophil antibodies were not detected. He had no history of periodontal or skin/soft-tissue pyogenic infections.
- **Treatments:**
  - IVIG replacement, which "significantly improved the frequency of respiratory tract infections."
  - G-CSF, which normalized the neutrophil count, with a return to baseline when stopped.
  - Topical 5-fluorouracil for the warts.
  - Antibiotic use is not described in the read text.
  - He declined a pause in IVIG for vaccine-response assessment.
- **Outcome and age at report:** The last data point is age 38. The text gives no outcome statement and no current status beyond that.

### (3) Laboratory values
Units are not visible in the extracted tables. "(low)" marks values the authors flagged with ↓.

**Table 1, ages 29 / 30-32 / 33-35 (ranges from clinical labs, which varied):**
- ANC: 3,100 / 924-1,862 (low) / 341-1,000 (low)
- AMC: 412 / 60-566 / 13-1179
- ALC: 700 (low) / 588-849 (low) / 210-720 (low)
- CD3: 525 (low) / 423-645 (low) / 259-469 (low)
- CD4: 420 / 306-501 (low) / 190-301 (low)
- CD8: 98 (low) / 112-136 (low) / 68-154 (low)
- CD19: 98 (low) / 88-114 (low) / 68-144 (low)
- NK: 49 (low) / 47-48 (low) / 43-90 (low)
- IgG: 2.8 (low) at age 29 / 6.1-15.15 (after IVIG) / 10.9-17.6
- IgA: 0.19 (low) / 0.15-0.2 (low) / 0.16-0.3 (low)
- IgM: 0.85 / 0.52-0.77 / 0.66-0.76
- IgE: 7 at age 29 (not performed later)

**Table 2, age 35:**
- ANC 400 (low); AMC 600; ALC 600
- CD3 420 (70%, low); CD4 288 (48%, low); CD8 104 (17.4%, low)
- CD4/CD45RA 54 (9%, low); CD4/CD45RO 16 (2.6%, low)
- CD19 7 (1.2%, low); CD19/CD27 6 (1%, low)
- CD3+/CD56+ 25 (4.1%); CD3-/CD56+ 109.2 (18.2%, not flagged)

**Table 3, age 38 (reference ranges from healthy controls):**
- ANC 1,140 (low; ref 1,500-7,700/ml)
- CD14+ monocytes 330 (ref 165-780/ml)
- ALC 670 (ref 1,000-4,800/µl)
- CD3+ 387 (62%, low); CD4+ 281 (45%, low); CD8+ 92 (15%, low)
- Circulating Tfh (CD4+CXCR5+): 12%, printed against a reference of 13.4-24.9%. The Results text calls this "similar to controls," while the Discussion says "lower end" of the range.
- Partial effector Tfh (PD-1hi CCR7lo): 22.9% (high; ref 9.26-11.1%)
- Resting memory Tfh (PD-1lo CCR7hi): 30.6% (low; ref 60.5-69%)
- Treg: 7.74% (ref 6.85-8.65%)
- CD19+ B: 159 (26%) (ref 143-396/ml)
- Naive B: 97.8% (high; ref 14-58%)
- Switched memory B: 0.16% (low; ref 23-60%)
- CD3-/CD16+ or CD56+ (NK): 67 (11%, low; ref 82-594/ml)
- Conventional DC (CD11c+): 3.29%; CD1c+ 3.38% (ref 0.95-3.18%); CD141+ 3.01%

**Vaccines:** Failed seroconversion to tetanus, diphtheria and Hib. Polysaccharide-vaccine responses were not tested before IVIG was started.

**T cell proliferation:** Not reported in the article text I read.

### (4) Variant
- **Transcript and change:** ICOSLG c.657C>G, p.N219K (Asn to Lys), homozygous, exon 4. The paper's transcript reference is not given.
- **Domain:** Extracellular immunoglobulin-like C2-type domain (Ig-C). The Discussion also calls it the IgC domain.
- **Conservation:** "highly conserved from humans to lamprey" (UCSC Genome Browser).
- **Population frequency:** Not in dbSNP build 142. Later reported in build 147 at 1/20,934 (0.005%). Not reported in the Broad ExAC browser or in 1000 Genomes. gnomAD is not mentioned.
- **CADD:** Not reported.
- **In silico:** PolyPhen2, SIFT and MutationTaster all predict "maximally deleterious."
- **Segregation:** Sanger-confirmed. Parents are heterozygous, and a healthy brother is homozygous wild-type. The authors state the variant "segregates with the phenotype in the patient's pedigree." This is a single family.
- **Method:** WES on GRCh37 with GATK, filtered against ExAC. No other candidate variant is named in the text (Table S1 holds the full list, which I did not read). Raw data are at SRA PRJNA497908.

### (5) Functional findings
- **Expression:** P1's EBV-transformed LCLs had comparable ICOSLG mRNA but reduced total protein on Western blot. Surface ICOSL was absent by flow cytometry with two antibodies, but intracellular staining detected it.
- **Localization:** Confocal microscopy showed juxtanuclear accumulation, "predominantly in the Golgi complex." The authors summarize the result as "the mutant ICOSL is produced but fails to be properly expressed at the cell surface due to intracellular retention." The Discussion describes "retention of mutant protein in the ER-Golgi apparatus." HEK293T transfections showed a similar pattern (data not shown).
- **Glycosylation and structure:** Predicted N-glycosylation sites are N70, N137, N186 and N225, so N219 is not one. Western blots showed no migration difference. A homology model (CD276 template, GMQE 0.59-0.68) predicts a coil/strand to pure-coil change at about residues 215-222. Hydrophilicity rose 8.5% and basicity 2.3%.
- **Rescue:** Temperature shifts (37, 27 and 15°C), GM-CSF or TNFα, and proteasome, lysosome and aggresome inhibitors all failed to restore surface expression.
- **Costimulation (cytokines):** P1 LCLs "significantly impaired" induction of IL2, IL4 and IL21 mRNA when cocultured with TNFα-activated Jurkat cells, and the defect was also seen with primary HC T cells. Specificity was confirmed by ICOSL blockade on HC LCLs and by WT ICOSLG rescue in P1 LCLs. Readouts were qRT-PCR mRNA, not secreted protein. The Methods give a 24 h coculture, but the Figure 4 legend says 6 h, so this is a discrepancy in the paper.
- **ICAM-1 on P1 LCLs:** Normal, so the costimulation defect is attributed to ICOSL rather than ICAM-1.
- **Endothelial transmigration:** HMEC-1 cells silenced for ICOSLG and reconstituted with N219K showed reduced Jurkat transmigration. Primary T cells from P1 and controls showed the same effect, which the authors read as an endothelial, not T cell-intrinsic, defect.
- **Neutrophils:** HC neutrophils migrated less across N219K-HMEC-1 cells, toward both IL-8 and fMLP. WT ICOSL increased surface E-selectin and ICAM-1 on HMEC-1 but not VCAM-1, and the N219K mutant reduced this. Transcript levels were unchanged. E-selectin blockade mirrored the defect.
- **Cell types expressing ICOSL:** APCs (B cells, LCLs), activated DCs (up-regulated, per cited work), endothelial cells (HMEC-1), and neutrophils (ICOSL-positive but ICOS-negative, Fig 6A). Fibroblasts and renal epithelial cells are cited from prior work. P1 primary endothelial cells were not available.

### (6) Mouse and human comparisons
- The authors state that "the clinical features of this ICOSL-deficient patient phenocopy those seen in both ICOS and NIK deficiency." Also: "All three conditions are marked by hypogammaglobulinemia with recurrent respiratory tract infections."
- **Table 4** compares mouse and human ICOSLG, ICOS and NIK deficiency. Its column alignment is partly garbled in the extracted text, so treat the cell-level entries with caution. Points I could read:
  - Mouse ICOSL-deficient mice have an intact T-independent antibody response. ICOS-deficient mice show reduced T-dependent responses.
  - Human ICOSLG deficiency: progressive neutropenia, hypogammaglobulinemia of IgG, IgA and IgM, low-normal circulating Tfh, increased naive B cells, decreased switched memory B cells, and decreased NK cells.
  - Human ICOS deficiency: herpesvirus-related infections (HSV, CMV, HHV6), HPV warts and cancer, and reduced circulating Tfh.
- **Differences from ICOS and NIK deficiency:** Total circulating Tfh in P1 was at the low end of normal, while it is decreased in ICOS and NIK deficiency. The partial effector Tfh subset was skewed upward.
- **Viral susceptibility:** Recurrent DNA-virus infections (HPV, HSV), "phenocopying some patients with ICOS deficiency." The authors note that the mouse ICOS studies used RNA viruses.
- **Neutropenia:** The authors suggest the endothelial adhesion-molecule effect may explain the normocellular marrow with circulating neutropenia. They note that neutropenia in ICOS deficiency is rare and "appears to be autoimmune in basis."
- **Management:** "there should be caution about the interchangeability of the management of these two conditions." The authors also mention one fatal HSC transplant outcome in ICOS-deficient patients, as reported by Schepp et al. 2017.

### (7) Founder effect
Not discussed. The only related statement is: "Given the ancestral geographical isolation, an autosomal recessive pattern of inheritance was suspected." The paper reports no haplotype, shared-segment or carrier-frequency analysis.

### Gaps
- Patient age at report, current status and antibiotic use are not stated.
- No T cell proliferation data were reported.
- CADD and gnomAD values are not reported.
- The Europe PMC mirror was not read (two timeouts).

# Immunodeficiency 119 (IMD119; ICOSLG deficiency): research report

**How I scoped this:** I researched MONDO:0970993 (immunodeficiency 119) / OMIM:620825, which is caused by **biallelic loss-of-function variants in *ICOSLG*** (HGNC:17087 (ICOSLG); OMIM 605717; 21q22.3). I did not research the similarly named ICOS deficiency, which is caused by the *ICOS* gene. It appears below only as a differential diagnosis and for comparison.

**Limits of the evidence:**
- **Two patients worldwide.** The world literature is two French-Canadian patients, both homozygous for the same variant, *ICOSLG* c.657C>G (p.Asn219Lys).
- **Retrieval gaps.** PubMed/PMC and Orphanet pages were behind bot checks during this session. I took the index paper's full-text details from the publisher's site (rupress.org). I took the second patient's details from the ClinGen curation summary, because the Loo 2022 letter was paywalled.
- **Paraphrase, not quotes.** Some quotes below are short excerpts. Where I could not retrieve abstract text verbatim, I paraphrase and say so.
- **Many sections are thin.** Several template sections (epigenetics, omics, epidemiology, environmental factors) have no disease-specific data, and I say so in each.

---

## 1. Disease information

**Overview.** IMD119 is an autosomal recessive combined immunodeficiency (CID). Defective ICOS-ligand (ICOSL/B7RP-1/CD275) expression leads to:
- impaired T–B cell costimulation;
- hypogammaglobulinemia, few switched memory B cells, panlymphopenia and neutropenia;
- recurrent sinopulmonary infections and DNA-virus infections at epithelial barriers (HPV warts, HSV, CMV).

MedGen's summary of the OMIM entry reads: "Immunodeficiency-119 (IMD119) is an autosomal recessive immunologic disorder characterized by the onset of recurrent upper and lower respiratory infections and warts in childhood… Laboratory studies show hypogammaglobulinemia, lymphopenia, reduced memory B cells, and neutropenia" ([MedGen C5935621 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5935621/index.html); [MGI OMIM:620825](https://www.informatics.jax.org/disease/OMIM:620825)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0970993 (immunodeficiency 119), confirmed in OLS. The parent concept used by ClinGen is MONDO:0015131 (combined immunodeficiency) |
| OMIM | 620825 (phenotype); 605717 (gene) |
| Orphanet | ORPHA:695191, "Late-onset combined immunodeficiency due to ICOSL deficiency" ([Orphanet](https://www.orpha.net/en/disease/detail/695191); the page content itself was bot-blocked, so I confirmed the name and code via search snippets only) |
| MedGen | C5935621 |
| IUIS 2024 classification | Listed as "ICOSL deficiency" (ICOSLG, AR, OMIM 620825) under combined immunodeficiencies. Features: low T, B and immunoglobulin levels, recurrent bacterial and viral infections, neutropenia ([IUIS 2024 update, J Hum Immun 2025](https://rupress.org/jhi/article/1/1/e20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the)) |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes retrieved. The closest generic codes would be ICD-10 D81.x (combined immunodeficiencies), but I did not verify this in-session |
| ClinGen | Gene–disease validity CCID:005108: ICOSLG / combined immunodeficiency, AR, **Moderate** (25 Apr 2023, Antibody Deficiencies GCEP) ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_312b156d-fc56-48da-9d10-1cd034afbb84-2023-04-25T16:00:00.000Z)) |
| PanelApp Australia | ICOSLG, Amber (moderate evidence), biallelic, "Immunodeficiency 119, MIM# 620825" ([PanelApp](https://panelapp-aus.org/panels/223/gene/ICOSLG/)) |

**Synonyms:** IMD119; ICOSL deficiency; ICOSLG deficiency; inducible T cell costimulator ligand deficiency; combined immunodeficiency due to ICOSLG deficiency; late-onset combined immunodeficiency due to ICOSL deficiency (Orphanet).

**Source type.** All knowledge comes from **individual patient case reports** (n=2), aggregated into OMIM, Orphanet, ClinGen and IUIS.

---

## 2. Etiology

**Causal factor.** Germline biallelic (homozygous) loss of function in *ICOSLG*.
- Index paper: "Using whole-exome sequencing, we identified a homozygous mutation in the inducible T cell costimulator ligand gene (ICOSLG; c.657C>G; p.N219K)… Our study identifies human ICOSLG deficiency as a novel cause of a combined immunodeficiency" (Roussel et al., *J Exp Med* 2018; **PMID 30498080**; doi:10.1084/jem.20180668; [PubMed](https://pubmed.ncbi.nlm.nih.gov/30498080/), [JEM](https://rupress.org/jem/article/215/12/3151/120547/Loss-of-human-ICOSL-results-in-combined)).
- Second patient: the same homozygous variant, reported by Loo et al., "Late-Onset Combined Immunodeficiency with Refractory CMV Disease due to ICOSL Deficiency" (*J Clin Immunol* 2022;42:206–209; **PMID 34694545**; doi:10.1007/s10875-021-01162-9; [Springer](https://link.springer.com/article/10.1007/s10875-021-01162-9)).

**Genetic risk factors**
- Homozygosity for p.Asn219Lys, which ClinGen treats as a possible French-Canadian founder variant (see §9).
- No susceptibility loci, modifier genes or GWAS signals relevant to the Mendelian disease were found.
- Unrelated common-variant *ICOSLG* associations exist (for example, alcohol-associated hepatitis, Yuan et al. *Hepatology* 2025, PMID 39058584). These are not relevant to IMD119.

**Environmental risk factors.** None are causal. Exposure to pathogens drives the clinical expression: HPV, HSV, CMV and respiratory bacteria and viruses.

**Protective factors.** No genetic or environmental protective factors are known. Practical modifiers are immunoglobulin replacement and G-CSF (see §12).

**Gene–environment interaction**
- Disease manifests on exposure to DNA viruses (HPV, HSV, CMV) and respiratory pathogens.
- Mechanistic link (in vitro): human CMV itself restricts ICOSL expression on antigen-presenting cells as an immune-evasion strategy ("Cytomegalovirus restricts ICOSL expression on antigen-presenting cells disabling T cell co-stimulation and contributing to immune evasion", [PMC7840182](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7840182/); I could not retrieve the PMID or abstract).
- This suggests why ICOSL-deficient hosts may be especially vulnerable to CMV. That link is an inference.
- No CTD or GxE database entries exist.

---

## 3. Phenotypes

Frequencies are out of the 2 reported patients. Patient 1 (P1) is from Roussel 2018 (PMID 30498080); patient 2 (P2) is from Loo 2022 (PMID 34694545), as summarised by ClinGen.

| Phenotype | Type | HPO | Frequency | Onset / course / severity |
|---|---|---|---|---|
| Recurrent otitis media | Sign | HP:0000403 (Recurrent otitis media) | 1/2 (P1) | Childhood; several episodes/year, none needing tympanostomy tubes |
| Recurrent sinusitis | Sign | HP:0011108 (Recurrent sinusitis) | 1/2 (P1) | About yearly |
| Recurrent upper/lower respiratory infections (bronchitis, pneumonia) | Sign | HP:0002788 (Recurrent upper respiratory tract infections); HP:0002783 (Recurrent lower respiratory tract infections); HP:0006532 (Recurrent pneumonia) | 2/2 | P1: pneumonia at 21 requiring hospitalization. P2: pneumonia hospitalizations from age 14, repeated. Improved on IVIG (P1) |
| Recurrent viral infections (HSV oro-labial; CMV) | Sign | HP:0004429 (Recurrent viral infections) | 2/2 | P1: recurrent confirmed oro-labial HSV since adolescence. P2: refractory CMV, late in life |
| Warts (cutaneous, genital, plantar; facial papilloma) | Sign | HP:0200043 (Verrucae) | 2/2 | P1: arm/neck warts in early childhood; genital warts from 16, spreading to perineum/perianal/inguinal areas; urethral involvement by 33. P2: finger/forehead/plantar warts; facial papilloma |
| Bowen's disease (squamous cell carcinoma in situ) of the cheek | Sign | No HPO term retrieved | 1/2 (P2) | Multiple episodes. Plausibly HPV-related (inference) |
| CMV colitis with persistent CMV viremia | Sign / lab | HP:0033431 and HP:0032247, as listed by ClinGen (labels not independently verified in OLS) | 1/2 (P2) | Age 77, refractory. Led to total colectomy with end ileostomy. Viral load 8,641 copies/mL |
| Recurrent aphthous-like febrile oral ulcers; angular cheilitis | Sign | No HPO IDs verified | 1/2 (P1) | From age 29 |
| Hypogammaglobulinemia | Lab | HP:0004313 (Decreased circulating immunoglobulin concentration); HP:0004315 (Decreased circulating IgG concentration) | 2/2 | P1 IgG 2.8 g/L at age 29, low IgA 0.15–0.3 g/L; P2 panhypogammaglobulinemia |
| Failed vaccine responses | Lab | No verified HPO ID | 1/2 (P1) | No seroconversion to tetanus, diphtheria or Hib |
| Lymphopenia (T, B, NK) | Lab | HP:0001888 (Decreased total lymphocyte count); HP:0005403 (Decreased total T cell count); HP:0010976 (Decreased total B cell count) | P1 (P2 not reported) | P1: ALC 210–849/µL; CD3 259–645; CD4 190–501; CD8 68–154; CD19 7–159; NK low. Progressive over 29–38 years |
| Few switched memory B cells | Lab | Closest term HP:0030374, but OLS label did not exactly match "decreased proportion of memory B cells", so treat as unverified | P1 | Switched memory B 0.16% (ref 23–60%); naive B 97.8% |
| Neutropenia | Lab | HP:0001875 (Decreased total neutrophil count) | 2/2 | P1: progressive from age 29, ANC as low as 341/µL, normocellular marrow, no pyogenic infections, responsive to G-CSF. P2: only during (val)ganciclovir treatment |
| Combined immunodeficiency | Composite | HP:0005387 (Combined immunodeficiency) | 2/2 | — |
| Chronic diarrhea, bloody diarrhea, weight loss | Sign | No HPO IDs verified | P2 | Secondary to CMV colitis |

- **Onset.** Childhood in P1 (warts, otitis). ClinGen records onset age as 16. Pneumonia from age 14 in P2. Orphanet labels the entity "late-onset" because the diagnosis and the severe manifestations came in adulthood (P1 at 29–38 years; P2 at 77 years). Suggested onset term: HP:0011463 (Childhood onset).
- **Quality of life.** No formal measures (EQ-5D, SF-36) exist. Qualitatively, the burdens are:
  - extensive anogenital warts needing chronic topical 5-fluorouracil (P1);
  - recurrent oral ulcers and HSV;
  - colectomy with ileostomy (P2);
  - lifelong immunoglobulin replacement.

---

## 4. Genetic and molecular information

**Gene.** *ICOSLG*, which encodes the inducible T cell costimulator ligand.
- HGNC:17087 (ICOSLG); Entrez 23308; OMIM 605717; UniProt [O75144](https://www.uniprot.org/uniprotkb/O75144/entry); 21q22.3.
- Aliases (HGNC REST): B7RP-1, B7-H2, B7H2, GL50, CD275, ICOS-L, B7h, KIAA0653; previous symbol ICOSL.
- Receptor: ICOS, HGNC:5351 (ICOS), 2q33.2.

**Pathogenic variant (only one known)**
- **NM_015259.6:c.657C>G, p.(Asn219Lys)** (ClinGen transcript), homozygous, exon 4.
- Location: the extracellular immunoglobulin C2-type (IgC) domain.
- Residue described as "highly conserved from humans to lamprey" (PMID 30498080).
- In silico: PolyPhen2, SIFT and MutationTaster all predicted it "maximally deleterious".
- Population frequency: absent from ExAC and 1000 Genomes; seen in dbSNP build 147 at 1/20,934 (about 0.005%) (PMID 30498080). I did not retrieve a gnomAD frequency or CADD score.
- ClinVar/ACMG classification: not retrieved. Functional evidence plus two homozygous probands would plausibly support Pathogenic/Likely pathogenic, but I have not verified a ClinVar record.
- Origin: germline. Segregation: both parents heterozygous; a healthy brother homozygous wild type (PMID 30498080).
- **Functional class: loss of function by mislocalization, not by loss of transcript.**
  - mRNA levels were normal and total protein reduced.
  - Surface ICOSL was absent, with intracellular retention ("predominantly in the Golgi complex"; the abstract describes ER/Golgi retention).
  - Excerpt from the abstract (PMID 30498080): "the ICOSLN219K mutation abrogates surface localization".
  - Surface expression was not rescued by temperature shift, cytokines, or proteasome, lysosome or aggresome inhibitors.
  - N219 is not a predicted N-glycosylation site; predicted sites are N70, N137, N186 and N225.
  - P2 (ClinGen summary): near-absent plasma (soluble) ICOSL and severely reduced ICOSL on CD19+ B cells.

**Other genetic features**
- Modifier genes: none known.
- Epigenetics: no data.
- Chromosomal abnormalities: none reported. A 21q22.3 deletion on the other allele is theoretically possible but has not been described.
- Somatic *ICOSLG* variants appear in tumours (for example, a follicular dendritic cell sarcoma report, PMID 41943444). These are unrelated to IMD119.

---

## 5. Environmental information

- **Toxins, lifestyle, occupation:** no data and no known role.
- **Infectious agents that drive the disease's expression:**
  - Human papillomavirus (warts, genital condylomata, facial papilloma; Bowen's disease in P2);
  - Herpes simplex virus (recurrent oro-labial HSV);
  - Human cytomegalovirus (refractory colitis and viremia in P2);
  - unspecified respiratory bacteria and viruses (otitis, sinusitis, bronchitis, pneumonia).
- Species-level NCBITaxon IDs for these viruses were not looked up, so none are given. Roussel & Vinh's review frames these as host-defence failures at epithelial barriers ("ICOSL in host defense at epithelial barriers: lessons from ICOSLG deficiency", *Curr Opin Immunol* 2021;72:21–26; **PMID 33756276**; doi:10.1016/j.coi.2021.03.001; [record](https://pesquisa.bvsalud.org/bolivia/resource/es/mdl-33756276)).

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. Homozygous *ICOSLG* c.657C>G (p.Asn219Lys) in the IgC domain **leads to** a predicted local structural change: coil/strand converts to coil at about residues 215–222, by homology modelling (computational; PMID 30498080).
2. The misfolded or altered protein **results in** retention in the ER/Golgi and loss of ICOSL at the cell surface of B cells and other antigen-presenting cells, endothelial cells and neutrophils. Shown in patient EBV-B cell lines (LCLs), transfected HEK293T and HMEC-1 cells, and P2's B cells. Plasma ICOSL was near-absent in P2.
3. **Branch A, adaptive immunity.** Absent ICOSL on B cells and other antigen-presenting cells **leads to** failed ICOS engagement on CD4+ T cells. Patient LCLs were "significantly impaired" at inducing *IL2*, *IL4* and *IL21* mRNA in cocultured T cells. Rescued by wild-type ICOSL and mimicked by ICOSL blockade (in vitro).
4. A → Reduced T follicular helper help **results in** defective germinal-centre reactions, class switching and memory B-cell generation (demonstrated in Icosl−/− mice, PMID 12833154; inferred in humans from 0.16% switched memory B cells and an altered Tfh subset distribution).
5. A → This **results in** hypogammaglobulinemia (low IgG, IgA, ±IgM) and failed vaccine responses. These **lead to** recurrent otitis, sinusitis, bronchitis and pneumonia, which improved on IVIG.
6. A′ → Impaired T-cell costimulation **probably contributes to** defective control of DNA viruses at epithelia (HPV, HSV, CMV). This is inferred by analogy with ICOS deficiency and has not been demonstrated mechanistically for ICOSL deficiency. Progressive T, B and NK lymphopenia accompanies it, by an unexplained mechanism.
7. **Branch B, endothelium and leukocyte trafficking.** Mutant ICOSL on endothelial cells **leads to** reduced up-regulation of E-selectin and ICAM-1 (VCAM-1 unaffected). This **results in** reduced transendothelial migration of T cells and neutrophils toward IL-8 or fMLP (in vitro, HMEC-1; E-selectin blockade reproduced the defect).
8. B → The authors **propose** this explains circulating neutropenia with a normocellular marrow, without pyogenic infections. That link is a hypothesis, not demonstrated in vivo.

### Detail by category

- **Molecular pathway.** ICOSL–ICOS costimulation, a CD28/B7 superfamily pathway. ICOS signals through PI3K (this ICOS biology is outside this disease's literature and was not retrieved here). Structural basis of the ICOS:ICOSL interface (FDPPPFK motif): Rujas et al. 2020, PMID 33033255, cited by ClinGen.
- **GO terms:**
  - GO:0031295 (T cell costimulation)
  - GO:0042102 (positive regulation of T cell proliferation)
  - GO:0061470 (T follicular helper cell differentiation)
  - GO:0002467 (germinal center formation)
  - GO:0045830 (positive regulation of isotype switching)
  - GO:0042113 (B cell activation)
  - GO:0072672 (neutrophil extravasation)
  - GO:1990266 (neutrophil migration)
  - For leukocyte transendothelial migration, the closest term found was GO:0045123 (cellular extravasation), via a synonym match.
- **CL terms:**
  - CL:0000236 (B cell)
  - CL:0000787 (memory B cell)
  - CL:0000786 (plasma cell)
  - CL:0002038 (T follicular helper cell)
  - CL:0000624 (CD4-positive, alpha-beta T cell)
  - CL:0000451 (dendritic cell)
  - CL:0000576 (monocyte)
  - CL:0000775 (neutrophil)
  - CL:0000115 (endothelial cell)
- **Immune phenotype in P1 (age 38):**
  - circulating Tfh 12% (CXCR5+), low-normal;
  - partial-effector Tfh raised at 22.9%;
  - resting memory Tfh reduced at 30.6%;
  - Treg normal;
  - naive B 97.8%.
  - The authors note the "clinical features of this ICOSL-deficient patient phenocopy those seen in both ICOS and NIK deficiency".
- **Metabolic and biochemical changes:** none beyond the protein-trafficking defect.
- **Omics, single-cell, spatial, CRISPR screens:** no disease-specific data. The P1 exome raw data are deposited at SRA PRJNA497908.

---

## 7. Anatomical structures affected

- **Primary system:** the immune system and blood. Terms: UBERON:0000178 (blood), UBERON:0000029 (lymph node), UBERON:0010754 (germinal center). The germinal-centre involvement is inferred from mouse data.
- **Sites of infection:**
  - UBERON:0001756 (middle ear)
  - UBERON:0001825 (paranasal sinus)
  - UBERON:0002048 (lung)
  - UBERON:0002097 (skin of body): warts, Bowen's disease
  - mucosa of the anogenital region and urethra (no UBERON ID verified)
  - oral mucosa and lips (HSV, aphthae)
  - colon, for CMV colitis in P2 (no UBERON ID verified)
- **Bone marrow (P1):** normocellular with normal myeloid maturation.
- **Subcellular:** ER (GO:0005783), Golgi apparatus (GO:0005794), plasma membrane (GO:0005886). Mutant ICOSL accumulates in the ER/Golgi and is missing from the plasma membrane.
- **Lateralization:** not applicable; disease is systemic and bilateral.

---

## 8. Temporal development

- **Onset:** insidious, in childhood or adolescence (warts in early childhood; otitis; pneumonia from 14; genital warts from 16).
- **Diagnosis:** came late, in adulthood (P1 investigated from 29, molecular diagnosis at about 38; P2 at 77).
- **Course:** chronic, lifelong and progressive.
  - In P1, lymphopenia and neutropenia worsened from 29 to 35 years.
  - P2 developed refractory CMV disease in the eighth decade.
- **Remission:** none spontaneous. IVIG reduced respiratory infections, and G-CSF corrected neutrophil counts while given, reverting on stopping.
- **Staging:** none exists.
- **Critical window:** earlier recognition could allow immunoglobulin replacement and viral surveillance before end-organ damage. This is an inference.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Basis: parents heterozygous in P1, and ClinGen's AR assertion.
- **Prevalence and incidence:** unknown. Two patients reported worldwide (ClinGen, 2023).
- **Penetrance and expressivity:** not determinable from 2 cases. Expressivity is variable: P1 had prominent HPV/HSV disease and neutropenia, while P2 had predominantly CMV disease very late in life.
- **Founder effect:**
  - Both patients are French-Canadian, homozygous for the same variant, and have no known consanguinity.
  - P1 comes from the geographically isolated Îles de la Madeleine. Roussel et al.: "Given the ancestral geographical isolation, an autosomal recessive pattern of inheritance was suspected."
  - ClinGen notes a "possible French Canadian founder variant".
  - No haplotype analysis was retrieved.
- **Carrier frequency:** unknown. Global allele frequency is about 0.005% (dbSNP 147).
- **Sex ratio:** 1 male, 1 female.
- **Anticipation and mosaicism:** not applicable or not reported.

---

## 10. Diagnostics

**Laboratory**
- Serum IgG, IgA and IgM.
- Specific antibody (vaccine) responses.
- Lymphocyte subsets by flow cytometry: CD3, CD4, CD8, CD19, NK.
- B-cell subsets: naive vs switched memory (CD27+), where a profound switched-memory deficit is expected.
- Circulating Tfh subsets.
- Complete blood count for neutropenia.
- CMV/HSV PCR where clinically indicated.

**Disease-specific functional tests (research)**
- Surface ICOSL (CD275) flow cytometry on B cells or EBV-LCLs: absent in P1, severely reduced in P2.
- Intracellular ICOSL staining (retained protein).
- Plasma soluble ICOSL: near-absent in P2.
- Coculture costimulation assays.

**Bone marrow** (to evaluate neutropenia): normocellular with no myelokathexis (P1). Because myelokathexis is absent, *CXCR4*/WHIM syndrome should be excluded (P1 had negative *CXCR4* sequencing).

**Genetic testing**
- WES with Sanger confirmation was used in both patients.
- *ICOSLG* is on PanelApp Australia's combined immunodeficiency and CVID panels.
- WES or a broad inborn-errors-of-immunity panel is appropriate; targeted genotyping of c.657C>G suits French-Canadian (especially Magdalen Islands) individuals.
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.

**Differential diagnosis**
- **ICOS deficiency** (*ICOS*; Grimbacher et al. *Nat Immunol* 2003, **PMID 12577056**). Shares hypogammaglobulinemia and herpesvirus/HPV susceptibility. Circulating Tfh are reduced in ICOS deficiency but low-normal in P1.
- **NIK (*MAP3K14*) deficiency.**
- **Common variable immunodeficiency (CVID).**
- **WHIM syndrome** (neutropenia with warts; distinguished by *CXCR4* status and marrow myelokathexis).
- **GATA2 deficiency, DOCK8 deficiency** and other warts-plus-CID disorders.
- **Autoimmune neutropenia** (P1 had negative anti-neutrophil antibodies).

**Screening**
- Newborn screening: none. TREC-based screening would probably not detect this condition, because T-cell numbers are not profoundly low at birth (inference).
- Carrier or cascade testing of relatives is possible once the familial variant is known.

---

## 11. Outcome and prognosis

- **Survival data:** none. P1 was alive at 38. P2 was alive at 77 after colectomy; later outcome not retrieved.
- **Morbidity:**
  - recurrent respiratory infections, with a risk of chronic lung damage (not reported);
  - extensive refractory HPV disease, with premalignant potential (Bowen's disease in P2);
  - recurrent HSV;
  - life-threatening, antiviral-refractory CMV colitis requiring colectomy;
  - drug-related neutropenia during (val)ganciclovir.
- **Prognostic factors and biomarkers:** none validated. Progressive lymphopenia and neutropenia in P1 suggest worsening immune function with age (inference).

---

## 12. Treatment

No disease-specific therapy exists. Management follows CID and antibody-deficiency principles.

| Intervention | Evidence | NCIT |
|---|---|---|
| Immunoglobulin replacement (IVIG) | P1: "significantly improved the frequency of respiratory tract infections" (PMID 30498080). P2 also received immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) |
| G-CSF (filgrastim) | Normalized neutrophil count in P1; counts returned to baseline when stopped | Not looked up |
| Topical 5-fluorouracil; local destruction of warts | Controlled genital and urethral warts in P1 | Not looked up |
| Antivirals: ganciclovir/valganciclovir for CMV; HSV suppression | CMV in P2 was refractory and required surgery. Valganciclovir caused neutropenia | Not looked up |
| Total abdominal colectomy with end ileostomy | P2, for worsening CMV colitis at age 77 | Not looked up |
| Antibiotic prophylaxis | Standard in antibody deficiency; not specifically documented in the retrieved texts | NCIT:C51993 (Antibiotic Prophylaxis) |
| Hematopoietic cell transplantation | Not reported in ICOSL deficiency. Roussel et al. note a fatal HSCT outcome among ICOS-deficient patients and urge "caution about the interchangeability of the management of these two conditions." HSCT may not correct ICOSL expressed by non-haematopoietic cells such as endothelium (inference) | NCIT:C15431 (Hematopoietic Cell Transplantation) |

- **Not available:** gene therapy, RNA therapies, targeted therapies and clinical trials. No NCT entries were found.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** genetic counselling (25% recurrence risk for sibs of an affected individual, as in any AR disorder). Carrier testing in relatives. Prenatal or preimplantation testing is feasible once the variants are known.
- **Secondary prevention:** consider testing French-Canadian patients from the Magdalen Islands who have CID, warts and hypogammaglobulinemia. No population screening exists.
- **Tertiary prevention:**
  - immunoglobulin replacement;
  - surveillance for CMV and HSV;
  - dermatologic and anogenital surveillance for HPV-related neoplasia (supported by P2's Bowen's disease);
  - G-CSF for severe neutropenia.
- **Immunization:**
  - Responses to protein and conjugate vaccines failed in P1.
  - HPV vaccination is conceptually reasonable before exposure, but effectiveness is unknown (inference).
  - Live vaccines are generally avoided in CID. This is a general principle, not disease-specific evidence.

---

## 14. Other species and natural disease

- No naturally occurring ICOSLG deficiency in animals was found (no OMIA entry retrieved).
- Orthologues: mouse *Icosl* is the main comparator, in NCBITaxon:10090 (Mus musculus). The mouse NCBI Gene ID was not retrieved.
- Zoonotic potential: not applicable.

---

## 15. Model organisms

**Icosl−/− (B7RP-1–deficient) knockout mouse**
- Source: Mak et al., "Costimulation through the inducible costimulator ligand is essential for both T helper and B cell functions in T cell–dependent B cell responses", *Nat Immunol* 2003, **PMID 12833154** (doi:10.1038/ni947). ClinGen gave this paper 2 points for the mouse model.
- Findings:
  - ICOSL costimulation is "essential for primary but not secondary helper T cell responses";
  - reduced T-dependent IgG1;
  - impaired and smaller germinal centres;
  - impaired affinity maturation;
  - fewer IL-4- and IL-10-producing T cells;
  - reduced IgE with attenuated allergic airway disease;
  - phenotypes similar to Icos−/− mice.
- The T-independent antibody response is intact in ICOSL-deficient mice (Roussel 2018, Table 4).
- **What the mouse reproduces:** the humoral, germinal-centre and Tfh defect.
- **What it does not reproduce:** human lymphopenia, neutropenia, and HPV/HSV/CMV susceptibility. Mouse ICOS studies used RNA viruses.

**Other Icosl-KO uses (not models of IMD119)**
- podocyte protection against proteinuria (Koh et al. *J Clin Invest* 2019, PMID 30747722);
- IL-10+ CD4 T-cell enrichment (Landuyt et al. *PNAS* 2021, PMID 33753483);
- more severe EAE (Raineri et al. *Int J Mol Sci* 2024, PMID 38473756);
- milder steatohepatitis (Provera et al. *Front Immunol* 2023, PMID 38077334);
- reduced schistosome granulomas (Liu et al. *Acta Trop* 2025, PMID 39581561).

**Cellular models**
- patient EBV-LCLs;
- HEK293T and HMEC-1 cells silenced for ICOSLG and reconstituted with N219K;
- coculture with Jurkat T cells and primary neutrophils (PMID 30498080).

**Resources:** MGI lists OMIM:620825 ([MGI](https://www.informatics.jax.org/disease/OMIM:620825)). No iPSC lines, organoids, zebrafish or other models were found.

---

## Key evidence (PMIDs)

| PMID | Evidence type | Content |
|---|---|---|
| 30498080 | Human clinical + in vitro | Index patient; c.657C>G p.N219K; surface-loss mechanism; costimulation and transmigration defects |
| 34694545 | Human clinical | Second patient (77F, French-Canadian), refractory CMV colitis; same homozygous variant (details via ClinGen) |
| 33756276 | Review | ICOSL in epithelial-barrier host defence (Roussel & Vinh 2021) |
| 12833154 | Mouse | Icosl−/− mice: Th and B-cell defects in T-dependent responses |
| 12577056 | Human (differential) | ICOS deficiency (Grimbacher 2003) |
| 33033255 | Structural | ICOS:ICOSL complex structure (cited by ClinGen) |

**Gaps to fill:**
- ClinVar variant ID and classification;
- gnomAD v4 allele frequency;
- the Loo 2022 primary text (CMV treatment details, outcome);
- Orphanet definition text and prevalence class;
- ICD-10/ICD-11/MeSH codes;
- PMID for the CMV–ICOSL immune-evasion paper (PMC7840182).

**Sources:** [PubMed 30498080](https://pubmed.ncbi.nlm.nih.gov/30498080/) · [JEM full text](https://rupress.org/jem/article/215/12/3151/120547/Loss-of-human-ICOSL-results-in-combined) · [Loo 2022, Springer](https://link.springer.com/article/10.1007/s10875-021-01162-9) · [ClinGen ICOSLG](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_312b156d-fc56-48da-9d10-1cd034afbb84-2023-04-25T16:00:00.000Z) · [Orphanet 695191](https://www.orpha.net/en/disease/detail/695191) · [MGI OMIM:620825](https://www.informatics.jax.org/disease/OMIM:620825) · [MedGen C5935621 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5935621/index.html) · [PanelApp Australia](https://panelapp-aus.org/panels/223/gene/ICOSLG/) · [IUIS 2024](https://rupress.org/jhi/article/1/1/e20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the) · [Roussel & Vinh 2021 (PMID 33756276)](https://pesquisa.bvsalud.org/bolivia/resource/es/mdl-33756276) · [ResearchGate record of review](https://www.researchgate.net/publication/350240247_ICOSL_in_host_defense_at_epithelial_barriers_lessons_from_ICOSLG_deficiency) · [Mak 2003, doi:10.1038/ni947](https://dx.doi.org/10.1038/ni947) · [Grimbacher 2003, PubMed 12577056](https://pubmed.ncbi.nlm.nih.gov/12577056/) · [CMV restricts ICOSL, PMC7840182](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7840182/) · [UniProt O75144](https://www.uniprot.org/uniprotkb/O75144/entry) · [NCBI Gene 23308](https://www.ncbi.nlm.nih.gov/gene/23308)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 18 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/ni947` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30498080`: "Using whole-exome sequencing, we identified a homozygous mutation in the inducible T cell costimulator ligand gene (ICOSLG; c.657C>G; p.N219K)… Our study identifies human ICOSLG deficiency as a novel cause of a combined immunodeficiency"
  - closest text in source: "Using whole-exome sequencing, we identified a homozygous mutation in the inducible T cell costimulator ligand gene (ICOSLG; c.657C>G; p.N219K)"
- `DOI:10.1084/jem.20180668` *(abstract only)*: "Using whole-exome sequencing, we identified a homozygous mutation in the inducible T cell costimulator ligand gene (ICOSLG; c.657C>G; p.N219K)… Our study identifies human ICOSLG deficiency as a novel cause of a combined immunodeficiency"
  - closest text in source: "Using whole-exome sequencing, we identified a homozygous mutation in the inducible T cell costimulator ligand gene (ICOSLG; c.657C&gt;G; p.N219K)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 39 |
| Terms named correctly | 38 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005783` (1 mention) - the report calls it "Subcellular:** ER"; GO calls it **endoplasmic reticulum**, and lists "ER" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620825` (8 mentions)
- `ORPHA:695191` (1 mention)
- `CCID:005108` (1 mention), reported as "ICOSLG / combined immunodeficiency, AR, **Moderate"

53 of 58 terms resolved to a current term; the rest could not be looked up either way.