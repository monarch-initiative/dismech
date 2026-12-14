---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-11-30T04:10:28.911621'
end_time: '2026-11-30T04:16:08.535672'
duration_seconds: 339.62
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Talaromycosis
  mondo_id: MONDO:0000304
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Penicillium marneffei infectious disease; Talaromyces marneffei disease
    or disorder; Talaromyces marneffei infectious disease; infection caused by Penicillium
    marneffei; infection caused by Talaromyces marneffei; infection due to Penicillium
    marneffei; Talaromyces marneffei caused disease or disorder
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
  web_search_requests: 16
  num_turns: 25
  total_cost_usd: 1.33043894
  session_id: 6a3b3ef9-c06c-48eb-bc8b-aeb940762be6
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 40
  retrieval_calls: 36
  assistant_text_blocks: 1
citation_count: 36
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 32
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0032257
    reported_labels:
    - fungemia
    ontology_label: Severe Histoplasma capsulatum infection
  - term_id: GO:0045335
    reported_labels:
    - Subcellular:** Yeast resides in macrophage **phagosome/phagolysosome
    ontology_label: phagocytic vesicle
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Talaromycosis
- **MONDO ID:** MONDO:0000304 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Penicillium marneffei infectious disease; Talaromyces marneffei disease or disorder; Talaromyces marneffei infectious disease; infection caused by Penicillium marneffei; infection caused by Talaromyces marneffei; infection due to Penicillium marneffei; Talaromyces marneffei caused disease or disorder
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Talaromycosis** covering all of the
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

I have gathered enough sourced material across epidemiology, etiology, immunology, diagnostics, treatment, and animal reservoirs. Here is the report.

---

# Disease Characteristics Report: Talaromycosis (MONDO:0000304)

**Interpretation note:** This report covers **talaromycosis** (formerly *penicilliosis marneffei*), the invasive mycosis caused by the thermally dimorphic fungus *Talaromyces marneffei* (formerly *Penicillium marneffei*), matching MONDO:0000304 and the synonym list provided. This is an **infectious disease, not a Mendelian disorder** — there is no human "causal gene." The template's genetic fields instead apply to **host susceptibility genes** (inborn errors of immunity) and to acquired immunodeficiency from **anti–interferon-γ (anti–IFN-γ) autoantibodies**, which I treat as the closest analogue to "causal/risk genes." Where a template field is irrelevant to an infection (e.g., inheritance pattern, penetrance, repeat-expansion testing), I say so explicitly rather than fill it.

---

## 1. Disease Information

