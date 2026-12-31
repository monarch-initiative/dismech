---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T07:11:52.602303'
end_time: '2026-12-04T07:16:16.630614'
duration_seconds: 264.03
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Infantile Hypertrophic Pyloric Stenosis
  mondo_id: MONDO:0001560
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: IHPS; congenital Hypertrophy of the pylorus; congenital constriction of
    the pylorus; congenital hypertrophic pyloric stenosis; congenital pyloric stenosis;
    congenital stricture of the pylorus; infantile Hypertrophy of the pylorus; infantile
    constriction of the pylorus
provider_config:
  timeout: 5400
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
  web_search_requests: 26
  num_turns: 39
  total_cost_usd: 1.6656057599999996
  session_id: 2fb89eb6-0871-42bc-9173-032832f332f1
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 84
  retrieval_calls: 77
  assistant_text_blocks: 7
citation_count: 55
reference_validation:
  total_references: 80
  verified: 66
  not_found: 0
  unverifiable: 14
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 9
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:20551410
  quotes_not_checkable: 1
  relevance_assessed: 66
  on_topic: 37
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 19
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 3
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0001560
    reported_labels:
    - MONDO
    ontology_label: hypertrophic pyloric stenosis
  - term_id: HP:0001944
    reported_labels:
    - Sign
    ontology_label: Dehydration
  - term_id: HP:0001508
    reported_labels:
    - Sign
    ontology_label: Failure to thrive
  unresolvable_prefixes:
  - Orphanet
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Infantile Hypertrophic Pyloric Stenosis
- **MONDO ID:** MONDO:0001560 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** IHPS; congenital Hypertrophy of the pylorus; congenital constriction of the pylorus; congenital hypertrophic pyloric stenosis; congenital pyloric stenosis; congenital stricture of the pylorus; infantile Hypertrophy of the pylorus; infantile constriction of the pylorus
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Infantile Hypertrophic Pyloric Stenosis** covering all of the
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

Let me write into the working directory instead.

I've launched four background fetches covering genetics, clinical epidemiology, mechanisms and animal models, and disease identifiers. While they run, I'm searching for a few more topics.

I could not retrieve any of the four pages. Every WebFetch call failed with the same error, `proxy refused the connection`, and no page content came back.

| URL | Result |
|---|---|
| https://www.omim.org/entry/179010 | Failed: proxy refused the connection |
| https://www.orpha.net/en/disease/search?search=pyloric%20stenosis | Failed: proxy refused the connection |
| https://monarchinitiative.org/MONDO:0001560 | Failed: proxy refused the connection |
| https://meshb.nlm.nih.gov/record/ui?ui=D046248 | Failed: proxy refused the connection |

The refusal came from the fetch proxy, which is a permanent failure, so retrying these URLs would fail the same way. The four hosts are different, which suggests the proxy is refusing these domains generally rather than one site being down. I did not try the EBI OLS URL or any other variant, because the proxy rejection applies to the hosts themselves.

Nothing is verified, so I have no IDs, labels, synonyms, xrefs, prevalence, or OMIM quotes to report. I also did not fill any gaps from memory.

To get this data, the proxy would need to allow these hosts, or the lookup could be done another way, such as the OMIM, Orphanet, or MONDO downloads through a different tool.

I could not get any full abstracts. All nine abstract pages returned an HTTP 203 "Checking your browser... Enable cookies" interstitial (354 characters), not the article. That is a permanent failure from my side, so I did not retry or try variant URLs. The quotes below come from the search-result snippets, which are truncated abstract excerpts, so the numbers are partial.

**Search 1: genome-wide** (https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+genome-wide&sort=relevance, 7 results)
1. PMID 30281099, Fadista J, 2019, Hum Mol Genet: "Genome-wide meta-analysis identifies BARX1 and EML4-MTA3 as new loci associated with infantile hypertrophic pyloric stenosis."
2. PMID 18308288, Everett KV, 2008, Am J Hum Genet: "Genome-wide high-density SNP-based linkage analysis of infantile hypertrophic pyloric stenosis identifies loci on chromosomes 11q14-q22 and Xq23."
3. PMID 22158425, Svenningsson A, 2012, J Hum Genet: "Genome-wide linkage analysis in families with infantile hypertrophic pyloric stenosis indicates novel susceptibility loci."
4. PMID 23989729, Feenstra B, 2013, JAMA: "Plasma lipids, genetic variants near APOA1, and the risk of infantile hypertrophic pyloric stenosis."
5. PMID 22306654, Feenstra B, 2012, Nat Genet: "Common variants near MBNL1 and NKX2-5 are associated with infantile hypertrophic pyloric stenosis."
6. PMID 23426030, Everett KV, 2013, J Hum Genet: "Confirmation of two novel loci for infantile hypertrophic pyloric stenosis on chromosomes 3 and 5."
7. PMID 18478043, Everett KV, 2008, Eur J Hum Genet: "Linkage of monogenic infantile hypertrophic pyloric stenosis to chromosome 16q24."

**Search 2: heritability / familial aggregation** (https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28heritability+OR+familial+aggregation%29&sort=relevance, 9 results)
1. PMID 20551410, Krogh C, 2010, JAMA: "Familial aggregation and heritability of pyloric stenosis."
2. PMID 30567916, Galea R, 2018, Neonatal Netw: "Infantile Hypertrophic Pyloric Stenosis: An Epidemiological Review." (review)
3. PMID 30281099, Fadista J, 2019, Hum Mol Genet (see above)
4. PMID 8237916, Mitchell LE, 1993, Am J Dis Child: "The genetics of infantile hypertrophic pyloric stenosis. A reanalysis." (review)
5. PMID 22553083, Krogh C, 2012, Am J Epidemiol: "Pre- and perinatal risk factors for pyloric stenosis and their influence on the male predominance."
6. PMID 23989729, Feenstra B, 2013, JAMA (see above)
7. PMID 24345839, Modarressi T, 2014, J Pediatr Gastroenterol Nutr: "Question of an infectious etiology or contribution to the pathogenesis of infantile hypertrophic pyloric stenosis."
8. PMID 23426030, Everett KV, 2013, J Hum Genet (see above)
9. PMID 5440261, Frána L, 1970, Cesk Pediatr: "[Determination of heritability of congenital hypertrophic pyloric stenosis]." (Czech, no abstract)

**Search 3: exome / copy number / NOS1** (https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28exome+OR+%22copy+number%22+OR+NOS1%29&sort=relevance, 13 results; page 1 shows 10)
1. PMID 32298054, Ten Kate CA, 2020, Birth Defects Res: "Infantile hypertrophic pyloric stenosis in patients with esophageal atresia."
2. PMID 37525771, Ghazzawi RA, 2023, Cureus: "Epidermolysis Bullosa With Pyloric Stenosis: A Novel Lethal Variant."
3. PMID 19851341, Lagerstedt-Robinson K, 2009, J Hum Genet: "No association between a promoter NOS1 polymorphism (rs41279104) and Infantile Hypertrophic Pyloric Stenosis."
4. PMID 15361336, Labie D, 2004, Med Sci (Paris): "[Pyloric stenosis and neuronal nitric oxide synthase]." (French, no abstract)
5. PMID 22008325, Serra A, 2011, J Pediatr Surg: "Genomic variants in the coding region of neuronal nitric oxide synthase (NOS1) in infantile hypertrophic pyloric stenosis."
6. PMID 24345839, Modarressi T, 2014 (see above)
7. PMID 8571963, Chung E, 1996, Am J Hum Genet: "Genetic evidence for the neuronal nitric oxide synthase gene (NOS1) as a susceptibility locus for infantile pyloric stenosis."
8. PMID 31502381, Berkun L, 2019, Am J Med Genet A: "Homozygous variants in MAPRE2 and CDON in individual with skin folds, growth delay, retinal coloboma, and pyloric stenosis."
9. PMID 10234621, Cunningham S, 1999, J Inherit Metab Dis: "A case of Menkes syndrome with pyloric stenosis: an effect of copper deficiency on NOS1?" (no abstract)
10. PMID 22158425, Svenningsson A, 2012 (see above)

