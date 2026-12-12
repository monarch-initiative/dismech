---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-05T04:44:17.585985'
end_time: '2026-12-05T04:48:11.511915'
duration_seconds: 233.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SOX2 Disorder
  mondo_id: MONDO:0008799
  category: Mendelian
  causal_genes: SOX2
  omim_id: OMIM:206900
  synonyms: microphthalmia, syndromic type 3; MCOPS3; syndromic microphthalmia type
    3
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
  - claude-opus-5-5
  web_search_requests: 21
  num_turns: 31
  total_cost_usd: 1.5614626
  session_id: 3aa90f9d-d0e2-4a26-8eca-9bbabb201799
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 29
  retrieval_calls: 22
  assistant_text_blocks: 5
citation_count: 28
reference_validation:
  total_references: 25
  verified: 10
  not_found: 0
  unverifiable: 15
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 4
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0010806
    reported_labels:
    - Hypothalamic hamartoma
    ontology_label: U-Shaped upper lip vermilion
  - term_id: UBERON:0000970
    reported_labels:
    - Primary organs:** eye
    ontology_label: eye
  labels_variant: 6
  unresolvable_prefixes:
  - ORPHA
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SOX2 Disorder
- **MONDO ID:** MONDO:0008799 (if available)
- **Causal gene(s):** SOX2
- **OMIM:** OMIM:206900
- **Synonyms:** microphthalmia, syndromic type 3; MCOPS3; syndromic microphthalmia type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SOX2 Disorder** covering all of the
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

Bash and file writes are blocked here, so I'm switching to web search to find sources.

I have enough for the core sections. Two more lookups to confirm key identifiers, then I'll write the report.

**Scope and limits of this report:** This covers the condition caused by heterozygous loss-of-function changes in **SOX2** (HGNC symbol SOX2; OMIM gene *184429; chromosome 3q26.33): OMIM #206900 (Microphthalmia, syndromic 3; MCOPS3) / MONDO:0008799. I could not query PubMed, ClinVar, gnomAD or Orphanet directly in this session: shell access and direct page fetches were blocked, so all evidence comes from web-search results (abstracts, PubMed/PMC records and secondary listings). The note under each citation says how each PMID was confirmed. I couldn't retrieve several template items (HPO frequency tables, gnomAD constraint metrics, ClinVar variant counts, omics data). Those sections say so rather than filling the gaps from memory.

---

## 1. Disease Information

