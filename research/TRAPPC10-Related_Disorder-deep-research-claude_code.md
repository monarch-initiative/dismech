---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T08:10:47.868308'
end_time: '2026-12-26T08:17:06.121631'
duration_seconds: 378.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TRAPPC10-Related Disorder
  mondo_id: MONDO:0859285
  category: Mendelian
  causal_genes: TRAPPC10
  omim_id: OMIM:620027
  synonyms: TRAPPC10-related neurodevelopmental disorder; microcephalic TRAPPopathy
    due to TRAPPC10 deficiency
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
  num_turns: 22
  total_cost_usd: 1.826881065
  session_id: 6f65f687-143c-4ed8-a8ac-9fd8d33e9ffe
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 101
  retrieval_calls: 99
  assistant_text_blocks: 6
citation_count: 29
reference_validation:
  total_references: 17
  verified: 14
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 6
  off_topic: 2
  off_topic_references:
  - PMID:35559680
  - DOI:10.1126/sciadv.abn7446
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 36
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0859285
    reported_labels:
    - UNVERIFIED as the named concept, note 1
    - neurodevelopmental disorder with microcephaly, short stature, and speech delay
    ontology_label: neurodevelopmental disorder with microcephaly, short stature,
      and speech delay
  - term_id: UBERON:0002310
    reported_labels:
    - note 5
    - hippocampus fimbria
    ontology_label: hippocampus fimbria
  labels_variant: 8
  not_configured: 1
  not_configured_terms:
  - OMIM:620027
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TRAPPC10-Related Disorder
- **MONDO ID:** MONDO:0859285 (if available)
- **Causal gene(s):** TRAPPC10
- **OMIM:** OMIM:620027
- **Synonyms:** TRAPPC10-related neurodevelopmental disorder; microcephalic TRAPPopathy due to TRAPPC10 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TRAPPC10-Related Disorder** covering all of the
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

I've read the main TRAPPC10 paper (Rawlins 2022). Next I'm checking later case reports, ClinVar and the database entries, and looking up the ontology IDs.

I'll start by checking the OLS4 term lookups in parallel batches.

The first batch is done, but several items still need search calls: the fimbria mismatch, the hippocampal commissure, the five NCIT terms, MG132, and the TRAPPC10 disorder label. I'll run those now.

I found two newer case reports (2024 and 2025). Now I'm getting their details and the IMPC mouse data.

All 50 requested OLS IDs resolve, but three IDs return a label different from your wording, and one ID (MONDO:0859285) does not match the concept you named. The UBERON hippocampal fimbria ID is wrong and has been replaced. Speech therapy and MG132 have no exact search match, so they are UNVERIFIED.

| Concept | Verified CURIE | Exact label |
|---|---|---|
| TRAPPC10 disorder | MONDO:0859285 (UNVERIFIED as the named concept, note 1) | neurodevelopmental disorder with microcephaly, short stature, and speech delay |
| microcephaly | HP:0000252 | Microcephaly |
| short stature | HP:0004322 | Short stature |
| severe intellectual disability | HP:0010864 | Severe intellectual disability |
| global developmental delay | HP:0001263 | Global developmental delay |
| absent speech | HP:0001344 | Absent speech |
| poor speech | HP:0002465 | Poor speech |
| seizure | HP:0001250 | Seizure |
| generalized tonic-clonic seizure | HP:0002069 | Bilateral tonic-clonic seizure (note 2) |
| hypotonia | HP:0001252 | Hypotonia |
| waddling gait | HP:0002515 | Waddling gait |
| delayed ability to walk | HP:0031936 | Delayed ability to walk |
| aggressive behavior | HP:0000718 | Aggressive behavior |
| autistic behavior | HP:0000729 | Autistic behavior |
| synophrys | HP:0000664 | Synophrys |
| upslanted palpebral fissure | HP:0000582 | Upslanted palpebral fissure |
| thin corpus callosum | HP:0033725 | Thin corpus callosum |
| strabismus | HP:0000486 | Strabismus |
| otitis media | HP:0000388 | Otitis media |
| behavioral abnormality | HP:0000708 | Atypical behavior (note 3) |
| autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| TRAPPII protein complex | GO:1990071 | TRAPPII protein complex |
| TRAPP complex | GO:0030008 | TRAPP complex |
| ER to Golgi vesicle-mediated transport | GO:0006888 | endoplasmic reticulum to Golgi vesicle-mediated transport (note 4) |
| Golgi apparatus | GO:0005794 | Golgi apparatus |
| guanyl-nucleotide exchange factor activity | GO:0005085 | guanyl-nucleotide exchange factor activity |
| myelination | GO:0042552 | myelination |
| trans-Golgi network | GO:0005802 | trans-Golgi network |
| vesicle-mediated transport | GO:0016192 | vesicle-mediated transport |
| cytosol | GO:0005829 | cytosol |
| oligodendrocyte | CL:0000128 | oligodendrocyte |
| neuron | CL:0000540 | neuron |
| astrocyte | CL:0000127 | astrocyte |
| brain | UBERON:0000955 | brain |
| corpus callosum | UBERON:0002336 | corpus callosum |
| anterior commissure | UBERON:0000935 | anterior commissure |
| internal capsule of telencephalon | UBERON:0001887 | internal capsule of telencephalon |
| white matter | UBERON:0002316 | white matter |
| hippocampal fimbria (search "fimbria of hippocampus") | UBERON:0002310 (note 5) | hippocampus fimbria |
| hippocampal commissure (search) | UBERON:0000908 | hippocampal commissure |
| physical therapy (NCIT) | NCIT:C15302 | Physical Therapy |
| speech therapy (NCIT) | UNVERIFIED (note 6) | none found |
| occupational therapy (NCIT) | NCIT:C121351 | Occupational Therapy (note 7) |
| genetic counseling (NCIT) | NCIT:C15240 | Genetic Counseling |
| anticonvulsant agent (NCIT) | NCIT:C264 | Anticonvulsant Agent |
| whole exome sequencing (NCIT) | NCIT:C101295 | Whole Exome Sequencing |
| cycloheximide | CHEBI:27641 | cycloheximide |
| MG132 (search chebi) | UNVERIFIED (note 6) | none found |

