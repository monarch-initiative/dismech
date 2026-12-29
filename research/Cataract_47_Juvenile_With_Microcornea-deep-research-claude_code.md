---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-25T06:24:38.582021'
end_time: '2026-12-25T06:35:52.262574'
duration_seconds: 673.68
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 47 Juvenile With Microcornea
  mondo_id: MONDO:0012786
  category: Mendelian
  causal_genes: SLC16A12
  omim_id: OMIM:612018
  synonyms: cataract 47, juvenile, with microcornea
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
  - claude-opus-5-6
  web_search_requests: 13
  num_turns: 36
  total_cost_usd: 2.2236783449999997
  session_id: b6f02ac3-a969-4ded-8e00-316fcfa9ef84
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 164
  retrieval_calls: 160
  assistant_text_blocks: 5
citation_count: 35
reference_validation:
  total_references: 34
  verified: 27
  not_found: 7
  unverifiable: 0
  confabulation_rate: 0.206
  quotes_checked: 24
  quotes_valid: 21
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:23578822
  - PMID:33459166
  - PMID:21778275
  relevance_assessed: 27
  on_topic: 15
  unresolved_references:
  - DOI:10.1055/s-2007-962943
  - DOI:10.1016/j.ajhg.2007.12.013
  - DOI:10.1167/iovs.10-5193
  - DOI:10.1167/iovs.10-6579
  - DOI:10.1093/hmg/ddt175
  - DOI:10.1681/ASN.2015040411
  - DOI:10.1093/hmg/ddx310
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 23
  not_configured: 5
  not_configured_terms:
  - OMIM:612018
  - DOID:0070353
  - MGI:2147716
  - RGD:1311468
  - GARD:0017196
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 47 Juvenile With Microcornea
- **MONDO ID:** MONDO:0012786 (if available)
- **Causal gene(s):** SLC16A12
- **OMIM:** OMIM:612018
- **Synonyms:** cataract 47, juvenile, with microcornea
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 47 Juvenile With Microcornea** covering all of the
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

Direct downloads are blocked here, so I'll read the pages with the fetch tool.

PubMed and PMC web pages refuse automated reads. NCBI's and Europe PMC's public APIs are meant for programs, and E-utilities has already answered, so I'll use those.

# Cataract 47, juvenile, with microcornea (CTRCT47): disease characteristics report

**Scope.** This report covers MONDO:0012786 / OMIM:612018, caused by **SLC16A12** HGNC:23094 (SLC16A12) at 10q23.31, which encodes monocarboxylate transporter 12 (MCT12, also called CRT2).

**Evidence limits**
- Primary papers were read as PubMed abstracts, retrieved through NCBI E-utilities. Full texts were not accessible.
- A few details come only from search-result excerpts of full papers. They are marked **[excerpt]** and should be checked against the paper before curation.
- The OMIM, Orphanet and gnomAD pages could not be read.

**Main points for curation**
1. The syndrome rests on **one Swiss family** and **one established variant**.
2. **Renal glucosuria should not be annotated as an SLC16A12 phenotype.** A 2016 re-study traced it to a separate *SLC5A2* variant ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)).
3. The variant acts dominantly and the truncated protein is retained in the ER. How that clouds the lens has not been shown.

---

## 1. Disease information

