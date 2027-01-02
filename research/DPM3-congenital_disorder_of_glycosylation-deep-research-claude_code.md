---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T03:48:31.278947'
end_time: '2026-12-31T03:54:56.126004'
duration_seconds: 384.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DPM3-congenital disorder of glycosylation
  mondo_id: MONDO:0013049
  category: Mendelian
  causal_genes: DPM3
  omim_id: OMIM:612937
  synonyms: CDG syndrome type Io; CDG-Io; CDG1O; DPM3-CDG; carbohydrate deficient
    glycoprotein syndrome type Io; congenital disorder of glycosylation type 1o; congenital
    disorder of glycosylation type Io; muscular dystrophy-dystroglycanopathy (limb-girdle),
    type C, 15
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
  web_search_requests: 14
  num_turns: 23
  total_cost_usd: 1.2018632599999999
  session_id: c3812772-df25-40fb-933e-87ec22d58705
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 102
  retrieval_calls: 100
  assistant_text_blocks: 8
citation_count: 16
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 2
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:19576565
  - PMID:30931530
  relevance_assessed: 14
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 50
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - ORPHA:263494
  - MGI:1915813
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DPM3-congenital disorder of glycosylation
- **MONDO ID:** MONDO:0013049 (if available)
- **Causal gene(s):** DPM3
- **OMIM:** OMIM:612937
- **Synonyms:** CDG syndrome type Io; CDG-Io; CDG1O; DPM3-CDG; carbohydrate deficient glycoprotein syndrome type Io; congenital disorder of glycosylation type 1o; congenital disorder of glycosylation type Io; muscular dystrophy-dystroglycanopathy (limb-girdle), type C, 15
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DPM3-congenital disorder of glycosylation** covering all of the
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

I'm reading the OMIM and Nagy 2022 full texts to check variant and clinical details.

I'll run the exact-match OLS4 search for each HP term first, then the other ontologies, then the HGNC lookup.

HP results are in for 14 of 19 terms. Five need a retry without `exact=true` (creatine kinase, isoelectric focusing, transaminase, hypomyelination, congenital muscular dystrophy). Next are the GO, CL, UBERON and CHEBI queries.

The CL, UBERON, CHEBI and most GO lookups matched exactly. Four GO and UBERON queries need non-exact retries. Next are those retries plus the MONDO and NCIT queries.

I'm waiting on the ontology lookups. Meanwhile I'm checking MedGen and Reactome identifiers.

The NCIT, MONDO and remaining HP and GO retries are done. The last ontology is NCBITaxon, followed by the HGNC lookup.

All queries were run against the OLS4 search API. HP, GO, CL, UBERON, CHEBI, MONDO, NCIT and NCBITaxon are reported below. Each query used `exact=true` first, and I retried without it only where no hit had the queried label.

**HP**
- Dilated cardiomyopathy -> HP:0001644 (Dilated cardiomyopathy)
- Limb-girdle muscle weakness -> HP:0003325 (Limb-girdle muscle weakness)
- Elevated circulating creatine kinase concentration -> not found. Closest non-exact hit: HP:0003236 (Elevated circulating creatine kinase activity)
- Calf muscle pseudohypertrophy -> HP:0003707 (Calf muscle pseudohypertrophy)
- Waddling gait -> HP:0002515 (Waddling gait)
- Seizure -> HP:0001250 (Seizure)
- Microcephaly -> HP:0000252 (Microcephaly)
- Global developmental delay -> HP:0001263 (Global developmental delay)
- Intellectual disability -> HP:0001249 (Intellectual disability)
- Abnormal cerebral white matter morphology -> HP:0002500 (Abnormal cerebral white matter morphology)
- Proximal muscle weakness -> HP:0003701 (Proximal muscle weakness)
- Myopathy -> HP:0003198 (Myopathy)
- Abnormal isoelectric focusing of serum transferrin, consistent with CDG type I -> not found. Closest hit: HP:0003642 (Type I transferrin isoform profile), which has the synonym "Abnormal isoelectric focusing of serum transferrin, type I pattern"
- Stroke-like episode -> HP:0002401 (Stroke-like episode)
- Elevated hepatic transaminase -> not found. Closest hit: HP:0002910 (Elevated circulating hepatic transaminase concentration)
- Hypomyelination -> not found. The exact=true search returned HP:0003429 (CNS hypomyelination), which is not a label match. The non-exact closest hit is HP:0006808 (Cerebral hypomyelination)
- Autosomal recessive inheritance -> HP:0000007 (Autosomal recessive inheritance)
- Congenital muscular dystrophy -> not found by label. The search returned HP:0003560 (Muscular dystrophy), which has the narrow synonym "Congenital muscular dystrophy"
- Muscular dystrophy -> HP:0003560 (Muscular dystrophy)

