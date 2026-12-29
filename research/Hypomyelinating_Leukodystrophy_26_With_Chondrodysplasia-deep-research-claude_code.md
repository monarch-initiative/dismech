---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: true
start_time: '2026-12-05T01:58:25.560966'
end_time: '2026-12-05T01:58:25.565200'
duration_seconds: 0.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 26 With Chondrodysplasia
  mondo_id: MONDO:0859518
  category: Mendelian
  causal_genes: SLC35B2
  omim_id: OMIM:620269
  synonyms: HLD26; SLC35B2-related chondrodysplasia with hypomyelinating leukodystrophy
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
  web_search_requests: 9
  num_turns: 19
  total_cost_usd: 1.1489337550000003
  session_id: 5f5b8ffc-060d-45d6-be9c-1727b6e8162f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 31
  retrieval_calls: 29
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:20011239
  relevance_assessed: 8
  on_topic: 4
  unresolved_references:
  - DOI:10.1159/000551137/945267/Genetic-Skeletal-Disorders-with-Defects-in
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 65
  not_found: 0
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 2
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0859518
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 26, with chondrodysplasia
  labels_variant: 2
  obsolete_terms:
  - term_id: GO:0030206
    ontology_label: obsolete chondroitin sulfate biosynthetic process
    replaced_by: GO:0050650
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 26 With Chondrodysplasia
- **MONDO ID:** MONDO:0859518 (if available)
- **Causal gene(s):** SLC35B2
- **OMIM:** OMIM:620269
- **Synonyms:** HLD26; SLC35B2-related chondrodysplasia with hypomyelinating leukodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 26 With Chondrodysplasia** covering all of the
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

Still researching: I have the primary 2022 paper and model-organism leads, and I'm now checking PMIDs, mouse/IMPC data and recent reviews.

# Research Report: Hypomyelinating Leukodystrophy 26 With Chondrodysplasia (HLD26), caused by SLC35B2