**Overview.** CTRCT47 is an autosomal dominant eye disorder that combines progressive juvenile cataract with bilateral microcornea. It was first described clinically in 2007 ([PMID 17458810](https://pubmed.ncbi.nlm.nih.gov/17458810/)) and linked to SLC16A12 in 2008 ([PMID 18304496](https://pubmed.ncbi.nlm.nih.gov/18304496/)). The original description included renal glucosuria. The 2016 re-study concluded: "Thus, glucosuria is not part of the MCT12 mutation syndrome." ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)).

**Identifiers** ([OLS record for MONDO:0012786](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0012786))

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0012786 (juvenile cataract-microcornea-renal glucosuria syndrome) |
| OMIM | 612018 (gene entry 611910) |
| Orphanet | 247794 |
| MeSH | C567434 |
| Disease Ontology | DOID:0070353 |
| GARD | 0017196 |
| UMLS / MedGen | C4310806 / 934773 |
| SNOMED CT | 722457005 |
| ICD-10 / ICD-11 | No specific code found in the sources retrieved |

**Synonyms:** CTRCT47; CJMG; cataract 47, juvenile, with microcornea; cataract, juvenile, with microcornea and glucosuria. The Mondo label still includes "renal glucosuria", which predates the 2016 finding.

**Source of the information:** aggregated disease-level resources, all built on published research on one extended family. No EHR-derived data were found.

---

## 2. Etiology

**Primary cause (human genetic evidence).** A heterozygous germline nonsense variant in SLC16A12.
- Linkage placed the defect "within a 3 cM region on chromosome 10q23.13" ([PMID 18304496](https://pubmed.ncbi.nlm.nih.gov/18304496/)).
- The authors reported: "we have identified a nonsense mutation in a member of the carboxylic acid transporter family SLC16."

**Risk factors**
- *Genetic:* the only established risk is inheriting the family variant.
- *Related, distinct phenotype (age-related cataract):*
  - The c.-17A>G 5′UTR variant and the common SNP rs3740030 were linked to age-related cataract in a Swiss population: "(odds ratio approximately 2.2; confidence intervals, 1.23-4.3)" ([PMID 20181839](https://pubmed.ncbi.nlm.nih.gov/20181839/)).
  - A later study of 877 patients found that for rs3740030 "risk could not be established" in the Asian cohorts ([PMID 29088427](https://pubmed.ncbi.nlm.nih.gov/29088427/)).
- *Environmental:* none reported for CTRCT47.

**Protective factors.** None are established. One group speculated about a "potential preventive power of creatine supplementation", in the context of age-related vision impairment ([PMID 23578822](https://pubmed.ncbi.nlm.nih.gov/23578822/)). This has not been tested in CTRCT47.

**Gene–environment interactions.** No data found.

---

## 3. Phenotypes

Counts come from the 2007 clinical report ([PMID 17458810](https://pubmed.ncbi.nlm.nih.gov/17458810/)) unless stated. In that study, "11 of 17 family members in three generations underwent ophthalmic assessment and urine analysis". The other six were assessed from records or questionnaires.

| Phenotype | HPO term | Type | Onset and course | Frequency | Attribution to SLC16A12 |
|---|---|---|---|---|---|
| Juvenile cataract | HP:0001118 (Juvenile cataract) | Clinical sign | Juvenile, progressive | 11 family members | Yes; cosegregates |
| Microcornea | HP:0000482 (Microcornea) | Physical sign | Age of onset not stated | 8/8 affected members examined, all bilateral | Yes; cosegregates |
| Glucosuria | HP:0003076 (Glycosuria) | Laboratory | Not stated | 6 of the examined affected members | **No; due to SLC5A2** |
| Altered guanidinoacetate handling | No term looked up | Laboratory | Not stated | Seen in variant carriers; count not available | Yes ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)) |

**Supporting quotes**
- "Eleven family members had progressive juvenile cataract."
- "Eight affected members available for clinical examination had bilateral microcornea, not associated with microphthalmos."

**Other counts and thresholds**
- The 2008 paper counted glucosuria in 9 of 12 cataract patients **[excerpt]** ([PMC2427214](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427214)).
- The 2016 re-study found renal glucosuria in 5 of 11 members with cataract and available renal data **[excerpt]** ([PMC4849831](https://pmc.ncbi.nlm.nih.gov/articles/PMC4849831)).
- Microcornea was assigned for values below 11.0 mm **[excerpt]** ([2008 paper](https://www.researchgate.net/publication/5548968_Mutation_of_Solute_Carrier_SLC16A12_Associates_with_a_Syndrome_Combining_Juvenile_Cataract_with_Microcornea_and_Renal_Glucosuria)).

**Useful modifier terms:** HP:0000006 (Autosomal dominant inheritance), HP:0003621 (Juvenile onset), HP:0003676 (Progressive).

**Not available:** cataract morphology, exact ages, individual corneal diameters, visual acuity and severity grading.

**Quality of life.** No study has measured it in CTRCT47. Reduced vision, HP:0007663 (Reduced visual acuity), is an expected effect of cataract, but the abstracts do not report it.

---

## 4. Genetic and molecular information

**Causal gene** ([HGNC](https://rest.genenames.org/fetch/symbol/SLC16A12); [UniProt Q6ZSM3](https://rest.uniprot.org/uniprotkb/Q6ZSM3.txt))
- HGNC:23094 (SLC16A12); NCBI Gene 387700; Ensembl ENSG00000152779; UniProt Q6ZSM3 (516 amino acids).

**Established pathogenic variant**

| Attribute | Value |
|---|---|
| Literature name | c.643C>T, p.Q215X ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)) |
| Current name | NM_213606.4:c.733C>T, p.Gln245Ter |
| Genomic position | GRCh38 chr10:89438899 G>A; rs121909386 |
| ClinVar | [VCV000000784](https://www.ncbi.nlm.nih.gov/clinvar/variation/784/): Pathogenic, "no assertion criteria provided", one submission, last evaluated 2011 |
| Class | Nonsense; germline; heterozygous |
| Population frequency | TOPMed 0.00001 (from ClinVar); gnomAD not retrieved |

**Two nomenclature traps**
- *Numbering.* Q215X and Q245X are the same variant. The two systems differ by 30 residues (90 nucleotides). ClinVar lists Q215* as an alias.
- *Nucleotide change.* The 2016 abstract prints c.643C>**A** ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)). This looks like a typographical error. Ensembl VEP shows the codon change as CAG to TAG, which requires C>T. A C>A change would encode lysine, not a stop (my inference).

**Other ClinVar findings** (via [E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=300&term=SLC16A12%5Bgene%5D+AND+%22clinsig+pathogenic%22%5BProperties%5D))
- Of 18 "pathogenic" records matching the gene, only VCV000000784 is a single-gene variant. The other 17 are multigene copy-number changes and do not support CTRCT47.
- Two other nonsense variants are classified as **uncertain significance**: c.620T>A (p.Leu207Ter), submitted for this disease, and c.1498C>T (p.Gln500Ter).
- p.Leu207Ter truncates before the known pathogenic site. Clinical follow-up of carriers would test whether truncation alone causes disease.

**Functional consequence.** The abstracts disagree on the model:
- *Against haploinsufficiency:* the variant "causes juvenile cataract by a defect in protein trafficking rather than by haploinsufficiency" ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)).
- *Possible dominant-negative effect:* heterozygous knockout rats resemble wild type, which the authors relate to a "dominant-negative mechanism" for the human variant ([PMID 33459166](https://pubmed.ncbi.nlm.nih.gov/33459166/)).
- *Complication:* in co-expression experiments the full-length protein still reached the plasma membrane ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)). That argues against a simple trafficking-type dominant-negative effect. A toxic effect of the retained protein is a plausible alternative but is unproven (my inference).

**Variants in age-related cataract (not CTRCT47)**
- 13 very rare heterozygous substitutions were found in 15 of 877 patients.
- "Four variants (p.Ser158Pro, p.Gly205Val, p.Pro395Gln and p.Ser453Arg) displayed severe reduction in both model systems" ([PMID 29088427](https://pubmed.ncbi.nlm.nih.gov/29088427/)).
- p.G407S also reduced creatine transport ([PMID 23578822](https://pubmed.ncbi.nlm.nih.gov/23578822/)). UniProt lists G437S as uncertain significance in age-related cataract; the 30-residue offset suggests it is the same variant.

**Second locus in the index family.** HGNC:11037 (SLC5A2), c.265G>A, p.A89T, segregated with glucosuria. The authors describe a digenic syndrome in this family ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)). SLC5A2 is not a modifier of the eye disease.

**Modifier genes, epigenetics, disease-specific chromosomal abnormalities.** No data found.

---

## 5. Environmental information

No toxic, occupational, lifestyle or infectious factor has been reported for CTRCT47. Infectious agents are not applicable to this Mendelian condition.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Heterozygous SLC16A12 nonsense variant (p.Q215X)** *introduces* a premature stop codon. **Demonstrated** (human genetics).
2. The premature stop *results in* a truncated MCT12 lacking residues 245–516 of the 516-residue protein. **Predicted.** It was modeled with a construct (MCT12:214Δ); I found no data on the endogenous protein in patients.
3. The truncated protein *fails to traffic* and *is retained in* the endoplasmic reticulum. **Demonstrated in cultured cells.**
4. The mechanism then *branches*:
   - **4a. Reduced transport:** less MCT12 at the membrane *leads to* altered creatine movement in lens cells. **Inferred.** Complete loss in rats causes no eye phenotype, so this branch alone seems insufficient.
   - **4b. Toxic or dominant-negative effect:** retained mutant protein *disturbs* lens-cell protein handling. **Hypothesized.** The abstracts report no ER-stress markers.
   - **4c. Kidney:** the variant *alters* guanidinoacetate handling. **Demonstrated in carriers**; no clinical consequence is reported.
5. Branch 4a and/or 4b *leads to* loss of lens homeostasis. **Inferred.**
6. Loss of lens homeostasis *results in* progressive lens opacity, i.e. juvenile cataract. The variant–disease link is **demonstrated by cosegregation**; the intermediate steps are not.
7. **Microcornea** *arises from* an unknown developmental effect. No mechanism has been tested.

A separate chain explains the glucosuria. *SLC5A2* p.A89T *impairs* SGLT2 trafficking and transport, which *results in* renal glucosuria ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)).

### Supporting detail

**Normal protein function**
- MCT12 is a creatine transporter with "a Vmax of 838.8 pmol/h/oocyte and a Km of 567.4 µm" ([PMID 23578822](https://pubmed.ncbi.nlm.nih.gov/23578822/)).
- It works by facilitated diffusion: "MCT12 mediates facilitative diffusion of creatine, depending on the concentration gradient" ([PMID 32249133](https://pubmed.ncbi.nlm.nih.gov/32249133/)). It may therefore release creatine as well as take it up.
- A 2026 study developed a tunable co-expression method to measure its turnover rate and K<sub>M</sub>; the abstract gives no values ([PMID 42866217](https://pubmed.ncbi.nlm.nih.gov/42866217/)).

**Chaperone dependence**
- "MCT12 was identified as another MCT isoform that requires CD147 for trafficking to the cell surface." ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)). CD147 is encoded by HGNC:1116 (BSG).
- Extra CD147 "led to a partial recovery of the defective uptake activity" for some age-related cataract variants ([PMID 29088427](https://pubmed.ncbi.nlm.nih.gov/29088427/)). The abstract does not report rescue of p.Q215X.

**Lens biology**
- MCT12 was detected in rat lens epithelium and secondary fiber cells at postnatal day 1 ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)).
- SLC16A12 and the other creatine transporter gene, SLC6A8, have similar transcript levels in lens ([PMID 23578822](https://pubmed.ncbi.nlm.nih.gov/23578822/)). The two may work in parallel, which could explain why knockout rats keep clear lenses (my inference).

**Metabolic changes**
- Carriers "exhibited reduced plasma levels and increased fractional excretion of guanidinoacetate", with normal creatine ([PMID 26376857](https://pubmed.ncbi.nlm.nih.gov/26376857/)).
- *Unresolved conflict:* the 2016 study found that MCT12 does not carry guanidinoacetate in oocytes. A 2020 study found that it does, with a K<sub>m</sub> of 3.38 mM for rat MCT12 ([PMID 32781157](https://pubmed.ncbi.nlm.nih.gov/32781157/)).

**Not reported for this disease:** immune involvement, epigenetic change, patient-tissue omics, single-cell or spatial studies, and functional genomic screens. My search found no single-cell lens study focused on SLC16A12.

**Suggested terms**

| Category | Terms |
|---|---|
| Biological process | GO:0015881 (creatine transmembrane transport); GO:0072659 (protein localization to plasma membrane); GO:0006457 (protein folding); GO:0002088 (lens development in camera-type eye) |
| Hypothesis only | GO:0030968 (endoplasmic reticulum unfolded protein response) |
| Molecular function | GO:0005308 (creatine transmembrane transporter activity) |
| Cell types | CL:0002224 (lens epithelial cell); CL:0011004 (lens fiber cell); CL:0002306 (epithelial cell of proximal tubule) |
| Chemicals | CHEBI:16919 (creatine); CHEBI:16344 (guanidinoacetic acid); CHEBI:16737 (creatinine); CHEBI:17634 (D-glucose) |

---

## 7. Anatomical structures affected

| Level | Structure | Basis |
|---|---|---|
| Organ, primary | UBERON:0000970 (eye) | Clinical |
| Tissue, primary | UBERON:0000965 (lens of camera-type eye); UBERON:0000964 (cornea) | Clinical |
| Lens sub-tissue | UBERON:0001803 (epithelium of lens) | MCT12 expression in rat |
| Organ, biochemical only | UBERON:0002113 (kidney); UBERON:0004134 (proximal tubule) | Guanidinoacetate handling; MCT12 localization |
| Expression without reported disease | UBERON:0000966 (retina) | High transcript level ([PMID 23578822](https://pubmed.ncbi.nlm.nih.gov/23578822/)) |
| Subcellular | GO:0005783 (endoplasmic reticulum), site of mutant retention; GO:0016323 (basolateral plasma membrane), normal site in proximal tubule | Cell and tissue studies |

**Laterality.** Microcornea was bilateral in all eight members examined. The abstract does not state cataract laterality.

---

## 8. Temporal development

- **Onset:** juvenile. The abstracts give no age range.
- **Course:** progressive ([PMID 17458810](https://pubmed.ncbi.nlm.nih.gov/17458810/)). No staging system or rate of progression has been published for this disease.
- **Remission:** none reported.
- **Critical period:** not studied for CTRCT47.

---

## 9. Inheritance and population

- **Prevalence and incidence:** no numerical estimate exists. Mondo describes it as an "extremely rare autosomal dominant association reported in a single Swiss family" ([OLS](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0012786)). For context, pooled congenital cataract prevalence is "4.24 per 10,000 people" ([PMID 27334676](https://pubmed.ncbi.nlm.nih.gov/27334676/)).
- **Inheritance:** autosomal dominant.
- **Penetrance:** PanelApp lists it as complete ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/SLC16A12/)). This is based on one family, so confidence is low.
- **Expressivity:** the eye findings were consistent in the members examined. The variable glucosuria reflects a second gene, not variable expressivity.
- **Geography:** Switzerland only. My searches found no second CTRCT47 family.
- **Anticipation, germline mosaicism, founder effect, consanguinity, sex ratio:** no data found.

---

## 10. Diagnostics

**Clinical evaluation**
- Slit-lamp examination, NCIT:C75583 (Slit-lamp Examination), for lens opacity.
- Corneal diameter measurement. Microcornea is typically defined as under 9 mm in newborns and under 10 mm in children older than 2 years **[excerpt]** ([PMC5845487](https://pmc.ncbi.nlm.nih.gov/articles/PMC5845487)). The CTRCT47 family study used 11.0 mm **[excerpt]**, so thresholds are not interchangeable.
- NCIT:C120543 (Tonometry), given the glaucoma risk discussed in section 11.

**Laboratory tests**
- No validated biomarker exists. Guanidinoacetate changes are a research finding.
- Glucosuria does not support the diagnosis. If present, consider MONDO:0009297 (familial renal glucosuria) and SLC5A2 testing.

**Genetic testing**, NCIT:C15709 (Genetic Testing)
- A cataract gene panel, exome or genome test is a reasonable first step, because many genes cause similar disease. Targeted testing suits relatives of a known carrier.
- Genomics England PanelApp gives SLC16A12 its confidence level 3 ("Expert Review Green") on the "Bilateral congenital or childhood onset cataracts" and "Corneal abnormalities" panels, both as monoallelic. "Structural eye disease" lists it at level 2 (amber) ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/SLC16A12/)).
- Yields for familial or inherited cataract vary:

| Study | Method | Yield |
|---|---|---|
| Spanish families, 2021 ([PMID 33923544](https://pubmed.ncbi.nlm.nih.gov/33923544/)) | 39-gene panel | 49% |
| Australian families, 2022 ([PMID 36161833](https://pubmed.ncbi.nlm.nih.gov/36161833/)) | Genome sequencing, 63 genes | 8 of 37 families |
| Dominant pedigrees, 2013 ([PMID 23508780](https://pubmed.ncbi.nlm.nih.gov/23508780/)) | Exome sequencing | 9 of 23 (39%) |

- New missense or truncating SLC16A12 variants need cautious interpretation because only one variant is established.
- No role was identified for karyotyping, mitochondrial DNA or repeat-expansion testing in typical cases.

**Differential diagnosis**
- MONDO:0015300 (cataract - microcornea syndrome) due to other genes. In nine Chinese families, variants were found in three: two in GJA8 and one in CRYAA ([PMID 21686328](https://pubmed.ncbi.nlm.nih.gov/21686328/)).
- MONDO:0011060 (early-onset non-syndromic cataract), which lacks microcornea.
- Clinical features alone cannot reliably separate these, so molecular testing is needed.

**Diagnostic criteria and screening.** No formal criteria or newborn genetic screening for CTRCT47 were found. Cascade testing and eye examination of first-degree relatives are reasonable for a dominant disorder (my recommendation).

---

## 11. Outcome and prognosis

- **Survival:** no data, and no life-limiting feature has been reported.
- **Visual outcome:** not published for CTRCT47.

**Indirect evidence from other pediatric cataract cohorts**
- *Microcornea and late glaucoma:* "Microcornea is a risk factor for delayed-onset glaucoma." The mean age of delayed onset was 12 years ([PMID 16768189](https://pubmed.ncbi.nlm.nih.gov/16768189/)).
- *Swiss surgical series:* glaucoma developed in 12 of 45 aphakic eyes, and 5 of those 12 had microcornea ([PMID 29682339](https://pubmed.ncbi.nlm.nih.gov/29682339/)).
- *259-eye cohort:* glaucoma-related events occurred in 8.1%. Smaller preoperative corneal diameter was a main risk factor (HR 3.922, 95% CI 1.558–9.804) ([PMID 35279111](https://pubmed.ncbi.nlm.nih.gov/35279111/)).
- *Infants with microcornea:* early surgery "can result in favourable outcomes" at about one year ([PMID 40994599](https://pubmed.ncbi.nlm.nih.gov/40994599/)).

These cohorts mainly involve infantile surgery. The risk may differ in juvenile-onset CTRCT47.

**Prognostic biomarkers.** None are known. Low SLC16A12 expression predicts worse outcome in clear cell renal carcinoma ([PMID 31348313](https://pubmed.ncbi.nlm.nih.gov/31348313/)). That is a somatic tumor finding and does not imply cancer risk in CTRCT47.

---

## 12. Treatment

No disease-specific treatment exists. The approach below is extrapolated from general pediatric cataract care.

| Treatment | NCIT term | Evidence in CTRCT47 |
|---|---|---|
| Cataract surgery when opacity limits vision | NCIT:C157809 (Cataract Surgery) | None published in the abstracts |
| Intraocular lens | NCIT:C49999 (Intraocular Lens Implant Device) | None; a small eye may complicate lens choice |
| Optical correction | NCIT:C87148 (Glasses); NCIT:C87188 (Corrective Lens) | None |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) | Standard for dominant disease |

**Surgical risks.** Glaucoma is covered in section 11. In the Swiss series, posterior capsule opacification occurred in 30.9% of eyes ([PMID 29682339](https://pubmed.ncbi.nlm.nih.gov/29682339/)).

**Experimental ideas (preclinical only)**
- *CD147 enhancement* partially rescued some age-related cataract variants in cells ([PMID 29088427](https://pubmed.ncbi.nlm.nih.gov/29088427/)). It may not help p.Q215X, which lacks about half the protein (my inference).
- *Creatine supplementation* is speculative. Carriers have normal creatine levels, which weakens the rationale.

**Trials.** ClinicalTrials.gov returned no studies for SLC16A12. It listed 12 recruiting studies for "congenital cataract", including NCT07070037 on five-year outcomes after surgery ([ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.cond=congenital+cataract&filter.overallStatus=RECRUITING&pageSize=10&countTotal=true)).

**Pharmacogenomics, gene therapy, cell therapy, RNA therapy, immunotherapy.** None found for this disease.

---

## 13. Prevention

- **Primary:** none is available for a carrier. Reproductive options can be discussed once the family variant is known.
- **Secondary:** targeted genetic testing and regular eye examinations for at-risk children.
- **Tertiary:** long-term pressure monitoring after surgery, supported indirectly by the delayed glaucoma data ([PMID 16768189](https://pubmed.ncbi.nlm.nih.gov/16768189/)).
- **Counseling:** each child of a heterozygous carrier has a 50% chance of inheriting the variant. Glucosuria should be counseled separately, because the SLC5A2 variant is on a different gene and explains that trait.
- **Immunization, behavioral and public health measures:** not applicable.

Apart from the cited glaucoma data, these points follow general genetic and ophthalmic practice, not CTRCT47-specific guidelines.

---

## 14. Other species and natural disease

- **Natural disease:** OMIA returned no records for SLC16A12 ([OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=SLC16A12)). No affected breed is known.
- **Zoonotic potential:** not applicable.

**Orthologs** ([Alliance of Genome Resources](https://www.alliancegenome.org/gene/HGNC:23094))

| Species | Gene | Identifier |
|---|---|---|
| Mouse | Slc16a12 | MGI:2147716; NCBI Gene 240638 |
| Rat, NCBITaxon:10116 (Rattus norvegicus) | Slc16a12 | RGD:1311468; NCBI Gene 309525 |
| Zebrafish | slc16a12b, slc16a12a | ZFIN:ZDB-GENE-050522-80, ZFIN:ZDB-GENE-080721-24 |
| *Xenopus tropicalis* | slc16a12 | XB-GENE-1012784 |
| *Drosophila* | Mct1 (moderate confidence) | FBgn0023549 |
| *C. elegans* | mct-5 | WBGene00020168 |

---

## 15. Model organisms

| Model | Findings | Matches the human disease? |
|---|---|---|
| **Slc16a12 transposon rat (TKO)** ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)) | "complete loss of MCT12 did not result in any detectable ocular phenotype"; followed to 4 months **[excerpt]** | No cataract or microcornea |
| **Slc16a12 knockout rat, kidney study** ([PMID 33459166](https://pubmed.ncbi.nlm.nih.gov/33459166/)) | Lower plasma creatine and guanidinoacetate, higher urinary excretion of both, normal GFR; heterozygotes resemble wild type | Partial: guanidinoacetate changes match carriers, creatine changes do not |
| **Knockout rat, earlier study** ([PMID 23578822](https://pubmed.ncbi.nlm.nih.gov/23578822/)) | "Slc16a12 knockout (KO) rats have elevated creatine levels in urine." | Biochemical only |
| **Knockout mouse (IMPC)** | Mice produced; no phenotyping data available ([IMPC](https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Slc16a12&wt=json)) | Unknown |
| **Cultured cells expressing MCT12:214Δ** ([PMID 21778275](https://pubmed.ncbi.nlm.nih.gov/21778275/)) | "the truncated protein was retained in the ER whereas full-length MCT12 was trafficked to the PM." | Models the trafficking defect only |
| ***Xenopus* oocytes and HEK293T cells** ([PMID 29088427](https://pubmed.ncbi.nlm.nih.gov/29088427/)) | Transport and CD147 rescue assays | Transport function only |

**Main limitation

I have substantial material. Let me get a few remaining specifics (OMIM clinical synopsis, onset ages, LOD score) before writing.

# Research Report: Cataract 47, Juvenile, With Microcornea (CTRCT47)

**MONDO:0012786 (juvenile cataract-microcornea-renal glucosuria syndrome) · OMIM:612018 · Causal gene: SLC16A12 (HGNC:23094)**

> **Interpretation note / scope statement.** This report covers the disorder defined by `MONDO:0012786` and `OMIM:612018` — the autosomal dominant syndrome originally described as **juvenile cataract with microcornea and renal glucosuria** in a single Swiss family, caused by a heterozygous nonsense variant in **SLC16A12**, which encodes the monocarboxylate transporter **MCT12** (also symbolized CRT2; protein UniProt Q6ZSM3). A critical, well-documented caveat runs through the whole report: **the "renal glucosuria" component of the original triad is now understood NOT to be caused by SLC16A12.** A 2016 re-study of the same family showed the glucosuria segregates with a separate *SLC5A2* (SGLT2) variant, and the authors concluded "glucosuria is not part of the MCT12 mutation syndrome" (Dhayat et al., PMID 26376857). The disease name and the MONDO/OMIM term labels retain "renal glucosuria" for historical reasons, but mechanistically the SLC16A12-attributable phenotype is **juvenile cataract with microcornea**. I flag this throughout.
>
> Note on nucleotide nomenclature: the pathogenic variant is reported in the literature with two different coordinate systems — **c.643C>T (p.Q215X)** in the original transcript numbering used by Castorino 2011 and most papers, and **c.643C>A** in Dhayat 2016 — and as **NM_213606.4:c.733C>T (p.Gln245Ter)** in current ClinVar/RefSeq numbering (ClinVar VCV000000784.2). These refer to the same nonsense change in the same family; the discrepancy is a transcript/annotation difference and should be verified by curators.
>
> **Evidence-availability caveat.** PubMed, PMC, OMIM, Orphanet and journal full-text pages blocked automated retrieval in this session. Primary-literature content below is drawn from **abstracts retrieved via the NCBI E-utilities API** (verbatim, with quotes capped at ~125 characters per the retrieval tool's rules), from structured database APIs (UniProt, HGNC, HGNC, ClinVar, Ensembl, PanelApp, Alliance of Genome Resources, OLS), and from web-search snippets. Where a specific datum (e.g., exact corneal diameters, LOD score, individual ages) sits only in full text I could not retrieve, I say so explicitly rather than fill it from memory.

---

## 1. Disease Information

**Overview.** CTRCT47 is an extremely rare autosomal dominant disorder originally defined by the combination of **progressive juvenile (childhood/adolescent-onset) cataract**, **bilateral microcornea** (small cornea without microphthalmos), and **renal glucosuria** (glucose in urine with normal blood glucose). It was first described clinically in a single large Swiss family (Vandekerckhove et al. 2007, PMID 17458810: "[Juvenile cataract associated with microcornea and glucosuria: a new syndrome]," *Klin Monbl Augenheilkd* 2007;224(4):344-6) and molecularly linked to *SLC16A12* a year later (Kloeckener-Gruissem et al. 2008, PMID 18304496, *Am J Hum Genet* 82(3):772-9). As detailed above, the glucosuria has since been reassigned to a co-inherited *SLC5A2* variant (Dhayat et al. 2016, PMID 26376857).

**Key identifiers.**
- **OMIM:** 612018 (phenotype, CATARACT 47; CTRCT47); 611910 (gene, SLC16A12). The HGNC record lists the gene's OMIM as 611910 (HGNC:23094).
- **MONDO:** `MONDO:0012786` (juvenile cataract-microcornea-renal glucosuria syndrome)
- **Orphanet:** 247794
- **MeSH:** C567434 (supplementary concept); the gene/protein concept also appears as MeSH C527548
- **Other cross-references** (from OLS/MONDO xrefs): DOID:0070353, GARD:0017196, MedGen C4302529/C934773, UMLS C4310806, SNOMED CT (SCTID) 722457005
- **ICD-10 / ICD-11:** No specific code for this syndrome was retrieved. It would fall under generic congenital cataract codes (ICD-10 Q12.0 congenital cataract; ICD-11 LD2C or 9B10-range for developmental lens anomalies) — **not retrieved/verified in this session; treat as not confirmed.**
- **HGNC:** HGNC:23094; **Ensembl:** ENSG00000152779; **NCBI Gene:** 387700; **UniProt:** Q6ZSM3 (MOT12_HUMAN)

**Synonyms / alternative names** (from MONDO/OLS, NORD, Wikipedia):
- Cataract 47, juvenile, with microcornea (CTRCT47)
- Cataract, juvenile, with microcornea and glucosuria
- Juvenile cataract-microcornea-renal glucosuria syndrome
- CJMG (abbreviation)
- Gene-level synonyms for the transporter: MCT12, CRT2 (creatine transporter 2)

**Source type.** Essentially all disease-level knowledge derives from **one extended pedigree** (the Swiss family), its molecular follow-up, and aggregated resources (OMIM, Orphanet, MONDO, ClinVar). This is **not** an EHR/population-aggregated disease entry; it is a single-family Mendelian description with supporting functional studies. Additional rare *SLC16A12* variants have been catalogued in ClinVar and in age-related/congenital cataract screening cohorts.

---

## 2. Etiology

**Primary cause — genetic.** The disease is caused by a **heterozygous germline nonsense variant in SLC16A12**: NM_213606.4:c.733C>T; p.(Gln245Ter), historically c.643C>T/c.643C>A; p.Q215X (ClinVar VCV000000784.2, classified **Pathogenic**, "no assertion criteria provided," evaluated 2011-08-29; rsID rs121909386; Ensembl VEP: stop_gained, HIGH impact, protein position 245, Q/*). The 2008 study localized the defect "within a 3 cM region on chromosome 10q23.13" by linkage mapping (PMID 18304496).

**Mechanism of causation (key nuance).** The disease is **not** a simple haploinsufficiency/loss-of-function. Functional work (Castorino et al. 2011, PMID 21778275) showed the truncated protein is retained in the endoplasmic reticulum, and complete loss of MCT12 in rat produced no cataract — "causes juvenile cataract by a defect in protein trafficking rather than by haploinsufficiency" (abstract). A later rat study framed the heterozygous human phenotype as consistent with a **dominant-negative mechanism** (Verouti et al. 2021, PMID 33459166). See §6.

**Genetic risk factors / susceptibility & modifiers.**
- **Causal variant:** p.Q215X (above).
- **Co-inherited digenic modifier of the original triad:** *SLC5A2* (SGLT2) c.265G>A; p.A89T (HGNC:11037), which "segregated with the renal glucosuria phenotype" and in HEK293 cells "did not efficiently translocate to the plasma membrane" (Dhayat 2016, PMID 26376857). This explains the glucosuria as a **separate, co-segregating trait**, i.e., a digenic syndrome in that one family — not a true modifier of the cataract.
- **CD147 / BSG (basigin; HGNC:1116):** obligate chaperone for MCT12 surface trafficking (see §6); plausibly a biological modifier of transporter function, and exogenous CD147 can partially rescue some mutant transporters (Stäubli 2017, PMID 29088427).
- **Allelic susceptibility to age-related cataract:** a common 5′UTR SNP **rs3740030 (c.-42T/G)** and a rare 5′UTR variant **c.-17A>G** modulate translational efficiency; the risk haplotype carried an **odds ratio ≈2.2 (CI 1.23–4.3)** for age-related cataract in a Swiss population (Zuercher et al. 2010, PMID 20181839). This links *SLC16A12* to common age-related cataract risk, distinct from the dominant juvenile syndrome.

**Environmental risk factors / protective factors / gene–environment interactions.** No environmental cause, protective factor, or gene–environment interaction has been established for this Mendelian disorder (**not available / not applicable**). One translational hypothesis — that **creatine supplementation** might have "potential preventive power" given MCT12's role as a creatine transporter (Abplanalp 2013, PMID 23578822) — is speculative and untested clinically (see §13).

---

## 3. Phenotypes

The SLC16A12-attributable phenotype is **ocular**; the renal feature is historical/digenic. Clinical descriptions come from the single Swiss family (Vandekerckhove 2007 PMID 17458810; Kloeckener-Gruissem 2008 PMID 18304496; Dhayat 2016 PMID 26376857).

| Phenotype | Type | Onset / severity / progression | Frequency in family | Suggested ontology term |
|---|---|---|---|---|
| **Juvenile/progressive cataract** | Clinical sign (lens opacity) | Juvenile onset; progressive ("Eleven family members had progressive juvenile cataract," PMID 17458810) | 11/17 assessed had progressive juvenile cataract | `HP:0001118` (Juvenile cataract); broader `HP:0000518` (Cataract); `HP:0000519` (Developmental cataract) |
| **Bilateral microcornea** | Physical manifestation (small cornea, no microphthalmos) | Congenital/developmental; bilateral | "Eight affected members available for clinical examination had bilateral microcornea, not associated with microphthalmos" (PMID 17458810) | `HP:0000482` (Microcornea) |
| **Reduced visual acuity** | Symptom/sign secondary to cataract | Progressive with lens opacity | Expected consequence; per-member acuity not retrieved | `HP:0007663` (Reduced visual acuity) |
| **Renal glucosuria (historical/digenic — NOT SLC16A12)** | Laboratory abnormality (glucose in urine, normal glycemia) | — | 6/8–9 in early reports; in later re-study 5/11 cataract carriers with available renal data had renal leak glucosuria | `HP:0003076` (Glycosuria); context `MONDO:0009297` (familial renal glucosuria) |

**Progression note.** Cataract is explicitly described as **progressive**; microcornea is a stable developmental trait.

**Severity / variability.** The microcornea assignment threshold used in the 2008 study was reported (via search snippet) as a horizontal corneal diameter **below 11.0 mm**, and glucosuria scored positive above **0.8 mmol/L** urinary glucose — these thresholds come from a secondary snippet of the primary paper and should be **verified against full text**. Exact corneal diameters, visual acuities, surgery ages, and cataract morphology were **not retrievable** from the blocked full texts.

**Quality-of-life impact.** No EQ-5D/SF-36/PROMIS data exist for this ultra-rare disorder (**not available**). Impact is that of bilateral progressive childhood cataract: visual impairment during the amblyogenic period, need for surgery, and lifelong refractive/aphakic management — with microcornea itself a recognized risk factor for poor surgical outcomes and glaucoma (see §10–11).

**Recommended HPO term set:** `HP:0001118`, `HP:0000482`, `HP:0000518`, `HP:0000519`, `HP:0007663`, `HP:0000006` (Autosomal dominant inheritance), and for the digenic/historical renal feature `HP:0003076`.

---

## 4. Genetic / Molecular Information

**Causal gene.** *SLC16A12* (HGNC:23094), 10q23.31, NCBI Gene 387700, Ensembl ENSG00000152779; encodes MCT12/CRT2 (UniProt Q6ZSM3), a 516-aa multipass membrane transporter of the SLC16/MCT (major facilitator superfamily, monocarboxylate porter) family.

**Pathogenic / reported variants.**
- **p.Q215X / p.Gln245Ter** — NM_213606.4:c.733C>T (historical c.643C>T; Dhayat uses c.643C>A). SNV, **nonsense**. GRCh38 chr10:89,438,899 (G>A on minus strand), rsID **rs121909386**. ClinVar **Pathogenic** (VCV000000784.2, single submission SCV000020970, "no assertion criteria provided"). TOPMed allele frequency **0.00001** (ultra-rare). UniProt annotates the consequence as **VAR_080957, deletion of residues 245–516** with **loss of plasma-membrane localization**. This is the only ClinVar single-gene variant classified Pathogenic for this condition.
- **p.G437S** (historical p.G407S) — UniProt **VAR_071890, G437S**, uncertain significance, found in an age-related cataract patient; dbSNP rs759863805; "leads to a significant reduction of creatine transport" (Abplanalp 2013, PMID 23578822).
- Other single-gene nonsense variants in ClinVar classified **VUS**: c.1498C>T (p.Gln500Ter) and c.620T>A (p.Leu207Ter).
- Age-related-cataract screening (Stäubli 2017, PMID 29088427) found "In 15 patients 13 very rare heterozygous nucleotide substitutions"; four — **p.Ser158Pro, p.Gly205Val, p.Pro395Gln, p.Ser453Arg** — "displayed severe reduction" of creatine transport; p.Gly205Val and p.Ser453Arg failed to reach the oocyte membrane.
- 5′UTR regulatory variants associated with age-related cataract: common **rs3740030 (c.-42T/G)** and rare **c.-17A>G** (Zuercher 2010, PMID 20181839).

**Variant classification summary.** Per the condition-level ClinVar view (ClinVar Miner snippet): 59 variants listed for the syndrome — **1 pathogenic, 57 VUS, 1 likely benign**. The single pathogenic variant is p.Q215X.

**Variant type/class.** The disease-defining change is a **nonsense (stop-gain)** variant producing a protein truncated at the midpoint (residues 245–516 lost), removing the C-terminal transmembrane region required for folding/trafficking. Other reported variants include missense (functional/trafficking effects) and regulatory 5′UTR substitutions.

**Allele frequency.** The pathogenic allele is essentially private to the index family (TOPMed ~0.00001; no gnomAD frequency returned — gnomAD gene page is JavaScript-rendered and yielded no data in this session).

**Somatic vs germline.** **Germline.** (Unrelated oncology note: somatic *down-regulation* of SLC16A12 associates with poor prognosis in clear cell renal cell carcinoma — Mei et al. 2019, PMID 31348313 — but this is not the Mendelian disease.)

**Functional consequence.** For p.Q215X: **ER retention and failure of plasma-membrane trafficking** of the truncated protein, acting via a **trafficking defect / dominant-negative** rather than haploinsufficiency (PMID 21778275; PMID 33459166). Loss of MCT12-mediated creatine/guanidinoacetate transport capacity is the biochemical consequence.

**Modifier genes.** *BSG* (CD147/basigin, HGNC:1116) — obligate trafficking chaperone; *SLC5A2* (SGLT2, HGNC:11037) — co-inherited gene responsible for the glucosuria in the index family.

**Epigenetic information / chromosomal abnormalities.** No disease-specific epigenetic mechanism is established (**not available**). Large 10q23 copy-number changes (deletions and duplications) that **encompass** SLC16A12 among many genes are catalogued as pathogenic multigene CNVs in ClinVar (e.g., contiguous 10q23 deletions/duplications, and a 7-gene deletion incl. SLC16A12: ClinVar 831108); these cause **contiguous-gene syndromes**, not the isolated CTRCT47 phenotype.

**Suggested terms:** Gene `HGNC:23094` (SLC16A12); modifiers `HGNC:11037` (SLC5A2), `HGNC:1116` (BSG).

---

## 5. Environmental Information

No environmental, lifestyle, occupational, or infectious factor is implicated in the Mendelian syndrome (**not applicable**). For the broader biology, the gene's link to **age-related cataract** (a multifactorial condition with UV, oxidative stress, diabetes, and aging as classic environmental/metabolic contributors) is proposed but, for *SLC16A12* specifically, operates through allele-specific expression rather than a defined environmental interaction (PMID 20181839). No infectious agents are relevant.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Germline heterozygous nonsense variant** SLC16A12 c.733C>T (p.Q215X/p.Gln245Ter) **results in** an mRNA encoding a protein truncated at residue 245, deleting residues 245–516 (the C-terminal transmembrane region) — *demonstrated* (ClinVar VCV784; UniProt VAR_080957).
2. The truncated MCT12 protein **fails to fold/mature and is retained in the endoplasmic reticulum** (`GO:0005783`), rather than reaching the plasma membrane — *demonstrated in cell models*: "the truncated protein was retained in the endoplasmic reticulum (ER)" (PMID 21778275).
3. Because trafficking of wild-type MCT12 requires the chaperone **CD147/basigin (BSG)**, and the mutant is ER-trapped, the lesion **impairs normal MCT12 surface delivery** (`GO:0072659`, protein localization to plasma membrane) — *demonstrated*: "MCT12... requires CD147 for trafficking to the cell surface" (PMID 21778275); exogenous CD147 partially rescues some mutants (PMID 29088427).
4. **Branch point — dominant mechanism:** In the heterozygous (patient-mimicking) co-expression, "the truncated protein was retained in the ER whereas full-length MCT12 was trafficked to the PM" (PMID 21778275). The complete-knockout rat has **no cataract**, so the human phenotype **cannot be pure haploinsufficiency**; later work frames it as a **dominant-negative** effect (PMID 33459166). → The dominant mechanism is *inferred* to involve the mutant interfering with lens homeostasis beyond simple loss of one allele (ER stress / dominant-negative sequestration are **plausible but not directly demonstrated** — no UPR data were retrievable).
5. **Loss of MCT12-mediated transport** of creatine (and guanidinoacetate) at the relevant membrane **leads to** altered creatine/guanidinoacetate homeostasis in lens and kidney (`GO:0015881` creatine transmembrane transport; `GO:0005308` creatine transmembrane transporter activity) — *demonstrated biochemically*: MCT12 is "a new creatine transporter" (PMID 23578822); Km for creatine ≈ **567.4 µM**, Vmax ≈ 838.8 pmol/h/oocyte in oocytes; it mediates facilitative, Na⁺/Cl⁻-independent, pH-sensitive transport (PMID 32249133; PMID 23578822).
6. In the **lens**, where MCT12 localizes to lens epithelium and secondary fiber cells (PMID 21778275), disrupted creatine/osmolyte homeostasis **is proposed to lead to** loss of lens transparency → **cataract**, and the associated developmental growth disturbance **contributes to microcornea** — *inferred/hypothesized* ("SLC16A12 is important for lens and kidney homeostasis," PMID 18304496). The precise step from transport defect to opacification is **not mechanistically resolved**.
7. In the **kidney proximal tubule**, MCT12 on the **basolateral membrane** (`GO:0016323`) normally provides a creatine/guanidinoacetate exit pathway; its loss **results in** reduced plasma and increased fractional urinary excretion of creatine and guanidinoacetate — *demonstrated in rat KO and in human carriers*: "functions as a basolateral exit pathway for creatine in the proximal tubule"; carriers "exhibited reduced plasma levels and increased fractional excretion of guanidinoacetate" (PMID 26376857; PMID 33459166). **This does NOT produce glucosuria** — the glucosuria in the family comes from the separate *SLC5A2* p.A89T variant (branch: independent SGLT2 trafficking/transport defect → renal glucose leak).

### Supporting molecular/cellular detail
- **Molecular pathway / transport:** solute carrier (SLC16/MCT family) facilitative transport of creatine and guanidinoacetate; Na⁺-, Cl⁻-, and membrane-potential-independent; pH-sensitive (PMID 23578822; PMID 32781157). MCT12 is a creatine *efflux*/facilitative transporter working alongside CRT1/SLC6A8 (PMID 32249133; PMID 34921896).
- **Protein dysfunction:** misfolding + ER retention + loss of surface transporter (loss-of-function with dominant-negative behavior).
- **Chaperone biology:** CD147/BSG required for maturation/trafficking; a candidate pharmacological lever (PMID 29088427).
- **Cell types involved (suggested CL terms):** `CL:0002224` (lens epithelial cell), `CL:0011004` (lens fiber cell), `CL:0002306` (epithelial cell of proximal tubule).
- **GO process/function/component suggestions:** `GO:0015881`, `GO:0005308`, `GO:0016323`, `GO:0005783`, `GO:0072659`, `GO:0006457` (protein folding), `GO:0002088` (lens development in camera-type eye), `GO:0030968` (ER unfolded protein response — *candidate, not demonstrated*).
- **Metabolomics:** elevated urinary creatine in Slc16a12-KO rats; reduced plasma creatine/guanidinoacetate/creatinine with normal GFR (PMID 23578822; PMID 33459166). CHEBI entities: `CHEBI:16919` (creatine), `CHEBI:16344` (guanidinoacetic acid), `CHEBI:16737` (creatinine), `CHEBI:17634` (D-glucose, for the SGLT2-related glucosuria).
- **Immune involvement / fibrosis / oxidative stress:** not implicated specifically (**not available**).
- **Omics (single-cell, spatial, proteomics, CRISPR screens):** No disease-specific single-cell/spatial/proteomic/functional-genomic screen data for this disorder were found (**not available**; searches for lens single-cell SLC16A12 returned nothing 2023–2025).

---

## 7. Anatomical Structures Affected

**Organ level.**
- **Primary:** eye — specifically the **lens** (`UBERON:0000965`, lens of camera-type eye) and **cornea** (`UBERON:0000964`); whole organ `UBERON:0000970` (eye). Microcornea occurs **without microphthalmos**.
- **Historically listed secondary organ (now reassigned):** **kidney** (`UBERON:0002113`) — renal glucosuria, attributable to SLC5A2, not SLC16A12. The kidney is nonetheless a major *physiological* site of MCT12 expression (highest expression tissue per UniProt).
- **Body systems:** visual/ophthalmic system (primary); renal/urinary system (historical/digenic).

**Tissue and cell level.**
- Lens: **lens epithelium** (`UBERON:0001803` epithelium of lens; or `UBERON:0005614` lens anterior epithelium) and **secondary (cortical) lens fiber cells**; lens cortex `UBERON:0000389`. "MCT12 protein was detected in the lens epithelium and secondary fiber cells at postnatal day 1" (PMID 21778275).
- Cell types: `CL:0002224` (lens epithelial cell), `CL:0011004` (lens fiber cell).
- Kidney: **proximal tubule** (`UBERON:0004134`) epithelial cells, **basolateral membrane** — `CL:0002306` (epithelial cell of proximal tubule).
- Also expressed in **retina** (`UBERON:0000966`) — second-highest expression tissue (UniProt tissue specificity: highest in kidney, then retina, lung, heart, testis; detected in lens; weak in brain/liver).

**Subcellular level.** Normal localization: **basolateral plasma membrane** (`GO:0016323`); pathological: **endoplasmic reticulum** (`GO:0005783`) retention of mutant protein.

**Localization / laterality.** Cataract and microcornea are **bilateral** ("bilateral microcornea"). The lens opacity is intralenticular; precise cataract morphology/zone was not retrievable.

---

## 8. Temporal Development

- **Onset.** Cataract is **juvenile/childhood-onset and progressive** (`HP:0001118` Juvenile cataract; `HP:0003621` Juvenile onset / `HP:0011463` Childhood onset). Microcornea is a **congenital/developmental** structural trait. Exact ages of first opacity and of surgery were **not retrievable** from full text.
- **Progression.** The cataract is explicitly **progressive** (`HP:0003676` Progressive); microcornea is stable. Progression rate per individual not quantified in retrievable sources.
- **Disease course.** Chronic/lifelong; visual morbidity depends on cataract progression and surgical timing.
- **Remission / critical periods.** No spontaneous remission; the clinically critical window is the **amblyogenic period of childhood**, during which timely cataract surgery is needed to preserve vision (general pediatric-cataract principle; see §10–11).

---

## 9. Inheritance and Population

- **Inheritance pattern.** **Autosomal dominant** (`HP:0000006`). "The mode of inheritance is autosomal-dominant" (PMID 17458810). PanelApp (Genomics England) curates SLC16A12 as **MONOALLELIC** (green, high evidence) on the "Bilateral congenital or childhood onset cataracts" panel. (Note: a Genomics England snippet elsewhere mentioned "biallelic," but the authoritative PanelApp record for panel 230 lists MONOALLELIC/autosomal — the monoallelic/dominant model is correct.)
- **Penetrance / expressivity.** Within the single family the cataract co-segregated with p.Q215X; precise penetrance figures were not retrievable. Dhayat 2016: the mutation "cosegregated with the eye phenotype" while glucosuria did not (PMID 26376857). Expressivity for the ocular phenotype appears largely consistent (progressive cataract + microcornea).
- **Anticipation / mosaicism / founder effect / consanguinity.** No genetic anticipation (not a repeat disorder). No germline mosaicism, founder effect, or consanguinity reported for this private variant (**not available / not applicable**).
- **Carrier frequency.** Not applicable (dominant); pathogenic allele is essentially private (TOPMed ≈ 1×10⁻⁵).
- **Epidemiology.** **No prevalence/incidence estimate exists** for this syndrome; NORD describes it as "extremely rare... reported in a single Swiss family." For context, **all-cause congenital cataract** has a pooled prevalence of **4.24 per 10,000** (Wu et al. 2016, PMID 27334676, *Sci Rep*). CTRCT47 is a vanishingly small subset.
- **Population demographics.** Reported only in one family of Swiss/European ancestry. No sex bias expected (autosomal dominant); sex ratio not formally reported. Geographic distribution: not established beyond the index family.

---

## 10. Diagnostics

**Clinical/ophthalmic examination.**
- **Slit-lamp biomicroscopy** (`NCIT:C75583` Slit-lamp Examination) — detects and characterizes lens opacity.
- **Corneal diameter measurement** — microcornea defined by reduced horizontal corneal diameter (commonly <10 mm in children >2 y, <9 mm in newborns per general literature; the 2008 study reportedly used an <11.0 mm threshold — verify). `HP:0000482`.
- **Visual acuity / refraction**; general **eye examination** (`NCIT:C38060`).
- **Tonometry** (`NCIT:C120543`) — important given microcornea's association with glaucoma (see §11).
- **Urinalysis for glucose** with normal blood glucose — detects the (historically associated, SLC5A2-driven) renal glucosuria.

**Biomarkers.** No validated diagnostic biomarker for the syndrome. Research-level biochemical signatures in carriers/KO models: **reduced plasma creatine and guanidinoacetate, increased fractional urinary excretion**, normal GFR (PMID 26376857; PMID 33459166) — not used clinically.

**Genetic testing (the definitive diagnostic).**
- **Single-gene / targeted testing** of *SLC16A12* confirms p.Q215X in the affected lineage.
- **Multi-gene congenital/juvenile cataract NGS panels** (SLC16A12 is included on Genomics England panels 230 "Bilateral congenital or childhood onset cataracts," 250 "Corneal abnormalities," and 509 "Structural eye disease").
- **Whole-exome/whole-genome sequencing** — appropriate given the broad genetic heterogeneity of congenital cataract and the need to resolve syndromic vs isolated forms; WGS/CMA also detect the 10q23 contiguous-gene CNVs that encompass SLC16A12.
- **Chromosomal microarray (CMA):** relevant only for large 10q23 deletions/duplications (contiguous-gene syndromes), not the point mutation.
- Karyotyping, FISH, mtDNA testing, repeat-expansion testing: **not applicable.**

**Omics-based diagnostics.** None established for this disorder (**not available**).

**Clinical criteria / differential diagnosis.** No formal diagnostic criteria. Diagnosis rests on the clinical triad (now dyad) plus SLC16A12 genotype. **Differential diagnosis** = other **cataract-microcornea syndromes** (`MONDO:0015300` cataract-microcornea syndrome) and autosomal dominant congenital cataract genes, notably **GJA8, GJA3, CRYAA, and other crystallins** (Sun 2011, PMID 21686328, screened CRYAA/CRYBB1/CRYBA4/CRYGC/CRYGD/GJA8 in cataract+microcornea families; GJA8 and CRYAA among the commonest). Genetic testing yield in familial pediatric cataract ranges widely (~22–>60%): e.g., 8/37 Australian families solved (PMID 36161833); 49% detection in Spanish families (PMID 33923544); 9/23 dominant pedigrees (PMID 23508780). The renal glucosuria differential includes isolated **familial renal glucosuria** (`MONDO:0009297`, SLC5A2).

**Screening.** No newborn/population screening exists for this ultra-rare disorder. Family-based **cascade genetic testing** is the appropriate approach once the variant is known.

---

## 11. Outcome / Prognosis

- **Survival / mortality.** The syndrome is **not life-limiting**; no excess mortality. The renal glucosuria (SLC5A2) is benign ("renal glucosuria without other renal tubular defects"; a non-pathological kidney condition).
- **Morbidity / function.** Morbidity is **ophthalmic**: progressive childhood visual impairment from cataract, risk of amblyopia (`HP:0000646`), and the surgical/visual-rehabilitation burden of bilateral pediatric cataract.
- **Microcornea worsens the surgical prognosis.** Microcornea is a recognized **risk factor for post-cataract-surgery (aphakic/delayed-onset) glaucoma**: "Microcornea is a risk factor for delayed-onset glaucoma" (Kang 2006, PMID 16768189); microcornea and anterior-segment anomalies associated with aphakic glaucoma (Ambroz 2018, PMID 29682339); smaller preoperative horizontal corneal diameter was a main risk factor (HR 3.922, 95% CI 1.558–9.804, P=0.004) for glaucoma after congenital cataract surgery (Zhang 2022, PMID 35279111). Relevant term `HP:0000501` (Glaucoma).
- **Visual outcomes are achievable with early surgery.** Early surgery in microcornea eyes "can result in favourable outcomes" with acceptable complication rates (Zhang 2025, PMID 40994599). Across pediatric cohorts, pseudophakic eyes generally outperform aphakic eyes.
- **Prognostic factors.** Preoperative corneal diameter (microcornea), anterior-segment anomalies, bilaterality, age/timing of surgery, and presence of amblyopia. No molecular prognostic biomarker for the syndrome.

---

## 12. Treatment

There is **no disease-specific or molecularly targeted therapy**. Management is standard **surgical cataract care** plus visual rehabilitation.

**Surgical / interventional (mainstay).**
- **Cataract/lens extraction** — e.g., lensectomy/phacoaspiration; **cataract surgery** `NCIT:C157809`. (Note: OLS did not return exact NCIT terms for "phacoemulsification" or generic "cataract extraction"; closest retrieved intervention term is `NCIT:C157809` Cataract Surgery.)
- **Intraocular lens implantation** where appropriate — `NCIT:C49999` (Intraocular Lens Implant Device); power calculation `NCIT:C190549`. IOL choice is complicated by small anterior-segment dimensions in microcornea.
- **Posterior capsulotomy** (e.g., YAG, `NCIT:C204076`) for secondary opacification.
- Timing is critical during the amblyogenic window; microcornea raises the glaucoma-surveillance burden.

**Supportive / rehabilitative.**
- **Aphakic/refractive correction**: `NCIT:C87188` (Corrective Lens); `NCIT:C87148` (Glasses/Eyeglasses); contact lenses for aphakia.
- **Amblyopia therapy** (occlusion).
- **Lifelong glaucoma monitoring** (tonometry, `NCIT:C120543`).

**Pharmacotherapy / advanced therapeutics.** No approved drug, gene, cell, or RNA therapy. **Pharmacogenomics:** not applicable. 

**Experimental / translational concepts (not clinical).**
- **Creatine supplementation** was raised as a hypothetical preventive given MCT12's creatine-transport role — "Our findings infer potential preventive power of creatine supplementation" (PMID 23578822) — **untested in patients.**
- **Exogenous CD147 (BSG)** partially rescued transport of some mutant transporters in vitro, suggesting a conceptual chaperone-based strategy (PMID 29088427) — **preclinical only.**

**Clinical trials.** A ClinicalTrials.gov query for "SLC16A12" returned **zero studies**; there are general congenital-cataract surgical/outcome trials (e.g., recruiting studies NCT07070037, NCT07778797) but none specific to this gene/disease.

**Treatment outcomes / adverse events.** Governed by pediatric cataract surgery literature: visual axis opacification, and **glaucoma** as the principal long-term adverse event, elevated in microcornea (see §11).

---

## 13. Prevention

- **Primary prevention.** None possible for a dominant monogenic disorder. No vaccine/behavioral intervention applies.
- **Genetic counseling (`NCIT:C15240`) and reproductive options.** Autosomal dominant → **50% transmission risk** to offspring of an affected carrier. Options include **prenatal diagnosis** and **preimplantation genetic testing** once the familial variant is known; **cascade testing** of relatives.
- **Secondary prevention / early detection.** Early ophthalmologic examination of at-risk children for timely cataract detection and surgery (preserving vision, preventing amblyopia); **glaucoma screening** given microcornea. Genetic testing (`NCIT:C15709`) for early identification of carriers.
- **Tertiary prevention.** Post-surgical surveillance for glaucoma and visual-axis opacification; amblyopia management.
- **Speculative chemoprevention.** Creatine supplementation as a hypothesized preventive for cataract via MCT12 biology (PMID 23578822) — **unproven; do not present as established.**
- **Immunization / public-health / environmental interventions.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs.** Human *SLC16A12* has clear orthologs across vertebrates and conserved relatives in invertebrates/yeast (Alliance of Genome Resources, 16 stringent orthologs): mouse **Slc16a12** (`MGI:2147716`, NCBI 240638), rat **Slc16a12** (`RGD:1311468`, NCBI 309525), *Xenopus tropicalis/laevis* slc16a12, zebrafish slc16a12a/slc16a12b, *Drosophila* Mct1, *C. elegans* mct-3/4/5/6, *S. cerevisiae* MCH2/MCH4/MCH5/ESBP6. Relevant taxa: `NCBITaxon:9606` (Homo sapiens), `NCBITaxon:10116` (Rattus norvegicus).
- **Natural disease in animals.** **OMIA returned no phene records for SLC16A12** — there is no documented naturally occurring companion-animal/wildlife disease linked to this gene. Veterinary relevance: none established.
- **Comparative biology.** Importantly, **loss of Slc16a12 in rat does not reproduce the human cataract** — "complete loss of MCT12 did not result in any detectable ocular phenotype" and "does not induce cataract formation... up to age 4 months" (PMID 21778275). This species difference underpins the trafficking/dominant-negative (rather than loss-of-function) model of the human disease. Conservation of the creatine/guanidinoacetate transport function is strong across mammals (rat and human MCT12 both transport these substrates; PMID 32781157).
- **Transmission / zoonosis.** Not applicable (genetic disease).

---

## 15. Model Organisms

- **Rat (primary model).** The **Slc16a12 knockout/hypomorphic rat** (generated by transposon insertional mutagenesis; "Slc16a12^TKO") is the key model.
  - **Phenotype recapitulation of cataract: NO.** "complete loss of MCT12 did not result in any detectable ocular phenotype"; H&E of equatorial lens showed no cataract up to 4 months (PMID 21778275). This is the model's defining **limitation** — it does **not** model the dominant human cataract, precisely because the human mechanism is a trafficking/dominant-negative effect, not simple loss of function.
  - **Renal/metabolic phenotype: YES.** KO rats show **elevated urinary creatine** (PMID 23578822) and "lower plasma levels and increased absolute and fractional urinary excretion of creatine" and guanidinoacetate, with **normal GFR**; heterozygous rats resemble wild-type, supporting a dominant-negative interpretation of the human heterozygous mutation (PMID 33459166). Resource IDs: `RGD:1311468`.
- **Mouse.** Ortholog `MGI:2147716`; IMPC lists the gene as "Selected for production / Mice Produced" but **no phenotyping data available** and **no significant phenotypes** returned (IMPC/Alliance). No mouse cataract model of this disorder reported.
- **In vitro / cellular models (mechanism).**
  - **Xenopus oocytes** and **HEK293/HEK293T cells** expressing wild-type vs mutant MCT12 — used to define creatine/guanidinoacetate transport kinetics, ER retention of truncated/mutant protein, CD147-dependent trafficking, and CD147 rescue (PMID 21778275; 23578822; 29088427; 32249133; 32781157).
  - A recent **P2A/AAA-repeat dual-expression system** enabled measurement of MCT12 substrate turnover and Kₘ when co-expressed with CRT1 at defined ratios (Boytsov et al. 2026, PMID 42866217).
  - Cultured lens/choroid-plexus and primary proximal-tubule cells used for localization/efflux studies (PMID 35658878; 32781157).
- **Applications.** These models established MCT12's substrate specificity (creatine/guanidinoacetate), its CD147 dependence, the ER-retention phenotype of the disease variant, and the renal handling role — but **a faithful dominant cataract model is still lacking**, which remains the principal gap for studying disease pathogenesis and testing therapies.
- **Resources.** RGD (`RGD:1311468`), MGI (`MGI:2147716`), IMPC, Alliance of Genome Resources, Cellosaurus (for HEK293 lines).

---

## Key References (retrieved this session, via NCBI E-utilities / database APIs)

- **PMID 17458810** — Vandekerckhove K, et al. [Juvenile cataract associated with microcornea and glucosuria: a new syndrome]. *Klin Monbl Augenheilkd.* 2007;224(4):344-6. doi:10.1055/s-2007-962943. *(Original clinical description, single Swiss family.)*
- **PMID 18304496** — Kloeckener-Gruissem B, et al. Mutation of solute carrier SLC16A12 associates with a syndrome combining juvenile cataract with microcornea and renal glucosuria. *Am J Hum Genet.* 2008;82(3):772-9. doi:10.1016/j.ajhg.2007.12.013. PMC2427214. *(Gene discovery; 3 cM linkage at 10q23.13.)*
- **PMID 20181839** — Zuercher J, et al. Alterations of the 5′untranslated region of SLC16A12 lead to age-related cataract. *Invest Ophthalmol Vis Sci.* 2010;51(7):3354-61. doi:10.1167/iovs.10-5193. *(rs3740030; OR≈2.2.)*
- **PMID 21778275** — Castorino JJ, et al. Juvenile cataract-associated mutation of solute carrier SLC16A12 impairs trafficking of the protein to the plasma membrane. *Invest Ophthalmol Vis Sci.* 2011;52(9):6774-84. doi:10.1167/iovs.10-6579. PMC3176021. *(ER retention; trafficking not haploinsufficiency; CD147; KO rat no cataract.)*
- **PMID 23578822** — Abplanalp J, et al. The cataract and glucosuria associated monocarboxylate transporter MCT12 is a new creatine transporter. *Hum Mol Genet.* 2013;22(16):3218-26. doi:10.1093/hmg/ddt175. *(Creatine transport; Km≈567µM; KO rat urinary creatine.)*
- **PMID 26376857** — Dhayat N, et al. Mutation in the Monocarboxylate Transporter 12 Gene Affects Guanidinoacetate Excretion but Does Not Cause Glucosuria. *J Am Soc Nephrol.* 2016;27(5):1426-36. doi:10.1681/ASN.2015040411. PMC4849831. *(Glucosuria reassigned to SLC5A2 p.A89T; digenic family.)*
- **PMID 29088427** — Stäubli A, et al. Abnormal creatine transport of MCT12 mutations in age-related cataract partially rescued by CD147. *Hum Mol Genet.* 2017;26(21):4203-14. doi:10.1093/hmg/ddx310.
- **PMID 32249133** — Takahashi M, et al. Functional characterization of MCT12 as a facilitative creatine transporter. *Drug Metab Pharmacokinet.* 2020;35(3):281-7.
- **PMID 32781157** — Jomura R, et al. MCT12 as a guanidinoacetate efflux transporter in renal proximal tubular epithelial cells. *Biochim Biophys Acta Biomembr.* 2020;1862(11):183434.
- **PMID 33459166** — Verouti SN, et al. Solute carrier SLC16A12 is critical for creatine and guanidinoacetate handling in the kidney. *Am J Physiol Renal Physiol.* 2021;320(3):F351-8. *(Dominant-negative interpretation; normal GFR.)*
- **PMID 42866217** — Boytsov D, et al. A method for expressing two proteins at a tunable ratio allows for studying the kinetics of creatine transport by MCT12. *iScience.* 2026;29(10):117719.
- Supporting cataract-surgery/epidemiology/differential-diagnosis: PMID 27334676 (prevalence 4.24/10,000), 16768189, 29682339, 35279111, 40994599, 21686328, 36161833, 33923544, 23508780.
- Databases: ClinVar VCV000000784.2; UniProt Q6ZSM3; HGNC:23094; Ensembl ENSG00000152779 / VEP; Genomics England PanelApp panels 230/250/509; Alliance of Genome Resources (orthologs); IMPC; OLS4 (ontology terms).

### Ontology term quick-reference (looked up this session)
- Disease: `MONDO:0012786`; DDx `MONDO:0015300`, `MONDO:0009297`, `MONDO:0005129`, `MONDO:0011060`
- Phenotypes (HP): `HP:0001118`, `HP:0000482`, `HP:0000518`, `HP:0000519`, `HP:0007663`, `HP:0003076`, `HP:0000006`, `HP:0000501`, `HP:0000646`, `HP:0003621`, `HP:0011463`, `HP:0003676`
- Genes (HGNC): `HGNC:23094` (SLC16A12), `HGNC:11037` (SLC5A2), `HGNC:1116` (BSG)
- GO: `GO:0015881`, `GO:0005308`, `GO:0016323`, `GO:0005783`, `GO:0072659`, `GO:0006457`, `GO:0002088`, `GO:0030968` (candidate)
- CL: `CL:0002224`, `CL:0011004`, `CL:0002306`
- UBERON: `UBERON:0000965`, `UBERON:0000964`, `UBERON:0002113`, `UBERON:0000966`, `UBERON:0004134`, `UBERON:0001803`/`UBERON:0005614`, `UBERON:0000389`, `UBERON:0000970`
- CHEBI: `CHEBI:16919`, `CHEBI:16344`, `CHEBI:16737`, `CHEBI:17634`
- NCIT: `NCIT:C157809`, `NCIT:C49999`, `NCIT:C190549`, `NCIT:C204076`, `NCIT:C87188`, `NCIT:C87148`, `NCIT:C75583`, `NCIT:C38060`, `NCIT:C120543`, `NCIT:C15240`, `NCIT:C15709`
- NCBITaxon: `NCBITaxon:9606`, `NCBITaxon:10116`

---

### Gaps / items not retrievable this session (not filled from memory)
- Exact corneal-diameter values, individual ages at cataract onset and surgery, cataract morphology, and the LOD score from the 2008 primary paper (full text blocked; microcornea <11.0 mm and glucosuria >0.8 mmol/L thresholds come from a secondary snippet and need verification).
- Quantitative penetrance figures; exact numeric plasma/urinary creatine and guanidinoacetate values in human carriers (Dhayat 2016 full text blocked).
- MCT12 transmembrane-domain count (SLC16/MFS family members are canonically 12-TM, but I could not confirm the specific annotated count for Q6ZSM3 from retrieved data; UniProt annotates "multi-pass membrane protein").
- Any ICD-10/ICD-11 mapping specific to this syndrome; any EQ-5D/SF-36 QoL data; any disease-specific epigenomic/proteomic/single-cell data (none found — likely do not exist).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 7 |
| Unverifiable | 0 |
| Quoted claims checked | 24 |
| Quoted claims found in source | 21 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 27 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1055/s-2007-962943` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2007.12.013` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1167/iovs.10-5193` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1167/iovs.10-6579` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/hmg/ddt175` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1681/ASN.2015040411` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/hmg/ddx310` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23578822` *(abstract only)*: "a new creatine transporter"
  - Text part not found as substring: 'a new creatine transporter' (note: only abstract available for PMID:23578822, full text may contain this excerpt)
- `PMID:33459166` *(abstract only)*: "exhibited reduced plasma levels and increased fractional excretion of guanidinoacetate"
  - closest text in source: "Slc16a12 KO rats had lower plasma levels and increased absolute and fractional urinary excretion of creatine and its precursor guanidinoacetate (GAA)"
- `PMID:21778275` *(abstract only)*: "does not induce cataract formation... up to age 4 months"
  - closest text in source: "In the present study, in vitro and in vivo experimental models were used to gain insight into how the SLC16A12 (c.643C>T) mutation leads to cataract formation"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 23 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:612018` (3 mentions)
- `DOID:0070353` (2 mentions), reported as "Disease Ontology"
- `MGI:2147716` (4 mentions)
- `RGD:1311468` (4 mentions)
- `GARD:0017196` (1 mention)

54 of 62 terms resolved to a current term; the rest could not be looked up either way.