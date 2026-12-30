---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T19:48:08.469997'
end_time: '2026-12-01T19:58:30.266842'
duration_seconds: 621.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Rabin-Pappas Syndrome
  mondo_id: MONDO:0035706
  category: Mendelian
  causal_genes: SETD2
  omim_id: not recorded
  synonyms: RAPAS; SETD2-related microcephaly-severe intellectual disability-multiple
    congenital anomalies syndrome; SETD2 neurodevelopmental disorder with multiple
    congenital anomalies; SETD2-NDD with MCA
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 10
  num_turns: 24
  total_cost_usd: 2.36400338
  session_id: d11461e8-00bf-445c-ae8e-8dbdc797639d
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 42
  retrieval_calls: 39
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 22
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0035706
    reported_labels:
    - MONDO
    ontology_label: SETD2-related microcephaly-severe intellectual disability-multiple
      congenital anomalies syndrome
  labels_variant: 4
  unresolvable_prefixes:
  - ORPHA
  service_unreachable: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Rabin-Pappas Syndrome
- **MONDO ID:** MONDO:0035706 (if available)
- **Causal gene(s):** SETD2
- **OMIM:** not recorded
- **Synonyms:** RAPAS; SETD2-related microcephaly-severe intellectual disability-multiple congenital anomalies syndrome; SETD2 neurodevelopmental disorder with multiple congenital anomalies; SETD2-NDD with MCA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Rabin-Pappas Syndrome** covering all of the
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

I'm reading the original Rabin 2020 paper from the downloaded PDF, then pulling in the later case reviews.

# Rabin-Pappas Syndrome (RAPAS; SETD2-related microcephaly, severe intellectual disability and multiple congenital anomalies syndrome; MONDO:0035706): Research Report

**Scope and access limits.** This report covers the disease defined by MONDO:0035706, caused by the recurrent heterozygous germline *de novo* *SETD2* variant c.5218C>T p.(Arg1740Trp). It is a different condition from two others caused by the same gene: Luscan-Lumish syndrome (LLS), caused by *SETD2* loss-of-function variants, and the milder disorder caused by p.(Arg1740Gln), also called MRD70. Several sources could not be read in full:
- **GeneReviews "SETD2 Neurodevelopmental Disorders"** (PMID 34978780): NCBI served a bot-check page. Only its Europe PMC metadata and abstract were read, so the GeneReviews content below is paraphrased.
- **OMIM #620155:** read through a mirror and paraphrased.
- **Rabin et al. 2020** (PMID 32710489), the paper that defined the syndrome: read in full from the publisher PDF. All direct quotes come from it unless stated otherwise.
- **Ontology IDs:** HPO IDs are given only where Rabin's Table 1 prints them. GO, CL, UBERON, NCIT and CHEBI terms are given as **labels only**, because their IDs were not looked up in this session.

---

## 1. Disease Information

**Overview.** RAPAS is an autosomal dominant syndrome affecting many organ systems. It is caused by a heterozygous *de novo* missense variant in ***SETD2*** (3p21.31; gene MIM 612778), specifically c.5218C>T p.(Arg1740Trp) (NM_014159.6). OMIM describes it as a multisystem disorder with:
- severely impaired global development from infancy;
- feeding difficulty with failure to thrive;
- small head circumference;
- dysmorphic facial features;
- no independent walking and no meaningful speech;
- variable seizures, hearing loss, eye defects, brain malformations, and skeletal, genitourinary and cardiac anomalies.

Source: OMIM #620155, created 12/08/2022 by C.L. Kniffin ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/620155); [omim.org](https://omim.org/entry/620155)).

Key quote from the defining paper (Rabin et al. 2020, *Am J Med Genet A* 182:2037–2048, **PMID 32710489**, DOI 10.1002/ajmg.a.61724):
> "The phenotype of Group 1 includes microcephaly, profound intellectual disability, congenital anomalies affecting several organ systems, and similar facial features… the features observed in Group 1 suggest a new clinically recognizable syndrome uniquely associated with the heterozygous variant c.5218C>T p.(Arg1740Trp) in SETD2."

**Identifiers**

