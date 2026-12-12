---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T20:05:25.089441'
end_time: '2026-12-09T20:13:23.353080'
duration_seconds: 478.26
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Fanconi-Bickel Syndrome
  mondo_id: MONDO:0009216
  category: Mendelian
  causal_genes: SLC2A2
  omim_id: OMIM:227810
  synonyms: Bickel-Fanconi glycogenosis; Fanconi-Bickel disease; FBS; Fanconi Bickel
    syndrome; Fanconi syndrome with intestinal malabsorption and galactose intolerance;
    GSD due to GLUT2 deficiency; glycogenosis due to GLUT2 deficiency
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
  web_search_requests: 10
  num_turns: 19
  total_cost_usd: 1.4349345150000001
  session_id: ec6c08ea-4446-4865-ae2e-5bbbc324b056
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 157
  retrieval_calls: 155
  assistant_text_blocks: 5
citation_count: 16
reference_validation:
  total_references: 48
  verified: 45
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:38365697
  relevance_assessed: 45
  on_topic: 34
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 85
  verified: 82
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 74
  labels_matching: 73
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009216
    reported_labels:
    - if available
    - glycogen storage disease due to GLUT2 deficiency
    ontology_label: glycogen storage disease due to GLUT2 deficiency
  not_configured: 3
  not_configured_terms:
  - OMIM:227810
  - ORPHA:2088
  - OMIA:000366
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fanconi-Bickel Syndrome
- **MONDO ID:** MONDO:0009216 (if available)
- **Causal gene(s):** SLC2A2
- **OMIM:** OMIM:227810
- **Synonyms:** Bickel-Fanconi glycogenosis; Fanconi-Bickel disease; FBS; Fanconi Bickel syndrome; Fanconi syndrome with intestinal malabsorption and galactose intolerance; GSD due to GLUT2 deficiency; glycogenosis due to GLUT2 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fanconi-Bickel Syndrome** covering all of the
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

Still gathering sources; next I'm pulling PMIDs and abstract quotes from PubMed.

I'll fetch the 16-PMID efetch and the four esearch pages together, since none depend on each other.

The four searches returned hits, and the Glut2 liver-specific search returned none. Next I'll efetch the 12 relevant PMIDs from the Thorens, liver transplantation and pregnancy searches.

## Part 1: efetch of 16 PMIDs (3-4 verbatim sentences each)

All records came back. Two records have no abstract: 21910231 and 21739588 (in Part 2). Where an abstract doesn't cover a requested topic, I say so.

**34828390**, Grünert SC et al., Genes (Basel) 2021;12(11):1785. Genotype-phenotype.
- "Here, we report five cases (out of 93 diagnosed in our lab) with pathogenic variants on both GLUT2 (SLC2A2) alleles."
- "They come from 3 families and presented with an exceptionally mild clinical course."
- "Our results provide further evidence for a genotype-phenotype correlation in patients with GLUT2 variants;"

**22214819**, Grünert SC et al., Mol Genet Metab 2012;105(3):433-7. Mild phenotype.
- "We report on two siblings with FBS and an unusually mild clinical course."
- "Hepatomegaly, nephromegaly and hypophosphatemic rickets have never been observed."
- "Glucosuria and tubular proteinuria were only mild compared to previously reported patients with FBS."

**31816104**, Pennisi A et al., J Inherit Metab Dis 2020;43(3):540-548. Treatment and growth.
- "Growth retardation improved drastically in all five patients treated by intensive nutritional intervention"
- "The four severely affected patients who were treated with uncooked cornstarch alone did not catch up growth."
- "All patients received electrolytes and l-carnitine supplementation to compensate for the tubulopathy."

**15243984**, Peduto A et al., J Inherit Metab Dis 2004;27(2):279-80. Case report. Only two abstract sentences exist, so no further detail is available.
- "A patient affected by Fanconi-Bickel syndrome detected by neonatal screening for galactosaemia is reported."
- "Molecular studies of the GLUT2 gene led to the identification of a novel mutation of the glucose transporter."

**39548873**, Hodrob T et al., Clin Genet 2025;107(3):335-340. Palestinian cohort, phenotype and prognosis. No consanguinity statement in the abstract.
- "Hypertriglyceridemia (HTG) was universal."
- "Genetic analysis revealed five distinct SLC2A2 pathogenic variants, including three previously unreported variants"
- "Despite FBS generally carrying a favorable prognosis, timely diagnosis remains crucial to prevent severe complications."

**29509141**, Joller S et al., Schweiz Arch Tierheilkd 2018;160(3):179-184. Cattle model (Original Braunvieh calf). English sentences from the abstract, not the German text.
- "a single affected Original Braunvieh calf genotyped as homozygous for the FH2-associated SLC2A2 frame shift"
- "The clinical examination showed stunted growth, polyuria and polydipsia, as well as poor claw horn and coat quality."
- "Glycogen accumulation was not evident in any organ."

**12512027**, Santer R et al., Gastroenterology 2003;124(1):34-9. Intestinal glucose transport in one FBS patient.
- "No increase in breath hydrogen concentration was found in the GLUT2-deficient patient after a glucose load."
- "we conclude that mechanisms other than facilitative glucose transport by GLUT2 must be involved"
- "The aim of this study was to reevaluate the role of GLUT2 in a patient with congenital GLUT2 deficiency"

**28382841**, Pogoriler J et al., Pediatr Dev Pathol 2018;21(1):84-90. Complication (hepatocellular carcinoma).
- "A 6-year-old boy with consanguineous parents had short stature, poorly controlled rickets,"
- "Sequencing of the SLC2A2 gene showed a homozygous variant of unknown significance"
- "Hepatocellular carcinoma should be considered as a possible complication of Fanconi-Bickel syndrome."

**38847860**, Baqai K et al., Pediatr Nephrol 2024;39(11):3201-3204. Complications (kidney).
- "complicated by chronic kidney disease development during childhood."
- "long-term trajectories of kidney function in patients with FBS have not been well characterized"
- "Screening for nephrocalcinosis may be warranted in pediatric patients with FBS,"

**30950137**, Enogieru OJ et al., Hum Mutat 2019;40(7):983-995. Genotype-function.
- "Seventeen FBS variants were characterized."
- "Only c.457_462delCTTATA (p.Leu153_Ile154del) exhibited residual glucose uptake."
- "The mutant transporter that is associated with a milder FBS phenotype, p.Leu153_Ile154del, retained transport activity."

**37910600**, Trepiccione F et al., Sci Transl Med 2023;15(720):eabn4214. Mouse model and dapagliflozin treatment.
- Model construction: "To investigate the renal pathogenesis of FBS, SLC2A2 expression was ablated in mouse kidney and HK-2 proximal tubule cells." The abstract names the mouse "GLUT2Pax8Cre+" but gives no further detail on how it was made. The Pax8-Cre driver is inferred from that name.
- Model phenotype: "GLUT2Pax8Cre+ mice developed time-dependent glycogen accumulation in proximal tubule cells"
- Treatment: "Dapagliflozin reduced glycogen accumulation and improved metabolic acidosis and phosphaturia in the animals"
- Patient data: "In addition, in a patient with FBS, dapagliflozin was safe,"

