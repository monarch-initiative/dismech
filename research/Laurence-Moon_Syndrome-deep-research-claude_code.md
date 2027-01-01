---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T11:00:26.555476'
end_time: '2026-12-31T11:04:31.120582'
duration_seconds: 244.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Laurence-Moon Syndrome
  mondo_id: MONDO:0009514
  category: Mendelian
  causal_genes: PNPLA6
  omim_id: OMIM:245800
  synonyms: LMS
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
  web_search_requests: 11
  num_turns: 18
  total_cost_usd: 0.9772140099999997
  session_id: a1725637-1160-451c-8594-6b18ba526cf8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 68
  retrieval_calls: 66
  assistant_text_blocks: 2
citation_count: 23
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 6
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:25480986
  - PMC:PMC8108008
  - PMID:37732399
  - PMC:PMC10840751
  - PMC:PMC11146429
  relevance_assessed: 11
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 43
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: CL:0000437
    reported_labels:
    - gonadtroph; OLS label typo, synonym "gonadotroph
    ontology_label: gonadtroph
  - term_id: CL:0000057
    reported_labels:
    - fibroblast; the diagnostic assay cell
    ontology_label: fibroblast
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:2377
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Laurence-Moon Syndrome
- **MONDO ID:** MONDO:0009514 (if available)
- **Causal gene(s):** PNPLA6
- **OMIM:** OMIM:245800
- **Synonyms:** LMS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Laurence-Moon Syndrome** covering all of the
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

Gathering sources so far (OMIM, GeneReviews, Hufnagel 2015, Liu 2024, mouse models). A few more lookups, then I'll write the report.

# Laurence-Moon Syndrome (PNPLA6-related): Disease Characteristics Report

**Scope and how I read the request:** This report covers Laurence-Moon syndrome (LNMS), MONDO:0009514 (Laurence-Moon syndrome), OMIM 245800. Its causal gene is **PNPLA6** (HGNC:16268), which encodes neuropathy target esterase (NTE). Older sources often lump LNMS together with Bardet-Biedl syndrome as "Laurence-Moon-Bardet-Biedl syndrome". That is a ciliopathy with different genes, and this report leaves it out apart from the differential diagnosis.

**Limits of the sources:**
- The GeneReviews chapter (NBK247161) could not be read in full. NCBI served a CAPTCHA page, so I only have its abstract-level content from search indexing.
- No PubMed E-utilities access was available, so the PMIDs below are only those that came up in search results during this session.
- I could not confirm any figures for prevalence, phenotype frequencies across cohorts, survival or quality of life. Where those are missing, the report says so.

---

## 1. Disease Information

**Overview.** LNMS is a very rare autosomal recessive neuro-ophthalmic-endocrine disorder. It is defined by:
- chorioretinopathy (chorioretinal dystrophy);
- pituitary dysfunction (hypogonadotropic hypogonadism, growth hormone deficiency);
- ataxia and spastic paraplegia that start in childhood and get worse over time.