**GO**
- dolichol-phosphate-mannose synthase complex -> GO:0033185 (dolichol-phosphate-mannose synthase complex)
- dolichol metabolic process -> not found (exact and non-exact searches returned only obsolete or no hits)
- protein O-linked mannosylation -> not found by label. Closest hit: GO:0035269 (protein O-linked glycosylation via mannose), which has the related synonym "protein O-linked mannosylation"
- protein N-linked glycosylation -> GO:0006487 (protein N-linked glycosylation)
- GPI anchor biosynthetic process -> GO:0006506 (GPI anchor biosynthetic process)
- endoplasmic reticulum membrane -> GO:0005789 (endoplasmic reticulum membrane)
- protein C-linked glycosylation via 2'-alpha-mannosyl-L-tryptophan -> not found (exact and non-exact searches returned no hits)
- C-mannosylation -> not found (exact search returned no hits)

**CL**
- skeletal muscle fiber -> CL:0008002 (skeletal muscle fiber)
- cardiac muscle cell -> CL:0000746 (cardiac muscle cell)
- fibroblast -> CL:0000057 (fibroblast)
- neuron -> CL:0000540 (neuron)

**UBERON**
- skeletal muscle tissue -> UBERON:0001134 (skeletal muscle tissue)
- heart -> UBERON:0000948 (heart)
- brain -> UBERON:0000955 (brain)
- cerebral white matter -> not found by label. The exact=true hit is UBERON:0002437 (cerebral hemisphere white matter), which has the exact synonym "cerebral white matter"

**CHEBI**
- dolichyl D-mannosyl phosphate -> CHEBI:15809 (dolichyl D-mannosyl phosphate)
- GDP-alpha-D-mannose -> CHEBI:15820 (GDP-alpha-D-mannose)
- D-mannose -> CHEBI:16024 (D-mannose)

**MONDO**
- DPM3-congenital disorder of glycosylation -> MONDO:0013049 (DPM3-congenital disorder of glycosylation)
- MONDO:0013049 check: the label is confirmed by the query above. A direct search on the ID "MONDO:0013049" returned no hits, so the ID was not checked that way.
- congenital disorder of glycosylation -> MONDO:0015286 (congenital disorder of glycosylation)
- dystroglycanopathy -> not found by label. The exact=true hit is MONDO:0018282 (neuromuscular disease caused by qualitative or quantitative defects of alpha-dystroglycan), which has the exact synonym "dystroglycanopathy"

**NCIT**
- Physical Therapy -> NCIT:C15302 (Physical Therapy)
- Genetic Counseling -> NCIT:C15240 (Genetic Counseling)
- Cardiac Transplantation -> NCIT:C15246 (Heart Transplantation). "Cardiac Transplantation" is an exact synonym.
- Angiotensin-Converting Enzyme Inhibitor -> NCIT:C247 (ACE Inhibitor). The query is an exact synonym.
- Beta-Adrenergic Antagonist -> NCIT:C29576 (Beta-Adrenergic Antagonist)
- Anticonvulsant -> NCIT:C264 (Anticonvulsant Agent). "anticonvulsant" is an exact synonym (lowercase).
- Implantable Cardioverter-Defibrillator -> NCIT:C93238 (Implantable Cardioverter-Defibrillator)

**NCBITaxon**
- Homo sapiens -> NCBITaxon:9606 (Homo sapiens)
- Mus musculus -> NCBITaxon:10090 (Mus musculus)
- Danio rerio -> NCBITaxon:7955 (Danio rerio)
- Saccharomyces cerevisiae -> NCBITaxon:4932 (Saccharomyces cerevisiae)
- Schizosaccharomyces pombe -> NCBITaxon:4896 (Schizosaccharomyces pombe)
- Caenorhabditis elegans -> NCBITaxon:6239 (Caenorhabditis elegans)
- Cricetulus griseus -> NCBITaxon:10029 (Cricetulus griseus)

**HGNC: DPM3**
- The REST endpoint returned XML, not JSON. I could not set the Accept header with this tool.
- hgnc_id: HGNC:3007
- NCBI gene id (entrez_id): 54344
- Ensembl gene id: ENSG00000179085
- Location: 1q22
- Symbol and name: DPM3, "dolichyl-phosphate mannosyltransferase subunit 3, regulatory"

URLs read: `https://www.ebi.ac.uk/ols4/api/search?q=<encoded term>&ontology=<hp|go|cl|uberon|chebi|mondo|ncit|ncbitaxon>&exact=true&rows=3`, with the retries using the same URL without `exact=true`, plus `https://rest.genenames.org/fetch/symbol/DPM3`.