**9809815**, Santer R et al., Eur J Pediatr 1998;157(10):783-97. Natural history.
- "The disease was first described in a 3-year-old Swiss boy in 1949."
- "Here we report a follow up of this original patient over more than 50 years"
- "give an overview of the 82 cases from 70 families in the published literature and from personal communications."

**11949937**, Santer R et al., Curr Mol Med 2002;2(2):213-27. Review of phenotype, genetics and treatment.
- "To date, 112 patients have been reported in the literature."
- "mutation analysis has revealed a total of 34 different GLUT2 mutations"
- "No specific therapy is available for FBS patients."
- "Symptomatic treatment is directed towards a stabilization of glucose homeostasis"

**33292488**, Musa SA et al., Int J Pediatr Endocrinol 2020;2020(1):21. Sudanese cohort (high consanguinity).
- "Reported consanguinity was 70% among our patients."
- "Severe chest deformity was present in (27%) and all patients showed features of rickets at presentation."
- "Three patients had neonatal diabetes requiring insulin therapy of which one has been reported before."
- "Many cases are likely missed because of variable presentation and lack of public and professionals' awareness."

**42975668**, Babazade-Aghakishili H et al., Pediatr Nephrol 2026 (epub Nov 3, 2026, not yet in an issue). Empagliflozin treatment.
- "The cohort includes two pediatric patients and one adult patient aged 8, 9, and 30 years."
- "During 12-month follow-up, phosphate and alkali treatment were discontinued in two cases"
- "Despite substantial reductions in supportive therapy, serum phosphorus concentrations and bicarbonate levels remained stable."
- "Empagliflozin was generally well tolerated."

**22660720**, Sansbury FH et al., Diabetologia 2012;55(9):2381-5. Neonatal diabetes and genotype.
- "Of 104 patients, five (5%) were found to have homozygous SLC2A2 mutations, including four novel mutations"
- "Four out of five patients with SLC2A2 mutations presented with isolated diabetes and later developed features of FBS."
- "SLC2A2 mutations are an autosomal recessive cause of neonatal diabetes"

## Part 2: four esearch queries

**Thorens B[au] AND GLUT2-null AND rescues** (Count 3): 22865906, 16567520, 10823833. Efetched all three.
- **22865906**, Mannstadt M et al., J Clin Endocrinol Metab 2012: "Fanconi-Bickel syndrome and autosomal recessive proximal tubulopathy with hypercalciuria (ARPTH) are allelic variants caused by GLUT2 mutations."
  - "Homozygous mutations in the facilitative glucose transporter GLUT2, which cause Fanconi-Bickel syndrome,"
  - "tgGlut2-/- mice demonstrated a profound reduction of Npt2c expression in the proximal renal tubules."
- **16567520**, Bady I et al., Diabetes 2006 (relevant to Glut2-null mice, not FBS): "Evidence from glut2-null mice that glucose is a critical physiological regulator of feeding."
  - "in the absence of GLUT2, daily food intake was increased"
  - "Furthermore, inactivation of these glucose sensors causes overeating."
- **10823833**, Thorens B et al., J Biol Chem 2000: "Transgenic reexpression of GLUT1 or GLUT2 in pancreatic beta cells rescues GLUT2-null mice from early death and restores normal glucose-stimulated insulin secretion."
  - "The rescued mice had normal-fed glycemia but fasted hypoglycemia, glycosuria, and an elevated glucagon to insulin ratio."
  - "The ratio of pancreatic insulin to glucagon and volume densities of alpha to beta cells were, however, not corrected."

**Glut2 knockout hepatocyte liver-specific Thorens** (Count 0): no hits, so there is nothing to efetch.

**Fanconi-Bickel liver transplantation** (Count 2): 41101290, 24912437.
- **41101290**, Overduin RJ et al., Mol Genet Metab 2025 (liver GSD, not FBS-specific): "Urinary tetraglucoside excretion as a biomarker in liver glycogen storage diseases."
  - "After liver transplantation in a GSD Ia and a GSD Ib patient, Glc4 excretions normalized."
  - "Glc4 excretions were increased at time of diagnosis in 1/1 GSD IIIa, 3/3 GSD IXa"
- **24912437**, Kehar M et al., Indian J Pediatr 2014: "Fanconi-Bickel syndrome - mutation in SLC2A2 gene."
  - "The primary reason for referral to authors' hospital was for liver transplantation,"
  - "an accurate diagnosis led to avoidance of the major surgery"

**Fanconi-Bickel pregnancy** (Count 7): 41019314, 39734506, 35846393, 33251707, 21910231, 21739588, 21271664.
- **41019314**, Abu Jabal K et al., Int Med Case Rep J 2025: "Multidisciplinary Management and Individualized Care in Pregnancy with Fanconi-Bickel Syndrome: A Case Report and Review of the Literature."
  - "This study presents a rare case of pregnancy with FBS complicated with intrahepatic cholestasis"
  - "pregnancy was successfully carried out at 37 weeks of gestation, culminating in favorable maternal and neonatal outcomes."
- **39734506**, Szmuilowicz ED et al., AACE Clin Case Rep 2024: "Management of Dysglycemia in a Pregnancy Complicated by Fanconi-Bickel Syndrome."
  - "Our approach obviated the need for insulin therapy, which carries amplified risk in FBS."
  - "Glycemic targets were achieved through stepwise optimization of nutritional and cornstarch therapy, both guided by CGM data."
- **35846393**, DeLeon AM et al., Case Rep Anesthesiol 2022: "The Successful Anesthetic Management of a Cesarean Delivery in a Patient with Fanconi-Bickel Syndrome."
  - "Cesarean delivery is indicated due to the risk of pelvic fracture from vaginal delivery in a patient with FBS and rickets,"
  - "A low-dose, combined spinal-epidural technique (CSE) was employed to account for her extreme short stature"
- **33251707**, Sheppard SE et al., Am J Med Genet A 2021: "Heterozygous recurrent HNF4A variant p.Arg85Trp causes Fanconi renotubular syndrome 4 with maturity onset diabetes of the young, an autosomal dominant phenocopy of Fanconi Bickel syndrome with colobomas."
  - "This specific pathogenic variant should be considered in the differential diagnosis of Fanconi Bickel Syndrome"
  - "The inclusion of hyperinsulinism and maturity onset of the diabetes of the young changes the management of this syndrome"
- **21910231**, von Schnakenburg C and Santer R, Am J Med Genet A 2011: "Fanconi-Bickel syndrome and fertility." This is a comment record with no abstract in the fetched text.
- **21739588**, Kędzierska K et al., Am J Med Genet A 2011: "Successful pregnancy in the patient with Fanconi-Bickel syndrome undergoing daily hemodialysis." No abstract in the fetched text.
- **21271664**, Pena L and Charrow J, Am J Med Genet A 2011: "Fanconi-Bickel syndrome: report of life history and successful pregnancy in an affected patient."
  - "She became pregnant at 31 years of age, had gestational diabetes treated with diet, and delivered a healthy boy."
  - "there has been no report of reproduction in affected individuals to date."

