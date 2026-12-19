---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T22:52:27.600149'
end_time: '2026-12-02T22:58:20.529565'
duration_seconds: 352.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Diencephalic-Mesencephalic Junction Dysplasia Syndrome 1
  mondo_id: MONDO:0009625
  category: Mendelian
  causal_genes: PCDH12
  omim_id: OMIM:251280
  synonyms: microcephaly with spastic quadriplegia; DMJDS1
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
  web_search_requests: 13
  num_turns: 19
  total_cost_usd: 1.1633844650000003
  session_id: 35e6dfd1-0a73-4b68-8367-7b03f579a99a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 24
  assistant_text_blocks: 4
citation_count: 17
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 26
  on_topic: 12
  off_topic: 1
  off_topic_references:
  - PMID:9651350
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009625
    reported_labels:
    - MONDO
    ontology_label: diencephalic-mesencephalic junction dysplasia syndrome 1
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Diencephalic-Mesencephalic Junction Dysplasia Syndrome 1
- **MONDO ID:** MONDO:0009625 (if available)
- **Causal gene(s):** PCDH12
- **OMIM:** OMIM:251280
- **Synonyms:** microcephaly with spastic quadriplegia; DMJDS1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Diencephalic-Mesencephalic Junction Dysplasia Syndrome 1** covering all of the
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


## Output

I'm fetching PubMed records and abstracts for PCDH12. In parallel I'm searching the disease databases.

I retrieved all 60 PubMed hits, but I could not return the full verbatim abstracts. The abstract text comes from a non-preapproved source, which limits me to short quotes (125 characters or fewer). Below are the complete list and a faithful summary of each relevant abstract.

**Search results**
- The PubMed results page shows one page only ("Page 1 of 1"), so there is no page 2. It reports 60 results, matching the esearch Count of 60.
- Several hits are not PCDH12 papers. They matched on full text or a related gene, such as the adiposity GWAS, the pika lung study, and the breast and renal cancer papers.
- The esummary response was truncated. Metadata for the middle of the list (roughly PMID 39472987 through 21173574) came from a model-extracted summary rather than raw XML. Verify those rows before citing them.

