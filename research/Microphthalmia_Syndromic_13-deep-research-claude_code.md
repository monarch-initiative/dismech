---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:00:20.744588'
end_time: '2026-12-05T05:02:29.562784'
duration_seconds: 128.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microphthalmia, Syndromic 13
  mondo_id: MONDO:0010485
  category: Mendelian
  causal_genes: HMGB3
  omim_id: OMIM:300915
  synonyms: microphthalmia, syndromic type 13; X-linked colobomatous microphthalmia-microcephaly-short
    stature-psychomotor retardation syndrome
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
  num_turns: 17
  total_cost_usd: 0.6762355
  session_id: 8083a4a2-83d2-4f57-9fd9-653347c0b50c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 16
  retrieval_calls: 14
  assistant_text_blocks: 2
citation_count: 25
reference_validation:
  total_references: 9
  verified: 6
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  quotes_not_checkable: 2
  relevance_assessed: 6
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 1
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: DOID:0111811
    reported_labels:
    - Disease Ontology
    ontology_label: syndromic microphthalmia 13
  - term_id: MONDO:0010485
    reported_labels:
    - MONDO
    ontology_label: X-linked colobomatous microphthalmia-microcephaly-intellectual
      disability-short stature syndrome
  - term_id: HP:0001772
    reported_labels:
    - talipes/pes varus; verify exact term
    ontology_label: Talipes equinovalgus
  labels_variant: 4
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microphthalmia, Syndromic 13
- **MONDO ID:** MONDO:0010485 (if available)
- **Causal gene(s):** HMGB3
- **OMIM:** OMIM:300915
- **Synonyms:** microphthalmia, syndromic type 13; X-linked colobomatous microphthalmia-microcephaly-short stature-psychomotor retardation syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microphthalmia, Syndromic 13** covering all of the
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

Still researching — gathering PMIDs for the HMGB3 functional and animal-model papers before writing the report.

**Interpretation:** This report covers MCOPS13 (OMIM:300915), the X-linked syndrome caused by **HMGB3** (Xq28). It is not about other syndromic microphthalmias with similar numbers. Bash/E-utilities access was not approved in this session, so everything below comes from web searches of PubMed, JAMA, MedGen, PanelApp, MGI, PMC and similar sources. Where an identifier or fact could not be retrieved, the report says so.

---

# Microphthalmia, Syndromic 13 (MCOPS13): Research Report

## 1. Disease Information