## Notes

- Quotes are kept under 125 characters. Some are fragments, marked by the lack of a closing period, to meet that limit.
- The 429 on the first efetch of items 6-9 was retried once and succeeded. Earlier items 1 and 2 remain unretrieved because of the proxy refusal.

Final URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34828390,22214819,31816104,15243984,39548873,29509141,12512027,28382841,38847860,30950137,37910600,9809815,11949937,33292488,42975668,22660720&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Thorens+B[au]+AND+GLUT2-null+AND+rescues&retmax=10
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Glut2+knockout+hepatocyte+liver-specific+Thorens&retmax=10
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Fanconi-Bickel+liver+transplantation&retmax=10
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Fanconi-Bickel+pregnancy&retmax=10
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22865906,16567520,10823833,41101290,24912437,41019314,39734506,35846393,33251707,21910231,21739588,21271664&rettype=abstract&retmode=text

# Fanconi-Bickel Syndrome (MONDO:0009216; OMIM:227810; causal gene SLC2A2): research report

**How I read the request and what I could not reach.** This report covers the autosomal recessive disorder caused by biallelic variants in **SLC2A2** (hgnc:11006 as returned by the EBI OLS service; NCBI Gene 6514). SLC2A2 encodes the facilitative glucose transporter GLUT2.

Several of the suggested sources were blocked by the network proxy or returned a CAPTCHA, so I could not read them directly:
- OMIM 227810 and 138160
- Orphanet ORPHA:2088 detail page
- ClinVar
- gnomAD
- UniProt P11168
- NORD/GARD
- MGI
- ClinicalTrials.gov

Claims that normally come from those sources are either marked "not retrieved" or taken from secondary sources I did retrieve: NCBI MedGen C3495427, MeSH, KEGG H01947, and PubMed abstracts fetched through NCBI E-utilities. Abstract quotes are verbatim. Some are shortened fragments, shown without a closing period.

---

## 1. Disease Information

**Overview.** Fanconi-Bickel syndrome (FBS) is a rare autosomal recessive disorder of carbohydrate metabolism. Its main features are:
- glycogen build-up in the liver and kidney
- proximal renal tubular dysfunction (renal Fanconi syndrome)
- poor use of glucose and galactose
- fasting hypoglycaemia with postprandial hyperglycaemia
- hypophosphataemic rickets and marked short stature