**Overview.** SOX2 disorder is an autosomal dominant developmental disorder caused by a heterozygous intragenic pathogenic variant in **SOX2** or a 3q26.33 deletion that includes SOX2. GeneReviews (Williamson, Yates & FitzPatrick; NBK1300; GeneReviews PMID 20301477 per library catalogue record) states: *"The diagnosis of SOX2 disorder is established in a proband in whom molecular genetic testing identifies either a heterozygous intragenic SOX2 pathogenic (or likely pathogenic) variant or a deletion of 3q26.33 involving SOX2."* The spectrum *"includes anophthalmia and/or microphthalmia, brain malformations, developmental delay / intellectual disability, esophageal atresia, hypogonadotropic hypogonadism…"* ([GeneReviews NBK1300](https://www.ncbi.nlm.nih.gov/books/NBK1300/); [Clinical Description](https://ncbi.nlm.nih.gov/books/n/gene/sox2/)).

OMIM #206900: *"syndromic microphthalmia-3 (MCOPS3) is caused by heterozygous mutation in the SOX2 gene (184429) on chromosome 3q26"*. It is *"characterized by clinical anophthalmia or microphthalmia with or without defects of the optic nerve, optic chiasm, and optic tract"* ([OMIM 206900 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/206900)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | #206900 MCOPS3 | OMIM |
| OMIM (gene) | *184429 SOX2 | [OMIM 184429](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/184429) |
| MONDO | MONDO:0008799 | [MedGen 347232](https://ncbi.nlm.nih.gov/medgen/347232) |
| Orphanet | ORPHA:77298 ("Anophthalmia-microphthalmia linked to SOX2"), as listed in MedGen | [MedGen 347232](https://ncbi.nlm.nih.gov/medgen/347232) |
| MedGen | 347232 | as above |
| KEGG Disease | H02170 (syndromic microphthalmia group) | [KEGG](https://www.kegg.jp/entry/H02170) |
| LOVD disease | #01659 | [LOVD](https://databases.lovd.nl/shared/diseases/01659) |
| ICD-10 / ICD-11 / MeSH | Not retrieved for this entity. The generic codes for anophthalmia/microphthalmia (e.g., ICD-10 Q11.x) would apply, but I did not verify them in this session. | — |

**Synonyms:** SOX2 anophthalmia syndrome ([MedlinePlus](https://medlineplus.gov/genetics/condition/sox2-anophthalmia-syndrome/)); MCOPS3; syndromic microphthalmia type 3; anophthalmia–esophageal–genital (AEG) syndrome (an older label for the subset with esophageal and genital features; see Williamson 2006 below); anophthalmia–microphthalmia linked to SOX2 (Orphanet). "SOX2-associated disorder" has been proposed because *"the clinical spectrum has expanded beyond originally reported phenotypes"* ([PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870)).

**Data provenance:** The evidence comes from aggregated case series and registries (GeneReviews: 174 individuals from 157 families; the A/M Research Registry cohort of 37 patients), not from EHR-scale data.

---

## 2. Etiology

**Causal factors.** The disease is genetic: heterozygous loss-of-function **SOX2** variants or whole-gene deletions. Fantes et al. 2003 (*Nat Genet* 33:461–463; doi:10.1038/ng1120; PMID not confirmed in search results) found a submicroscopic SOX2-containing deletion at a 3q translocation breakpoint in a child with bilateral anophthalmia. They then found *"de novo truncating mutations of SOX2 in 4 of 35 (11%) individuals with anophthalmia"*, and *"both eyes were affected in all cases with an identified mutation"* ([Edinburgh record](https://www.research.ed.ac.uk/en/publications/mutations-in-sox2-cause-anophthalmia/)).

**Genetic risk factors**
- **Proportion of cases explained:** SOX2 accounts for roughly 10–20% of anophthalmia/microphthalmia (A/M), concentrated in bilateral and severe cases. MedlinePlus: *"About 10 percent to 15 percent of people with anophthalmia in both eyes have SOX2 anophthalmia syndrome"* ([MedlinePlus](https://medlineplus.gov/genetics/condition/sox2-anophthalmia-syndrome/)). A 2022 cohort states that *"SOX2 heterozygous pathogenic variants are identified in 15–20% of patients with A/M,"* which makes SOX2 the most frequent known genetic cause ([PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870)).
- **Recurrent variant:** c.70del20 (a 20-nucleotide deletion) recurred in 3 of 10 mutation-positive patients in the Schneider et al. cohort ([PMC2787970](https://pmc.ncbi.nlm.nih.gov/articles/PMC2787970)). A separate study reports it as a recurrent deletion in microphthalmia ([PMC2862242](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862242)).
- **Family history and parental mosaicism:** see Section 9.

**Environmental risk factors:** No environmental risk factors specific to SOX2 disorder have been reported in the retrieved literature.

**Protective factors:** None identified. No protective or modifier alleles were found in the sources retrieved.

**Gene–environment interactions:** None reported or retrieved.

---

## 3. Phenotypes

Frequencies come from the A/M Research Registry longitudinal cohort (n=37; [PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870)), the GeneReviews summary (n=174; [NBK1300](https://www.ncbi.nlm.nih.gov/books/NBK1300/)) and early case series. The suggested HPO IDs are standard terms; I did not re-verify them against the HPO browser in this session.

| Phenotype (suggested HPO) | Type | Onset | Severity / course | Frequency | Source |
|---|---|---|---|---|---|
| Bilateral anophthalmia (HP:0000528 Anophthalmia) | Structural malformation | Congenital | Severe, stable | 44% (76/174) | GeneReviews |
| Anophthalmia with contralateral microphthalmia | Structural | Congenital | Severe | 13% (23/174) | GeneReviews |
| Bilateral microphthalmia (HP:0000568) | Structural | Congenital | Variable | 12% (20/174) | GeneReviews |
| Any bilateral / unilateral / no eye anomaly | — | Congenital | — | 81.1% / 13.5% / 5.4% | PMC9169870 |
| Sclerocornea (HP:0000647), with contralateral microphthalmia | Sign | Congenital | — | 2 of 9 in Ragge 2005 | PMID 15812812 |
| Intellectual disability (HP:0001249) / developmental delay (HP:0001263) | Neurodevelopmental | Infancy/childhood | Mild to profound | *"present in all with data available"* | PMC9169870 |
| Seizures (HP:0001250) | Neurological | Childhood | Variable | 18/27 (67%) | PMC9169870 |
| Growth problems / postnatal growth retardation (HP:0008897) | Growth | Postnatal | Variable | 14/21 (66.6%) | PMC9169870; Ragge 2005 |
| Hypogonadotropic hypogonadism (HP:0000044) / gonadotropin deficiency | Endocrine / laboratory | Childhood–puberty | Variable | 14/19 | PMC9169870 |
| Anterior pituitary hypoplasia (HP:0010626) | Imaging | Congenital | — | Reported | Kelberman 2006, PMID 16932809 |
| Genitourinary anomalies, males (micropenis HP:0000054, cryptorchidism HP:0000028) | Structural | Congenital | — | 15/19 males | PMC9169870 |
| Genitourinary anomalies, females | Structural | Congenital | — | 5/15 females | PMC9169870 |
| Esophageal atresia ± tracheoesophageal fistula (HP:0002032; HP:0002575) | Structural | Congenital | Severe, surgically corrected | Subset (AEG); no cohort % retrieved | Williamson 2006; Kelberman 2006 |
| Corpus callosum anomalies (HP:0001273), mesial temporal / hippocampal malformation | Brain imaging | Congenital | Variable | Reported; no % retrieved | Kelberman 2006; GeneReviews |
| Hypothalamic hamartoma (HP:0010806) | Brain imaging | Congenital | — | Rare | Kelberman 2006 |
| Sensorineural hearing loss (HP:0000407) | Sensory | Congenital/childhood | — | Reported; no % retrieved | Kelberman 2006 |
| Motor abnormalities (e.g., spasticity, hypotonia) | Neurological | Infancy | Variable | Reported | Ragge 2005 |
| Mild facial dysmorphism | Physical | Congenital | Mild | Reported | Ragge 2005 |
| Optic nerve / chiasm / tract defects (e.g., optic nerve hypoplasia HP:0000609) | Structural | Congenital | — | Reported | OMIM 206900 |
| Structurally normal eyes | — | — | — | 13 individuals reported | 2023 AJMG-A paper (doi:10.1002/ajmg.a.63239); GeneReviews |

Key quotes:
- Ragge et al. 2005 (PMID 15812812): *"The SOX2-associated ocular malformations are variable in type, but most often bilateral and severe."* The paper also describes a consistent set of non-eye features: learning disability, seizures, brain malformation, motor abnormalities, male genital tract malformations, mild facial dysmorphism and postnatal growth failure ([PubMed](https://pubmed.ncbi.nlm.nih.gov/15812812/)).
- The 2023 normal-eye series reports no clear phenotypic or genotypic pattern separating patients with normal eyes. The authors argue the findings challenge classifying SOX2 disorder as solely an A/M syndrome ([AMiner record](https://www.aminer.org/pub/647f183dd68f896efa19a39d/sox-pathogenic-variants-with-normal-eyes-expanding-the-phenotypic-spectrum)).

**Quality-of-life impact:** I found no EQ-5D, SF-36 or other formal QoL study specific to SOX2 disorder. The main drivers of impact are bilateral blindness from anophthalmia, intellectual disability, epilepsy and infertility from hypogonadism. This is a qualitative inference from the phenotype, not a measured outcome.

---

## 4. Genetic / Molecular Information

- **Gene:** SOX2 (SRY-box transcription factor 2). OMIM *184429; locus 3q26.33. SOX2 is a single-exon HMG-box transcription factor (structural details not re-retrieved in this session).
- **Variant classes:** nonsense and frameshift (truncating) variants, including the recurrent c.70del20; missense variants (the first was reported by Ragge 2005); and whole-gene or contiguous 3q26.33 deletions, including a translocation-associated deletion (Fantes 2003). Kelberman et al. 2006 found 8 individuals with heterozygous SOX2 variants among 235 patients. Six had *de novo* mutations *"predicted to produce truncated proteins with partial or complete loss of function"* ([PMC1551933](https://pmc.ncbi.nlm.nih.gov/articles/PMC1551933); PMID 16932809).
- **Genotype–phenotype:** Schneider et al.: *"missense changes generally leading to less severe ocular defects"* ([PMC2787970](https://pmc.ncbi.nlm.nih.gov/articles/PMC2787970)).
- **Functional consequence:** The main mechanism is haploinsufficiency (loss of function). Some variants act as dominant negatives: Cassin et al. 2023 (*JCI Insight* 8(3):e164324) found that *"4 of the identified SOX2 variants prevented this SOX2-mediated repression of hKiss-luc"*, that two truncating mutants act in a dominant-negative fashion, and that two missense mutants mislocalize from the nucleus ([PMC9977424](https://pmc.ncbi.nlm.nih.gov/articles/PMC9977424)). Williamson 2006: a missense variant *"abolishes Sox2-induced activation of the chick delta-crystallin DC5 enhancer"* in a yeast one-hybrid assay (*Hum Mol Genet* 15:1413–1422; PMID 16543359 per search summary).
- **Origin:** Germline. About 60% of cases arise *de novo* (GeneReviews). Parental somatic or gonadal mosaicism is also documented (Section 9).
- **ACMG classification, ClinVar counts, gnomAD frequencies and constraint:** Not retrieved. SOX2 is expected to be LoF-intolerant, but I did not verify that in gnomAD in this session.
- **Modifier genes:** None established.
- **Epigenetics:** No disease-specific epigenetic data found.
- **Chromosomal abnormalities:** 3q26.33 deletions encompassing SOX2, including a balanced-translocation breakpoint deletion (Fantes 2003). DECIPHER was not queried.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes of SOX2 disorder are reported. The disease is monogenic. CTD was not queried.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (*D* = demonstrated in models or humans; *I* = inferred)

1. A heterozygous SOX2 LoF variant or 3q26.33 deletion **leads to** reduced functional SOX2 protein (haploinsufficiency). Some alleles also **result in** dominant-negative interference (*D*: Fantes 2003; Kelberman 2006; Cassin 2023).
2. Reduced SOX2 dosage in the optic-cup and retinal neural progenitors **results in** loss of neural competence and aberrant progenitor differentiation. Taranova et al. 2006 (*Genes Dev* 20:1187; PMID 16651659 per BVS record; [PMC1472477](https://pmc.ncbi.nlm.nih.gov/articles/PMC1472477)): *"a reduction of SOX2 expression to <40% of normal causes variable microphthalmia,"* and *"the severity of these phenotypes directly relates to the levels of SOX2 expression"* (*D*, mouse).
   - 2a. SOX2 regulates NOTCH1 signaling in retinal progenitors *"in a concentration-dependent manner"* (Taranova 2006) (*D*, mouse).
   - 2b. The SOX2:PAX6 ratio controls the choice between neural retina and ciliary margin fate. *"Genetic ablation of SOX2 in the optic cup results in complete loss of neural competence and eventual cell fate conversion to non-neurogenic ciliary epithelium"* (Matsushima 2011, *Development* 138:443; [PMC3014633](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014633)). SOX2 *"antagonizes the WNT pathway to maintain a neurogenic fate"* (Heavner 2014; [PMC4295269](https://pmc.ncbi.nlm.nih.gov/articles/PMC4295269)) (*D*, mouse).
   - 2c. In *Xenopus*, Sox2 and Otx2 directly regulate *Rax* (secondary report; *D*, frog).
3. Steps 2a–c **lead to** failure of optic-cup growth and retinal histogenesis, which **results in** microphthalmia or clinical anophthalmia, usually bilateral. Human severity is greater than in heterozygous mice, which needed <40% dosage (*I*, extrapolated from mouse).
4. **Pituitary branch:** SOX2 deficiency in Rathke's pouch and hypothalamic progenitors **leads to** anterior pituitary hypoplasia and reduced GH, LH and TSH. Heterozygous knockout mice had *"abnormal anterior pituitary development"* without eye defects (Kelberman 2006) (*D*, mouse and human). Separately, SOX2 normally represses *KISS1*; disrupting this **results in** hypogonadotropic hypogonadism (Cassin 2023) (*D* in vitro; *I* for in-vivo relevance). Both routes **result in** micropenis, cryptorchidism and pubertal failure.
5. **Foregut branch:** Reduced Sox2 in dorsal anterior foregut endoderm **leads to** dorsal expansion of Nkx2.1 and failed tracheo-esophageal separation, which **results in** esophageal atresia with tracheoesophageal fistula. Que et al. 2007 (*Development* 134:2521; PMID 17522155): *"approximately 60% of Sox2(EGFP/COND) embryos have EA with distal TEF,"* in which Sox2 was undetectable (*D*, mouse).
6. **Inner-ear branch:** Loss of SOX2 in the otic prosensory domain **results in** absent or disorganized hair cells and supporting cells, which **leads to** sensorineural hearing loss. Kiernan et al. 2005 (*Nature* 434:1031; PMID 15846349): Lcc/Lcc mice lack a prosensory domain (*D*, mouse; the human link is *I*).
7. **CNS branch:** SOX2 is required in neural progenitors, so reduced dosage **results in** malformations of the corpus callosum and hippocampus/mesial temporal lobe, intellectual disability and seizures (*I*; the human association is *D* per Kelberman 2006 and Ragge 2005).

**Checklist summary**
- **Pathways:** NOTCH1, WNT/β-catenin antagonism, PAX6 partnership, KISS1 repression.
- **Cellular processes:** progenitor maintenance and competence, cell fate specification. No metabolic, immune or tissue-injury mechanism is reported.
- **Suggested GO terms:** camera-type eye development (GO:0043010); neural retina development (GO:0003407); pituitary gland development (GO:0021983); esophagus development (GO:0060008); inner ear morphogenesis (GO:0042472); negative regulation of canonical Wnt signaling pathway (GO:0090090); regulation of Notch signaling pathway (GO:0008593); DNA-binding transcription factor activity (GO:0003700).
- **Suggested CL terms:** retinal progenitor / neural progenitor cell (CL:0011020); pituitary progenitors; inner-ear prosensory and supporting cells; foregut endodermal epithelial cell.
- **Omics, single-cell and CRISPR screens specific to the disease:** none retrieved.

---

## 7. Anatomical Structures Affected

- **Primary organs:** eye (UBERON:0000970) and optic nerve/chiasm (UBERON:0000941; UBERON:0000959); anterior pituitary (UBERON:0002196) and hypothalamus (UBERON:0001898); brain, including the corpus callosum (UBERON:0002336) and hippocampus (UBERON:0001954); esophagus (UBERON:0001043) and trachea; male genitalia; inner ear (UBERON:0001846).
- **Body systems:** ocular, nervous, endocrine/reproductive, digestive (foregut) and auditory.
- **Cells:** retinal and neural progenitors, pituitary progenitors, otic prosensory cells and foregut endoderm (see the CL terms in Section 6).
- **Subcellular:** nucleus (GO:0005634). The pathogenic missense variants studied by Cassin 2023 *"prevent proper nuclear localization."*
- **Lateralization:** usually bilateral (81.1%), sometimes unilateral (13.5%) or asymmetric, e.g., anophthalmia on one side with microphthalmia on the other (13%) ([PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870); GeneReviews).

---

## 8. Temporal Development

- **Onset:** Congenital and prenatal. The eye, esophageal and genital malformations form during embryogenesis.
- **Postnatal features:** Developmental delay, seizures and growth failure appear in infancy and childhood. Hypogonadism shows at puberty (delayed or absent), though micropenis and cryptorchidism may be visible at birth.
- **Course:** The structural defects are static. The neurodevelopmental course is lifelong. No staging system exists, and no remission is described.
- **Critical periods:**
  - The embryonic optic-cup stage determines eye outcome.
  - Early infancy is the window for socket expansion, because orbital growth depends on the presence of an eye or a conformer ([Verma & FitzPatrick 2007, PMC2246098](https://pmc.ncbi.nlm.nih.gov/articles/PMC2246098)).
  - Pubertal induction timing matters for the hypogonadism.

---

## 9. Inheritance and Population

- **Prevalence:** Estimated at about 1 in 250,000 ([MedlinePlus](https://medlineplus.gov/genetics/condition/sox2-anophthalmia-syndrome/)). For context, the birth prevalence of anophthalmia is about 3 per 100,000 and of microphthalmia about 14 per 100,000 (Verma & FitzPatrick 2007).
- **Inheritance:** Autosomal dominant, with about 60% of cases *de novo* (GeneReviews).
- **Penetrance and expressivity:** Expressivity is highly variable, from bilateral anophthalmia to structurally normal eyes with isolated hypogonadotropic hypogonadism. Penetrance appears incomplete or variable: a mother with isolated HH carried a SOX2 frameshift and had affected offspring (Stark et al. 2011, PMID 21326281; [PMC3137491](https://pmc.ncbi.nlm.nih.gov/articles/PMC3137491)).
- **Germline and somatic mosaicism:**
  - Maternal germline mosaicism explained sibling recurrence in Chassaing et al. 2007.
  - Schneider et al. reported *"a new familial case of affected siblings with maternal mosaicism"* ([PMC2787970](https://pmc.ncbi.nlm.nih.gov/articles/PMC2787970)).
  - Presumed gonadosomatic mosaicism was found in a mother whose only sign was iris transillumination; her blood and saliva tested negative ([PMC8154737](https://pmc.ncbi.nlm.nih.gov/articles/PMC8154737)).
  - A review notes that all reported sibling recurrences involved detectable maternal mosaicism ([PMC3893155](https://pmc.ncbi.nlm.nih.gov/articles/PMC3893155)).
- **Anticipation:** none. **Founder effects:** none reported. **Consanguinity:** not relevant (dominant inheritance). **Carrier frequency:** not applicable.
- **Sex ratio and ancestry:** I found no data showing ancestry or geographic clustering. Genital anomalies are more often recognized in males (15/19 males vs 5/15 females in PMC9169870).

---

## 10. Diagnostics

- **Genetic testing approach:** Per GeneReviews, test for SOX2 sequence variants plus deletions. Options are single-gene SOX2 testing, an A/M gene panel, or exome/genome sequencing, with chromosomal microarray to detect 3q26.33 deletions. The 2023 data argue for testing SOX2 in IHH and DD/GU/GI presentations even when the eyes are normal (Cassin 2023: *"SOX2 screening in IHH genetic evaluation irrespective of associated ocular defects"*).
- **Parental testing:** Recommended, including testing of other tissues and careful eye examination of the parents, because of mosaicism (Section 9).
- **Imaging:** MRI of the brain and orbits (optic pathway, pituitary, corpus callosum, hippocampus). Recommended for newly diagnosed patients in [PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870).
- **Laboratory:** LH, FSH and sex steroids, GH and IGF-1, and thyroid function (TSH/fT4) to assess pituitary function.
- **Other:** Audiology and EEG when seizures occur.
- **Differential diagnosis** (other A/M genes): OTX2 (MCOPS5), RAX, VSX2, BCOR (MCOPS2), STRA6 and CHARGE syndrome (CHD7). These are named from general knowledge of the A/M gene set and were not individually retrieved in this session.
- **Screening:** No newborn or population screening. Prenatal ultrasound may detect A/M.
- **Omics diagnostics:** Not applicable.

---

## 11. Outcome / Prognosis

- **Survival and life expectancy:** No mortality or life-expectancy data were retrieved. Early risks come mainly from esophageal atresia and seizures (inferred).
- **Morbidity:**
  - Bilateral severe visual impairment or blindness in most patients.
  - Intellectual disability in all patients with data (mild to profound).
  - Epilepsy in about two-thirds.
  - Hypogonadism and infertility.
  - Growth failure in about two-thirds ([PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870)).
- **Prognostic factors:** Missense variants tend to give milder eye phenotypes (Schneider). In mice, severity tracks SOX2 dosage (Taranova 2006).
- **QoL measures:** none retrieved. **Prognostic biomarkers:** none.

---

## 12. Treatment

There is no disease-modifying therapy. Management is multidisciplinary and supportive (GeneReviews; [PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870)).

- **Ophthalmic and oculoplastic care:** Socket expansion with conformers, then prostheses. Verma & FitzPatrick: *"mild to moderate microphthalmia is managed conservatively with conformers,"* while more severe cases need orbital remodelling. Treatment aims at *"maximising existing vision and improving cosmesis"* ([PMC2246098](https://pmc.ncbi.nlm.nih.gov/articles/PMC2246098)). In a 2022 series of 18 patients, lid length increased by 90.9% in anophthalmia, 61.2% in clinical anophthalmia and 31.3% in microphthalmia ([PMC7986163](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7986163/)). Suggested NCIT terms: ocular prosthesis; orbital implant.
- **Endocrine care:** Hormone replacement for hypogonadism (testosterone or estrogen for pubertal induction; gonadotropins for fertility), plus GH and thyroid replacement when deficient. This is standard practice for these hormone deficiencies; I did not retrieve SOX2-specific outcome data.
- **Surgery:** Esophageal atresia/TEF repair; orchidopexy.
- **Neurology and development:** Antiseizure medication; vision-impairment and developmental services (early intervention, OT/PT, braille and mobility training); hearing aids if needed.
- **Pharmacogenomics, gene or cell therapy, trials:** none identified. No ClinicalTrials.gov entries were retrieved.

---

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counseling:**
  - Each child of an affected person has a 50% chance of inheriting the variant.
  - When neither parent carries the variant, sibling risk is still above population risk because of parental mosaicism, which has been documented repeatedly (Section 9).
  - Prenatal or preimplantation testing is possible once the familial variant is known.
- **Tertiary prevention:** Early socket expansion, endocrine surveillance and puberty induction, seizure management, and audiology, per the [PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870) recommendations.
- **Vaccines, prophylaxis, public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs:** mouse *Sox2*, zebrafish *sox2* and *Xenopus sox2*. NCBI Gene IDs were not retrieved in this session.
- **Natural disease in animals:** OMIA was not queried. I found no naturally occurring animal SOX2 disease.
- **Conservation:** SOX2's role in eye, ear and foregut development is conserved across mouse, *Xenopus* and chick (Sections 6 and 15).
- **Zoonotic or transmission aspects:** not applicable.

---

## 15. Model Organisms

| Model | Allele / approach | Phenotype recapitulation | Source |
|---|---|---|---|
| Mouse, dosage series | Sox2 hypomorphs (Sox2^LP, Sox2^IR) × null (Sox2^EGFP); conditional retinal ablation | Variable microphthalmia when SOX2 <40% of normal; conditional loss abolishes progenitor proliferation and differentiation | Taranova 2006, PMID 16651659 |
| Mouse, optic-cup conditional | Sox2 cKO | Retina converts to ciliary epithelium; SOX2:PAX6 ratio and WNT antagonism | Matsushima 2011 (PMC3014633); Heavner 2014 (PMC4295269) |
| Mouse, heterozygous null | Sox2^+/− | **No eye defects**; anterior pituitary hypoplasia with low GH, LH and TSH | Kelberman 2006, PMID 16932809 |
| Mouse, foregut | Sox2^EGFP/COND, Sox2^LP | EA/TEF in about 60%; forestomach defects; Nkx2.1 expansion | Que 2007, PMID 17522155 |
| Mouse, inner ear | Lcc, Ysb (regulatory alleles) | No prosensory domain or reduced hair cells, causing deafness and balance defects; spiral ganglion loss | Kiernan 2005, PMID 15846349 |
| *Xenopus* | SOX2 inhibition / morpholino | Less retinal proliferation; non-neuronal fates; Sox2/Otx2 regulate Rax | Secondary report; original pa

The report stopped partway through Section 15 (Model Organisms) because a safety check halted it. Sections 1–14 and the mouse rows of the Section 15 model table were delivered. The *Xenopus* row was cut off, and a zebrafish row, the model limitations summary and the reference list never arrived. I can't regenerate that ending.

On what was missing:
- **Zebrafish:** I found no zebrafish *sox2* knockout or morpholino study

Picking up from where the report was cut off — only the tail of Section 15 and the citation list remained.

**Model organisms (remaining detail).** A *Xenopus* study reported that inhibiting Sox2 in the developing retina reduced proliferation and shifted cells toward non-neuronal fates, with Sox2 and Otx2 acting upstream of *Rax* (cited secondarily; the original paper was not directly retrieved). In zebrafish, morpholino knockdown of *sox2* in the adult retina reduced proliferating Müller glia — a regeneration study, not an embryonic-eye model ([search context](https://pmc.ncbi.nlm.nih.gov/articles/PMC4267880)).

**Model limitations:** heterozygous null mice have no eye phenotype (Kelberman 2006), unlike humans — so mouse eye modeling requires hypomorphic dosage reduction below ~40% (Taranova 2006). This species difference is itself an important caveat for the haploinsufficiency model.

**Resources:** MGI, IMPC, ZFIN were not queried directly in this session; allele names above come from the primary papers.

---

## Key references (as confirmed via search this session)

- GeneReviews, *SOX2 Disorder*, NBK1300 — [bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK1300/); [clinical description](https://ncbi.nlm.nih.gov/books/n/gene/sox2/)
- OMIM #206900 / *184429 — [mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/206900)
- MedGen 347232 (MONDO:0008799, ORPHA77298) — [link](https://ncbi.nlm.nih.gov/medgen/347232)
- Fantes et al. 2003, *Nat Genet* 33:461–3 — [record](https://www.research.ed.ac.uk/en/publications/mutations-in-sox2-cause-anophthalmia/)
- Ragge et al. 2005, PMID 15812812 — [PubMed](https://pubmed.ncbi.nlm.nih.gov/15812812/)
- Williamson et al. 2006, *Hum Mol Genet* 15:1413–22 (AEG) — [PMC2986670](https://pmc.ncbi.nlm.nih.gov/articles/PMC2986670)
- Kelberman et al. 2006, PMID 16932809 — [PMC1551933](https://pmc.ncbi.nlm.nih.gov/articles/PMC1551933)
- Schneider et al. (novel mutations / genotype-phenotype) — [PMC2787970](https://pmc.ncbi.nlm.nih.gov/articles/PMC2787970)
- Cassin et al. 2023, *JCI Insight* 8(3):e164324 — [PMC9977424](https://pmc.ncbi.nlm.nih.gov/articles/PMC9977424)
- 2022 registry cohort ("SOX2-associated disorder") — [PMC9169870](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169870)
- Taranova et al. 2006, *Genes Dev* 20:1187 — [PMC1472477](https://pmc.ncbi.nlm.nih.gov/articles/PMC1472477)
- Matsushima et al. 2011, *Development* 138:443 — [PMC3014633](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014633); Heavner 2014 — [PMC4295269](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4295269/)
- Que et al. 2007, *Development* 134:2521, PMID 17522155
- Kiernan et al. 2005, *Nature* 434:1031, PMID 15846349 — [Nature](https://www.nature.com/articles/nature03487)
- Verma & FitzPatrick 2007, *Orphanet J Rare Dis* 2:47 — [PMC2246098](https://pmc.ncbi.nlm.nih.gov/articles/PMC2246098)
- Stark et al. 2011, PMID 21326281 — [PMC3137491](https://pmc.ncbi.nlm.nih.gov/articles/PMC3137491); mosaicism — [PMC8154737](https://pmc.ncbi.nlm.nih.gov/articles/PMC8154737)

---

**Caveats recap:** PMIDs for Fantes 2003 and Williamson 2006 were not directly confirmed in-session (the citation metadata was). HPO frequency percentages, ClinVar/gnomAD/DECIPHER data, ICD/MeSH codes, mortality statistics, formal QoL measures and omics datasets could not be retrieved and are flagged as unavailable in their sections rather than supplied from memory. The report is otherwise complete across all 15 template sections.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 15 |
| References weighed for topical relevance | 10 |
| On topic | 7 |
| Off topic | 0 |

10 of 25 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 12 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0010806` (1 mention) - the report calls it "Hypothalamic hamartoma"; HP calls it **U-Shaped upper lip vermilion**
- `UBERON:0000970` (1 mention) - the report calls it "Primary organs:** eye"; UBERON calls it **eye**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000568` (1 mention) - the report calls it "Bilateral microphthalmia"; HP calls it **Microphthalmia**
- `HP:0008897` (1 mention) - the report calls it "Growth problems / postnatal growth retardation"; HP calls it **Postnatal growth retardation**
- `HP:0010626` (1 mention) - the report calls it "Anterior pituitary hypoplasia"; HP calls it **Anterior pituitary agenesis**
- `HP:0001273` (1 mention) - the report calls it "Corpus callosum anomalies"; HP calls it **Abnormal corpus callosum morphology**, and lists "Corpus callosum abnormality" among its other names
- `GO:0043010` (1 mention) - the report calls it "Suggested GO terms:** camera-type eye development"; GO calls it **camera-type eye development**
- `GO:0005634` (1 mention) - the report calls it "Subcellular:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0008799` (3 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.