**DPM3-congenital disorder of glycosylation (MONDO:0013049): research report for the knowledge-base entry**

**Scope and limitations.** This report covers the disease with MONDO ID MONDO:0013049 (DPM3-congenital disorder of glycosylation) and OMIM 612937, caused by biallelic variants in **DPM3** (HGNC:3007; NCBI Gene 54344; Ensembl ENSG00000179085; 1q22). DPM3 is the regulatory subunit of dolichol-phosphate-mannose (Dol-P-Man) synthase. OMIM now names #612937 "Muscular dystrophy-dystroglycanopathy (limb-girdle), type C, 15" (MDDGC15). It also lists a second DPM3 phenotype, "?Muscular dystrophy-dystroglycanopathy (congenital with impaired intellectual development), type B, 15" (MDDGB15, #618992). This report treats the whole DPM3 spectrum as one disease and says which subtype each finding belongs to.

Two limits on the sources:
- PubMed pages could not be fetched directly (they returned a cookie wall). PMIDs therefore come from the OMIM reference list, PMC full text and bibliographic indexes, not from PubMed itself.
- I could not retrieve the full text of van Tol et al. 2019 (PMID 30931530), so only its abstract-level content appears here.

Only about 10 patients with DPM3 disease have been published. Every statement below rests on case-level human data unless marked otherwise.

---

## 1. Disease information

