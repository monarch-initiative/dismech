---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:52:07.279454'
end_time: '2026-12-04T14:55:46.551984'
duration_seconds: 219.27
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Premature Ovarian Failure 2A
  mondo_id: MONDO:0010350
  category: Mendelian
  causal_genes: DIAPH2
  omim_id: OMIM:300511
  synonyms: premature ovarian failure 2A, X-linked dominant; premature ovarian failure
    type 2A; DIAPH2 primary ovarian failure; primary ovarian failure caused by mutation
    in DIAPH2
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
  web_search_requests: 19
  num_turns: 26
  total_cost_usd: 1.03677217
  session_id: 9c4538fd-4833-435e-bcf8-30764a2839bf
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 37
  retrieval_calls: 34
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC3537491
  - PMC:PMC4576880
  quotes_not_checkable: 3
  relevance_assessed: 20
  on_topic: 6
  off_topic: 3
  off_topic_references:
  - PMID:21397845
  - PMC:PMC3537491
  - PMC:PMC4576880
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  unresolvable_prefixes:
  - OMIM
  - MGI
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 2A
- **MONDO ID:** MONDO:0010350 (if available)
- **Causal gene(s):** DIAPH2
- **OMIM:** OMIM:300511
- **Synonyms:** premature ovarian failure 2A, X-linked dominant; premature ovarian failure type 2A; DIAPH2 primary ovarian failure; primary ovarian failure caused by mutation in DIAPH2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 2A** covering all of the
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

I'm checking the citations against PubMed's E-utilities now.

I've confirmed the core citations. Next I'm running a couple of final searches on how common POI is and on DIAPH2 screening studies, then I'll write the report.

**Interpretation and scope:** This report covers premature ovarian failure 2A (POF2A; MONDO:0010350; OMIM:300511), which is attributed to the *DIAPH2* gene at Xq21.33 (gene OMIM:300108). The whole entity rests on one family. A mother and daughter carried a balanced X;12 translocation whose breakpoint lay inside the last intron of *DIAPH2* (Bione et al. 1998, PMID 9497258). Curators now rate the gene–disease link as **limited/low**. Many sections of the template therefore have no disease-specific data, and I say so in each one. Where it helps, I give general primary ovarian insufficiency (POI) information and label it as such.

**Retrieval limits:** PubMed and PMC pages returned bot-challenge pages, and MGI pages were refused by the network proxy. Bibliographic data and abstract content came from search-engine snippets, Europe PMC metadata (paraphrased) and secondary databases. Quotes marked "(snippet)" are abstract phrases from search results, not text checked against the full article. Ontology IDs I did not retrieve in this session are marked **[ID to verify]**.

---

## 1. Disease Information