**All 60 PMIDs (first author, year, journal, title)**
1. 43117475, Sullivan M, 2026, Hum Genet, "A multi-ancestry whole genome sequencing study to identify and prioritize loci for adiposity."
2. 42963852, Yoganathan S, 2026, Neurol India, "Clinical and Neuroimaging Findings in Children with Pathogenic Variants in PCDH12 Gene: Report of Four Cases from South India."
3. 42609020, Kang EJ, 2026, J Mass Spectrom, "Discovery of Breast Cancer Diagnostic Markers Using Lipase-Based Plasma Proteomics of Lipid-Bound Proteins."
4. 42510870, Zhang L, 2026, Genes (Basel), "Integrated Bioinformatics and Machine Learning Analysis Identifies Inflammation-Related Biomarkers and Immune Infiltration Patterns in Atherosclerosis."
5. 42168247, Mahapatra A, 2026, Sci Rep, "Placental dysfunction reflects endocrine impairment and trophoblast alterations in polycystic ovarian syndrome."
6. 42087735, Xuan X, 2026, Zhonghua Yi Xue Yi Chuan Xue Za Zhi (Chinese), "Clinical and genetic characterization of two Chinese children with Diencephalo-mesencephalic junction dysplasia syndrome type 1..."
7. 41867234, Rakotomamonjy J, 2026, medRxiv (preprint), "Novel PCDH12 pathogenic missense variants cause neurodevelopmental disorders with ocular malformation."
8. 41838748, Podinic T, 2026, PLoS One, "Prenatal cannabis smoke exposure alters placental development in a murine model of pregnancy."
9. 41503647, Fan JC, 2025, Zhongguo Yi Xue Ke Xue Yuan Xue Bao, "Proteomics-Based Analysis of Clinical Significance of Roundabout Guidance Receptor 4 and Protocadherin 12 in ... Colorectal Cancer."
10. 41351492, Chen J, 2025, FASEB J, "Integrative Analysis of Endothelial Cell Senescence-Related Genes in Idiopathic Pulmonary Fibrosis."
11. 41202168, Bordbar DD, 2025, Retin Cases Brief Rep, "Severe Exudative Vitreoretinopathy Secondary to Homozygous PCDH12 Mutations."
12. 40458123, Girardet L, 2025, Front Cell Dev Biol, "Nodal and cripto-1: distinct functions regulate trophoblast specification in mouse pregnancy."
13. 40158021, Wang H, 2025, Sci Rep, "Characteristics of cell adhesion molecules expression and environmental adaptation in yak lung tissue."
14. 40073205, Gowda VK, 2025, Clin Dysmorphol, "Clinical and neuroimaging variability in two siblings with a novel PCDH12 variant: a case report."
15. 40070840, Chen H, 2025, Front Immunol, "Identification of lipid metabolism related immune markers in atherosclerosis through machine learning and experimental analysis."
16. 39634339, Kong AM, 2024, Biochem Biophys Rep, "NOS3 regulates angiogenic potential of human induced pluripotent stem cell-derived endothelial cells."
17. 39472987, Jiang Y, 2024, J Transl Med, "Exploring potential therapeutic targets for asthma: a proteome-wide Mendelian randomization analysis."
18. 39119454, Ürel-Demir G, 2024, Mol Syndromol, "Many Faces of Diencephalic-Mesencephalic Junction Dysplasia Syndrome with GSX2 and PCDH12 Variants."
19. 38065896, Sun J, 2023, Medicine (Baltimore), "A pan-cancer analysis of TNFAIP8L1 in human tumors."
20. 37536661, Youn EY, 2023, Can J Ophthalmol, "Asynchronous presentation and evolution of homozygous PCDH12 variant-induced exudative retinopathy in two siblings."
21. 37480564, Rakotomamonjy J, 2023, Cell Rep, "PCDH12 loss results in premature neuronal differentiation and impeded migration in a cortical organoid model."
22. 36711630, Rakotomamonjy J, 2023, bioRxiv (preprint), "Impaired migration and premature differentiation underlie the neurological phenotype associated with PCDH12 loss of function."
23. 35953532, Liu R, 2022, Sci Rep, "Pivotal models and biomarkers related to the prognosis of breast cancer based on the immune cell interaction network."
24. 34998686, Aggarwal S, 2022, Eur J Paediatr Neurol, "Expanding spectrum of PCDH12 related phenotype begs exploration of multipronged pathomechanisms."
25. 34929393, Accogli A, 2022, Eur J Med Genet, "PCDH12 variants are associated with basal ganglia anomalies and exudative vitreoretinopathy."
26. 34861554, Zhang XZ, 2022, Comp Biochem Physiol Part D, "Lung transcriptome analysis for the identification of genes involved in the hypoxic adaptation of plateau pika..."
27. 34773825, Fazeli W, 2022, Eur J Paediatr Neurol, "The phenotypic spectrum of PCDH12 associated disorders - Five new cases and review of the literature."
28. 34482483, Ye Y, 2021, Breast Cancer Res Treat, "A CTL/M2 macrophage-related four-gene signature predicting metastasis-free survival in triple-negative breast cancer..."
29. 34146583, Adelson RP, 2021, Microvasc Res, "Morphological characterization of Etv2 vascular explants using fractal analysis and atomic force microscopy."
30. 33779885, Ruter DL, 2021, Angiogenesis, "SMAD6 transduces endothelial cell flow responses required for blood vessel homeostasis."
31. 33527719, Mattioli F, 2021, Am J Med Genet A, "Ophthalmic phenotypes associated with biallelic loss-of-function PCDH12 variants."
32. 32234460, Xing Y, 2020, J Invest Dermatol, "Molecular Signature of Pruriceptive MrgprA3+ Neurons."
33. 32188578, Liu L, 2020, Exp Cell Res, "Amphiregulin promotes cardiac fibrosis post myocardial infarction by inducing the endothelial-mesenchymal transition..." (flagged as retracted)
34. 32004932, Connor KL, 2020, J Nutr Biochem, "Maternal malnutrition impacts placental morphology and transporter expression: an origin for poor offspring growth."
35. 31995749, Piao W, 2020, Cell Rep, "Regulatory T Cells Condition Lymphatic Endothelia for Enhanced Transendothelial Migration."
36. 31948514, Feng X, 2020, Oncol Res, "Correlating Transcriptional Networks to Papillary Renal Cell Carcinoma Survival: A Large-Scale Coexpression Analysis and Clinical Validation."
37. 30771304, Sharma A, 2019, Dev Biol, "miR-126 regulates glycogen trophoblast proliferation and DNA methylation in the murine placenta."
38. 30459466, Vineeth VS, 2019, J Hum Genet, "Homozygous PCDH12 variants result in phenotype of cerebellar ataxia, dystonia, retinopathy, and dysmorphism."
39. 30178464, Guemez-Gamboa A, 2018, Ann Neurol, "Loss of Protocadherin-12 Leads to Diencephalic-Mesencephalic Junction Dysplasia Syndrome."
40. 29904113, Dos Santos-Junior EF, 2018, J Hum Genet, "A commentary on a case of new PCDH12 gene variants presented as dyskinetic cerebral palsy with epilepsy."
41. 29556033, Suzuki-Muromoto S, 2018, J Hum Genet, "A case of new PCDH12 gene variants presented as dyskinetic cerebral palsy with epilepsy."
42. 29064472, Lencer R, 2017, Transl Psychiatry, "Genome-wide association studies of smooth pursuit and antisaccade eye movements in psychotic disorders: findings from the B-SNIP study."
43. 28804758, Nicolas G, 2017, Neurol Genet, "Brain calcifications and PCDH12 variants."
44. 27164683, Aran A, 2016, Neurology, "Loss of function of PCDH12 underlies recessive microcephaly mimicking intrauterine infection."
45. 27018791, Gonzalez PN, 2016, PLoS One, "Chronic Protein Restriction in Mice Impacts Placental Function and Maternal Body Weight before Fetal Growth."
46. 23896029, O'Connell BA, 2013, Placenta, "Treatment of pregnant spiny mice at mid gestation with a synthetic glucocorticoid has sex-dependent effects on placental glycogen stores."
47. 23277015, Gao H, 2013, Front Biosci (Elite Ed), "Gestational protein restriction affects trophoblast differentiation."
48. 22765916, Redies C, 2012, Brain Res, "Cadherins and neuropsychiatric disorders."
49. 22205043, Philibert C, 2012, Pathol Biol (Paris), "Protocadherin-12 deficiency leads to modifications in the structure and function of arteries in mice."
50. 21573496, Wang JF, 2011, Oncol Rep, "CDH12 promotes the invasion of salivary adenoid cystic carcinoma."
51. 21402705, Bouillot S, 2011, J Biol Chem, "Protocadherin-12 cleavage is a regulated process mediated by ADAM10 protein: evidence of shedding up-regulation in pre-eclampsia."
52. 21173574, Kim SY, 2011, Cell Adh Migr, "Non-clustered protocadherin."
53. 19054571, Gregório SP, 2009, Psychiatry Res, "Polymorphisms in genes involved in neurodevelopment may be associated with altered brain morphology in schizophrenia: preliminary evidence."
54. 18477666, Rampon C, 2008, Physiol Genomics, "Protocadherin 12 deficiency alters morphogenesis and transcriptional profile of the placenta."
55. 18096689, Turowski P, 2008, J Cell Sci, "Phosphorylation of vascular endothelial cadherin controls lymphocyte emigration."
56. 16269175, Bouillot S, 2006, Placenta, "Tracing the glycogen cells with protocadherin 12 during mouse placenta development."
57. 15541725, Rampon C, 2005, Exp Cell Res, "Protocadherin 12 (VE-cadherin 2) is expressed in endothelial, trophoblast, and mesangial cells."
58. 11063261, Ludwig D, 2000, Mamm Genome, "cDNA cloning, chromosomal mapping, and expression analysis of human VE-Cadherin-2."
59. 10716726, Wu Q, 2000, Proc Natl Acad Sci USA, "Large exons encoding multiple ectodomains are a characteristic feature of protocadherin genes."
60. 9651350, Telo' P, 1998, J Biol Chem, "Identification of a novel cadherin (vascular endothelial cadherin-2) located at intercellular junctions in endothelial cells."

**Abstract summaries: human disease (PCDH12 variants, DMJDS, microcephaly, calcification, CP, retina)**
- **42963852** (Yoganathan, 2026): Four South Indian children with biallelic PCDH12 variants. Features were microcephaly, spasticity, dystonia, and ataxia, with early seizures in three. MRI showed DMJD and a thin corpus callosum, and no brain calcification was observed.
- **42087735** (Xuan, 2026, Chinese): Two children with microcephaly and developmental delay had compound heterozygous PCDH12 variants, two of them novel, and were diagnosed with DMJDS1. A literature review found 44 reported DMJDS1 cases with 19 distinct variants.
- **41867234** (Rakotomamonjy, 2026, medRxiv preprint): Three individuals from two families had compound heterozygous non-truncating missense variants. The extracellular variants reduced homophilic adhesion and PCDH19 stability.
- **41202168** (Bordbar, 2025): A 14-year-old with homozygous loss-of-function PCDH12 variants had severe exudative vitreoretinopathy, treated with laser. The authors suggest PCDH12 testing for undiagnosed FEVR.
- **40073205** (Gowda, 2025): Two siblings with a novel PCDH12 variant. No abstract in the PubMed record.
- **39119454** (Ürel-Demir, 2024): A GSX2 family and two siblings with a PCDH12 variant. The PCDH12 siblings had a milder, cerebral-palsy-like phenotype.
- **37536661** (Youn, 2023): Letter on two siblings with exudative retinopathy. No abstract in the PubMed record.
- **37480564** (Rakotomamonjy, 2023, Cell Rep): PCDH12 loss impaired cerebral organoid development, with reduced proliferation and disrupted lamination. Neural progenitors exited the cell cycle early, and PCDH12 regulated neuronal migration.
- **36711630** (Rakotomamonjy, 2023, bioRxiv preprint): Preprint of the same organoid work.
- **34998686** (Aggarwal, 2022): Commentary. No abstract in the PubMed record.
- **34929393** (Accogli, 2022): Two sisters with a homozygous frameshift had DMJD, dysmorphic basal ganglia, and cerebellar vermis hypoplasia. The older sister had progressive exudative vitreoretinopathy.
- **34773825** (Fazeli, 2022): Five cases from three families with novel truncating variants. Findings included epilepsy after infancy and transient regression, and elevated interferon scores in two children.
- **33527719** (Mattioli, 2021): One homozygous frameshift patient had DMJDS1 features plus exudative vitreoretinopathy. The authors argue ophthalmic findings are part of the PCDH12 loss-of-function phenotype.
- **30459466** (Vineeth, 2019): A consanguineous Indian sib pair with a homozygous nonsense variant had dysmorphism, ataxia, dystonia, and exudative retinopathy. Transcript levels were reduced over 90%, consistent with nonsense-mediated decay.
- **30178464** (Guemez-Gamboa, 2018, Ann Neurol): Eight DMJD families with biallelic PCDH12 variants showed progressive microcephaly, epilepsy, brainstem malformation, and punctate calcifications. Patient-derived cells lacked PCDH12 and had impaired neurite outgrowth.
- **29904113** (Dos Santos-Junior, 2018): Commentary on 29556033. No abstract in the PubMed record.
- **29556033** (Suzuki-Muromoto, 2018): A Japanese patient with compound heterozygous truncating variants had dyskinetic cerebral palsy, severe intellectual disability, and multifocal epilepsy. Unlike earlier reports, there was no midbrain dysplasia or microcephaly.
- **28804758** (Nicolas, 2017): A homozygous nonsense variant in a child with perithalamic calcifications. Screening of 79 patients with brain calcification found no truncating variants and three rare heterozygous missense variants without segregation data.
- **27164683** (Aran, 2016, Neurology): Ten patients from four consanguineous families had PCDH12 p.R839X, with in utero brain foci, microcephaly, and seizures. The mutation reduced transcript expression by 84%.