**Overview.** DPM3-CDG is an ultra-rare autosomal recessive type I congenital disorder of glycosylation. The Dol-P-Man synthase complex supplies mannose for N-glycosylation, O-mannosylation, C-mannosylation and GPI-anchor synthesis. In DPM3-CDG this complex is defective, and the result is a dystroglycanopathy.
- The first patient was a Greek woman. She had mild limb-girdle muscular dystrophy, dilated cardiomyopathy, a stroke-like episode and a type I transferrin pattern ([Lefeber et al. 2009, PMID 19576565, PMC2706967](https://pmc.ncbi.nlm.nih.gov/articles/PMC2706967)).
- The authors concluded that the defect "bridges the congenital disorders of glycosylation with the dystroglycanopathies" (title, PMID 19576565).
- Reactome describes it as "a multisystem disorder caused by a defect in glycoprotein biosynthesis and characterized by under-glycosylated serum glycoproteins" ([Reactome R-HSA-4719360](https://reactome.org/content/detail/R-HSA-4719360)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013049 (DPM3-congenital disorder of glycosylation), confirmed in OLS |
| Parent concepts | MONDO:0015286 (congenital disorder of glycosylation); MONDO:0018282 (neuromuscular disease caused by qualitative or quantitative defects of alpha-dystroglycan), whose synonym is "dystroglycanopathy" |
| OMIM | #612937 (MDDGC15); related #618992 (MDDGB15); gene *605951 ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/605951)) |
| Orphanet | ORPHA:263494, taken from PhenoDis, which mirrors Orphanet ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/3321)); not checked on orpha.net |
| ICD-10 | E77.8, per PhenoDis/Orphanet |
| Reactome | R-HSA-4719360 (Defective DPM3 causes DPM3-CDG); R-HSA-4719354 (defective reaction) |
| ICD-11, MeSH | Not retrieved |

**Synonyms:** CDG-Io; CDG1O; congenital disorder of glycosylation type Io/1o; DPM3-CDG; MDDGC15; muscular dystrophy-dystroglycanopathy (limb-girdle), type C, 15. NORD lists the same names ([NORD](https://rarediseases.org/mondo-disease/dpm3-congenital-disorder-of-glycosylation/)).

**Source of the data.** All knowledge comes from individual published case reports and small case series. There are no registries or EHR cohorts.

## 2. Etiology

- **Causal factor:** biallelic germline loss-of-function variants in DPM3. These variants reduce the stability or membrane tethering of DPM1, the catalytic subunit, and so reduce Dol-P-Man synthesis (PMID 19576565; [Ashida et al. 2006, PMID 16280320](https://en.wikipedia.org/wiki/DPM3)).
- **Genetic risk factors:** being homozygous or compound heterozygous for a pathogenic DPM3 variant (Section 4). Consanguinity is common in families with homozygous variants: 2 of the 4 families in Nagy et al. 2022 were consanguineous ([PMID 35932216, PMC9633384](https://pmc.ncbi.nlm.nih.gov/articles/PMC9633384)).
- **Environmental risk factors, protective factors, gene–environment interactions:** none reported. Not applicable to a monogenic recessive disease based on the literature retrieved.
- **Modifier genes:** none reported.

## 3. Phenotypes

The phenotype is a spectrum.
- **Limb-girdle MDDGC15 (adult or childhood onset):** Lefeber 2009; [Van den Bergh 2017, PMID 28803818](https://link.springer.com/10.1186/s13395-018-0170-1); [Svahn 2019, PMID 31266720](https://pubmed.ncbi.nlm.nih.gov/31266720/).
- **Congenital or early-childhood muscle–brain disease (MDDGB15 type):** [Fu 2019, PMID 31469168](https://pubmed.ncbi.nlm.nih.gov/31469168/); Nagy 2022, PMID 35932216.

Approximate counts over the roughly 10 published patients are in the table below (the case tallies are my own). Note the uncertainty about the Tyr74Cys families in Section 4: Nagy et al. found no N-glycosylation defect.

| Phenotype | HPO | Frequency, onset and course | Evidence |
|---|---|---|---|
| Muscular dystrophy / myopathy | HP:0003560 (Muscular dystrophy); HP:0003198 (Myopathy) | About 10/10. Onset ranges from infancy to age 42; slowly progressive | All series |
| Limb-girdle / proximal weakness | HP:0003325 (Limb-girdle muscle weakness); HP:0003701 (Proximal muscle weakness) | LGMD cases 4/4. In the Van den Bergh patient, "isolated pelvic girdle weakness" began at 42 | PMIDs 19576565, 28803818, 31266720 |
| Waddling gait | HP:0002515 (Waddling gait) | Lefeber case, from childhood | PMID 19576565 |
| Calf pseudohypertrophy | HP:0003707 (Calf muscle pseudohypertrophy) | Lefeber case, at 27 years | PMID 19576565 |
| Elevated CK | HP:0003236 (Elevated circulating creatine kinase activity) | Nearly all with data. Lefeber case 1500–3000 IU/L (normal <280); Nagy cases up to about 1500 U/L | PMIDs 19576565, 35932216 |
| Dilated cardiomyopathy | HP:0001644 (Dilated cardiomyopathy) | About 5/10. Lefeber case at 20 years; both Svahn males "in their late teens"; 2 Nagy cases (mildly dilated LV at 2.5 years; cardiomyopathy in a man who died at 26). Absent in the Van den Bergh, Fu and three of the Nagy patients | PMIDs 19576565, 31266720, 35932216, 28803818 |
| Stroke-like episode | HP:0002401 (Stroke-like episode) | Lefeber case, at 21 years | PMID 19576565 |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | Lefeber case (ASAT 80, ALAT 98) | PMID 19576565 |
| Type I transferrin pattern | HP:0003642 (Type I transferrin isoform profile) | Lefeber case and both Svahn patients ("abnormal N-glycosylation profile suggestive of CDG-1"); not shown for Tyr74Cys | PMIDs 19576565, 31266720 |
| Global developmental delay / ID | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | MDDGB15-type patients (Fu; 5 Nagy cases), "ranging from mild to severe"; Lefeber case had low-normal IQ | PMIDs 31469168, 35932216 |
| Seizures | HP:0001250 (Seizure) | 6/6 brain-involved cases, including febrile/afebrile tonic, absence and generalized seizures | PMID 35932216 |
| Microcephaly | HP:0000252 (Microcephaly) | Nagy cohort | PMID 35932216 |
| White matter abnormalities / hypomyelination | HP:0002500 (Abnormal cerebral white matter morphology); HP:0006808 (Cerebral hypomyelination) | Fu and most Nagy cases: periventricular WMA, WM volume loss, hypomyelination | PMIDs 31469168, 35932216 |

**Quality of life.** No QoL instruments (EQ-5D, SF-36) have been used in DPM3-CDG. Clinically, the main burdens are:
- loss of mobility from progressive weakness;
- heart-failure risk from DCM, which caused the early death at 26 in Nagy family 3;
- epilepsy and intellectual disability in the brain-involved form;
- incontinence in one Nagy patient.

## 4. Genetic and molecular information

**Gene.** DPM3, "dolichyl-phosphate mannosyltransferase subunit 3, regulatory" (HGNC:3007). It encodes a 92-amino-acid ER membrane protein with 2 N-terminal transmembrane domains and a C-terminal coiled-coil. DPM3 binds DPM2 through its N-terminus and DPM1 through its C-terminus ([Maeda et al. 2000, PMID 10835346, PMC212771](https://pmc.ncbi.nlm.nih.gov/articles/PMC212771)). The abstract states: "The third subunit, DPM3, comprises 92 amino acids associated with DPM1 via its C-terminal domain and with DPM2 via its N-terminal portion."

**Reported pathogenic variants (all germline)**

| Variant (as published) | Zygosity | Patients | Evidence |
|---|---|---|---|
| c.254T>C, p.Leu85Ser (OMIM .0001; rs121908155) | Homozygous | 1 Greek female | Absent from 240 control alleles. CHO co-transfection showed reduced binding of DPM1 to DPM3(L85S). PMID 19576565 |
| p.Leu44Pro, c.131T>C per OMIM (.0002; rs778481307); c.131T>G as given in the Van den Bergh abstract summary (Leu→Pro needs T>C) | Homozygous | 1 female, onset at 42 | DPM synthase activity reduced by 50% in fibroblasts. PMID 28803818. The same variant appears in one MYO-SEQ patient ([Johnson et al. 2018, PMID 30060766](https://link.springer.com/10.1186/s13395-018-0170-1)) |
| p.Leu14Pro (c.41T>C) + deletion from at least intron 1 to the 3′ UTR | Compound heterozygous | 2 unrelated French males | OMIM considers L14P the same change as L44P under different transcript numbering. PMID 31266720 |
| p.Pro42Ala (.0003; rs745692004) + p.Leu85Ter (.0004) per OMIM; the Nagy paper gives Pro72Ala + Leu115Ter | Compound heterozygous | 1 Chinese girl, 8 years old (MDDGB15) | Decreased α-dystroglycan on immunoblot. PMID 31469168 |
| NM_018973.4:c.221A>G, p.(Tyr74Cys) | Homozygous | 5 patients in 4 families (Iranian Turkmen, Persian, Sri Lankan) | "Only seven carriers were observed in around 1.500.000 alleles". CADD 32; classified pathogenic under ACMG/AMP. Arose independently in 3 families. PMID 35932216 |

**Transcript numbering.** The amino-acid numbers above use at least two transcript isoforms that differ by 30 residues (L14P/L44P; P42A/P72A; L85X/L115X). Before importing variants, map each one to MANE NM_018973.4.

**ClinVar.** OMIM links RCV000004967, RCV000709623, RCV000855549, RCV001254824 and RCV000855545. I did not retrieve the current ClinVar classifications directly.

**Functional consequence.** All variants act through loss of function (reduced DPM synthase activity or DPM1 binding). The exception is Tyr74Cys, for which "Functional analysis did not reveal any alteration in the N‐glycosylation pathway" (PMID 35932216). Its mechanism is unresolved and may involve other DPM complex outputs such as O-mannosylation or GPI anchors.

**Not reported:** somatic origin, modifier genes, epigenetic mechanisms, and chromosomal abnormalities. The one exception is the intragenic or partial deletion in the Svahn patients.

## 5. Environmental information
No environmental, lifestyle or infectious factors have been reported. Not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic DPM3 loss-of-function variants (for example L85S in the coiled-coil domain) **lead to** a DPM3 that cannot tether or stabilize DPM1 at the ER membrane. This was shown in vitro in CHO cells (PMID 19576565; PMID 16280320).
2. Free DPM1 **is degraded** by the proteasome via the E3 ligase CHIP. "DPM1 was rapidly degraded by the proteasome in the absence of DPM3", shown in a CHO DPM3-null mutant (PMID 16280320).
3. Less active DPM synthase **results in** less synthesis of Dol-P-Man (CHEBI:15809, dolichyl D-mannosyl phosphate) from GDP-mannose (CHEBI:15820, GDP-alpha-D-mannose) and dolichol-phosphate. The defect is mild in patients: in the CHO DPM3-null line, microsomes showed "no detectable DPM synthase activity", while patient fibroblasts kept about 50% activity (PMID 28803818). Patient cells retain partial activity.
4. Low Dol-P-Man **branches** into several downstream defects:
   - 4a. Too few mannoses are added to lipid-linked oligosaccharides in the ER lumen. This **leads to** incomplete N-glycan site occupancy: a type I transferrin pattern (PMIDs 19576565, 31266720) and one N-glycan missing from β-dystroglycan in muscle (van Tol 2019, PMID 30931530).
   - 4b. Less mannose is available to POMT1/2 for O-mannosylation of α-dystroglycan. This **leads to** hypoglycosylated α-DG with "strongly reduced" IIH6 reactivity in patient muscle (PMIDs 19576565, 30931530) and about a 50% reduction in the Van den Bergh case (PMID 28803818). The POMT1/2 step is inferred from pathway knowledge; it was not measured directly in patients.
   - 4c. GPI-anchor synthesis and C-mannosylation are expected to be affected because they also use Dol-P-Man. This is shown in the CHO model: "CHO2.38 cells were negative for GPI-anchored proteins" (PMID 16280320). It has not been shown in patients.
5. Hypoglycosylated α-DG **loses binding** to laminin-211 and other extracellular-matrix ligands. This **disrupts** the dystrophin–glycoprotein complex link between the sarcolemma and the basement membrane. The step is inferred from the dystroglycanopathy literature; ligand binding was not tested in DPM3 patients.
6. Muscle fibres and cardiomyocytes become fragile and degenerate. This **results in** muscular dystrophy (elevated CK, myopathic biopsy) and dilated cardiomyopathy. A zebrafish dpm3 knockdown showed muscle disorganization with more apoptosis ([Marchese 2016, PMID 27291147](https://zfin.org/ZDB-PUB-160614-13)).
7. In the brain-involved form, α-DG hypoglycosylation in the CNS (and possibly GPI or N-glycan defects) **is inferred to cause** white-matter abnormalities, seizures, developmental delay and microcephaly (PMIDs 31469168, 35932216).

**Tissue specificity.** This is unexplained. van Tol et al. note that "the occurrence of tissue-restricted clinical symptoms in the various defects in DPM synthesis remains unexplained" (PMID 30931530). A plausible explanation is that muscle needs a high flux of Dol-P-Man for α-DG O-mannosylation; this is a hypothesis.

**Ontology terms**
- GO: GO:0033185 (dolichol-phosphate-mannose synthase complex); GO:0006487 (protein N-linked glycosylation); GO:0035269 (protein O-linked glycosylation via mannose); GO:0006506 (GPI anchor biosynthetic process); GO:0005789 (endoplasmic reticulum membrane)
- CL: CL:0008002 (skeletal muscle fiber); CL:0000746 (cardiac muscle cell); CL:0000540 (neuron); CL:0000057 (fibroblast), the diagnostic cell type

**Not available:** immune involvement, transcriptomics, proteomics, metabolomics, single-cell data and CRISPR screens have not been reported.

## 7. Anatomical structures affected
- **Primary organs:**
  - UBERON:0001134 (skeletal muscle tissue), proximal and pelvic-girdle muscles, and calves (pseudohypertrophy)
  - UBERON:0000948 (heart), myocardium (DCM)
  - UBERON:0000955 (brain), mainly UBERON:0002437 (cerebral hemisphere white matter)
- **Secondary:** liver (transaminase elevation, which may partly come from muscle) and the cerebrovascular system (stroke-like episode).
- **Subcellular:** the ER membrane (GO:0005789), where the DPM synthase complex sits. The sarcolemma and basement-membrane interface is where hypoglycosylated α-DG acts.
- **Laterality:** muscle involvement is bilateral and symmetric. The single stroke-like episode was right temporo-parietal (PMID 19576565).

## 8. Temporal development
- **Onset ranges from infancy to adulthood:**
  - congenital or infantile in the MDDGB15/Tyr74Cys form (seizures in infancy; Nagy cases aged 2–4 years);
  - childhood in the Lefeber patient (biopsy at 11 years) and one Svahn patient;
  - adulthood in the other Svahn patient and the Van den Bergh patient (age 42).
- **Course:** chronic and slowly progressive myopathy. DCM appears in the late teens or 20s. No remissions have been reported.
- **Critical periods:** adolescence and early adulthood for the onset of cardiomyopathy. Early childhood for epilepsy and development in the brain form.

## 9. Inheritance and population
- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance) (OMIM).
- **Prevalence:** unknown (below 1 in 1,000,000). About 10 patients are published. Nagy et al. counted only 21 patients with DPM1, DPM2 or DPM3 variants combined (PMID 35932216).
- **Penetrance and expressivity:** expressivity is highly variable. Examples are isolated mild LGMD at age 42 versus infantile epileptic encephalopathy, and DCM present or absent. Svahn et al. found the L14P variant in an unaffected heterozygous father, which fits recessive inheritance.
- **Anticipation and germline mosaicism:** not reported.
- **Founder effects:** p.Tyr74Cys recurred in Iranian (Turkmen and Persian) and Sri Lankan families. Two of the families came from the same Iranian village, but haplotypes indicate the variant arose independently in 3 families, meaning a mutational hotspot rather than a single founder (PMID 35932216).
- **Geography and ancestry:** Greek, Belgian, French, Chinese, Iranian and Sri Lankan patients.
- **Sex:** both sexes are affected (roughly 6 female and 4 male across reports).
- **Carrier frequency:** p.Tyr74Cys has about 7 carriers in about 1.5 million alleles. No gnomAD-specific figures were retrieved for the other variants.

## 10. Diagnostics
- **Biochemical:**
  - Serum transferrin isoelectric focusing or mass spectrometry shows a type I pattern. In the Lefeber case, disialo- and trisialotransferrin were increased and the mono/di-glycosylated ratio was 0.21 (normal <0.07) (PMID 19576565).
  - **Caveat:** the pattern may be mild or absent. The Tyr74Cys cases had no demonstrable N-glycosylation defect, so a normal transferrin result does not exclude DPM3 disease.
- **CK:** elevated.
- **Muscle biopsy:**
  - dystrophic or myopathic changes, sometimes fibre splitting;
  - reduced α-DG glycoepitope on IIH6 immunostaining or western blot (PMIDs 19576565, 28803818, 30931530, 31469168);
  - β-DG lacking one N-glycan (PMID 30931530).
- **Enzyme assay:** DPM synthase activity in fibroblasts, about 50% of normal in the L44P case (PMID 28803818). Lipid-linked oligosaccharide (LLO) analysis after 3H-mannose labelling was normal for Tyr74Cys (PMID 35932216).
- **Cardiac:** echocardiography and ECG surveillance for DCM.
- **Brain MRI:** periventricular white-matter abnormalities, hypomyelination, volume loss (PMID 35932216).
- **EEG:** when seizures are present.
- **Genetic testing:**
  - Exome sequencing (solo or trio) found the Tyr74Cys and L44P cases.
  - NGS LGMD, CMD or CDG gene panels found the Svahn and Fu cases. DPM3 is a small gene with 2 exons.
  - The Svahn patients carried a deletion, so copy-number analysis (exome CNV calling or MLPA/array) is needed when only one variant is found.
- **Differential diagnosis:**
  - other dystroglycanopathies (FKRP, FKTN, POMT1/2, POMGNT1, LARGE1, ISPD/CRPPA);
  - other Dol-P-Man pathway CDGs: DPM1-CDG, DPM2-CDG, DOLK-CDG (prominent DCM), MPDU1-CDG;
  - other LGMDs with cardiomyopathy (for example FKRP and sarcoglycanopathies).
  
  van Tol et al. suggested that patients with dilated cardiomyopathy be screened for DOLK and DPM3 deficiency (per search-result summary of PMID 30931530).
- **Screening:** no newborn screening exists. Carrier and cascade testing is possible within families.

## 11. Outcome and prognosis
- No survival data are available.
- Known outcomes:
  - The Lefeber patient was alive at 27 with mild weakness and DCM.
  - One Tyr74Cys patient died at 26 with cardiomyopathy.
  - The affected brother of the Sri Lankan proband died at 1 year 9 months with a more severe similar illness (PMID 35932216).
- **Main prognostic drivers:** cardiomyopathy (risk of heart failure or arrhythmia), refractory epilepsy and the severity of intellectual disability. The adult-onset limb-girdle form appears relatively mild ("isolated and mild limb girdle muscular dystrophy phenotype without cardiomyopathy", PMID 28803818).
- **Prognostic biomarkers:** none validated.

## 12. Treatment
No disease-specific therapy has been reported. **The supportive measures below are inferred from general dystroglycanopathy, DCM and epilepsy care; none was reported as tested in DPM3-CDG.**
- Cardiac management of DCM:
  - NCIT:C247 (ACE Inhibitor)
  - NCIT:C29576 (Beta-Adrenergic Antagonist)
  - NCIT:C93238 (Implantable Cardioverter-Defibrillator), as indicated
  - NCIT:C15246 (Heart Transplantation), for end-stage disease
- Seizure control: NCIT:C264 (Anticonvulsant Agent).
- Rehabilitation: NCIT:C15302 (Physical Therapy), plus occupational and speech or developmental therapy.
- Genetic counselling: NCIT:C15240 (Genetic Counseling).
- **Mannose supplementation:** D-mannose (CHEBI:16024) has not been reported in DPM3-CDG. Because the defect is downstream of GDP-mannose, benefit is not expected on theoretical grounds; this is my inference.
- **Gene or RNA therapy:** none.
- **Clinical trials:** none found for DPM3-CDG.
- **Pharmacogenomics:** not applicable.

## 13. Prevention
- No primary prevention is possible.
- Genetic counselling for autosomal recessive inheritance: 25% recurrence risk for carrier parents. Carrier testing of relatives, and prenatal or preimplantation diagnosis once the familial variants are known.
- Tertiary prevention:
  - regular cardiac surveillance (echo and ECG), given DCM onset in the late teens;
  - neurological follow-up, and monitoring for respiratory and orthopaedic complications.
  
  These are inferred from case courses; no DPM3-specific guideline exists.

## 14. Other species
- No naturally occurring DPM3 disease was found in animals. Not checked in OMIA.
- **Conservation:** human DPM3 shares 25% identity with C. elegans, 31% with S. pombe and 97% with rat Dpm3 (OMIM, citing PMID 10835346). Orthologs:
  - NCBITaxon:10090 (Mus musculus): Dpm3, NCBI Gene 68563, MGI:1915813
  - NCBITaxon:7955 (Danio rerio): dpm3, ZDB-GENE-040426-1782
  - NCBITaxon:6239 (Caenorhabditis elegans) and NCBITaxon:4896 (Schizosaccharomyces pombe): homologs
- No zoonotic relevance.

## 15. Model organisms

| Model | Description | Recapitulation | Source |
|---|---|---|---|
| Mouse, Dpm3 tm1.1(KOMP)Vlcg knockout (IMPC) | Homozygous null | Embryonic lethal (E9.5–E12.5), with complete-penetrance preweaning lethality. Heterozygotes show abnormal retina morphology. A complete null cannot model the hypomorphic human disease | [IMPC MGI:1915813](https://mousephenotype.org/data/genes/MGI:1915813) |
| Zebrafish dpm3 morphants (MO1, MO2) | Transient morpholino knockdown | Early death, muscle disorganization, low DPMS activity, more apoptosis, hypoglycosylated α-DG: a good match to the muscle phenotype. Morpholino artefacts are a limitation | PMID 27291147 ([ZFIN](https://zfin.org/ZDB-PUB-160614-13)) |
| CHO 2.38 cells, NCBITaxon:10029 (Cricetulus griseus) | DPM3-deficient mutant cell line | No DPM synthase activity, no GPI-anchored proteins, DPM1 degraded by the proteasome | PMID 16280320 |
| CHO co-transfection; patient fibroblasts | In vitro | L85S reduces DPM1 binding; patient fibroblasts have about 50% DPM synthase activity | PMIDs 19576565, 28803818 |

There are no knock-in (patient-variant) or conditional (muscle- or heart-specific) Dpm3 mice, and no iPSC models. This is the main gap in resources.

---

### Key references
- Maeda Y et al. EMBO J 2000;19:2475–82. PMID 10835346 — https://pmc.ncbi.nlm.nih.gov/articles/PMC212771
- Ashida H, Maeda Y, Kinoshita T. J Biol Chem 2006;281:896–904. PMID 16280320
- Lefeber DJ et al. Am J Hum Genet 2009;85:76–86. PMID 19576565 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2706967
- Marchese M et al. Biochem Biophys Res Commun 2016;477:137–43. PMID 27291147
- Van den Bergh PYK et al. Neuromuscul Disord 2017;27:1043–6. PMID 28803818
- Johnson K et al. Skelet Muscle 2018;8:23. PMID 30060766
- Svahn J et al. Neuromuscul Disord 2019;29:497–502. PMID 31266720 — https://pubmed.ncbi.nlm.nih.gov/31266720/
- van Tol W et al. J Inherit Metab Dis 2019;42:984–92. PMID 30931530 — https://onlinelibrary.wiley.com/doi/10.1002/jimd.12095
- Fu J et al. Clin Genet 2019;96:590–1. PMID 31469168
- Nagy S et al. Clin Genet 2022;102:530–6. PMID 35932216 — https://pmc.ncbi.nlm.nih.gov/articles/PMC9633384
- OMIM *605951 / #612937 / #618992; Reactome R-HSA-4719360; IMPC MGI:1915813; ZFIN ZDB-PUB-160614-13

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19576565`: "bridges the congenital disorders of glycosylation with the dystroglycanopathies"
  - closest text in source: "This mild Dol-P-Man biosynthesis defect due to DPM3 mutations is a cause for alpha-dystroglycanopathy, thereby bridging the congenital disorders of glycosylation with the dystroglycanopathies"
- `PMID:30931530` *(abstract only)*: "the occurrence of tissue-restricted clinical symptoms in the various defects in DPM synthesis remains unexplained"
  - closest text in source: "However, the occurrence of tissue-restricted clinical symptoms in the various defects in dolichol-phosphate-mannose (DPM) synthesis remains unexplained"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 52 |
| Terms named correctly | 50 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005789` (3 mentions) - the report calls it "endoplasmic reticulum membrane", "Subcellular:** the ER membrane"; GO calls it **endoplasmic reticulum membrane**, and lists "ER membrane" among its other names
- `CHEBI:16024` (2 mentions) - the report calls it "D-mannose", "Mannose supplementation:** D-mannose"; CHEBI calls it **D-mannose**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005789` - called "endoplasmic reticulum membrane", "Subcellular:** the ER membrane"
- `CHEBI:16024` - called "D-mannose", "Mannose supplementation:** D-mannose"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:263494` (1 mention)
- `MGI:1915813` (5 mentions)

52 of 55 terms resolved to a current term; the rest could not be looked up either way.