**Overview.** MCOPS13 is a very rare X-linked syndromic form of microphthalmia. Its causal gene is **HMGB3** (high-mobility group box 3) at Xq28. It is described as "syndromic microphthalmia characterized by colobomatous microphthalmia, microcephaly, short stature, and psychomotor retardation" (Disease Ontology/MGI: https://informatics.jax.org/disease/OMIM:300915; https://disease-ontology.org/term/DOID:0111811/owl). The gene–disease link rests on **one family**. Scott et al. (2014) used whole-genome and X-exome sequencing to find a frameshift variant in HMGB3 (PMID 24993872; https://www.pubmed.gov/24993872/).

**Identifiers**

| Resource | ID | Source / status |
|---|---|---|
| OMIM (phenotype) | 300915 | MGI, KEGG, LOVD (https://databases.lovd.nl/shared/diseases/02205) |
| OMIM (gene HMGB3) | 300193 | Review table (https://pmc.ncbi.nlm.nih.gov/articles/PMC5386421/table/tbl2) |
| MONDO | MONDO:0010485 | Given in the request; **not independently verified here** |
| Orphanet | ORPHA:431140 | Reported in search summary of MedGen/NORD; Orphanet page not directly retrieved |
| Disease Ontology | DOID:0111811 | https://zfin.org/DOID:0111811 |
| MedGen | UID 813072 (C4255043 in DisGeNET) | https://https.ncbi.nlm.nih.gov/medgen/813072; https://www.disgenet.org/browser/0/1/1/C4255043/ |
| GTR condition | C3806742 (X-linked colobomatous microphthalmia–microcephaly–ID–short stature syndrome) | https://ncbi.nlm.nih.gov/gtr/conditions/C3806742 |
| KEGG Disease | H02170 (syndromic microphthalmia group) | https://www.kegg.jp/entry/H02170 |
| NCBI Gene (HMGB3) | 3149 | https://www.ncbi.nlm.nih.gov/gene/3149 |
| ICD-10 / ICD-11 / MeSH | No specific code retrieved. The nearest general category is congenital microphthalmos (ICD-10 Q11.2), from general knowledge and **not verified** | — |

**Synonyms:** MCOPS13; microphthalmia, syndromic type 13; colobomatous microphthalmia with microcephaly, short stature, and psychomotor retardation; X-linked colobomatous microphthalmia–microcephaly–intellectual disability–short stature syndrome; "Maine microphthalmos" (MedGen; NORD https://rarediseases.org/mondo-disease/x-linked-colobomatous-microphthalmia-microcephaly-intellectual-disability-short-stature-syndrome/).

**Data source type:** All knowledge comes from one family pedigree report plus aggregated database entries (OMIM, Orphanet, MedGen, PanelApp). No EHR or cohort data exist.

## 2. Etiology

- **Causal factor:** A germline, hemizygous loss-of-function/altered-function frameshift in HMGB3, c.477_478insTA (p.Lys161Ilefs*54). It was found in the proband and his carrier mother "but not in the unrelated patients" (13 unrelated males with similar phenotypes were screened) (PMID 24993872).
- **Genetic risk factors:** Only this one variant is known. The authors also "were unable to identify HMGB3 mutations in other patients with microphthalmia phenotypes, and thus the condition reported here is rare" (JAMA full-text listing: https://jamanetwork.com/journals/jamaophthalmology/fullarticle/1884254).
- **Risk factors in general:** Male sex (X-linked) and a carrier mother.
- **Environmental risk factors, protective factors, gene–environment interactions:** None reported. Not applicable or no data.
- **Possibly relevant HMGB3 literature, not on MCOPS13 itself:** A 2023 study reported hemizygous HMGB3 variants among X-linked genes associated with **early-onset high myopia**. That is a different ocular phenotype, and the HMGB3–myopia link is not established (BMC Med Genomics 2023, https://link.springer.com/article/10.1186/s12920-023-01665-x).

## 3. Phenotypes

The features come from the single family (PMID 24993872) and the Orphanet/NORD summaries. Per-patient frequencies are **not available**. The core features were present in the affected males reported.

| Phenotype | HPO term (suggested) | Onset | Notes / source |
|---|---|---|---|
| Microphthalmia | HP:0000568 Microphthalmia | Congenital | Core (PMID 24993872) |
| Coloboma (uveal/chorioretinal) | HP:0000589 Coloboma | Congenital | Core: "colobomatous microphthalmia" (DO/MGI) |
| Microcephaly | HP:0000252 Microcephaly | Congenital/infancy | Core (PMID 24993872) |
| Intellectual disability / psychomotor retardation | HP:0001249 Intellectual disability; HP:0001263 Global developmental delay | Infancy/childhood | Core (PMID 24993872) |
| Short stature | HP:0004322 Short stature | Childhood | Core (PMID 24993872) |
| Pendular nystagmus | HP:0012043 Pendular nystagmus | Infancy | NORD/Orphanet summary |
| Esotropia | HP:0000565 Esotropia | Childhood | NORD/Orphanet |
| Ptosis | HP:0000508 Ptosis | Congenital | NORD/Orphanet |
| Kyphoscoliosis | HP:0002751 Kyphoscoliosis | Childhood | NORD/Orphanet |
| Anteverted pinnae with minimal convolutions | HP:0040080 Anteverted ears; HP:0008551 Microtia / simple ear (approximate) | Congenital | NORD/Orphanet |
| Diastema of incisors | HP:0000699 Diastema | Childhood | NORD/Orphanet |
| Congenital pes varus | HP:0001772 (talipes/pes varus; verify exact term) | Congenital | NORD/Orphanet |

- **Severity and progression:** The structural eye, brain-size and facial anomalies are developmental and congenital. They are likely static. Progression data are **not available**.
- **Quality of life:** No QoL instrument data exist. The likely impacts (inferred) are visual impairment from microphthalmia, coloboma and nystagmus, and lifelong intellectual disability.

## 4. Genetic/Molecular Information

- **Gene:** HMGB3, Xq28. NCBI Gene 3149. OMIM *300193. UniProt O15347. HGNC ID not retrieved in this session.
  - The protein has about 200 amino acids and belongs to the HMG1/2 family. It is "highly expressed in the embryo and barely detectable in adult tissues" (GeneCards/NCBI summaries: https://www.genecards.org/card/HMGB3).
  - It is a DNA-binding architectural protein with two HMG boxes. "HMG-box A demonstrates a remarkable ability to recognize pre-bent DNA regions, while HMG-box B is able to bend linear DNA more effectively" (Structure and Functions of HMGB3 Protein, 2024 review, PMC11276821: https://pmc.ncbi.nlm.nih.gov/articles/PMC11276821/).
- **Pathogenic variant:** NM_005342-based c.477_478insTA, p.Lys161Ilefs*54. This is a 2-bp insertion causing a frameshift with delayed termination, so it extends or replaces the C-terminus rather than truncating early.
  - It was confirmed by three orthogonal methods and segregated as X-linked.
  - The authors' quote: the mutation "alters an evolutionarily conserved region of the HMGB3 protein from a negatively charged polyglutamic acid tract to a positively charged arginine-rich motif that is likely to interfere with normal protein function" (PMID 24993872).
  - **ACMG classification / ClinVar:** ClinVar was not retrieved.
  - **Population frequency:** gnomAD was not retrieved. The variant was absent from the screened controls described.
  - **Origin:** Germline, maternally inherited.
- **Functional consequence:** Not tested experimentally. The authors proposed altered function through loss of the acidic C-terminal tail and gain of a basic tail. Whether this is loss of function, dominant-negative or neomorphic is **unknown**.
- **Gene curation:** Genomics England PanelApp lists HMGB3 under "Structural eye disease" as **Amber** (moderate evidence), upgraded from Red, with the evidence noted as "one family with colobomatous microphthalmia." Inheritance is given as X-linked, with heterozygous females possibly affected, usually more mildly (https://panelapp.genomicsengland.co.uk/panels/509/gene/HMGB3).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. Not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain.** Steps 3–6 are inferred mainly from animal and in vitro data and have not been shown in humans.

1. A germline HMGB3 frameshift (c.477_478insTA) **leads to** a protein whose conserved acidic polyglutamate C-terminal tail is replaced by an arginine-rich basic tail (PMID 24993872; predicted from sequence).
2. The altered tail **is predicted to result in** abnormal DNA/nucleosome binding or regulation by the HMG boxes. In HMGB proteins the acidic tail normally modulates the DNA binding of the HMG boxes (*inferred; no functional assay*).
3. Loss of normal HMGB3 activity in embryonic progenitors **leads to** reduced transcriptional support of proliferation genes. In Xenopus, Xhmgb3 "is recruited around the promoter region of c-myc to enhance c-myc transcription" (Terada et al., Dev Biol 2006;291:398-412, doi:10.1016/j.ydbio.2005.12.029; PMID not confirmed in this session).
4. Reduced proliferation of retinal and neural progenitors **results in** smaller eye and brain size. In Xenopus, "morpholino-oligo-mediated knock down of Xhmgb3 reduces eye and brain sizes," and overexpression enlarges them (Terada 2006).
   - **Branch A (eye):** Hmgb3 acts downstream of the eye-field transcription factor Rax/Rx1. Rax/Rx "is essential for cell proliferation in the developing eye and brain" (Terada 2006). A Ubc9–hmgb3 sumoylation complex represses cell-cycle exit of retinal progenitors through p27Xic1 (PMID 20801111). This **leads to** microphthalmia. Failure of optic fissure closure (coloboma) is *inferred* to follow from abnormal growth of the optic cup.
   - **Branch B (brain):** Reduced neural progenitor proliferation **leads to** microcephaly and then intellectual disability (*inferred from the Xenopus brain phenotype*).
   - **Branch C (growth/skeleton):** Short stature and kyphoscoliosis have no mechanistic data (*unknown*).
5. Possible stem/progenitor balance and Wnt effects: in mouse haematopoiesis, Hmgb3 loss biases stem cells toward self-renewal, with "constitutive activation of the canonical Wnt signaling pathway" (PMID 16945912). Its relevance to eye development is **speculative**.

**Ontology suggestions**
- **GO biological processes:** camera-type eye development (GO:0043010); regulation of neural precursor cell proliferation (GO:2000177); DNA binding, bending (GO:0008301); chromatin organization (GO:0006325); regulation of transcription by RNA polymerase II (GO:0006357); canonical Wnt signaling pathway regulation (GO:0060828).
- **CL cell types:** retinal progenitor cell (CL:0002672); neural progenitor cell (CL:0011020); hematopoietic stem cell (CL:0000037, mouse model).
- **GO cellular component:** nucleus (GO:0005634); chromatin (GO:0000785).

**Omics, single-cell and CRISPR screens:** No disease-specific data. A functional screen identified Hmgb3 as an effector of HSC activity (PMID 19379700; https://pubmed.ncbi.nlm.nih.gov/19379700/).

## 7. Anatomical Structures Affected

- **Primary:** eye (UBERON:0000970), including the optic cup/choroid fissure region (coloboma) and the uvea/retina (UBERON:0000966). Brain (UBERON:0000955) is reduced in size.
- **Secondary:** skeletal system (vertebral column, UBERON:0001130, for kyphoscoliosis); external ear (UBERON:0001691); teeth/incisors (UBERON:0001098); foot (UBERON:0002387).
- **Body systems:** visual, nervous, skeletal and growth.
- **Subcellular:** nucleus and chromatin.
- **Lateralization:** Not reported for this family. Microphthalmia and coloboma can be bilateral or asymmetric in general.

## 8. Temporal Development

- **Onset:** Congenital. The structural defects arise during embryogenesis, during optic vesicle and cup formation and optic fissure closure (*inferred critical period*, roughly weeks 4–8 of human gestation).
- **Course:** Static developmental anomalies, with lifelong neurodevelopmental disability. There is no remission. Natural-history data are **not available**.

## 9. Inheritance and Population

- **Inheritance:** X-linked recessive (MedGen, Orphanet). PanelApp notes that heterozygous females may be affected, usually more mildly.
- **Penetrance and expressivity:** Unknown. There is one family, and the carrier mother was described only as a "carrier" in the abstract.
- **Anticipation, mosaicism, founder effects, consanguinity:** None reported. The "Maine" synonym suggests the family came from Maine, USA, but this is inferred from the name only.
- **Prevalence:** Unknown, under 1/1,000,000. There is a single reported family. Background figures for the wider category: microphthalmia about 1/7,000 births and combined anophthalmia/microphthalmia/coloboma 3–30/100,000 (Orphanet-derived summary; general, not specific to MCOPS13).
- **Sex ratio:** Affected individuals reported are male.

## 10. Diagnostics

- **Clinical work-up:** Ophthalmic examination, ocular ultrasound for axial length, brain MRI, and growth and developmental assessment. These are standard for MAC (microphthalmia–anophthalmia–coloboma) evaluation; there are no disease-specific criteria.
- **Genetic testing:**
  - HMGB3 is included in structural eye disease panels, such as Genomics England PanelApp panel 509 (Amber).
  - Exome or genome sequencing is appropriate. The original diagnosis used WGS plus X-exome sequencing (PMID 24993872).
  - Carrier testing of mothers can be done by Sanger sequencing.
  - CMA is useful to exclude Xq28 copy-number variants in the differential.
- **Biomarkers, omics diagnostics:** None.
- **Differential diagnosis:** Other X-linked syndromic microphthalmias, including BCOR (Lenz/OFCD), HCCS (MLS), NAA10 (MCOPS1), and HMGB3 as a fourth X-linked gene (https://orca.cardiff.ac.uk/id/eprint/122999/3/444.full.pdf). Also consider PQBP1 (Renpenning), SOX2, OTX2 and PAX6 MAC.
- **Screening:** No newborn screening. Prenatal or cascade carrier testing is possible once a familial variant is known.

## 11. Outcome/Prognosis

No survival or mortality data exist. The expected morbidity (inferred) is permanent visual impairment plus intellectual disability and short stature. No prognostic biomarkers are known.

## 12. Treatment

There is no disease-specific or disease-modifying therapy, and no clinical trials (none identified). Management is supportive and follows general MAC care (no MCOPS13-specific guideline retrieved):
- low-vision services (NCIT: Visual Rehabilitation);
- ocular prosthesis/conformers for severe microphthalmia, and strabismus or ptosis surgery (NCIT: Ophthalmologic Surgical Procedure);
- early intervention, special education, PT/OT/speech therapy (NCIT: Physical Therapy C16775 / Occupational Therapy, to verify);
- orthopaedic management of kyphoscoliosis and pes varus;
- dental care for diastema.

There are no pharmacogenomic considerations and no gene, cell or RNA therapies.

## 13. Prevention

Primary prevention is not applicable. Options are genetic counseling and carrier testing of female relatives in the known family. Carrier mothers have a 50% risk of passing the variant to each child, so sons have a 50% chance of being affected. Prenatal diagnosis or PGT is possible for the familial variant (standard X-linked counseling principles; not MCOPS13-specific literature).

## 14. Other Species / Natural Disease

- No naturally occurring HMGB3-associated microphthalmia was identified in animals. OMIA was not retrieved.
- **Orthologs:** mouse *Hmgb3* (MGI:1098219; https://www.informatics.jax.org/marker/MGI:1098219); Xenopus laevis *hmgb3* (Terada 2006); zebrafish *hmgb3a* (ZFIN pub ZDB-PUB-120724-26).
- **Conservation:** The C-terminal acidic region disrupted in the human family is "evolutionarily conserved" (PMID 24993872).

## 15. Model Organisms

| Model | Allele / method | Phenotype | Recapitulation |
|---|---|---|---|
| Mouse (*Mus musculus*, NCBITaxon:10090) | *Hmgb3^tm1Dmb* knockout (coding exons replaced by PGK-neo; MGI:3574779) | "Viable and hematologically normal except for a mild erythrocythemia." Normal HSC numbers but fewer CLPs/CMPs. Wnt activation in HSCs. Faster recovery after 5-FU (PMID 16945912; Nemeth et al. Blood 2005, https://scilit.com/publications/03595535dd9f7d173e228e1e308fe755) | **Poor.** No eye or brain phenotype was reported, which suggests possible redundancy with other Hmgb genes or species differences. A null may not model the human frameshift, which could act by a different mechanism. |
| *Xenopus laevis* (NCBITaxon:8355) | Morpholino knockdown and mRNA overexpression | Knockdown reduces eye and brain size; overexpression enlarges them; acts downstream of Rax; enhances c-myc (Terada 2006) | **Good** for microphthalmia and microcephaly |
| *Xenopus laevis* | Ubc9–hmgb3 interaction | Sumoylation controls retinal progenitor proliferation through p27Xic1 (PMID 20801111) | Mechanistic, retina |
| Zebrafish / Xenopus | hmgb3 in early embryos | Acts as a repressor in mesoderm formation and dorsoventral patterning (Cao et al.; ZFIN ZDB-PUB-120724-26) | Not eye-specific |

Resources: MGI, ZFIN, Xenbase. No human iPSC or organoid models of MCOPS13 were identified.

---

## Evidence gaps

- There is a single family, with no replication, no functional testing of the human variant, and no per-feature frequencies.
- Not retrieved in this session: ClinVar classification, gnomAD frequency, HGNC ID, the Terada 2006 PMID, the Orphanet page itself, ICD and MeSH codes, and the 1990s-era original clinical description implied by the "Maine microphthalmos" name.
- Clinicians should treat HMGB3 as a provisional or moderate-evidence gene (PanelApp Amber).

## Key sources

- Scott AF et al. JAMA Ophthalmol 2014;132(10):1215-20. PMID 24993872. https://www.pubmed.gov/24993872/ ; https://jamanetwork.com/journals/jamaophthalmology/fullarticle/1884254
- Nemeth MJ, Kirby MR, Bodine DM. PNAS 2006;103:13783-8. PMID 16945912. https://pmc.ncbi.nlm.nih.gov/articles/PMC1564268
- Nemeth MJ et al. Blood 2005 (Hmgb3 deficiency and progenitors). https://scilit.com/publications/03595535dd9f7d173e228e1e308fe755
- Terada K et al. Dev Biol 2006;291:398-412. doi:10.1016/j.ydbio.2005.12.029. https://ouci.dntb.gov.ua/works/4LKwdGw7
- Sumoylation/Ubc9–hmgb3 in Xenopus retina. PMID 20801111. https://pubmed.ncbi.nlm.nih.gov/20801111
- Functional screen for HSC effectors. PMID 19379700. https://pubmed.ncbi.nlm.nih.gov/19379700/
- Structure and Functions of HMGB3 Protein (2024 review). https://pmc.ncbi.nlm.nih.gov/articles/PMC11276821/
- Genomics England PanelApp, HMGB3. https://panelapp.genomicsengland.co.uk/panels/509/gene/HMGB3
- MGI disease OMIM:300915. https://informatics.jax.org/disease/OMIM:300915 ; MGI allele MGI:3574779. https://www.informatics.jax.org/allele/MGI:3574779
- MedGen 813072. https://https.ncbi.nlm.nih.gov/medgen/813072 ; GTR C3806742. https://ncbi.nlm.nih.gov/gtr/conditions/C3806742
- NORD/GARD. https://rarediseases.org/mondo-disease/x-linked-colobomatous-microphthalmia-microcephaly-intellectual-disability-short-stature-syndrome/
- KEGG H02170. https://www.kegg.jp/entry/H02170 ; LOVD disease 02205. https://databases.lovd.nl/shared/diseases/02205
- Review table of microphthalmia genes. https://pmc.ncbi.nlm.nih.gov/articles/PMC5386421/table/tbl2
- NAA10 X-linked syndromic microphthalmia paper (X-linked gene list). https://orca.cardiff.ac.uk/id/eprint/122999/3/444.full.pdf
- X-linked early-onset high myopia, BMC Med Genomics 2023. https://link.springer.com/article/10.1186/s12920-023-01665-x

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 6 |
| On topic | 2 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC11276821`: "HMG-box A demonstrates a remarkable ability to recognize pre-bent DNA regions, while HMG-box B is able to bend linear DNA more effectively"
  - The PMC ID service was unreachable, so the quote was not checked
- `DOI:10.1016/j.ydbio.2005.12.029`: "is recruited around the promoter region of c-myc to enhance c-myc transcription"
  - Reference resolved but exposes no abstract or full text to search

6 of 9 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 8 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0111811` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **syndromic microphthalmia 13**
- `MONDO:0010485` (1 mention) - the report calls it "MONDO"; MONDO calls it **X-linked colobomatous microphthalmia-microcephaly-intellectual disability-short stature syndrome**
- `HP:0001772` (1 mention) - the report calls it "talipes/pes varus; verify exact term"; HP calls it **Talipes equinovalgus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0043010` (1 mention) - the report calls it "GO biological processes:** camera-type eye development"; GO calls it **camera-type eye development**
- `CL:0002672` (1 mention) - the report calls it "CL cell types:** retinal progenitor cell"; CL calls it **retinal progenitor cell**
- `GO:0005634` (1 mention) - the report calls it "GO cellular component:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names
- `UBERON:0000970` (1 mention) - the report calls it "Primary:** eye"; UBERON calls it **eye**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.