**Key sentences from the search-result snippets** (truncated, not full abstracts, so the numbers are partial)
- Fadista 2019 (30281099): "1395 surgery-confirmed cases and 4438 controls, with replication in a set of 2427 cases and 2524 controls." Also: "we estimated the IHPS SNP heritability to be 30%" and it reports support for a genetic correlation with lipid metabolism.
- Feenstra 2012 (22306654): "We conducted a genome-wide association study (GWAS) on 1,001 surgery-confirmed cases and 2,401 controls from Denmark." The snippet cuts off before the reported results.
- Feenstra 2013 (23989729): "1001 Danish surgery-confirmed samples (cases diagnosed 1987-2008) and 2371 disease-free controls." The snippet does not give the APOA1 effect size.
- Krogh 2010 (20551410): the snippet cuts off at "We found no difference in rate ratios f…", so no heritability figure is visible. It describes "familial aggregation of pyloric stenosis from monozygotic twins to fourth-generation relatives."
- Everett 2008 linkage (18308288): "A genome-wide SNP-based high-density linkage scan was carried out on 81 IHPS pedigrees." The loci and LOD scores are cut off.
- Everett 2008 chromosome 16q24 (18478043): "mapped the disease locus to chromosome 16q24 (LOD score=3.7)" in an extended family of eight affected individuals.
- Svenningsson 2012 (22158425): "we conducted a genome-wide linkage analysis in 37 Swedish families," with 31 additional British families analysed in regions of interest.
- Chung 1996 NOS1 (8571963): the two intragenic polymorphisms (NOS1a and NOS1b) were analysed "in 27 families." The result is cut off.
- Lagerstedt-Robinson 2009 (19851341): the NOS1 promoter SNP rs41279104 "has been associated with the disease in 16 patients" (background statement in the snippet).
- Ten Kate 2020 (32298054): "15 patients with both EA and IHPS with unaffected parents" underwent exome sequencing and SNP array genotyping. The findings are cut off.
- Everett 2013 (23426030) and Serra 2011 (22008325): the snippets give only background (for example, "affecting 1 to 5:1000 newborns"), not results.

**Pages read**
- https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+genome-wide&sort=relevance
- https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28heritability+OR+familial+aggregation%29&sort=relevance
- https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28exome+OR+%22copy+number%22+OR+NOS1%29&sort=relevance

**Abstract pages not read** (all returned the HTTP 203 browser-check interstitial): PMIDs 22306654, 23989729, 30281099, 18308288, 20551410, 32298054, 22008325, 8571963, 23426030. Requesting these again would likely fail the same way. Reading them would need an access route outside this fetch tool, or direct access to PubMed.

Four of the six search pages and neither PMID page could be read. Four returned a reCAPTCHA or "Checking your browser" challenge instead of results, so I did not retry them. Re-sending those URLs will likely hit the same challenge.

**Search 1 (nNOS), read at https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28nitric+oxide+synthase%29&sort=relevance**

- **PMID 1378938**: Vanderwinden JM, 1992, *N Engl J Med*. "Nitric oxide synthase activity in infantile hypertrophic pyloric stenosis." Snippet: "Since neuronal nitric oxide synthase and NADPH diaphorase are identical" (truncated by PubMed). This is the Vanderwinden 1992 NEJM paper you named.
- **PMID 8552447**: Voelker CA, 1995, *Pediatr Res*. "Perinatal nitric oxide synthase inhibition retards neonatal growth by inducing hypertrophic pyloric stenosis in rats." Snippet: "Administration of the nitric oxide synthase (NOS) inhibitor" (L-NAME given during pregnancy). This is a rat model.
- **PMID 14757827**: Saur D, 2004, *Proc Natl Acad Sci U S A*. "Single-nucleotide promoter polymorphism alters transcription of neuronal nitric oxide synthase exon 1c in infantile hypertrophic pyloric stenosis." Snippet: "characterized by enlarged pyloric musculature and gastric-outlet obstruction" (IHPS description).
- **PMID 14647863**: Barbosa IM, 2001, *J Pediatr (Rio J)*. "[Role of nitric oxide synthase in the etiopathogenesis of hypertrophic pyloric stenosis in infants]." Article is in Portuguese. Snippet: "To experimentally reproduce, in rats, the findings corresponding to the histopathology of infantile hypertrophic pyloric stenosis" (L-NAME rat model).

Huang 1993 (Cell, nNOS knockout mice) does not appear on this page. The search is restricted to title terms, so it would not match unless "pyloric stenosis" is in its title.

**Search 2 (ICC / c-kit), read at https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28interstitial+cells+of+Cajal+OR+c-kit%29&sort=relevance** (7 results)

- **PMID 8690192**: Vanderwinden JM, 1996, *Gastroenterology*. "Study of the interstitial cells of Cajal in infantile hypertrophic pyloric stenosis." Snippet: "Specimens from 27 infants with pyloric stenosis and 12 controls were processed for immunohistochemistry."
- **PMID 8632295**: Yamataka A, 1996, *J Pediatr Surg*. "Lack of intestinal pacemaker (C-KIT-positive) cells in infantile hypertrophic pyloric stenosis." Snippet: "This study examines cells in the pyloric muscles of 23 patients (16 with IHPS, 7 controls)."
- **PMID 8583319**: Langer JC, 1995, *J Pediatr Surg*. "Hypertrophic pyloric stenosis: ultrastructural abnormalities of enteric nerves and the interstitial cells of Cajal." Snippet: "The authors used electron microscopy to qualitatively assess these structures in infants with pyloric stenosis."
- **PMID 21452773**: Aslan M, 2011, *Bratisl Lek Listy*. "Spectral changes in electrical activity of pylorus due to L-NAME induced hypertrophic pyloric stenosis." Snippet: "In the pyloric segment, while the number of interstitial cells of Cajal (ICC) was lesser, the number of smooth muscle cells was higher." This is an L-NAME animal model with ICC findings.

**Search 3 (growth factor / smooth muscle / transcriptome / RNA-seq), read at https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28growth+factor+OR+smooth+muscle+OR+transcriptome+OR+RNA-seq%29&sort=relevance** (80 results, first page only)

- **PMID 9553181**: Ohshiro K, Puri P, 1998, *Pediatr Surg Int*, review. "Pathogenesis of infantile hypertrophic pyloric stenosis: recent progress." Snippet: "there is increasing evidence to suggest that smooth-muscle cells in IHPS are not properly innervated."
- **PMID 7039756**: Spicer RD, 1982, *Br J Surg*, review. "Infantile hypertrophic pyloric stenosis: a review." Snippet: "Gastric outlet obstruction is caused by hypertrophy of the pyloric smooth muscle."
- **PMID 19760199**: Panteli C, 2009, *Pediatr Surg Int*, review. "New insights into the pathogenesis of infantile pyloric stenosis." Snippet: "abnormalities of various components of the pyloric muscle such as smooth muscle cells, growth factors."
- **PMID 9880695**: Gentile C, 1998, *Pediatr Surg Int*. "A possible role of the plasmalemmal cytoskeleton, nitric oxide synthase, and innervation in infantile hypertrophic pyloric stenosis." Snippet: "Little attention has been given to the organization of the extracellular matrix (ECM)."

No transcriptome or RNA-seq paper appears on the first page of this search.

**Searches 4, 5 and 6 (mouse/model/rat; dog/canine/cat/feline; cholesterol/lipid):** not read. Each returned a reCAPTCHA challenge page (HTTP 200, 179 characters). Those URLs are:
- https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28mouse+OR+model+OR+rat%29&sort=relevance
- https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28dog+OR+canine+OR+cat+OR+feline%29&sort=relevance
- https://pubmed.ncbi.nlm.nih.gov/?term=pyloric+stenosis%5Bti%5D+AND+%28cholesterol+OR+lipid%29&sort=relevance

