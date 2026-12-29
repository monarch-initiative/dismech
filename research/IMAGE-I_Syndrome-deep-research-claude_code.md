---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-29T02:56:19.323917'
end_time: '2026-12-29T03:08:01.267832'
duration_seconds: 701.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: IMAGE-I Syndrome
  mondo_id: MONDO:0032684
  category: Mendelian
  causal_genes: POLE
  omim_id: OMIM:618336
  synonyms: POLE-related IMAGe syndrome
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
  web_search_requests: 9
  num_turns: 36
  total_cost_usd: 2.0116568299999997
  session_id: d29f5000-819d-46d7-9cb2-98a5c7c0cfa5
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 212
  retrieval_calls: 207
  assistant_text_blocks: 6
citation_count: 36
reference_validation:
  total_references: 40
  verified: 35
  not_found: 5
  unverifiable: 0
  confabulation_rate: 0.125
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:35649380
  quotes_not_checkable: 1
  relevance_assessed: 35
  on_topic: 21
  off_topic: 2
  off_topic_references:
  - PMID:35649380
  - GEO:GSE200475
  unresolved_references:
  - PMID:32553171
  - DOI:10.1186/s12881-015-0177-y
  - DOI:10.1093/ibd/izaf224
  - DOI:10.1111/pai.70469
  - DOI:10.1016/j.molcel.2018.04.008
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 15
  not_found: 0
  obsolete: 0
  unverifiable: 74
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 12
  not_configured: 4
  not_configured_terms:
  - EXT_ID:32553171
  - EXT_ID:29754823
  - OMIM:618336
  - MGI:5085645
  service_unreachable: 67
  obsolescence_unchecked: 8
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** IMAGE-I Syndrome
- **MONDO ID:** MONDO:0032684 (if available)
- **Causal gene(s):** POLE
- **OMIM:** OMIM:618336
- **Synonyms:** POLE-related IMAGe syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **IMAGE-I Syndrome** covering all of the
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

## Source access