**HGNC IDs** (fetched directly from rest.genenames.org; no header was needed)

| Gene symbol | HGNC ID | Approved name |
|---|---|---|
| TRAPPC10 | HGNC:11868 | trafficking protein particle complex subunit 10 |
| TRAPPC9 | HGNC:30832 | trafficking protein particle complex subunit 9 |
| TRAPPC2L | HGNC:30887 | trafficking protein particle complex subunit 2L |

**Notes**

1. MONDO:0859285 resolves, but to a label that is not "TRAPPC10 disorder". Its cross-references are OMIM:620027 and MalaCards. An exact search for "TRAPPC10 disorder" in MONDO returned 0 hits, so I could not confirm this ID as the concept you named.
2. In HP, HP:0002069 is labelled "Bilateral tonic-clonic seizure". The same ID appears in EPIO as "Generalized tonic-clonic seizures". The ID is the same concept, so I kept it.
3. The HP label for HP:0000708 is "Atypical behavior". "Behavioral abnormality" is an exact synonym in several HP records, not the label.
4. The GO label for GO:0006888 is "endoplasmic reticulum to Golgi vesicle-mediated transport". Your wording, "ER to Golgi vesicle-mediated transport", is an exact synonym.
5. UBERON:0002313 is "hippocampus pyramidal layer", so it was wrong. The exact search for "fimbria of hippocampus" returned UBERON:0002310 "hippocampus fimbria", which lists "fimbria of hippocampus" and "hippocampal fimbria" as exact synonyms.
6. The exact searches for "speech therapy" (NCIT) and "MG132" (CHEBI) each returned 0 hits. I did not run non-exact searches.
7. The exact search for "occupational therapy" returned three NCIT hits. I used the exact-label match, NCIT:C121351. The other two are NCIT:C217383 "Diagnostic Occupational Therapy" and NCIT:C212692 "Occupational Therapy Service Type".

Several OLS responses were truncated by the fetch tool. For those, labels come from records that were read verbatim, and other records for the same ID showed the same label.

**URLs read**
- https://www.ebi.ac.uk/ols4/api/terms?obo_id=<CURIE>, for each CURIE in the table above, including MONDO:0859285 and the HP, GO, CL, UBERON, and CHEBI IDs
- https://www.ebi.ac.uk/ols4/api/search?q=fimbria%20of%20hippocampus&ontology=uberon&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=hippocampal%20commissure&ontology=uberon&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=physical%20therapy&ontology=ncit&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=speech%20therapy&ontology=ncit&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=occupational%20therapy&ontology=ncit&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=genetic%20counseling&ontology=ncit&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=anticonvulsant%20agent&ontology=ncit&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=whole%20exome%20sequencing&ontology=ncit&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=MG132&ontology=chebi&exact=true
- https://www.ebi.ac.uk/ols4/api/search?q=TRAPPC10%20disorder&ontology=mondo&exact=true
- https://rest.genenames.org/fetch/symbol/TRAPPC10
- https://rest.genenames.org/fetch/symbol/TRAPPC9
- https://rest.genenames.org/fetch/symbol/TRAPPC2L

# TRAPPC10-Related Disorder (NEDMISS; OMIM #620027; MONDO:0859285): research report

**Scope.** This report covers the autosomal recessive neurodevelopmental disorder caused by biallelic variants in **TRAPPC10**. The gene is HGNC:11868, "trafficking protein particle complex subunit 10", OMIM gene entry 602103, chromosome 21q22.3, NCBI Gene 7109. OMIM names the disease "Neurodevelopmental disorder with microcephaly, short stature, and speech delay" (NEDMISS). Its MONDO ID is MONDO:0859285 (neurodevelopmental disorder with microcephaly, short stature, and speech delay), which cross-references OMIM:620027 (checked in EBI OLS4).