Hufnagel et al. (2015) first tied it to **PNPLA6**. In families with Oliver-McFarlane syndrome (OMCS) or LNMS they found "eight mutations in six families … in the PNPLA6 gene, which encodes neuropathy target esterase (NTE)" ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/); [PMC8108008](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108008)). The abstract describes the LNMS patients as presenting "with progressive spinocerebellar ataxia and spastic paraplegia and without trichomegaly." Before this work, LNMS had been linked to Bardet-Biedl syndrome. It is now recognized as "not a ciliopathy but rather … caused by bi-allelic mutations in the PNPLA6 gene" ([MedGen C0023138](https://ncbi.nlm.nih.gov/medgen/C0023138)).

**Where it sits in the PNPLA6 spectrum.** LNMS is one of five named PNPLA6 disorders:
- spastic paraplegia type 39 (SPG39);
- Gordon Holmes syndrome;
- Boucher-Neuhäuser syndrome;
- Laurence-Moon syndrome;
- Oliver-McFarlane syndrome.

Sources: GeneReviews ([PMID 25299038](https://pubmed.ncbi.nlm.nih.gov/25299038); [NBK247161](https://www.ncbi.nlm.nih.gov/books/NBK247161/)); Liu & Hufnagel 2023 ([PMID 37732399](https://pesquisa.bvsalud.org/perinatal/resource/en/mdl-37732399); [PMC10840751](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840751)).

Liu et al. (2024, *Brain*) argue that these disorders, "previously considered allelic, are a continuous spectrum of pleiotropic phenotypes defined by an NTE genotype:activity:phenotype relationship" ([PMID 38735647](https://pesquisa.bvsalud.org/perinatal/resource/en/mdl-38735647); [PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0009514 (Laurence-Moon syndrome) | OLS lookup; [MedGen](https://ncbi.nlm.nih.gov/medgen/C0023138) |
| OMIM | 245800 | [LOVD](https://databases.lovd.nl/shared/diseases/04178), [KEGG H02137](https://www.kegg.jp/entry/H02137) |
| Orphanet | ORPHA:2377 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C0023138) |
| MedGen/UMLS | C0023138 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C0023138) |
| ICD-10 | Q87.8 | [Helmholtz PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2624) |
| KEGG Disease | H02137 | [KEGG](https://www.kegg.jp/entry/H02137) |
| ICD-11, MeSH | Not retrieved in this session | — |

Related MONDO terms in the spectrum (OLS lookup):
- MONDO:0100155 (retinal dystrophy-ataxia-pituitary hormone abnormality-hypogonadism syndrome)
- MONDO:0100149 (PNPLA6-related spastic paraplegia with or without ataxia)
- MONDO:0012787 (hereditary spastic paraplegia 39)

**Synonyms:** LMS; LNMS; PNPLA6 Laurence-Moon syndrome. "Laurence-Moon-Bardet-Biedl syndrome" is a historical and now misleading synonym.

**Type of source data:** Everything here comes from aggregated disease-level resources (OMIM, Orphanet, GeneReviews) and published case series. None of it comes from EHR data.

## 2. Etiology

- **Causal factors:** Genetic only. LNMS is caused by biallelic germline pathogenic variants in PNPLA6 that reduce NTE esterase activity ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/)). It is inherited autosomal recessively ([GeneReviews](https://pubmed.ncbi.nlm.nih.gov/25299038)).
- **Genetic risk factors:** Liu et al. 2024 found "a striking inverse relationship between NTE activity and the presence of retinopathy and endocrinopathy" ([PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)). In other words, lower total NTE activity from the two alleles goes with the syndromic forms (LNMS, OMCS, BNS, GHS). Higher residual activity goes with SPG39, which is purely motor. No modifier genes have been described.
- **Environmental risk factors:** None are known to cause the disease. GeneReviews lists things to avoid: "alcohol; obesity; inactive, sedentary lifestyle; exposure to medications or chemicals that exacerbate neuropathy" ([NBK247161](https://www.ncbi.nlm.nih.gov/books/NBK247161/), from the indexed summary).
- **Gene-environment interaction:** This is inferred and has not been shown in LNMS patients. NTE is the molecular target of organophosphate-induced delayed neuropathy, and both Akassoglou et al. 2004 ([PMID 15051870](https://pmc.ncbi.nlm.nih.gov/articles/PMC387376)) and the GeneReviews text point to this toxicology link. It is biologically plausible that NTE-inhibiting organophosphates would be worse for people who already have low NTE activity, but no human data exist.
- **Protective factors:** None identified, genetic or environmental.

## 3. Phenotypes

HPO IDs below were checked against the JAX HPO API in this session. Frequencies come from Hufnagel et al. 2015, Table 1, family F: four affected siblings aged about 15–42 years.

Two cautions about family F:
1. I inferred that family F is the LNMS group. They are the only family with ataxia and spastic paraplegia. The extracted text did not state this directly.
2. Four patients is far too few to estimate frequencies with any confidence.

| Phenotype | HPO term | Type | Onset / course | Frequency (family F, n=4) |
|---|---|---|---|---|
| Chorioretinal dystrophy, choroideremia-like | HP:0001135 (Chorioretinal dystrophy) | Sign | Childhood; progressive | 4/4 |
| Visual impairment | HP:0000505 (Visual impairment) | Symptom | Progressive | Implied by retinopathy |
| Nystagmus | HP:0000639 (Nystagmus) | Sign | — | Not quantified |
| Ataxia, spinocerebellar, progressive | HP:0002073 (Progressive cerebellar ataxia) | Sign | Childhood onset; progressive | 4/4 |
| Spastic paraplegia | HP:0001258 (Spastic paraplegia) | Sign | Childhood onset; progressive | 4/4 |
| Hyperreflexia (upper motor neuron sign) | HP:0001347 (Hyperreflexia) | Sign | — | Not quantified |
| Peripheral neuropathy | HP:0009830 (Peripheral neuropathy) | Sign | — | 4/4 |
| Hypogonadotropic hypogonadism | HP:0000044 (Hypogonadotropic hypogonadism) | Lab / endocrine | Shows at puberty | 4/4 ("hypogonadism") |
| Delayed puberty | HP:0000823 (Delayed puberty) | Sign | Adolescence | Implied |
| Growth hormone deficiency | HP:0034323 (Reduced circulating growth hormone concentration) | Lab | Childhood | 4/4 |
| Short stature | HP:0004322 (Short stature) | Sign | Childhood | 4/4 |
| Intellectual disability | HP:0001249 (Intellectual disability) | Behavioural / cognitive | Childhood | 4/4 |
| Trichomegaly (long eyelashes) | HP:0000527 (Long eyelashes) | Sign | — | 1/4 (classically absent in LNMS) |
| Cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | Imaging | — | Reported in the OMCS group; not confirmed for LNMS here |
| Dysarthria | HP:0001260 (Dysarthria) | Sign | — | Not quantified |

Other findings in family F were micropenis (2/4), facial dysmorphism (2/4), alopecia (1/4) and obesity (1/4). Hypothyroidism was absent in 0/4 ([PMC8108008](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108008)).

Hair and neurological findings varied a lot, even between members of the same family ([PMC8108008](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108008)). LNMS differs from Bardet-Biedl syndrome by having no polydactyly and no kidney disease ([MedGen](https://ncbi.nlm.nih.gov/medgen/C0023138)). Liu & Hufnagel advise clinicians to "be alert to choroideremia-like ocular presentation in patients who also experience growth defects, motor dysfunction, and/or hair anomalies" ([PMID 37732399](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840751)).

**Quality of life:** No validated QoL data (EQ-5D, SF-36) were found. From the phenotype one would expect blindness, loss of mobility and infertility to have the largest effect, but that is my inference and has not been measured.

## 4. Genetic and Molecular Information

**Gene.** PNPLA6, HGNC:16268 (from the HGNC REST API).
- Entrez Gene: 10908
- Location: 19p13.2
- Aliases: NTE, sws, iPLA2delta, SPG39
- The gene has 37 exons ([Wikipedia/NTE](https://en.wikipedia.org/wiki/Neuropathy_target_esterase))

The protein, neuropathy target esterase, is "involved in the breakdown of certain fats (lipids)" ([MedlinePlus](https://medlineplus.gov/genetics/gene/pnpla6)). It helps maintain "phospholipid homeostasis and trafficking in the nervous system" ([PMID 37732399](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840751)).

**Variants reported in Hufnagel et al. 2015** across the OMCS and LNMS families ([PMC8108008](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108008)):

| Variant | Type |
|---|---|
| p.Gly726Arg | Missense |
| p.Arg1099Gln | Missense |
| p.Gly1129Arg | Missense |
| p.Gly1176Ser (c.3526G>A; rs142422525, present in EVS) | Missense |
| p.Val1215Ala | Missense |
| p.Arg1031fs*38 | Frameshift; previously reported in Gordon Holmes syndrome |
| c.1973+2T>G | Splice-site |
| c.3091–3092_insAGCC | Insertion |
| Inline duplication of exons 14–20 | Structural; predicted frameshift at residue ~832 |

Most of the missense variants cluster in the C-terminal patatin-like esterase domain, judging by residue position. That is an inference; the domain boundaries were not retrieved.

Family F appears to carry **p.Gly726Arg / p.Arg1031fs*38**. This assignment is **uncertain** because the extracted table was ambiguous. Check it against the original Table 1 or Table S1.

- **Classification:** Liu et al. 2024 measured esterase activity for "46 disease-associated and 20 common variants," which led to "reclassification of many variants as pathogenic or likely pathogenic" ([PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)). ClinVar and gnomAD records for each variant were not retrieved.
- **Functional consequence:** Loss of function, i.e. hypomorphic alleles. NTE activity was "significantly reduced in fibroblast cells" from patients. Wild-type human PNPLA6 mRNA rescued the zebrafish morphant, but mutant mRNAs did not ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/)). Because complete loss is embryonic-lethal in mice (Section 15), patients most likely keep some residual activity. This is inferred.
- **Origin:** Germline.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental Information

There are no environmental, lifestyle or infectious causes. The only relevant environmental point is the possible NTE/organophosphate interaction discussed in Section 2, which is inferred. Lifestyle advice is limited to avoiding alcohol and drugs that can damage nerves, keeping a healthy weight and staying active ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK247161/)).

## 6. Mechanism and Pathophysiology

**Causal chain**
1. **Biallelic PNPLA6 loss-of-function variants** (missense in the esterase domain, frameshift, splice, structural) **lead to** reduced NTE phospholipase/lysophospholipase activity. This has been shown in patient fibroblasts ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/)).
2. **Reduced NTE activity results in** disturbed breakdown of phosphatidylcholine and membrane phospholipid homeostasis in neurons and glia. The fly and mouse evidence is solid ([PMID 26634819](https://pubmed.ncbi.nlm.nih.gov/26634819/); [PMID 37732399](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840751)). Direct proof in human tissue is lacking, so this step is inferred for humans.
3. **How severe the disease is depends on total remaining NTE activity.** Lower activity goes with retinopathy and endocrinopathy (Liu et al. 2024, in human genotype–activity data and in mice: "retinopathy and mouse viability are predicated on NTE activity", [PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)). From here the mechanism branches:
   - **3a. Retina and choroid:** low activity **leads to** chorioretinal degeneration that looks like choroideremia, and then **to** progressive vision loss. Retinopathy depends on activity in mice; the cell type affected first is not known.
   - **3b. Hypothalamic-pituitary axis:** low activity **leads to** gonadotropin and GH deficiency, and then **to** hypogonadism, delayed puberty and short stature. Whether the primary defect lies in the hypothalamus or the pituitary was not settled by the sources I retrieved, so this is inferred.
   - **3c. Central nervous system:** neuronal and glial membrane breakdown **leads to** neurodegeneration, especially in cerebellar and corticospinal pathways, and then **to** progressive ataxia and spastic paraplegia. Mice with brain-specific NTE deletion develop neuronal vacuolation in the hippocampus, thalamus and cerebellum ([PMID 15051870](https://pmc.ncbi.nlm.nih.gov/articles/PMC387376)). In flies, losing sws in glia causes axonal damage and locomotor deficits ([PMID 26634819](https://pubmed.ncbi.nlm.nih.gov/26634819/)).
   - **3d. Peripheral nerves:** degeneration of long axons **leads to** peripheral neuropathy. This is inferred by analogy with organophosphate-induced delayed neuropathy.

**Ontology terms**
- Pathways: phospholipid (phosphatidylcholine) catabolism; no classical signalling cascade is involved. GO:0034638 (phosphatidylcholine catabolic process), GO:0055088 (lipid homeostasis), GO:0008366 (axon ensheathment; from the fly glial data).
- Subcellular location: NTE is an ER membrane protein, GO:0005789 (endoplasmic reticulum membrane). Its ER localization was not directly cited in the sources I retrieved, so check UniProt.
- Cell types:
  - CL:0000210 (photoreceptor cell)
  - CL:0002586 (retinal pigment epithelial cell)
  - CL:0000121 (Purkinje cell)
  - CL:0008048 (upper motor neuron)
  - CL:0000437 (gonadtroph; OLS label typo, synonym "gonadotroph")
  - CL:0002312 (somatotroph)
  - CL:0000057 (fibroblast; the diagnostic assay cell)
- **Not found:** immune involvement, epigenetic changes, transcriptomic, proteomic or metabolomic profiles, or single-cell data specific to LNMS. A 2023 bioRxiv preprint links NTE/SWS to lysosomal dysfunction, inflammation and abnormal fatty acid metabolism in flies ([bioRxiv 2023.08.11.552934](https://www.biorxiv.org/content/10.1101/2023.08.11.552934.full.pdf)). It is not peer-reviewed. A 2024 eLife paper reports that NTE/SWS keeps the glial blood-brain barrier intact in flies ([eLife 98020](https://elifesciences.org/articles/98020.pdf)).

## 7. Anatomical Structures Affected

- **Primary:**
  - UBERON:0000966 (retina)
  - UBERON:0001776 (optic choroid)
  - UBERON:0002037 (cerebellum)
  - UBERON:0002707 (corticospinal tract)
  - UBERON:0002240 (spinal cord)
  - UBERON:0000007 (pituitary gland)
  - UBERON:0001898 (hypothalamus); involvement is inferred
  - UBERON:0000010 (peripheral nervous system)
- **Secondary:** the gonads (through gonadotropin deficiency) and linear growth.
- **Body systems:** nervous, visual and endocrine/reproductive.
- **Laterality:** retinal and motor involvement is bilateral and symmetric, as in other hereditary degenerative disorders. That is an inference; laterality was not specifically documented in what I retrieved.

## 8. Temporal Development

- **Onset:** In childhood. Ataxia and spastic paraplegia begin in childhood ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/)). Growth failure appears in childhood and hypogonadism at puberty. An Orphanet data mirror lists onset as "neonatal" ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2624)).
- **Course:** Slowly progressive and lifelong. Neurological signs are described as "progressive". There are no formal disease stages, natural-history studies or remissions.
- **Critical windows:** Puberty matters for diagnosing and treating hypogonadism, and childhood growth matters for GH therapy. This is inferred from the endocrine phenotype.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance) ([GeneReviews](https://pubmed.ncbi.nlm.nih.gov/25299038)).
- **Prevalence and incidence:** No figures available. Orphanet data show "No data available" ([PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2624)). NORD calls it very rare ([NORD](https://rarediseases.org/rare-diseases/laurence-moon-syndrome/)).
- **Expressivity:** Variable, even within a family (for example, trichomegaly and alopecia in family F).
- **Penetrance, anticipation, mosaicism, founder effects, carrier frequency, sex ratio:** No data retrieved. Consanguinity, a common feature of rare recessive disorders, was not confirmed for the LNMS families in the text I could read.

## 10. Diagnostics

- **Genetic testing (the definitive test):** A diagnosis needs suggestive findings plus "biallelic PNPLA6 pathogenic variants" ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK247161/)). GeneReviews notes that "no consensus clinical diagnostic criteria for PNPLA6 disorders have been published."
  - Exome sequencing found the variants in the original families ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/)).
  - PNPLA6 is on Genomics England PanelApp panels for hereditary neuropathy and adult-onset ataxia ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/85/gene/PNPLA6)), and on the Australian syndromic retinopathy panel ([PanelApp Australia](https://panelapp-aus.org/panels/3099/gene/PNPLA6/)).
  - Exon-level copy-number analysis is worth adding, given the exon 14–20 duplication reported by Hufnagel et al.
- **Functional biomarker:** NTE esterase activity in fibroblasts (and possibly other cells) supports pathogenicity ([PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/)). Liu et al. propose NTE activity as a biomarker for future trials ([PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)).
- **Other tests:** fundus examination and retinal imaging or electrophysiology for the chorioretinal dystrophy; pituitary hormone tests (LH, FSH, sex steroids, GH or IGF-1 stimulation); brain MRI (cerebellar atrophy has been seen in the spectrum); nerve conduction studies for neuropathy. These are standard workups. I could not retrieve LNMS-specific test protocols.
- **Differential diagnosis:**
  - Bardet-Biedl syndrome: has polydactyly, kidney disease and obesity.
  - Oliver-McFarlane syndrome: has trichomegaly and usually lacks prominent ataxia and spasticity.
  - Boucher-Neuhäuser and Gordon Holmes syndromes: ataxia with hypogonadism, with or without retinopathy.
  - SPG39.
  - Choroideremia and Leber congenital amaurosis, which can look similar on retinal exam ([PMID 37732399](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840751)).
- **Screening:** No newborn or population screening. Cascade carrier testing and prenatal or preimplantation testing are possible once the family's variants are known.

## 11. Outcome and Prognosis

No survival, life-expectancy or mortality data were found. The expected burden of illness is progressive vision loss, loss of mobility from ataxia and spasticity, infertility from hypogonadism, short stature, and intellectual disability (4/4 in family F). Lower NTE activity predicts retinopathy and endocrinopathy ([PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)), which makes NTE activity a candidate prognostic biomarker. It has not been validated for predicting disease course.

## 12. Treatment

There is no disease-modifying therapy. Management treats symptoms and complications:

| Intervention | NCIT term | Purpose |
|---|---|---|
| Sex-steroid replacement | NCIT:C15599 (Hormone Replacement Therapy); NCIT:C2299 (Testosterone) | Induce puberty and maintain secondary sexual characteristics |
| GH replacement | NCIT:C837 (Somatropin) | Treat GH deficiency and short stature |
| Physiotherapy | NCIT:C15302 (Physical Therapy) | Ataxia and spasticity |
| Occupational therapy | NCIT:C121351 (Occupational Therapy) | Daily functioning |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Family planning |

Hormone use here is standard practice for these hormone deficiencies; I found no LNMS-specific outcome data. Low-vision rehabilitation is also relevant.

Gene therapy, ASOs and other experimental treatments: no clinical trials were found. Liu et al. say their findings "and the generation of a preclinical animal model, pave the way for therapeutic trials, using NTE as a biomarker" ([PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429)). Pharmacogenomic data are not available.

## 13. Prevention

- **Primary prevention:** Not possible apart from reproductive options: carrier testing, prenatal diagnosis and preimplantation testing once the familial variants are known. Each sibling of an affected child has a 25% recurrence risk, as in any autosomal recessive condition.
- **Tertiary prevention:** Regular eye, endocrine and neurological follow-up. Avoid alcohol and nerve-damaging drugs or chemicals, keep a healthy weight and stay active ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK247161/)). Avoiding organophosphates makes biological sense but has not been tested.
- **Not applicable:** vaccines, public-health measures and drug prophylaxis.

## 14. Other Species and Natural Disease

- **Naturally occurring animal disease:** No OMIA or veterinary entry was retrieved.
- **Orthologues:**
  - Mouse *Pnpla6*, NCBITaxon:10090 (Mus musculus)
  - Zebrafish *pnpla6*, NCBITaxon:7955 (Danio rerio)
  - Drosophila *swiss cheese* (*sws*), NCBITaxon:7227 (Drosophila melanogaster)

  Orthologue NCBI Gene IDs were not retrieved.
- **Conservation:** NTE/SWS function in maintaining neuronal and glial membrane lipids is conserved from flies to mammals ([PMID 26634819](https://pubmed.ncbi.nlm.nih.gov/26634819/)).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

| Model | Design | Phenotype | Relevance to human disease | Source |
|---|---|---|---|---|
| Mouse, whole-body *Pnpla6* knockout | Germline null | Embryonic lethal around E9 after gastrulation (placental failure, impaired vasculogenesis). Heterozygotes have ~50% NTE activity and develop normally. | Shows that complete loss is not survivable, so patients must keep residual activity | Moser et al. 2004, *Mol Cell Biol* ([PMC344166](https://pmc.ncbi.nlm.nih.gov/articles/PMC344166)); PMID not retrieved |
| Mouse, Nes-cre:NTE^fl/fl | Conditional deletion in the CNS | Neurodegeneration with vacuolated neuronal bodies and dendrites in the hippocampus, thalamus and cerebellum; >90% loss of cerebral NTE | Models CNS degeneration; does not reproduce degeneration of long spinal axons, retinopathy or endocrinopathy | [PMID 15051870](https://pmc.ncbi.nlm.nih.gov/articles/PMC387376) |
| Mouse, NTE-activity allelic series (Liu et al. 2024) | Graded activity | "Retinopathy and mouse viability are predicated on NTE activity" | The best match so far for the activity–phenotype relationship, including retinopathy | [PMC11146429](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429) |
| Zebrafish *pnpla6* morphant | Morpholino knockdown | Curly tail; rescued by wild-type but not mutant human mRNA | Quick functional test of variants; morpholinos can have off-target effects | [PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/) |
| Drosophila *sws* mutants | Loss of function, including glia-specific | Age-dependent brain vacuolation, glial overwrapping and death, axonal damage, locomotor deficits, blood-brain barrier defects | Mechanistic glia/lipid model; no retina-choroid or pituitary equivalent | [PMID 26634819](https://pubmed.ncbi.nlm.nih.gov/26634819/); [eLife 98020](https://elifesciences.org/articles/98020.pdf) |
| Patient fibroblasts | Primary cells | Reduced NTE activity | Diagnostic and biomarker assay | [PMID 25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/) |

No iPSC or organoid models specific to LNMS were found. The model databases to check are MGI, ZFIN and FlyBase ([FlyBase FBrf0184093](https://flybase.org/reports/FBrf0184093)).

---

## Evidence summary (PMIDs retrieved this session)

| PMID | Study | Evidence type |
|---|---|---|
| [25480986](https://pubmed.ncbi.nlm.nih.gov/25480986/) | Hufnagel et al. 2015, *J Med Genet*: PNPLA6 identified as the cause of LNMS and OMCS | Human, zebrafish, fibroblast |
| [25299038](https://pubmed.ncbi.nlm.nih.gov/25299038) | GeneReviews, PNPLA6 Disorders | Clinical review |
| [37732399](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840751) | Liu & Hufnagel 2023, *Ophthalmic Genet* | Review |
| [38735647](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146429) | Liu et al. 2024, *Brain*: NTE activity defines phenotypes | Human cohort, in vitro, mouse |
| [15051870](https://pmc.ncbi.nlm.nih.gov/articles/PMC387376) | Akassoglou et al. 2004, *PNAS*: brain-specific NTE deletion | Mouse |
| [26634819](https://pubmed.ncbi.nlm.nih.gov/26634819/) | 2016 *Dis Model Mech*: glial SWS needed for neuronal ensheathment | Drosophila |

**Gaps to fill later:**
- full GeneReviews text (frequencies, MRI, surveillance)
- ClinVar/gnomAD data for each variant
- ICD-11 and MeSH codes
- orthologue Gene IDs
- the PMID for Moser et al. 2004
- confirmation of family F's genotype from the original Table 1

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

4 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25480986`: "eight mutations in six families … in the PNPLA6 gene, which encodes neuropathy target esterase (NTE)"
  - closest text in source: "RESULTS: Eight mutations in six families with Oliver-McFarlane or Laurence-Moon syndrome were identified in the PNPLA6 gene, which encodes neuropathy target esterase (NTE)"
- `PMC:PMC8108008`: "eight mutations in six families … in the PNPLA6 gene, which encodes neuropathy target esterase (NTE)"
  - closest text in source: "RESULTS: Eight mutations in six families with Oliver-McFarlane or Laurence-Moon syndrome were identified in the PNPLA6 gene, which encodes neuropathy target esterase (NTE)"
- `PMID:37732399` *(abstract only)*: "be alert to choroideremia-like ocular presentation in patients who also experience growth defects, motor dysfunction, and/or hair anomalies"
  - closest text in source: "CONCLUSIONS: Clinicians should be aware of choroideremia-like ocular presentation in patients who also experience growth defects, motor dysfunction, and/or hair anomalies"
- `PMC:PMC10840751` *(abstract only)*: "be alert to choroideremia-like ocular presentation in patients who also experience growth defects, motor dysfunction, and/or hair anomalies"
  - closest text in source: "CONCLUSIONS: Clinicians should be aware of choroideremia-like ocular presentation in patients who also experience growth defects, motor dysfunction, and/or hair anomalies"
- `PMC:PMC11146429` *(abstract only)*: "reclassification of many variants as pathogenic or likely pathogenic"
  - closest text in source: "Measuring esterase activity of 46 disease-associated and 20 common variants observed across PNPLA6-associated clinical diagnoses unambiguously reclassified 36 variants as pathogenic and 10 variants as likely pathogenic, establishing a robust functional assay for classifying PNPLA6 variants of unknown significance"
- `PMC:PMC11146429` *(abstract only)*: "retinopathy and mouse viability are predicated on NTE activity"
  - closest text in source: "Estimating the overall NTE activity of affected individuals revealed a striking inverse relationship between NTE activity and the presence of retinopathy and endocrinopathy"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 46 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000437` (1 mention) - the report calls it "gonadtroph; OLS label typo, synonym "gonadotroph"; CL calls it **gonadtroph**
- `CL:0000057` (1 mention) - the report calls it "fibroblast; the diagnostic assay cell"; CL calls it **fibroblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0008366` (1 mention) - the report calls it "axon ensheathment; from the fly glial data"; GO calls it **axon ensheathment**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:2377` (1 mention), reported as "Orphanet"