**Scope and interpretation.** This report covers the disease with MONDO:0859518 / OMIM:620269, caused by biallelic variants in **SLC35B2**. SLC35B2 encodes PAPST1, the Golgi transporter for 3′-phosphoadenosine 5′-phosphosulfate (PAPS). It is not about the other numbered hypomyelinating leukodystrophies (HLD1–25), which have different genes. The human evidence comes from **one primary paper describing two patients** (Guasto et al., *Brain* 2022, PMID 35325049). I read that paper in full from the open-access PDF in the University of Pavia repository (https://iris.unipv.it//retrieve/handle/11571/1508448/619091/Brain%202022.pdf). My searches found no later case reports. Many template sections therefore have little or no data, and I say so where that applies.

**Retrieval limits.** I could not reach ClinVar (blocked by a CAPTCHA), the Orphanet, Monarch and OLS pages, the full OMIM entry, gnomAD or IMPC. I report no data from them. A web search failed on a query about SLC35B2 in CRISPR screens and virus entry, so that topic is left out.

---

## 1. Disease Information

**Overview.** HLD26 is an autosomal recessive syndromic chondrodysplasia combined with a hypomyelinating leukodystrophy. The MedGen definition (OMIM-derived) is: *"Hypomyelinating leukodystrophy-26 with chondrodysplasia (HLD26) is characterized by severe psychomotor delay"*. It continues with cerebral and cerebellar atrophy, corpus callosum hypoplasia, growth retardation, early-onset scoliosis and dislocation of large joints (MedGen UID 1840948, https://www.ncbi.nlm.nih.gov/medgen/1840948).

The founding paper's abstract states: *"We identified homozygous variants (c.1218_1220del and c.1224_1225del) in SLC35B2 in two patients with pre- and postnatal growth retardation, scoliosis, severe motor and intellectual disabilities and hypomyelinating leukodystrophy."* It concludes: *"Our data support that SLC35B2 functional impairment causes a novel syndromic chondrodysplasia with hypomyelinating leukodystrophy, most likely through a proteoglycan sulphation defect. This is the first time that SLC35B2 variants are associated with bone and brain development in human."* (PMID 35325049; doi:10.1093/brain/awac110).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 620269 | MedGen 1840948 |
| MONDO | MONDO:0859518 | MedGen 1840948 |
| MedGen | UID 1840948; concept C5830312 | MedGen |
| Gene | SLC35B2, 6p21.1, NCBI Gene 347734 | MedGen; Guasto 2022 |
| Disease Ontology | DOID:0070403 is the general "hypomyelinating leukodystrophy" parent term returned by search (https://disease-ontology.org/term/DOID:0070403). I could not find an HLD26-specific DOID. | search |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved. No HLD26-specific codes found. Likely parent groupings: ICD-10 E75.2/G37-type leukodystrophy codes and MeSH "Leukoencephalopathies" (not verified) | — |

**Synonyms.** HLD26; Chondrodysplasia with hypomyelinating leukodystrophy (OMIM alternative title, via MedGen); SLC35B2-related chondrodysplasia with hypomyelinating leukodystrophy.

**Data source type.** All data are **individual-patient** case descriptions: two probands, with segregation in Family A. The disease-level entries (OMIM, MedGen, MONDO) are built from those two cases.

---

## 2. Etiology

- **Causal factor.** The disease is genetic. It is caused by biallelic loss-of-function variants in SLC35B2. The authors conclude: *"loss-of-function biallelic variants in SLC35B2 are responsible for a severe autosomal recessive form of chondrodysplasia with hypomyelinating leukodystrophy"* (PMID 35325049, Discussion).
- **Genetic risk factors**
  - Parental consanguinity: Family A's parents were first cousins of Moroccan origin.
  - Uniparental isodisomy: in Family B, the proband was homozygous because of **maternal chromosome 6 uniparental isodisomy**. The mother was heterozygous and the father wild-type: *"Thorough analysis of ES data revealed a chromosome 6 uniparental isodisomy in the patient, spanning the complete chromosome 6"* (PMID 35325049).
- **Possible confounding variant.** Patient 1 also carried a homozygous **CUL7** missense variant, c.3184C>T (p.Arg1062Trp). CUL7 causes 3M syndrome. The authors judged that this variant does not explain the severity of the phenotype (PMID 35325049). Genomics England PanelApp rates SLC35B2 **Amber** for skeletal dysplasia for this reason, noting that other variants were present in both reported cases and further evidence is needed (https://panelapp.genomicsengland.co.uk/panels/309/gene/SLC35B2/).
- **Environmental risk factors.** None reported. Not applicable to this monogenic disorder.
- **Protective factors.** None known.
- **Gene–environment interactions.** None known.

---

## 3. Phenotypes

All phenotypes below come from the two patients in PMID 35325049, so the frequencies are n/2. HPO terms are drawn from the MedGen HPO list where possible.

| Phenotype | Type | Onset | Frequency | Suggested HPO |
|---|---|---|---|---|
| Prenatal growth restriction: short femora <3rd centile at 22 wk (P1); IUGR <10th centile (P2) | sign | prenatal | 2/2 | HP:0001511 Intrauterine growth retardation; HP:0003097 Short femur |
| Polyhydramnios (P1) / oligohydramnios (P2) | sign (pregnancy) | prenatal | 1/2 each | HP:0001561; HP:0001562 |
| Severe short stature: height <−8 SD at 12 y (P1); <−4 SD at 8 y (P2) | sign | congenital, progressive deficit | 2/2 | HP:0004322 Short stature (severe) |
| Short long bones | radiographic | congenital | ≥1/2 (P1) | HP:0003026 Short long bone |
| Large-joint dislocations: elbows, knees, hips (P1); hip anomaly with coxa valga and insufficient acetabular coverage (P2) | sign | congenital | 2/2 hip involvement; dislocations 1/2 | HP:0003042 Elbow dislocation; HP:0004976 Knee dislocation; HP:0002827 Hip dislocation; HP:0002673 Coxa valga |
| Scoliosis: lumbar (P1, 12 y); thoracic, already seen at 2 months (P2) | sign | infancy | 2/2 | HP:0002650 Scoliosis |
| Advanced carpal ossification | radiographic | infancy | 1/2 | HP:0001156-related; MedGen lists "Advanced ossification of carpal bones" |
| Hypoplastic cervical vertebrae C3–C4 | radiographic | infancy | 1/2 | "Hypoplastic cervical vertebrae" (MedGen HPO) |
| Small epiphyses / mild flattening of epiphyses at knees; abnormal ulnar epiphysis | radiographic | childhood | 1/2 (P2) | HP:0010585 Small epiphyses |
| Adducted thumbs, ulnar deviation | sign | congenital | 1/2 | HP:0001181 Adducted thumb; HP:0009487 Ulnar deviation of the hand |
| Joint hyperlaxity | sign | infancy | 1/2 | HP:0001382 Joint hypermobility |
| Pierre Robin sequence: cleft palate, retrognathia, glossoptosis | sign | congenital | 1/2 | HP:0000201; HP:0000175; HP:0000278; HP:0000162 |
| Flat face | sign | childhood | 1/2 | HP:0012368 Flat face |
| Valgus feet | sign | childhood | 1/2 | HP:0008081-type pes valgus |
| Feeding difficulties | symptom | neonatal | 1/2 | HP:0011968 Feeding difficulties |
| Severe global developmental delay / intellectual disability | sign | infancy | 2/2 | HP:0001263; HP:0010864 Intellectual disability, severe |
| Absent or very limited speech: no speech (P1); single words and signs (P2) | sign | childhood | 2/2 | HP:0001344 Absent speech |
| Motor: no walking or spontaneous mobility (P1); stands with support (P2) | sign | childhood | 2/2 | HP:0002540 Inability to walk |
| Axial hypotonia, from 2 months, moderate to severe (P2); no head control at 5 months (P1) | sign | infancy | 2/2 | HP:0008936 Axial hypotonia |
| Horizontal nystagmus, from 3 months | sign | infancy | 1/2 | HP:0000666 Horizontal nystagmus |
| Mild limb dystonia | sign | childhood | 1/2 | HP:0002451 Limb dystonia |
| No spasticity; normal nerve conduction (P2) | negative finding | — | — | — |
| Hypomyelinating leukodystrophy | imaging | infancy | 2/2 | HP:0002415 Leukodystrophy; HP:0012447 Abnormal myelination / HP:0003429 CNS hypomyelination |
| Thin / hypoplastic corpus callosum | imaging | infancy | 2/2 | HP:0033889 / HP:0002079 Hypoplasia of the corpus callosum |
| Cerebral atrophy (P1); mild cerebral and cerebellar atrophy at 8 y (P2) | imaging | childhood | 2/2 cerebral; 1/2 cerebellar | HP:0002059; HP:0001272 |
| Microcephaly at birth (P2, −3 SD); normal head circumference (P1, −0.5 SD) | sign | congenital | 1/2 | HP:0000252 |

**Severity and progression.** Both patients are severely affected. P1 at 12 years had no speech, could not walk and needed a seat brace. Growth failure worsened with age (P1: −4 SD at birth, −6 SD at 32 months, below −8 SD at 12 years). On MRI, P1 showed *"severe hypomyelination with progressive white matter loss"* between 9 months and 4 years. P2 showed *"no progression of central myelination"* and mild white-matter volume loss at 8 years (PMID 35325049, Fig. 2 legend).

**Quality of life.** No formal QoL instrument has been used. Function is severely limited: non-ambulant or ambulant only with support, minimal communication, and orthopaedic surgery needed.

---

## 4. Genetic / Molecular Information

**Gene.** SLC35B2 (solute carrier family 35 member B2; PAPST1). Location 6p21.1. NCBI Gene 347734. Mouse ortholog: MGI:1921086, NCBI Gene 73836 (https://www.informatics.jax.org/marker/MGI:1921086). The gene has 4 exons. The protein is 432 amino acids, about 47.5 kDa, with 8 transmembrane domains (PMID 35325049). Kamiyama et al. 2003 first identified the protein as a PAPS transporter: *"We have identified a novel human gene encoding a PAPS transporter, which we have named PAPST1"* (PMID 12716889, *J Biol Chem*). It shares 48.1% identity with Drosophila Slalom and localizes to the Golgi. HGNC ID: not retrieved.

**Reported pathogenic variants** (transcript NM_178148.3, both in exon 4 and in or near TM8):

| Variant | Protein | Type | Zygosity / segregation | Population frequency | Patient |
|---|---|---|---|---|---|
| c.1218_1220del | p.Leu407del | in-frame deletion of a conserved Leu in the last TM domain | homozygous; parents and two sisters heterozygous | *"never been reported in dbSNP, EXAC, GnomAD and public databases"* | P1, Moroccan, consanguineous |
| c.1224_1225delAG | p.Arg408SerfsTer18 | frameshift; lacks the last 8 amino acids and adds a new C-terminus | homozygous by maternal chromosome 6 iUPD; mother heterozygous, father wild-type | absent from dbSNP, ExAC, gnomAD | P2, Spanish, non-consanguineous |

(PMID 35325049.) GeneCards lists both variants as pathogenic for HLD26 (https://www.genecards.org/cgi-bin/carddisp.pl?gene=SLC35B2). I could not verify ClinVar accession numbers or review status.

- **Origin.** Germline.
- **Functional consequence.** Loss of function / hypomorphic. mRNA was reduced in patient fibroblasts to about 40–50% of control (Fig. 4A). Steady-state levels of overexpressed protein were normal, but the mutant protein had lost its specific Golgi localization. Chondroitin sulphate (CS) sulfation was reduced.
- **Modifier genes.** None established. Patient 1's homozygous CUL7 p.Arg1062Trp variant could contribute to the growth phenotype.
- **Epigenetics.** No data.
- **Chromosomal abnormality.** Chromosome 6 uniparental isodisomy (the mechanism of homozygosity in P2). No deletions or CNVs reported.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known. Not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic SLC35B2 variants in exon 4, in or near the 8th transmembrane domain** lead to **reduced SLC35B2 mRNA** in patient fibroblasts (demonstrated, PMID 35325049). For the frameshift allele, the reduction is plausibly due to nonsense-mediated or other decay; this is inferred.
2. The altered TM8 region results in **loss of Golgi-specific localization** of PAPST1. Wild-type protein colocalized with GM130, whereas mutant proteins showed *"a diffuse c-myc staining with only partial colocalization with GM130"* (demonstrated in transfected HEK293F cells).
3. Reduced and mislocalized transporter leads to **decreased PAPS import from the cytosol into the Golgi lumen**. This is **inferred**: PAPS transport was not measured directly in patient cells. The authors write that mislocalization *"results in decreased PAPS transport into the Golgi and consequently decreased GAG sulphation."* The second PAPS transporter, SLC35B3/PAPST2, likely provides partial compensation (inferred).
4. Lower luminal PAPS results in **under-sulfation of glycosaminoglycans by Golgi sulfotransferases** (demonstrated).
   - In β-xyloside-primed fibroblasts, the non-sulfated CS disaccharide ΔDi-0S was 11.3% (P1) and 6.5% (P2), against 1.4% ± 0.3% in 5 controls (P ≤ 0.01).
   - Serum bikunin CS showed loss of negative charge on 2-DE, *"consistent with CS hyposulphation."*
   - Heparan sulfate was not studied.
5. **Branch A, skeleton.** CS proteoglycan hyposulfation in growth-plate cartilage extracellular matrix leads to abnormal chondrocyte differentiation and endochondral ossification. This in turn results in short long bones, severe growth retardation, joint laxity and dislocations, scoliosis and epiphyseal changes. This step is **inferred by analogy** with other sulfation chondrodysplasias (PMID 32295296) and with the zebrafish *pinscher* model, in which hypertrophic chondrocyte differentiation and bone formation fail (PMID 18654627).
6. **Branch B, brain/myelin (hypothetical).** Several routes are proposed:
   - 6a. Reduced heparan sulfate and CS proteoglycan sulfation in the developing brain impairs neurogenesis, axon guidance and oligodendrocyte development. SLC35B2 expression is higher in fetal than adult brain, and mouse single-cell data show high *Slc35b2* in oligodendrocytes and microglia.
   - 6b. PAPS is also the sulfate donor for **galactosylceramide → sulfatide** (cerebroside sulfotransferase in the Golgi). Lack of sulfatide is proposed to cause **myelin malfunction** and hence hypomyelination.
   - 6c. A speculative link through D-serine/NMDA signalling, based on rat dsm-1. All of 6a–6c are **hypotheses** put forward in the Discussion of PMID 35325049 and have not been demonstrated.
7. **Clinical result.** Hypomyelinating leukodystrophy with thin corpus callosum and atrophy, leading to severe psychomotor and intellectual disability, hypotonia and nystagmus. Together with Branch A this produces the combined chondrodysplasia–leukodystrophy phenotype.

### Checklist detail

- **Pathways.** PAPS biosynthesis and transport, Golgi sulfation, CS/dermatan sulfate and heparan sulfate GAG biosynthesis. Reactome lists the SLC35B2-mediated transport reaction (R-HSA-741454, https://reactome.org/content/detail/R-HSA-741454). In Drosophila, loss of *slalom* disrupts Wg and Hh signalling (PMID 12853478), so in vivo morphogen signalling depends on PAPS transport.
- **Protein dysfunction.** Partial loss of function through decreased expression and mislocalization of an 8-TM nucleotide-sugar-transporter-family protein. No misfolding or aggregation data.
- **Metabolic / biochemical.** GAG hyposulfation, specifically more ΔDi-0S in CS. Possibly reduced sulfatide (hypothetical).
- **Immune, epigenetic, omics, single-cell, spatial, CRISPR data.** None specific to the disease.
- **Suggested GO terms**
  - GO:0046964 3′-phosphoadenosine 5′-phosphosulfate transmembrane transporter activity
  - GO:1902559 3′-phospho-5′-adenylyl sulfate transmembrane transport
  - GO:0030206 chondroitin sulfate biosynthetic process
  - GO:0015012 heparan sulfate proteoglycan biosynthetic process
  - GO:0006477 protein sulfation
  - GO:0042552 myelination
  - GO:0001958 endochondral ossification
  - GO:0002063 chondrocyte development
  - GO:0050427 3′-phosphoadenosine 5′-phosphosulfate metabolic process
  - Mouse GO annotation "peptidyl-tyrosine sulfation" (IMP, PMID 20011239, via MGI)
- **Suggested CL terms.** CL:0000138 chondrocyte; CL:0000743 hypertrophic chondrocyte; CL:0000128 oligodendrocyte; CL:0002453 oligodendrocyte precursor cell; CL:0000540 neuron; CL:0000057 fibroblast (the assay cell type).

---

## 7. Anatomical Structures Affected

- **Primary systems.** Skeletal system (UBERON:0001434) and central nervous system white matter (UBERON:0002316).
- **Specific sites**
  - Long bones (UBERON:0002495)
  - Epiphyses
  - Vertebral column (UBERON:0001130), including cervical vertebrae C3–C4
  - Hip joint (UBERON:0001485), elbow (UBERON:0001490) and knee (UBERON:0001485-adjacent; knee joint UBERON:0001485 should be checked against hip)
  - Carpal bones
  - Palate (cleft) and mandible (retrognathia)
  - Brain: corpus callosum (UBERON:0002336), cerebral hemisphere white matter, cerebellum (UBERON:0002037), posterior limb of internal capsule, cerebellar peduncles
- **Tissue.** Cartilage (UBERON:0002418); growth plate (inferred); myelin.
- **Subcellular.** Golgi membrane (GO:0000139) and Golgi apparatus (GO:0005794), which is where the protein normally sits and where the mislocalization is seen. Cytosol is the site of PAPS synthesis.
- **Lateralization.** Bilateral and symmetric brain involvement. Skeletal dislocations were bilateral in P1 (elbows, knees), though hip surgery was on the right only.

---

## 8. Temporal Development

- **Onset.** Prenatal. Short femora, IUGR and polyhydramnios or oligohydramnios were seen between 22 and 37 weeks. Skeletal and craniofacial signs were present at birth. Hypotonia, nystagmus and scoliosis appeared by 2–3 months. MRI showed absent myelination at 2.5 months (P2) and myelin defects at 9 months (P1).
- **Course.** Chronic and lifelong.
  - Growth failure worsens relative to peers.
  - Myelination is static or does not progress (P2), or white matter is progressively lost (P1, 9 months to 4 years).
  - Some developmental gains still occur (P2 stood with support and used a few words by 8 years).
- **Stages, remission, critical periods.** None defined. The authors note the importance of sulfation in fetal brain development, which suggests a prenatal or early-postnatal vulnerable window (inferred).

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive (OMIM via MedGen; PMID 35325049).
- **Penetrance and expressivity.** Unknown with n = 2. Heterozygous carriers (parents and two sisters in Family A) were unaffected. Severity differs somewhat between the two patients (P1 more severe skeletally, with Pierre Robin sequence).
- **Mechanisms of homozygosity.** Consanguinity (Family A); maternal chromosome 6 uniparental isodisomy (Family B). If the iUPD is confirmed, recurrence risk for Family B is low, because the father is non-carrier (inference from standard genetics).
- **Anticipation, germline mosaicism, founder effects.** None reported.
- **Epidemiology.** Ultra-rare. Two patients reported worldwide, both female, one of Moroccan and one of Spanish origin. Prevalence, incidence, carrier frequency and sex ratio are unknown. gnomAD carrier frequency was not retrieved; both variants were absent from gnomAD.

---

## 10. Diagnostics

- **Genetic testing.** The disorder was diagnosed by **exome sequencing**, using a filter of allele frequency below 0.01 in ExAC, 1000 Genomes and gnomAD plus PolyPhen-2, SIFT, CADD and MutationTaster, and confirmed by **Sanger sequencing of exon 4**. GeneMatcher linked the two families (PMID 35325049).
  - Recommended approach: exome or genome sequencing in a child with chondrodysplasia, joint dislocations and hypomyelination.
  - SLC35B2 appears on the Genomics England skeletal dysplasia panel (Amber) and in NCBI GTR (https://ncbi.nlm.nih.gov/gtr/genes/347734).
  - SNP-array or exome-based **UPD analysis** is useful when a homozygous variant is found in only one parent.
  - CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated.
- **Biochemical, research-level tests (not validated clinically)**
  - HPLC disaccharide analysis of chondroitin sulfate from β-xyloside-primed fibroblasts (raised ΔDi-0S).
  - Serum bikunin 2-D gel electrophoresis after chondroitinase ABC, showing hyposulfation shift. One-dimensional bikunin western blots were normal.
- **Imaging**
  - Brain MRI: diffuse supra- and infratentorial hypomyelination (T2 hyperintensity, including posterior limb of the internal capsule and cerebellar peduncles), thin corpus callosum, cerebral and cerebellar atrophy. MR spectroscopy was normal (P2).
  - Skeletal survey: short long bones, large-joint dislocations, advanced carpal ossification, hypoplastic C3–C4, scoliosis, coxa valga, small or flattened epiphyses.
  - Prenatal ultrasound: short long bones.
- **Electrophysiology.** Nerve conduction was normal (P2), which argues against a peripheral neuropathy component.
- **Differential diagnosis** (from PMID 35325049 and the related nosology)
  - 3M syndrome (CUL7): considered in P1; ID and dislocations argue against it.
  - Other proteoglycan or GAG-linkage disorders with dislocations and/or ID: XYLT1, B3GALT6, CHSY1, CHST14 (Ehlers–Danlos type), CHST3, the sulfation chondrodysplasias (SLC26A2, PAPSS2; review PMID 32295296), and CANT1.
  - SLC-family brain–bone disorders: SLC17A5 (sialic acid storage, with hypomyelination), SLC35A3-CDG, SLC29A3 and SLC35A2-CDG.
  - Other hypomyelinating leukodystrophies (HLD1–25, e.g. PLP1, POLR3A/B, DEGS1).
  - Key distinguishing feature: hypomyelination *combined with* a dislocation-type chondrodysplasia.
- **Clinical criteria.** No standardized criteria exist.
- **Screening.** No newborn screening. Carrier testing and prenatal or preimplantation testing are feasible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival.** No data. Both patients were alive at last report, at 12 and 8 years.
- **Morbidity.**
  - Profound motor disability (non-ambulant, or standing with support).
  - Absent or minimal speech; severe intellectual disability.
  - Extreme short stature (below −8 SD in P1).
  - Progressive scoliosis needing a brace.
  - Hip dislocation needing surgery.
  - Early feeding difficulties.
- **Potential complications** (inferred, not reported): respiratory compromise from scoliosis, and cervical spine instability given hypoplastic C3–C4.
- **Prognostic factors and biomarkers.** None known.
- **QoL measures.** None used.

---

## 12. Treatment

There is **no disease-specific therapy**, and I found no clinical trials for SLC35B2 or HLD26. The management reported in PMID 35325049 is supportive:

| Intervention | Patient | Suggested NCIT term |
|---|---|---|
| Physiotherapy | P1 | Physical Therapy (C17288-type) |
| Speech therapy | P1 | Speech Therapy |
| Cleft palate repair at 18 months | P1 | Cleft palate repair / Palatoplasty |
| Hip surgery: nailing for right hip dislocation | P1 | Orthopedic Surgical Procedure |
| Seat brace / spinal orthosis for scoliosis | P1 | Orthosis |

(NCIT codes not verified; the term labels are suggestions.)

Gene, cell, RNA and targeted therapies, and pharmacogenomics, are not available or not applicable. Reasonable supportive care, inferred from general leukodystrophy and skeletal dysplasia practice rather than disease-specific evidence, includes:
- nutritional and feeding support
- airway assessment in Pierre Robin sequence
- cervical spine imaging before anaesthesia
- orthopaedic scoliosis and hip surveillance
- seizure monitoring (none reported)

---

## 13. Prevention

- **Primary and secondary prevention.** Limited to genetic counselling for families. Options are carrier testing of relatives (two carrier sisters were identified in Family A), prenatal diagnosis and preimplantation genetic testing.
- **UPD-mediated cases.** Recurrence risk is expected to be low.
- **Tertiary prevention.** Orthopaedic and respiratory surveillance (inferred).
- **Not applicable.** Vaccines, behavioural or public-health interventions, and prophylaxis.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease.** None found in OMIA (not searched directly) or the literature I retrieved. Zoonotic potential is not applicable.
- **Orthologs and conservation.** PAPST1 function is conserved:
  - Mouse *Slc35b2*: MGI:1921086, Gene 73836.
  - Drosophila *slalom* (*sll*): 48.1% identity with human PAPST1 (PMID 12716889). Described as *"a transmembrane protein required to transport adenosine 3'-phosphate 5'-phosphosulfate from the cytosol"* into the Golgi, essential for development (PMID 12853478).
  - Zebrafish *slc35b2* (*papst1*/*pinscher*): PMID 18654627.
  - *C. elegans* *pst-1*: cited in PMID 35325049.
  - Rat *dsm-1*: cited in PMID 35325049.

---

## 15. Model Organisms

| Model | Genetic lesion | Phenotype and relevance | Evidence |
|---|---|---|---|
| **Zebrafish *pinscher* (*pic*)** (ZFIN ZDB-PUB-080728-16) | *slc35b2/papst1* mutant (positional cloning) | *"encodes a sulphate transporter required for sulphation of glycans."* Cartilage elements are short and thick. Chondrocytes differentiate early, but hypertrophic differentiation and bone formation are lost. The defect is cell-autonomous. Total sulfated GAGs are reduced. **Recapitulates the chondrodysplasia**; the CNS was not studied for myelin. | PMID 18654627 (Clément et al., *PLoS Genet* 2008) |
| **Drosophila *slalom*** | loss-of-function | Segment-polarity defects; impaired Wg and Hh signalling; needed for dorsal–ventral axis determination. Shows the developmental-signalling role. | PMID 12853478 (Lüders et al., *EMBO J* 2003) |
| **Mouse ES cells** | RNAi knockdown of Papst1 and Papst2 | *"RNAi-mediated knockdown of each PAPST induced the reduction of chondroitin sulfate (CS) chain sulfation"*, affecting maintenance and differentiation of ES cells | PMID 20011239 (Sasaki et al., *PLoS One* 2009) |
| ***C. elegans* *pst-1*** | loss-of-function | Defects in neuronal migration, axon guidance and fasciculation, linked to reduced complexity of heparan sulfate modification. Relevant to the neurological branch. | cited in PMID 35325049 (primary PMID not retrieved) |
| **Mouse knockout** | An endonuclease-mediated (CRISPR) allele from Cyagen is listed in MGI/NCBI | Phenotype data not retrieved. **No published mouse model of HLD26** was found. | MGI:1921086 |
| **Human cellular** | Patient dermal fibroblasts; HEK293F cells with overexpressed Myc-tagged mutant SLC35B2 | CS hyposulfation; protein mislocalization | PMID 35325049 |

**Limitations.** No model has examined myelination or the combined bone–brain phenotype. A conditional mouse with oligodendrocyte- or chondrocyte-specific loss, or iPSC-derived oligodendrocytes, would be the most informative next step (suggestion).

---

## Key Evidence Summary

| PMID | Citation | Key quote |
|---|---|---|
| 35325049 | Guasto A et al. *Brain* 2022;145(10):3711–3722 | "we detected proteoglycan sulphation impairment in SLC35B2 patient fibroblasts and serum" |
| 12716889 | Kamiyama S et al. *J Biol Chem* 2003 | "We have identified a novel human gene encoding a PAPS transporter, which we have named PAPST1" |
| 12853478 | Lüders F et al. *EMBO J* 2003 | Slalom encodes a PAPS transporter essential for development in Drosophila |
| 18654627 | Clément A et al. *PLoS Genet* 2008 | "Positional cloning of pic reveals that it encodes a sulphate transporter required for sulphation of glycans" |
| 20011239 | Sasaki N et al. *PLoS One* 2009 | "RNAi-mediated knockdown of each PAPST induced the reduction of chondroitin sulfate (CS) chain sulfation" |
| 32295296 | Paganini C et al. *Int J Mol Sci* 2020 (review) | "Alteration in each step of sulfate metabolism can affect macromolecular sulfation, leading to the onset of diseases" |

**Other sources:** [PubMed 35325049](https://pubmed.ncbi.nlm.nih.gov/35325049/) · [Pavia open-access PDF](https://iris.unipv.it//retrieve/handle/11571/1508448/619091/Brain%202022.pdf) · [MedGen 1840948](https://www.ncbi.nlm.nih.gov/medgen/1840948) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/309/gene/SLC35B2/) · [GeneCards SLC35B2](https://www.genecards.org/cgi-bin/carddisp.pl?gene=SLC35B2) · [MGI:1921086](https://www.informatics.jax.org/marker/MGI:1921086) · [PMC2453328 (zebrafish)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2453328) · [Reactome R-HSA-741454](https://reactome.org/content/detail/R-HSA-741454) · [NCBI GTR SLC35B2](https://ncbi.nlm.nih.gov/gtr/genes/347734) · [MDPI SLC35 review](https://www.mdpi.com/2673-8449/4/3/17) · [Karger GAG skeletal disorders review](https://karger.com/msy/article/doi/10.1159/000551137/945267/Genetic-Skeletal-Disorders-with-Defects-in)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1159/000551137/945267/Genetic-Skeletal-Disorders-with-Defects-in` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20011239` *(abstract only)*: "peptidyl-tyrosine sulfation"
  - Text part not found as substring: 'peptidyl-tyrosine sulfation' (note: only abstract available for PMID:20011239, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 5 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859518` (2 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 26, with chondrodysplasia**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0030206` (obsolete chondroitin sulfate biosynthetic process) (1 mention) - replaced by `GO:0050650`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001485` (3 mentions) - the report calls it "Hip joint"; UBERON calls it **knee joint**
- `UBERON:0002336` (1 mention) - the report calls it "Brain: corpus callosum"; UBERON calls it **corpus callosum**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.