**Evidence base and limits.** The literature is very small: one primary functional and clinical paper, one later case report with one family, a letter whose content I could not see, a gene-discovery study and a review. PubMed abstract pages were behind a cookie wall during this session, so abstract text was taken from Europe PMC records and the PMC full text of Rawlins et al. 2022. Long verbatim quotes are kept short for that reason.

---

## 1. Disease information

**Overview.** MedGen (CUI C5774211, UID 1823984) repeats the OMIM definition: *"an autosomal recessive disorder characterized by global developmental delay with severely impaired intellectual development usually accompanied by behavioral abnormalities. Other features may include hypotonia, abnormal gait, mild dysmorphism, and seizures (Rawlins et al., 2022)."* ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1823984)).

The disorder is one of the "TRAPPopathies", diseases caused by variants in subunits of the TRAPP membrane-trafficking complexes ([Hall et al. 2024, Int J Mol Sci, PMID 39769094](https://pmc.ncbi.nlm.nih.gov/articles/PMC11728246/)).

**Identifiers**

| Resource | Identifier |
|---|---|
| OMIM (phenotype) | 620027 |
| OMIM (gene) | 602103 |
| MONDO | MONDO:0859285 (neurodevelopmental disorder with microcephaly, short stature, and speech delay) |
| MedGen / UMLS | 1823984 / C5774211 |
| GTR condition | [C5774211](https://ncbi.nlm.nih.gov/gtr/conditions/C5774211) |

- **Orphanet:** MedGen lists no Orphanet ID, and I found none.
- **ICD-10, ICD-11 and MeSH:** I found no disease-specific codes. In practice, nonspecific intellectual disability or microcephaly codes would apply. This is an inference, not a retrieved fact.

**Synonyms.** NEDMISS; TRAPPC10-related neurodevelopmental disorder; microcephalic TRAPPopathy due to TRAPPC10 deficiency (from the title of [PMID 35298461](https://pubmed.ncbi.nlm.nih.gov/35298461)).

**Type of data.** All of it comes from individual patients in published case series (10 patients from 2 Pakistani families, plus 1 Iranian family), summarised in aggregated resources (OMIM, MedGen, MalaCards, PanelApp). There are no EHR or registry data.

---

## 2. Etiology

- **Cause.** The disorder is purely genetic: biallelic (homozygous) loss-of-function or hypomorphic variants in TRAPPC10 ([Rawlins et al. 2022, PLoS Genet, PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/)).
- **Genetic risk factors**
  - All reported families are consanguineous: two Pakistani ([PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/)) and one Iranian ([Nozari et al. 2024, Neurogenetics, PMID 39560797, DOI 10.1007/s10048-024-00785-5](https://doi.org/10.1007/s10048-024-00785-5)).
  - Parental consanguinity is therefore the main population-level risk factor.
- **Environmental risk factors.** None are known or expected.
- **Protective factors.** None reported.
- **Gene–environment interactions.** None reported. No CTD or GxE data exist for this disease.

---

## 3. Phenotypes

Unless noted, frequencies come from Table 1 and the text of Rawlins et al. 2022 ([PMC8963566](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/)): n = 10, 7 males and 3 females, aged 4–25 years. The Iranian patient (PMID 39560797) is described only as having *"severe developmental delay, microcephaly, and behavioral abnormalities"*, including aggression and autistic traits.

| Phenotype | HPO term | Frequency | Onset, severity, course |
|---|---|---|---|
| Severe intellectual disability (assessed by DSM-5 criteria; formal IQ testing not possible) | HP:0010864 (Severe intellectual disability) | 10/10 | Congenital or infantile; severe; static |
| Global developmental delay | HP:0001263 (Global developmental delay) | 10/10 | Infancy |
| Microcephaly | HP:0000252 (Microcephaly) | 8/10 at OFC below −3 SD; OFC ranged from −1.32 to −7.46 SDS | Possibly postnatal; the authors say more families are needed to tell |
| Short stature | HP:0004322 (Short stature) | Most patients; height −1.78 to −5.29 SDS (8/10 below −2 SD per OMIM/MalaCards summaries) | Childhood |
| Speech impairment: non-verbal | HP:0001344 (Absent speech) | 3/10 | Severe |
| Speech impairment: fewer than 10 words, or "poor speech" | HP:0002465 (Poor speech) | 7/10 | Severe |
| Infantile hypotonia | HP:0001252 (Hypotonia) | 8/8 in Family 1; not known in Family 2 | Infancy |
| Delayed walking, at 2.5–4 years | HP:0031936 (Delayed ability to walk) | Family 1 | Early childhood |
| Waddling gait | HP:0002515 (Waddling gait) | About 4/8 in Family 1 (table alignment uncertain) | Childhood |
| Seizures, from early infancy | HP:0001250 (Seizure) | 4/10 | 3 seizure-free on medication; 1 with ongoing seizures |
| Generalised tonic-clonic seizures | HP:0002069 (Bilateral tonic-clonic seizure) | 1/10 | Ongoing |
| Behavioural abnormalities | HP:0000708 (Atypical behavior) | 10/10 | "a consistent feature" |
| Aggressive behaviour | HP:0000718 (Aggressive behavior) | Frequent: Family 2 brothers, and the Iranian patient | — |
| Autistic features | HP:0000729 (Autistic behavior) | Frequent | — |
| Synophrys | HP:0000664 (Synophrys) | Part of the "mild craniofacial dysmorphism" | — |
| Upslanted palpebral fissures | HP:0000582 (Upslanted palpebral fissure) | Same as above | — |
| Thin corpus callosum | HP:0033725 (Thin corpus callosum) | 1/1 imaged | "profound thinning", with no hypomyelination on MRI |
| Strabismus | HP:0000486 (Strabismus) | Several individuals | — |
| Otitis media | HP:0000388 (Otitis media) | 1/10 | — |

**Negative findings.** In Rawlins et al. 2022:
- Obesity was "the only clinical feature not currently observed" in TRAPPC10 patients. By comparison, about 50% of people with TRAPPC9 disorder are obese.
- There was no gross skeletal disproportion.
- Hearing was mostly normal.

**Quality of life.** No formal measures (EQ-5D, SF-36 and similar) have been published. Severe intellectual disability, minimal or absent speech, aggressive behaviour and epilepsy imply lifelong dependence. This is an inference.

---

## 4. Genetic and molecular information

**Causal gene.** TRAPPC10 (HGNC:11868). It encodes TRS130, the TRAPPII-specific subunit. In the TRAPPII complex, TRAPPC9 is its partner and TRAPPC2L (HGNC:30887) acts as its adaptor.

**Reported variants** (transcript NM_003274.4 unless stated):

| Variant | Type | Families | Evidence |
|---|---|---|---|
| c.3392del, p.(Gly1131Valfs\*19); chr21:g.44102823del (hg38) | Frameshift in exon 22 of 23 (penultimate exon); nonsense-mediated decay confirmed in lymphocyte RNA | Pakistani Family 1, 8 homozygous affected individuals | Absent from gnomAD v2.1.1 and v3.1.1; the shared homozygous region on chr21 is 3.5 Mb (91 genes) ([PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/)) |
| c.2786C>T, p.(Pro929Leu); chr21:g.44089849C>T (hg38) | Missense in exon 18 at a residue conserved across vertebrates | Pakistani Family 2 ("MR107"), 2 homozygous brothers | Absent from gnomAD; reduced binding to TRAPPC2L; partial rescue only ([PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/)) |
| c.3222C>A, p.(Cys1074Ter) (NM_003274.5) | Nonsense, biallelic | Iranian consanguineous family | Found by whole-exome sequencing; *"likely leading to nonsense-mediated decay"*; the authors had no functional study ([PMID 39560797](https://doi.org/10.1007/s10048-024-00785-5); preprint [rs-5054100](https://researchsquare.com/article/rs-5054100/v1)) |

**Notes on the variants**
- **Gene discovery.** TRAPPC10 was first named as an intellectual disability candidate gene in Santos-Cortez et al. 2018 (Hum Genet, [PMID 30167849](https://pubmed.ncbi.nlm.nih.gov/30167849/)), whose abstract lists *"CACNG7 and TRAPPC10 where cell studies suggest roles in important neural pathways."*
  - PanelApp links the p.Pro929Leu variant to this study, in a 21q22.2–q22.3 region with a LOD score of 2.06.
  - The variant itself is not named in that study's abstract.
- **Review error.** The Hall et al. 2024 review describes Family 1 as "compound heterozygous". The primary paper reports all 8 as **homozygous**, and the primary paper should be followed.
- **Wang et al. 2025** (Neurogenetics, [PMID 39891754](https://doi.org/10.1007/s10048-025-00804-z)) is a letter on "genetic and expressional insights" into TRAPPC10. Its content was not accessible, so I cannot report any new variants from it.
- **ACMG classification.** No ClinVar record was retrieved in this session. The Hall review reportedly notes that ClinVar lists three nonsense or frameshift variants as likely pathogenic, but this came from the part of the review I could not read verbatim and is unverified.
- **Origin and effect.** All variants are germline. They cause loss of function; p.Pro929Leu appears hypomorphic.
- **Gene–disease validity.** PanelApp rates TRAPPC10 Amber (limited number of cases). Gene2Phenotype rates it "limited".
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental information

There are no environmental, lifestyle or infectious contributors. The disorder is monogenic.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. Biallelic TRAPPC10 frameshift, nonsense or missense variants **lead to** loss or instability of TRS130/TRAPPC10 protein. Shown in patient cells:
   - The truncating transcript undergoes NMD, and no TRAPPC10 is detected in patient lymphoblastoid cells.
   - The mutant proteins have shorter half-lives and are degraded by the proteasome (blocked by MG132).
   - Source: [PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/).
2. Loss of TRAPPC10 **results in** weaker binding to the adaptor TRAPPC2L, shown in yeast two-hybrid assays. Abstract: *"a weakened interaction between mutant TRAPPC10 and its putative adaptor protein TRAPPC2L."*
3. Loss of TRAPPC10 also **leads to** secondary loss of full-length TRAPPC9 and failure to assemble the TRAPPII complex. Shown:
   - TRAPPC9 and TRAPPC10 are missing from the TRAPPII peak on size-exclusion chromatography.
   - The TRAPPIII subunits TRAPPC8 and TRAPPC12 are unaffected.
   - Results text: *"the detection of a cellular pool of TRAPPC9 is strongly dependent upon the expression of full length TRAPPC10."*
   - This means TRAPPC10 deficiency effectively causes **combined TRAPPC9/TRAPPC10 deficiency**.
4. Loss of TRAPPII **leads to** impaired anterograde membrane trafficking. Shown in TRAPPC10−/− HEK293 cells:
   - VSVG-ts045 arrives at, passes through and leaves the Golgi with a delay.
   - Wild-type TRAPPC10 fully rescues the delay; the patient variants rescue it only partly.
5. **Inferred step:** The trafficking defect probably **results from** loss of TRAPPII Rab-GEF activity toward Rab11, Rab1 and/or Rab18. Rawlins et al. propose this in their discussion. Supporting work:
   - Yeast structures show that Trs130 forms a "leg" needed for steric gating of Rab substrate selection ([Bagde & Fromme 2022, Sci Adv, PMID 35559680](https://doi.org/10.1126/sciadv.abn7446)).
   - Human TRAPPII has Rab-GEF activity, and clinical Rab11 mutations reduce TRAPPII-mediated exchange ([Jenkins et al. 2020, Commun Biol, PMID 33277614](https://doi.org/10.1038/s42003-020-01459-2)).
6. **Partly inferred step:** Defective secretory and membrane trafficking in the developing brain **leads to** reduced white matter and myelin biogenesis. This is shown in mice, not in humans:
   - Trappc10−/− mice have smaller commissural and capsular tracts, and the reductions correlate with loss of myelination.
   - Oligodendrocyte numbers are normal.
   - Authors: *"both mouse and human microcephaly stems from defects in white matter structures and myelin biogenesis."*
7. Reduced white matter (thin corpus callosum) **results in** microcephaly. Together with neuronal trafficking defects (inferred), this **leads to** severe intellectual disability, absent or poor speech, seizures and behavioural abnormalities.
   - **Branch:** short stature and mild dysmorphism arise through an unknown systemic mechanism, perhaps defective secretion in growth-plate or other tissues. This is speculative.
   - In mice, female knockouts show increased fat mass and cholesterol, and long bones are slightly shorter.

### Checklist

- **Pathways.** TRAPP-mediated Rab GTPase activation (Rab1 and Rab11); ER-to-Golgi and post-Golgi trafficking.
- **GO terms**
  - GO:1990071 (TRAPPII protein complex)
  - GO:0030008 (TRAPP complex)
  - GO:0006888 (endoplasmic reticulum to Golgi vesicle-mediated transport)
  - GO:0016192 (vesicle-mediated transport)
  - GO:0005085 (guanyl-nucleotide exchange factor activity); this belongs to the complex, with TRAPPC10 as a regulatory subunit
  - GO:0042552 (myelination)
- **Protein dysfunction.** Loss of function: protein instability, NMD, weak TRAPPC2L binding and co-destabilisation of TRAPPC9.
- **Immune, metabolic and epigenetic involvement.** None shown in humans. Female knockout mice have increased fat mass, cholesterol and HDL (S4 Fig in PMID 35298461).
- **Cell types.** CL:0000128 (oligodendrocyte), because of the myelination defect, although cell numbers are normal. CL:0000540 (neuron) is inferred.
- **Omics, single-cell and CRISPR screens.** None disease-specific. A TRAPPC10 knockout was made with CRISPR in HEK293 cells (PMID 35298461).
- **Related TRAPPopathies.** TRAPPC6B variants reduce TRAPPC9 and TRAPPC10 levels in patient fibroblasts ([Almousa et al. 2024, Brain, PMID 37713627](https://pubmed.ncbi.nlm.nih.gov/37713627/)). The TRAPPC2L p.Asp37Tyr variant abolishes binding to TRAPPC10/Trs130 ([Milev et al. 2018, J Med Genet, PMID 30120216](https://doi.org/10.1136/jmedgenet-2018-105441)). Both support a shared TRAPPII-loss pathway.

---

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0000955 (brain).
- **Affected structures**
  - UBERON:0002336 (corpus callosum): thinned in humans and in mice (genu reduced by 25%).
  - Seen in mice only:
    - UBERON:0000935 (anterior commissure): −28%
    - UBERON:0001887 (internal capsule of telencephalon): −23%
    - UBERON:0000908 (hippocampal commissure): −38%
    - UBERON:0002310 (hippocampus fimbria): −17%
    - UBERON:0002316 (white matter): −20% overall
  - Grey matter was not reduced ([PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/)).
- **Body systems:** nervous system, plus growth (stature) and mild craniofacial features.
- **Subcellular:** GO:0005794 (Golgi apparatus), GO:0005802 (trans-Golgi network), GO:0005829 (cytosol); the TRAPP complex is a peripheral membrane complex.
- **Lateralisation:** bilateral and symmetric (microcephaly, commissural tracts).

---

## 8. Temporal development

- **Onset.** Congenital or infantile: hypotonia in infancy, seizures from early infancy, delayed milestones. Whether microcephaly is present at birth or develops after birth is unresolved. The Iranian patient had "congenital microcephaly" according to the preprint.
- **Course.** A static, non-progressive neurodevelopmental encephalopathy is presumed. No regression has been reported, but there are no longitudinal natural-history data. The oldest reported patients are 22 and 25 years old.
- **Remission.** Not applicable. Seizures were controlled with medication in 3 of 4 patients.
- **Critical periods.** Not defined. Myelination and white-matter development (fetal to early childhood) is the likely window, by inference from the mouse data.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** apparently complete in homozygotes; all homozygotes in Family 1 were affected.
- **Expressivity:** variable for microcephaly (OFC −1.3 to −7.5 SDS), seizures (4/10) and gait.
- **Anticipation and mosaicism:** none reported.
- **Consanguinity:** present in all reported families.
- **Founder effect:** the c.3392del variant sits on a shared haplotype within one extended Pakistani kindred. No population founder effect has been shown.
- **Prevalence:** unknown, and ultra-rare; about 11 published patients from 3 families.
- **Carrier frequency:** the reported variants are absent from gnomAD. I could not compute a population carrier frequency.
- **Demographics:** reported patients are of Pakistani and Iranian descent. Sex ratio in Rawlins et al.: 7 males and 3 females.

---

## 10. Diagnostics

- **Genetic testing is the only definitive test.**
  - Whole-exome sequencing (NCIT:C101295, Whole Exome Sequencing) identified the variants in all families. In Rawlins et al. this was combined with SNP homozygosity mapping.
  - Genome sequencing or an intellectual disability / microcephaly gene panel that includes TRAPPC10 would also work. TRAPPC10 is on Genomics England PanelApp panels "Intellectual disability – microarray and sequencing" and "Severe microcephaly" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/162/gene/TRAPPC10)).
  - Chromosomal microarray can reveal runs of homozygosity on 21q22.3 but will not detect the point variants. Karyotyping, FISH, mtDNA testing and repeat-expansion testing are not applicable.
- **Imaging.** Brain MRI shows microcephaly and a thin corpus callosum, with no hypomyelination or other white-matter abnormality (n = 1).
- **Electrophysiology.** EEG is indicated when seizures occur. No EEG patterns have been reported.
- **Research biomarker.** Western blot of lymphoblastoid cells shows absent TRAPPC10 and TRAPPC9, which could support variants of uncertain significance in a research setting. It is not a clinical test.
- **Differential diagnosis.** Other TRAPPopathies:
  - TRAPPC9 disorder: similar, but obesity is common.
  - TRAPPC2L, TRAPPC6B, TRAPPC4 and TRAPPC12 disorders.
  - Other autosomal recessive primary microcephaly and syndromic intellectual disability genes.
- **Screening.** No newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no data. Patients up to 25 years old have been reported. No early deaths are described in the retrieved literature.
- **Morbidity:**
  - Lifelong severe intellectual disability, minimal or absent speech, behavioural problems (aggression, autistic features) and epilepsy (40%).
  - One patient had ongoing tonic-clonic seizures despite treatment.
  - MRI required sedation or general anaesthesia.
- **Recovery and prognostic factors:** no recovery expected. Missense (hypomorphic) and truncating variants have not been shown to differ clinically. The p.Pro929Leu brothers were also severely affected.

---

## 12. Treatment

- **No disease-specific treatment exists.** The literature describes only symptomatic care:
  - Antiseizure medication controlled seizures in 3/4 patients: NCIT:C264 (Anticonvulsant Agent). The specific drugs were not reported.
- **Standard supportive care.** This is general intellectual disability practice, not TRAPPC10-specific evidence:
  - NCIT:C15302 (Physical Therapy)
  - NCIT:C121351 (Occupational Therapy)
  - Speech and communication therapy (I found no verified NCIT term)
  - Behavioural support
  - Growth monitoring
  - NCIT:C15240 (Genetic Counseling)
- **Gene, RNA and cell therapy, and clinical trials:** none. Searches found no TRAPPC10 trials.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** genetic counselling (NCIT:C15240, Genetic Counseling) for consanguineous families; carrier testing of relatives; prenatal diagnosis or preimplantation genetic testing for known familial variants.
- **Secondary and tertiary prevention:** early diagnosis by exome sequencing in children with microcephaly and global developmental delay; seizure surveillance and treatment; early developmental intervention.
- **Not applicable:** vaccines, prophylactic medication and environmental measures.

---

## 14. Other species and natural disease

- **Naturally occurring animal disease:** none found. No OMIA entry was retrieved.
- **Orthologues:**
  - Mouse *Trappc10*.
  - Budding yeast *TRS130* (TRAPPII-specific subunit). In yeast cryo-EM structures, Trs130 provides the "leg" that places the GEF active site away from the membrane and enforces steric gating against Rab1 ([PMID 35559680](https://doi.org/10.1126/sciadv.abn7446); PDB 7U05 and 7U06).
  - The TRAPPII architecture is conserved from yeast to humans.
  - Note: Drosophila *brunelleschi* is the orthologue of Trs120 (TRAPPC9), not TRAPPC10 ([Robinett et al. 2009, J Cell Sci, PMC2787463](https://pmc.ncbi.nlm.nih.gov/articles/PMC2787463)).
- **NCBI Gene and NCBITaxon IDs for the orthologues:** not looked up in this session, so omitted.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

**Mouse: Trappc10<sup>tm1b(EUCOMM)Wtsi</sup>** (Wellcome Sanger Mouse Genetics Project), reported in [PMID 35298461](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963566/).
- **Design:** knockout-first allele with a LacZ cassette; exon 14, shared by all transcripts, deleted by Cre.
- **Viability:** homozygotes are born at normal Mendelian ratios.
- **Neuroanatomy** (16-week-old males; n = 3 knockouts vs 498 wild-type):
  - Total brain area −14% (P = 0.0003): microcephaly.
  - White-matter tracts reduced, including the anterior commissure (−28%, P = 3.8×10⁻⁸) and internal capsule (−23%, P = 1.1×10⁻⁶).
  - Reduced myelination; normal oligodendrocyte numbers.
  - The phenotype is more severe than in Trappc9−/− mice. The anterior-commissure reduction is specific to Trappc10.
- **Other phenotypes:** females become overweight from about week 10, with more fat mass, cholesterol and HDL. Female humerus is slightly shorter. Male weight is unaffected.
- **How well it models the human disease:** good for microcephaly and corpus callosum thinning.
- **Limitations:**
  - Only males were studied neuroanatomically, and the sample is small.
  - Behaviour, seizures and short stature have not been modelled.
  - The female weight gain contrasts with the absence of obesity in patients.
- **IMPC page:** not retrieved, because the MGI accession I tried was wrong.

**Cell models** (all from PMID 35298461):
- Patient lymphoblastoid cell line (c.3392del).
- CRISPR TRAPPC10−/− HEK293 clones (KO1, KO3, KO7), used for VSVG-ts045 trafficking and rescue assays.
- HeLa cells for protein-stability assays.
- Yeast two-hybrid assays for TRAPPC2L binding.

No iPSC, organoid, zebrafish or fly TRAPPC10 models were found.

---

## Key references

- Rawlins LE et al. 2022, *PLoS Genet* 18(3):e1010114. PMID 35298461, PMC8963566. The primary clinical, functional and mouse study.
- Nozari A et al. 2024, *Neurogenetics*. PMID 39560797, DOI 10.1007/s10048-024-00785-5. Iranian family, p.Cys1074Ter.
- Wang PY et al. 2025, *Neurogenetics* 26:25. PMID 39891754, DOI 10.1007/s10048-025-00804-z. Letter; content not accessed.
- Santos-Cortez RLP et al. 2018, *Hum Genet*. PMID 30167849. TRAPPC10 named as a candidate gene.
- Hall R et al. 2024, *Int J Mol Sci* 25:13329. PMID 39769094. TRAPPopathies review.
- Milev MP et al. 2018, *J Med Genet*. PMID 30120216. TRAPPC2L–TRAPPC10 interaction.
- Almousa H et al. 2024, *Brain*. PMID 37713627. TRAPPC6B; TRAPPC9 and TRAPPC10 reduction.
- Jenkins ML et al. 2020, *Commun Biol*. PMID 33277614. Human TRAPPII GEF specificity.
- Bagde SR & Fromme JC 2022, *Sci Adv*. PMID 35559680. TRAPPII–Rab11 cryo-EM; Trs130 "leg".
- [MedGen 1823984](https://www.ncbi.nlm.nih.gov/medgen/1823984); [GTR C5774211](https://ncbi.nlm.nih.gov/gtr/conditions/C5774211); [PanelApp TRAPPC10](https://panelapp.genomicsengland.co.uk/panels/162/gene/TRAPPC10).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| References weighed for topical relevance | 14 |
| On topic | 6 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:35559680` (3 mentions) - Structure of a TRAPPII-Rab11 activation intermediate reveals GTPase substrate selection mechanisms.
  - shared terms: complex, subunit
- `DOI:10.1126/sciadv.abn7446` (3 mentions) - Structure of a TRAPPII-Rab11 activation intermediate reveals GTPase substrate selection mechanisms
  - shared terms: complex, subunit

Weighed against this report's own most characteristic terms: `trappc10`, `microcephaly`, `seizure`, `variant`, `patient`, `gene`, `trappc9`, `rawlin`, `intellectual`, `disability`, `speech`, `disorder`, `complex`, `cell`, `genetic`, `stature`, `absent`, `trappc2l`, `subunit`, `brain`.

14 of 17 references resolved; the rest could not be looked up either way.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 46 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859285` (7 mentions) - the report calls it "UNVERIFIED as the named concept, note 1", "neurodevelopmental disorder with microcephaly, short stature, and speech delay"; MONDO calls it **neurodevelopmental disorder with microcephaly, short stature, and speech delay**
- `UBERON:0002310` (3 mentions) - the report calls it "note 5", "hippocampus fimbria"; UBERON calls it **hippocampus fimbria**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002069` (3 mentions) - the report calls it "generalized tonic-clonic seizure", "Bilateral tonic-clonic seizure"; HP calls it **Bilateral tonic-clonic seizure**
- `GO:0006888` (3 mentions) - the report calls it "ER to Golgi vesicle-mediated transport", "endoplasmic reticulum to Golgi vesicle-mediated transport"; GO calls it **endoplasmic reticulum to Golgi vesicle-mediated transport**, and lists "ER to Golgi vesicle-mediated transport" among its other names
- `UBERON:0000908` (2 mentions) - the report calls it "hippocampal commissure (search)", "hippocampal commissure"; UBERON calls it **hippocampal commissure**, and lists "hippocampal commissures" among its other names
- `NCIT:C15302` (2 mentions) - the report calls it "physical therapy (NCIT)", "Physical Therapy"; NCIT calls it **Physical Therapy**
- `NCIT:C121351` (3 mentions) - the report calls it "occupational therapy (NCIT)", "Occupational Therapy"; NCIT calls it **Occupational Therapy**
- `NCIT:C15240` (3 mentions) - the report calls it "genetic counseling (NCIT)", "Genetic Counseling"; NCIT calls it **Genetic Counseling**
- `NCIT:C264` (2 mentions) - the report calls it "anticonvulsant agent (NCIT)", "Anticonvulsant Agent"; NCIT calls it **Anticonvulsant Agent**
- `NCIT:C101295` (2 mentions) - the report calls it "whole exome sequencing (NCIT)"; NCIT calls it **Whole Exome Sequencing**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0859285` - called "UNVERIFIED as the named concept, note 1", "neurodevelopmental disorder with microcephaly, short stature, and speech delay"
- `HP:0000252` - called "microcephaly", "Microcephaly"
- `HP:0004322` - called "short stature", "Short stature"
- `HP:0010864` - called "severe intellectual disability", "Severe intellectual disability"
- `HP:0001263` - called "global developmental delay", "Global developmental delay"
- `HP:0001344` - called "absent speech", "Absent speech"
- `HP:0002465` - called "poor speech", "Poor speech"
- `HP:0001250` - called "seizure", "Seizure"
- `HP:0002069` - called "generalized tonic-clonic seizure", "Bilateral tonic-clonic seizure"
- `HP:0001252` - called "hypotonia", "Hypotonia"
- `HP:0002515` - called "waddling gait", "Waddling gait"
- `HP:0031936` - called "delayed ability to walk", "Delayed ability to walk"
- `HP:0000718` - called "aggressive behavior", "Aggressive behavior"
- `HP:0000729` - called "autistic behavior", "Autistic behavior"
- `HP:0000664` - called "synophrys", "Synophrys"
- `HP:0000582` - called "upslanted palpebral fissure", "Upslanted palpebral fissure"
- `HP:0033725` - called "thin corpus callosum", "Thin corpus callosum"
- `HP:0000486` - called "strabismus", "Strabismus"
- `HP:0000388` - called "otitis media", "Otitis media"
- `HP:0000708` - called "behavioral abnormality", "Atypical behavior"
- `HP:0000007` - called "autosomal recessive inheritance", "Autosomal recessive inheritance"
- `GO:0006888` - called "ER to Golgi vesicle-mediated transport", "endoplasmic reticulum to Golgi vesicle-mediated transport"
- `UBERON:0002310` - called "note 5", "hippocampus fimbria"
- `UBERON:0000908` - called "hippocampal commissure (search)", "hippocampal commissure"
- `NCIT:C15302` - called "physical therapy (NCIT)", "Physical Therapy"
- `NCIT:C121351` - called "occupational therapy (NCIT)", "Occupational Therapy"
- `NCIT:C15240` - called "genetic counseling (NCIT)", "Genetic Counseling"
- `NCIT:C264` - called "anticonvulsant agent (NCIT)", "Anticonvulsant Agent"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620027` (2 mentions), reported as "checked in EBI OLS4"