**Abstract summaries: Pcdh12 knockout mice, vascular, placenta, VE-cadherin-like, glycogen trophoblast**
- **42168247** (Mahapatra, 2026): Letrozole-induced PCOS rat model. Placentas had a smaller labyrinth zone, and Pcdh12 was among the dysregulated trophoblast genes.
- **41838748** (Podinic, 2026): Mouse cannabis smoke exposure. Placentas were smaller with a reduced junctional zone, and Pcdh12 was significantly downregulated.
- **40458123** (Girardet, 2025): Trophoblast-specific Nodal or Cripto-1 deletion. Cripto-1 loss reduced spongiotrophoblasts without affecting Pcdh12-positive glycogen cells.
- **39634339** (Kong, 2024): Compares iPSC-derived and primary endothelial cells in tubulogenesis. PCDH12 appears only as an endothelial marker gene, and NOS3 activation enhanced tubulogenesis.
- **34146583** (Adelson, 2021): Etv2 overexpression improved vascular branching and stability in HUVEC explants. The abstract does not mention PCDH12, so it was a search hit only.
- **33779885** (Ruter, 2021): SMAD6 is needed for flow-mediated endothelial alignment, and PCDH12 is upregulated by SMAD6 and required for that alignment.
- **32004932** (Connor, 2020): Undernourished or high-fat-fed mouse placentas showed altered glycogen-cell markers, with Pcdh12 lower in high-fat versus undernourished.
- **30771304** (Sharma, 2019): miR-126-null placentas showed junctional zone hyperplasia, with Pcdh12 among dysregulated glycogen trophoblast genes.
- **27018791** (Gonzalez, 2016): Low-protein diet in mice reduced the junctional zone, including Pcdh12, a glycogen trophoblast marker.
- **23896029** (O'Connell, 2013): Spiny mouse glucocorticoid exposure had sex-dependent effects on placental glycogen. PCDH12 was among the glycogen-cell genes examined.
- **23277015** (Gao, 2013): Rat protein restriction impaired trophoblast differentiation. Pcdh12 was not changed in the junctional zone.
- **22205043** (Philibert, 2012): Pcdh12-deficient mice had altered arterial structure and mechanics, with a mild blood pressure reduction.
- **21402705** (Bouillot, 2011): PCDH12 is shed by ADAM10 and cleaved by gamma-secretase. Circulating PCDH12 was higher in women who later developed pre-eclampsia.
- **18477666** (Rampon, 2008): Pcdh12-deficient mice had smaller placentas, defective layer segregation, and reduced labyrinth vascularization. About 2,289 genes changed in the placenta.
- **18096689** (Turowski, 2008): Tyrosine phosphorylation of VE-cadherin (not PCDH12) is needed for lymphocyte transmigration.
- **16269175** (Bouillot, 2006): Glycogen cells arise from the ectoplacental cone by E7.5, accumulate glycogen from E10.5, and invade the decidua.
- **15541725** (Rampon, 2005): PCDH12 is expressed in vasculogenic endothelium, glycogen trophoblasts, and mesangial cells. Knockout mice showed no obvious histomorphological defects.
- **11063261** (Ludwig, 2000): Cloned human VE-cad-2 (PCDH12 synonym), mapped it to 5q31, and showed expression in highly vascularized tissues.
- **9651350** (Telo', 1998): Identified VE-cadherin-2 at endothelial junctions. It did not modify paracellular permeability.

**Not summarized**
- Abstracts for PMIDs in the "not relevant" group (for example 43117475, 41503647, 35953532) were not summarized. Tell me if you want any of them.
- I did not fetch the full text or any other linked pages.

I can give exact quotes of up to 125 characters for any specific sentence you need, or you can run the efetch URL yourself for the full text.

The Guemez-Gamboa full-text page could not be read, so part of the requested Guemez-Gamboa detail is not available. The quotes below are exact text from the PubMed abstracts fetched earlier, each 125 characters or fewer.

**Exact quotes from abstracts (2–3 per PMID)**

- **27164683** (Aran, 2016)
  - "Ten patients from 4 consanguineous Palestinian families manifested in utero with hyperechogenic brain foci"
  - "The mutation reduces transcript expression by 84% (p < 2.4 × 10−13)."
  - "PCDH12 is a vascular endothelial protocadherin that promotes cellular adhesion."
- **30178464** (Guemez-Gamboa, 2018)
  - "All patients showed biallelic mutations in the nonclustered protocadherin-12 (PCDH12) gene."
  - "Brain imaging showed brainstem malformations and with frequent thinned corpus callosum with punctate brain calcifications"
  - "These cells showed lack of PCDH12 expression and impaired neurite outgrowth."
- **28804758** (Nicolas, 2017)
  - "We identified brain calcifications in subcortical and perithalamic regions in the patient"
  - "In patients with PFBC or BCUC, we found no protein-truncating variant"
  - "Brain calcifications should be added to the phenotypic spectrum associated with PCDH12 biallelic loss of function"
- **29556033** (Suzuki-Muromoto, 2018)
  - "Here we report a Japanese patient with new compound heterozygous truncating variants in the PCDH12 gene."
  - "the present patient showed no midbrain-hypothalamus dysplasia or congenital/postnatal microcephaly"
  - "To understand phenotypic spectrum associated with PCDH12 variants, more reports are needed."
- **30459466** (Vineeth, 2019)
  - "We report on a sib pair of Indian origin born of a consanguineous parentage with a novel phenotype"
  - "cDNA studies showed >90% reduction in transcript levels in both patients"
- **33527719** (Mattioli, 2021)
  - "This case and previously published DMJDS1 patients presenting with nonspecific visual impairments and ophthalmic disorders"
  - "ophthalmic alterations are an integral part of clinical features associated with PCDH12 loss-of-function."
- **34929393** (Accogli, 2022)
  - "In addition to the typical diencephalic-mesencephalic junction dysplasia, brain MRI showed dysmorphic basal ganglia"
  - "The oldest sister developed profound and progressive monocular visual loss"
  - "our report expands the clinical (brain and ocular) spectrum of PCDH12-related disorders"
- **34773825** (Fazeli, 2022)
  - "To date, only 15 families have been reported with PCDH12 associated disease."
  - "Here we report novel clinical features such as onset of epilepsy after infancy"
  - "we show an elevated interferon score in two pediatric patients"
- **37480564** (Rakotomamonjy, 2023, Cell Rep)
  - "PCDH12 loss severely impairs cerebral organoid development, with reduced proliferative areas"
  - "neural progenitor cells lacking PCDH12 prematurely exit the cell cycle and differentiate earlier"
  - "Our results demonstrate a critical involvement of PCDH12 in cortical organoid development"
- **18477666** (Rampon, 2008)
  - "We observed defects in placental layer segregation and a decreased vascularization of the labyrinth"
  - "The mice were alive and fertile; however, placental and embryonic sizes were reduced compared with wild-type mice."
  - "Our data show that loss of PCDH12 leads to morphological alterations of the placenta"
- **21402705** (Bouillot, 2011)
  - "PCDH12 is subsequently cleaved by the γ-secretase complex"
  - "we observed an increase in circulating PCDH12 in pregnant women who later developed a pre-eclampsia"
  - "The shedding mechanism depends on ADAM10 and results in reduced cellular adhesion in a cell migration assay."
- **22205043** (Philibert, 2012)
  - "mice deficient for PCDH12 exhibited developmental growth retardation owing to placenta defects"
  - "Moreover, the PCDH12(-/-) mice exhibited a mild reduction of blood pressure"
  - "deficiency in one specific interendothelial junction component leads to significant changes"
- **15541725** (Rampon, 2005)
  - "PCDH12 immunoreactivity was variable and dependent upon the vascular bed."
  - "PCDH12 is the first specific marker for both glycogen-rich trophoblasts and mesangial cells."
  - "They did not display any obvious histomorphological defects."
- **42087735** (Xuan, 2026, Chinese; English abstract)
  - "Compound heterozygous variants in the PCDH12 gene are likely the genetic cause of microcephaly"
  - "WES identified compound heterozygous PCDH12 variants"
  - "A review of 12 published articles identified 44 reported DMJDS1 cases"
- **42963852** (Yoganathan, 2026)
  - "Neuroimaging in our patients revealed diencephalic-mesencephalic junction dysplasia (DMJD)"
  - "Three of our patients exhibited early-onset seizures from infancy with variable semiology."
  - "Brain calcification was not observed in our patients."
- **39119454** (Ürel-Demir, 2024)
  - "two siblings with a PCDH12 variant exhibiting a less severe phenotype"
  - "The siblings with a PCDH12 variant were positioned at the milder end of the phenotypic spectrum."
  - "Although both exhibited a clinical phenotype resembling cerebral palsy"

**PMC6510237 (Guemez-Gamboa 2018 full text): not retrieved**

The PMC page returned a browser-verification (reCAPTCHA) interstitial (HTTP 200, 176 characters), not the article. That is a permanent block for this fetch, so retrying the same URL would fail the same way. I did not try variants. The abstract (PMID 30178464) is the only source I have. It reports eight DMJD families with biallelic PCDH12 mutations, progressive microcephaly, epilepsy, brainstem malformation, and punctate calcifications. It does not give per-family origin, cDNA/protein variants, or survival data.

**PMC4887125 (Aran 2016 full text): what the verbatim text gives**

The first 39,942 characters were verbatim. The rest was a model-extracted summary. A summary claim of "6 affected individuals in 4 families" conflicts with the verbatim abstract ("Ten patients"), so I have not used it. Table 1, which holds the per-patient clinical data, was not in the text I could read.

- **Origin:** "Four consanguineous families of Palestinian origin" from the same town of about 7,000 residents.
- **Variant:** c.2515C>T, p.R839X, chr5:141334902 G>A (hg19; NM_016580, NP_057664). It is a nonsense change at codon 839 of the 1,184-amino-acid protein.
- **Zygosity:** Homozygous in all affected individuals, per the Figure 1 legend.
- **Carrier frequency:** One heterozygote in 60,684 people (121,368 alleles) in ExAC, giving an allele frequency below 0.00001. In the family's hometown, 3 of 83 unrelated healthy people carried it (0.018, or 3/166 alleles). No homozygotes were found there. It was absent from 200 Muslim Arab controls from other locations.
- **Transcript:** The abstract reports an 84% reduction in expression. The text gives a TA-cloning ratio of "14:88" (mutant to wild-type). I can't confirm the direction of that ratio from the text.

Per family, from the verbatim text:
- **Family A:** Index patient IV-1 had low birthweight, congenital microcephaly, and perithalamic hyperechogenic foci. CMV PCR and Toxoplasma serology were negative. Refractory seizures began at 3 weeks. Examination showed axial hypotonia, peripheral dystonia, severe visual impairment, and profound developmental disability. MRI showed a dysplastic, elongated midbrain. She died unexpectedly during sleep at age 3 years, and the parents declined autopsy. Her fetal sibling IV-2 had prenatal microcephaly and hyperechogenic foci, and the pregnancy was terminated.
- **Family B:** III-1 had symmetric IUGR, periventricular hyperechogenicity, and seizures from day 4 that evolved to infantile spasms by 8 months. She had severe microcephaly, visual impairment, dystonia, and profound developmental disability. MRI showed midbrain-hypothalamus dysplasia. Fetus III-5 had cranial hyperechogenic foci and was terminated. Its placenta was small, with vascular ectasia.
- **Family C:** Taken from a previous report. The only survivor, III-2, was 26 years old at writing. Her four older siblings died at ages 9, 3, 12, and 6 from pulmonary aspiration. No DNA was available from the deceased children. Features were microcephaly, neonatal-onset refractory epilepsy, severe visual impairment, and profound developmental disability.
- **Family D:** IV-2 was referred in pregnancy with perithalamic hyperechogenic foci and IUGR. Microcephaly progressed to -4.7 SD, and fetal MRI showed the same midbrain-hypothalamus dysplasia. The pregnancy was terminated, and the placenta was small (5th percentile).

Not available from the text I could read: seizure frequencies, calcification status across patients, the butterfly sign, and ages for every individual. Those are in Table 1, which I did not get.

# Diencephalic-Mesencephalic Junction Dysplasia Syndrome 1 (DMJDS1; MONDO:0009625; OMIM 251280), caused by biallelic loss of *PCDH12*

## How this report was produced and how far it can be trusted

- **Causal gene.** This report covers DMJDS1, which is caused by biallelic loss-of-function variants in ***PCDH12*** (protocadherin 12). The gene has the aliases VE-cadherin-2, VECAD2 and DMJDS1, and the identifiers HGNC:8657, NCBI Gene 51294, MIM 605622 and ENSG00000113555. It sits at 5q31.3 ([NCBI Gene 51294](https://www.ncbi.nlm.nih.gov/gene/51294); [Atlas of Genetics and Cytogenetics in Oncology and Haematology](https://atlasgeneticsoncology.org/gene/71696/pcdh12-(protocadherin-12))).
- **A related disease that is not covered.** DMJDS2 (OMIM 618646) is caused by *GSX2* and is a separate entry. It is excluded here except when it comes up in the differential diagnosis.
- **Where the content comes from.** The material was gathered on 2 December 2026, mainly from PubMed abstracts. A PubMed search for "PCDH12" returned 60 records, about 20 of them about the human disease.
- **What could not be read.**
  - The full text of the main cohort paper (Guemez-Gamboa 2018, PMC6510237) could not be opened because the site blocked automated access. Details for each family in that paper are therefore missing.
  - The full text of Aran 2016 (PMC4887125) was partly read, but not its Table 1 of patient-level data.
- **Ontology IDs.** I did not retrieve ontology IDs from HPO, GO, CL, UBERON or NCIT. Terms from those ontologies are given **by label only** and should be mapped to IDs when the knowledge-base entry is curated. MONDO, OMIM, Orphanet and HGNC IDs below come from the sources cited.
- **Evidence types used.** Human clinical (case series), human induced pluripotent stem cell (iPSC) and organoid work (in vitro), and mouse knockout studies (model organism).

---

## 1. Disease information

**Overview.** DMJDS1 is an autosomal recessive neurodevelopmental disorder with a malformation of the brain where the midbrain joins the diencephalon.

- **Core features.** Progressive microcephaly, profound psychomotor disability, epilepsy, axial hypotonia with variable limb spasticity or dystonia, and a characteristic midbrain "butterfly sign" on MRI or CT.
- **Additional features.** Punctate brain calcifications, a thin corpus callosum, and visual impairment, including exudative vitreoretinopathy.
- **Guemez-Gamboa et al. 2018 (Ann Neurol; PMID 30178464):** "All patients showed biallelic mutations in the nonclustered protocadherin-12 (PCDH12) gene." The same abstract states: "Brain imaging showed brainstem malformations and with frequent thinned corpus callosum with punctate brain calcifications."
- **Clinical description of DMJD before the gene was known.** Zaki et al. 2012 (Brain; PMID 22822038; [PMC3407423](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407423)) described six patients from three consanguineous Egyptian families. Features were:
  - severe cognitive impairment, post-natal progressive microcephaly, axial hypotonia, spastic quadriparesis and seizures;
  - "a characteristic butterfly-shaped contour of the midbrain on axial sections on MRI".

**Identifiers**

| System | ID | Notes |
|---|---|---|
| MONDO | MONDO:0009625 | DMJDS1 ([NIH GARD record](https://rarediseases.info.nih.gov/assets/singles/21407.json)) |
| OMIM | 251280 (phenotype); 605622 (gene) | The phenotypic series is PS251280 |
| Orphanet | ORPHA:319192, "Diencephalic-mesencephalic junction dysplasia" | Covers DMJD as a group (mapped to MONDO:0017868, C4707858). GARD lists no Orphanet ID specifically for MONDO:0009625 ([GARD](https://rarediseases.info.nih.gov/assets/singles/21407.json); [MedGen C4707858](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C4707858/index.html)) |
| MedGen / GTR | C4538630 | [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C4538630) |
| KEGG DISEASE | H02487 (DMJD syndrome; lists PCDH12 for DMJDS1 and GSX2 for DMJDS2) | [KEGG](https://www.kegg.jp/entry/H02487) |
| ICD-10 / ICD-11 / MeSH | No specific code was retrieved | The nearest likely codes are congenital brain-malformation codes (ICD-10 Q04.x), but this was not verified |

**Synonyms:**
- Microcephaly with spastic quadriplegia
- Recessive microcephaly with spastic quadriplegia ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/1615973); [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/10109))
- DMJDS1
- PCDH12-related neurodevelopmental disorder
- PCDH12-related movement disorder

**Source type.** The information comes from aggregated disease-level resources (OMIM, Orphanet, MedGen) and published case series. No electronic health record (EHR) or registry data were found.

---

## 2. Etiology

**Cause.**
- The disease is monogenic and autosomal recessive. It is caused by biallelic germline loss-of-function variants in *PCDH12*, either homozygous or compound heterozygous (PMIDs 27164683, 30178464, 29556033, 30459466).
- **Aran et al. 2016 (Neurology; PMID 27164683):** "Ten patients from 4 consanguineous Palestinian families manifested in utero with hyperechogenic brain foci". All ten carried homozygous p.R839X, and "The mutation reduces transcript expression by 84%".

**Genetic risk factors.**
- The only established risk factor is carrying biallelic *PCDH12* loss-of-function variants.
- Parental consanguinity raises the risk. Most families reported so far are consanguineous: Palestinian, Egyptian, Turkish, Indian and others (PMIDs 27164683, 22822038, 30459466).
- There is a local founder allele, p.R839X, in a Palestinian town (see section 9).

**Environmental risk factors.** None are known. The fetal presentation is calcifications with intrauterine growth restriction (IUGR), which mimics congenital infection. However, CMV PCR and Toxoplasma serology were negative in the index patient of Aran 2016 ([PMC4887125](https://pmc.ncbi.nlm.nih.gov/articles/PMC4887125/)).

**Protective factors, modifiers and gene–environment interactions.** None have been reported.

**Possible innate-immune modifier.** Fazeli et al. 2022 (PMID 34773825) reported "an elevated interferon score in two pediatric patients". This finding is preliminary, and its causal role is unknown.

---

## 3. Phenotypes

The frequencies below are qualitative. Neither the full-text cohort tables nor a systematic tally could be retrieved.

- **Total reported cases.** One 2026 review counted "44 reported DMJDS1 cases" (Xuan 2026; PMID 42087735). An older summary from Northwestern University counted 39 individuals in 25 families ([Northwestern Autism and Neurodevelopment page on PCDH12](https://www.feinberg.northwestern.edu/sites/autism-neurodevelopment/disease-genes/PCDH12.html)).

| Phenotype | Suggested HPO label | Type | Onset | Frequency / notes | Sources (PMID) |
|---|---|---|---|---|---|
| Microcephaly | Progressive microcephaly; Congenital microcephaly | Sign | Prenatal or postnatal; progressive | Very common. Absent in some patients with a cerebral-palsy-like presentation | 27164683, 30178464, 22822038; absent in 29556033 |
| Profound developmental delay / intellectual disability | Global developmental delay; Severe intellectual disability | Sign | Infancy | Near-universal; usually profound | 27164683, 30178464, 29556033 |
| Seizures | Seizure; Infantile spasms; Refractory epilepsy | Symptom | Neonatal or infantile; epilepsy can also start after infancy | Common. In Family A of Aran 2016, seizures were refractory from 3 weeks of age. Yoganathan 2026 reported "early-onset seizures from infancy" in 3 of 4 patients. Fazeli 2022 found "onset of epilepsy after infancy" | 27164683, 42963852, 34773825 |
| Axial hypotonia with limb spasticity | Axial hypotonia; Spastic tetraplegia | Sign | Infancy | Common | 30178464, 22822038 |
| Dystonia / dyskinesia | Dystonia; Dyskinesia | Sign | Childhood | Frequent. Can present as dyskinetic cerebral palsy (CP) | 29556033, 30459466, 42963852 |
| Cerebellar ataxia | Cerebellar ataxia | Sign | Childhood | Occasional | 30459466, 42963852 |
| Midbrain "butterfly sign" / DMJD | Abnormal midbrain morphology | Imaging | Prenatal (fetal MRI) | Hallmark finding. Absent in some patients | 30178464, 22822038; absent in 29556033 |
| Thin corpus callosum | Thin corpus callosum | Imaging | Congenital | Frequent | 30178464, 42963852 |
| Punctate intracranial calcification (perithalamic, subcortical, internal capsule) | Intracranial calcification; Basal ganglia calcification | Imaging | Prenatal "hyperechogenic foci" | Variable. Absent in the 4 patients of Yoganathan 2026 | 27164683, 28804758, 30178464, 42963852 |
| Basal ganglia dysmorphism; cerebellar vermis hypoplasia | Abnormal basal ganglia morphology; Cerebellar vermis hypoplasia | Imaging | Congenital | Occasional | 34929393 |
| Visual impairment | Visual impairment; Cortical visual impairment | Symptom | Infancy | Common ("severe visual impairment" in Aran families) | 27164683, 33527719 |
| Exudative vitreoretinopathy (FEVR-like) | Exudative retinopathy | Sign | Childhood; can progress | Recurrently reported. Can be asynchronous between siblings | 30459466, 33527719, 34929393, 37536661, 41202168 |
| Intrauterine growth restriction; small placenta | Intrauterine growth retardation | Sign | Prenatal | Reported in the Aran families | 27164683 |
| Craniofacial dysmorphism | Abnormal facial shape | Sign | Congenital | Frequent | 30178464, 30459466 |
| Developmental regression | Developmental regression | Symptom | Childhood | Transient regression has been reported | 34773825 |
| Feeding difficulty / aspiration | Feeding difficulties; Aspiration | Complication | Childhood | Four siblings in Aran Family C died of pulmonary aspiration | PMC4887125 |

**Quality of life.** No EQ-5D, SF-36 or other formal quality-of-life data exist. Most patients are non-ambulatory, non-verbal and visually impaired, with refractory epilepsy and dependence for feeding. This implies maximal impairment in all ICF domains.

---

## 4. Genetic and molecular information

**Gene.**
- *PCDH12*: HGNC:8657, 5q31.3, 4 exons.
- It encodes a non-clustered δ-protocadherin with 6 extracellular cadherin repeats, a transmembrane domain and a divergent cytoplasmic tail (1,184 amino acids).
- It was first identified at endothelial junctions (Telo' 1998; PMID 9651350) and cloned in human, where it maps to 5q31 (Ludwig 2000; PMID 11063261).

**Reported variants.** Most are truncating (nonsense or frameshift), in the homozygous or compound heterozygous state.

| Variant (NM_016580) | Type | Classification / context | Source |
|---|---|---|---|
| c.2515C>T, p.Arg839Ter | Nonsense | Homozygous; Palestinian founder allele; 84% transcript reduction | PMID 27164683; listed in ClinVar |
| c.922C>T, p.Arg308Ter | Nonsense | Pathogenic in ClinVar | [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Diencephalic-mesencephalic%20junction%20dysplasia%20syndrome%201/gene/PCDH12%2C%20RNF14/pathogenic) |
| c.2563C>T, p.Gln855Ter | Nonsense | Pathogenic in ClinVar | same |
| c.451C>T, p.Arg151Ter | Nonsense | Pathogenic in ClinVar | same |
| c.669dup, p.Lys224fs | Frameshift | Pathogenic in ClinVar | same |
| Compound heterozygous frameshifts | Frameshift | Pathogenic per ACMG; presented as dyskinetic CP | PMID 29556033 |
| Homozygous nonsense | Nonsense | Over 90% transcript reduction, consistent with nonsense-mediated decay (NMD) | PMID 30459466 |
| Biallelic non-truncating missense (compound heterozygous) | Missense | Preprint; extracellular missense variants reduced homophilic adhesion | PMID 41867234 (medRxiv 2026) |

- **ClinVar Miner summary** (snapshot at the time of search): 38 variants listed for DMJDS1, of which 9 pathogenic, 9 likely pathogenic, 14 of uncertain significance (VUS) and 8 benign.
- **Population frequency.** p.R839X was seen in 1 of 60,684 individuals in ExAC (allele frequency below 0.00001). It was found in 3 of 83 unrelated people in the patients' home town ([PMC4887125](https://pmc.ncbi.nlm.nih.gov/articles/PMC4887125/)).
- **Origin and mechanism.** All variants are germline. Loss of function has been shown through NMD and absent protein:
  - "These cells showed lack of PCDH12 expression and impaired neurite outgrowth" (PMID 30178464).
  - Vineeth 2019 (PMID 30459466): ">90% reduction in transcript levels".
- **Heterozygous carriers.** Nicolas 2017 (PMID 28804758) screened patients with primary familial brain calcification. They found "no protein-truncating variant" and only rare heterozygous missense variants of uncertain significance.
- **Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities, or causal CNVs or deletions.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Infection matters only as a **phenocopy** in the differential diagnosis: congenital CMV and toxoplasmosis.

A few studies outside DMJDS1 report that placental *Pcdh12* expression changes after maternal exposures:
- cannabis smoke in mice (PMID 41838748);
- maternal diet (PMIDs 32004932, 27018791).

These findings concern the placenta and have no established relevance to DMJDS1.

---

## 6. Mechanism and pathophysiology

**Causal chain.** Steps marked *inferred* are not directly demonstrated.

1. **Biallelic truncating *PCDH12* variants** lead to mRNA degradation by nonsense-mediated decay (84% to over 90% reduction in transcript) and **absence of PCDH12 protein** (PMIDs 27164683, 30459466, 30178464).
2. **Loss of PCDH12 at cell–cell junctions** leads to impaired homophilic adhesion and signalling in neural progenitors and endothelial cells.
   - "PCDH12 is a vascular endothelial protocadherin that promotes cellular adhesion" (PMID 27164683).
   - Missense variants in the extracellular domain reduce homophilic adhesion (preprint; PMID 41867234).
3. From there the mechanism **branches**:
   - **3a. Neural branch (demonstrated in organoids).**
     - Neural progenitors lacking PCDH12 "prematurely exit the cell cycle and differentiate earlier" (PMID 37480564).
     - This results in reduced proliferative zones, disrupted cortical lamination and impaired neuronal migration.
     - Patient iPSC-derived neural cells show impaired neurite outgrowth (PMID 30178464).
     - Together these **lead to microcephaly** (partly inferred: shown in organoids, then extrapolated to patient brains).
   - **3b. Midline/brainstem patterning branch (inferred).**
     - Defective development at the diencephalic-mesencephalic junction results in the anterior midbrain cleft, or "butterfly sign", and white-matter tract defects. Zaki 2012 found no identifiable corticospinal tract on diffusion tensor imaging (DTI).
     - These lead to spastic or dyskinetic quadriparesis.
     - The developmental mechanism has not been shown experimentally.
   - **3c. Vascular branch (inferred from mouse and endothelial data).**
     - PCDH12 is expressed in angiogenic endothelium (PMID 15541725). Its loss alters vascular structure in mice (PMID 22205043) and reduces placental labyrinth vascularization (PMID 18477666).
     - In humans this may contribute to IUGR and a small placenta (seen in Aran 2016), to punctate calcifications through microvascular injury (speculative), and to exudative vitreoretinopathy through a retinal-vascular defect resembling FEVR (inferred).
     - Endothelial flow alignment requires PCDH12 downstream of SMAD6 (PMID 33779885).
   - **3d. Interferon signature** in some patients (PMID 34773825). It is unclear whether this is a cause or a consequence. The phenotype mimics Aicardi–Goutières syndrome (PMID 27164683).
4. **Clinical result:** microcephaly, refractory epilepsy, profound intellectual disability, movement disorder, visual loss, and early death from aspiration.

**Supporting detail.**

- **Protein processing.**
  - ADAM10 sheds the PCDH12 ectodomain, and γ-secretase then cleaves the remainder (Bouillot 2011; PMID 21402705).
  - Quotes: "The shedding mechanism depends on ADAM10 and results in reduced cellular adhesion in a cell migration assay." "PCDH12 is subsequently cleaved by the γ-secretase complex".
  - Shedding is regulated by VEGF, histamine and prostaglandin E2 (through PKC and cAMP), per [PMC3083177](https://pmc.ncbi.nlm.nih.gov/articles/PMC3083177).
- **Pathways:** cadherin-mediated adhesion; Notch-like processing by ADAM10 and γ-secretase; SMAD6/BMP-regulated endothelial flow response.
- **Suggested GO biological process labels:** homophilic cell adhesion via plasma membrane adhesion molecules; neuron migration; regulation of neural precursor cell proliferation; neuron projection development; angiogenesis; placenta development.
- **Suggested CL labels:** neural progenitor cell (radial glial cell); neuron; endothelial cell; glycogen trophoblast cell; glomerular mesangial cell.
- **Metabolic, immune, proteomic and metabolomic data:** none, apart from the interferon score above. No single-cell or spatial omics data on human patients were found. The organoid study (PMID 37480564) is the main functional genomics resource.

---

## 7. Anatomical structures affected

**Primary organ.** Brain, specifically:
- the diencephalic-mesencephalic junction, midbrain and hypothalamus ("midbrain-hypothalamus dysplasia", per PMC4887125);
- thalamus and perithalamic region (site of calcifications);
- corpus callosum, basal ganglia, internal capsule and cerebellar vermis;
- cerebral cortex (organoid data).

**Secondary organs.**
- Retina, through exudative vitreoretinopathy.
- Placenta: small, with vascular ectasia in Aran 2016. Smaller placentas with labyrinth defects in mice.
- Lungs: aspiration.

**Body systems:** nervous, visual, reproductive/placental.

**Tissues and cells:** neuroepithelium and neural progenitors; neurons; vascular endothelium; retinal vasculature.

**Subcellular level (suggested GO cellular component labels):** cell–cell junction (adherens-type), plasma membrane, extracellular region (the shed ectodomain).

**Suggested UBERON labels:** midbrain; diencephalon; thalamus; hypothalamus; corpus callosum; basal ganglion; cerebellar vermis; retina; placenta.

**Laterality.** Findings are bilateral and symmetric. The exceptions are calcifications, which can be asymmetric (right internal capsule plus both perithalamic regions in PMID 29556033), and retinopathy, which can be asymmetric or one-sided ("progressive monocular visual loss", PMID 34929393).

---

## 8. Temporal development

- **Onset is congenital or prenatal.** Prenatal ultrasound can show hyperechogenic brain foci, IUGR and microcephaly. Fetal MRI showed midbrain dysplasia in Aran 2016, Family D.
- **Neonatal–infantile phase.** Seizures start in the first weeks, from day 4 or week 3. Infantile spasms appeared by 8 months in Aran Family B.
- **Progression.**
  - Microcephaly is progressive; one fetus in Family D reached −4.7 SD.
  - Retinopathy can progress (PMIDs 34929393, 37536661).
  - Epilepsy can begin after infancy, and transient regression has been described (PMID 34773825).
- **Course.** The condition is lifelong and static-to-progressive. Remission has not been described.
- **Critical period.** The window of vulnerability is prenatal brain development, during neurogenesis and migration (inferred from organoid data). There is no known window for therapeutic intervention.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM/Orphanet; all case reports).
- **Penetrance:** appears complete for biallelic truncating variants.
- **Expressivity:** highly variable, ranging from fetal-onset microcephaly with calcifications to a milder dyskinetic-CP phenotype without microcephaly or midbrain dysplasia.
  - Ürel-Demir 2024 (PMID 39119454): "The siblings with a PCDH12 variant were positioned at the milder end of the phenotypic spectrum."
  - Suzuki-Muromoto 2018 (PMID 29556033): "the present patient showed no midbrain-hypothalamus dysplasia or congenital/postnatal microcephaly".
- **Anticipation and germline mosaicism:** not reported.
- **Founder effect.** p.R839X occurs in a Palestinian town of about 7,000 people, where the carrier rate was 3 of 83 (allele frequency about 0.018) (PMC4887125).
- **Geography.** Patients have been reported from Palestine, Egypt, India, Japan, China, Turkey, Europe and North America (PMIDs 27164683, 22822038, 30459466, 29556033, 42087735, 39119454, 34773825).
- **Prevalence:** unknown; extremely rare. About 44 cases had been reported by 2026 (PMID 42087735).
- **Sex ratio:** not reported to be skewed, as expected for autosomal recessive inheritance.

---

## 10. Diagnostics

**Imaging is the key clinical clue.**
- On axial MRI or CT, look for the midbrain butterfly sign (anterior midbrain cleft continuous with the third ventricle), a thin corpus callosum, punctate calcifications, and sometimes dysmorphic basal ganglia or vermis hypoplasia.
- Prenatal ultrasound or fetal MRI may show hyperechogenic foci and midbrain dysplasia.
- DTI may show absent corticospinal tracts (PMID 22822038).

**Other tests.**
- **EEG:** multifocal epileptiform activity or hypsarrhythmia (infantile spasms).
- **Ophthalmology:** fundus examination and fluorescein angiography for exudative vitreoretinopathy (PMID 41202168).
- **Laboratory:** no specific biomarker exists. To rule out the infection phenocopy, test for TORCH infections (CMV PCR, Toxoplasma). An interferon signature may be present (PMID 34773825).

**Genetic testing.**
- Exome or genome sequencing is first-line. It was diagnostic in every recent report.
- *PCDH12* is on cerebral palsy gene panels: rated Green, biallelic, on the Australian [PanelApp CP panel](https://panelapp-aus.org/panels/73/gene/PCDH12/).
- Single-gene testing or targeted genotyping of p.R839X is reasonable in Palestinian families.
- **Not useful:** chromosomal microarray, karyotype, repeat-expansion testing and mitochondrial DNA testing.
- **RNA studies** can confirm NMD (PMID 30459466).

**Differential diagnosis.**
- DMJDS2 (*GSX2*).
- Aicardi–Goutières syndrome (calcifications, interferon signature).
- Congenital CMV or toxoplasmosis.
- Primary familial brain calcification.
- Pseudo-TORCH syndromes, including *OCLN* and *USP18*. These are general differentials and are not taken from the retrieved sources.
- Familial exudative vitreoretinopathy (FEVR) genes, for the retinal phenotype.
- Primary microcephalies (MCPH).
- Dyskinetic cerebral palsy due to acquired injury.

**Screening.** There is no newborn screening. Cascade carrier testing is possible in affected families.

---

## 11. Outcome and prognosis

- **Mortality.** Early death is common in severe cases. In Aran 2016 (PMC4887125):
  - Family A: the index child died suddenly during sleep at 3 years.
  - Family C: four siblings died at 3, 6, 9 and 12 years from pulmonary aspiration. The surviving sibling was 26 years old.
  - Guemez-Gamboa 2018 concluded that pathogenic variants "predict a poor outcome" owing to brainstem malformation and white-matter tract defects ([search summary of PMC6510237](https://pmc.ncbi.nlm.nih.gov/articles/PMC6510237)).
- **Survival statistics** (5- or 10-year survival, life expectancy): none available.
- **Morbidity.** Profound intellectual disability, absent or limited mobility, refractory epilepsy, blindness, dysphagia with aspiration, and contractures (inferred from spasticity and dystonia).
- **Prognostic factors.** Milder cases tend to lack microcephaly and DMJD, and present as dyskinetic CP (PMIDs 29556033, 39119454). This is observational only. No prognostic biomarkers are known.

---

## 12. Treatment

No disease-specific therapy exists, and no clinical trials were identified. Management is supportive. The items below are standard practice and were not drawn from PCDH12-specific trials:

- **Antiseizure medication.** Epilepsy is often refractory (NCIT label: anticonvulsant agent).
- **Treatment of infantile spasms** where present.
- **Dystonia and spasticity management:** for example baclofen, botulinum toxin, physiotherapy and orthoses (NCIT labels: physical therapy; occupational therapy).
- **Feeding and airway protection.** Gastrostomy to prevent aspiration (NCIT label: gastrostomy).
- **Laser photocoagulation** for exudative vitreoretinopathy, as reported in Bordbar 2025 (PMID 41202168).
- **Speech, vision and early-intervention services.**

**Not available:** pharmacogenomic data, gene therapy, ASO or RNA therapies, and cell therapies. One untested hypothesis: the interferon signature raises the question of JAK inhibitors, by analogy with Aicardi–Goutières syndrome. They have not been studied in DMJDS1.

---

## 13. Prevention

- **Primary prevention.** Genetic counselling for families: the recurrence risk is 25% per pregnancy. Options include carrier testing of relatives, community carrier screening in the founder population, and preimplantation genetic testing.
- **Prenatal diagnosis.** Several affected pregnancies in Aran 2016 were identified by ultrasound or fetal MRI and terminated (PMC4887125).
- **Tertiary prevention.** Aspiration precautions, seizure control and regular ophthalmologic surveillance for retinopathy.
- **Not applicable:** vaccination and environmental or public-health measures.

---

## 14. Other species and natural disease

- **Naturally occurring disease in animals:** none found. No OMIA entry was identified.
- **Orthologs:** mouse *Pcdh12* (NCBI Gene 53601; MGI:1855700, as indexed in MGI gene-expression literature) ([NCBI Gene 53601](https://ncbi.nlm.nih.gov/gene/53601); [MGI](https://www.informatics.jax.org/gxdlit/marker/MGI:1855700)). Rat and other vertebrate orthologs were not retrieved.
- **Comparative biology.** The rodent protein has a conserved role in endothelium and glycogen trophoblast. "PCDH12 is the first specific marker for both glycogen-rich trophoblasts and mesangial cells" (PMID 15541725).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

**Pcdh12 knockout mouse.**
- Rampon 2005 (PMID 15541725) and Rampon 2008 (PMID 18477666):
  - "The mice were alive and fertile; however, placental and embryonic sizes were reduced compared with wild-type mice."
  - "We observed defects in placental layer segregation and a decreased vascularization of the labyrinth."
  - About 2,289 placental genes changed expression.
- Philibert 2012 (PMID 22205043): altered arterial structure and mechanics; "the PCDH12(-/-) mice exhibited a mild reduction of blood pressure".
- **How well it recapitulates the human disease.** It captures the placental, vascular and growth-restriction features. It does **not** reproduce microcephaly, midbrain dysplasia or epilepsy. The 2005 paper reported no obvious histomorphological defects, a major limitation.
- **Cerebral organoids from human iPSCs** lacking PCDH12 (Rakotomamonjy 2023, Cell Rep; PMID 37480564):
  - "PCDH12 loss severely impairs cerebral organoid development, with reduced proliferative areas".
  - These model premature differentiation and impaired migration, and are the best model of the microcephaly component.
- **iPSC-derived neural progenitor and endothelial cells from patients** (PMID 30178464): impaired neurite outgrowth.
- **Endothelial cell systems.**
  - CHO and endothelial cells for studying shedding (PMID 21402705).
  - Flow-alignment assays showing PCDH12 is required downstream of SMAD6 (PMID 33779885).
- **Not found:** zebrafish, Drosophila or rat disease models.

---

## Key evidence (PMIDs)

**Disease and genetics (human):**
- 22822038 (Zaki 2012; DMJD clinical description)
- 27164683 (Aran 2016; first PCDH12 cases, founder variant)
- 28804758 (Nicolas 2017; brain calcifications)
- 29556033 (Suzuki-Muromoto 2018; dyskinetic CP presentation)
- 30178464 (Guemez-Gamboa 2018; DMJD cohort of 8 families)
- 30459466 (Vineeth 2019; ataxia, dystonia, retinopathy)
- 33527719 (Mattioli 2021; ophthalmic phenotypes)
- 34929393 (Accogli 2022; basal ganglia, vitreoretinopathy)
- 34773825 (Fazeli 2022; five new cases, interferon score)
- 37536661, 41202168 (retinopathy reports)
- 39119454 (Ürel-Demir 2024; milder phenotype)
- 40073205 (Gowda 2025; siblings, no abstract retrieved)
- 42087735, 42963852 (2026 case series)
- 41867234 (missense-variant preprint)

**Mechanism and models:**
- 9651350, 11063261 (identification and cloning)
- 15541725, 18477666, 22205043 (mouse)
- 21402705 (ADAM10 shedding)
- 33779885 (SMAD6 flow response)
- 37480564 (cortical organoids)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 12 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:9651350` (1 mention) - Identification of a novel cadherin (vascular endothelial cadherin-2) located at intercellular junctions in endothelial cells.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `pcdh12`, `calcification`, `gene`, `aran`, `brain`, `cell`, `variant`, `patient`, `microcephaly`, `midbrain`, `biallelic`, `epilepsy`, `dmjds1`, `dysplasia`, `pmc4887125`, `vitreoretinopathy`, `congenital`, `familie`, `phenotype`, `clinical`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009625` (3 mentions) - the report calls it "MONDO"; MONDO calls it **diencephalic-mesencephalic junction dysplasia syndrome 1**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.