- `https://pmc.ncbi.nlm.nih.gov/articles/PMC6288413` returned HTTP 200 with a reCAPTCHA browser-check page, not the article.
- `https://europepmc.org/article/PMC/PMC6288413` returned HTTP 403.
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6288413/fullTextXML` returned the full article body as XML. I read it in two passes (offset 0 and offset 39914). The body text is verbatim through the Discussion. Only the reference tail (refs 14–28) and the supplement list were summarized, and I did not need them.
- Not in the XML: Methods, Tables S1–S5, and Figures S1–S7 (all in supplementary PDFs I did not open). Treatments with steroids, GH, or IVIG are not in the main text.

Quotes below are kept to 125 characters or fewer, since this is a non-preapproved source. Everything else is paraphrased.

## Citation

- **Title:** "DNA Polymerase Epsilon Deficiency Causes IMAGe Syndrome with Variable Immunodeficiency" (your title omitted "with Variable Immunodeficiency")
- **PMID:** 30503519
- **DOI:** 10.1016/j.ajhg.2018.10.024
- **Journal:** Am J Hum Genet 2018;103(6):1038–1044 (brief report, open access, CC BY-NC-ND). Received 6 Aug 2018, accepted 26 Oct 2018, published 29 Nov 2018.
- **Authors:** Clare V. Logan and Jennie E. Murray (equal contribution), David A. Parry, Andrea Robertson, Roberto Bellelli, and others; last author Andrew P. Jackson. Corresponding authors are Murray and Jackson. Includes the Scottish Genome Partnership consortium.

## Abstract (verbatim fragments)

- "identification of biallelic mutations in POLE" (the paper reports 15 individuals from 12 families)
- "Phenotypically, these individuals had clinical features closely resembling IMAGe syndrome"
- Features: intrauterine growth restriction, metaphyseal dysplasia, "adrenal hypoplasia congenita, and genitourinary anomalies in males"
- "a disorder previously associated with gain-of-function mutations in CDKN1C"
- "POLE1-deficient individuals also exhibited distinctive facial features and variable immune dysfunction"
- "All subjects shared the same intronic variant (c.1686+32C>G) as part of a common haplotype"
- "in combination with different loss-of-function variants in trans"
- "The intronic variant alters splicing"
- "cellular deficiency of Pol ε and delayed S-phase progression"
- "we establish POLE as a second gene in which mutations cause IMAGe syndrome"
- Closing sentence: the findings add to disorders of DNA replication genes that cause growth restriction with adrenal dysfunction and/or immunodeficiency, "consolidating these as replisome phenotypes".

## Discovery and cohort

- Whole-genome sequencing of 48 people with microcephalic primordial dwarfism found heterozygous LoF POLE variants in P1, P3, and P4. These were enriched versus gnomAD (p = 5.1 × 10^−5, Fisher's exact test). They were present in unaffected parents, so the team looked for a second variant.
- The second variant was c.1686+32C>G, in trans with the LoF allele in all three probands.
- P5–P9 came from targeted sequencing or existing WES data. P11–P15 came from IMAGe cases without a CDKN1C mutation, including three previously published cases, via WGS.
- Countries from Table 1: UK (Fam 1), Ireland (Fam 2, 7, 8), Australia (Fam 3, 9, 10), USA (Fam 4, 6, 11, 12), Canada (Fam 5).
- Consanguinity: not mentioned in the main text.
- P1 and P2 are siblings. P8 and P9 are in Fam 7. P11 and P12 are in Fam 9.

## Variants (NM_006231.3, Table 1)

| ID | Fam | Sex (T1) | Allele 1 (nucleotide / protein / MAF) | Allele 2 (nucleotide / protein / MAF) |
|---|---|---|---|---|
| P1 | 1 | M | c.2091dupC / p.Phe699Valfs*11 / 0 | c.1686+32C>G / p.Asn563Valfs*16 / 0.000071 |
| P2 | 1 | F | c.2091dupC / p.Phe699Valfs*11 / 0 | c.1686+32C>G / p.Asn563Valfs*16 / 0.000071 |
| P3 | 2 | M | c.62+1G>A / essential splice site intron 1 / 0 | c.1686+32C>G (as above) |
| P4 | 3 | F | c.5940G>A / p.Trp1980* / 0.000016 | c.1686+32C>G (as above) |
| P5 | 4 | M | c.4728+1G>T / essential splice site intron 36 / 0 | c.1686+32C>G (as above) |
| P6 | 5 | F | c.3264_3275+13del / essential splice site intron 26 / 0.000016 | c.1686+32C>G (as above) |
| P7 | 6 | M | c.1A>T / p.? / 0.000081 | c.1686+32C>G (as above) |
| P8 | 7 | M | c.1A>T / p.? / 0.000081 | c.1686+32C>G (as above) |
| P9 | 7 | F | c.1A>T / p.? / 0.000081 | c.1686+32C>G (as above) |
| P10 | 8 | F | c.3019G>C / p.Ala1007Pro / 0.000009 | c.1686+32C>G (as above) |
| P11 | 9 | F | c.5265delG / p.Ile1756Serfs*5 / 0 | c.1686+32C>G (as above) |
| P12 | 9 | M | c.5265delG / p.Ile1756Serfs*5 / 0 | c.1686+32C>G (as above) |
| P13 | 10 | F | c.2049C>G / p.Tyr683* / 0.000028 | c.1686+32C>G (as above) |
| P14 | 11 | M | c.6518_6519delCT / p.Ser2173Phefs*130 / 0.000089 | c.1686+32C>G (as above) |
| P15 | 12 | M | c.801+2T>C / essential splice site intron 8 / not given | c.1686+32C>G (as above) |

- P10's missense variant, p.Ala1007Pro, is in the polymerase domain and conserved to yeast.
- The text says all variants were "sufficiently rare (MAF < 0.0001)." The Table 1 footnote says the MAF is from gnomAD European non-Finnish, and none were present in non-European gnomAD populations.
- Table 1 maternal/paternal allele columns show each variant inherited from one parent, consistent with autosomal recessive inheritance.
- **c.1686+32C>G:** MAF 0.000071 in gnomAD (European non-Finnish). The text says it "was part of a common haplotype in all individuals where WES/WGS performed, extending over 921 kbp (chr12:132341818–133263107, GRCh38)." No founder analysis beyond that is reported.
- The text is inconsistent on the notation: the RNA section says "c.1686+32C>T" once. Everywhere else it says "c.1686+32C>G."
- Sex discrepancies: Table 1 and Table 2 disagree on P12 (M vs F), P13 (F vs M), and P14 (M vs F).

## Clinical features (Table 2, all 15 rows)

Column definitions (Table 2 footnote): I = IUGR; M+SI = skeletal involvement (metaphyseal dysplasia or other skeletal abnormality, NA = not assessed); A = adrenal insufficiency; Ge = genitourinary abnormality in males; −I = immunodeficiency (increased infection susceptibility, or documented lymphopenia or hypogammaglobulinemia).

| ID | Sex | Age | I | M+SI | A | Ge | −I | Other features listed |
|---|---|---|---|---|---|---|---|---|
| P1 | M | 18 | Y | Y | Y | Y | Y | scoliosis, osteopenia, small patella, seizures, gastrostomy, eczema |
| P2 | F | 1 | Y | Y | Y | – | Y | none |
| P3 | M | 7 | Y | Y | Y | Y | Y | midline accessory incisor, osteopenia, infant eczema |
| P4 | F | 50 | Y | Y | N | – | Y | IgM paraproteinaemia |
| P5 | M | 12 | Y | NA | Y | Y | Y | hypopituitarism, T cell lymphoma, gastrostomy, absent patella |
| P6 | F | 10 | Y | Y | Y | – | Y | bilat coxa valga, 11 ribs, 6 lumbar vertebrae, scoliosis, gastrostomy, infant eczema |
| P7 | M | 13 | Y | Y | Y | Y | N | hypopituitarism, ASD, brachydactyly, gastrostomy |
| P8 | M | 3 | Y | Y | N | Y | Y | DDH, gastrostomy |
| P9 | F | 2 | Y | Y | N | – | Y | DDH, gastrostomy |
| P10 | F | 39 | Y | Y | Y | – | N | DDH, 11 ribs, clinodactyly, osteopenia, café au lait |
| P11 | F | 0.2 | Y | NA | Y | – | Y | café au lait |
| P12 | F | 12 | Y | Y | Y | – | N | none |
| P13 | M | 22 | Y | Y | Y | Y | N | DDH, café au lait |
| P14 | F | 18 | Y | Y | Y | – | Y | gastrostomy, hypercalaemia in infancy, café au lait, DDH, kyphoscoliosis |
| P15 | M | 31 | Y | NA | Y | Y | Y | café au lait, seizures, osteopenia, osteoporosis, nodular sclerosis, Hodgkin's lymphoma |

Counts from the table (my tally):
- IUGR: 15/15. The text says IUGR was present in all case subjects.
- Adrenal insufficiency: 12/15 (N in P4, P8, P9). The text says 12 individuals had it.
- Skeletal involvement: 12/12 assessed (3 NA).
- Male genitourinary abnormality: 7/7 males. The text says "bilateral cryptorchidism and/or hypospadias" in affected males.
- Immunodeficiency column: 11/15 Y.
- DDH listed: 5/15 (P8, P9, P10, P13, P14).
- Café au lait listed: 5/15 (P10, P11, P13, P14, P15). The text says "a third."
- Gastrostomy: 7/15 (P1, P5, P6, P7, P8, P9, P14).
- Hypopituitarism: 2/15 (P5, P7).
- Lymphoma: 2/15 (P5 T-cell lymphoma; P15 Hodgkin lymphoma).

Other text-reported clinical data:
- Birth weight −3.0 ± 0.8 SD; postnatal height −8.1 ± 2.4 SD; OFC −5.4 ± 1.5 SD, described as "relative macrocephaly."
- Facial features: "micrognathia, crowded dentition, long thin nose, short wide neck, and small, low-set, posteriorly rotated ears."
- Osteopenia and DDH "frequently observed."
- Hypercalciuria: not reported. P14 had "hypercalaemia in infancy" (serum, not urine).
- Hearing: not reported.
- Feeding: gastrostomy as above.

## Immunology and infections (main text)

- Increased susceptibility to respiratory infections in "five affected individuals." Lymphocyte subset deficiency and/or IgM hypogammaglobulinemia in P1, P3, P4, P8, P9, P14, P15. The text does not map these lists cleanly onto the −I column.
- NK cell deficiency in P1, P3, P8.
- P1: CMV pneumonitis, then EBV haemophagocytic lymphohistiocytosis, treated with allogeneic bone marrow transplant.
- P2 (sister of P1, same genotype): died at 22 months of HSV infection. The table age of "1" is consistent with that if ages are completed years (my inference).
- Quantitative B, T, NK, and IgM values: in Table S4 (supplement), not in the main text.
- The paper cites homozygous c.4444+3A>G as the previously reported FILS syndrome variant (MIM 615139).

## Malignancy

- P5: T-cell lymphoma at age 11. P15: Hodgkin lymphoma at age 28 (table age 31 is the current age).
- The authors say cancer risk "cannot be assumed" from the exonuclease-domain germline mutations. They write that "POLE1 deficiency may therefore confer an increased risk of lymphoma."

## Splicing

- RT-PCR on fibroblasts from P1 and P3 (controls C1, C2), primers spanning intron 15: a larger product from retention of part of intron 15 (sequencing in Figure S3).
- Minigene assay: c.1686+32C>G "markedly impaired splicing of the usual exon 15 splice donor site," favoring a downstream alternate donor, with "some canonical splicing also occurred." Positive control was c.1686+1G>A.
- Retained 47 bp of intronic DNA gives a frameshift, p.Asn563Valfs*16. Authors say the transcript may be targeted for NMD, and any translated protein "would also be non-functional" because the frameshift is at the start of the polymerase catalytic domain.

## POLE1 protein and cell cycle

- Immunoblot of total fibroblast extracts: POLE1 at "5% ± 3% for P1 and 11% ± 4% P3," relative to the mean of both controls, normalized to vinculin, mean ± SD for n = 2 independent experiments.
- Chromatin fractionation: reduced POLE1 in both soluble and chromatin-bound fractions (Figure S4).
- Antibody raised against AA1-176 (Figure 3 legend).
- Cell cycle (Figure 3D–E): BrdU time-course FACS showed "delayed cell-cycle progression" in P1 and P3 fibroblasts. Figure 3E: n = 3 affected and n = 3 control lines; mid-S-phase mean ± SEM normalized to t = 0; two-way ANOVA. The p value is in the figure, not the text.
- Origin licensing: the paper does not present a dedicated licensing assay. Its claim is that Pol ε deficiency reduces chromatin-loaded Pol ε complexes, "resulting in replication stress arising from reduced numbers of active replication origins," shown in Pole4−/− MEFs and in P1/P3 fibroblasts.

## Animal model

- "no viable model of POLE1 deficiency exists." A Pole4−/− mouse is "similarly deficient for the Pol ε holoenzyme."
- The mouse has prenatal-onset growth failure, reduced brain size, and "markedly reduced lymphocyte levels." The discussion also notes increased lymphoma rates in these mice.

## Treatment

- The only treatment mentioned is P1's allogeneic bone marrow transplant.
- Steroids, growth hormone, IVIG, and general outcomes are not in the main text.

## Authors' discussion

- **Genotype-phenotype:** the "leaky" splice variant allows residual POLE1 in all cases. In trans with truncating alleles, this is expected to cause "marked but partial loss of function."
- **IMAGe vs FILS:** the authors say the phenotype spectrum "extends from IMAGe syndrome to include immunodeficiency," in line with the FILS-associated c.4444+3A>G.
- **Mechanism:** replication stress and p53-mediated cell death "likely explain the immunodeficiency as well as global growth failure."
- **Adrenal:** why replisome impairment hits specific lymphoid lineages or adrenal cortical cells "is unclear." The paper gives no adrenal mechanism beyond this.
- **CDKN1C link:** IMAGe-causing CDKN1C mutations cluster in the PCNA-binding domain (PIP-box), and PCNA loads with Pol ε at replication initiation. The authors call this a possible "mechanistic link," not a demonstrated one.
- **Related disorders:** MCM4 and POLE2 (growth restriction with immune or adrenal features), GINS1, and Meier–Gorlin syndrome, all grouped as replisome-associated disorders (Figure 4).

## Correction to my first pass

My first extraction had summary-derived errors that the verbatim text does not support. These include: P8 was marked immunodeficiency-negative (verbatim: Y); a 22-month death was listed under P2 with a mismatched age (the table age is consistent with it); and P13 and P14 sex values were not cross-checked. This report uses the verbatim Table 2 and Table 1 values.

# POLE and IMAGEI syndrome: three Chinese patients (BMC Pediatrics 2026)

I read the full article text (verbatim, two pages of the same URL; the first pass was truncated at about 40k of 75k characters, and the remainder was read with an offset). The variant list has no ACMG classifications, and no GH treatment data are reported.

**Final URL read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12977648/fullTextXML (the first fetch timed out once and succeeded on retry).

## Bibliographic

- **Title:** Clinical characterization and analysis of the POLE gene in three Chinese patients with IMAGEI syndrome
- **Authors:** Di Mao, Jiajia Chen, Yongxing Chen, Haiyan Wei, Linghua Shen, Guojun Zhang, Chunxiu Gong (corresponding)
- **Journal:** BMC Pediatrics, vol. 26, article 207 (article type: case report)
- **Dates:** received 2024 Nov 7; accepted 2025 Aug 14; published 30 Jan 2026; PMC release 12 Mar 2026
- **DOI:** 10.1186/s12887-025-06067-9
- **PMID:** 41618189 (PMCID PMC12977648)

## Abstract claims (verbatim, each under 125 characters)

- "We described three patients from three different families, case 1 and 2 are male and case 3 is female."
- "Three patients presented with intrauterine growth restriction (IUGR), short stature, adrenal insufficiency" (the abstract continues with epilepsy and anemia)
- "The unique deep intronic mutation produced aberrantly spliced mRNAs."
- "the most prominent phenotypes of IMAGEI syndrome include distinctive facial features" (the abstract continues with IUGR or short stature, male genitourinary abnormalities, and adrenal insufficiency)
- Conclusions: "A follow-up of the patient over 18 years indicates that IUGR and adrenal insufficiency are the first noticeable symptoms" (the sentence continues: no life-threatening symptoms occurred even without regular medication)

## Per-patient details

**Patient 1 (male, last seen at 19 y)**
- **Birth:** full term, mother G4P3. Weight 2.5 kg (<3rd centile), length 46 cm (<3rd). Grade III meconium-stained liquor. Jaundice at 19 h.
- **Neonatal findings:** hyperpigmentation of fingertips, scrotum, and nipples; hypotonia. External genitalia normal for a male.
- **Neonatal labs:** 17-OHP 4.0 ng/mL; testosterone 218.6 ng/dL; ACTH 998 pg/mL; total bilirubin 261.5 µmol/L. Cranial CT showed bilateral frontal and parietal hypodense lesions. Echo showed PFO or ASD. No adrenal ultrasound.
- **Neonatal diagnoses:** neonatal jaundice, "mini-puberty", congenital adrenal insufficiency, moderate hypoxic-ischemic encephalopathy. Treated with phototherapy, hydrocortisone, and nutritional support. He then missed follow-up and stopped medication without consultation.
- **Epilepsy:** from 9 months of age. Sodium valproate and topiramate, then levetiracetam. Seizures settled to about one per year.
- **At 1 y 7 m:** respiratory infection and diarrhea; growth retardation; reticulate hyperpigmentation with needle-like hypopigmented macules; café-au-lait macules on trunk; enamel hypoplasia; 46,XY.
- **Labs at 1 y 7 m:** ACTH raised, cortisol decreased; testosterone and 17-OHP normal. Macrocytic anemia: RBC 2.73 × 10¹²/L, Hb 96 g/L, Hct 28.5%, MCV 109.7 fL, MCH 35.3 pg. Candida albicans in stool and throat swab. AIRE gene testing negative; APS-1 suspected but not confirmed. Treated with hydrocortisone and fluconazole.
- **At 2 y 6 m:** oral hydrocortisone acetate. ACTH 8.0–124.0 pg/mL; cortisol <1 to 26.1 µg/dL. Diarrhea persisted with poor control.
- **At 3 y:** diarrhea improved; frequent URTIs; language delay. ACTH and cortisol normal. IgG 3.15 g/L (reference 4.82–12); IgA and IgM normal. CD4/CD8 0.76 (reference 1.10–2.00). NK cells 1.8% (reference 7–40%).
- **At 16 y 9 m:** height 142 cm and weight 37 kg (both <3rd). Tanner III pubic hair; testicular volume 8 mL; penis 6.8 × 2.2 cm. Dental crowding. Poor academic performance.
- **At 19 y:** unable to read; independent in dressing and eating. Height 149.3 cm, weight 38.3 kg. Penis 6.8 × 2.2 cm; testes 15 mL bilaterally; Tanner V. Immunoglobulins and lymphocyte subsets normal. Spine X-ray: scoliosis attributed to posture; no mineralization abnormality. Repeat exome did not find pathogenic variants.
- **Milestones:** sat unsupported at 6 months, stood at 12 months, walked at 2.5 years, first words at 3 years.
- **Outcome:** poor adherence to hydrocortisone, but no adrenal crisis to date.

**Patient 2 (male)**
- **Birth:** 39 weeks by cesarean section to non-consanguineous parents. IUGR detected at 28 weeks. Weight 2.6 kg (<3rd), length 51 cm (10th), head circumference 32 cm. Testes palpable in scrotum, about 1 mL each. External genitalia normal.
- **Neonatal:** jaundice (bilirubin 150.3 µmol/L), neonatal anemia (Hb 120 g/L), platelets 427 × 10⁹/L; PFO on cardiac ultrasound. Antibiotics and phototherapy.
- **Infancy:** severe eczema from 3 months; recurrent respiratory infections and enteritis.
- **Epilepsy:** at 2 y 3 m; levetiracetam and oxcarbazepine; seizure control suboptimal.
- **At 2 y 5 m:** height 81 cm and weight 10.4 kg (both <3rd). Mild prognathism. Sesame-sized hyperpigmented macules on face, trunk, and limbs. External genitalia normal.
- **Labs:** ACTH 156.02 pg/mL; cortisol 2.41 µg/dL. Macrocytic anemia: RBC 2.37 × 10¹²/L, Hb 98 g/L, MCV 121 fL, MCH 41.4 pg, MCHC 342 g/L, RDW 15.4%. Bone marrow showed dyserythropoiesis. GH, IGF-1, 25-OH vitamin D, HbA1c, sex hormones, renin, angiotensin, aldosterone, and thyroid function all normal. 46,XY.
- **Imaging:** adrenal ultrasound, abdominal CT and MRI, and pituitary MRI normal. Chest, lumbar spine (AP), and hip radiographs normal.
- **Treatment:** glucocorticoid replacement started (no dose or agent given in the text). After one year, ACTH and cortisol normalized; skin hyperpigmentation improved minimally.
- **Milestones:** head control 4–5 months; sat 7–8 months; crawled 11 months; stood with support at 1 year; walked at 1 y 6 m.

**Patient 3 (female, 12 months at presentation)**
- **Birth:** 39 weeks, spontaneous vaginal delivery, non-consanguineous parents. Length 47 cm (3rd–10th), weight 2.65 kg (3rd). Neonatal jaundice.
- **At 12 months:** seizures; reticulate hyperpigmentation; increased tone in all four limbs. Calcium 2.61 mmol/L; ALT 40.5 U/L; AST 45.2 U/L; CK-MB 37.3 U/L. Ceruloplasmin, homocysteine, ammonia, and blood gas normal. EEG, cranial MRI, cardiac ultrasound, and abdominal ultrasound unremarkable.
- **Immune labs (repeat):** IgM 0.1 g/L (decreased); CD8 T cells 10%; NK cells 2%. The authors call the transient immunoglobulin drop inconclusive for immunodeficiency.
- **Epilepsy:** oxcarbazepine started. Family declined ACTH, 17-OHP, testosterone, progesterone, and cortisol testing at that point.
- **At 1 y 10 m:** height 79 cm and weight 9 kg (both <3rd); head circumference 47 cm. Pigmentation of lips, gums, and areolae; mild mandibular prognathism. External genitalia normal for a female.
- **Labs:** macrocytic anemia: RBC 2.33 × 10¹²/L, Hb 103 g/L, MCV 119.7 fL, MCH 44.2 pg, MCHC 369 g/L. ACTH 163.1 pg/mL. DHEA-S 4.460 µg/dL, cortisol 10.27 µg/dL, 17-OHP 1.026 ng/mL, sex hormones all within normal ranges.
- **Treatment:** prednisone 2.5 mg morning, 1.25 mg noon, 1.25 mg evening, described as "total 10 mg/m²/day".
- **At 2 y 10 m:** admitted with seizures and URTI. Height 87 cm, weight 12.5 kg. ACTH 371.4 pg/mL and 535.2 pg/mL at 1 and 3 months after discharge, with prednisone unchanged. The local hospital added hydrocortisone "at 0.025 mg" (unit not stated). The family reported no frequent infections.

**Growth hormone:** no GH treatment and no GH response data are reported for any patient. Patient 2's GH and IGF-1 were normal at evaluation.

## POLE variants and ACMG class

The article gives no ACMG classifications.

| Variant (as written) | Protein | Patient(s) | Parental origin | Notes |
|---|---|---|---|---|
| c.6747 + 39_6748-47delinsG (NM_006231.4) | p.Val2220_Gln2249del | 1, 2, 3 | P1 mother; P2 mother; P3 father | Shared by all three; causes exon 48 skipping in minigene (90-bp deletion) |
| c.2319 + 65G > A | p.? | 1 | P1 father | Minigene showed wild-type splicing only |
| c.1351 C > T | p.Gln451 | 2 | P2 father | The authors state this is the only previously known variant in the paper |
| c.847dup | p.Leu283Profs*5 | 3 | P3 mother | Frameshift |

The article also reports a synonymous CDKN1C variant, c.114 C > T (p.Asp38=), in Patient 3, inherited from her mother. This is not a POLE variant, and no classification is given.

**Placement note:** the paragraph naming c.6747 + 39_6748-47delinsG and c.2319 + 65G > A as "this patient" sits in the Patient 1 section, after the ES-initiation sentence, which refers to the third patient. Read the variant assignment as stated, but it may be a layout issue.

## Functional results

- Minigene constructs (exons 19–21 for c.2319; exon 48 region for c.6747) were transfected into 293T cells.
- **c.6747 + 39_6748-47delinsG:** a 90-bp deletion in the transcript caused skipping of exon 48, producing p.Val2220_Gln2249del. Two transcripts were seen (wild-type and exon-48-deleted).
- **c.2319 + 65G > A:** RT-PCR and Sanger sequencing matched wild-type. The paper does not show an aberrant splicing effect for this variant, although the Results and Discussion call the variants "functionally validated as pathogenic" (paragraph 42).
- The authors predict that the new variants reduce POLE protein levels and cause cell-cycle arrest, as in the 2018 IMAGEI cohort. They did not test this directly.
- Limitation: no MLPA or other copy-number analysis was done (Conclusions).

## Literature review

- **Method:** PubMed search for "POLE", "DNA polymerase epsilon", "IMAGe syndrome", and "FILS syndrome", English or Chinese only; last updated December 2023; references of selected papers also reviewed. The article does not give a per-paper table or a pooling method.
- **Papers cited for IMAGEI (19 cases "in the past decade"):** refs 7 (Logan 2018), 9 (Roberts 2022), 10 (Nakano 2022).
- **Papers cited for FILS (17 cases):** refs 8 (Pachlopnik Schmid 2012), 11 (Eason 2020), 12 (Jiang 2022), 13 (Thiffault 2015).
- **Logan 2018 (ref 7):** 15 patients with microcephalic primordial dwarfism; 6 IMAGe-like without CDKN1C variants; 9 with overlapping features; immunodeficiency in 11 of 15.

Table 1 (n/N; the table footnote says "% (symptomatic patients/all reported patients)"). Results are reported as given; the table is internally inconsistent (see Discrepancies):

| Phenotype | IMAGEI (n/N) | FILS (n/N) | This study (n/3) |
|---|---|---|---|
| Neonatal jaundice | 0 | 0 | 3/3 |
| Reticular pigmentation | 0 | 0 | 3/3 |
| Seizures | 11% (2/19) | 0 | 3/3 |
| Learning disability | 5% (1/19) | 0 | 1/3 |
| Adrenal insufficiency | 79% (15/19) | 0 | 3/3 |
| Anemia | 5% (1/19) | 0 | 3/3 |
| Facial features | "5% (19/19)" [sic] | 94% (16/17) | 3/3 |
| IUGR/short stature | 100% (19/19) | 88% (15/17) | 3/3 |
| Skin abnormalities | 68% (13/19) | 100% (17/17) | 3/3 |
| Motor delay | 5% (1/19) | 18% (3/17) | 1/3 (33%) |
| Livedo | 5% (1/19) | 100% (17/17) | 0 |
| Skeletal involvement | 63% (12/19) | 35% (6/17) | 0 |
| Immunodeficiency | 68% (13/19) | 94% (16/17) | 0 |
| Male genitourinary abnormality | 89% (8/9) | 20% (2/10) | 0 |

Other pooled statements in the text: 2 IMAGEI and 1 FILS patient died from severe infection with immunodeficiency (paragraph 39); "three patients with IMAGEI and FILS syndromes reported to date have died" (paragraph 46). Immunodeficiency is quoted as about 70% (IMAGEI) and 90% (FILS) in previous reports (paragraph 46).

## Who carries c.4444 + 3A > G

Only the FILS family in the Introduction (ref 8, Pachlopnik Schmid 2012). In that consanguineous family, 14 affected individuals were all homozygous for c.4444 + 3A > G. It is not carried by any patient in this paper.

## Discussion highlights

- **IMAGEI key features (paragraph 41):** IUGR/short stature, facial features, male genitourinary abnormalities, adrenal insufficiency, immunodeficiency, skin abnormalities, epilepsy, and delayed motor milestones. The authors list seizures, anemia, and skin abnormalities as previously unreported phenotypes.
- **Genotype–phenotype (paragraph 50):** no clear relationship. The authors note the lack of hotspot mutations and attempted an analysis based on protein stability and truncation location, but say the case numbers are too small. The 2018 IMAGEI cohort all carried c.1686 + 32C > G plus a loss-of-function variant. Paragraph 42 says all variants other than c.1351C > T are novel.
- **Adrenal:** "usually detected in the neonatal period and may be accompanied by adrenal crises" (paragraph 45). Not reported in FILS. Reasons for the difference are unclear.
- **Immunodeficiency (paragraph 46):** the authors propose a replication-stress/p53 mechanism, citing Pole4-/- mice with reduced lymphocytes that is rescued by p53 deletion. Immune evidence was insufficient in this cohort, which they attribute to possible compensation. They also argue that exon 48 is terminal, so the aberrant transcripts escape NMD and may retain function.
- **Epilepsy (paragraph 47):** proposed as a candidate for POLE-related epilepsy; EEG showed occipital epileptiform activity.
- **Lymphoma and malignancy (paragraph 48):** "malignancies, primarily lymphomas, have been described in four previous cases of IMAGEI syndrome." None occurred in this series. The authors cite increased lymphoma incidence in Pole4-/- mice (Bellelli 2018). No malignancies in FILS; they speculate livedo could raise skin-cancer risk. They conclude more data are needed.
- **Skeletal (paragraph 49):** no epiphyseal dysplasia or skeletal hypoplasia found in the three patients; the authors suggest mild cases can be missed on imaging.
- **Treatment:** the discussion mentions treatment only in summary; the Results give glucocorticoid details above. No GH safety discussion.
- **Mortality:** see the literature section.

## Discrepancies and gaps in the source

- Paragraph 44 says "four new POLE variants", but the text names only three new variants plus the known c.1351C > T.
- Paragraph 46 says "the intronic variants present in all three patients", but only c.6747 + 39_6748-47delinsG is shared by all three; c.2319 + 65G > A is in Patient 1 only.
- Table 1 lists IMAGEI facial features as "5% (19/19)", while the text gives 100%.
- Paragraph 46 gives immunodeficiency as 70% (IMAGEI) and 90% (FILS); Table 1 gives 68% and 94%.
- Patient 3's calcium is described as "persistently elevated serum calcium (1.28 mmol/L)", which conflicts with the normal-range reading; the figure may be a typo.
- Patient 3's treatment dose is given as "total 10 mg/m²/day" with no body surface area; the hydrocortisone "0.025 mg" has no unit.
- The article gives no glucocorticoid dose for Patient 2, and no ACMG classes anywhere.

I'm still gathering sources. The two key full texts that timed out need a retry, and I'm adding the 2025–2026 POLE treatment papers before I write the report.

## 1) Horvit 2025, T2DM in IMAGe syndrome due to POLE

Read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12150395/fullTextXML (full text)

- **Citation:** "Type 2 Diabetes in a Patient With IMAGe Syndrome Secondary to Polymerase Epsilon Pathogenic Variants." JCEM Case Reports 2025, vol 3, issue 7, luaf132. PMID 40496473, PMCID PMC12150395, DOI 10.1210/jcemcr/luaf132. First author Andrew Horvit.
- **History:** 22-year-old woman with IMAGe syndrome from POLE variants, transferred to adult endocrinology. Her IMAGe features were primary adrenal insufficiency, immune deficiency, delayed puberty, primary amenorrhea and severe skeletal dysplasia. She had an adrenal crisis at age 4 and was started on hydrocortisone and fludrocortisone. At transfer she took hydrocortisone 2.5 mg three times daily and fludrocortisone 0.05 mg daily. She denied family history of diabetes and polyuria, polydipsia or weight loss.
- **Exam:** Height 1.19 m, weight 24.9 kg, short stature, narrow face, small jaw and nose. No acanthosis nigricans or other signs of insulin resistance.
- **Variants:** Paternal c.6518_6519delCT and maternal c.1686 + 32C > G. The text does not state zygosity; each parent contributed one variant.
- **Glycemic and other labs:**
  - Random glucose 339 mg/dL (18.82 mmol/L). About 3 years earlier it was 116 mg/dL.
  - HbA1c 8.9% (ref <5.7%). Fructosamine 417 µmol/L (ref 200-285).
  - Serum insulin 18.4 µIU/mL (ref 2.6-24.9). C-peptide 3.9 ng/dL (ref 1.1-4.4).
  - Islet cell, insulin and GAD-65 antibodies all negative.
  - TSH 1.25 mIU/dL. Free T4 0.7 ng/dL (ref 0.8-1.8). LH 2.0 and FSH 6.8 mIU/mL. Estradiol undetectable.
  - CT abdomen and pelvis showed no pancreatic mass. Pituitary MRI showed a "slightly small-appearing pituitary gland" with no mass.
  - Lipids and urinary studies are not reported.
- **Treatment:** Insulin lispro 2 units before meals, which still left "significant postprandial hyperglycemia" on a high-carbohydrate diet. Dosing was then adjusted by 1-2 units by meal size. Levothyroxine 25 mcg daily was started for secondary hypothyroidism, and an estradiol 0.025 mg weekly transdermal patch for secondary hypogonadism.
- **Response:** HbA1c fell to 6.2% at 10 months. Free T4 and estradiol normalized after starting therapy. Because of adherence problems, she was switched to sitagliptin 25 mg daily. At 3 years HbA1c was 7.2%, and she was on sitagliptin 25 mg daily plus metformin 250 mg daily, with plans to titrate metformin and consider a GLP-1 agonist.
- **Adrenal status:** Chronic hydrocortisone at a dose the authors describe as 8.4 mg/m2/day. Stress dosing is not described.
- **Immune status:** Immune deficiency is listed as an IMAGe feature, but the report gives no immunoglobulin, lymphocyte or infection data for this patient.
- **Authors' mechanism proposals:**
  - They raise a CDKN1C link to beta-cell function, where gain-of-function CDKN1C would reduce insulin production. They say her intact insulin and C-peptide "contrasts with the proposed hyperglycemia mechanism," which suggests "a different link" between POLE and insulin insufficiency.
  - They judge glucocorticoids an unlikely cause, since glucose was normal for years on physiologic doses.
  - Dysmorphic facies may matter. Craniofacial features are linked to sleep apnea, and they suggest "possible undiagnosed obstructive sleep apnea" may have contributed to insulin resistance.
  - They say hypopituitarism "may be a cardinal feature of IMAGe syndrome."

## 2) Thiffault 2015, POLE1 deficiency

Read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4630961/fullTextXML. The page was truncated at about 40,000 of 90,754 characters. The rest was a model-extracted summary, which I could not verify. Points below from that summary are marked as such.

- **Citation:** "A patient with polymerase E1 deficiency (POLE1): clinical features and overlap with DNA breakage/instability syndromes." BMC Medical Genetics 2015, vol 16, p 31. PMID 25948378, PMCID PMC4630961, DOI 10.1186/s12881-015-0177-y. Corresponding author Isabelle Thiffault. The summary's claim that the title and PMID were absent is wrong; they are in the verbatim text.
- **Clinical features (patient CMH812):**
  - Female, born to non-consanguineous Palestinian parents. Birth weight 1745 g, length 38.1 cm, IUGR, delivered at 37 weeks.
  - Microcephaly, malar and mandibular hypoplasia, and short long bones. Imaging showed no major anomalies.
  - Lacy reticular pigmentation progressing to poikiloderma. Small dysplastic teeth. Feeding aversion requiring a gastrostomy tube.
  - Chronic rhinosinusitis, pulmonary infections and purulent otitis media.
  - Figure 2 caption: growth hormone was started briefly and stopped because of suspicion for a DNA repair/instability disorder. At 15 months she was about 5 SD below the mean for weight and length.
  - Figure 1 caption: "No malabsorption or pituitary or thyroid insufficiency was found."
- **Bone marrow and immune findings:**
  - At 20 months she was admitted with pancytopenia, splenomegaly, hepatitis and acute CMV infection. Marrow showed "mild bone marrow myelodysplasia."
  - Total B, T and NK cells were normal. Memory B cells were low and memory T cells high. IgA was high, IgG normal, and IgM, IgG2 and IgG4 low. No response to pneumococcal vaccine.
  - Pancytopenia and hepatitis resolved after the CMV infection.
  - Testing was negative for array-CGH, telomere length, chromosome breakage and a gene panel including ATM, BLM, LIG4 and NBN.
- **Variant:** Homozygous c.4444 + 3A > G in POLE1 (verbatim). From the summary, which I could not verify: intron 34, exon 34 skipping, autosomal recessive inheritance, trio exome sequencing, and a 1.1 Mb region of homozygosity on chromosome 12.
- **Authors' conclusions:**
  - This is the second family with POLE1 deficiency, and the affected individual shows "a more severe phenotype than previously described."
  - Per the summary, the authors call the phenotype "reminiscent of LIG4 syndrome" and suggest "POLE1 deficiency may be a more apt description" than the FILS label. They also propose a malignancy risk for carriers, framed as a hypothesis.

## 3) Buonocore 2020, Clin Endocrinol review

Not read. Both WebFetch attempts failed: the first returned a timeout, then the retry returned a 502 from the site. The second attempt also timed out after 30 seconds, and the retry allowed by the policy timed out too. Sending the same URL again would likely fail the same way, though a later attempt may succeed. The review's statements on POLE/IMAGe-I, CDKN1C, MCM4, the MIRAGE differential and management are therefore unknown to me. I could not obtain its PMID from the source, and I have not filled it in from memory.

## Pole4 / POLE1 paper (PMC5972231, Bellelli et al., Mol Cell 2018;70:707-721.e7)

Sources: full text at `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5972231/fullTextXML`, read at offsets 0 and 139914, plus the abstract search. The first full-text attempt timed out and the retry worked. Only about 40,000 characters of the body are verbatim. The rest of the body is a model-extracted summary (characters 39,914 to 139,914), so figures marked "(summary)" are unverified against the text. The last part of the body (after 179,828) was reference list only.

**Mouse phenotype (verbatim, Fig 1 and text)**
- **Embryonic lethality, C57BL/6:** "only 1 viable animal out of 63 expected." Most embryos die at 11.5–13.5 dpc.
- **Viability, FVB/sv129:** 9.3% versus 25% expected. Lethality falls between 13.5 dpc and birth.
- **Body weight:** 13.5 dpc, 0.16 ± 0.022 g (WT) versus 0.12 ± 0.027 g (KO). 15.5 dpc, 0.42 ± 0.011 g versus 0.30 ± 0.0094 g. Mutants stay lighter and shorter to 34 weeks.
- **Skeletal:** mandible, tibia and pelvis are shorter relative to femur. Skull, humerus and radius are similar to WT.
- **Craniofacial:** "craniofacial abnormalities, belly white patches, and kinks in the tail" (Fig 1F). Tail kinks come from vertebral fusions on micro-CT.
- **Brain and motor:** brain weight 0.48 ± 0.056 g versus 0.35 ± 0.086 g (p < 0.0001). Rotarod: mutants fall about 3 s earlier (p = 0.0002). Cerebellar lobules are 3–6 in KO versus 7–10 in WT.
- **Fertility:** litters per 21-day interval are significantly lower (p = 0.0004). Neonatal spermatogonia are reduced (6.8 ± 2.2 versus 4.1 ± 1.9 per tubule).
- **Haematology:** "2.3-fold decrease in the number of white blood cells," moderate anaemia, thrombocytosis. Leukopenia is due to lymphopenia with relative granulocyte and monocyte increase.
- **Lymphocytes:** splenic CD4+ and CD8+ T cells down 5-fold. CD4−CD8− double-negative cells up 20-fold. B cells down 8-fold, stalled at an IgD-negative stage.
- **Thymus:** around 80% have an absent or disorganised thymus (Fig 2D). Thymus is medulla-only.
- **Spleen and nodes:** more than 30% of spleens have underdeveloped follicles (p = 0.001 for the Fig 2F frequency). Mesenteric nodes are disorganised.
- **HSC:** LSK cells up 3.5-fold. LT-HSC and ST-HSC reduced. MPP up about 2-fold. The authors suggest long-term HSCs fail to self-renew or die by apoptosis.
- **Adrenal:** not examined in the text I read. Not mentioned.
- **Tumours and survival:** lifespan not reduced ("Pole4 deficiency did not lead to a reduction in lifespan," Mantel-Cox p = 0.5, n = 36 per group). Thymic lymphoma about 12% versus 4% WT (p = 0.0652). Mesenteric node lymphoma 23.5% versus 7.7% (p = 0.0033). Spleen p = 0.86. No epithelial tumour data in what I read.

**Complex destabilisation, origin activation, replication stress (summary for most items)**
- Verbatim: the abstract says "POLE4 deficiency in mice destabilizes the entire Polε complex."
- Summary: POLE1 is "strongly decreased" in MEFs, at under 5–10% of WT. POLE2 is reduced less. POLD1, POLD2, POLA1, MCM2 and CDC45 are largely unchanged.
- Verbatim: MEFs show more G2 cells, and 53BP1 and γH2AX are increased. Chk1 and H2AX phosphorylation after HU or UV were not defective.
- Summary: inter-origin distance is higher in KO and POLE1 patient cells, meaning fewer initiation events. Low-dose aphidicolin causes a "dramatic increase" in chromosome breaks.
- Verbatim (p53): "p53 inactivation rescues all major developmental defects in Pole4-deficient mice" (highlights).

**p53 rescue (summary)**
- Double mutants (Pole4−/− p53−/−) are born at 3.7% versus 6.25% expected and are close to WT size.
- Rotarod is only partly rescued, and only with both p53 alleles removed.
- Pole4−/− p53+/− mice have lymphoma-free survival of 226 days versus 480 days for Pole4+/+ p53+/−. About 90% develop lymphomas.

**Strain dependence (summary)**
- Lethality is on the inbred C57BL/6 background. The outbred FVB/sv129 background gives viable mice.
- C57BL/6 KO MEFs have higher fork speed than WT. The authors speculate this relates to lethality.

**FILS patient cell data**
- The page has no FILS data. The human data are POLE1 patient cells (P1 and P2), per the summary. P1 is compound heterozygous, and P2 carries c.62+1G>A. The summary says POLE1 is strongly decreased and POLE2 reduced in both.

**Limitations (verbatim and summary)**
- Verbatim: "Mice culled due to nonspecific phenotypes (e.g., dermatitis, overgrown teeth, and fits) were excluded from this study."
- Summary: only two patients, and some patient data are unpublished. Some data are "not shown." Fork-stress interpretation and strain-dependence explanations are speculative. The authors "cannot exclude" defective stable CMG formation.

## Pole3 alleles (PMID 32553171, Siamishi et al., Cell Rep 2020;31(11):107756)

Source: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32553171&format=json&resultType=core`. This is the abstract only. The article is not open access in Europe PMC.
- Verbatim: "Mice lacking Pole3 survive up to late embryonic stages, indicating that this subunit is dispensable for DNA replication."
- Verbatim: "Gradual introduction of positively charged residues into the acidic C terminus leads to peripheral lymphopenia of increasing severity."
- The allele-by-allele data, such as exact hypomorph and neomorph phenotypes, are not in the abstract. The full text would need the Cell Reports PDF, which I did not fetch.