**Overview.** MONDO defines POF2A as "Any primary ovarian failure in which the cause of the disease is a mutation in the DIAPH2 gene" (MONDO via EBI OLS4, https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0010350&ontology=mondo). The founding report described "identification, in a family with POF, of a gene that is disrupted by a breakpoint. The gene is the human homologue of the Drosophila melanogaster diaphanous gene" (snippet; Bione et al., *Am J Hum Genet* 1998;62(3):533–541, PMID 9497258, doi:10.1086/301761; https://pmc.ncbi.nlm.nih.gov/articles/PMC1376955).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0010350 ("premature ovarian failure 2A") | OLS4 |
| OMIM (phenotype) | 300511 | LOVD Disease #02164 (https://databases.lovd.nl/shared/diseases/02164) |
| OMIM (gene) | 300108 (*DIAPH2*) | PanelApp, Wikipedia (https://en.wikipedia.org/wiki/DIAPH2) |
| LOVD | Disease #02164, X-linked dominant | LOVD |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved. The general POI MeSH heading "Primary Ovarian Insufficiency" applies **[ID to verify]**. | — |

**Synonyms.** MONDO lists these: premature ovarian failure 2A, X-linked dominant; premature ovarian failure type 2A; DIAPH2 primary ovarian failure; primary ovarian failure caused by mutation in DIAPH2; POF2A (related synonym) (OLS4).

**Data provenance.** All of this comes from aggregated, disease-level resources (OMIM, MONDO, PanelApp, GenCC) built on one published family. There are no EHR or cohort data.

## 2. Etiology

**Causal factor.** The proposed cause is a structural disruption of *DIAPH2* by a balanced X;12 translocation. The breakpoint is in the last intron (about 200 kb) of the gene (Bione 1998; PanelApp: "A balance translocation described in one family, with the breakpoint mapping in the last 200-kb intron of the DIAPH2 gene," https://panelapp.genomicsengland.co.uk/panels/155/gene/DIAPH2).

**Whether the gene is truly causal is disputed.** Rizzolio et al. mapped 25 new Xq rearrangements and found that POF breakpoints lie away from genes, mostly in a gene-poor region of Xq21. They concluded that "POF should be ascribed to a position effect of the breakpoints on flanking genes" (Europe PMC; *Hum Reprod* 2006;21:1477–83, PMID 16497693, doi:10.1093/humrep/dei495). So the original *DIAPH2* breakpoint may act through a regional or position effect rather than through loss of *DIAPH2* itself. This is an inference; it has not been tested in the original family.

**Curation status**
- Genomics England PanelApp (Primary ovarian insufficiency panel 155): **Red, low evidence**. It was demoted from Amber after expert review, citing "no strong functional evidence for a gene-disease association." Its phenotype entry is "?Premature ovarian failure 2A" (PanelApp UK; PanelApp Australia, https://panelapp-aus.org/panels/3166/gene/DIAPH2/).
- GenCC (Labcorp/Invitae): **LIMITED**, with the comment "Reported individuals have been affected with cytogenetic imbalances" (https://genebe.net/gene/hg38/DIAPH2).
- A Chinese POI gene table lists "premature ovarian failure 2A?" for *DIAPH2* with a question mark (https://pmc.ncbi.nlm.nih.gov/articles/PMC6338598).
- No ClinGen gene–disease validity curation was found.

**Genetic risk factors.** The known ones are Xq rearrangements involving Xq13–q21 (the "critical region"). In a 2023 study, breakpoints clustered in Xq13–Xq21, with 80% in Xq21 (*Epigenetics & Chromatin* 2023, doi:10.1186/s13072-023-00493-8). No point mutations in *DIAPH2*, susceptibility loci or modifier genes have been established.

**Environmental risk factors, protective factors and gene–environment interactions.** None reported for POF2A.

## 3. Phenotypes

The phenotype data come from one family (mother and daughter) plus one later case of uncertain relevance (Genesio 2015).

| Phenotype | Type | Evidence | HPO term (label) |
|---|---|---|---|
| Premature ovarian failure/insufficiency | Clinical sign | The mother reached menopause at 32 (Bione 1998, via OMIM summary on FindZebra, https://www.findzebra.com/details/2Z0z08y-premature-ovarian-failure-2a) | Premature ovarian insufficiency [ID to verify] |
| Secondary amenorrhea / early menopause | Symptom | Mother, onset in adulthood (age 32) | Secondary amenorrhea [ID to verify] |
| Raised gonadotropins (FSH/LH) | Laboratory | "high gonadotropin levels in both" mother and daughter (FindZebra/OMIM summary) | Increased circulating gonadotropin level [ID to verify] |
| Infertility | Symptom | Expected consequence; not quantified | Female infertility [ID to verify] |

- **Frequency.** Ovarian failure was seen in 2 of 2 translocation carriers; there are too few cases for meaningful frequencies.
- **Severity and progression.** Ovarian failure was complete by the early 30s, consistent with progressive follicle depletion. There are no longitudinal data.
- **Quality of life.** There are no POF2A-specific data. For POI in general, ESHRE notes that hormone therapy "can mitigate some of these effects" but that many management questions remain (ESHRE/ASRM/CRE-WHiRL/IMS guideline 2024, PMID 39647506 / 39660328).
- **Related case.** Genesio et al. described a girl aged 10.5 with POI, short stature and a de novo balanced t(X;1)(q21;q41). *DIAPH2* and *FMR1* were **overexpressed** in her lymphocytes. The authors invoked a "chromosomal position effect" (Europe PMC; *Mol Cytogenet* 2015;8:50, PMID 26175800, doi:10.1186/s13039-015-0154-3). This is not a *DIAPH2* loss-of-function case and should not be counted as POF2A.

## 4. Genetic/Molecular Information

**Gene.** *DIAPH2* (diaphanous related formin 2) at Xq21.33 (LOVD), gene OMIM:300108, NCBI Gene 1730 (GTR, https://www.ncbi.nlm.nih.gov/gtr/genes/1730/). HGNC ID: [ID to verify]. It is a Diaphanous-related formin with formin homology (FH) domains.

**Pathogenic variants**
- The only reported lesion is a balanced t(X;12) with the breakpoint in the last intron of *DIAPH2*, carried by mother and daughter (germline, familial) (Bione 1998).
- No ClinVar pathogenic or likely-pathogenic *DIAPH2* SNVs or indels for POF were retrieved.
- A 2006 study of a Lebanese family screened Xq21 candidates including *DIAPH2* and found the causal mutation in *POF1B* instead (https://pmc.ncbi.nlm.nih.gov/articles/PMC1474115).
- Under ACMG/AMP, the translocation would not by itself establish *DIAPH2* haploinsufficiency.

**Functional consequence.** Presumed loss of function by truncation of the last exon, but this has not been shown. The alternative explanation is a position effect (PMID 16497693).

**Allele frequency, modifier genes, somatic origin.** Not available. The lesion is germline.

**Epigenetics.** Critical region 1 on Xq is "highly heterochromatic," and its down-regulation in oocytes has been proposed to explain its role in POF (2008 study, pubmed.gov/18628312; snippet). In patients with X;autosome translocations and POI, there were "differential expression in 85 coding genes and 120 differential histone-mark peaks," supporting a position-effect mechanism (*Epigenetics & Chromatin* 2023, PMC10197467). A 2007 hypothesis paper proposed an oocyte-specific position effect on autosomal genes linked to dosage compensation of the active X (pubmed.gov/17265046; PMID from search result, not independently confirmed).

**Chromosomal abnormalities.** POF2A is by definition a balanced X;autosome translocation with an Xq21 breakpoint.

## 5. Environmental Information

There are no environmental, lifestyle or infectious factors reported for POF2A. Not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain.** Steps 1 and 7 are demonstrated in humans. Steps 2a–6 are inferred from model organisms and cell studies.

1. A balanced t(X;12) breakpoint in the last intron of *DIAPH2* (Xq21.33) **disrupts** the *DIAPH2* transcript (Bione 1998). *[demonstrated, human]*
   - **Branch A (gene disruption):** 2a. Truncation **leads to** loss of the C-terminal DIAPH2 (formin) function, i.e. haploinsufficiency in carriers. *[inferred]*
   - **Branch B (position effect):** 2b. Breakpoints in heterochromatic, gene-poor Xq21 **alter** chromatin and **dysregulate** flanking or autosomal genes in oocytes (PMID 16497693; 18628312; PMC10197467). *[supported in other Xq-translocation patients; untested in this family]*
3. (Branch A) Reduced DIAPH2 **impairs** actin- and microtubule-dependent cell division. In *Drosophila*, *dia* mutants show cytokinesis failure in germline and follicle cells (Castrillon & Wasserman 1994, doi:10.1242/dev.120.12.3367). In human cells, mDia3/DIAPH2 is needed for kinetochore–microtubule attachment and metaphase chromosome alignment (Yasuda 2004, PMID 15085137; Cheng 2011, PMID 21397845). *[model and in vitro]*
4. Defective division of germ cells or granulosa/follicle cells **leads to** fewer primordial follicles being formed, or faster follicle loss. *[inferred; Bione 1998 proposed a role in "the cell divisions that form ovarian follicles"]*
5. A depleted follicle pool **results in** ovarian failure in early adulthood. *[inferred]*
6. Loss of follicles **leads to** low estradiol and inhibin, which **removes** negative feedback on the pituitary. *[general POI physiology]*
7. Raised FSH and LH, amenorrhea, infertility and early menopause follow (age 32 in the mother). *[demonstrated, human]*

**Molecular detail**
- DIAPH2 is a Rho/Cdc42-effector formin. Yasuda et al. reported "Cdc42 and mDia3 regulate microtubule attachment to kinetochores" (*Nature* 2004;428:767–71, PMID 15085137 per Reactome).
- Aurora B phosphorylates DIAPH2 at S196 in the FH3/DID domain. This lowers its microtubule binding and is needed for chromosome alignment (Cheng et al., *Dev Cell* 2011;20:342–52, PMID 21397845; Reactome R-HSA-5666160, "AURKB phosphorylates DIAPH2-2 at kinetochores," https://reactome.org/content/detail/R-HSA-5666160). Phospho-mimetic mDia3 "failed to rescue chromosome alignment defects" (commentary, PMC3537491).
- siRNA knockdown of *DIAPH2* in HeLa cells "resulted in chromosome misalignment as well as in impaired spindle attachment" (search result, https://pmc.ncbi.nlm.nih.gov/articles/PMC4576880).

**Suggested GO and CL terms** (IDs to verify): actin filament polymerization; cytokinesis; attachment of spindle microtubules to kinetochore; metaphase chromosome alignment; oogenesis; ovarian follicle development. Cell types: oocyte; ovarian granulosa cell; germ cell.

**Other categories.** Metabolic, immune, proteomic, metabolomic, single-cell and CRISPR-screen data specific to POF2A: none available.

## 7. Anatomical Structures Affected

- **Primary organ:** the ovary, specifically ovarian follicles and oocytes. Bilateral, as in all genetic POI.
- **Secondary involvement:** the hypothalamic–pituitary–gonadal axis (raised gonadotropins). Long-term estrogen deficiency affects bone and the cardiovascular system (general POI; ESHRE 2024).
- **Subcellular:** actin cytoskeleton, kinetochore, mitotic spindle (Reactome; PMID 21397845).
- **Suggested UBERON terms:** ovary; ovarian follicle. **Suggested CL terms:** oocyte; granulosa cell (IDs to verify).

## 8. Temporal Development

- **Onset:** adult. Ovarian failure was complete by age 32 in the mother (Bione 1998, via OMIM summary). The onset pattern is insidious.
- **Course:** chronic, lifelong and irreversible once the follicle pool is gone. No staging or natural-history data exist.
- **Critical window:** fertility preservation before follicle depletion; this is inferred and has not been studied in POF2A.

## 9. Inheritance and Population

- **Inheritance:** X-linked dominant (LOVD; PanelApp lists "X-linked"). In practice it was transmitted as a balanced translocation from mother to daughter.
- **Penetrance:** 2 of 2 carriers were affected. It cannot be estimated beyond that.
- **Expressivity, anticipation, mosaicism, founder effects, carrier frequency:** no data.
- **Sex:** affects females only. Male carriers would have a different reproductive outlook, since X;autosome translocations often impair spermatogenesis; this is not documented for this family.
- **Epidemiology:** no figures exist for POF2A, which has been seen in one family. For comparison, the pooled global prevalence of POI of all causes is 3.7% (95% CI 3.1–4.3) (Golezar et al., *Climacteric* 2019;22:403–411, doi:10.1080/13697137.2019.1574738). Causative genes are found in only about 20–25% of POI cases (MedGen review cite, https://www.ncbi.nlm.nih.gov/medgen/38820).

## 10. Diagnostics

**Clinical criteria for POI in general (ESHRE 2024).** The 2024 update says "only one elevated FSH >25 IU is required for diagnosis of POI," with AMH or repeat FSH when the diagnosis is uncertain. The guideline has 145 recommendations, including updated genetic-testing advice (PMID 39647506; *Climacteric* 2024;27(6):510–520).

**Laboratory tests:** FSH, LH, estradiol, AMH. **Imaging:** pelvic ultrasound for follicle count. Neither has POF2A-specific findings.

**Genetic testing approach**
- **Karyotype** is the key test, because the only POF2A lesion is a balanced translocation. Chromosomal microarray will **not** detect a balanced rearrangement.
- **FISH or breakpoint mapping:** long-read or whole-genome sequencing can place breakpoints relative to *DIAPH2* and nearby genes.
- **Gene panels and WES:** *DIAPH2* appears on POI panels, for example PanelApp 155, but as a Red-rated gene it is non-diagnostic. Sequence variants would be VUS without further evidence.
- **Standard POI work-up also includes:** *FMR1* premutation testing. In Genesio 2015, *FMR1* was dysregulated together with *DIAPH2*.

**Differential diagnosis:** Turner syndrome and mosaicism, other Xq deletions and translocations, *FMR1* premutation, *POF1B* and other monogenic POI genes, autoimmune POI, and iatrogenic POI.

**Screening:** cascade karyotyping of female relatives of carriers is reasonable. It is inferred good practice, not guideline-specific.

## 11. Outcome/Prognosis

- There is no evidence that life expectancy or mortality is affected by POF2A itself.
- Morbidity is that of POI: infertility and the consequences of estrogen deficiency (bone loss, cardiovascular risk, vasomotor and psychological symptoms) (ESHRE 2024, general POI).
- There are no prognostic biomarkers specific to POF2A.

## 12. Treatment

There is no disease-specific therapy. General POI management (ESHRE 2024, PMID 39647506) applies:
- **Hormone therapy:** estrogen replacement with a progestogen, or the combined oral contraceptive; the guideline updated recommendations on doses and regimens. Suggested NCIT terms: Hormone Replacement Therapy; Estrogen.
- **Testosterone therapy:** recommendations updated in the 2024 guideline.
- **Fertility:** oocyte donation IVF. Suggested NCIT terms: In Vitro Fertilization; Oocyte Donation.
- **Bone and cardiovascular protection, plus psychological support.**
- **Pharmacogenomics, gene, cell and RNA therapies, clinical trials:** none specific to POF2A were identified.

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counseling:** a female carrier of a balanced X;autosome translocation risks passing on the balanced form (associated with POF) or unbalanced gametes. Preimplantation genetic testing for structural rearrangements or prenatal karyotyping is an option. This is inferred from general cytogenetic counseling and has not been studied in POF2A.
- **Secondary prevention:** early karyotyping of at-risk relatives may allow fertility preservation (oocyte cryopreservation) before ovarian failure. This is inferred.
- **Tertiary prevention:** hormone therapy to prevent osteoporosis and cardiovascular effects (ESHRE 2024).

## 14. Other Species / Natural Disease

- **Orthologs:** mouse *Diaph2* (NCBI Gene 54004; MGI:1858500). Mouse *Diaph2* encodes the protein called **mDia3**; synonyms include "Dia3, Diap2, E430022I22Rik, mDia3" (MGI/NCBI search results). *Drosophila* has *diaphanous* (*dia*).
- **Naturally occurring disease:** no OMIA record or natural animal disease was found.
- **Conservation:** *Drosophila* *dia*: "males homozygous for the dia1 mutation are sterile due to a defect in cytokinesis in the germline." In females (dia1 over a deficiency), "failure of cytokinesis is observed in the follicle cell layer," giving defective eggshells and sterility. Null alleles are lethal (Castrillon & Wasserman, *Development* 1994;120:3367–3377, doi:10.1242/dev.120.12.3367; FlyBase FBrf0075099). Bione 1998 used this conserved oogenesis role to support *DIAPH2* as a POF gene. Zoonotic potential: not applicable.

## 15. Model Organisms

| Model | Findings | Recapitulation |
|---|---|---|
| *Drosophila* *dia* mutants | Male and female sterility from cytokinesis failure in germline and follicle cells (Castrillon & Wasserman 1994) | Sterility recapitulated; the mechanism (cytokinesis) differs from POI, which is follicle depletion |
| Mouse *Diaph2* knockouts (e.g. tm1.2Sna; em2Kcl, CRISPR) | MGI: "homozygotes appear to develop normally," with reduced cell migration in explants; no hearing loss. IMPC: 17 of 24 systems assessed, one significant hit (homeostasis/metabolism) (https://www.informatics.jax.org/marker/MGI:1858500; https://mousephenotype.org/data/genes/MGI:1858500) | **No reported ovarian or fertility phenotype found**; fertility data not retrieved. This weakens support for *DIAPH2* haploinsufficiency as the cause |
| Human cell lines (HeLa, HT29) | mDia3/DIAPH2 depletion causes chromosome misalignment and unstable kinetochore microtubules (PMID 15085137; 21397845) | Mechanistic only |

**Caution on naming.** Mouse oocyte work on "mDia2" (Kim et al., *PLoS ONE* 2015, PMC4383420; mDia2 knockdown caused abnormal spindles and lower maturation) concerns the protein encoded by *Diaph3*, **not** *Diaph2*. Do not attribute it to *DIAPH2*. Separately, *Diaph1* knockout mice have fewer follicles and reduced fertility (Zhao et al., *Reprod Biol Endocrinol* 2024, PMC11247884), but that is a different gene.

**Resources:** MGI, IMPC, FlyBase; commercial *Diaph2* KO lines (genOway, Cyagen).

---

## Summary of evidence quality

POF2A is a single-family entity: one balanced t(X;12) with a breakpoint in the last intron of *DIAPH2*. The supporting evidence is a *Drosophila* sterility phenotype and *DIAPH2*'s role in cell division. Weighing against it are later work showing that Xq21 POF breakpoints act mainly through position effects, the lack of any confirmed *DIAPH2* point mutations, and no reported ovarian phenotype in *Diaph2* knockout mice. PanelApp (Red) and GenCC (Limited) treat the association as unproven, and a knowledge-base entry should carry that caveat.

**Key PMIDs:**

| PMID | Paper |
|---|---|
| 9497258 | Bione 1998 |
| 16497693 | Rizzolio 2006 |
| 26175800 | Genesio 2015 |
| 15085137 | Yasuda 2004 |
| 21397845 | Cheng 2011 |
| 39647506 / 39660328 | ESHRE POI guideline 2024 |
| 18628312 and 17265046 | Xq critical-region heterochromatin and position-effect hypothesis papers; PMIDs from search results only |

The Castrillon & Wasserman 1994 paper is cited by DOI (10.1242/dev.120.12.3367) because its PMID could not be confirmed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 20 |
| On topic | 6 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC3537491` *(abstract only)*: "failed to rescue chromosome alignment defects"
  - Text part not found as substring: 'failed to rescue chromosome alignment defects' (note: only abstract available for PMID:21397837, full text may contain this excerpt)
- `PMC:PMC4576880` *(abstract only)*: "resulted in chromosome misalignment as well as in impaired spindle attachment"
  - closest text in source: "We suggest that the formin mDia3 could contribute to the regulation of kinetochore-bound microtubule dynamics, in coordination with attachment via its own microtubule-binding activity, as well as via its interaction with the tip-tracker EB1 (end-binding protein 1)."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:21397845` (3 mentions) - Aurora B regulates formin mDia3 in achieving metaphase chromosome alignment.
  - shared terms: cell
- `PMC:PMC3537491` (1 mention) - FORMIN stable kinetochore-microtubule attachments.
  - shared terms: cell
- `PMC:PMC4576880` (1 mention) - FORMIN a link between kinetochores and microtubule ends.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `poi`, `pof2a`, `diaph2`, `gene`, `ovarian`, `failure`, `balanced`, `bione`, `follicle`, `breakpoint`, `translocation`, `effect`, `family`, `cell`, `eshre`, `mother`, `oocyte`, `verify`, `pof`, `female`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1086/301761`: "identification, in a family with POF, of a gene that is disrupted by a breakpoint. The gene is the human homologue of the Drosophila melanogaster diaphanous gene"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1093/humrep/dei495`: "POF should be ascribed to a position effect of the breakpoints on flanking genes"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1186/s13039-015-0154-3`: "chromosomal position effect"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.

1 of 4 terms resolved to a current term; the rest could not be looked up either way.