**PMIDs 8098399 and 7509082:** not read. Both returned a "Checking your browser" challenge (HTTP 203, 354 characters), so I cannot say whether either is Huang 1993 or what it is about. Both URLs are https://pubmed.ncbi.nlm.nih.gov/8098399/ and https://pubmed.ncbi.nlm.nih.gov/7509082/.

**Caveat:** the abstract text above is PubMed's truncated search-result snippets, not full abstracts. Quotes are kept under 125 characters because the source is not preapproved.

I could not get the abstracts. Every individual PMID page (16 of them) returned an HTTP 203 "Checking your browser" interstitial that requires cookies, so the page text was never reached. I did not retry, since that is a permanent block for these URLs. The results below come from the abstract snippets shown on the six search-results pages, which PubMed truncates, so the numbers are partial. Quotes are short fragments from those snippets.

**Search pages read:** all six URLs above returned HTTP 200. Hit counts: (1) 38, (2) 7, (3) 46, (4) 459, (5) 199, (6) 121.

**1. Epidemiology: incidence, decline, sex ratio**
- PMID 29884554. Rosenthal YS et al. 2019. J Pediatr Surg. "The incidence of infantile hypertrophic pyloric stenosis and its association with folic acid supplementation during pregnancy: A nested case-control study." Snippet: "IHPS incidence declined from 4.3 in 1999 to 2.1 per 1000 live bi[rths]" (truncated).
- PMID 33469698. Oetzmann von Sochaczewski C, Muensterer OJ. 2021. Pediatr Surg Int. "The incidence of infantile hypertrophic pyloric stenosis nearly halved from 2005 to 2017: analysis of German administrative data." Snippet: "hypertrophic pyloric stenosis has been particularly striking."
- PMID 31450263. Yau A et al. 2019. ANZ J Surg. "Declining incidence of pyloric stenosis in New Zealand." Snippet: "a worldwide decline in its incidence has been observed in recent decades."
- Also PMID 33171518. van den Bunder FAIM et al. 2021. Eur J Pediatr Surg. "The Dutch Incidence of Infantile Hypertrophic Pyloric Stenosis and the Influence of Seasons." Snippet: "The average IHPS incidence rate was 1.28 per 1,000 LB... We did not find a conclusive trend over time."
- Sex ratio does not appear in any snippet.

**2. Prone or sleeping position**
- PMID 22430445. de Laffolie J et al. 2012. Pediatrics. "Decline in infantile hypertrophic pyloric stenosis in Germany in 2000-2008." Snippet: "the IHPS decline seemed to be concurrent with a declining incidence in sudden infant death syndrome."
- PMID 18285388. Sommerfield T et al. 2008. Arch Dis Child. "The changing epidemiology of infantile hypertrophic pyloric stenosis in Scotland." Snippet: "a reduction in the number of infants sleeping in the prone position following the."
- PMID 16477261. MacMahon B. 2006. Epidemiology. "The continuing enigma of pyloric stenosis of infancy: a review." Snippet: "Sharp declines in the incidence of the disease in Denmark and Sweden during the 1990s."
- PMID 10913988. Nielsen JP et al. 2000. Dan Med Bull. "Infantile hypertrophic pyloric stenosis. Decreasing incidence." Snippet: "The decrease coincides with changing recommendations concerning the positioning of infants during sleep."

**3. Atropine**
- PMID 28701002. Lauriti G et al. 2018. Eur J Pediatr Surg. "Atropine Treatment for Hypertrophic Pyloric Stenosis: A Systematic Review and Meta-Analysis." Snippet: "to compare atropine therapy versus pyloromyotomy." No pooled numbers in the snippet.
- PMID 39071076. Lu C et al. 2024. Cureus. "Atropine as an Adjunct in the Management of Pediatric Patients With Hypertrophic Pyloric Stenosis." Snippet: "Five pediatric patients, with an average age of 2.1 months, received atropine treatment for IHPS." Also: "approximately four days" to full feeds.
- PMID 31520503. Ono S et al. 2019. Pediatr Int. "Risk factors for unsuccessful atropine therapy in hypertrophic pyloric stenosis." Snippet: "age at diagnosis < 30 days was the only significant risk factor for unsuccessful IA."
- Also PMID 8856585. Nagita A et al. 1996. J Pediatr Gastroenterol Nutr. Snippet: "it must be administered intravenously (i.v.)." Its clinical trial snippet references 21 infants (truncated).

**4. Ultrasound: diagnosis and muscle thickness**
- PMID 35978726. Piotto L et al. 2022. Australas J Ultrasound Med. "Ultrasound diagnosis of hypertrophic pyloric stenosis - Time to change the criteria." Snippet: "Ultrasound is the examination of choice for the diagnosis of hypertrophic pyloric stenosis (HPS)." The muscle-thickness cutoff in the snippet is garbled and not reliable.
- PMID 37722950. Hom J et al. 2023. J Emerg Med. "Vomiting, Pyloric Mass, and Point-of-Care Ultrasound: Diagnostic Test Accuracy for Hypertrophic Pyloric Stenosis-A Meta-Analysis." Snippet: "to quantify and compare the diagnostic test accuracy." No sensitivity or specificity in the snippet.
- PMID 30567916. Galea R, Said E. 2018. Neonatal Netw. "Infantile Hypertrophic Pyloric Stenosis: An Epidemiological Review." Snippet: "being reported less frequently because of earlier diagnosis by ultrasound."

**5. Hypochloremic alkalosis and electrolytes**
- PMID 34599053. Rich BS, Dolgin SE. 2021. Pediatr Rev. "Hypertrophic Pyloric Stenosis." Snippet: "may result in hypokalemic, hypochloremic metabolic alkalosis."
- PMID 12873916. Schwartz D et al. 2003. Anesth Analg. "Hyperkalemia and pyloric stenosis." Snippet: "have hypochloremic metabolic alkalosis and their serum potassium levels are thought to be low or normal."
- PMID 1934223. Bissonnette B, Sullivan PJ. 1991. Can J Anaesth. "Pyloric stenosis." Review. Snippet: "the necessity to recognize fluid and electrolyte imbalance is the key to successful anaesthetic management."

**6. Long-term outcome, neurodevelopment, mortality**
- PMID 35577606. Danielson J et al. 2022. J Pediatr Surg. "Controlled long term outcome of pyloromyotomy for pyloric stenosis: No long-term adverse effect." Snippet: "The long-term effects of the procedure are however unclear." Neurodevelopment is not mentioned in the snippet.
- PMID 39622132. van den Bunder FAIM et al. 2025. J Pediatr Surg. "Long-term Gastrointestinal Sequelae in Children who Underwent Pyloromyotomy for Infantile Hypertrophic Pyloric Stenosis." Snippet: "do not differ between children who underwent pyloromyotomy during infancy and healthy controls."
- PMID 1521347. Murtagh K et al. 1992. Dig Dis. "Infantile hypertrophic pyloric stenosis." Review. Snippet: "our mortality rate for this is 0.4%."
- PMID 13651960 is not in this set; for mortality context, PMID 12637675 (Hernanz-Schulman M, 2003, Radiology, review) has the snippet "reducing the mortality rate from over 50% to nearly 0%."

