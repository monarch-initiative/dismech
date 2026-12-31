---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-31T19:17:17.967689'
end_time: '2026-12-31T19:26:14.267977'
duration_seconds: 536.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GABRA3-Related Epilepsy
  mondo_id: MONDO:0859564
  category: Mendelian
  causal_genes: GABRA3
  omim_id: OMIM:301091
  synonyms: EPX2; GABRA3-related developmental and epileptic encephalopathy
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
  num_turns: 25
  total_cost_usd: 1.974554645
  session_id: a6fc8e45-504b-479f-a089-6565cd0dba45
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 208
  retrieval_calls: 207
  assistant_text_blocks: 3
citation_count: 31
reference_validation:
  total_references: 24
  verified: 22
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.083
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:43131849
  - PMID:41289009
  relevance_assessed: 22
  on_topic: 10
  off_topic: 1
  off_topic_references:
  - PMID:1331359
  unresolved_references:
  - DOI:10.1172/JCI189830
  - DOI:10.1172/JCI189830DS1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 85
  verified: 82
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 73
  labels_matching: 73
  not_configured: 2
  not_configured_terms:
  - OMIM:301091
  - MGI:95615
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GABRA3-Related Epilepsy
- **MONDO ID:** MONDO:0859564 (if available)
- **Causal gene(s):** GABRA3
- **OMIM:** OMIM:301091
- **Synonyms:** EPX2; GABRA3-related developmental and epileptic encephalopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GABRA3-Related Epilepsy** covering all of the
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

## Report: PMC12807467 (Johannesen et al., J Clin Invest, GABRA3)

**Source and read status**
- Read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12807467/fullTextXML (HTTP 200, JATS XML). Two WebFetch calls, the second with offset 39913. The NCBI fallbacks were not needed.
- Verbatim text covers about the first 79,826 of 121,324 characters: Abstract, Introduction, all Results, Discussion, Limitations, Conclusion, and Methods up to the start of brain-slice electrophysiology.
- The remaining ~41,500 characters (slice-electrophysiology methods tail, exclusion criteria, statistics, approvals, data availability, funding, references, figure and table legends) came only from an extraction summary. Those items are tagged [S] below.
- Article: J Clin Invest 2026;136(2):e189830 (electronic publication 25 Nov 2025). DOI 10.1172/JCI189830, PMID 41289009, PMCID PMC12807467, CC BY 4.0.
- Supplemental Table 1 (per-individual data) is linked at https://doi.org/10.1172/JCI189830DS1. I did not fetch it, so the per-individual data below are missing.

**Cohort numbers [V]**
- 43 individuals (18 males, 25 females); 24 previously unreported, including 22 probands.
- 19 distinct variants: 15 missense in 36 individuals, and 4 protein-truncating variants (PTVs) in 7 individuals. The text says PTVs "have not been described for GABRA3 before".
- Analysis groups: GOF n=20 (7 M, 13 F); LOF n=10 (6 male probands, 4 unaffected mothers); 13 excluded. Derived: 20 + 10 + 13 = 43. The excluded 13 are 11 carriers of inherited G47R or T166M, plus 2 individuals whose phenotype the text says cannot be attributed to the variant. The sex split of the excluded group is not given.
- Functional classes of the 15 missense variants [V, derived counts]:
  - GOF: L179V, Q242L, Y277C, L292V, V309A, V309L, T314P, L316F, Y346C, Y474C (single and double mutants), plus T336M (double mutant only).
  - LOF: T317I, and S324G (double mutant only).
  - No change: G47R, T166M.
- The text says "Twelve missense variants all displayed GOF or LOF traits". The variants it lists give 13 functionally altered missense variants, so this count does not reconcile from the text alone.

**Variant-level data**
- Per-variant individual counts, sex, and phenotype are in Table 1 and Supplemental Table 1, which are not in the fetched text. Not found.
- L179V [V]: ΔlogEC50 0.85 (single) and 1.48 (double), "corresponding to 7.1- and 30-fold increases in GABA sensitivity." Imax was unchanged for all 10 GOF variants.
- T317I [V]: LOF; reduced GABA sensitivity, and the double mutant retained only "10% of the WT current". No numeric ΔlogEC50 in the text.
- S324G [V]: double-mutant ΔlogEC50 −0.42 (LOF). Observed in both sexes; included in genotype analyses; classified likely pathogenic.
- T336M [V]: double-mutant ΔlogEC50 +0.38 (GOF); single mutant not significant. Found in a female proband (20a, bilateral tonic-clonic seizures, spike-wave EEG) and her unaffected mother (20b). Classified likely pathogenic.
- Y474C [V]: GOF; occurs de novo and maternally inherited; "likely pathogenic or pathogenic depending on supporting phenotypic correlation".
- L316F and Y346C [V]: same de novo plus maternal pattern.
- Q242L [V]: GOF in the coupling region (loop 9); basis of the mouse model. No individual-level phenotype given in the text.
- G47R and T166M [V]: no functional change (BS3); inherited; each in "6 entries in The Genome Aggregation Database, including hemizygous carriers"; "likely represent benign polymorphisms".
- Y277C, L292V, V309A, V309L, T314P: GOF, no individual data given.
- Inheritance of the 12 functionally positive missense variants [V]: 10 de novo (three also maternally inherited), and 2 maternally inherited in severely affected males (variants not named).

**Phenotype frequencies (counts as stated; percentages derived by me)**

| Feature | GOF males (n=7) | GOF females (n=13) | LOF males (n=6) | LOF females (n=4, all unaffected mothers) |
|---|---|---|---|---|
| Epilepsy | 7/7 (100%) | 10/13 (77%) | 1/6 (18a) | 0/4 |
| Onset (median, range) | 4 mo (2–36) | 36 mo (3–252) | 4 mo (18a only) | n/a |
| Onset seizure types | Epileptic spasms 4/7; focal tonic 2/7; BTC 1/7 | (Focal to) BTC 8/10; focal 2/10 | BTC (18a) | n/a |
| Seizure status | 5 seizure-free? No: individual 5 seizure-free, 6 ongoing (daily to weekly, ages 4–34 y) | 7 ongoing; 2 seizure-free (2d, 12b); 3 without seizures | 18a seizure-free on levetiracetam | n/a |
| EEG | Abnormal in all 7 | Abnormal in all with epilepsy; multifocal or generalized spike-wave in 4/7 | Not reported | n/a |
| ID | All 7: severe 5, moderate 2 (2c, 8a) | Severe 3/13 (comparison stat only) | Normal 1/6, mild 3/6, moderate 2/6, severe 0 | n/a |
| Language | 7/7 impaired; 5 nonverbal | 4/13 language problems; 4 nonverbal; 2 delayed | 5/6 impaired; none nonverbal | n/a |
| Gait | 6/7 (comparison stat) | 1/12 | 2/9 (all LOF, not sex-split) | n/a |
| Scoliosis | 5/7 | 2/13 | Not reported | n/a |
| Hypotonia | 4/7 | 1/13 | Not reported | n/a |
| Nystagmus | 3/7 | 3/13 | Not reported | n/a |
| Strabismus | Not reported | 3/13 | Listed among dysmorphic features of 14a, 15, 16 (not per person) | n/a |
| CVI | 4/7 | 0/13 | Not reported | n/a |
| Sleep disturbance | 4/7 | Not reported | Present, count not given | n/a |
| Feeding | 4/7 (9a, 9b tube-fed) | 0/13 | GI problems (reflux, constipation), count not given | n/a |
| Cleft palate | 4/7 | 1/6 dysmorphic-feature subgroup | Cleft palate/lip in one of 14a, 15, 16 | n/a |
| Micrognathia / retrognathia | Micrognathia 4/7 | Retrognathia 2/6 | Mandibular prognathia (14a, 15, 16) | n/a |
| Microcephaly | Not stated by sex (GOF overall 5/20) | 2/6 dysmorphic-feature subgroup | Not reported | n/a |
| Behaviour / autism / ADHD | Not reported separately | 3 (anxiety or ASD) | ASD 2 (13a, 14); ADHD 1 (14a) | Unaffected |
| MRI | 3 available: normal 5 and 12a; cerebellar vermis atrophy 9a | 3 available: normal 1; delayed myelination 1; thin corpus callosum 1 | 1 abnormal corpus callosum (14a) | n/a |
| Death | 1 (2c; age and cause not available) | Not reported | None reported | n/a |
| Inheritance | Maternal 6/7; de novo mosaic 1/7 (individual 5, 80% variant) | De novo 9, maternal 1, unknown 3 | Probands: de novo 1, maternal 4, unknown 1 | Unaffected |