MedGen reproduces the OMIM/Orphanet definition: FBS is rare, "inherited in an autosomal recessive mode," and characterised by hepatorenal glycogen accumulation, proximal renal tubular dysfunction, and impaired glucose and galactose utilisation. The same page says the older name "glycogenosis type XI" is "to be discouraged" because the glycogen accumulation is secondary to the transport defect ([MedGen C3495427](https://www.ncbi.nlm.nih.gov/medgen/C3495427)).

Key abstract quotes:
- *"Accumulation of glycogen in the kidney and liver is the main feature of Fanconi-Bickel Syndrome (FBS)"* (Sharari et al., Int J Mol Sci 2020; PMID 32877990)
- *"The disease was first described in a 3-year-old Swiss boy in 1949."* (Santer et al., Eur J Pediatr 1998; PMID 9809815)

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0009216 (glycogen storage disease due to GLUT2 deficiency); "Fanconi-Bickel syndrome" is an exact synonym | EBI OLS |
| OMIM | 227810 (disease) | MedGen |
| Orphanet | ORPHA:2088 | MedGen cross-reference |
| MedGen | C3495427 (UID 501176) | MedGen |
| SNOMED CT | 61598006 | MedGen |
| MeSH | No separate descriptor. "Fanconi-Bickel Syndrome" is an entry term under D005198 *Fanconi Syndrome*; see also *Glucose Transporter Type 2* | [MeSH](https://www.ncbi.nlm.nih.gov/mesh/?term=Fanconi-Bickel) |
| ICD-10 | E74.0 (glycogen storage disease) | [DocCheck](https://flexikon.doccheck.com/de/Fanconi-Bickel-Syndrom) |
| ICD-11 | 5C51.3 (glycogen storage disease). This is a broader category; "Glycogen storage disease due to GLUT2 deficiency" is an inclusion term | [KEGG H01947](https://www.kegg.jp/entry/H01947); [CISMeF](https://www.cismef.org/page/detail/en/ICD11_MD_426701963) |
| KEGG Disease | H01947 | KEGG |

**Synonyms** (MedGen, MeSH and the request):
- Fanconi-Bickel disease; FBS
- Glycogen storage disease due to GLUT2 deficiency
- Glycogenosis due to GLUT2 deficiency
- Glycogen storage disease XI (discouraged)
- Bickel-Fanconi glycogenosis
- Pseudo-phlorizin diabetes
- Hepatic glycogenosis with amino aciduria and glucosuria
- Fanconi syndrome with intestinal malabsorption and galactose intolerance

**Data provenance.** Almost all knowledge of FBS comes from aggregated case reports, single-centre case series and literature reviews, not from EHR-scale data:
- 82 cases from 70 families (PMID 9809815)
- 109 cases from 88 families (PMID 11810292)
- 112 patients (PMID 11949937)
- about 144 cases (PMID 32877990)

---

## 2. Etiology

**Primary cause.** FBS is caused by biallelic (homozygous or compound heterozygous) loss-of-function variants in SLC2A2.
- Santer et al. 1997 (Nat Genet; PMID 9354798): *"Here we report mutations in the gene encoding the facilitative glucose transporter 2 (GLUT2) in three FBS families"*. They concluded that *"GLUT2 mutations are probably the cause of FBS."*
- Santer et al. 2002 (Hum Genet; PMID 11810292): *"Thus, our results confirm that mutations of SLC2A2 are the basic defect in patients with FBS."*

**Genetic risk factors.**
- Biallelic SLC2A2 pathogenic variants are necessary and sufficient. No susceptibility loci from GWAS apply to FBS itself.
- **Consanguinity** is the main population-level risk factor. In a Sudanese cohort: *"Reported consanguinity was 70% among our patients."* (Musa et al. 2020; PMID 33292488). Santer et al. 2002 noted that most cases were homozygous (PMID 11810292).
- In the general population, common SLC2A2 variation affects glycaemic traits. The MetGen GWAS found *"rs8192675 was the top cis expression quantitative trait locus (cis-eQTL) for SLC2A2 in 1,226 human liver samples"* and linked it to glycaemic response to metformin (Zhou et al., Nat Genet 2016; PMID 27500523). This is about type 2 diabetes pharmacogenetics, not FBS risk.

**Environmental risk factors.** None cause FBS. Diet does shape the phenotype: glucose and galactose loads give postprandial hyperglycaemia/hypergalactosaemia, and fasting gives hypoglycaemia (PMID 11949937). Intercurrent infection has been reported to trigger hepatic flares (case report PMID 42090597; title only retrieved).

**Protective factors.**
- No protective genetic variants are known. Some variants keep residual transport activity and give a milder course (see Section 4; PMIDs 30950137, 34828390, 22214819).
- Frequent meals and slowly absorbed carbohydrate (uncooked cornstarch) protect against hypoglycaemia (PMIDs 11949937, 31816104).

**Gene-environment interaction.** Dietary carbohydrate interacts with the transporter defect. GLUT2 loss impairs hepatic glucose export and uptake, and dietary load sets the size of the glycaemic swings. Overduin et al. framed SGLT2 inhibition as *"shift[ing] the metabolic block"*, which reduces glucose entry into proximal tubule cells (PMID 38802119). No CTD gene-environment data specific to FBS were retrieved.

---

## 3. Phenotypes

The frequencies below come from retrieved cohort abstracts:
- **Du et al. 2024**, 11 Chinese children (PMID 38365697)
- **Musa et al. 2020**, 11 Sudanese children (PMID 33292488)
- **Hodrob et al. 2025**, Palestinian cohort; denominator not retrieved (PMID 39548873)
- **Sansbury et al. 2012**, neonatal diabetes cohort (PMID 22660720)

The HPO feature list on MedGen supports the qualitative entries.

| Phenotype | HPO term | Type | Onset | Frequency / notes (source) |
|---|---|---|---|---|
| Hepatomegaly | HP:0002240 (Hepatomegaly) | Sign | Infancy | 10/11 as presenting sign (PMID 38365697) |
| Short stature | HP:0004322 (Short stature) | Sign | Infancy/childhood, progressive | 10/11 (PMID 38365697). Mean height SDS was −4.1 before treatment |
| Hypophosphataemic rickets | HP:0004912 (Hypophosphatemic rickets) | Sign/lab | Infancy | 7/11 (PMID 38365697). "all patients showed features of rickets at presentation" in the Sudanese cohort (PMID 33292488) |
| Renal Fanconi syndrome | HP:0001994 (Renal Fanconi syndrome) | Lab | Infancy | "Renal proximal tubular disorders were observed in all 11 patients" (PMID 38365697) |
| Glucosuria | HP:0003076 (Glycosuria) | Lab | Neonatal/infancy | 11/11 (PMID 38365697) |
| Proteinuria | HP:0000093 (Proteinuria) | Lab | Infancy | 7/11 (PMID 38365697) |
| Ketonuria | Not looked up | Lab | — | 6/11 (PMID 38365697) |
| Generalised aminoaciduria | HP:0002909 (Generalized aminoaciduria) | Lab | Infancy | Listed in MedGen HPO annotations |
| Hyperphosphaturia | HP:0003109 (Hyperphosphaturia) | Lab | Infancy | MedGen. Improved with dapagliflozin in mice (PMID 37910600) |
| Hypophosphataemia | HP:0002148 (Hypophosphatemia) | Lab | — | MedGen |
| Proximal renal tubular acidosis / bicarbonate wasting | HP:0002049 (Proximal renal tubular acidosis); HP:0004910 (Bicarbonate-wasting renal tubular acidosis) | Lab | — | Milder with biallelic missense than with null variants (PMID 38365697) |
| Hypercalciuria | HP:0002150 (Hypercalciuria) | Lab | — | MedGen. Allelic "ARPTH" phenotype (PMID 22865906) |
| Hypokalaemia | HP:0002900 (Hypokalemia) | Lab | — | MedGen; case report PMID 35757134 (title only) |
| Fasting hypoglycaemia | HP:0003162 (Fasting hypoglycemia); HP:0012734 (Ketotic hypoglycemia) | Lab/symptom | Infancy | Core feature (PMID 11949937) |
| Postprandial hyperglycaemia / glucose intolerance | HP:0011998 (Postprandial hyperglycemia); HP:0001952 (Glucose intolerance) | Lab | Infancy | Core feature (PMIDs 32877990, 36140215) |
| Neonatal diabetes (often transient) | No HPO term found for "neonatal hyperglycemia" | Lab | Neonatal | About 4% overall. "~4% and the diabetes largely resolves before 18 months of age" (PMID 22696037). 3/11 needed insulin in the Sudanese cohort (PMID 33292488) |
| Galactose intolerance / galactosuria | HP:0012023 (Galactosuria) | Lab | Neonatal | Can be picked up by galactosaemia newborn screening (PMID 15243984) |
| Increased hepatic glycogen | HP:0006568 (Increased hepatic glycogen content) | Pathology | — | Defining feature (PMID 32877990) |
| Enlarged kidneys | HP:0000105 (Enlarged kidney) | Sign/imaging | — | Absent in the mild phenotype (PMID 22214819) |
| Hyperlipidaemia / hypertriglyceridaemia | HP:0003077 (Hyperlipidemia) | Lab | — | "Hypertriglyceridemia (HTG) was universal" (PMID 39548873) |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | Lab | — | Common in hepatic GSDs. Not quantified in retrieved FBS abstracts |
| Failure to thrive | HP:0001508 (Failure to thrive) | Sign | Infancy | MedGen |
| Diarrhoea / malabsorption | HP:0002014 (Diarrhea) | Symptom | Infancy | MedGen lists malabsorption |
| Doll-like / round face | HP:0000295 (Doll-like facies) | Sign | — | Classic GSD-like appearance. Not quantified in retrieved sources |
| Protuberant abdomen | HP:0001538 (Protuberant abdomen) | Sign | — | Secondary to hepatomegaly. Not quantified |
| Chest deformity (rachitic) | — | Sign | — | 27% (PMID 33292488) |
| Osteopenia / fractures | HP:0000938 (Osteopenia); HP:0002757 (Recurrent fractures; flagged in HPO for obsoletion) | Sign | Childhood–adult | Caesarean section advised because of pelvic fracture risk (PMID 35846393) |
| Delayed puberty | HP:0000823 (Delayed puberty) | Sign | Adolescence | Not quantified in retrieved sources |
| Nephrocalcinosis / CKD | HP:0000121 (Nephrocalcinosis) | Complication | Childhood | Case report (PMID 38847860) |
| Intrahepatic cholestasis | — | Sign | Neonatal / pregnancy | MedGen; PMIDs 42090597, 41019314 |
| Hypouricaemia | HP:0003537 (Hypouricemia) | Lab | — | Not retrieved for FBS specifically |

**Inheritance term.** HP:0000007 (Autosomal recessive inheritance).

**Quality of life.** No EQ-5D, SF-36 or disease-specific quality-of-life data were found in retrieved FBS sources. From case reports, the burden comes from:
- severe short stature
- frequent feeds and night-time cornstarch or tube feeding (PMID 31816104)
- daily electrolyte, phosphate and alkali supplements (PMID 38802119)
- bone fragility (PMID 35846393)
- the need for specialised obstetric and anaesthetic care in adulthood (PMIDs 35846393, 39734506)

---

## 4. Genetic / Molecular Information

**Causal gene.**
- SLC2A2, solute carrier family 2 member 2 (GLUT2); hgnc:11006
- NCBI Gene 6514; cytogenetic band 3q26.2 (MedGen)
- The OMIM gene entry is likely 138160, but MedGen does not label that link explicitly, so it is unconfirmed here
- UniProt P11168 could not be retrieved

**Variant spectrum.**
- 1997: three founding families; mutations were a deletion and two nonsense changes predicting truncated proteins (PMID 9354798).
- 2002: *"33 different SLC2A2 mutations (9 missense, 7 nonsense, 10 frameshift, 7 splice-site)"* were found in 49 patients. No single prevalent mutation accounted for a significant number of cases, and most patients were homozygous (PMID 11810292; abstract-level content via search).
- 2002 review: *"mutation analysis has revealed a total of 34 different GLUT2 mutations"* (PMID 11949937).
- 2020: *"Approximately 144 FBS cases with 70 different SLC2A2 gene variants have been reported so far."* (PMID 32877990).
- 2024 Chinese cohort: *"Fourteen variants of the SLC2A2 gene were identified, with six being novel"* (PMID 38365697).
- Palestinian cohort: *"five distinct SLC2A2 pathogenic variants, including three previously unreported variants"* (PMID 39548873).

**Functional consequence.** Loss of function. Enogieru et al. 2019 tested 17 FBS variants (Hum Mutat; PMID 30950137):
- *"Seventeen FBS variants were characterized."*
- *"Only c.457_462delCTTATA (p.Leu153_Ile154del) exhibited residual glucose uptake."*
- *"The mutant transporter that is associated with a milder FBS phenotype, p.Leu153_Ile154del, retained transport activity."*

Not every variant changes transport. An intronic variant studied by Sharari et al. *"did not affect the coding sequence of GLUT2, its expression, or glucose transport activity"* (PMID 36140215).

**Genotype-phenotype correlation.**
- Grünert et al. 2021 (PMID 34828390) reported *"five cases (out of 93 diagnosed in our lab)"* with *"an exceptionally mild clinical course"*, and concluded this was *"further evidence for a genotype-phenotype correlation"*.
- Grünert et al. 2012 (PMID 22214819) described siblings in whom *"Hepatomegaly, nephromegaly and hypophosphatemic rickets have never been observed."*
- Biallelic missense genotypes gave milder metabolic acidosis than null genotypes (PMID 38365697).
- **Allelic phenotypes:**
  - Autosomal recessive proximal tubulopathy with hypercalciuria (ARPTH). Mannstadt et al. 2012 (PMID 22865906) is titled *"Fanconi-Bickel syndrome and autosomal recessive proximal tubulopathy with hypercalciuria (ARPTH) are allelic variants caused by GLUT2 mutations."*
  - Isolated neonatal diabetes (PMID 22660720).

**ACMG classification and allele frequency.** ClinVar and gnomAD could not be retrieved, so I have no variant counts, classifications, allele frequencies or carrier frequencies.

**Somatic vs germline.** The disease-causing variants are germline. No somatic role is described.

**Modifier genes.** None are established. One patient carried both an ABCC8 mutation and FBS (Hoffman et al. 2007; PMID 17539904, title-level only).

**Epigenetics and chromosomal abnormalities.** I found no FBS-specific data.

**Phenocopy.** A heterozygous HNF4A p.Arg85Trp variant causes *"an autosomal dominant phenocopy of Fanconi Bickel syndrome"* (PMID 33251707).

---

## 5. Environmental Information

- FBS is purely genetic. No environmental agents, toxins or infections cause it.
- Lifestyle and diet affect expression (meal frequency, carbohydrate type) (PMIDs 11949937, 31816104).
- Infections, including CMV, have been described alongside FBS and as triggers of hepatic flares (PMIDs 41181455, 33269285, 42090597; titles only). These are not causal agents.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic loss-of-function variants in SLC2A2** (nonsense, frameshift, splice or missense) **lead to** absent or non-functional GLUT2 at the plasma membrane (PMIDs 9354798, 11810292, 30950137).
2. **Loss of GLUT2** removes low-affinity, bidirectional facilitated transport of glucose, galactose and fructose across the basolateral membrane of hepatocytes, proximal tubule cells and enterocytes, and across the β-cell membrane (PMIDs 32877990, 11949937).

   The mechanism then branches:

3a. **Liver branch.** Hepatocytes cannot export glucose made by glycogenolysis or gluconeogenesis. This **results in** a rise in intracellular glucose, which is inferred to inhibit glycogen breakdown and favour synthesis. That **leads to** hepatic glycogen accumulation and hepatomegaly, and **to** fasting hypoglycaemia because hepatic glucose output is impaired (PMIDs 32877990, 11949937; the intracellular step is inferred and reviewed in 32877990).

3b. **Liver uptake branch.** After a meal, hepatocytes take up less glucose and galactose. This **results in** postprandial hyperglycaemia and hypergalactosaemia/galactosuria (PMIDs 11949937, 15243984).

3c. **Kidney branch.** Glucose reabsorbed apically by SGLT2 cannot leave across the basolateral membrane. This **leads to** glucose and glycogen build-up in proximal tubule cells, which **results in** generalised proximal tubular dysfunction (renal Fanconi syndrome).
- This step was shown in mice: *"GLUT2Pax8Cre+ mice developed time-dependent glycogen accumulation in proximal tubule cells"* (PMID 37910600).
- Tubular dysfunction **leads to** glucosuria, aminoaciduria, phosphaturia, bicarbonate wasting (proximal RTA), proteinuria and hypercalciuria.
- In mice, Npt2c expression is lost: *"tgGlut2-/- mice demonstrated a profound reduction of Npt2c expression in the proximal renal tubules"* (PMID 22865906).

3d. **Pancreatic β-cell branch.** Glucose sensing and insulin secretion are impaired. This **can result in** neonatal diabetes, which usually resolves (PMIDs 22660720, 22696037).
- Sansbury et al. concluded that GLUT2 *"may have a role in human insulin secretion"* (PMID 22660720, from the title).
- In mice, Glut2 loss **results in** hyperglycaemia, relative hypoinsulinaemia and *"an inversion of the α- to β-cell ratio"* (PMID 9354799).

3e. **Intestinal branch.** Basolateral sugar exit is reduced, but glucose absorption is largely preserved through other routes: *"mechanisms other than facilitative glucose transport by GLUT2 must be involved"* (PMID 12512027). Diarrhoea and malabsorption still occur (MedGen).

4. **Phosphate wasting together with secondary effects of acidosis and vitamin D metabolism leads to** hypophosphataemic rickets, osteopenia and fractures. The vitamin D step is inferred and not directly shown in retrieved sources.

5. **Chronic metabolic derangement, tubular loss of calories and solutes, rickets and acidosis lead to** severe growth failure and short stature (PMIDs 38365697, 31816104).

6. **Long-term downstream complications:**
   - hypertriglyceridaemia (PMID 39548873)
   - nephrocalcinosis and falling GFR / CKD (PMID 38847860)
   - diabetic-nephropathy-like lesions (PMID 16288895; title only)
   - rarely hepatocellular carcinoma (PMID 28382841)
   - a secondary respiratory chain defect in one patient (PMID 12408187; title only)

**Therapeutic corollary.** Reducing apical glucose entry into proximal tubule cells with an SGLT2 inhibitor breaks the link between steps 3c and 4. In mice, *"Dapagliflozin reduced glycogen accumulation and improved metabolic acidosis and phosphaturia"* (PMID 37910600). Patient data are in PMIDs 38802119 and 42975668.

### Checklist detail

- **Pathways.** Glucose transport and glucose homeostasis; glycogen metabolism; gluconeogenesis; glucose-stimulated insulin secretion. Hypothalamic glucose sensing affects feeding in Glut2-null mice: *"in the absence of GLUT2, daily food intake was increased"* (PMID 16567520).
- **Protein dysfunction.** Loss of transport, from truncation or missense change. No gain-of-function or dominant-negative effect has been described (PMIDs 9354798, 30950137).
- **Immune involvement.** None described.
- **Molecular profiling.** Two patient-derived iPSC lines exist (PMIDs 32146263, 34171785; titles only). No single-cell, transcriptomic, proteomic or metabolomic FBS datasets were retrieved. Urinary Glc4 has been studied as a biomarker across liver GSDs (PMID 41101290), but it is not specific to FBS.

**Suggested GO terms**
- GO:1904659 (D-glucose transmembrane transport)
- GO:0015757 (galactose transmembrane transport)
- GO:0015755 (fructose transmembrane transport)
- GO:0098708 (D-glucose import across plasma membrane)
- GO:0042593 (glucose homeostasis)
- GO:0005977 (glycogen metabolic process)
- GO:0005980 (glycogen catabolic process)
- GO:0006094 (gluconeogenesis)
- GO:0035773 (insulin secretion involved in cellular response to glucose stimulus)
- GO:0035623 (renal D-glucose absorption)
- GO:0070837 (dehydroascorbic acid transport)

**Suggested CL terms**
- CL:0000182 (hepatocyte)
- CL:0002306 (epithelial cell of proximal tubule)
- CL:0000169 (type B pancreatic cell)
- CL:0019033 (enterocyte)
- CL:0002085 (tanycyte), relevant to central glucose sensing in mouse studies (inferred relevance)

**Suggested CHEBI terms**
- CHEBI:17634 (D-glucose)
- CHEBI:12936 (D-galactose)
- CHEBI:15824 (D-fructose)
- CHEBI:28087 (glycogen)
- CHEBI:26020 (phosphate)
- CHEBI:17544 (hydrogencarbonate)
- CHEBI:17242 (dehydroascorbic acid)
- CHEBI:5417 (glucosamine)

---

## 7. Anatomical Structures Affected

**Organs**
- Primary: UBERON:0002107 (liver); UBERON:0002113 (kidney), specifically UBERON:0001287 (proximal convoluted tubule); UBERON:0000006 (islet of Langerhans) within UBERON:0001264 (pancreas); UBERON:0002108 (small intestine) / UBERON:0001277 (intestinal epithelium)
- Secondary: UBERON:0002481 (bone tissue), through rickets and osteopenia
- Possible: UBERON:0001898 (hypothalamus), evidence from mice only (PMID 16567520)

**Body systems.** Hepatic/digestive, renal/urinary, endocrine (pancreas), and skeletal.

**Cells.** Listed in Section 6.

**Subcellular compartments**
- GO:0005886 (plasma membrane)
- GO:0016323 (basolateral plasma membrane) in hepatocytes, enterocytes and proximal tubule cells
- GO:0016324 (apical plasma membrane), relevant to the trafficking model in intestine (PMID 12512027)
- Glycogen accumulates in the cytoplasm (PMID 37910600)

**Laterality.** Organ involvement is bilateral and symmetric (both kidneys) and systemic.

---

## 8. Temporal Development

**Onset**
- Neonatal or infancy onset, per Orphanet age-of-onset annotations (shown in search results summarising ORPHA:2088).
- Neonatal presentations include transient neonatal diabetes and a positive galactosaemia newborn screen (PMIDs 22660720, 15243984).
- Typical presentation is in infancy with hepatomegaly, failure to thrive and rickets (PMID 38365697).
- Onset is insidious and chronic. *"Early diagnosis of FBS is difficult due to the heterogeneity of initial symptoms."* (PMID 38365697). Two infants were first misdiagnosed with transient neonatal diabetes.

**Progression and course**
- Lifelong and chronic. The original patient was followed *"over more than 50 years"* (PMID 9809815).
- Neonatal diabetes usually resolves before 18 months (PMID 22696037).
- Over childhood and adolescence, growth failure and bone disease dominate.
- In adulthood, tubulopathy persists. Some patients develop CKD or nephrocalcinosis (PMID 38847860). Adults have also needed dialysis (PMID 21739588; title only).
- No formal staging system exists.

**Remission.** No spontaneous remission of the tubulopathy has been reported. Treatment brings partial improvement (Section 12).

**Critical periods**
- Early childhood is the best window for nutritional and SGLT2-inhibitor intervention. With empagliflozin, supplements *"could be completely discontinued in the three children"*, while adult responses were less marked (PMID 38802119). Growth benefit depends on intensive nutrition early on (PMID 31816104).
- Pregnancy is a high-risk period (PMIDs 39734506, 41019314).

---

## 9. Inheritance and Population

**Inheritance and penetrance**
- Autosomal recessive (HP:0000007 (Autosomal recessive inheritance)). Parents are heterozygous carriers (PMID 9354798).
- Penetrance appears complete for biallelic null variants.
- Expressivity varies and depends on genotype (PMIDs 34828390, 22214819, 38365697).
- No anticipation or germline mosaicism has been reported in retrieved sources.

**Epidemiology**
- No population prevalence or incidence figure was retrieved. The Orphanet epidemiology page was blocked.
- Case counts grew from 82 in 1998 (PMID 9809815), to 109 in 2002 (PMID 11810292), to about 144 by 2020 (PMID 32877990). One diagnostic lab alone has confirmed 93 diagnoses (PMID 34828390).
- Underdiagnosis is likely: *"Many cases are likely missed because of variable presentation and lack of public and professionals' awareness."* (PMID 33292488).

**Consanguinity and founder effects**
- 70% consanguinity in the Sudanese cohort (PMID 33292488).
- Cohorts or case series come from Palestine (PMID 39548873), China (PMID 38365697), India (PMIDs 36324017, 24912437), Pakistan (PMID 31473689), Turkey (PMIDs 33492455, 42090597), Uganda (PMID 32993803) and Qatar (PMID 31441606).
- Most patients are homozygous, consistent with consanguinity, but no single prevalent mutation has been found worldwide (PMID 11810292). Population-specific founder variants were not established in retrieved abstracts.

**Carrier frequency and sex ratio.** Not retrieved (gnomAD blocked). As expected for an autosomal recessive disease, both sexes are affected.

---

## 10. Diagnostics

**Laboratory tests**
- Urinalysis: glucosuria, generalised aminoaciduria, phosphaturia, proteinuria (including tubular markers such as α1-microglobulin and NAG), ketonuria, hypercalciuria (PMIDs 38365697, 38802119)
- Blood: fasting glucose and postprandial glucose/galactose, often with continuous glucose monitoring (PMID 39734506); phosphate; bicarbonate/blood gas; potassium; lipids (hypertriglyceridaemia, PMID 39548873); liver enzymes
- Newborn galactosaemia screening may be positive (PMID 15243984)

**Imaging**
- Ultrasound for hepatomegaly, nephromegaly and nephrocalcinosis (PMID 38847860)
- Skeletal X-rays for rickets

**Biopsy.** Liver biopsy shows glycogen accumulation (PMID 32877990). Genetic testing now usually replaces it. Accurate genetic diagnosis allowed one patient referred for liver transplant to avoid surgery (PMID 24912437).

**Genetic testing**
- Recommended first-line test: sequencing of SLC2A2, alone or within a GSD, tubulopathy, neonatal diabetes or rickets panel.
- Exome sequencing is also effective (PMIDs 33505429, 38454379; titles).
- I did not retrieve GTR panel listings.
- Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.

**Differential diagnosis**
- Other hepatic glycogen storage diseases (types I, III, VI, IX)
- Galactosaemia
- Cystinosis and other causes of renal Fanconi syndrome
- HNF4A p.Arg85Trp phenocopy (PMID 33251707)
- Other monogenic neonatal diabetes (PMID 22660720)
- Other causes of hypophosphataemic rickets / proximal RTA (PMID 37434360)

**Screening.** There is no FBS-specific newborn screen. It can be detected incidentally through galactose screening (PMID 15243984). Cascade carrier testing and prenatal testing are possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival.** No formal survival statistics were found. Survival into adulthood is documented: the original patient lived more than 50 years (PMID 9809815), and affected women have had successful pregnancies (PMIDs 21271664, 39734506, 41019314). *"Despite FBS generally carrying a favorable prognosis, timely diagnosis remains crucial to prevent severe complications."* (PMID 39548873).
- **Morbidity.** Severe short stature, rickets and fractures, CKD and nephrocalcinosis (PMID 38847860), and rare hepatocellular carcinoma: *"Hepatocellular carcinoma should be considered as a possible complication of Fanconi-Bickel syndrome."* (PMID 28382841).
- **Fertility and pregnancy.** Successful pregnancies have been reported. Pena & Charrow: *"She became pregnant at 31 years of age, had gestational diabetes treated with diet, and delivered a healthy boy."* (PMID 21271664).
- **Prognostic factors.**
  - Genotype: missense or residual-activity variants are milder (PMIDs 30950137, 34828390, 38365697).
  - Early and intensive treatment improves growth (PMIDs 31816104, 38365697).
- **Quality-of-life instruments.** No data retrieved.

---

## 12. Treatment

**Standard symptomatic care.** *"No specific therapy is available for FBS patients."* and *"Symptomatic treatment is directed towards a stabilization of glucose homeostasis"* (PMID 11949937). Care has these components:

- **Dietary management**
  - Frequent meals, restriction of galactose/glucose loads, uncooked cornstarch. NCIT:C15447 (Dietary Intervention); CHEBI:28017 (starch).
  - Nocturnal enteral nutrition improved growth: *"Growth retardation improved drastically in all five patients treated by intensive nutritional intervention"*, whereas *"The four severely affected patients who were treated with uncooked cornstarch alone did not catch up growth."* (PMID 31816104).
- **Electrolyte and alkali replacement:** phosphate (NCIT:C29288 (Potassium Phosphate/Sodium Phosphate)), sodium bicarbonate (NCIT:C29457 (Sodium Bicarbonate)) or potassium citrate (NCIT:C29372 (Potassium Citrate)), plus L-carnitine. *"All patients received electrolytes and l-carnitine supplementation to compensate for the tubulopathy."* (PMID 31816104).
- **Active vitamin D:** calcitriol (NCIT:C330 (Calcitriol); CHEBI:17823 (calcitriol)) or alfacalcidol (PMID 38802119); NCIT:C941 (D Vitamin).
- **Growth:** mean height SDS rose from −4.1 to −3.5 with regular treatment (p = 0.02) (PMID 38365697). Growth hormone deficiency has been reported in one case (PMID 34728514; title only).

**Repurposed SGLT2 inhibitors** (off-label; experimental evidence)
- *Empagliflozin, Overduin et al. 2024* (PMID 38802119): 7 patients from 5 families. Markers of tubular injury improved in all patients. Supplements were stopped in all three children; adult responses were variable. *"Empagliflozin was well-tolerated and no symptomatic hypoglycemia was observed."*
- *Empagliflozin, Babazade-Aghakishili et al. 2026* (PMID 42975668): 3 patients. *"During 12-month follow-up, phosphate and alkali treatment were discontinued in two cases"*.
- *Dapagliflozin, Trepiccione et al. 2023* (PMID 37910600): mouse model plus one patient. *"in a patient with FBS, dapagliflozin was safe"*, and the study *"provides proof of concept for dapagliflozin as a potentially suitable therapy for FBS."*

**Other interventions**
- Liver transplantation (NCIT:C15271 (Liver Transplantation)): no FBS-specific use found. A correct diagnosis avoided transplant in one patient (PMID 24912437).
- No gene therapy, cell therapy or RNA therapy exists or is in trials. ClinicalTrials.gov could not be searched (blocked), so I cannot confirm whether there are no NCT entries.
- Caesarean delivery is recommended in women with FBS and rickets because of pelvic fracture risk (PMID 35846393).
- Dysglycaemia in pregnancy has been managed with CGM-guided diet and cornstarch, *"which obviated the need for insulin therapy, which carries amplified risk in FBS"* (PMID 39734506).

**Pharmacogenomics.** SLC2A2 rs8192675 is associated with metformin response in type 2 diabetes (PMID 27500523). It has no established relevance to FBS treatment.

---

## 13. Prevention

- **Primary prevention.** No primary prevention exists apart from reproductive options: genetic counselling (NCIT:C15240 (Genetic Counseling)), carrier testing in consanguineous families, and prenatal or preimplantation diagnosis once familial variants are known (NCIT:C15709 (Genetic Testing)). No FBS-specific guidelines were retrieved.
- **Secondary prevention.** Early diagnosis through recognition of neonatal diabetes, a positive galactosaemia screen or unexplained rickets with hepatomegaly; then genetic confirmation (PMIDs 15243984, 22660720, 38365697).
- **Tertiary prevention.**
  - Avoid fasting.
  - Monitor kidney function and screen for nephrocalcinosis: *"Screening for nephrocalcinosis may be warranted in pediatric patients with FBS"* (PMID 38847860).
  - Monitor bone health and lipids.
  - Consider hepatocellular carcinoma surveillance (PMID 28382841).
- **Vaccination and public-health measures.** Not applicable.

---

## 14. Other Species / Natural Disease

**Cattle (Bos taurus).** I did not look up the NCBITaxon ID.
- A frameshift indel in bovine SLC2A2, c.771_778delTTGAAAAGinsCATC (rs379675307), underlies the recessive Fleckvieh haplotype FH2, which compromises calf survival. Pausch et al. 2015 (BMC Genomics; [PMC4403906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4403906)) reported this as cited in search results.
- OMIA lists the disorder as Fanconi syndrome OMIA:000366-9913 ([OMIA](https://omia.org/OMIA000366/9913/)).
- In Original Braunvieh, a calf homozygous for the FH2 frameshift showed *"stunted growth, polyuria and polydipsia, as well as poor claw horn and coat quality"*, but *"Glycogen accumulation was not evident in any organ."* (Joller et al. 2018; PMID 29509141).
- Veterinary relevance: breeding management uses a direct gene test.

**Orthologues.** Mouse Slc2a2 (NCBI Gene 20526; NCBITaxon:10090 (Mus musculus)); rat Slc2a2 (NCBI Gene 25351; NCBITaxon:10116 (Rattus norvegicus)).

**Zoonotic potential.** None (genetic disease).

---

## 15. Model Organisms

| Model | Description | Recapitulation | Source |
|---|---|---|---|
| Global Glut2−/− mouse | Germline knockout | "hyperglycaemic and relatively hypo-insulinaemic"; raised glucagon, FFA and β-hydroxybutyrate; inverted α:β-cell ratio. Mice die early | PMID 9354799 |
| RIPGLUT1 or GLUT2 × Glut2−/− (β-cell rescue) | Transgenic re-expression of GLUT1 or GLUT2 in β-cells | "rescues GLUT2-null mice from early death". Rescued mice show "fasted hypoglycemia, glycosuria" (FBS-like hepatorenal features). Islet α:β ratio not corrected | PMID 10823833 |
| tgGlut2−/− mouse (renal) | Same rescue line | Phosphaturia mechanism: reduced Npt2c in proximal tubule | PMID 22865906 |
| Glut2-null mice (feeding) | Same rescue line | Increased food intake, showing a central glucose-sensing role | PMID 16567520 |
| GLUT2Pax8Cre+ mouse | Kidney-specific Slc2a2 ablation (Pax8-Cre inferred from the name) | "time-dependent glycogen accumulation in proximal tubule cells"; renal Fanconi phenotype; responds to dapagliflozin | PMID 37910600 |
| HK-2 cells with SLC2A2 ablation | Human proximal tubule cell line | Used for in vitro mechanism work | PMID 37910600 |
| Patient iPSC lines | Derived from patients with FBS, including one with neonatal diabetes | Disease modelling, e.g. β-cell differentiation | PMIDs 32146263, 34171785 (titles) |
| Heterologous expression assays | 17 FBS variants tested | Transport function and variant interpretation | PMID 30950137 |
| Cattle (FH2) | Natural disease | Growth failure and renal dysfunction; glycogen storage variable | PMID 29509141 |

**Limitations of the models**
- The global knockout dies early from diabetes, which hides the chronic hepatorenal phenotype seen in humans. β-cell rescue lines are needed to study it (PMID 10823833).
- Bovine disease may lack glycogen storage (PMID 29509141).
- No zebrafish, Drosophila or C. elegans FBS models were found.
- MGI and IMPC resources could not be retrieved.

---

### Key sources

All of the following were retrieved through NCBI E-utilities abstracts or the listed web pages.

**Core genetics and reviews**
- PMID 9354798: Santer 1997 Nat Genet
- PMID 11810292: Santer 2002 Hum Genet
- PMID 9809815: Santer 1998 Eur J Pediatr
- PMID 11949937: Santer 2002 Curr Mol Med
- PMID 32877990: Sharari 2020 IJMS
- PMID 36140215: Sharari 2022 Biomedicines
- PMID 34828390: Grünert 2021 Genes
- PMID 22214819: Grünert 2012 MGM
- PMID 30950137: Enogieru 2019 Hum Mutat
- PMID 22660720: Sansbury 2012 Diabetologia
- PMID 22696037: van de Bunt 2012 Diabetologia comment

**Cohorts and clinical reports**
- PMID 38365697: Du 2024 OJRD
- PMID 33292488: Musa 2020 IJPE
- PMID 39548873: Hodrob 2025 Clin Genet
- PMID 15243984: Peduto 2004 JIMD
- PMID 12512027: Santer 2003 Gastroenterology
- PMID 28382841: Pogoriler 2018 (HCC)
- PMID 38847860: Baqai 2024 (CKD)
- PMID 33251707: Sheppard 2021 (HNF4A phenocopy)
- PMID 24912437: Kehar 2014

**Treatment**
- PMID 31816104: Pennisi 2020 JIMD
- PMID 38802119: Overduin 2024 JIMD
- PMID 42975668: Babazade-Aghakishili 2026
- PMID 37910600: Trepiccione 2023 Sci Transl Med

**Pregnancy and anaesthesia**
- PMIDs 21271664, 39734506, 41019314, 35846393

**Models**
- PMIDs 9354799, 10823833, 22865906, 16567520, 29509141

**Pharmacogenetics**
- PMID 27500523: Zhou 2016

**Web resources**
- [MedGen C3495427](https://www.ncbi.nlm.nih.gov/medgen/C3495427)
- [MeSH](https://www.ncbi.nlm.nih.gov/mesh/?term=Fanconi-Bickel)
- [KEGG H01947](https://www.kegg.jp/entry/H01947)
- [OMIA 000366-9913](https://omia.org/OMIA000366/9913/)
- [Sharari 2020 (PMC7504390)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7504390)
- [Du 2024 (PMC10874070)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10874070/)
- Ontology IDs from the [EBI OLS4 API](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 48 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 45 |
| On topic | 34 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38365697` *(abstract only)*: "Renal proximal tubular disorders were observed in all 11 patients"
  - closest text in source: "BACKGROUND: Fanconi-Bickel syndrome (FBS) is a rare autosomal recessive disorder characterized by impaired glucose and galactose utilization as well as proximal renal tubular dysfunction"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 85 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 74 |
| Terms named correctly | 73 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009216` (3 mentions) - the report calls it "if available", "glycogen storage disease due to GLUT2 deficiency"; MONDO calls it **glycogen storage disease due to GLUT2 deficiency**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0009216` - called "if available", "glycogen storage disease due to GLUT2 deficiency"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:227810` (2 mentions)
- `ORPHA:2088` (3 mentions), reported as "Orphanet"
- `OMIA:000366` (1 mention)