**Final URLs read:** the six search URLs above, plus the 16 PMID pages (https://pubmed.ncbi.nlm.nih.gov/<PMID>/ for 29884554, 33469698, 31450263, 22430445, 18285388, 10913988, 28701002, 39071076, 31520503, 35978726, 37722950, 12873916, 34599053, 35577606, 39622132, 1521347). The PMID pages gave no content. To get full abstracts, retrieve them through a PubMed E-utilities or Entrez client, or from a browser session that can pass the interstitial.

Searches and agent fetches are done (PubMed and OMIM pages blocked direct fetches, so I worked from search-indexed abstracts). Writing the report now.

# Infantile Hypertrophic Pyloric Stenosis (IHPS; MONDO:0001560): Disease Characteristics Report

**Scope and caveats.** This report covers infantile hypertrophic pyloric stenosis (IHPS) as a complex, multifactorial disease (MONDO:0001560). **The template records no causal gene, and none exists. IHPS is not a single-gene disorder.** Its genetic basis is polygenic:
- **Common susceptibility loci:** near *MBNL1*, *NKX2-5*/*BNIP1*, *APOA1* (11q23.3), *BARX1* and *EML4*–*MTA3*.
- **Linkage loci:** IHPS1–IHPS5 in OMIM.
- **One family-specific variant:** a likely pathogenic missense variant in *FOXF1* (R139Q) in one extended family linked to 16q24 (IHPS5).
- **A long-standing candidate gene:** *NOS1*, which encodes neuronal nitric oxide synthase.

**How sources were retrieved.** Direct fetches of PubMed abstract pages, OMIM, Orphanet, Monarch and MeSH were blocked during this run. Evidence therefore comes from:
- web search results that index PubMed, PMC, publisher and registry pages;
- PubMed search-result snippets.

Quotes are taken from those indexed abstract or snippet texts and may be truncated. **Ontology IDs marked "(suggested)" were not checked against the ontologies in this session.** They are curation suggestions to verify before use.

---

## 1. Disease Information

**Overview.** IHPS is acquired thickening (hypertrophy) of the circular smooth muscle of the pylorus in early infancy. It blocks the gastric outlet and causes non-bilious, often projectile, vomiting.
- Reviews describe it as the result of "hypertrophy of the pyloric smooth muscle" (Spicer 1982, PMID 7039756).
- Its etiology "remains incompletely understood" ([Pediatr Surg Int review](https://link.springer.com/content/pdf/10.1007/s00383-017-4196-y.pdf); PMID 29030700).
- Before surgery became standard it was often fatal. Ramstedt pyloromyotomy reduced mortality "from over 50% to nearly 0%" (Hernanz-Schulman 2003, *Radiology*, PMID 12637675).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0001560 | Given in the template |
| OMIM (susceptibility loci) | IHPS1 #179010 (12q, *NOS1* region); IHPS2 610260 (16p13-p12); IHPS3 612017 (11q14-q22); IHPS4 300711 (Xq23); IHPS5 612525 (16q24) | From a review that cites OMIM ([PMC2427303](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427303)); [OMIM mirror](https://https.ncbi.nlm.nih.gov/omim/179010) |
| MedGen | C2675862 (IHPS-related concept) | [MedGen](https://ncbi.nlm.nih.gov/medgen/C2675862) |
| ICD-10 | Q40.0, congenital hypertrophic pyloric stenosis | Suggested; not retrieved |
| MeSH | D046248, "Pyloric Stenosis, Hypertrophic" | Suggested; the MeSH page could not be fetched |
| Orphanet | Not found. A related symptom-level entry, Orphanet:26320 "Gastric/pyloric stenosis", appears in Phenodis | [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/symptom/show/1525) |

**Synonyms:** IHPS; congenital hypertrophic pyloric stenosis; congenital pyloric stenosis; infantile hypertrophy of the pylorus; congenital stricture or constriction of the pylorus. Phenodis also lists the synonym IHPS1 for OMIM 179010 ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/9514)).

**Source type.** The evidence here is aggregated disease-level data:
- national registries and cohorts (Danish Civil Registration System, Danish National Birth Cohort);
- genome-wide association study (GWAS) consortia;
- systematic reviews and case series.

No patient-level electronic health record (EHR) data were used.

---

## 2. Etiology

### Causal factors
IHPS is multifactorial. Inherited susceptibility, which is highly heritable and polygenic, interacts with postnatal exposures such as early macrolide antibiotics and bottle-feeding.
- **Heritability:** In a Danish cohort of 1,999,738 children (3,362 operated cases), "The heritability of pyloric stenosis was 87%". The authors read the familial aggregation as "primarily explained by shared genes that may affect responses to postnatal factors" (Krogh et al., *JAMA* 2010, PMID 20551410; [PubMed](https://pubmed.ncbi.nlm.nih.gov/20551410/)).
- **Leading mechanism (hypothesis):** deficient neuronal nitric oxide (NO) signalling in the pylorus. This causes failure of the muscle to relax (pylorospasm), followed by work hypertrophy (Vanderwinden 1992, PMID 1378938).

### Genetic risk factors

**Familial recurrence (Krogh 2010, PMID 20551410).** Rate ratios for relatives of a case were:
- monozygotic twins: 182
- dizygotic twins: 29.4
- full siblings: 18.5
- half-siblings: 4.99

There was "no difference in rate ratios for maternal and paternal relatives".

**GWAS loci**

| Study | Design | Key loci |
|---|---|---|
| Feenstra 2012, *Nat Genet*, PMID 22306654 ([PMC3693399](https://pmc.ncbi.nlm.nih.gov/articles/PMC3693399)) | "1,001 surgery-confirmed cases and 2,401 controls from Denmark", plus replication | SNP ~150 kb upstream of *MBNL1* (3q25); rs29784, ~64 kb downstream of *NKX2-5* in an LD block with *BNIP1* (5q35.2) |
| Feenstra 2013, *JAMA*, PMID 23989729 ([PMC4031654](https://pmc.ncbi.nlm.nih.gov/articles/PMC4031654)) | 1,001 cases / 2,371 controls plus 3 replication sets | 11q23.3: rs12721025, 301 bp downstream of *APOA1*. OR 1.59 (95% CI 1.38–1.83), P = 1.9×10⁻¹⁰. The cholesterol-lowering allele increases risk |
| Fadista 2019, *Hum Mol Genet*, PMID 30281099 ([PMC6322072](https://pmc.ncbi.nlm.nih.gov/articles/PMC6322072)) | "1395 surgery-confirmed cases and 4438 controls, with replication in … 2427 cases and 2524 controls" | Six independent genome-wide significant loci, including new *BARX1* and *EML4*–*MTA3* loci. "IHPS SNP heritability to be 30%". Genetic correlation with lipid metabolism |

**Linkage loci**
- Everett 2008, *Am J Hum Genet* (PMID 18308288): 11q14-q22 and Xq23 in 81 pedigrees.
- Everett 2008, *Eur J Hum Genet* (PMID 18478043): 16q24, LOD 3.7.
- Svenningsson 2012, *J Hum Genet* (PMID 22158425): 37 Swedish and 31 British families.
- Everett 2013, *J Hum Genet* (PMID 23426030): confirmed loci on chromosomes 3 and 5.

**Rare variant.** *FOXF1* c.416G>A (p.Arg139Gln) segregates with disease in the 16q24 family. It was absent from 560 control chromosomes and from ExAC and ESP, and it reduces transcriptional activity. ClinVar classifies it as likely pathogenic (1 submission) for IHPS5 (Everett et al., *Pediatr Res* 2017, [nature.com/articles/pr2016244](https://www.nature.com/articles/pr2016244); [ClinVar RCV000119307](https://ncbi.nlm.nih.gov/clinvar/RCV000119307)).

**NOS1 candidate gene: conflicting evidence**

| Study | Finding |
|---|---|
| Chung 1996, PMID 8571963 | Linkage/association in 27 families |
| Saur 2004, *PNAS*, PMID 14757827 | Promoter SNP alters transcription of exon 1c; total nNOS mRNA reduced; exon 1c down 88% ([PMC341814](https://pmc.ncbi.nlm.nih.gov/articles/PMC341814)) |
| Lagerstedt-Robinson 2009, PMID 19851341 | No association with promoter SNP rs41279104 |
| Serra 2011, PMID 22008325 | Coding variants in NOS1 studied |

**Syndromic associations**
- **Smith–Lemli–Opitz syndrome (*DHCR7*):** a review cites roughly 10–15% of cases, but GeneReviews calls pyloric stenosis "rare" ([GeneReviews NBK1143](https://www.ncbi.nlm.nih.gov/books/NBK1143/)).
- **Chromosomal disorders:** trisomy 18, trisomy 21 and Turner syndrome are described as well-documented associations in a textbook chapter ([Tam & Wong](https://www.taylorfrancis.com/chapters/edit/10.1201/b13507-29/infantile-hypertrophic-pyloric-stenosis-paul-kh-tam-kenneth-ky-wong)).
- **Other reports:** esophageal atresia (Ten Kate 2020, PMID 32298054); epidermolysis bullosa (PMID 37525771); *MAPRE2*/*CDON* (PMID 31502381); Menkes syndrome (PMID 10234621).

### Environmental and demographic risk factors

**Perinatal risk-factor meta-analysis** (J Pediatr Surg 2023;58:458–466; MEDLINE 36137827; 21 studies, 18.1 million participants): "Male sex, bottle feeding, maternal smoking and African ethnicity were significantly associated with the risk of IHPS" ([BVS record](https://pesquisa.bvsalud.org/portal/resource/en/mdl-36137827)). Pooled estimates reported in secondary summaries:

| Factor | Pooled estimate |
|---|---|
| Maternal smoking | RR 1.75 (1.54–2.00) |
| Bottle-feeding | RR 1.68 (1.42–1.98) |
| First-born | RR 1.23 (1.07–1.40) |

**Macrolide antibiotics**
- **Lund 2014, *BMJ*, PMID 24618148** (Danish cohort of about 1 million births, [PMC3949411](https://pmc.ncbi.nlm.nih.gov/articles/PMC3949411)). Rate ratios after infant macrolide exposure:
  - days 0–13: 29.8 (16.4–54.1)
  - days 14–120: 3.24 (1.20–8.74)
- **Eberly 2015, PMID 25687145:** both oral azithromycin and erythromycin increase risk. The effect is strongest in the first 2 weeks, weaker at 2–6 weeks, and absent at 43–90 days ([PubMed](https://pubmed.ncbi.nlm.nih.gov/25687145/)).
- **Meta-analyses:**
  - postnatal erythromycin: OR 2.45 (1.12–5.35) ([PMC5106491](https://pmc.ncbi.nlm.nih.gov/articles/PMC5106491/));
  - postnatal macrolides: RR 3.17 (2.38–4.23); prenatal exposure not significant ([PMC6360705](https://pmc.ncbi.nlm.nih.gov/articles/PMC6360705/)).
- **Regulator:** the UK MHRA cites "an overall 2–3-fold increase in risk" ([MHRA](https://www.gov.uk/drug-safety-update/erythromycin-update-on-known-risk-of-infantile-hypertrophic-pyloric-stenosis)).
- **Maternal postnatal macrolides:** associated in Sørensen 2003, PMID 12693559.

**Bottle-feeding.** Krogh 2012, *Pediatrics*, PMID 22945411 (Danish National Birth Cohort, n = 70,148): HR 4.62 (2.78–7.65). The increase persisted "even after 30 days since first exposure to bottle-feeding" ([PMC3457615](https://pmc.ncbi.nlm.nih.gov/articles/PMC3457615)).

**Maternal smoking.** Sørensen 2002, *BMJ*, PMID 12411361: adjusted OR 2.0 (1.3–3.1) ([PMC131019](https://pmc.ncbi.nlm.nih.gov/articles/PMC131019)).

**Prone sleeping (ecological evidence)**
- The decline in IHPS "coincides with changing recommendations concerning the positioning of infants during sleep" (Nielsen 2000, PMID 10913988).
- The Scottish decline was linked to fewer infants sleeping prone (Sommerfield 2008, PMID 18285388).
- The German decline paralleled the fall in sudden infant death syndrome (de Laffolie 2012, PMID 22430445).

**Other factors**
- **Male sex:** M:F ratio about 4–5:1 ([PMC3086916](https://pmc.ncbi.nlm.nih.gov/articles/PMC3086916)). Krogh 2012 (*Am J Epidemiol*, PMID 22553083) examined how pre- and perinatal factors relate to the male predominance.
- **Infectious etiology:** proposed but unproven (Modarressi 2014, PMID 24345839).

### Protective factors
- **Breastfeeding:** inferred from the inverse of the bottle-feeding risk (PMID 22945411).
- **Folic acid in pregnancy:** studied in Rosenthal 2019 (PMID 29884554). The direction of effect could not be verified from the snippet.
- **Supine sleeping:** may contribute to the decline in incidence (ecological evidence only).
- **Genetic protective alleles:** none established. By the inverse of the APOA1 finding, the cholesterol-raising allele at 11q23.3 would be relatively protective (inferred).

### Gene–environment interaction
Krogh 2010 explicitly proposes that heritable factors act by "affect[ing] responses to postnatal factors" (PMID 20551410). The *APOA1* locus and the genetic correlation with lipids suggest that neonatal cholesterol and lipid status is a modifiable pathway (PMIDs 23989729, 30281099). No formal GWAS × macrolide or GWAS × feeding interaction study was retrieved.

---

## 3. Phenotypes

| Phenotype | Type | HPO (suggested) | Onset | Frequency / notes |
|---|---|---|---|---|
| Hypertrophic pyloric stenosis | Clinical sign / imaging | HP:0002021 Pyloric stenosis | ~2–8 weeks | Defining (100%) |
| Non-bilious projectile vomiting | Symptom | HP:0002013 Vomiting (projectile) | 3–6 weeks typical | Near-universal; MSD Manual notes the infant is hungry and otherwise looks well ([MSD](https://msdmanuals.com/professional/pediatrics/gastrointestinal-disorders-in-neonates-and-infants/hypertrophic-pyloric-stenosis)) |
| Palpable pyloric "olive" mass | Sign | HP:0002021 related | — | Less often found now because ultrasound makes the diagnosis earlier (Galea 2018, PMID 30567916) |
| Visible gastric peristalsis | Sign | (no specific HPO; consider HP:0002577 Abnormality of the stomach) | — | Qualitative |
| Dehydration | Sign | HP:0001944 | Progressive if diagnosis is late | Variable |
| Hypochloremic, hypokalemic metabolic alkalosis | Lab | HP:0200114 Metabolic alkalosis; HP:0003113 Hypochloremia; HP:0002900 Hypokalemia | Develops with prolonged vomiting | "may result in hypokalemic, hypochloremic metabolic alkalosis" (Rich & Dolgin 2021, PMID 34599053); potassium may also be normal or high (Schwartz 2003, PMID 12873916) |
| Weight loss / failure to thrive | Sign | HP:0001508 | — | With late diagnosis |
| Indirect hyperbilirubinemia (jaundice) | Lab | HP:0000952 / HP:0008282 | — | Recognised association; frequency not retrieved |

**Course and quality of life.** Severity progresses over days to weeks if untreated. The condition is cured by pyloromyotomy, and long-term outcomes match controls (Section 11). No EQ-5D or PedsQL data specific to IHPS were retrieved.

---

## 4. Genetic / Molecular Information

**Causal genes.** None are Mendelian for typical IHPS.

**Susceptibility and candidate genes**
- *MBNL1* (HGNC:6923, suggested)
- *NKX2-5* (HGNC:2488, suggested)
- *BNIP1*
- *APOA1* (HGNC:600, suggested)
- *BARX1*
- *EML4*, *MTA3*
- *NOS1* (NCBI Gene 4842, suggested)
- *FOXF1*

**Pathogenic variants**
- The only ClinVar-listed variant found is *FOXF1* c.416G>A p.(Arg139Gln). It is a likely pathogenic (1 submission), germline, missense, loss-of-function variant affecting the forkhead DNA-binding domain, and is absent from ExAC and ESP ([pr2016244](https://www.nature.com/articles/pr2016244)).
- GWAS SNPs (rs29784, rs12721025 and others) are common non-coding variants with modest effects (OR ~1.3–1.6).

**Somatic vs germline.** All reported variation is germline. No somatic data were found.

**Modifier genes.** None established.

**Epigenetics.** The *NOS1* exon 1c promoter SNP alters transcription, a cis-regulatory effect (PMID 14757827). No methylation or histone studies were retrieved.

**Chromosomal abnormalities.** IHPS is associated with trisomy 18, trisomy 21 and Turner syndrome (textbook chapter cited above). In an exome and SNP-array study of 15 patients with both esophageal atresia and IHPS, the authors "did not identify putatively deleterious de novo mutations or recessive variants" (Ten Kate 2020, PMID 32298054; [Repub](https://repub.eur.nl/pub/126342/Repub_126342_O-A.pdf)).

---

## 5. Environmental Information

| Category | Factors | Evidence |
|---|---|---|
| Drugs | Erythromycin and azithromycin in infancy (strongest effect in days 0–13); possibly maternal macrolides while breastfeeding | Section 2 |
| Lifestyle | Maternal smoking in pregnancy; bottle-feeding / formula; prone sleeping (ecological) | Section 2 |
| Infectious agents | Hypothesised; no pathogen established (PMID 24345839) | — |

**Suggested CHEBI terms:** erythromycin, azithromycin, nicotine/tobacco smoke, nitric oxide (CHEBI:16480). Not verified.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Inherited polygenic susceptibility** (*MBNL1*, *NKX2-5*/*BNIP1*, *APOA1*, *BARX1*, *EML4*-*MTA3*, possibly *NOS1*; rarely *FOXF1* R139Q) **together with postnatal triggers** (macrolides, bottle-feeding, maternal smoking) **leads to** a pylorus predisposed to abnormal neuromuscular maturation in the first weeks of life. *How the loci feed into the later steps is mostly inferred.*
2. **Reduced neuronal NOS expression and activity** in the myenteric nerves of the pylorus.
   - Shown in human tissue: nerve fibres in hypertrophied muscle "did not contain diaphorase activity" (Vanderwinden 1992, PMID 1378938).
   - nNOS mRNA was reduced, with exon 1c down 88% (PMID 14757827).
   - This **results in** less NO-mediated inhibitory relaxation.
3. **Abnormal interstitial cells of Cajal and innervation** (branch running alongside step 2).
   - c-KIT+ pacemaker cells were reduced or absent (Vanderwinden 1996, PMID 8690192; Yamataka 1996, PMID 8632295).
   - Enteric nerves and ICC were ultrastructurally abnormal (Langer 1995, PMID 8583319).
   - Smooth muscle cells "are not properly innervated" (PMID 9553181).
   - This **leads to** impaired coordination of pyloric motility.
4. **Branch: macrolides (erythromycin)** act as motilin-receptor agonists and **cause** strong antral and pyloric contractions. *This mechanism is inferred from pharmacology and was not retrieved here.*
5. **Branch: lipid pathway.** Lower neonatal cholesterol, tagged by the cholesterol-lowering *APOA1*-region allele, is associated with higher risk (PMID 23989729). The mechanism is unknown; a membrane or smooth-muscle effect is speculative.
6. **Persistent pylorospasm and failure of relaxation** (inferred functional consequence) **leads to** work hypertrophy and hyperplasia of the circular smooth muscle, with extracellular-matrix and growth-factor changes (Panteli 2009, PMID 19760199; Gentile 1998, PMID 9880695).
7. **Thickened, elongated pyloric channel** **results in** gastric outlet obstruction.
8. **Obstruction** **leads to** non-bilious projectile vomiting.
9. **Loss of gastric HCl, K⁺ and fluid** **results in** hypochloremic, hypokalemic metabolic alkalosis and dehydration. Renal compensation (paradoxical aciduria) is a textbook mechanism, not retrieved here.
10. **Without surgery**, this **leads to** starvation, failure to thrive and potentially death. Historically mortality exceeded 50% (PMID 12637675).

### Supporting checklist
- **Pathways:**
  - NO–sGC–cGMP signalling (suggested GO:0006809 nitric oxide biosynthetic process);
  - neuromuscular process controlling gastrointestinal motility;
  - cholesterol and lipoprotein metabolism (*APOA1*);
  - mesenchymal and foregut developmental transcription factors (*NKX2-5*, *BARX1*, *FOXF1*);
  - RNA splicing regulation (*MBNL1*).
- **Animal-model support:**
  - nNOS-knockout mice develop "grossly enlarged stomachs" (Huang 1993, *Cell* 75:1273; PMID listed as 7505721 by QxMD, not verified; [DOI](https://dx.doi.org/10.1016/0092-8674(93)90615-W)).
  - L-NAME given in pregnancy induces pyloric stenosis in rats (Voelker 1995, PMID 8552447).
- **Cell types (CL, suggested):**
  - smooth muscle cell of the pylorus (CL:0000192 smooth muscle cell);
  - interstitial cell of Cajal (CL:0002088);
  - enteric neuron (CL:0007011), specifically nitrergic myenteric neurons.
- **Immune involvement:** not established.
- **Omics:** no transcriptomic, single-cell or proteomic datasets on IHPS pylorus were retrieved. A PubMed search for transcriptome/RNA-seq returned none on its first page.

---

## 7. Anatomical Structures Affected
- **Primary:**
  - pylorus (UBERON:0001166, suggested), specifically the circular muscle layer of the pyloric sphincter;
  - stomach (UBERON:0000945), which dilates proximal to the obstruction.
- **Secondary:** kidney (acid–base compensation); systemic fluid and electrolyte balance.
- **Body system:** digestive.
- **Tissue and cells:** muscularis externa smooth muscle; myenteric plexus; interstitial cells of Cajal.
- **Subcellular:**
  - plasma membrane and cytoskeleton of smooth muscle cells (PMID 9880695);
  - neuronal cytoplasm, where nNOS is located (suggested GO:0005829 cytosol).
- **Lateralization:** single midline structure (not applicable).

---

## 8. Temporal Development
- **Onset:** postnatal, not present at birth. Symptoms typically begin at about 2–8 weeks, most often at 3–6 weeks. Onset is subacute and progressive.
- **Critical window:** macrolide exposure is most dangerous in days 0–13 and still risky up to about 6 weeks, with no excess risk after 42 days (PMIDs 24618148, 25687145).
- **Course:** progressive obstruction until treated.
- **Spontaneous resolution:** not typical, though the success of conservative atropine treatment implies the hypertrophy can regress. After pyloromyotomy the muscle normalises and the condition is self-limited.
- **Recurrence:** "Incomplete pyloromyotomy" requiring re-operation occurs in about 0.3–1.2% of cases (see Section 12).

---

## 9. Inheritance and Population

**Incidence (no prevalence measure applies to an acute infant condition)**

| Population | Incidence | Source |
|---|---|---|
| General | About 1–5 per 1,000 live births | PMID 23426030 background |
| US | 2–4 per 1,000 | [eMedicine](https://www.emedicine.com/emerg/topic397.htm) |
| Israel | Fell from 4.3 (1999) to 2.1 per 1,000 | Rosenthal 2019, PMID 29884554 |
| Netherlands | 1.28 per 1,000; no conclusive trend | PMID 33171518 |
| Germany | "Nearly halved from 2005 to 2017" | PMID 33469698 |
| New Zealand | Declining | PMID 31450263 |
| Denmark, Sweden | Sharp declines in the 1990s | MacMahon 2006, PMID 16477261 |

**Inheritance:** multifactorial/polygenic. Recurrence among relatives is high (sibling RR 18.5), with no parent-of-origin difference (PMID 20551410). Rare pedigrees show apparent dominant segregation (IHPS2, IHPS5; *FOXF1*).
- Penetrance is incomplete.
- No anticipation, germline mosaicism, founder effects or consanguinity effects were reported.

**Sex ratio:** M:F about 4–5:1, and up to 7:1 in some series; Taiwanese national rate ratio 4.30 ([PMC3086916](https://pmc.ncbi.nlm.nih.gov/articles/PMC3086916)).

**Populations:** African ethnicity was associated with higher risk in the 2023 meta-analysis (36137827). Risk also rises with being first-born (RR 1.23).

---

## 10. Diagnostics

**Clinical diagnosis:** vomiting in a hungry, well-appearing young infant, with or without a palpable olive.

**Imaging: ultrasound is the test of choice** (Piotto 2022, PMID 35978726)
- **Muscle thickness ≥3 mm:** pooled sensitivity 97.6%, specificity 98.8% ([PMC9793478](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793478)).
- **Channel length ≥15 mm:** sensitivity 91.8%, specificity 98.8% (Rohrschneider 1998).
- **Diameter:** about 11 mm (Rohrschneider).
- **Lower thresholds for small infants:** Piotto 2022 reports muscle thickness "as low as 2.0 mm" in confirmed cases.
- **Point-of-care ultrasound:** accuracy meta-analysis in Hom 2023, PMID 37722950.
- **Upper GI contrast series:** used if ultrasound is equivocal; shows the "string" sign.

**Laboratory:** serum electrolytes (Cl⁻, K⁺, Na⁺), venous blood gas (HCO₃⁻, pH) and bilirubin. Correcting the alkalosis is key to safe anaesthesia (Bissonnette 1991, PMID 1934223).

**Genetic testing:** not clinically indicated for isolated IHPS. No diagnostic panels exist. Exome or chromosomal microarray (CMA) is reasonable only for syndromic presentations:
- Smith–Lemli–Opitz syndrome (*DHCR7*; sterol testing for 7-dehydrocholesterol);
- aneuploidies;
- esophageal atresia association.

**Differential diagnosis**

| Condition | Distinguishing feature |
|---|---|
| Gastroesophageal reflux | Effortless regurgitation |
| Overfeeding | — |
| Pylorospasm | Transient; muscle thickness below cut-off |
| Malrotation with volvulus | **Bilious** vomiting |
| Duodenal atresia / web | Earlier onset; double-bubble sign |
| Antral web | — |
| Congenital adrenal hyperplasia (salt-wasting) | Hyperkalemia, hyponatremia, acidosis |
| Inborn errors of metabolism | — |
| Infection / UTI | — |
| Increased intracranial pressure | — |

**Screening:** no newborn or carrier screening exists. Clinical vigilance is advised in neonates exposed to macrolides (MHRA).

---

## 11. Outcome / Prognosis
- **Mortality:**
  - near 0% with modern care, compared with more than 50% before surgery (PMID 12637675);
  - one older series reported 0.4% mortality (Murtagh 1992, PMID 1521347);
  - a large laparoscopic series reported no deaths ([Kelay & Hall 2017](https://eprints.soton.ac.uk/418045/));
  - life expectancy is normal after treatment.
- **Surgical complications (pooled 2,830 pyloromyotomies):**

| Complication | Open | Laparoscopic |
|---|---|---|
| Incomplete pyloromyotomy | 0.29% | 1.16% |
| Mucosal perforation | 0.29% | 0.83% |

  - Number needed to treat (laparoscopic) for one extra incomplete pyloromyotomy: about 115.
  - Risk rose 5.4-fold when general surgery residents rather than paediatric surgery residents operated ([Southampton eprints](https://eprints.soton.ac.uk/375548/)).
- **Long-term outcomes:**
  - "No long-term adverse effect" in controlled follow-up (Danielson 2022, PMID 35577606).
  - Gastrointestinal sequelae "do not differ between children who underwent pyloromyotomy during infancy and healthy controls" (van den Bunder 2025, PMID 39622132).
- **Prognostic factors:** severity of electrolyte derangement at presentation; prematurity or comorbidity; surgeon experience. For atropine treatment, age at diagnosis under 30 days predicts failure (Ono 2019, PMID 31520503). No prognostic biomarkers exist.
- **Quality-of-life instruments:** no IHPS-specific data retrieved.

---

## 12. Treatment

**Algorithm**
1. Diagnose with ultrasound.
2. Resuscitate: IV fluids with chloride and potassium; correct the alkalosis before anaesthesia.
3. Perform pyloromyotomy: "After adequate resuscitation, surgical pyloromyotomy is the standard of care" (reviews cited in Section 1).
4. Feed early after surgery.

**Surgery (suggested NCIT: Pyloromyotomy)**
- **Ramstedt pyloromyotomy:** open (right upper quadrant or umbilical incision) or laparoscopic.
- **Hall et al., *Lancet* 2009, PMID 19155060:** multicentre double-blind RCT, n = 180.
  - Time to full feeds: 18.5 h laparoscopic vs 23.9 h open (p = 0.002).
  - Length of stay: 33.6 h vs 43.8 h.
  - Conclusion: "both open and laparoscopic pyloromyotomy are safe", with laparoscopy recommended in experienced centres.
- **St Peter et al., *Ann Surg* 2006, PMID 16926562:** single-centre RCT (NCT00195949) found no difference in operating time or recovery.
- **Cochrane review:** CD012827 compares laparoscopic and open approaches.

**Pharmacotherapy: atropine** (antimuscarinic; IV then oral; suggested NCIT: Atropine)
- Systematic review of 12 studies: 79.1% resolution (402/508).
- Lauriti 2018 meta-analysis (PMID 28701002): success 80.8% for atropine vs 100% for pyloromyotomy (p < 0.01); side effects in 15.1%.
- Japanese national data: 73.4% success.
- Reserved for infants unfit for anaesthesia or surgery ([PMC11279068](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11279068/); Lu 2024, PMID 39071076).

**Endoscopic and experimental options**
- Gastric peroral endoscopic pyloromyotomy (G-POEM): NCT04148040 (Shanghai) ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04148040)).
- Other registered trials:
  - NCT00144924 (open vs laparoscopic; London);
  - NCT00195949 (open vs laparoscopic; Kansas City);
  - the POINTS trial on preoperative nasogastric tubes (Hamilton).

**Not applicable:** gene, cell, RNA, targeted and immunotherapies; pharmacogenomic guidance (none retrieved); rehabilitation (not needed).

---

## 13. Prevention
- **Primary prevention:**
  - avoid erythromycin and azithromycin in infants under 6 weeks where alternatives exist, and weigh risk against benefit (MHRA; PMID 24618148);
  - support breastfeeding (PMID 22945411);
  - encourage smoking cessation in pregnancy (PMID 12411361);
  - supine sleeping (Back-to-Sleep) may plausibly have contributed to the falling incidence (ecological evidence only).
- **Secondary prevention:** early ultrasound for vomiting infants, especially males, infants with an affected relative, or infants exposed to macrolides. Earlier diagnosis has reduced severe electrolyte derangement (Galea 2018, PMID 30567916).
- **Tertiary prevention:** correct electrolytes before surgery to prevent anaesthetic apnoea and complications; refer to experienced surgeons to reduce incomplete pyloromyotomy and perforation.
- **Counselling:** recurrence risk for siblings is about 18-fold the population rate, and about 180-fold for monozygotic co-twins (PMID 20551410). Families can be told symptoms to watch for.
- **Not applicable:** immunization, prophylaxis, prenatal or preimplantation testing.

---

## 14. Other Species / Natural Disease
- **Dogs** (*Canis lupus familiaris*, NCBI Taxon 9615, suggested):
  - **Breeds:** congenital pyloric stenosis is reported mainly in young male brachycephalic breeds, namely Boxer, Boston Terrier and English Bulldog.
  - **Signs:** delayed vomiting of partly digested food, poor weight gain, aspiration pneumonia.
  - **Diagnosis:** contrast radiography or endoscopy.
  - **Treatment and outcome:** surgery, with a good prognosis.
  - **Cause:** suspected heritable basis; the mode of inheritance is unknown ([MSD Vet Manual](https://www.msdvetmanual.com/digestive-system/congenital-and-inherited-anomalies-involving-the-digestive-system/congenital-and-inherited-anomalies-of-the-stomach-in-animals); [Cornell case](https://ecommons.cornell.edu/entities/publication/58b18ad3-67ab-4117-bce0-63549213464c); [WikiVet](https://en.wikivet.net/Congenital_Pyloric_Stenosis)).
- **Cats** (*Felis catus*, Taxon 9685, suggested): rare, almost exclusively young Siamese cats; treatment is difficult (MSD Vet Manual).
- **Not retrieved:** OMIA entries; Vertebrate Breed Ontology (VBO) IDs; orthologue gene IDs.
- **Comparative notes:** these animals show the same muscular-hypertrophy phenotype, but its genetic links to human loci are unstudied.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| *Nos1* knockout mouse (Huang 1993, *Cell* 75:1273) | Genetic knockout | nNOS and NADPH-diaphorase staining absent; "grossly enlarged stomachs"; delayed gastric emptying; resembles IHPS | [DOI](https://dx.doi.org/10.1016/0092-8674(93)90615-W); PNAS 2004 discussion ([PMC341814](https://pmc.ncbi.nlm.nih.gov/articles/PMC341814)) |
| Perinatal L-NAME rat | Drug-induced (NOS inhibition) | Pyloric stenosis with retarded neonatal growth | Voelker 1995, PMID 8552447; Barbosa 2001, PMID 14647863 |
| L-NAME model (ICC analysis) | Drug-induced | Fewer interstitial cells of Cajal (ICC), more smooth muscle cells, altered pyloric electrical activity | Aslan 2011, PMID 21452773 |

**Limitations**
- The knockout mice show gastric dilatation but no clear human-like male predominance or postnatal time window.
- The models do not reproduce the polygenic GWAS architecture (*MBNL1*, *NKX2-5*, *APOA1*, *BARX1*).
- No models were retrieved for the GWAS loci or *FOXF1* R139Q, and no organoid or iPSC models.

**Resources:** MGI (*Nos1* alleles), MMRRC/IMSR. Specific identifiers were not retrieved.

---

### Evidence gaps
- No OMIM, Orphanet or MeSH pages could be fetched directly, so their IDs should be verified.
- The PMID for Huang 1993 is unconfirmed.
- No transcriptomic or epigenomic datasets on IHPS pylorus were found.
- No IHPS-specific quality-of-life data were found.
- The direction of the folic-acid association (PMID 29884554) was not retrievable.

**Sources:**
- [Feenstra 2012, Nat Genet (PMC3693399)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3693399)
- [Feenstra 2013, JAMA (PMC4031654)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4031654)
- [Fadista 2019, Hum Mol Genet (PMC6322072)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6322072)
- [Krogh 2010, JAMA](https://pubmed.ncbi.nlm.nih.gov/20551410/)
- [Krogh 2012, Pediatrics (PMC3457615)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3457615)
- [Sørensen 2002, BMJ (PMC131019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC131019)
- [Lund 2014, BMJ (PMC3949411)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3949411)
- [Azithromycin in early infancy and pyloric stenosis](https://pubmed.ncbi.nlm.nih.gov/25687145/)
- [Postnatal erythromycin meta-analysis (PMC5106491)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5106491/)
- [Macrolide meta-analysis (PMC6360705)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6360705/)
- [MHRA erythromycin update](https://www.gov.uk/drug-safety-update/erythromycin-update-on-known-risk-of-infantile-hypertrophic-pyloric-stenosis)
- [Perinatal risk-factor meta-analysis (BVS record)](https://pesquisa.bvsalud.org/portal/resource/en/mdl-36137827)
- [Everett 2017, FOXF1, Pediatr Res](https://www.nature.com/articles/pr2016244)
- [ClinVar RCV000119307](https://ncbi.nlm.nih.gov/clinvar/RCV000119307)
- [IHPS loci review (PMC2427303)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427303)
- [OMIM 179010 mirror](https://https.ncbi.nlm.nih.gov/omim/179010)
- [MedGen C2675862](https://ncbi.nlm.nih.gov/medgen/C2675862)
- [Phenodis disease entry](https://iegext02.helmholtz-munich.de/phenodis/disease/show/9514)
- [Phenodis symptom entry](https://iegext02.helmholtz-munich.de/phenodis/symptom/show/1525)
- [Saur 2004, PNAS (PMC341814)](https://pmc.ncbi.nlm.nih.gov/articles/PMC341814)
- [Huang 1993, Cell (DOI)](https://dx.doi.org/10.1016/0092-8674(93)90615-W)
- [Hall 2009, Lancet](https://pubmed.ncbi.nlm.nih.gov/19155060/)
- [St Peter 2006, Ann Surg](https://pubmed.ncbi.nlm.nih.gov/16926562/)
- [NCT04148040](https://clinicaltrials.gov/study/NCT04148040)
- [NCT00144924](https://clinicaltrials.gov/study/NCT00144924)
- [Ultrasound criteria meta-analysis (PMC9793478)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793478)
- [Atropine adjunct series (PMC11279068)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11279068/)
- [Kelay & Hall 2017, complications](https://eprints.soton.ac.uk/418045/)
- [Incomplete pyloromyotomy and perforation, open vs laparoscopic](https://eprints.soton.ac.uk/375548/)
- [Sex ratio and epidemiology (PMC3086916)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3086916)
- [GeneReviews: Smith–Lemli–Opitz syndrome](https://www.ncbi.nlm.nih.gov/books/NBK1143/)
- [Tam & Wong, IHPS chapter](https://www.taylorfrancis.com/chapters/edit/10.1201/b13507-29/infantile-hypertrophic-pyloric-stenosis-paul-kh-tam-kenneth-ky-wong)
- [Ten Kate, esophageal atresia with IHPS (Repub)](https://repub.eur.nl/pub/126342/Repub_126342_O-A.pdf)
- [MSD Manual: hypertrophic pyloric stenosis](https://msdmanuals.com/professional/pediatrics/gastrointestinal-disorders-in-neonates-and-infants/hypertrophic-pyloric-stenosis)
- [Pediatr Surg Int review on etiology](https://link.springer.com/content/pdf/10.1007/s00383-017-4196-y.pdf)
- [eMedicine: pediatric pyloric stenosis](https://www.emedicine.com/emerg/topic397.htm)
- [MSD Vet Manual: congenital stomach anomalies](https://www.msdvetmanual.com/digestive-system/congenital-and-inherited-anomalies-involving-the-digestive-system/congenital-and-inherited-anomalies-of-the-stomach-in-animals)
- [Cornell boxer case report](https://ecommons.cornell.edu/entities/publication/58b18ad3-67ab-4117-bce0-63549213464c)
- [WikiVet: congenital pyloric stenosis](https://en.wikivet.net/Congenital_Pyloric_Stenosis)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 80 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 14 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 66 |
| On topic | 37 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20551410` *(abstract only)*: "primarily explained by shared genes that may affect responses to postnatal factors"
  - Text part not found as substring: 'primarily explained by shared genes that may affect responses to postnatal factors' (note: only abstract available for PMID:20551410, full text may contain this excerpt)
- `PMID:20551410` *(abstract only)*: "affect[ing] responses to postnatal factors"
  - Text part not found as substring: 'affect responses to postnatal factors' (note: only abstract available for PMID:20551410, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC3457615`: "even after 30 days since first exposure to bottle-feeding"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 6 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0001560` (5 mentions) - the report calls it "MONDO"; MONDO calls it **hypertrophic pyloric stenosis**
- `HP:0001944` (1 mention) - the report calls it "Sign"; HP calls it **Dehydration**
- `HP:0001508` (1 mention) - the report calls it "Sign"; HP calls it **Failure to thrive**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `Orphanet`.