Notes:
- Derived totals (GOF overall): severe ID 8/20, language 11/20, scoliosis 7/20, nystagmus 6/20, gait 7/19 (7 males + 1 female + … as reported).
- "Seizure status" row for GOF males: individual 5 is the only seizure-free male (the text's own wording is "Individual 5 ... was seizure free"), and six had ongoing seizures.
- The text lists 8 IDs for the "seven ongoing" GOF females (1, 2b, 3, 6, 7, 9, 10, 13). "9" is ambiguous.
- The text states "Three did not have seizures" in GOF females. These are 9c, individual 4 (age 4.5 y, too young to judge), and an unnamed third individual.

**Genotype–phenotype statistics [V]**
- Epilepsy: GOF 17/20 vs LOF 1/10. Mantel-Cox χ²=11, P=0.00086; Fisher OR 51 (95% CI 4.7–580), P=0.00013.
- Seizure-free likelihood: 6/20 GOF vs 10/10 LOF, P=0.00030.
- Severe ID: 8/20 vs 0/10, P=0.029. Severe language impairment: 11/20 vs 1/10, OR 11 (1.4–130), P=0.019.
- Not significant: scoliosis 7/20 vs 0/10 (P=0.064); nystagmus 6/20 vs 0/10 (P=0.074); microcephaly 5/20 vs 0/10 (P=0.14); gait 7/19 vs 2/9 (P=0.67).
- Severity index (max 19): GOF median 7.5 (IQR 5.3–13) vs LOF 3.0 (IQR 0–4), P<0.0001; AUC 0.91 (0.80–1.0), P=0.00031. GOF M 14 [8–16] vs F 6.0 [3.5–8.0], P=0.0016. LOF M 4 [3–4] vs F 0 [0–0], P=0.0095.
- Within GOF, males vs females: epilepsy 7/7 vs 10/13 (P=0.52); onset median 4 vs 36 months (P=0.020); seizure-risk Mantel-Cox χ²=9.9, P=0.0016; seizure freedom 1/7 vs 5/13 (P=0.35); severe ID 5/7 vs 3/13 (P=0.062); language 7/7 vs 4/13 (P=0.0047); scoliosis 5/7 vs 2/13 (P=0.022); hypotonia 4/7 vs 1/13 (P=0.031); CVI 4/7 vs 0/13 (P=0.0072); feeding 4/7 vs 0/13 (P=0.0072).
- Inheritance comparison: "6/7 vs 1/11" (P=0.0037). This denominator of 11 conflicts with the 13 GOF females and the stated 9 de novo + 1 maternal + 3 unknown. Flagged as an internal inconsistency.

**Drug responses [V]**
- Only GOF individuals, plus 18a (LOF), received antiseizure medication.
- Seizure-free: individual 5 on levetiracetam; 12b on lamotrigine; 2d, "clobazam was reported", history unclear; 18a on levetiracetam.
- Mapping conflict: the GOF-female section says 2d and 12b are seizure-free "on antiseizure medication (lamotrigine and levetiracetam)", but the treatment section attributes lamotrigine to 12b and clobazam to 2d. The assignment is ambiguous.
- Associated with seizure worsening or severe side effects: lamotrigine, carbamazepine, valproate, gabapentin, lacosamide, phenobarbital.
- Ketogenic diet: individual 5 had initial benefit but could not maintain it; 12a had no improvement.
- Cannabidiol (9a, 9b): minimal effect.
- Cenobamate (9a, 9b): "remission of tonic-clonic seizures and a substantial reduction in myoclonic seizures over the past 2 years."
- Vigabatrin: not found. Benzodiazepines: only clobazam (2d, "reported"); not found otherwise.

**X-inactivation and penetrance [V]**
- The binomial model (25/50/25%) assumes minimal X-inactivation effect, citing prior work. The Discussion says the sex-linked pattern "is not suggestive of random X inactivation in females."
- Mosaicism: individual 5 (80% variant, GOF male); individual 9c (90% WT in blood, unaffected GOF female).
- GOF: "penetrant also in most/all females". LOF: "nonpenetrant in females" (4/4 mothers unaffected).
- Limitation: "sparse-data bias may occur".

**Reclassification and gnomAD [V]**
- G47R and T166M: BS3, benign likely, gnomAD 6 entries each. Other gnomAD counts not given.
- Q242L: GOF, mouse model; no ACMG class given in the text.
- T336M: likely pathogenic (see above); the text cites ref 4 (Niturad et al.) for the family.
- Y474C: "likely pathogenic or pathogenic depending on supporting phenotypic correlation".
- The text does not explicitly say which variants were previously published, beyond the citation for T336M.

**Mouse model [V]**
- Allele: Gabra3 p.(Gln242Leu) knock-in (Q242L/+), CRISPR by the Monash Genome Modification Platform.
- C57Bl/6J: "more than 60" GenA pups, "only 5 live heterozygous females", "no surviving hemizygous males". Elsewhere the text says "Of an estimated 64 pups". These are two different counts.
- C57Bl/6N: "At P7, all male pups were WT, while 44% of female pups carried the variant." All experiments used females only.
- Seizures: spontaneous from 5 months, worsened by handling; PTZ "reduced latency to hind limb extension".
- Mortality: higher in females (Mantel-Cox χ²=4.0, P=0.045). Weight: 17.5 g vs 18.8 g at week 7 (P=0.00071). Maternal cannibalization "likely". Rare hemizygous males "stillborn".
- ECoG: n=7 WT and n=7 heterozygous female littermates, implanted >P40, 24-hour recording. Spike frequency higher (P=0.038); ECoG power unchanged.
- Behaviour: no substantial difference in total brain weight or open-field locomotion.
- mIPSCs (layer 2/3 pyramidal neurons, P21–P34): amplitude +37% (P=0.0080); charge transfer +38% (P=0.012); frequency +55% (P=0.019). Faster rise, broader half-width, slower decay.
- Sex differences: males could not be studied alive. The text infers males are "considerably more severely affected".
- [S] Figure legend: mIPSC n=15 mutant vs n=10 WT. Not verified.

**Expression and development [V]**
- α3 receptors show restricted expression: "high levels in regions important for epilepsy, such as the cerebral cortex, amygdala, hippocampus, and thalamus".
- Visual phenotype is "likely related to the restricted distribution of the α3 subunit in the cerebral cortex, including the occipital cortex". The Discussion also notes α3 in "developing retinal bipolar cells", so origins "should be further investigated".
- Paternal-origin bias: "approximately 80% were of paternal origin" (Icelandic cohort). Females can carry de novo variants on either X; males inherit only maternal X.

**Therapeutic implications [V]**
- The authors suggest "sodium channel blockers, or other mechanism-specific interventions, could offer clinical benefit to some individuals", by analogy with SCN1A. This is a hypothesis, not tested.
- The GOF predominance "suggests that targeted therapeutic approaches may be feasible."

**Limitations [V]**
- Small, rare-variant cohort; sparse-data bias; retrospective, heterogeneous data.
- In vitro overexpression; "receptor trafficking and desensitization, were not evaluated in detail".
- LOF scarcity may reflect underdiagnosis.
- Mouse: male phenotype not characterized; breeding severely limited.

**Verbatim quotes (each under 125 characters)**
1. Abstract: "functional analyses revealed gain- and loss-of-function effects, each linked to distinct clinical profiles."
2. Abstract: "it is the functional impact of a variant, not its mere presence"
3. Results, cohort: "The cohort consisted of 43 individuals, 18 males and 25 females, carrying missense or protein-truncating GABRA3 variants"
4. Results, functional: "All receptor combinations with mutant α3* subunits responded to GABA applications"
5. Results, genotype–phenotype: "85% (17/20) had epilepsy with a median age of onset at 33 months"
6. Results, genotype–phenotype: "In contrast, only 10% (1/10) with LOF variants had epilepsy with onset at 4 months."
7. Results, GOF males: "Variants were maternally inherited, except for a de novo mosaic variant (5; 80% variant/20% WT)."
8. Results, GOF males: "Language development was impaired in all 7 cases, with 5 cases being nonverbal."
9. Results, GOF females: "Variants were de novo in 9 and maternally inherited in 1, and inheritance was unknown in 3"
10. Results, treatment: "were associated with either seizure worsening or severe side effects."
11. Results, treatment: "Cannabidiol was trialed in 2 individuals (9a and 9b) with minimal effect"
12. Results, mouse: "Of an estimated 64 pups, no viable hemizygous males were produced"
13. Results, mouse: "At P7, all male pups were WT, while 44% of female pups carried the variant"
14. Discussion: "individuals with LOF variants rarely having seizures"
15. Discussion: "This suggests that GOF GABRA3 variants behave as a dominant X-linked disorder"
16. Discussion: "This suggests that LOF GABRA3 variants behave as a recessive X-linked disorder and are nonpenetrant in females."
17. Discussion: "This GOF mouse is thus a more representative model of the severe form of the disease"
18. Methods, functional: "a ΔlogEC50 value of ≥ 0.2 typically indicates a GOF variant"
19. Limitations: "Consequently, sparse-data bias may occur"

**Not found in the fetched text**
- Per-individual table (Table 1 and Supplemental Table 1): individuals, sex, and phenotype per variant.
- Numeric ΔlogEC50 for most variants (only L179V, S324G, T336M given).
- Vigabatrin; benzodiazepines beyond clobazam (2d, "reported").
- LOF motor features, LOF hypotonia, LOF death, LOF EEG and LOF cortical visual impairment.
- Female-specific counts for behaviour/autism, and GOF males' behaviour counts.
- Female-specific microcephaly and cleft palate counts (only dysmorphic-feature subgroups).
- gnomAD counts for any variant other than G47R and T166M.
- Phenotype of Q242L carriers in humans.
- Statistical thresholds and exclusion criteria for slice electrophysiology [S only]. Legend n values [S only].

**Internal inconsistencies to check against the full paper or supplement**
- "Twelve missense" vs 13 functionally altered variants in the text.
- Female inheritance denominator 11 (comparison) vs 13 (stated categories).
- Mouse pup counts: "more than 60" vs "estimated 64".
- Female ongoing-seizure list has 8 IDs for "seven" ongoing.
- 2d and 12b drug attribution (see drug responses).
- "Mendelian ratios" are discussed although the 44% female / 0% male P7 outcome is stated; the text does not say whether it is Mendelian.

Everything below comes from the verbatim text I already read (two WebFetch passes). Quotes are kept under 125 characters, as the reporting rules require for this non-preapproved source, so some sentences are split into fragments rather than reproduced whole. Where the text is silent, I say so.

**(1) Protein-truncating variants**
- The text does not give c./p. nomenclature for the four PTVs. Table 1 and Supplemental Table 1 are not in the fetched text.
- The only statements are: "Protein-truncating variants have not been described for GABRA3 before and can be assumed to cause LOF and are likely pathogenic." (Results, first paragraph)
- No NMD or PTV-specific functional test is mentioned. Not found.

**(2) Carriers of Q242L, Y474C, T314P, and the "T319I" variant**
- The text names no individuals for these variants (the sections on specific individuals are about other cases).
- The variant in the paper is T317I, not T319I. T317I is described as LOF: "The α3T317I mutation thus resulted in clear LOF traits." (Results, functional analysis)
- Q242L: in the coupling region, "One variant, p.(Gln242Leu), is in the coupling region (loop 9)". It is GOF and the basis of the mouse model. No human carriers are named.
- Y474C: "occurring both de novo and maternally inherited" (L316F, Y346C and Y474C), "classified as likely pathogenic or pathogenic depending on supporting phenotypic correlation."
- T314P: listed among the GOF variants only. No carriers named.
- Niturad et al. (refs 3, 4): the Introduction says "functional analyses of these presumed pathogenic GABRA3 variants identified loss of function (LOF) as the only pathogenic mechanism".
- The paper's reassessment: "The long-standing assumption that all pathogenic variants cause loss of function" (Abstract). The Introduction adds that LOF "cannot fully account for the wide range of clinical phenotypes".

**(3) Seizure freedom and antiseizure medication**

Treatment section:
- "Apart from a single individual with a LOF variant, who was seizure free on levetiracetam (18a), antiseizure medication (ASM) was only used in the GOF group."
- "Here, 3 individuals were seizure free: 2 females and 1 male."
- "One male (5; mosaic for the GOF variant) achieved seizure freedom with levetiracetam," followed by "1 female responded well to lamotrigine (12b)," and "another female was seizure free, although her ASM history was unclear (clobazam was reported; 2d)."
- "All other individuals had ongoing seizures despite trials of multiple ASMs."
- "Several treatments, including lamotrigine, carbamazepine, valproate, gabapentin, lacosamide, and phenobarbital, were associated with either seizure worsening or severe side effects."
- Ketogenic diet: "individual 5 experienced initial benefit but was unable to maintain it, while the other (12a) saw no improvement."
- Cannabidiol: "Cannabidiol was trialed in 2 individuals (9a and 9b) with minimal effect".
- Cenobamate: "both showed a remarkable response to cenobamate, achieving remission of tonic-clonic seizures and a substantial reduction in myoclonic seizures over the past 2 years." (Treatment section, after 9a and 9b)

GOF-female section:
- "Seven had ongoing seizures (1, 2b, 3, 6, 7, 9, 10, and 13), and 2 individuals were seizure free (2d and 12b) on antiseizure medication (lamotrigine and levetiracetam)".
- "at ages 42 and 38 years, respectively. Seizure offset was unknown (2d) and 23 years (12b)."

Mapping issue: the GOF-female section pairs lamotrigine and levetiracetam with 2d and 12b in that order. The treatment section gives lamotrigine to 12b and clobazam to 2d. The assignment is ambiguous in the text. Cenobamate is in 9a and 9b only.

**(4) GOF females without seizures; dysmorphism, cleft palate, microcephaly**
- "Three did not have seizures; 1 had the mosaic variant (9c), possibly contributing to a milder phenotype; and another (individual 4) was only 4.5 years old at inclusion and might still develop seizures."
- "Thirteen individuals with GOF variants were female (...), and of these, 2 were unaffected carriers (8b and 9c)."
- "Dysmorphic features were noted in 6, including retrognathia (2/6), microcephaly (2/6), and cleft palate (1/6)."
- Neurological: "Neurological findings included nystagmus (3/13) and strabismus (3/13)."
- Neuropsychiatric: "Neuropsychiatric features were reported in 3 (anxiety or autism spectrum disorder [ASD])."
- Cleft palate denominator: the text gives 1/6 within the dysmorphic-feature subgroup, not 1/13.

**(5) Mendelian and pup ratios**
- "Even on this background, heterozygous Gabra3Q242L/+ mice (α3Q242L) were not born at Mendelian ratios."
- "At P7, all male pups were WT, while 44% of female pups carried the variant" (C57Bl/6N).
- "Of an estimated 64 pups, no viable hemizygous males were produced, and only a few heterozygous females survived beyond P7." (C57Bl/6J)
- "From more than 60 next-generation (GenA) pups, only 5 live heterozygous females were obtained, with no surviving hemizygous males."
- "Many pups disappeared between birth and P7, likely due to maternal cannibalization of sick offspring."

**(6) Proposed mechanism linking GOF to seizures**
- The paper does not state an explicit causal mechanism connecting increased inhibition to seizures. Nothing in the read text says more inhibition causes seizures.
- What it does say: "Consistent with a GOF phenotype, electrophysiological analysis of cortical pyramidal neurons revealed increased current amplitudes of spontaneous mIPSCs."
- Abstract: the Q242L mouse showed "increased seizure susceptibility, early death, and marked cortical hyperexcitability."
- Discussion: the functional impact is "markedly more severe in males, likely explaining the increased severity of disease", and double-variant receptors "typically exhibiting twice the change in GABA sensitivity".
- The paper does not explain how enhanced mIPSCs produce hyperexcitability. This is a gap in the text.

**(7) Exclusion of the 13 individuals**
- "Consequently, the 11 individuals with these variants were excluded from our genotype–phenotype correlation analyses."
- "As the proband’s phenotype cannot be attributed to the GABRA3 variant, these 2 individuals were excluded from further genotype–phenotype analyses."
- "Thus, these 2 inherited variants likely represent benign polymorphisms".
- Family context: "Interestingly, the proband’s affected sister does not carry the GABRA3 variant, and their father also experienced seizures. Thus, additional etiologies must be present in this family."
- The text does not explicitly name which 2 individuals are excluded. The context suggests the T336M proband and a relative, but this is not stated.

**(8) ID severity in GOF females**
- The text gives no full ID breakdown for females. Only "severe ID 5/7 vs 3/13" appears, so 3/13 females had severe ID. Moderate and mild counts are not given.
- Discussion: "While only a few had severe ID or many of the features observed in males".
- GOF severity index: females median 6.0 [IQR 3.5–8.0] (vs 14 [8–16] for males, P=0.0016).

# GABRA3-Related Epilepsy (MONDO:0859564; OMIM:301091): Disease Characteristics Report

**Scope.** GABRA3-related epilepsy is an X-linked disorder caused by germline variants in *GABRA3* (HGNC:4077 (GABRA3)). The gene lies at Xq28 and encodes the GABA-A receptor α3 subunit. I included *GABRA3* loss-of-function (LOF) neurodevelopmental presentations because the same MONDO/OMIM entry covers them, although most of those patients have no epilepsy.

**How sources were read**
- **Niturad 2017 (PMID 29053855):** I read the full PDF directly, but not the supplement.
- **Johannesen 2025 (PMID 41289009):** read through a page-fetch tool from the Europe PMC full text. The per-variant table and supplement were not retrieved.
- **Syed 2020 (PMID 33328885):** partly read through the same tool.
- **All other papers:** abstract only.
- **Quotes:** apart from Niturad 2017, quotes came through that tool. String-check them before using them as `snippet` values.
- **OMIM 301091:** returned HTTP 403. OMIM content below comes second-hand from MedGen and UniProt.

## Key points for curation

1. **The mechanism was revised in 2025.** The 2017 discovery paper attributed disease to LOF. The 43-person cohort found that gain of function (GOF) causes the severe epilepsy phenotype, and that LOF causes a milder phenotype with rare epilepsy ([PMID 41289009](https://pubmed.ncbi.nlm.nih.gov/41289009/)).
2. **Lump/split decision needed.** GOF behaves as X-linked dominant and LOF as X-linked recessive. I suggest one entry with two mechanistic subtypes, because MONDO and OMIM currently have a single term. Pooled phenotype frequencies would mislead.
3. **p.Thr166Met is contested.** It is a founding "pathogenic" variant, but the 2025 cohort considers it a likely benign polymorphism (Section 4).
4. **ClinGen has not published a curation.** The three GenCC assertions are Definitive (1) and Strong (2).

---

## 1. Disease Information

**Overview.** MedGen, citing OMIM, describes seizures beginning "usually in the first years of life". Most patients have developmental delay and intellectual disability, with "incomplete penetrance in both sexes" ([MedGen 1823952](https://www.ncbi.nlm.nih.gov/medgen/1823952)). UniProt adds that dysmorphic facial features or mild skeletal anomalies occur in some patients, and that males are generally more severely affected ([P34903](https://rest.uniprot.org/uniprotkb/P34903.txt)). Neither description reflects the GOF/LOF distinction.

| Identifier | Value | Source |
|---|---|---|
| MONDO | MONDO:0859564 (epilepsy, X-linked 2, with or without impaired intellectual development and dysmorphic features) | [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0859564&ontology=mondo) |
| OMIM | 301091 (phenotype); 305660 (gene) | MedGen; [HGNC](https://rest.genenames.org/fetch/symbol/GABRA3) |
| MedGen / UMLS | 1823952 / C5774178 | MedGen |
| GARD | 26742 (from a page summary; confirm) | MedGen |
| Orphanet | None seen on the MedGen page; Orphanet not queried directly | – |
| ICD-10/11, MeSH | Not retrieved | – |

**Synonyms.** EPILX2 is the symbol used by MedGen and UniProt. "EPX2", from the request, did not appear in any source I retrieved. The 2026 literature uses "GABRA3-related neurodevelopmental disorders" ([PMID 43131849](https://pubmed.ncbi.nlm.nih.gov/43131849/)).

**Evidence base.** Knowledge comes from aggregated case series and families, not EHR data. The main sources are:
- Niturad 2017: seven families or sporadic cases.
- Johannesen 2025: 43 individuals, 24 of them previously unreported.
- Zhou 2026: pooled review of 54 individuals from 32 families. Overlap with the earlier series is likely, so do not add the numbers together.

## 2. Etiology

- **Cause.** Germline *GABRA3* variants, either GOF missense or LOF missense/truncating (PMID 41289009). An intragenic duplication that abolishes transcript has also been reported ([PMID 29053855](https://pubmed.ncbi.nlm.nih.gov/29053855/)).
- **Risk factors.** Variant functional class and sex are the only well-supported determinants of severity (PMID 41289009).
- **Modifiers.** None identified. Niturad et al. suggest unknown "genetic background" factors, inferred from variability within families.
- **Case–control signal.** Non-synonymous *GABRA3* variants were enriched in patient cohorts compared with ExAC (4/733 vs 84/87,765; Fisher P<0.01; PMID 29053855). That count includes variants since questioned, so I would treat it as weak support.
- **Common variation.** *GABRA1/2/3* genotype interactions were associated with antiseizure drug response in 720 patients. The authors say this needs replication ([PMID 24236484](https://pubmed.ncbi.nlm.nih.gov/24236484/)). It is not evidence for the Mendelian disorder.
- **Environmental, protective and gene–environment factors.** I found no evidence.

## 3. Phenotypes

### 3a. Frequencies by functional class

All counts are from Johannesen 2025 (PMID 41289009, human clinical). The analysed groups were GOF n=20 (7 male, 13 female) and LOF n=10 (6 male probands, 4 unaffected mothers).

| Phenotype | GOF males (n=7) | GOF females (n=13) | LOF males (n=6) |
|---|---|---|---|
| HP:0001250 (Seizure) | 7/7 | 10/13 | 1/6 |
| Median seizure onset (range) | 4 mo (2–36) | 36 mo (3–252) | 4 mo (single case) |
| HP:0010864 (Severe intellectual disability) | 5/7 (other 2 moderate) | 3/13 | 0/6 |
| Milder intellectual disability | – | Not itemised | 3/6 mild, 2/6 moderate, 1/6 normal |
| HP:0000750 (Delayed speech and language development), or any language impairment | 7/7 | 4/13 severe | 5/6 |
| HP:0001344 (Absent speech) | 5/7 | 4 reported nonverbal | 0/6 |
| Gait impairment | 6/7 | 1/12 | 2/9 across the whole LOF group |
| HP:0100704 (Cerebral visual impairment) | 4/7 | 0/13 | Not reported |
| HP:0011968 (Feeding difficulties) | 4/7 (2 tube-fed) | 0/13 | GI problems, no count |
| HP:0002650 (Scoliosis) | 5/7 | 2/13 | 0/10 across the LOF group |
| HP:0001252 (Hypotonia) | 4/7 | 1/13 | Not reported |
| HP:0000639 (Nystagmus) | 3/7 | 3/13 | 0/10 across the LOF group |
| HP:0000486 (Strabismus) | Not reported | 3/13 | Not itemised |
| HP:0002360 (Sleep disturbance) | 4/7 | Not reported | Present, no count |
| HP:0000175 (Cleft palate) | 4/7 | 1 | Cleft palate/lip in 1 |
| HP:0000347 (Micrognathia) | 4/7 | Retrognathia in 2: HP:0000278 (Retrognathia) | HP:0000303 (Mandibular prognathia), no count |
| HP:0000252 (Microcephaly) | GOF overall 5/20 | 2 | 0/10 across the LOF group |
| Neuropsychiatric | Not itemised | Anxiety or ASD in 3 | ASD in 2; ADHD in 1 |

**Group comparisons (same study)**
- Epilepsy: GOF 17/20 vs LOF 1/10 (Fisher OR 51, 95% CI 4.7–580, P=0.00013).
- Severe intellectual disability: 8/20 vs 0/10 (P=0.029).
- Severe language impairment: 11/20 vs 1/10 (P=0.019).
- Severity index in GOF: median 14 in males vs 6.0 in females (P=0.0016).
- Scoliosis, nystagmus and microcephaly did not differ significantly between GOF and LOF.

### 3b. Seizure types

- **GOF males at onset:** epileptic spasms 4/7, focal tonic 2/7, bilateral tonic-clonic 1/7 (PMID 41289009).
- **GOF females at onset:** (focal-to-)bilateral tonic-clonic 8/10, focal 2/10 (PMID 41289009).
- **Earlier series:** infantile spasms evolving to Lennox-Gastaut, tonic, tonic-clonic, absence and focal seizures (PMID 29053855).
- **HPO terms:** HP:0011097 (Epileptic spasm), HP:0012469 (Infantile spasms), HP:0011167 (Focal tonic seizure), HP:0032792 (Tonic seizure), HP:0002069 (Bilateral tonic-clonic seizure), HP:0002121 (Generalized non-motor (absence) seizure), HP:0007359 (Focal-onset seizure), HP:0200134 (Epileptic encephalopathy).
- I found no HP term for drug-resistant epilepsy.

### 3c. Dysmorphic and skeletal features (Niturad 2017)

- **Family 1 (p.Gln242Leu).** All four affected members had micrognathia or retrognathia, short stature and nystagmus. Cleft palate was present in all except daughter III-2. Sloping shoulders were recorded in three. HP:0004322 (Short stature), HP:0200021 (Down-sloping shoulder).
- **Family 2 (p.Thr166Met).** Features were tall, thin stature, high palate, long fingers, low-set ears and horizontal nystagmus. HP:0000098 (Tall stature), HP:0000218 (High palate), HP:0100807 (Long fingers), HP:0000369 (Low-set ears), HP:0000666 (Horizontal nystagmus).
- **Caution:** do not attribute the Family 2 features to *GABRA3* until the p.Thr166Met conflict is resolved.

### 3d. Quality of life

I found no instrument-based data. Impact is inferred from severity: affected GOF males were "often nonambulant" (PMID 41289009).

## 4. Genetic and Molecular Information

**Gene.** *GABRA3*: HGNC:4077, NCBI Gene 2556, ENSG00000011677, UniProt P34903 (492 aa), MANE Select NM_000808.4 ([HGNC](https://rest.genenames.org/fetch/symbol/GABRA3)).

**Constraint.** gnomAD v4.0 pLI is 0.04 and LOEUF is 0.7, as displayed by [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:4077). My inference is that weak LOF constraint fits a milder, male-limited LOF phenotype.

**Gene–disease validity (structured databases)**
- **ClinGen:** no published validity or dosage curation. The gene is listed as in scope or under active curation.
- **[GenCC](https://thegencc.org/genes/HGNC:4077):** Illumina, Definitive (evaluated 2021); Labcorp/Invitae, Strong (2023); PanelApp Australia, Strong (2025). All list X-linked inheritance.

**Variant spectrum.** The 2025 cohort had 19 variants: 15 missense in 36 people and 4 protein-truncating in 7 people. The truncating variants were assumed, not shown, to be LOF. All reported variants are germline. Mosaicism was seen in two people: an affected male (80% variant) and an unaffected mother (90% wild-type in blood).

| Variant | Functional evidence | Status and notes |
|---|---|---|
| p.Gln242Leu (c.725A>T) | 2017 oocytes: current −85%, but GABA sensitivity raised (EC50 25 vs 96 µM). 2020: surface expression −39.5%. 2025: **GOF** | Co-segregated fully in Family 1. ClinVar Likely pathogenic. Basis of the knock-in mouse |
| p.Tyr474Cys (c.1421A>G) | 2017: current −68%, EC50 22 µM. 2020: slowed IPSC decay. 2025: **GOF** | Recurrent de novo, also maternally inherited. ClinVar Pathogenic, listed under "Inborn genetic diseases" |
| p.Thr336Met (c.1007C>T) | 2017: current −91%, EC50 38 µM. 2020: faster decay. 2025: **GOF only as a double mutant** | Called likely pathogenic, but an affected sister and father lack it, and the mother is an unaffected carrier |
| p.Tyr277Cys (c.830A>G) | 2025: **GOF** | ClinVar Likely pathogenic |
| p.Leu179Val | 2025: **GOF**; 7.1-fold (single) and 30-fold (double) rise in GABA sensitivity | – |
| p.Leu292Val, p.Val309Ala, p.Val309Leu, p.Thr314Pro, p.Leu316Phe, p.Tyr346Cys | 2025: **GOF** | L316F and Y346C occur both de novo and maternally inherited |
| p.Thr317Ile | 2025: **LOF**; double mutant kept 10% of wild-type current | – |
| p.Ser324Gly | 2025: **LOF** (double mutant) | Likely pathogenic per authors |
| p.Thr166Met (c.497C>T) | 2017: current −75%, reduced protein. 2020: surface −75.6%. 2025: **no change** | **Conflict**; see below |
| p.Gly47Arg (c.139G>A) | 2017: −46%, not significant. 2025: **no change** | Likely benign per 2025. An affected brother lacks it |
| Intragenic duplication, exons 1–3 | Transcript undetectable in patient fibroblasts | Male with drug-resistant epilepsy; healthy carrier mother |
| p.Thr319Ile (c.956C>T) | Molecular dynamics only | De novo in a 12-year-old girl. The authors call the GOF label "speculative pending electrophysiological validation" |
| p.Ala337Thr (c.1009G>A) | Not found | ClinVar Likely pathogenic; not otherwise described in sources I read |

Sources: PMIDs 29053855, 33328885, 41289009 and 43131849; ClinVar records [1799557](https://www.ncbi.nlm.nih.gov/clinvar/variation/1799557/), 985441, 1799560, 2576557 and 5043168.

**The p.Thr166Met conflict**
- **For pathogenicity:** reduced current and protein (PMID 29053855), and reduced surface expression with slowed IPSC decay ([PMID 33328885](https://pubmed.ncbi.nlm.nih.gov/33328885/)). ClinVar lists it as Pathogenic, but with "no assertion criteria provided".
- **Against:** no functional change in the 2025 assays (BS3 applied). It has 6 gnomAD entries, and the authors note hemizygous carriers for this variant and p.Gly47Arg. They conclude these variants "likely represent benign polymorphisms" (PMID 41289009). The 2017 pedigree also had an unaffected male carrier.
- **Recommendation:** do not use Family 2 as evidence for phenotype frequency.

**Other points**
- **ClinVar counts.** I found 119 single-gene records, of which 2 are pathogenic and 3 likely pathogenic.
- **Juvenile myoclonic epilepsy.** A *GABRA3* variant was listed among candidates in a 10-family exome study ([PMID 39616287](https://pubmed.ncbi.nlm.nih.gov/39616287/)). The abstract gives no variant details, so this is weak evidence.
- **Epigenetics and chromosomal abnormalities.** I found no disease-specific epigenetic data. The only structural lesion found was the intragenic duplication.

## 5. Environmental Information

I found no toxic, lifestyle or infectious contributor. Drug exposure as a possible seizure aggravator is covered in Section 12.

## 6. Mechanism and Pathophysiology

### Ordered causal chain

**Shared start**
1. A germline *GABRA3* variant **alters** the α3 subunit of GABA-A receptors. *(Demonstrated)*

**Branch A: gain of function (severe epilepsy)**

2. The missense change **increases** receptor GABA sensitivity without changing maximal current. *(Demonstrated in vitro, PMID 41289009)*
3. Increased sensitivity **leads to** larger and prolonged inhibitory currents. In *Gabra3*^Q242L/+ layer 2/3 pyramidal neurons, mIPSC amplitude rose 37%, charge transfer 38% and frequency 55%. *(Demonstrated in mouse)*
4. Enhanced inhibition **results in** cortical network hyperexcitability. The outcome is demonstrated in the mouse. The link is **not explained** in the paper.
   - *Inferred by analogy:* in a *Gabrb3* p.Glu77Lys GOF mouse, stronger GABA-A signalling in interneurons collapses feed-forward inhibition onto pyramidal cells ([PMID 42017314](https://pubmed.ncbi.nlm.nih.gov/42017314/)).
5. Hyperexcitability **leads to** early-onset, treatment-resistant seizures. *(Human and mouse association)*
6. Altered α3 signalling during development **contributes to** intellectual disability, language, motor and visual impairment. *(Inferred)*
7. Hemizygous males have only mutant α3, which **results in** greater severity. Heterozygous females have mixed receptor populations and milder but penetrant disease. *(Supported by human and mouse data)*

**Branch B: loss of function (mild neurodevelopmental disorder)**

2. A truncating, hypomorphic or transcript-disrupting variant **reduces** α3 receptor function. *(Shown in vitro for missense variants and in fibroblasts for the duplication; assumed for truncations)*
3. Reduced α3 function **leads to** impaired α3-mediated inhibition. *(Inferred)*
4. Compensation **limits** hyperexcitability. α3-knockout mice show a compensatory gain in reticular thalamic inhibition ([PMID 19380748](https://pubmed.ncbi.nlm.nih.gov/19380748/)). *(Demonstrated in mouse; inferred in humans)*
5. The residual deficit **results in** language delay, behavioural problems and mild-to-moderate intellectual disability in males, rarely with epilepsy. Carrier females are unaffected. *(Human association; intermediate steps unknown)*

### Why the 2017 and 2025 conclusions differ

Niturad et al. measured strongly reduced currents at 1 mM GABA. They also saw increased GABA sensitivity for p.Gln242Leu, p.Tyr474Cys and p.Thr336Met, and judged this effect minor. Johannesen et al. reclassified all three as GOF, basing the call on GABA sensitivity (threshold ΔlogEC50 ≥0.2). They describe LOF as "the only pathogenic mechanism" previously recognised. Trafficking and desensitisation were not evaluated in detail, so a mixed effect remains possible for individual variants.

### Supporting detail

- **Molecular function.** α3 is part of a pentameric GABA-gated chloride channel. Chloride influx hyperpolarises the postsynaptic neuron (UniProt P34903). GO:0004890 (GABA-A receptor activity), GO:0022851 (GABA-gated chloride ion channel activity), GO:1902476 (chloride transmembrane transport).
- **Biological process.** GO:0007214 (gamma-aminobutyric acid signaling pathway), GO:0051932 (synaptic transmission, GABAergic), GO:0060080 (inhibitory postsynaptic potential), GO:0042391 (regulation of membrane potential).
- **Tonic inhibition.** α3 is largely extrasynaptic in the basolateral amygdala, where it carries tonic current ([PMID 22723702](https://pubmed.ncbi.nlm.nih.gov/22723702/)).
- **Kinetics.** α3β3γ2 IPSCs decay more slowly than α1β2γ2 (104.0 vs 23.7 ms) (PMID 33328885).
- **Developmental window.** In mouse, "embryonic cortex expresses mainly α3, α5, β3, and γ2" ([PMID 38894703](https://pubmed.ncbi.nlm.nih.gov/38894703/)). In rat, pronounced embryonic and early postnatal α3 mRNA later declines as α1 rises ([PMID 1331359](https://pubmed.ncbi.nlm.nih.gov/1331359/)). This may help explain early onset, but that is my inference.
- **Craniofacial link.** Unresolved. Niturad et al. note that *Gabrb3*-knockout mice can have cleft palate. A patient with *GABRB3* encephalopathy also had cleft palate ([PMID 31319422](https://pubmed.ncbi.nlm.nih.gov/31319422/)).
- **Metabolic, immune, tissue-injury, omics, single-cell and CRISPR-screen data.** I found none specific to this disease.

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain).
- **Regions with high α3 expression** (PMID 41289009): UBERON:0000956 (cerebral cortex), UBERON:0001876 (amygdala), UBERON:0002421 (hippocampal formation), UBERON:0001897 (dorsal plus ventral thalamus).
- **Thalamic reticular nucleus:** α3 is the only α subunit expressed there in rodents (PMID 29053855). UBERON:0001903 (thalamic reticular nucleus).
- **Visual impairment:** the 2025 authors suggest a link to occipital cortex expression and say it needs study. UBERON:0002021 (occipital lobe).
- **Cell types:** CL:0000598 (pyramidal neuron), with abnormal mIPSCs in the GOF mouse; CL:0000617 (GABAergic neuron), implicated by analogy and by reticular nucleus expression.
- **Subcellular:** GO:0045211 (postsynaptic membrane), GO:1902711 (GABA-A receptor complex), GO:0098982 (GABA-ergic synapse).
- **Secondary involvement:** palate and jaw, spine, and feeding/GI function.
- **Lateralisation:** no consistent pattern. Generalised, multifocal and focal EEG findings are all reported.

## 8. Temporal Development

- **Onset.** GOF overall: median 33 months. GOF males: 4 months. GOF females: 36 months, with a range up to 252 months (21 years) (PMID 41289009).
- **Course.** Chronic. Six of seven GOF males had ongoing daily-to-weekly seizures at ages 4–34 years (PMID 41289009).
- **Late, milder presentation.** The p.Thr319Ile proband had a "late-onset, partially treatment-responsive phenotype" (PMID 43131849).
- **Remission.** Seizure freedom was treatment-associated in a minority. One GOF woman had seizure offset at age 23.
- **Stages and critical periods.** No formal staging or natural-history study was found. A therapeutic window is plausible from α3 developmental expression but untested.

## 9. Inheritance and Population

- **Prevalence, incidence and carrier frequency.** No estimates found. The largest pooled series has 54 individuals from 32 families (PMID 43131849).
- **Inheritance**
  - GOF: HP:0001423 (X-linked dominant inheritance).
  - LOF: HP:0001419 (X-linked recessive inheritance).
  - If one term is needed: HP:0001417 (X-linked inheritance).
- **Origin of variants.** GOF males: 6/7 maternal, 1/7 de novo mosaic. GOF females: 9 de novo, 1 maternal, 3 unknown. LOF male probands: 4 maternal, 1 de novo, 1 unknown (PMID 41289009).
- **Penetrance.** GOF is penetrant "in most/all females", although 2 of 13 GOF females were unaffected carriers, one of them mosaic. LOF was non-penetrant in all 4 mothers tested.
- **X-inactivation.** Blood testing in eight female carriers showed no correlation with affected status. Brain patterns may differ (PMID 29053855).
- **Mosaicism.** A low-level mosaic, unaffected mother matters for recurrence counselling.
- **Sex ratio.** The cohort had 18 males and 25 females. This reflects ascertainment and is not a population ratio.
- **Anticipation, founder effects, consanguinity and ethnic predominance.** No evidence found.

## 10. Diagnostics

**Laboratory and biomarkers.** No biochemical marker was found.

**EEG.** NCIT:C38054 (Electroencephalography).
- Abnormal in all GOF males and in all GOF females with epilepsy (PMID 41289009).
- Patterns include generalised spike-wave and polyspike-wave, background slowing and focal discharges (PMID 29053855).
- HP:0011198 (EEG with generalized epileptiform discharges), HP:0010841 (Multifocal epileptiform discharges).

**MRI.** NCIT:C16809 (Magnetic Resonance Imaging). Findings are non-specific and data are few (PMID 41289009).
- GOF males: two normal, one with HP:0006855 (Cerebellar vermis atrophy).
- GOF females: one normal, one with HP:0002188 (Delayed CNS myelination), one with HP:0033725 (Thin corpus callosum).
- LOF: one abnormal corpus callosum.

**Genetic testing**
- **Guideline.** The National Society of Genetic Counselors states: "Genetic testing is strongly recommended for all individuals with unexplained epilepsy". It places exome/genome sequencing or a panel of more than 25 genes first, followed by chromosomal microarray ([PMID 36281494](https://pubmed.ncbi.nlm.nih.gov/36281494/)). NCIT:C101295 (Whole Exome Sequencing), NCIT:C15709 (Genetic Testing).
- **Copy-number analysis.** Exon-level detection matters. The known duplication was found by high-density array (PMID 29053855).
- **Functional testing.** It determines the expected phenotype, inheritance and counselling. A missense call without functional data cannot reliably be labelled GOF or LOF.
- **Not indicated by current evidence.** Karyotype, mitochondrial DNA and repeat-expansion testing have no specific role for this gene.

**Clinical criteria.** None specific were found.

**Differential diagnosis**
- Other GABA-A receptor encephalopathies. *GABRB3* GOF also gives early onset, severe intellectual disability and hypotonia ([PMID 35383156](https://pubmed.ncbi.nlm.nih.gov/35383156/)). *GABRB1* GOF gives severe early-onset disease ([PMID 40472023](https://pubmed.ncbi.nlm.nih.gov/40472023/)).
- Other X-linked epilepsies, including *CDKL5*, *ARX*, *PCDH19*, *MECP2*, *SLC9A6*, *DCX* and *FLNA* ([PMID 38612920](https://pubmed.ncbi.nlm.nih.gov/38612920/)).
- Phenotype alone does not separate these. Sequencing does.

**Screening.** I found no newborn or population screening programme.

## 11. Outcome and Prognosis

- **Mortality.** One death was reported among 7 GOF males; age and cause were unavailable (PMID 41289009). No survival or life-expectancy estimate exists. HP:0003819 (Death in childhood) should not be assigned from this case.
- **Seizure outcome.** The treatment section describes 3 seizure-free GOF individuals. The statistical comparison lists 6/20 GOF vs 10/10 LOF as seizure-free (P=0.00030), apparently counting people who never had seizures.
- **Disability.** GOF males have the heaviest burden: 5/7 nonverbal, 6/7 with gait impairment, 4/7 with cerebral visual impairment. LOF males had milder disability; none was nonverbal or had severe intellectual disability.
- **Prognostic factors.** GOF class, male sex and mosaicism (likely milder). The severity index separated GOF from LOF with AUC 0.91 (95% CI 0.80–1.0). Small numbers mean "sparse-data bias may occur" (PMID 41289009).
- **Quality-of-life measures.** None found.

## 12. Treatment

**There is no approved or trial-proven GABRA3-specific therapy.** A ClinicalTrials.gov query for "GABRA3" returned zero studies. All data below are uncontrolled observations.

| Treatment | Observation | Evidence |
|---|---|---|
| Cenobamate: NCIT:C174837 (Cenobamate), CHEBI:234112 (Cenobamate) | "remarkable response" in 2 related GOF individuals (9a, 9b): tonic-clonic remission and fewer myoclonic seizures over 2 years | PMID 41289009, n=2 |
| Levetiracetam: NCIT:C47581 (Levetiracetam), CHEBI:6437 (levetiracetam) | Seizure freedom in 1 mosaic GOF male and 1 LOF male | PMID 41289009 |
| Lamotrigine: NCIT:C38703 (Lamotrigine), CHEBI:6367 (lamotrigine) | Good response in 1 GOF female; worsening or severe side effects in others | PMID 41289009 |
| Carbamazepine, valproate, gabapentin, lacosamide, phenobarbital | Associated with "either seizure worsening or severe side effects" in some | PMID 41289009 |
| Cannabidiol: NCIT:C118452 (Cannabidiol), CHEBI:69478 (cannabidiol) | "minimal effect", n=2 | PMID 41289009 |
| Ketogenic diet: NCIT:C173168 (Ketogenic Diet) | Initial benefit not maintained in 1; none in 1 | PMID 41289009 |
| Vagus nerve stimulation | Used in 1 girl with p.Tyr474Cys; outcome not stated | PMID 29053855 |
| Midazolam: CHEBI:6931 (midazolam) | Normalised IPSC decay for p.Thr336Met in vitro only | PMID 33328885 |

The text of PMID 41289009 is internally inconsistent about which drug controlled seizures in the second seizure-free female. Check the supplement.

**Vigabatrin caution (extrapolated from related genes).** CHEBI:63638 (vigabatrin).
- *GABRB3* GOF variants were linked to vigabatrin hypersensitivity ([PMID 33585817](https://pubmed.ncbi.nlm.nih.gov/33585817/)).
- Vigabatrin caused serious side effects in *GABRB1* GOF patients (PMID 40472023).
- It worsened discharges in a *Gabrb3* GOF mouse (PMID 42017314).
- I found no published *GABRA3*-specific vigabatrin outcome. One Family 1 male with p.Gln242Leu received it, but no response was recorded (PMID 29053855).
- This matters because GOF boys often present with epileptic spasms, for which vigabatrin is commonly considered.

**Genotype-guided approach.** The 2025 authors propose that sodium-channel blockers "could offer clinical benefit to some individuals" with GOF. This is a hypothesis, and the mixed lamotrigine, carbamazepine and lacosamide outcomes argue against assuming it. For LOF, no targeted treatment evidence was found.

**Supportive care.** No GABRA3-specific studies were found. Needs implied by the phenotype include speech, motor, feeding, visual and orthopaedic support. NCIT:C159273 (Speech Language Therapy), NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), NCIT:C159269 (Special Education).

**Gene, cell, RNA-based and immune therapies.** I found none for this disease.

## 13. Prevention

- **Primary prevention.** Not available beyond reproductive options. Immunisation, lifestyle and environmental measures are not relevant to cause.
- **Genetic counselling.** NCIT:C15240 (Genetic Counseling). Advice should depend on functional class:
  - *GOF:* a carrier mother has a 50% chance of transmission per pregnancy (standard X-linked expectation). Sons are likely to be severely affected and daughters variably affected.
  - *LOF:* sons who inherit the variant are at risk, and daughters are expected to be unaffected carriers.
  - *Apparently de novo cases:* consider maternal mosaicism, which has been observed.
- **Cascade testing.** Offer maternal and at-risk relative testing once a variant is classified. Mildly affected mothers can have severely affected sons (PMID 29053855).
- **Prenatal and preimplantation testing.** Technically possible for a known familial variant; I found no GABRA3-specific guidance.
- **Secondary and tertiary prevention.** By inference from Section 3, monitor for spasms in GOF infants, and for scoliosis, feeding and vision problems. No published surveillance protocol exists.

## 14. Other Species and Natural Disease

- **Natural disease.** No *GABRA3* entry was seen in OMIA's gene listing. This is inferred from alphabetical position, not a filtered search.
- **Orthologue.** Mouse *Gabra3*, NCBI Gene 14396, MGI:95615, X-linked, NCBITaxon:10090 (Mus musculus) ([MGI](https://www.informatics.jax.org/marker/MGI:95615)).
- **Conservation.** Gln242 is conserved in human, mouse, rat, cow and *Xenopus* α3 (PMID 29053855).
- **Zoonotic transmission.** Not applicable.

## 15. Model Organisms

| Model | Findings | Relevance |
|---|---|---|
| ***Gabra3*^Q242L/+ knock-in mouse** (CRISPR; C57Bl/6J and 6N) | Spontaneous seizures from 5 months, PTZ susceptibility, higher ECoG spike frequency, early death, larger mIPSCs. No viable hemizygous males (PMID 41289009) | Best model of GOF disease. Males cannot be studied; open-field locomotion was unchanged |
| ***Gabra3* knockout mouse** | No absence-seizure or temporal lobe epilepsy phenotype; loss "extensively compensated for" ([PMID 18485607](https://pubmed.ncbi.nlm.nih.gov/18485607/)). Induced absence seizures reduced (PMID 19380748) | Consistent with rare epilepsy in human LOF |
| ***Gabra3* knockout, behaviour** | Reduced prepulse inhibition, normalised by haloperidol ([PMID 16284244](https://pubmed.ncbi.nlm.nih.gov/16284244/)). MGI also lists hyperactivity | Possible parallel to LOF behavioural features (my inference) |
| ***Gabra3*-null, synaptic anatomy** | Reticular thalamic neurons lacked postsynaptic GABA-A receptors; gephyrin clustering disrupted ([PMID 16987218](https://pubmed.ncbi.nlm.nih.gov/16987218/)) | Circuit-level study of LOF |
| **α3 benzodiazepine-site mutant mouse** | Loss of endogenous endozepine potentiation in the reticular nucleus ([PMID 23727119](https://pubmed.ncbi.nlm.nih.gov/23727119/)); more spike-wave discharges per Niturad's summary | α3 allosteric modulation, not a disease allele |
| ***Xenopus laevis* oocytes**, NCBITaxon:8355 (Xenopus laevis) | GABA response and sensitivity of variants (PMID 29053855) | Classifies variants; does not model networks |
| **HEK293–neuron co-culture** | All four variants tested reduced surface expression; three altered IPSC decay (PMID 33328885) | Synaptic kinetics |

I found no patient iPSC, organoid, zebrafish *gabra3* or invertebrate disease model.

## Gaps and Items to Verify

1. **Per-variant clinical data.** Retrieve Table 1 and the [supplement](https://doi.org/10.1172/JCI189830DS1) of PMID 41289009. These should name the four truncating variants, which I could not obtain.
2. **Inconsistencies in PMID 41289009 as read.** The text says 12 functionally altered missense variants, but 13 are listed. The female inheritance denominator is 11 in one comparison and 13 elsewhere.
3. **Inconsistencies in PMID 29053855.** The abstract says currents fell significantly "for all mutants", but the Results show p.Gly47Arg was not significant. In Family 2, the text gives generalised tonic-clonic seizures for two brothers while Table 1 lists absence seizures.
4. **Zhou 2026.** GOF/LOF counts are absent from the abstract, so the full text is needed.
5. **Missing evidence.** There are no prevalence, survival, quality-of-life or controlled treatment data.
6. **Databases not read.** The OMIM entry and PanelApp Australia page were blocked; Orphanet, ICD and MeSH were not queried directly.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 22 |
| On topic | 10 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1172/JCI189830` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1172/JCI189830DS1` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:43131849` *(abstract only)*: "GABRA3-related neurodevelopmental disorders"
  - Text part not found as substring: 'GABRA3-related neurodevelopmental disorders' (note: only abstract available for PMID:43131849, full text may contain this excerpt)
- `PMID:41289009` *(abstract only)*: "likely represent benign polymorphisms"
  - Text part not found as substring: 'likely represent benign polymorphisms' (note: only abstract available for PMID:41289009, full text may contain this excerpt)
- `PMID:41289009` *(abstract only)*: "sparse-data bias may occur"
  - Text part not found as substring: 'sparse-data bias may occur' (note: only abstract available for PMID:41289009, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:1331359` (3 mentions) - The distribution of thirteen GABAA receptor subunit mRNAs in the rat brain. III. Embryonic and postnatal development.
  - shared terms: gene, receptor

Weighed against this report's own most characteristic terms: `gof`, `lof`, `found`, `male`, `variant`, `seizure`, `phenotype`, `female`, `disease`, `epilepsy`, `gabra3`, `mouse`, `x-linked`, `individual`, `affected`, `severe`, `niturad`, `current`, `gene`, `receptor`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 85 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 73 |
| Terms named correctly | 73 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:301091` (1 mention)
- `MGI:95615` (3 mentions)

82 of 85 terms resolved to a current term; the rest could not be looked up either way.