| Resource | ID | Provenance |
|---|---|---|
| MONDO | MONDO:0035706 | Given in the template; matched by an aggregator ([DrugMAP](https://drugmap.idrblab.net/data/disease/details/DISQSY1T)) |
| OMIM | **620155** (Rabin-Pappas syndrome; RAPAS); gene *612778; allelic variant .0005 = R1740W | Confirmed (OMIM mirror). The template says "not recorded", but the entry exists. |
| Orphanet | ORPHA:597743, "SETD2-related microcephaly-severe intellectual disability-multiple congenital anomalies syndrome" | Seen only on an aggregator; not checked on orpha.net |
| UMLS | C5681587 | Aggregator only |
| MedGen | Two different IDs appeared in search results (1824042 and 1843293); unresolved | Not verified |
| ClinVar variant | VCV000388568 (c.5218C>T) | Cited in Rabin 2020; also [ClinVar 388568](https://ncbi.nlm.nih.gov/clinvar/variation/388568/) |
| GeneReviews | NBK575927 / PMID 34978780 (Pappas J, Rabin R) | Europe PMC metadata |
| ICD-10/ICD-11, MeSH | No disease-specific code or heading found | Not retrieved |

**Synonyms:** RAPAS; SETD2-related microcephaly-severe intellectual disability-multiple congenital anomalies syndrome; SETD2 neurodevelopmental disorder with multiple congenital anomalies (SETD2-NDD with MCA; the GeneReviews term); "Group 1" or "Type 1" codon 1740 SETD2 disorder (Rabin 2020; Lee 2023).

**Data source type.** All knowledge comes from published case series of individual patients:
- Rabin 2020: 12 patients identified through clinical genetics services, GeneDx, Ambry, GeneMatcher, DDD and the 100,000 Genomes Project.
- Lee et al. 2023: methylation follow-up of 4 of those 12.

These were described retrospectively. There are no EHR-scale or registry data.

---

## 2. Etiology

- **Causal factor:** a germline heterozygous missense variant in *SETD2*. Rabin 2020: "Group 1 consists of 12 individuals with heterozygous variant c.5218C>T p.(Arg1740Trp)". All variants in the published cases are *de novo* (Rabin 2020, Table 1: "Autosomal dominant, all de novo").
- **Allelic disorders at the same codon or gene:**
  - **p.(Arg1740Gln)**, c.5219G>A: "moderate to severe intellectual disability, low normal head circumference, and absence of additional major congenital anomalies" (Rabin 2020, Group 2, n=3).
  - **Loss-of-function variants** cause LLS, "characterized by overgrowth, neurodevelopmental features, and absence of overt congenital anomalies" (Rabin 2020).
  - Parra et al. 2023 (*Genes* 14:1179, **PMID 37372360**) call LLS, MRD70 and RAPAS "allelic". They also report two patients with RAPAS-like features but other variants: p.Glu1718Lys and p.Asp2251Glu.
- **Genetic risk factors:** no risk factor beyond the causal variant is known. The variant is absent from gnomAD (Rabin 2020).
- **Environmental risk factors, protective factors, gene–environment interactions:** none reported. **Not applicable** for a disease caused by a single *de novo* variant. Advanced parental age has not been studied.
- **Modifier genes:** none reported.

---

## 3. Phenotypes

**Source of frequencies.** Rabin 2020 Table 1 (n=12, p.Arg1740Trp) unless noted. The 4 RAPAS patients in Lee 2023 (*Hum Mol Genet* 32:3123, **PMID 37166351**) are Rabin patients 4, 7, 9 and 11, so they are not counted separately. Parra 2023's "RAPAS n=14" adds the two non-R1740W cases.

**Onset and course.** Onset is congenital or neonatal. Severity is severe to profound. Microcephaly is progressive; the condition is otherwise static apart from complications.

**Internal inconsistencies in Rabin's Table 1** (reported as printed):
- Two rows show "9/12 (100%)" and "8/12 (100%)".
- The table row "optic nerve hypoplasia" appears in the text as "optic nerve coloboma".
- The text says "Eight… had mixed hearing loss", but the table gives sensorineural 6/8 and conductive 7/8.

| Phenotype | HPO (from Rabin Table 1 where shown) | Frequency (R1740W) | Notes |
|---|---|---|---|
| Intellectual disability / global developmental delay | HP:0001249 / HP:0001263 | 12/12 (100%) | Profound. "None of the patients in Group 1 achieved speech or independent walking." |
| Absent speech; inability to walk | labels only | 12/12 | Same quote |
| Microcephaly | HP:0000252 | 12/12 | 8 had normal head circumference at birth and 2 were microcephalic at birth. "As the children became older, microcephaly was progressive and was at least 2.5 SD below the mean." Three patients reached < −4 SD. |
| Hypotonia | HP:0001290 | 12/12 | |
| Seizures | HP:0001250 | 7/12 (58%) | OMIM describes many as refractory |
| Failure to thrive in infancy | HP:0001531 | 12/12 | "the majority required gastrostomy tube or nasogastric (NG) tube" |
| Feeding difficulties | HP:0011968 | 12/12 | |
| Overgrowth / obesity | HP:0001548 / HP:0001513 | 0/12 | Distinguishes RAPAS from LLS |
| Cerebellar hypoplasia | HP:0001321 | 12/12 | Pontocerebellar hypoplasia; large fluid-filled posterior fossa |
| Corpus callosum hypoplasia | HP:0002079 | 9/12 (printed as "100%") | |
| Pons hypoplasia | HP:0012110 | 8/12 (printed as "100%") | |
| Shallow sulci, ventriculomegaly | labels only | text says MRI/CT abnormal in "all individuals" | Figure 3 also shows mega cisterna magna, persistent Blake's pouch cysts, and abnormal anteroposterior midbrain–hindbrain patterning |
| Retinal telangiectasia (Coats-like) | HP:0007763 | 8/10 | "All patients evaluated at greater than 2 months of age (10/12) developed ophthalmic abnormalities" |
| Retinal detachment | HP:0000541 | 5/10 | |
| Optic nerve hypoplasia/coloboma | HP:0000609 | 3/10 | |
| Cataract | HP:0000518 | 2/10 | |
| Sensorineural hearing loss | HP:0000407 | 6/8 | |
| Conductive hearing loss | HP:0000405 | 7/8 | |
| Hypoventilation | HP:0002791 | 9/12 | "Ten of 12 patients had respiratory abnormalities beginning in their early infancy." 3 needed tracheostomy; 2 needed night-time oxygen |
| Tracheomalacia | HP:0002779 | 2/12 | Aspiration and sleep apnea also reported |
| Hyponatremia | HP:0002902 | 8/12 | "initially concerning for… SIADH, but ultimately treated with sodium supplementation" |
| Congenital heart defect | HP:0001627 | 11/12 | VSD, ASD, aortic valve abnormalities |
| Genitourinary anomalies | HP:0000119 | 11/12 | Dilated collecting system, multicystic dysplastic kidneys. All 5 males had cryptorchidism (3 with shawl scrotum). 2 females had an anteriorly placed anus. |
| Skeletal abnormalities | HP:0000924 | 12/12 | Proximally implanted triphalangeal thumbs, broad proximally implanted halluces, hypoplastic distal phalanges and nails, camptodactyly. Also hip dysplasia, contractures, thoracic dysplasia, scoliosis, craniosynostosis (9/12 had non-hand skeletal anomalies). |
| Hypertelorism | HP:0000316 | 12/12 | |
| Micrognathia | HP:0000347 | 12/12 | |
| Highly arched eyebrows | HP:0002553 | 11/12 | |
| Broad nasal tip | HP:0000455 | 9/12 | |
| Low-hanging columella | HP:0009765 | 9/12 | |
| Wide nasal bridge | HP:0000431 | 9/12 | |
| Maxillary hypoplasia / midface retrusion | HP:0000327 / HP:0011800 | 8/12 | |
| Short palpebral fissures | HP:0012745 | 8/12 | |
| Upslanted palpebral fissures | HP:0000582 | 5/7 | |
| Periorbital fullness | HP:0000629 | 8/12 | |
| Autism | HP:0000717 | 0/12 | Probably not assessable given the profound impairment |
| Prematurity; maternal preeclampsia | labels only | 9/12 preterm; preeclampsia in 4 of those mothers | Rabin 2020 text |
| Hypothyroidism (acquired); hypothalamic hamartoma | labels only | 1/12 each | Rabin 2020 text |
| Neoplasm | labels only | 1 of the 4 R1740W patients in Lee 2023 | Metastatic chondroblastic osteosarcoma at about age 15 (Lee 2023) |

**Quality of life.** No EQ-5D, SF-36 or PROMIS data exist. The functional impact is inferred from the phenotype: total dependence for mobility and communication, tube feeding in most, and airway support in some.

---

## 4. Genetic / Molecular Information

- **Gene:** *SETD2*, SET domain containing 2, histone lysine methyltransferase.
  - HGNC:18420; NCBI Gene 29072; Ensembl ENSG00000181555; UniProt Q9BYW2; 3p21.31 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/29072); [HPA](https://www.proteinatlas.org/ENSG00000181555-SETD2/summary/gene)).
  - Gene MIM 612778 (OMIM).
- **Variant:**
  - NM_014159.6:c.5218C>T, p.(Arg1740Trp), exon 10; OMIM allelic variant 612778.0005; ClinVar VCV000388568.
  - Classified pathogenic in ClinVar and reported there as recurrent *de novo*. This comes from a search summary of ClinVar RCV001267684, not a direct read.
  - Missense; germline; *de novo* in all reported cases.
- **Population frequency:** absent from gnomAD (Rabin 2020).
- **Somatic occurrence:** "In the Cosmic database, the c.5218C > T p.(Arg1740Trp) variant was recorded four times in a variety of tumors" (Rabin 2020).
- **Protein context** (Rabin 2020):
  - "This codon is caudal from the catalytic SET methyltransferase domain mapped to amino acids 1,550–1,667".
  - Codon 1740 "is downstream of the region that includes codons 1418–1714 of SETD2; this region is suggested as the domain that interacts with TUBA1A".
  - Arg1740 is "all identical" across vertebrates in the conservation alignment (Fig. 6b).
  - Lee 2023 placed Arg1740 on the surface of a "DAS" domain in an AlphaFold model. This detail comes from a search summary and is not verified.
- **Functional consequence:** not determined experimentally.
  - Rabin 2020: "While LLS is likely due to loss of function of SETD2, the clinical features seen in individuals with variants affecting codon 1740 are more severe suggesting an alternative mechanism, such as gain of function, effects on epigenetic regulation, or posttranslational modification of the cytoskeleton."
  - Lee 2023 (abstract fragment): the authors "predict a gain-of-function mechanism for SETD2 codon 1740 pathogenic variants". This is a prediction, not a demonstration.
- **Modifier genes:** none known.
- **Epigenetic data (patient blood DNA methylation; Lee 2023, PMID 37166351)**, from more than 2 million CpGs:
  - The codon-1740 group (n=6) had 7,566 differentially methylated positions, mostly **hypermethylated** (6,777 hyper vs 789 hypo).
  - The LoF/LLS group had 778 positions, mostly **hypomethylated**.
  - Abstract fragments: "Both SETD2 subgroups demonstrated a methylation episignature"; "Within the codon 1740 subgroup, both the methylation changes and clinical phenotype were more severe".
- **Chromosomal abnormalities:** none. This is a single-nucleotide disorder.

---

## 5. Environmental Information

Environmental factors, lifestyle factors and infectious agents: **none known; not applicable.**

---

## 6. Mechanism / Pathophysiology

**Causal chain.** "Inferred" marks a step that has not been shown for R1740W.

1. A *de novo* c.5218C>T change in one *SETD2* allele **results in** substitution of a conserved arginine with tryptophan at residue 1740, just C-terminal to the SET/post-SET catalytic region (shown: Rabin 2020).
2. The substitution **is predicted to alter** SETD2 protein interactions or activity without destroying it, a proposed gain-of-function or neomorphic effect. *Inferred.* The evidence is that the phenotype is opposite to LoF (microcephaly versus macrocephaly), plus AlphaFold-based prediction (Rabin 2020; Lee 2023). No biochemical assay has been reported.
3. The altered SETD2 **leads to** genome-wide changes in the epigenome, a hypermethylation-dominant pattern that is the mirror image of the hypomethylation seen with LoF. This is *shown* in patient blood (Lee 2023). The link to altered H3K36me3 distribution and DNMT3A recruitment is *inferred*: Rabin 2020 draws an analogy to *NSD1*/*DNMT3A* and to the microcephalic dwarfism caused by *DNMT3A* gain of function.
   - **Branch (inferred):** a parallel effect on SETD2's non-histone substrate, α-tubulin K40 methylation, and so on cytoskeletal and mitotic function (Rabin 2020 hypothesis).
4. Epigenetic and/or cytoskeletal dysregulation **is hypothesized to cause** abnormal proliferation and differentiation of neural progenitors and other embryonic progenitors. *Inferred.* Preliminary evidence comes from isogenic hESC-derived cerebral organoids with "distinct" transcriptional and epigenetic dysregulation, reported in a conference abstract: Yeh et al. 2025, *Neuro-Oncol Adv* 7(Suppl 3):iii13, DOI 10.1093/noajnl/vdaf166.055.
5. Defective progenitor function **results in**:
   - (a) undergrowth of the brain: progressive microcephaly, cerebellar/pontine and callosal hypoplasia, and abnormal midbrain–hindbrain patterning;
   - (b) malformations of the heart, kidney/urinary tract, limbs and retinal vasculature;
   - (c) somatic undergrowth and failure to thrive.

   The link from progenitors to these outcomes is *inferred*. The malformations themselves are *shown*.
6. These structural lesions **lead to** the clinical picture:
   - profound ID, absence of speech and walking, epilepsy;
   - central or obstructive hypoventilation;
   - Coats-like exudative retinopathy causing retinal detachment and visual loss;
   - hearing loss;
   - feeding failure;
   - hyponatremia, of uncertain mechanism (SIADH was suspected but not confirmed).
7. **Possible late branch:** a constitutional *SETD2* defect **may predispose to** neoplasia. *Signal only*, based on one osteosarcoma (Lee 2023) and one hypothalamic hamartoma (Rabin 2020). *SETD2* is a known somatic tumour suppressor, and the variant has 4 COSMIC hits.

**Pathways and processes** (GO labels only; IDs not verified): histone H3-K36 trimethylation; regulation of DNA methylation; transcription elongation by RNA polymerase II (the SRI domain binds the phosphorylated Pol II CTD, per Rabin 2020); mRNA splicing regulation; DNA mismatch repair; microtubule cytoskeleton organization / α-tubulin methylation; forebrain development; regionalization of the cerebral cortex.

**Cell types** (CL labels only): neural progenitor cell; radial glial cell; cortical neuron; retinal vascular endothelial cell (*inferred* from Coats-like disease); nephron progenitor and cardiac progenitor cells (*inferred*).

**Molecular profiling:**
- Blood methylome: Lee 2023, as above.
- Transcriptomics, proteomics, metabolomics, single-cell or spatial data from patients: **none published**.
- CRISPR modelling: isogenic hESC organoids (preliminary abstract only).

**Related mouse data (loss-of-function, not R1740W).** Xu et al. 2021, *Sci Adv* 7:eaba1180, **PMID 33523829**:
- In a dorsal-forebrain *Setd2* knockout, *Setd2* is required for cortical arealization and cortico-thalamo-cortical circuits.
- SETD2 maintains clustered protocadherin expression through H3K36me3.
- The mice show "Sotos-like" behaviours.

This models LLS-type loss of function, **not** RAPAS.

---

## 7. Anatomical Structures Affected

UBERON labels only.

- **Primary:**
  - brain: cerebral cortex, corpus callosum, pons, cerebellum, posterior fossa;
  - retina and its vasculature, optic nerve;
  - heart: interventricular and interatrial septa, aortic valve;
  - kidney and urinary collecting system; testis (cryptorchidism);
  - hand and foot skeleton: thumb, hallux, distal phalanges, nails;
  - craniofacial skeleton: maxilla, mandible, cranial sutures.
- **Secondary:** airway (trachea), lung (hypoplastic pulmonary vessels in the patient who died), inner and middle ear, hip joint, spine (scoliosis), thorax.
- **Body systems:** nervous, visual, auditory, cardiovascular, urogenital, musculoskeletal, respiratory, gastrointestinal (feeding), endocrine/electrolyte.
- **Subcellular** (GO-CC labels): nucleus/chromatin (H3K36 methylation); microtubule cytoskeleton (α-tubulin methylation).
- **Lateralization:** bilateral and symmetric anomalies dominate. Retinal disease can be asymmetric: in Patient 8 (Fig. 4), the left eye was affected before the right.

---

## 8. Temporal Development

- **Onset:** prenatal or congenital. Malformations are present at birth, and 9 of 12 patients were born preterm. Microcephaly is often **postnatal-onset and progressive**: head circumference "drifted below the third percentile in infancy" (Rabin 2020).
- **Retinal disease:** absent at 2 weeks in Patient 8, with exudative detachment by 16 months (Rabin 2020, Fig. 4). The first year of life is therefore a critical window for retinal surveillance and laser treatment.
- **Course:** lifelong; static neurodevelopmental encephalopathy with progressive microcephaly. There is no remission. No formal staging exists.
- **Critical periods:**
  - neonatal and infant period for respiratory failure, feeding failure and hyponatremia;
  - infancy for retinal telangiectasia.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant. All reported cases are *de novo* (Rabin 2020; OMIM).
- **Penetrance and expressivity:** for R1740W the phenotype is strikingly uniform ("strikingly similar features", Rabin 2020). Penetrance appears complete among the reported carriers, but ascertainment is genotype-first and biased.
- **Anticipation, founder effect, consanguinity:** not applicable or not reported. The variant recurs at a CpG-containing codon (CGG→TGG) in patients of diverse national origins, across centres in the US, UK, Germany, the Netherlands and Canada.
- **Germline mosaicism:** not documented for RAPAS. GeneReviews (abstract) notes that parent-to-child transmission of any *SETD2* pathogenic variant "has been reported in one family" across SETD2-NDD.
- **Carrier frequency:** 0 in gnomAD.
- **Prevalence and incidence:** **unknown.** About 12 unique R1740W individuals are published (Rabin 2020; reused in Lee 2023 and Parra 2023).
- **Sex ratio:** 5 male and 7 female (Rabin 2020).
- **Age range at report:** 1 month to 12 years (Rabin 2020); one patient was followed to about 15 years (Lee 2023).

---

## 10. Diagnostics

- **Genetic testing (definitive):**
  - Exome or genome sequencing, ideally trio. The original cohort was identified this way (GeneDx, Ambry, DDD, 100,000 Genomes).
  - *SETD2* is on multigene NDD, overgrowth and microcephaly panels. Targeted single-variant testing is suitable for confirming the known variant.
  - GeneReviews: diagnosis is established by a "heterozygous pathogenic variant in SETD2 identified by molecular genetic testing" in a proband with suggestive findings.
  - CMA, karyotype, FISH, mtDNA testing and repeat expansion testing are **not informative** for this variant.
- **Epigenomic testing:** a methylation episignature distinguishes R1740W from R1740Q, LoF variants and controls (Lee 2023). It could help classify *SETD2* VUS; Lucain et al. 2025 (PMID 40104911) used EpiSign on a p.Ser1658Leu VUS, which is not RAPAS.
- **Supporting studies:**
  - brain MRI (callosal, pontine and cerebellar hypoplasia; enlarged posterior fossa);
  - dilated fundoscopy and fluorescein angiography (Coats-like telangiectasia, exudates);
  - audiology (ABR);
  - echocardiography;
  - renal ultrasound;
  - serum sodium;
  - EEG;
  - polysomnography and airway evaluation;
  - skeletal survey for hand and foot anomalies.
- **Clinical criteria:** none formal. The suggestive combination is progressive microcephaly with profound ID, multiple congenital anomalies, Coats-like retinopathy and infantile hyponatremia.
- **Differential diagnosis** (named in the retrieved literature):
  - **Luscan-Lumish syndrome** (*SETD2* LoF): macrocephaly, overgrowth, autism, no major malformations.
  - ***SETD2* p.Arg1740Gln (MRD70):** low-normal head size, moderate–severe ID, no major anomalies.
  - **Sotos syndrome** (*NSD1*) and **Tatton-Brown-Rahman syndrome** (*DNMT3A*): overgrowth.
  - **DNMT3A gain-of-function microcephalic dwarfism** (Heyn 2019, as cited in Rabin 2020).
  - **Isolated Coats disease** (MIM 300216).

  Pontocerebellar hypoplasia syndromes and other microcephaly-with-multiple-anomaly disorders are reasonable additional differentials. They are clinical inference; no source retrieved here lists them.
- **Screening:** no newborn or carrier screening applies, because the variant arises *de novo*.

---

## 11. Outcome / Prognosis

- **Mortality:** no survival statistics exist. Two deaths are documented:
  - Rabin 2020: "Patient 3 died at 1 month of age; he had hypoventilation and hypoplastic pulmonary arteries and veins." The text also calls Patient 3 female, which is an internal inconsistency.
  - Lee 2023: Patient P4 (Rabin patient 4) developed metastatic high-grade chondroblastic osteosarcoma at about 15 years and died shortly after presentation.
- **Morbidity:** profound, lifelong disability. No speech or independent walking (12/12); tube feeding in most; tracheostomy in 3/12; visual loss from retinal detachment; hearing loss; refractory seizures in some.
- **Quality-of-life measures:** none published.
- **Prognostic factors and biomarkers:** none established. The severity of the methylation changes tracks with the more severe R1740W phenotype relative to R1740Q (Lee 2023), but this is not a prognostic biomarker within RAPAS.
- **Cancer:** across SETD2-NDD, "two of 10 cases with a SETD2-NDD had developed a neoplasm" (Lee 2023 abstract). One of these had R1740W; the other had a truncating variant. This is a signal, not an established predisposition.

---

## 12. Treatment

No disease-modifying therapy exists. Management treats each manifestation. The following paraphrases the GeneReviews abstract (PMID 34978780); NCIT terms are labels only.

| Problem | Intervention | Suggested NCIT label |
|---|---|---|
| Feeding failure | Feeding therapy; gastrostomy tube | Gastrostomy; Enteral Nutrition |
| Hypoventilation, airway disease | Supplemental oxygen; tracheostomy | Oxygen Therapy; Tracheostomy |
| Hyponatremia | Sodium supplementation (Rabin 2020: "ultimately treated with sodium supplementation") | Sodium Chloride |
| Seizures | Standard antiseizure medication | Anticonvulsant Agent |
| Coats-like retinopathy | Laser photocoagulation (Patient 8 received "prophylactic laser", Rabin 2020 Fig. 4) | Laser Photocoagulation |
| Hearing loss | Hearing aids or amplification | Hearing Aid |
| Congenital heart and renal anomalies, cryptorchidism, hip dysplasia, scoliosis, craniosynostosis | Standard cardiology, nephrology, urology (orchiopexy) and orthopaedic/craniofacial surgery | Orchiopexy; Cardiac Surgery |
| Hypothyroidism (1 case) | Levothyroxine | Levothyroxine |
| Development | PT, OT, speech therapy, AAC | Physical Therapy; Occupational Therapy; Speech Therapy |

- **Pharmacogenomics:** none.
- **Gene, cell or RNA therapy and clinical trials:** none identified for RAPAS. A dominant-acting missense variant would in principle suit allele-specific silencing, but this is speculative and has no supporting data.

---

## 13. Prevention

- **Primary prevention:** not possible, because the variant arises *de novo*.
- **Genetic counseling** (GeneReviews abstract):
  - autosomal dominant inheritance;
  - each child of an affected individual has a 50% risk;
  - siblings are at 50% risk only if a parent carries the variant;
  - prenatal and preimplantation testing are possible once the variant is known.

  For *de novo* cases the sibling recurrence risk is low but not zero, because germline mosaicism is possible. This is standard counseling inference; no mosaic RAPAS family has been reported.
- **Tertiary prevention / surveillance** (GeneReviews abstract, MCA subtype):
  - at each infant visit: growth, aspiration, respiratory status, and electrolytes including sodium;
  - yearly or as needed: ophthalmology and audiology.

  Early retinal surveillance is especially warranted given Coats-like progression in the first 16 months. Tumour surveillance has been raised as a question (Lee 2023), but there is no consensus protocol.
- **Immunization and public health:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal disease is reported. No OMIA entry was found; none was searched beyond general searches.
- **Orthologs:**
  - the residue is conserved across vertebrates, per the conservation alignment in Rabin 2020 Fig. 6b (*P. troglodytes, M. mulatta, M. musculus, G. gallus, T. rubripes, D. rerio, X. tropicalis*);
  - Drosophila and *C. elegans* sequences gave "no alignment" in that figure;
  - ortholog Gene IDs were not retrieved.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

No published RAPAS (R1740W) animal model was found.

| Model | Type | Relevance | Source |
|---|---|---|---|
| Isogenic SETD2 mutant hESC → cerebral organoids (includes the "SETD2+/R1740W" context) | Human in vitro, CRISPR knock-in | Most direct RAPAS model. Preliminary abstract reports distinct epigenetic and transcriptional dysregulation. | Yeh et al. 2025, *Neuro-Oncol Adv* 7(Suppl 3):iii13 ([PMC12398737](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398737/)) |
| *Setd2* conditional KO (dorsal forebrain), mouse | Conditional knockout | Models LLS/Sotos-like loss of function, not RAPAS. Shows abnormal arealization and behavioural deficits. | Xu 2021, PMID 33523829 |
| *Setd2* constitutive KO, mouse | Knockout | "In mice, Setd2 knockouts are embryonic lethal, indicating a key role in development" | Hu 2010 and Rega 2001, as cited in Rabin 2020 (PMIDs not retrieved) |
| *Setd2* hippocampal and neuronal-differentiation studies; neuronal SETD2 and microtubule methylation | Mouse / mouse ESC | Loss of function; shows SETD2 neuronal roles | Search results only (e.g., PMID 34014281); not reviewed in detail |

**Limitations.** Loss-of-function models are expected to give the opposite growth phenotype (macrocephaly or overgrowth). A *Setd2*^R1740W/+ (mouse residue equivalent) knock-in mouse is the clear gap. Proposed next steps include methylation studies and SETD2 protein levels in patient cells and HEK293 cells expressing the variants (Rabin 2020).

---

## Key References

- Rabin R, …, Pappas J. Genotype–phenotype correlation at codon 1740 of SETD2. *Am J Med Genet A* 2020;182:2037–2048. **PMID 32710489**. Primary source; read in full.
- Lee S, …, Maher ER. Epigenotype–genotype–phenotype correlations in SETD1A and SETD2 chromatin disorders. *Hum Mol Genet* 2023;32:3123–3134. **PMID 37166351**; [PMC10630252](https://pmc.ncbi.nlm.nih.gov/articles/PMC10630252/).
- Parra A, Rabin R, Pappas J, …, Lapunzina P. Clinical heterogeneity and different phenotypes in patients with SETD2 variants. *Genes* 2023;14:1179. **PMID 37372360**.
- Pappas J, Rabin R. SETD2 Neurodevelopmental Disorders. GeneReviews (NBK575927). **PMID 34978780**. Only the abstract was accessed; posting and update dates were not confirmed.
- OMIM #620155, Rabin-Pappas syndrome ([omim.org](https://omim.org/entry/620155)).
- Xu L, …, Zhou Y. *Sci Adv* 2021;7:eaba1180. **PMID 33523829**.
- Lucain M, …, Faivre L. *Am J Med Genet A* 2025;197:e64043. **PMID 40104911**. Concerns a SETD2 p.Ser1658Leu VUS with multiple tumours; not RAPAS.
- Yeh E, et al. *Neuro-Oncol Adv* 2025;7(Suppl 3):iii13. DOI 10.1093/noajnl/vdaf166.055.

**Not retrieved, so blank or unverified:** ICD-10/11 and MeSH codes; Orphanet and MedGen IDs confirmed at source; prevalence; GO, CL, UBERON, NCIT and CHEBI IDs; full GeneReviews text (differential diagnosis, frequency tables).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 27 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0035706` (3 mentions) - the report calls it "MONDO"; MONDO calls it **SETD2-related microcephaly-severe intellectual disability-multiple congenital anomalies syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001290` (1 mention) - the report calls it "Hypotonia"; HP calls it **Generalized hypotonia**
- `HP:0000609` (1 mention) - the report calls it "Optic nerve hypoplasia/coloboma"; HP calls it **Optic nerve hypoplasia**
- `HP:0001627` (1 mention) - the report calls it "Congenital heart defect"; HP calls it **Abnormal heart morphology**, and lists "Congenital heart defect" among its other names
- `HP:0000119` (1 mention) - the report calls it "Genitourinary anomalies"; HP calls it **Abnormality of the genitourinary system**, and lists "Genitourinary tract anomalies" among its other names

### Terms the ontology service could not be reached for

4 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001321` (1 mention)
- `HP:0002079` (1 mention)
- `HP:0012110` (1 mention)
- `HP:0007763` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.