Talaromycosis is a systemic, frequently disseminated opportunistic infection caused by *Talaromyces marneffei*, endemic to Southeast Asia, southern China, and northeastern India ([CDC Talaromycosis, 2024](https://www.cdc.gov/talaromycosis/about)). It is predominantly an AIDS-defining opportunistic infection but also occurs in HIV-negative hosts with other immune defects. Clinical features are nonspecific and overlap with tuberculosis, histoplasmosis, and cryptococcosis.

**Key identifiers:**
- **MONDO:** 0000304
- **ICD-10-CM:** B48.4 "Penicillosis" (talaromycosis is an inclusion term), in the Mycoses block B35–B49 ([ICD-10 B48.4](https://icdlist.com/icd-10/B484))
- **ICD-11:** 1F2K ([KEGG DISEASE H02393](https://www.kegg.jp/entry/H02393))
- **KEGG DISEASE:** H02393
- **OMIM:** Not applicable (infectious, not Mendelian)
- **MeSH:** Could not confirm a dedicated "talaromycosis" MeSH descriptor in this session; the organism is indexed under *Talaromyces*. Historically indexed under "Penicillium" / "mycoses." **(Not verified — flagged as unavailable.)**

**Naming:** The genus was reclassified from *Penicillium* to *Talaromyces* in 2011, and "penicilliosis" was renamed "talaromycosis" ([HIV.gov clinical resource](https://clinicalinfo.hiv.gov/node/9161)). Synonyms match the template list.

**Information source type:** Aggregated disease-level resources (clinical guidelines, registries, cohorts, randomized trials), supplemented by individual-patient case series. Not EHR-derived.

---

## 2. Etiology

**Causal factor (infectious):** The sole cause is infection by *Talaromyces marneffei* (NCBI Taxonomy: *Talaromyces marneffei*), a thermally dimorphic ascomycete — mycelial/mold form with conidia at 25°C (environment), yeast form at 37°C (host). Infection is thought to occur via **inhalation of conidia** from the environment, not person-to-person ([Chan et al., Emerg Microbes Infect 2016, PMID 26956447](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4820671/)).

**Risk factors — immunological (the dominant drivers):**
- **HIV/AIDS with advanced immunosuppression** — the classic risk group; disease typically occurs at low CD4 counts (the literature consistently places risk at CD4 <100 cells/µL; exact threshold not re-verified in this session).
- **Anti–IFN-γ autoantibodies** — the major cause in HIV-negative adults in endemic regions. Neutralizing anti–IFN-γ autoantibodies were present in **55/58 (94.8%)** of HIV-negative patients with severe *T. marneffei* infection ([Guo et al., J Exp Med 2020, PMID 32880631](https://pubmed.ncbi.nlm.nih.gov/32880631/)).
- **Inborn errors of immunity (IEI)**, mainly in children — see §4.
- **Iatrogenic immunosuppression:** organ/stem-cell transplantation (renal transplant most common), T-cell–depleting drugs, anti-CD20 antibodies, kinase inhibitors; autoimmune disease (SLE, Sjögren's) ([Chan et al. 2016, PMID 26956447](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4820671/)).

**Environmental/behavioral risk factors:**
- **Residence in or travel to endemic highlands**, especially Vietnam's Central Highlands ([Multicenter case–control study, Emerg Infect Dis 2025](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12205468/)).
- **Rainy/monsoon season and soil exposure.** A Ho Chi Minh City study of 795 patients found a **27% increase in incidence during rainy months** with highly significant seasonality ([Le et al., PLoS Negl Trop Dis 2011, PMID 21427403](https://pubmed.ncbi.nlm.nih.gov/21427403/)). The 2025 case–control study found "weather factors have a substantial effect on talaromycosis incidence, aside from soil exposure."

**Protective factors:** The principal preventable/modifiable protection is **immune reconstitution via ART** in HIV and **antifungal prophylaxis** (§13). No validated human genetic protective variant was retrieved. **HLA class II alleles HLA-DRB1\*16:02 and -DQB1\*05:02** are risk-associated (predisposing, not protective) for anti–IFN-γ autoantibody disease ([Guo et al. 2020, PMID 32880631](https://pubmed.ncbi.nlm.nih.gov/32880631/)).

**Gene–environment interaction:** Disease requires both the environmental pathogen exposure (endemic residence, soil/conidia) **and** a host immune defect (HIV, anti–IFN-γ autoantibodies, or IEI). The HLA-DRB1\*16:02/DQB1\*05:02 association illustrates a host-genetic × acquired-autoimmunity × pathogen-exposure interaction.

---

## 3. Phenotypes

From the non-HIV adult case series (n=119) and HIV cohorts ([Chan et al. 2016, PMID 26956447](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4820671/); [CDC 2024](https://www.cdc.gov/talaromycosis/about)). Frequencies below are from the non-HIV series unless noted.

| Phenotype | Type | Frequency (non-HIV series) | Suggested HPO |
|---|---|---|---|
| Fever | Symptom | 74.8% | HP:0001945 |
| Weight loss | Symptom | 28.6% | HP:0001824 |
| Malaise/fatigue | Symptom | 40.3% | HP:0025406/HP:0012378 |
| Cutaneous/subcutaneous lesions (umbilicated papules) | Clinical sign | 44.5% | HP:0200039 (papule); HP:0011354 |
| Cough | Symptom | 42.0% | HP:0012735 |
| Dyspnea | Symptom | 27.7% | HP:0002094 |
| Lymphadenopathy | Sign | 42.0% | HP:0002716 |
| Hepatomegaly | Sign | 19.3% | HP:0002240 |
| Splenomegaly | Sign | 16.0% | HP:0001744 |
| Anemia | Lab abnormality | 39.5% | HP:0001903 |
| Fungemia | Lab abnormality | 36.1% | HP:0032257 (fungemia) |
| Osteomyelitis/osteolytic lesions | Sign | 21.0% | HP:0002754 |
| Arthritis/arthralgia | Sign | 13.4% | HP:0001369 |
| Abdominal pain/diarrhea | Symptom | 12.6% | HP:0002014/HP:0002024 |
| Neurological involvement | Sign | 5.0% | HP:0000707 |

**Phenotype characteristics:**
- **Onset:** subacute to chronic in HIV-negative hosts; can be acute/fulminant in advanced AIDS.
- **Severity/progression:** untreated disseminated disease is progressive and fatal; higher anti–IFN-γ autoantibody titers correlate with more severe, complex, relapsing disease ([prospective cohort, BMC Infect Dis 2021, DOI 10.1186/s12879-021-06255-9](https://link.springer.com/article/10.1186/s12879-021-06255-9)).
- **HIV vs non-HIV distinction:** HIV patients more often have fever, splenomegaly, and **umbilicated (central-dented) skin lesions**; non-HIV patients have smooth non-umbilicated lesions and are more often misdiagnosed as TB (13.4%) ([Chan et al. 2016](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4820671/); [CDC 2024](https://www.cdc.gov/talaromycosis/about)).

**Quality-of-life impact:** Not available per-phenotype from retrieved sources; untreated disseminated disease causes major functional impairment and death.

---

## 4. Genetic/Molecular Information (Host Susceptibility)

There is no human disease-causal gene. The relevant molecular axis is the **IL-12/IFN-γ/STAT1 pathway** governing macrophage activation against intracellular fungi.

**Acquired molecular lesion (most common in HIV-negative adults):** Neutralizing **anti–IFN-γ autoantibodies** — an acquired, phenocopy of IFN-γ pathway deficiency. 94.8% prevalence in severe HIV-negative cases; HLA-DRB1\*16:02 / DQB1\*05:02 associated ([Guo et al. 2020, PMID 32880631](https://pubmed.ncbi.nlm.nih.gov/32880631/)).

**Germline susceptibility genes (inborn errors of immunity), mainly pediatric, HIV-negative:** Reported in cohorts/case series —
- **STAT1** (gain-of-function), **STAT3** (deficiency/AD-HIES), **CD40LG** (X-linked hyper-IgM), **IL2RG** (common γ-chain/SCID), **ADA** deficiency, **IL12RB1**, **IFNGR1**, **CARD9**, **RELB**, **NFKB2** ([Wang et al. 2022, DOI 10.1007/s11046-022-00659-0](https://link.springer.com/10.1007/s11046-022-00659-0); [Fan et al., Front Immunol 2025](https://www.frontiersin.org/articles/10.3389/fimmu.2025.1492000)).
- A case of **IFNGR1 mutation** with negative anti–IFN-γ autoantibodies has been reported ([PMID 37926601](https://pubmed.ncbi.nlm.nih.gov/37926601/)).

Suggested HGNC gene symbols: STAT1, STAT3, CD40LG, IL2RG, ADA, IL12RB1, IFNGR1, CARD9, RELB, NFKB2. These are susceptibility loci, not ACMG variant-classified disease genes for talaromycosis per se; variant pathogenicity classification pertains to the underlying IEI, not the infection.

**Variant type / origin / consequence:** Germline (IEI) vs acquired autoantibody (not genetic). STAT1 GOF = gain-of-function; STAT3/CD40LG/IL12RB1/IFNGR1 defects = loss-of-function impairing IFN-γ production or response. Allele frequencies and somatic/COSMIC data: not applicable.

**Epigenetic / chromosomal abnormalities:** No disease-specific human data retrieved; not applicable to the infection itself.

---

## 5. Environmental Information

- **Infectious agent:** *Talaromyces marneffei* (NCBI Taxonomy — ascomycete fungus; synonym *Penicillium marneffei*). Facultative intracellular, thermally dimorphic.
- **Environmental reservoir:** Soil and **bamboo rats** (genera *Rhizomys* and *Cannomys*). Infection prevalence in trapped bamboo rats approaches 100%; a Guangxi survey reported 100% prevalence and a 1989 study reported 93.1% carriage ([Common Reservoirs, Emerg Infect Dis 2011, CDC](https://wwwnc.cdc.gov/eid/article/17/2/10-0718_article); [PMID 2512073](https://pubmed.ncbi.nlm.nih.gov/2512073/)). *Cannomys badius* is a natural host in India ([PMC525236](https://pmc.ncbi.nlm.nih.gov/articles/PMC525236/)). Soil near rat burrows yields the fungus more often (8.2%) than non-burrow sites (2%) ([PMID 25824250](https://pubmed.ncbi.nlm.nih.gov/25824250/)). Human and rat isolates are sometimes genotypically identical, implying a shared environmental source ([PMC3204759](https://pmc.ncbi.nlm.nih.gov/articles/PMC3204759/)).
- **Lifestyle/occupational:** Agricultural soil disturbance and monsoon wind/rain are believed to aerosolize conidia ([Emerg Infect Dis 2025 case–control](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12205468/)).

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating exposure → clinical disease):**

1. **Inhalation of conidia** from environmental reservoir (soil/bamboo-rat habitat) → deposition in lung. *(Inferred route; direct human exposure event rarely documented.)*
2. Conidia are **phagocytosed by alveolar macrophages** → **leads to** intracellular thermal dimorphic switch to the **yeast (fission) form at 37°C within phagosomes** (12–24 h in THP-1 macrophages) ([Adaptation to macrophage killing, PMC5583664](https://pmc.ncbi.nlm.nih.gov/articles/PMC5583664/)).
3. Yeast-phase conversion + virulence factors → **enables intracellular survival and replication**. **Mp1p** (a cell-wall mannoprotein) is a validated virulence factor that improves survival in macrophages and **binds/sequesters arachidonic acid**, dampening innate pro-inflammatory signaling ([Mp1p is a virulence factor, PMID 27560160](https://pubmed.ncbi.nlm.nih.gov/27560160/)). Melanin, HSPs, ROS-detoxifying enzymes, and tandem-repeat protein polymorphism contribute to immune evasion.
4. In a **competent host**, dendritic cell/macrophage IL-12 → T-cell/NK **IFN-γ** → **STAT1 signaling → classical (M1) macrophage activation**, iNOS/**nitric oxide** and ROS production → **results in fungal killing and containment** ([Interplay of IFN-γ and macrophage polarization, PMID 31199985](https://pubmed.ncbi.nlm.nih.gov/31199985/); CD11b required for recognition, [PMC7108879](https://pmc.ncbi.nlm.nih.gov/articles/PMC7108879)).
5. **Branch — immune defect** (low CD4 HIV; anti–IFN-γ autoantibodies; IEI in IL-12/IFN-γ/STAT axis) → **IFN-γ signaling fails** → macrophages shift toward **M2/arginase-dominant, low-NO state** → **results in** uncontrolled intracellular replication ([arginine metabolism/M2 polarization, PMC9490654](https://pmc.ncbi.nlm.nih.gov/articles/PMC9490654/); [SOCS3/TLR9 M2 polarization, PMC8331029](https://pmc.ncbi.nlm.nih.gov/articles/PMC8331029/)).
6. Intracellular replication → **hematogenous dissemination** via infected mononuclear phagocytes → **leads to** multi-organ seeding of the reticuloendothelial system (bone marrow, liver, spleen, lymph nodes, skin, lung).
7. Organ infiltration + granulomatous/suppurative or necrotizing inflammation (depending on immune status) → **results in** the clinical phenotype: fever, cytopenias/anemia, hepatosplenomegaly, lymphadenopathy, umbilicated skin lesions, and, untreated, **progressive sepsis and death**.

**Pathways/processes:** IL-12→IFN-γ→JAK/STAT1 axis; macrophage polarization (GO:0030509-type signaling not applicable; relevant GO: **GO:0042116 macrophage activation**, **GO:0032496 response to lipopolysaccharide**/innate response, **GO:0006909 phagocytosis**, **GO:0071346 cellular response to interferon-gamma**, **GO:0045087 innate immune response**). Cell types (CL): **macrophage CL:0000235**, **monocyte CL:0000576**, **CD4+ T cell CL:0000624**, **dendritic cell CL:0000451**, **neutrophil CL:0000775**. Subcellular: **phagosome (GO:0045335)**, **phagolysosome**.

**Molecular profiling:** Multi-omics (genomic/transcriptomic/proteomic/metabolomic) studies of *T. marneffei* reveal environmental-adaptation and virulence mechanisms ([PMC5488042](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5488042/)); extracellular vesicles carry melanin and mannoproteins that drive M1 polarization and cytokine release ([PMC10339390](https://pmc.ncbi.nlm.nih.gov/articles/PMC10339390/)). Host single-cell/spatial data: not retrieved.

---

## 7. Anatomical Structures Affected

- **Primary:** Lung (portal of entry) — **UBERON:0002048**; reticuloendothelial system.
- **Disseminated organs:** Skin (**UBERON:0002097**), bone marrow (**UBERON:0002371**), liver (**UBERON:0002107**), spleen (**UBERON:0002106**), lymph nodes (**UBERON:0000029**), bone (osteomyelitis — **UBERON:0001474**), intestine (**UBERON:0000160**), occasionally CNS (**UBERON:0000955**).
- **Body systems:** Respiratory, mononuclear phagocyte/immune, hematopoietic, hepatobiliary, integumentary, skeletal, GI.
- **Tissue/cell level:** Macrophages/histiocytes laden with intracellular yeast; reticuloendothelial infiltration. Target cells: **macrophage (CL:0000235)**, **monocyte (CL:0000576)**.
- **Subcellular:** Yeast resides in macrophage **phagosome/phagolysosome (GO:0045335)**.
- **Lateralization:** Systemic/bilateral; skin lesions typically on face, neck, upper trunk.

---

## 8. Temporal Development

- **Onset:** Any age; pediatric cases cluster in IEI; adult cases in HIV and anti–IFN-γ autoantibody groups (median ~43 years in non-HIV series). Pattern: subacute–chronic (non-HIV) to acute (advanced AIDS).
- **Progression/course:** Progressive and fatal if untreated; relapsing in patients with persistent immunodeficiency (notably high anti–IFN-γ autoantibody titers). Relapse after primary treatment without secondary prophylaxis was ~50% in AIDS ([Supparatpinyo et al., NEJM 1998, PMID 9845708](https://pubmed.ncbi.nlm.nih.gov/9845708/)).
- **Seasonality:** 27% rise in rainy season ([PMID 21427403](https://pubmed.ncbi.nlm.nih.gov/21427403/)).
- **Critical window:** Early antifungal initiation is prognostically critical; delayed diagnosis (often as TB) worsens outcome.

---

## 9. Inheritance and Population

- **Inheritance:** Not applicable (infectious). Host IEI susceptibilities follow their own patterns (e.g., CD40LG/IL2RG X-linked, STAT1 GOF autosomal dominant). Anti–IFN-γ autoantibody disease is acquired, not inherited, though HLA-linked.
- **Epidemiology:** Global estimate **~17,300 cases/year (95% CI 9,900–23,700)** and **~4,900 deaths/year (95% CI 2,500–7,300)**; incidence projected to rise ~35% by 2025 ([Narayanasamy et al., Lancet Glob Health 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC10014038)). Endemic to Southeast Asia (Thailand, Vietnam, Laos, Myanmar), southern China (esp. Guangxi, Guangdong), and northeastern India; it is a leading HIV-associated OI in these regions.
- **Geographic/variant distribution:** Highest case burden in highland endemic zones (Vietnam Central Highlands) ([Emerg Infect Dis 2025](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12205468/)); north–south pathogen genetic differences documented in Vietnam ([PMID 31919177](https://pubmed.ncbi.nlm.nih.gov/31919177/)).
- **Sex/age:** Male predominance reported in HIV cohorts (not re-quantified here); anti–IFN-γ autoantibody disease predominantly affects previously healthy Southeast/East Asian adults.
- **HLA:** HLA-DRB1\*16:02 and DQB1\*05:02 enriched in anti–IFN-γ autoantibody patients ([PMID 32880631](https://pubmed.ncbi.nlm.nih.gov/32880631/)).

---

## 10. Diagnostics

- **Gold standard:** Isolation by **culture** (blood, bone marrow, skin lesion, lymph node, pleural fluid) showing thermal dimorphism; **microscopy/histopathology** of intracellular yeast with characteristic transverse septum (fission). Culture is specific but slow (mean ~6.6 days) ([Thu et al., Clin Infect Dis 2021, PMID 32564074](https://pubmed.ncbi.nlm.nih.gov/32564074/); [CDC 2024](https://www.cdc.gov/talaromycosis/about)).
- **Antigen detection — Mp1p EIA:** Novel in-house Mp1p antigen EIA — **sensitivity 86.3% vs 72.8% for blood culture, specificity 98.1%**, result in ~6 h; paired plasma+urine raises sensitivity ([Thu et al. 2021, PMID 32564074](https://pubmed.ncbi.nlm.nih.gov/32564074/)). A commercial (Wantai) Mp1p kit performs comparably (plasma sensitivity ~95% vs ~92% in-house) ([PLoS Negl Trop Dis 2025, PMID 40749024](https://pubmed.ncbi.nlm.nih.gov/40749024/)). A lateral-flow Mp1p assay has been developed ([Clin Infect Dis, PMID 41495935](https://pubmed.ncbi.nlm.nih.gov/41495935/)).
- **Molecular:** PCR and **metagenomic next-generation sequencing (mNGS)** increasingly used for culture-negative/early diagnosis ([PMID 39920574](https://pubmed.ncbi.nlm.nih.gov/39920574/)).
- **Clinical/imaging clues:** Umbilicated skin papules + travel to endemic area; dermoscopy aids bedside recognition.
- **Genetic/immune workup (HIV-negative):** Test for **anti–IFN-γ autoantibodies**; in children/young adults pursue **IEI gene panel/WES** (STAT1, STAT3, CD40LG, IL2RG, IL12RB1, IFNGR1, CARD9). Suggested LOINC: fungal culture; HPO lab terms as in §3.
- **Differential diagnosis:** Tuberculosis, histoplasmosis, cryptococcosis, Pneumocystis pneumonia, molluscum contagiosum (skin), lymphoma.
- **Screening:** No population newborn screening (not Mendelian). Anti–IFN-γ autoantibody testing for recurrent/HIV-negative disseminated endemic mycosis.

---

## 11. Outcome / Prognosis

- **Mortality:** High. Global case-fatality ~**28%** implied by burden estimates (4,900/17,300) ([Lancet Glob Health 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC10014038)). Non-HIV adult case series: **27.7% (33/119)** died despite antifungals; ~29.4% in one non-HIV cohort vs 20.7% in HIV patients ([Chan et al. 2016, PMID 26956447](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4820671/)). In the IVAP trial, 6-month mortality was **11.3%** (amphotericin) vs **21.0%** (itraconazole) ([Le et al., NEJM 2017, PMID 28614691](https://pubmed.ncbi.nlm.nih.gov/28614691/)). Reviews cite overall mortality ranges of 15–55%.
- **Prognostic factors:** Delayed diagnosis/misdiagnosis as TB, degree of immunosuppression, fungemia, and in HIV-negative hosts high anti–IFN-γ autoantibody titer (more severe, relapsing/refractory disease).
- **Complications:** Respiratory failure, sepsis, osteolytic bone lesions, IRIS in HIV patients on ART.
- **Recovery:** Good with early appropriate antifungal therapy + immune restoration; relapse ~50% in AIDS without secondary prophylaxis ([Supparatpinyo 1998, PMID 9845708](https://pubmed.ncbi.nlm.nih.gov/9845708/)).

---

## 12. Treatment

**Standard induction–consolidation (HIV-associated), evidence from the IVAP randomized trial:**
- **Induction:** IV **amphotericin B deoxycholate** for 2 weeks, **superior to itraconazole** for 6-month mortality (11.3% vs 21.0%, P=0.006), faster fungal clearance, fewer relapses and less IRIS; amphotericin caused more nephrotoxicity, hypokalemia, hypomagnesemia, infusion reactions, and anemia ([Le et al., NEJM 2017;376:2329-2340, PMID 28614691](https://pubmed.ncbi.nlm.nih.gov/28614691/)).
- **Consolidation:** oral **itraconazole** following amphotericin; CDC summarizes the regimen as "amphotericin B … for two weeks, followed by itraconazole … for 10 weeks" ([CDC 2024](https://www.cdc.gov/talaromycosis/about)). (Guideline-exact doses, e.g., L-AmB 3–5 mg/kg/day and itraconazole 200 mg BID, are the standard in HIV OI guidelines; the HIV.gov guideline page was inaccessible this session, so exact dosing/evidence ratings are **not verified here**.)
- **Alternatives:** voriconazole, posaconazole ([CDC 2024](https://www.cdc.gov/talaromycosis/about)).
- **Secondary prophylaxis/maintenance:** oral **itraconazole 200 mg/day** prevents relapse — 0 relapses with itraconazole vs ~50% on placebo in AIDS ([Supparatpinyo et al., NEJM 1998, PMID 9845708](https://pubmed.ncbi.nlm.nih.gov/9845708/)); continued until immune reconstitution.

**Underlying-defect-directed therapy (HIV-negative):** ART for HIV; for anti–IFN-γ autoantibody disease, B-cell depletion (**rituximab**) and **cyclophosphamide** have been used in refractory cases ([PMID 36519123](https://pubmed.ncbi.nlm.nih.gov/36519123/)); correction of IEI (e.g., HSCT) where applicable.

**Suggested NCIT terms:** Amphotericin B (NCIT:C265), Itraconazole (NCIT:C1138), Voriconazole (NCIT:C38194), Posaconazole, Rituximab (NCIT:C1702), Cyclophosphamide (NCIT:C405). CHEBI: amphotericin B (CHEBI:2682), itraconazole (CHEBI:6076).

**Pharmacogenomics:** Azole metabolism via CYP3A4 (itraconazole) and CYP2C19 (voriconazole) is clinically relevant for dosing; no talaromycosis-specific PGx guidance retrieved.

---

## 13. Prevention

- **Primary prophylaxis:** Oral **itraconazole** in advanced HIV reduces systemic fungal infection — in a placebo-controlled Thai trial, systemic fungal infection occurred in **1/63 (1.6%)** itraconazole vs **11/66 (16.7%)** placebo recipients (benefit greatest at CD4 <100), though with **no survival advantage** ([Chariyalertsak/Nelson et al., Clin Infect Dis 2002, DOI 10.1086/338154](https://zendy.io/pdf-viewer/10.1086/338154)). CDC notes itraconazole is the most commonly used preventive agent in high-risk individuals ([CDC 2024](https://www.cdc.gov/talaromycosis/about)).
- **Secondary prophylaxis:** itraconazole until immune recovery (see §12).
- **Primary prevention (behavioral/public health):** ART and early HIV diagnosis to keep CD4 high; in endemic areas, avoiding soil exposure and bamboo-rat contact during monsoon season; recognition of talaromycosis as a **neglected tropical disease** to drive surveillance and diagnostics access ([Narayanasamy et al., Lancet Glob Health 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC10014038)).
- **Immunization:** No vaccine exists.
- **Counseling/screening:** Anti–IFN-γ autoantibody and IEI evaluation for HIV-negative patients to guide immunomodulation and relapse prevention.

---

## 14. Other Species / Natural Disease

- **Pathogen taxonomy:** *Talaromyces marneffei* (NCBI Taxonomy; ascomycete).
- **Animal hosts/reservoir:** Bamboo rats — ***Rhizomys pruinosus***, *R. sinensis*, *R. sumatrensis*, and ***Cannomys badius*** (India) — carry the fungus at near-100% prevalence and are the principal enzootic reservoir ([Emerg Infect Dis 2011, CDC](https://wwwnc.cdc.gov/eid/article/17/2/10-0718_article); [PMID 3783360](https://pubmed.ncbi.nlm.nih.gov/3783360/); [PMC525236](https://pmc.ncbi.nlm.nih.gov/articles/PMC525236/)). Whether rats are diseased hosts or asymptomatic carriers remains debated; lung tissue yields the highest fungal load.
- **Zoonotic/transmission:** No evidence of direct rat-to-human or human-to-human transmission; humans and rats are thought to acquire infection from a **shared environmental source** (soil/conidia), supported by identical human/rat genotypes ([PMC3204759](https://pmc.ncbi.nlm.nih.gov/articles/PMC3204759/)).
- **Comparative biology:** Human and rodent infections center on the reticuloendothelial system; evolutionary conservation of the IFN-γ–macrophage defense axis underlies susceptibility across mammals.

---

## 15. Model Organisms

- **In vivo:** **Mouse** (*Mus musculus*) infection models — including an intranasal model — used to study IFN-γ–dependent clearance; IFN-γ neutralization increased tissue injury and reduced fungal clearance ([murine IFN-γ data, search-retrieved]; CD11b-knockdown reduces macrophage recognition, [PMC7108879](https://pmc.ncbi.nlm.nih.gov/articles/PMC7108879)). Mp1p virulence was demonstrated in a mouse model ([PMID 27560160](https://pubmed.ncbi.nlm.nih.gov/27560160/)).
- **In vitro/cellular:** Human **THP-1** and murine **RAW264.7** macrophage lines, and primary macrophages, dominate mechanistic work on dimorphic switching, M1/M2 polarization, arginine metabolism, NO/ROS killing, and extracellular-vesicle immunomodulation ([PMC5583664](https://pmc.ncbi.nlm.nih.gov/articles/PMC5583664/); [PMC9490654](https://pmc.ncbi.nlm.nih.gov/articles/PMC9490654/); [PMC10339390](https://pmc.ncbi.nlm.nih.gov/articles/PMC10339390/)).
- **Phenotype recapitulation:** Mouse models reproduce IFN-γ–dependent control and intracellular macrophage parasitism central to human disease; **limitations:** they do not fully capture the chronic disseminated reticuloendothelial disease of profoundly immunosuppressed humans, and most mechanistic IFN-γ/TNF/NO data derive from cell lines rather than in vivo disease.
- **Databases:** MGI (mouse), Cellosaurus (THP-1, RAW264.7), FungiDB/NCBI for *T. marneffei* genome.

---

## Evidence Quality & Gaps

- **Strong (human RCT):** IVAP amphotericin-vs-itraconazole treatment superiority ([PMID 28614691](https://pubmed.ncbi.nlm.nih.gov/28614691/)); itraconazole secondary ([PMID 9845708](https://pubmed.ncbi.nlm.nih.gov/9845708/)) and primary ([DOI 10.1086/338154](https://zendy.io/pdf-viewer/10.1086/338154)) prophylaxis.
- **Strong (human cohort):** Anti–IFN-γ autoantibodies as major HIV-negative driver ([PMID 32880631](https://pubmed.ncbi.nlm.nih.gov/32880631/)); Mp1p EIA diagnostics ([PMID 32564074](https://pubmed.ncbi.nlm.nih.gov/32564074/)); epidemiology/burden ([Lancet Glob Health 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC10014038)).
- **Moderate (in vitro/mouse):** Pathogenesis mechanisms (Mp1p, macrophage polarization, NO killing).
- **Not retrieved/unverified this session:** Exact HIV.gov guideline dosing and evidence ratings (page returned HTTP 403); confirmed MeSH descriptor; precise CD4 thresholds; sex ratio quantification. These are flagged in-text.

**Sources:**
- [Le T et al., NEJM 2017 (IVAP trial), PMID 28614691](https://pubmed.ncbi.nlm.nih.gov/28614691/)
- [Narayanasamy S et al., Lancet Glob Health 2021 (burden/NTD)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10014038)
- [Guo J et al., J Exp Med 2020 (anti–IFN-γ autoantibodies), PMID 32880631](https://pubmed.ncbi.nlm.nih.gov/32880631/)
- [Chan JFW et al., Emerg Microbes Infect 2016 (non-HIV), PMID 26956447](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4820671/)
- [Supparatpinyo K et al., NEJM 1998 (secondary prophylaxis), PMID 9845708](https://pubmed.ncbi.nlm.nih.gov/9845708/)
- [Nelson/Chariyalertsak et al., Clin Infect Dis 2002 (primary prophylaxis)](https://zendy.io/pdf-viewer/10.1086/338154)
- [Thu NTM et al., Clin Infect Dis 2021 (Mp1p EIA), PMID 32564074](https://pubmed.ncbi.nlm.nih.gov/32564074/)
- [Le T et al., PLoS Negl Trop Dis 2011 (seasonality), PMID 21427403](https://pubmed.ncbi.nlm.nih.gov/21427403/)
- [Emerg Infect Dis 2025 (Vietnam case–control)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12205468/)
- [Common Reservoirs, Emerg Infect Dis 2011 (CDC, bamboo rats)](https://wwwnc.cdc.gov/eid/article/17/2/10-0718_article)
- [Mp1p virulence factor, PMID 27560160](https://pubmed.ncbi.nlm.nih.gov/27560160/)
- [Wang et al. 2022, DOI 10.1007/s11046-022-00659-0 (IEI cohort)](https://link.springer.com/10.1007/s11046-022-00659-0)
- [Fan et al., Front Immunol 2025 (pediatric IEI)](https://www.frontiersin.org/articles/10.3389/fimmu.2025.1492000)
- [CDC Talaromycosis, 2024](https://www.cdc.gov/talaromycosis/about)
- [KEGG DISEASE H02393 (ICD-11)](https://www.kegg.jp/entry/H02393); [ICD-10 B48.4](https://icdlist.com/icd-10/B484)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 32 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0032257` (1 mention) - the report calls it "fungemia"; HP calls it **Severe Histoplasma capsulatum infection**
- `GO:0045335` (2 mentions) - the report calls it "Subcellular:** Yeast resides in macrophage **phagosome/phagolysosome"; GO calls it **phagocytic vesicle**