Final URLs read:
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5972231/fullTextXML` (offsets 0 and 139914)
- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29754823&format=json&resultType=core`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32553171&format=json&resultType=core`

# IMAGE-I Syndrome (MONDO:0032684, OMIM 618336): Disease Characteristics Report

**Scope.** IMAGE-I syndrome is the autosomal recessive disorder caused by biallelic partial loss-of-function variants in **POLE** (HGNC:9177). POLE encodes the catalytic subunit of DNA polymerase ε. It is a different disease from CDKN1C-related IMAGe syndrome, MONDO:0013873 (IMAGe syndrome). It is also different from the dominant cancer predisposition caused by POLE exonuclease-domain variants.

**Main points for curation**
- About 22 patients are described in the four IMAGE-I papers I retrieved, so every frequency below rests on very small numbers.
- Core features are prenatal-onset growth failure, primary adrenal insufficiency (about 80%), skeletal changes and male genital anomalies. Immunodeficiency is variable and includes low NK cells.
- Four lymphomas are reported. Two deaths from severe infection are attributed to IMAGE-I.
- The recurrent allele is the deep-intronic c.1686+32C>G, which coding-focused testing can miss.
- **Lump/split question for you:** IMAGE-I, FILS syndrome and a POLE congenital anaemia phenotype may be one continuum. MONDO separates IMAGE-I and FILS, and I kept them separate here.

**How sources were read**

| Access | Sources |
|---|---|
| Main text, supplements not opened | Logan 2018, Mao 2026, Horvit 2025 |
| Part verbatim, part machine-summarised | Nakano 2022, Bellelli 2018, Thiffault 2015, Borel 2022 |
| Abstract only | Pachlopnik Schmid 2012, Roberts 2022, Takeuchi 2024, Eason 2020, Siamishi 2020, Khdeda 2026, Arboleda 2012, GeneReviews |
| Search excerpt only | Curelaru 2026, Narumi 2025 |
| Blocked | OMIM, GeneReviews full text, ClinVar website |

ClinVar data came through an aggregator. Text was extracted by an automated page reader, so **check every quote against the source before using it as a `snippet`.** "My tally" and "inference" mark my own arithmetic or reasoning.

---

## 1. Disease Information

**Overview.** Logan et al. described biallelic POLE variants in 15 individuals from 12 families, who "had clinical features closely resembling IMAGe syndrome" with "distinctive facial features and variable immune dysfunction" (PMID 30503519, primary literature). The acronym covers **I**UGR, **M**etaphyseal dysplasia, **A**drenal hypoplasia congenita, **Ge**nital anomalies and **I**mmunodeficiency.

| Resource | Identifier | Note |
|---|---|---|
| MONDO | MONDO:0032684 (intrauterine growth retardation, metaphyseal dysplasia, adrenal hypoplasia congenita, genital anomalies, and immunodeficiency) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0032684) |
| OMIM | 618336 | Entry page blocked; number confirmed via Monarch |
| MedGen / UMLS / GARD | 1684464 / C5193036 / 0025721 | Monarch cross-references |
| Orphanet | 85173, "IMAGe syndrome" | Broader: covers both OMIM 618336 and 614732 ([Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/names/IMAGe%20syndrome?lang=en)) |
| ICD-10 / ICD-11 / MeSH | Q87.1 / 5A74.Y / C564543 | Mapped to ORPHA 85173, not specific to the POLE form |

- **Synonyms:** IMAGE-I syndrome, IMAGEI (Monarch); POLE-related IMAGe syndrome (from your request).
- **Information type:** case reports and one multi-family series. There is no population-level or EHR-derived dataset. The HPO annotations are disease-level and mostly use n/15 denominators, matching the size of the Logan cohort.

---

## 2. Etiology

- **Cause:** germline biallelic POLE variants (PMID 30503519).
- **Usual genotype:** one leaky splice allele plus one more severe allele in trans. All 15 original patients carried c.1686+32C>G "in combination with different loss-of-function variants in trans" (PMID 30503519).
- **Genetic risk factors:** having two carrier parents. No modifier gene or susceptibility locus was found in the sources read.
- **Environmental risk factors:** none reported. Infection and genotoxic exposure plausibly affect *outcome* (Sections 11 and 12) but do not cause the disease.
- **Protective factors:** none reported in humans. In mice, p53 loss rescues development but accelerates tumours (PMID 29754823), so it is not a therapeutic lead.
- **Gene–environment interaction:** no human study found. Fibroblasts from one compound-heterozygous POLE patient were hypersensitive to ionizing radiation and cisplatin (PMID 41891994, in vitro). The abstract does not say whether that donor had IMAGE-I.

---

## 3. Phenotypes

**Frequency sources**
- **Logan 2018:** Table 2, n=15 (PMID 30503519).
- **Pooled:** Mao 2026's literature review, n=19 (PMID 41618189). It cites Logan, Roberts and Nakano.
- **Mao new cases:** n=3 (PMID 41618189).

| Phenotype | HPO term | Logan | Pooled | New cases |
|---|---|---|---|---|
| IUGR / short stature | HP:0001511 (Fetal growth restriction); HP:0003510 (Severe short stature) | 15/15 | 19/19 | 3/3 |
| Adrenal insufficiency | HP:0008207 (Primary adrenal insufficiency); HP:0008244 (Congenital adrenal hypoplasia) | 12/15 | 15/19 (79%) | 3/3 |
| Skeletal involvement | HP:0100255 (Metaphyseal dysplasia) | 12/12 assessed | 12/19 | 0/3 |
| Male genitourinary anomaly | HP:0008689 (Bilateral cryptorchidism); HP:0000047 (Hypospadias) | 7/7 males | 8/9 | 0/2 males |
| Immunodeficiency | HP:0002721 (Immunodeficiency) | 11/15 (my tally) | 13/19 (68%) | 0/3 as scored |
| Distinctive face | see below | described | 19/19 | 3/3 |
| Seizures | HP:0001250 (Seizure) | 2/15 (my tally) | 2/19 | 3/3 |
| Gastrostomy | HP:0011471 (Gastrostomy tube feeding in infancy) | 7/15 (my tally) | – | – |
| Hip dysplasia | HP:0001385 (Hip dysplasia) | 5/15 (my tally) | – | – |
| Café-au-lait macules | HP:0000957 (Cafe-au-lait spot) | 5/15 | – | present in ≥1 |
| Osteopenia | HP:0000938 (Osteopenia) | 4/15 (my tally) | – | – |
| Hypopituitarism | HP:0040075 (Hypopituitarism) | 2/15 (my tally) | – | – |
| Anaemia | – | – | 1/19 | 3/3 |
| Neonatal jaundice | – | – | 0/19 | 3/3 |
| Reticular pigmentation | – | – | 0/19 | 3/3 |

**Denominator problems**
- The pooled skeletal figure (12/19) appears to count unassessed patients as unaffected. The Logan figure is 12/12 *assessed*.
- HPO lists seizures as 3/15, but I count 2/15 in Logan's Table 2.
- Mao's table shows zero pooled jaundice, yet Nakano patient 1 had severe neonatal jaundice (PMID 35534205).
- Mao scored immunodeficiency as 0/3. However, patient 1 had NK cells of 1.8% and low IgG at age 3, which later normalised. Patient 3 had IgM of 0.1 g/L and NK cells of 2%. "0/3" therefore understates the laboratory abnormalities.
- Logan's Tables 1 and 2 disagree on the sex of P12, P13 and P14, so the male-only denominators are uncertain.

**Details by feature**
- **Growth.** Birth weight −3.0 ± 0.8 SD, postnatal height −8.1 ± 2.4 SD, head circumference −5.4 ± 1.5 SD, with "relative macrocephaly" (PMID 30503519). Onset is prenatal and stature remains severely reduced. HPO also lists HP:0000252 (Microcephaly) at 10/10.
- **Face.** "micrognathia, crowded dentition, long thin nose, short wide neck, and small, low-set, posteriorly rotated ears" (PMID 30503519). Terms: HP:0000347 (Micrognathia), HP:0003189 (Long nose), HP:0000470 (Short neck), HP:0008551 (Microtia), HP:0000369 (Low-set ears), HP:0000358 (Posteriorly rotated ears).
- **Adrenal.** Usually detected in the neonatal period (PMID 41618189), but timing varies. One patient had an adrenal crisis at age 4 (PMID 40496473). Another started cortisol only at 22 years (PMID 35534205). Three of 15 in the original cohort had no insufficiency at ages 2, 3 and 50 (PMID 30503519). Laboratory terms: HP:0003154 (Increased circulating ACTH level), HP:0002902 (Hyponatremia); the hyponatraemia term comes from general IMAGe descriptions, not a POLE patient.
- **Immune.** Lymphocyte subset deficiency and/or low IgM in 7 patients, with NK deficiency in 3 (PMID 30503519). Both Japanese patients had NK cytopenia (73/µL and 89/µL) and NK cytotoxicity of 5–6% (PMID 35534205). Terms: HP:0040218 (Reduced total natural killer cell count), HP:0002850 (Decreased circulating IgM concentration), HP:0010976 (Decreased total B cell count), HP:0002719 (Recurrent infections), HP:0002205 (Recurrent respiratory infections).
- **Endocrine beyond the adrenal.** Growth hormone insufficiency with anterior pituitary atrophy in one patient (PMID 35534205). One 22-year-old had type 2 diabetes (HbA1c 8.9%, negative islet antibodies, preserved C-peptide), secondary hypothyroidism and secondary hypogonadism (PMID 40496473). Term: HP:0005978 (Type II diabetes mellitus).
- **Neurodevelopment.** IQ of 33 in one patient (PMID 35534205). Learning disability in 1/3 and epilepsy in 3/3 Chinese patients (PMID 41618189). One of these had neonatal hypoxic-ischaemic encephalopathy, which confounds attribution.
- **Haematological.** Macrocytic anaemia in all three Chinese patients, with dyserythropoiesis on marrow in one (PMID 41618189). One Japanese patient needed transfusion at 1 month (PMID 35534205).
- **Quality of life.** No EQ-5D, SF-36 or PROMIS data found. Likely burdens are tube feeding, lifelong steroid dependence, extreme short stature and infections (inference).

---

## 4. Genetic / Molecular Information

**Gene.** POLE, HGNC:9177, 12q24.33, OMIM gene 174762 ([HGNC](https://rest.genenames.org/fetch/symbol/POLE)).

### Reported variants

| Variant | Consequence | Patients | Source |
|---|---|---|---|
| **c.1686+32C>G** | Retains 47 bp of intron 15; p.Asn563Valfs*16; leaky | All 15 Logan patients; Roberts siblings; Horvit patient | PMIDs 30503519, 35860951, 40496473 |
| c.1226+234G>A | Deep intronic, aberrant splicing | Both Nakano patients | PMID 35534205 |
| c.6747+39_6748-47delinsG | Exon 48 skipping, p.Val2220_Gln2249del | All 3 Mao patients | PMID 41618189 |
| c.2091dupC, c.5265delG, c.6518_6519delCT | Frameshift | Logan | PMID 30503519 |
| c.5940G>A (p.Trp1980*), c.2049C>G (p.Tyr683*) | Nonsense | Logan | PMID 30503519 |
| c.62+1G>A, c.801+2T>C, c.4728+1G>T, c.3264_3275+13del | Essential splice site | Logan | PMID 30503519 |
| c.1A>T | Start loss | Logan, 2 families | PMID 30503519 |
| c.3019G>C (p.Ala1007Pro) | Missense, polymerase domain | Logan | PMID 30503519 |
| p.(Glu709*) | Nonsense | Roberts siblings | PMID 35860951 |
| c.711_713del | In-frame deletion | Nakano P1 | PMID 35534205 |
| c.2593T>G | Missense | Nakano P2 | PMID 35534205 |
| c.1351C>T (p.Gln451*), c.847dup (p.Leu283Profs*5) | Nonsense; frameshift | Mao P2; P3 | PMID 41618189 |
| c.2319+65G>A | **Wild-type splicing only in minigene** | Mao P1 | PMID 41618189 |

- **Curation caution.** The Mao paper calls its variants functionally validated, but c.2319+65G>A showed no splicing defect. That patient's second allele is unproven, and no copy-number analysis was done. The paper gives no ACMG classifications.
- **Possible duplicate patient (inference).** The Horvit patient has the same genotype as Logan P14 (c.6518_6519delCT with c.1686+32C>G). Both reports appear to be from the USA and the ages are compatible. I did not count the Horvit patient as new.

### Classification and frequency of c.1686+32C>G (rs762985435)

- **ClinVar** (VCV000619085, via [MyVariant.info](https://myvariant.info/v1/query?q=rs762985435)): **Pathogenic** for IMAGEI syndrome, last evaluated 2024-10-09, single submitter with criteria provided.
- **Dominant cancer conditions.** Other single submissions list this variant under POLE-related polyposis/colorectal cancer (likely pathogenic) and hereditary cancer predisposition (pathogenic). I found no evidence here that this loss-of-function allele causes the exonuclease-type cancer syndrome. Logan et al. say that risk "cannot be assumed."
- **gnomAD** (via [Ensembl](https://rest.ensembl.org/variation/human/rs762985435?content-type=application/json;pops=1)): exomes 8.63×10⁻⁵ (125/1,448,958); non-Finnish European exomes 1.07×10⁻⁴; genomes 3.94×10⁻⁵ (6/152,146).

### Other genetic points

- **Origin:** germline. Lymphomas are complications and should be curated separately from the syndrome.
- **Functional class:** partial loss of function. Residual POLE1 was 5% ± 3% and 11% ± 4% of control in two patients' fibroblasts (PMID 30503519).
- **Genotype–phenotype:** no clear relationship; case numbers are too small (PMID 41618189).
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** none found.

---

## 5. Environmental Information

- **Environmental and lifestyle causes:** none reported. This is a monogenic disorder.
- **Infectious agents:** not causal, but clinically important. Reported events include:
  - CMV pneumonitis followed by EBV-associated haemophagocytic lymphohistiocytosis in one patient (PMID 30503519)
  - fatal HSV infection at 22 months in that patient's sibling (PMID 30503519)
  - EBV-positive lymphoma in two patients (PMID 35534205)

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic POLE variants**, typically a leaky splice allele plus a null allele, **lead to** aberrant transcripts and unstable protein. *Demonstrated:* minigene and patient RT-PCR (PMID 30503519).
2. This **results in** marked but incomplete Pol ε deficiency. *Demonstrated:* 5–11% residual POLE1 (PMID 30503519).
   - *Branch 2a:* some mutant proteins mislocalise and are degraded by the proteasome in the nucleus. *Demonstrated:* proteasome inhibition rescued nuclear localisation (PMID 35534205).
3. Reduced chromatin-bound Pol ε **leads to** fewer active replication origins. *Demonstrated* in Pole4⁻/⁻ mouse cells and POLE1 patient fibroblasts (PMID 29754823).
4. Fewer origins **result in** replication stress, delayed S phase and increased γH2AX. *Demonstrated* in patient cells (PMIDs 30503519, 35534205).
5. Replication stress **leads to** p53 activation and apoptosis. *Demonstrated in mouse* (PMID 29754823); *inferred* for human tissues.
6. Loss of proliferating progenitors then **branches**:
   - **6a. Global growth failure →** IUGR, short stature, microcephaly. *Mouse-supported:* p53 loss rescues development.
   - **6b. Lymphoid failure →** low NK, B and T cells → severe herpesvirus infection. The cytopenia is *demonstrated*; the p53 link is *inferred* in humans.
   - **6c. Adrenal cortical failure →** cortisol deficiency with high ACTH. The clinical outcome is *demonstrated*; the cellular step is *unknown*. Logan et al. state that why specific lymphoid lineages or adrenal cortical cells are affected "is unclear."
   - **6d. Growth plate →** metaphyseal dysplasia. *Inferred:* POLE1 depletion impaired G1-to-S progression in chondrocytes and osteoblasts (PMID 23230001, FILS study).
   - **6e. Erythroid precursors →** macrocytic or dyserythropoietic anaemia. *Inferred* from the related POLE anaemia phenotype with strong TP53 staining in marrow (PMID 37833059).
7. Genome instability plus impaired immune surveillance of EBV **leads to** lymphoma. *Inferred* in humans; Pole4⁻/⁻ mice do show excess lymphoma (PMID 29754823).

### Supporting detail

- **Protein dysfunction.** The p.Asn563Valfs*16 frameshift falls at the start of the polymerase catalytic domain, so any product "would also be non-functional" (PMID 30503519). In the Japanese patients, "All mutants showed significantly reduced, but not null, protein levels" (PMID 35534205).
- **Complex stability.** Without POLE4, POLE1 and POLE2 half-life falls from 8 h or longer to under 4 h in mouse fibroblasts. "Loss of Trp53 rescues Polε levels in Pole4−/− cells due to increased Pole transcription" (PMID 35649380).
- **Link to CDKN1C.** CDKN1C variants causing classic IMAGe cluster in the PCNA-binding domain and abolish PCNA binding (PMID 22634751). Logan et al. propose a possible shared mechanism at replication initiation. This is a hypothesis, not a demonstrated link.
- **Lymphocyte-specific roles.** Pole3 alleles in mice can cause peripheral lymphopenia although "this subunit is dispensable for DNA replication" (PMID 32553171). Immune defects may therefore not be purely replicative.
- **Metabolic.** The mechanism of diabetes is unknown. The authors argued against steroid excess and against the insulin-deficiency model proposed for CDKN1C (PMID 40496473).
- **Omics.** No patient transcriptomic, proteomic, metabolomic, single-cell or spatial dataset was found. Mouse data are in GEO: GSE200331 and GSE200475 (PMID 35649380).

### Ontology suggestions

| Type | Terms |
|---|---|
| Biological process | GO:0006270 (DNA replication initiation); GO:0006272 (leading strand elongation); GO:0000084 (mitotic S phase); GO:0000077 (DNA damage checkpoint signaling); GO:0000398 (mRNA splicing, via spliceosome); GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process); GO:0001779 (natural killer cell differentiation); GO:0030325 (adrenal gland development) |
| Molecular function | GO:0003887 (DNA-directed DNA polymerase activity) |
| Cell types | CL:0000623 (natural killer cell); CL:0000236 (B cell); CL:0000084 (T cell); CL:0002097 (cortical cell of adrenal gland); CL:0000138 (chondrocyte); CL:0000057 (fibroblast), the assayed cell |

---

## 7. Anatomical Structures Affected

- **Adrenal:** UBERON:0002369 (adrenal gland), specifically UBERON:0001235 (adrenal cortex). Ultrasound, CT and MRI were **normal** in one affected child (PMID 41618189), so normal imaging does not exclude the diagnosis.
- **Skeleton:** UBERON:0001438 (metaphysis); also hips, patellae, ribs and spine (PMID 30503519).
- **Genitalia:** UBERON:0004053 (external male genitalia). Cryptorchidism is bilateral in the HPO annotation.
- **Immune and blood:** UBERON:0002371 (bone marrow). UBERON:0002370 (thymus) is affected in *mice*; I found no human thymic data.
- **Secondary:** pituitary (PMIDs 30503519, 35534205, 40496473) and brain (seizures, intellectual disability).
- **Subcellular:** GO:0005634 (nucleus); GO:0008622 (epsilon DNA polymerase complex); GO:0071162 (CMG complex), a functional partner.

---

## 8. Temporal Development

- **Onset:** congenital. IUGR was detected at 28 weeks' gestation in one patient (PMID 41618189).
- **HPO onset categories** (15 patients): neonatal 4, infantile 1, childhood 4, juvenile 2, adult 4. The adult category probably reflects age at ascertainment, because all 15 had IUGR (inference).
- **Course:** chronic and lifelong. Features appear in sequence:
  - prenatal: growth restriction
  - neonatal to adult: adrenal insufficiency
  - infancy: feeding difficulty, infections
  - 2–28 years: lymphoma
  - adolescence to adulthood: pituitary and metabolic disease
- **Fluctuation:** in one patient ACTH, cortisol and immune values later normalised, without adrenal crisis despite poor adherence (PMID 41618189). This should not be read as safe to stop treatment.
- **Critical periods:** the neonatal period for adrenal crisis, and early childhood for severe viral infection (inference from case timing).
- **Staging system:** none exists.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Logan's table shows each variant inherited from one parent. This contrasts with CDKN1C IMAGe, where "only maternal transmission of the pathogenic variant results in IMAGe syndrome" (GeneReviews, PMID 24624461).
- **Prevalence and incidence:** unknown. By my tally about 22 patients are reported: 15 Logan, 2 Roberts, 2 Nakano, 3 Mao.
- **Penetrance:** growth restriction is present in all reported patients. Ascertainment bias is likely, and no formal estimate exists.
- **Expressivity:** variable, especially for adrenal and immune features.
- **Anticipation:** not reported. **Germline mosaicism:** not reported.
- **Founder effect:** c.1686+32C>G lies on a shared haplotype of about 921 kb (PMID 30503519), consistent with a European founder allele (inference). c.1226+234G>A was shared by both Japanese patients, and c.6747+39_6748-47delinsG by all three Chinese patients. Regional founder alleles are possible but unproven.
- **Carrier frequency:** about 1 in 5,800 overall for c.1686+32C>G (my calculation from gnomAD exomes). Total carrier frequency across all alleles is unknown.
- **Consanguinity:** not a prominent feature. Two of the Chinese families were explicitly non-consanguineous (PMID 41618189).
- **Geography:** UK, Ireland, Australia, USA and Canada (PMID 30503519); Japan (PMID 35534205); China (PMID 41618189).
- **Sex ratio:** no evident bias, but not reliably calculable given the table discrepancies.

---

## 10. Diagnostics

**When to suspect it.** IUGR with severe short stature plus any of: adrenal insufficiency, metaphyseal dysplasia, cryptorchidism or hypospadias, NK or B lymphopenia, or early lymphoma. No formal diagnostic criteria exist. The approach below is my synthesis from the case literature, not a guideline.

**Clinical tests**
- **Adrenal:** morning cortisol, ACTH, electrolytes, renin/aldosterone and ACTH stimulation. Nakano patient 2 had no response to ACTH loading.
- **Immune:** immunoglobulins, lymphocyte subsets *including NK cells*, vaccine responses, and NK cytotoxicity where available. Add EBV and CMV PCR.
- **Blood:** full blood count with MCV. Consider marrow examination if cytopenia is present.
- **Imaging:** skeletal survey with hips and spine; pituitary MRI if growth hormone or other deficits are present.
- **Metabolic:** glucose or HbA1c, calcium.

**Genetic testing**
- **Genome sequencing is preferred, or a panel/exome that explicitly covers deep-intronic POLE sites.** The original discovery used genome sequencing, and the second allele was initially missed because it was intronic (PMID 30503519). c.1226+234G>A lies far outside usual exome capture (inference).
- A single heterozygous POLE loss-of-function variant in a matching patient should prompt a search for c.1686+32C>G and other intronic alleles.
- RNA analysis or minigene testing can resolve intronic variants.
- Copy-number analysis is worthwhile if the second allele is missing.
- Test CDKN1C in parallel.
- Karyotype and microarray help only with the differential. FISH, mitochondrial and repeat-expansion testing have no role here (inference).
- No validated protein, metabolomic, epigenomic or liquid-biopsy test was found.

**Differential diagnosis**

| Condition | Gene | Distinguishing features |
|---|---|---|
| MONDO:0013873 (IMAGe syndrome) | CDKN1C (HGNC:1786) | Maternally transmitted, imprinted; gain of function (PMID 22634751) |
| MONDO:0014058 (facial dysmorphism-immunodeficiency-livedo-short stature syndrome) | POLE | Livedo 17/17, adrenal insufficiency 0/17 (PMID 41618189) |
| MONDO:0012383 (primary immunodeficiency with natural-killer cell deficiency and adrenal insufficiency) | MCM4 (HGNC:6947) | Overlapping growth, NK and adrenal features; separated by genotype |
| MONDO:0800128 (combined immunodeficiency due to POLE2 deficiency) | POLE2 (HGNC:9178) | Same enzyme complex; growth restriction with immune features |
| GINS1 deficiency | GINS1 (HGNC:28980) | Replisome disorder grouped with POLE by Logan et al. |
| MONDO:0016817 (Meier-Gorlin syndrome) | – | Replisome-associated growth disorder (PMID 30503519) |
| MONDO:0014888 (MIRAGE syndrome) | SAMD9 (HGNC:1348) | A published infant was first suspected of IMAGe, then diagnosed with MIRAGE (PMID 29506479, title only) |

**The POLE lump/split question**
- **For lumping:** Roberts et al. conclude "These data suggest a phenotypic continuum between the previously reported POLE-related recessive disorders" (PMID 35860951).
- **For splitting:** FILS is linked to homozygous c.4444+3A>G, with universal livedo and no reported adrenal insufficiency (PMIDs 23230001, 41618189). A child with homozygous p.Arg34Cys was also reported as FILS (PMID 32705701).
- **Unassigned:** siblings with transfusion-dependent congenital anaemia and myelodysplasia (PMID 37833059).

**Screening:** no newborn screening target. Cascade testing of siblings is reasonable once both familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival rate and life expectancy:** no statistics exist. The oldest reported patient was 50 (PMID 30503519).
- **Deaths:** Mao et al. count 2 IMAGE-I deaths and 1 FILS death, all from severe infection with immunodeficiency (PMID 41618189). One was the HSV death at 22 months (PMID 30503519).
- **Lymphoma:** 4 of about 22 patients (my tally).

| Patient | Lymphoma | Age | Treatment and outcome |
|---|---|---|---|
| Logan P5 | T-cell | 11 y | Not stated |
| Logan P15 | Hodgkin | 28 y | Not stated |
| Nakano P1 | EBV-positive DLBCL | 2 y | Resistant to rituximab-containing chemotherapy; cord blood transplant; relapse-free >7 y |
| Nakano P2 | EBV-positive DLBCL | 17 y | Complete response to rituximab-containing chemotherapy; relapse-free >13 y |

  - Sources: PMIDs 30503519 and 35534205. Terms: HP:0012190 (T-cell lymphoma), HP:0012189 (Hodgkin lymphoma), HP:0012539 (Non-Hodgkin lymphoma), MONDO:0018905 (diffuse large B-cell lymphoma).
  - The 18% proportion is subject to strong ascertainment bias and is not a risk estimate. Logan et al. say only that deficiency "may therefore confer an increased risk of lymphoma."
- **Morbidity:** tube feeding, epilepsy, scoliosis, osteoporosis, extreme short stature, intellectual disability in some, and multiple endocrine deficits.
- **Prognostic factors:** none validated. Immunodeficiency severity, EBV status and untreated adrenal insufficiency are the likely drivers (inference).

---

## 12. Treatment

No disease-specific therapy or POLE-specific guideline was found. All evidence is case-level or extrapolated from CDKN1C IMAGe.

| Treatment | NCIT / CHEBI term | Evidence |
|---|---|---|
| Glucocorticoid replacement | NCIT:C15599 (Hormone Replacement Therapy); CHEBI:17650 (cortisol) | Used in most adrenal-insufficient case reports. One adult took hydrocortisone 2.5 mg three times daily, about 8.4 mg/m²/day (PMID 40496473) |
| Mineralocorticoid replacement | NCIT:C71629 (Fludrocortisone); CHEBI:50885 (fludrocortisone) | 0.05 mg daily in the same adult (PMID 40496473) |
| Allogeneic transplant | NCIT:C15431 (Hematopoietic Cell Transplantation) | Performed for EBV-HLH in Logan P1 and refractory DLBCL in Nakano P1 |
| Lymphoma therapy | NCIT:C1702 (Rituximab); NCIT:C15632 (Chemotherapy) | One complete response, one refractory (PMID 35534205) |
| Immunoglobulin | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Reported as effective in one POLE1-deficient patient with **FILS**, not IMAGE-I (PMID 42618545, search excerpt only) |
| Growth hormone | NCIT:C837 (Somatropin) | Given to Nakano P2 for documented deficiency; response not retrieved |
| Diabetes therapy | NCIT:C61612 (Metformin); CHEBI:6801 (metformin) | HbA1c 8.9% → 6.2% at 10 months on insulin; 7.2% at 3 years on sitagliptin plus metformin (PMID 40496473) |
| Cryptorchidism surgery | NCIT:C111066 (Orchiopexy) | Standard indication; no POLE-specific outcomes found |

**Points needing care**
- **Steroid dosing.** For CDKN1C IMAGe, GeneReviews advises that "Steroid doses should be optimized to allow for linear growth without risking an adrenal crisis" (PMID 24624461). Applying this to POLE disease is reasonable extrapolation. Stress-dose education is standard for any adrenal insufficiency.
- **Radiation and genotoxic chemotherapy.** POLE1-variant fibroblasts from one patient showed about twofold lower clonogenic survival at 2 Gy, more chromosome breakage and cisplatin sensitivity (PMID 41891994). The authors ask for validation in more models. It is prudent to minimise radiation and consider reduced-intensity conditioning, but no clinical trial supports a specific regimen.
- **Transplant conditioning.** A 2026 letter on POLE1 deficiency also urges special caution when choosing conditioning (PMID 42618545, search excerpt). A child with Pol ε dysfunction and infantile-onset bowel disease went into remission after transplant ([PMC12688063](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12688063/), search excerpt). That child was not reported there as IMAGE-I.
- **Growth hormone.** In one FILS patient it was stopped early because a DNA repair disorder was suspected (PMID 25948378). No efficacy or safety data exist for IMAGE-I, and the lymphoma signal argues for a cautious, individual decision (inference).

**Not available:** gene therapy, RNA-based therapy, targeted therapy and pharmacogenomic guidance. The deep-intronic splice variants are theoretically suited to antisense correction, but I found no such study.

**Clinical trials:** no interventional trial found. The Primordial Dwarfism Registry (NCT04569149, recruiting) lists IMAGe syndrome among its conditions ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04569149)).

---

## 13. Prevention

- **Primary prevention:** genetic counselling, NCIT:C15240 (Genetic Counseling). Recurrence risk is 25% per pregnancy for two carrier parents (standard recessive inheritance). Prenatal or preimplantation testing is feasible once both variants are known. Do not apply CDKN1C imprinting counselling to POLE families.
- **Secondary prevention:** early adrenal testing in at-risk newborns, and baseline immune evaluation at diagnosis.
- **Tertiary prevention (my proposal, not a published guideline):**
  - endocrinology review at least yearly, including for patients whose adrenal function was initially normal, because onset can be late
  - periodic NK, B, T and immunoglobulin measurement
  - EBV monitoring and a low threshold to investigate lymphadenopathy
  - glucose or HbA1c and pituitary axis checks from adolescence
  - hip and spine surveillance
  - calcium monitoring, borrowing from CDKN1C IMAGe, where GeneReviews advises yearly checks for hypercalciuria and nephrocalcinosis (PMID 24624461). Hypercalciuria was not reported in the POLE cohort; one patient had hypercalcaemia in infancy (PMID 30503519).
- **Immunisation and prophylaxis:** no POLE-specific guidance found. Live vaccines should await immune assessment, and NCIT:C51993 (Antibiotic Prophylaxis) should be individualised (general immunodeficiency practice, inference).
- **Carriers:** I found no evidence that heterozygous loss-of-function carriers need cancer surveillance. This rests on limited data.
- **Public health and lifestyle measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **Natural disease:** I found no naturally occurring POLE deficiency in animals, but I did not search OMIA directly.
- **Conservation:** Pol ε is conserved from yeast to human. The p.Ala1007 residue is conserved to yeast (PMID 30503519). The yeast counterparts of POLE3 and POLE4 are dispensable for viability, unlike mammalian POLE4 (PMID 29754823).
- **Relevant taxa:** NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus); NCBITaxon:4932 (Saccharomyces cerevisiae).
- **Transmission:** not applicable.

---

## 15. Model Organisms

Logan et al. noted that "no viable model of POLE1 deficiency exists," so the closest mammalian model removes a partner subunit, POLE4 (HGNC:18755).

| Model | Findings | Fit with IMAGE-I |
|---|---|---|
| **Pole4⁻/⁻ mouse, mixed background** (PMID 29754823) | 9.3% born vs 25% expected; growth failure; craniofacial and skeletal changes; white cells down 2.3-fold; B cells down 8-fold; ~80% absent or disorganised thymus; mesenteric lymphoma 23.5% vs 7.7% | Good for growth, immune and lymphoma features |
| **Pole4⁻/⁻ mouse, C57BL/6** (PMID 29754823) | 1 viable animal of 63 expected | Shows strong background effects |
| **Pole4⁻/⁻ Trp53⁺/⁻ mouse** (PMID 29754823) | Lymphoma-free survival 226 vs 480 days | Tumour mechanism |
| **Pole4⁻/⁻ Trp53⁻/⁻ mouse** (PMID 29754823) | Major developmental defects rescued | Shows p53 dependence |
| **Pole3 allelic series, mouse** (PMID 32553171) | Lymphocyte-restricted defects | Immune component only |
| **Pole-knockout medaka** (PMID 37833059) | Heterozygotes viable with fewer red cells | Anaemia |
| **Patient fibroblasts** (PMIDs 30503519, 35534205, 41891994) | Low POLE1, S-phase delay, γH2AX, radiosensitivity | Direct human cell evidence |
| **Patient iPSCs, POLE anaemia** (PMID 37833059) | Raised TP53; upregulated replisome components | Related phenotype |

**Main limitation.** I found no adrenal phenotype reported in the Pole4 mouse, though part of that paper was read only in summary. The most dangerous endocrine feature therefore has no validated animal model. An adrenal cortical organoid or conditional Pole model would address this gap.

---

## Key gaps and conflicts

1. **Adrenal mechanism is unknown.** Any p53 or progenitor-loss step there is inference.
2. **Second allele unproven** in Mao patient 1 (c.2319+65G>A).
3. **Possible duplicate** between Horvit's patient and Logan P14.
4. **IMAGE-I versus FILS boundary** is a genuine curation decision.
5. **Immunodeficiency frequency** depends on the definition used (clinical versus laboratory).
6. **Lymphoma risk** cannot be quantified from four cases.
7. **ClinGen gene–disease validity** for POLE and IMAGE-I was not checked.

---

## References

**IMAGE-I patients**
- Logan CV et al. *Am J Hum Genet* 2018;103:1038–1044. PMID 30503519. https://pmc.ncbi.nlm.nih.gov/articles/PMC6288413
- Nakano T et al. *J Med Genet* 2022;59:1116–1122. PMID 35534205. https://pmc.ncbi.nlm.nih.gov/articles/PMC9613869
- Roberts et al. *Am J Med Genet A* 2022;188:3121–3125. PMID 35860951. https://doi.org/10.1002/ajmg.a.62908
- Horvit A et al. *JCEM Case Rep* 2025;3(7):luaf132. PMID 40496473. https://doi.org/10.1210/jcemcr/luaf132
- Mao D et al. *BMC Pediatr* 2026;26:207 (30 Jan 2026). PMID 41618189. https://doi.org/10.1186/s12887-025-06067-9

**Related POLE phenotypes**
- Pachlopnik Schmid J et al. *J Exp Med* 2012;209:2323–2330. PMID 23230001. https://doi.org/10.1084/jem.20121303
- Thiffault I et al. *BMC Med Genet* 2015;16:31. PMID 25948378. https://doi.org/10.1186/s12881-015-0177-y
- Eason C et al. *Pediatr Dermatol* 2020;37:915–917. PMID 32705701. https://doi.org/10.1111/pde.14274
- Takeuchi I et al. *J Med Genet* 2024;61:239–243. PMID 37833059. https://doi.org/10.1136/jmg-2023-109444
- Narumi et al. *Inflamm Bowel Dis* 2025;31:3465–3469. https://doi.org/10.1093/ibd/izaf224
- Curelaru S et al. *Pediatr Allergy Immunol* 2026;37:e70469 (letter). PMID 42618545. https://doi.org/10.1111/pai.70469

**Mechanism and models**
- Bellelli R et al. *Mol Cell* 2018;70:707–721. PMID 29754823. https://doi.org/10.1016/j.molcel.2018.04.008
- Siamishi I et al. *Cell Rep* 2020;31:107756. PMID 32553171. https://doi.org/10.1016/j.celrep.2020.107756
- Borel V et al. *Cell Rep* 2022;39:110871. PMID 35649380. https://doi.org/10.1016/j.celrep.2022.110871
- Khdeda E et al. *Diseases* 2026;14:92. PMID 41891994. https://doi.org/10.3390/diseases14030092

**CDKN1C comparator and differential**
- Arboleda VA et al. *Nat Genet* 2012;44:788–792. PMID 22634751. https://doi.org/10.1038/ng.2275
- Schrier Vergano SA, Deardorff MA. IMAGe Syndrome. GeneReviews, revised 5 Aug 2021. PMID 24624461. https://www.ncbi.nlm.nih.gov/books/NBK190103/
- Infant suspected of IMAGe syndrome, diagnosed with MIRAGE syndrome, 2018. PMID 29506479 (title only). https://pubmed.ncbi.nlm.nih.gov/29506479/

**Databases:** Monarch, HPO/JAX ([OMIM:618336 annotations](https://ontology.jax.org/api/network/annotation/OMIM:618336)), HGNC, OLS4, Orphadata, Ensembl, MyVariant.info, MGI ([Pole4 allele](https://www.informatics.jax.org/allele/allgenoviews/MGI:5085645)) and ClinicalTrials.gov, all accessed December 2026.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 5 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 35 |
| On topic | 21 |
| Off topic | 2 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:32553171` (4 mentions) - Identifier did not resolve to a record
- `DOI:10.1186/s12881-015-0177-y` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1093/ibd/izaf224` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1111/pai.70469` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.molcel.2018.04.008` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35649380` *(abstract only)*: "Loss of Trp53 rescues Polε levels in Pole4−/− cells due to increased Pole transcription"
  - closest text in source: "Strikingly, Trp53 ablation in primary Polε hypomorphic cells increased Polε levels and origin activation and reduced DNA damage in a transcription-dependent manner"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:35649380` (3 mentions) - Disrupted control of origin activation compromises genome integrity upon destabilization of Polε and dysfunction of the TRP53-CDKN1A/P21 axis.
  - shared terms: cell
- `GEO:GSE200475` (1 mention) - Expression analysis of primary mouse mebryonic fibroblasts lacking the POLE4 and P53 tumour suppressors genes
  - shared terms: allele, phenotype

Weighed against this report's own most characteristic terms: `patient`, `variant`, `adrenal`, `pole`, `cell`, `syndrome`, `logan`, `feature`, `growth`, `deficiency`, `image`, `immune`, `immunodeficiency`, `allele`, `fils`, `lymphoma`, `found`, `phenotype`, `insufficiency`, `infection`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:32553171`: "this subunit is dispensable for DNA replication"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 74 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 12 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:32553171` (3 mentions)
- `EXT_ID:29754823` (2 mentions)
- `OMIM:618336` (3 mentions)
- `MGI:5085645` (2 mentions)

### Terms the ontology service could not be reached for

67 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032684` (4 mentions)
- `MONDO:0013873` (2 mentions)
- `HP:0003510` (1 mention)
- `HP:0008207` (1 mention)
- `HP:0008244` (1 mention)
- `HP:0100255` (1 mention)
- `HP:0002721` (1 mention)
- `HP:0011471` (1 mention)
- `HP:0000938` (1 mention)
- `HP:0040075` (1 mention)
- `HP:0008551` (1 mention)
- `HP:0000358` (1 mention)
- `HP:0003154` (1 mention)
- `HP:0002902` (1 mention)
- `HP:0040218` (1 mention)
- `HP:0005978` (1 mention)
- `GO:0006270` (1 mention)
- `GO:0006272` (1 mention)
- `GO:0000084` (1 mention)
- `GO:0000077` (1 mention)
- `GO:0000398` (1 mention)
- `GO:0043161` (1 mention)
- `GO:0001779` (1 mention)
- `GO:0030325` (1 mention)
- `GO:0003887` (1 mention)
- `CL:0000623` (1 mention)
- `CL:0000236` (1 mention)
- `CL:0000084` (1 mention)
- `CL:0002097` (1 mention)
- `CL:0000138` (1 mention)
- `CL:0000057` (1 mention)
- `UBERON:0002369` (1 mention)
- `UBERON:0001235` (1 mention)
- `UBERON:0001438` (1 mention)
- `UBERON:0004053` (1 mention)
- `UBERON:0002371` (1 mention)
- `UBERON:0002370` (1 mention)
- `GO:0005634` (1 mention)
- `GO:0008622` (1 mention)
- `GO:0071162` (1 mention)
- `HP:0000007` (1 mention)
- `MONDO:0014058` (1 mention)
- `MONDO:0012383` (1 mention)
- `MONDO:0800128` (1 mention)
- `MONDO:0016817` (1 mention)
- `MONDO:0014888` (1 mention)
- `HP:0012190` (1 mention)
- `HP:0012189` (1 mention)
- `HP:0012539` (1 mention)
- `MONDO:0018905` (1 mention)
- `NCIT:C15599` (1 mention)
- `CHEBI:17650` (1 mention)
- `NCIT:C71629` (1 mention)
- `CHEBI:50885` (1 mention)
- `NCIT:C15431` (1 mention)
- `NCIT:C1702` (1 mention)
- `NCIT:C15632` (1 mention)
- `NCIT:C121331` (1 mention)
- `NCIT:C837` (1 mention)
- `NCIT:C61612` (1 mention)
- `CHEBI:6801` (1 mention)
- `NCIT:C111066` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCIT:C51993` (1 mention)
- `NCBITaxon:9606` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:4932` (1 mention)

### Terms whose obsolescence could not be checked

8 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000047` (1 mention)
- `HP:0001385` (1 mention)
- `HP:0000957` (1 mention)
- `HP:0003189` (1 mention)
- `HP:0000470` (1 mention)
- `HP:0002850` (1 mention)
- `HP:0002719` (1 mention)
- `HP:0002205` (1 mention)

15 of 93 terms resolved to a current term; the rest could not be looked up either way.