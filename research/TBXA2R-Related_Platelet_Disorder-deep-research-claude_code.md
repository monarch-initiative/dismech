---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T17:20:50.055592'
end_time: '2026-12-24T17:31:07.007404'
duration_seconds: 616.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TBXA2R-Related Platelet Disorder
  mondo_id: MONDO:0800446
  category: Mendelian
  causal_genes: TBXA2R
  omim_id: not recorded
  synonyms: bleeding diathesis due to TBXA2R variants; bleeding diathesis due to thromboxane
    synthesis deficiency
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
  web_search_requests: 6
  num_turns: 25
  total_cost_usd: 1.8258176350000004
  session_id: fd93d26a-929c-4b31-8289-de0fdac2477b
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 86
  retrieval_calls: 81
  assistant_text_blocks: 12
citation_count: 5
reference_validation:
  total_references: 15
  verified: 12
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.2
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:30089223
  relevance_assessed: 12
  on_topic: 8
  unresolved_references:
  - DOI:10.1182/blood-2009-08-236976
  - DOI:10.1371/journal.pone.0143913
  - DOI:10.1172/JCI5116
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 23
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - ORPHA:220443
  - OMIM:614009
  service_unreachable: 1
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TBXA2R-Related Platelet Disorder
- **MONDO ID:** MONDO:0800446 (if available)
- **Causal gene(s):** TBXA2R
- **OMIM:** not recorded
- **Synonyms:** bleeding diathesis due to TBXA2R variants; bleeding diathesis due to thromboxane synthesis deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TBXA2R-Related Platelet Disorder** covering all of the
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

I'll research this disease now. Let me start by retrieving sources on TBXA2R-related platelet disorder.

Let me fetch the key review and primary sources.

Let me check the proxy README for NCBI fetch fixes, and fetch primary sources via alternate routes.

Let me query PubMed via eutils directly.

Curl needs interactive approval, which isn't available. Let me route these through WebFetch (allowed) via agents.

Let me fetch the abstracts for these PMIDs and search for the mouse model and other variant papers.

I have solid citations. Let me get verbatim quotes from open-access full text and confirm the mouse knockout model.

Let me retrieve the mouse knockout abstract and verbatim quotes from the open-access review.

Let me make a final batch to get verbatim review quotes, the GARD record, and gene identifiers.

I have strong material. Let me verify a set of ontology CURIEs via the EBI OLS API so I can cite them accurately.

Let me verify a few final CURIEs (MONDO label, treatments, taxon) then write the report.

I have retrieved enough from primary literature and ontology services to write the report. Writing it now.

# Research Report: TBXA2R-Related Platelet Disorder

**Interpretation note (read first):** This report covers the inherited platelet-function bleeding disorder caused by variants in **TBXA2R**, the gene encoding the **thromboxane A2 receptor (TPα/TP receptor)** on chromosome 19p13.3. The target is identified in the template as `MONDO:0800446`. I confirmed via the EBI Ontology Lookup Service that **MONDO:0800446** carries the label *"bleeding diathesis due to thromboxane A2 receptor variants"*, and that a closely related entry **MONDO:0800447** carries the label *"bleeding disorder, platelet-type, 13, susceptibility to"* (OLS4 terms API, retrieved this session). Both MONDO entries refer to the same TBXA2R-based condition, which is also catalogued as **OMIM 614009 (BDPLT13)** and **ORPHA 220443**. Note a **cross-reference inconsistency**: NCBI MedGen (C3279614) maps BDPLT13 to MONDO:0800447, while GARD/Orphanet records map ORPHA:220443/OMIM:614009 to MONDO:0800446. I treat these as the same disease per the gene and synonyms given.

A second, distinct caution: the synonym *"bleeding diathesis due to thromboxane synthesis deficiency"* listed in the template could be read as pointing to **TBXAS1** (thromboxane A synthase, OMIM BDPLT14) rather than the **TBXA2R** *receptor*. Per the explicit instruction to follow the causal gene **TBXA2R**, this report is about the **receptor** disorder, not the synthase disorder.

**Evidence base:** The literature is small — a handful of pedigrees and functional studies — so most claims rest on individual case reports and in-vitro characterization, plus one mouse knockout. I note evidence type throughout. Where I could not retrieve a primary source, I say so rather than fill from memory.

---

## 1. Disease Information

**Overview.** TBXA2R-related platelet disorder is a rare inherited disorder of **platelet function** in which the platelet thromboxane A2 receptor is quantitatively reduced or functionally defective, producing impaired platelet aggregation and secretion in response to thromboxane A2 (TXA2) and its analogs, and a mild mucocutaneous bleeding tendency. The review by Mundell & Mumford states that reported TBXA2R defects comprise "one quantitative defect causing reduced TPα receptor expression" and "four qualitative defects caused by TPα receptor amino acid substitutions" (Mundell SJ, Mumford A, *Platelets* 2018;29(7):739–742, **PMID 30089223**).

**Key identifiers (retrieved this session):**
- MONDO: `MONDO:0800446` (bleeding diathesis due to thromboxane A2 receptor variants); related `MONDO:0800447` (bleeding disorder, platelet-type, 13, susceptibility to) — OLS4.
- OMIM: **614009** (BLEEDING DISORDER, PLATELET-TYPE, 13; BDPLT13) — MedGen C3279614.
- Orphanet: **ORPHA:220443** (Bleeding diathesis due to thromboxane synthesis deficiency) — GARD/Orphanet cross-reference per search.
- UMLS: **C3279614**; MedGen UID **481244**.
- NCBI Gene: **6915** (TBXA2R), 19p13.3 — MedGen.
- ICD-10/ICD-11, MeSH: Not reliably retrieved (Orphanet and OMIM pages were blocked this session); not reported.

**Synonyms (retrieved):** BDPLT13; "Bleeding disorder, susceptibility to, due to defective platelet thromboxane A2 receptor" (MedGen synonym list); "bleeding diathesis due to thromboxane A2 receptor variants" (MONDO); "bleeding diathesis due to TBXA2R variants."

**Information source type:** Aggregated disease-level resources (OMIM/MedGen/Orphanet/MONDO) layered on **individual-patient case reports** (Hirata 1994; Mumford 2010; Bugert 2020). It is not an EHR-derived cohort entity.

---

## 2. Etiology

**Causal factor:** Genetic — heterozygous (or, for R60L, homozygous/heterozygous) loss-of-function variants in **TBXA2R**. The review classifies the disorder's molecular basis as reduced TPα receptor expression (quantitative) or amino-acid substitutions impairing receptor coupling/ligand binding/surface expression (qualitative) (PMID 30089223).

**Genetic risk factors / causal variants (from the review, PMID 30089223):**
- **c.167dupG** insertion → frameshift from residue 58 → **reduced receptor expression** (quantitative defect).
- **p.Arg60Leu (R60L)**, intracellular loop 1 (ICL1) → **reduced receptor coupling to Gq** (reported homozygous and heterozygous).
- **p.Asp304Asn (D304N)**, transmembrane domain 7 / NPxxY motif → **reduced/abrogated ligand binding**.
- **p.Trp29Cys (W29C)**, TMD1 → **reduced surface receptor expression**.
- **p.Asn42Ser (N42S)**, TMD1 (Asn42 = "the most conserved residue in class A GPCRs" per the review) → **reduced surface expression**; W29C and N42S also impair receptor dimerization.
- **p.Leu303Pro (L303P)**, c.908T>C → novel heterozygous variant in a boy with mild bleeding (Bugert P et al., *Platelets* 2020;31(2):276–279, **PMID 31389738**).

A **p.Val241Gly (V241G)** variant (reported in secondary databases as impairing Gq coupling/calcium mobilization) appeared in search but I could **not confirm its primary reference (PMID)** this session; treat as unverified.

**"Second hit" / modifier concept (key to etiology):** The review states that "heterozygous loss of function TBXA2 [sic, TBXA2R] variants are insufficient alone to cause a clinical bleeding phenotype, but require other mild hemostatic defects" (PMID 30089223). Consistent with this, in the D304N and W29C pedigrees "pedigree members who were also heterozygous for these variants were asymptomatic" (PMID 30089223). In the L303P family, a co-existing mild thrombocytopenia (father) and TUBB1/β1-tubulin findings were reported as contributors (PMID 31389738).

**Environmental risk / protective factors, gene–environment interactions:** No disease-specific environmental risk, protective, or GxE factors were identified in the retrieved literature. The main non-genetic modifiers are iatrogenic/behavioral bleeding triggers (surgery, dental extraction) and **antiplatelet drugs** (aspirin, NSAIDs) that would additively impair the TXA2 pathway — plausible on mechanism but not formally studied in this disorder in the retrieved sources. **Not available / not applicable** otherwise.

---

## 3. Phenotypes

All phenotype data are from case reports/review (human clinical evidence). Frequencies are qualitative given the very small number of reported patients.

| Phenotype | Type | Characteristics | Suggested HPO term (verified via OLS4) |
|---|---|---|---|
| Easy bruising / ecchymoses | Clinical sign | Mild; onset infancy/childhood; reported in D304N index case ("bruising … since infancy", PMID 19828703/30089223) | `HP:0000978` (Bruising susceptibility) |
| Epistaxis (nosebleeds) | Symptom | Mild–moderate, prolonged/recurrent; "prolonged epistaxes since infancy" (D304N) | `HP:0000421` (Epistaxis) |
| Mucocutaneous bleeding | Clinical sign | Mild; characteristic feature across pedigrees | — |
| Post-surgical / post-dental-extraction bleeding | Clinical sign | Episodic, provoked; N42S case had "significant postoperative … bleeding" (PMID 30089223) | — |
| Gingival bleeding | Symptom | Reported in mucocutaneous spectrum | `HP:0000225` (Gingival bleeding) |
| Menorrhagia | Symptom | Reported in platelet-function bleeding disorders generally; plausible here | `HP:0000132` (Menorrhagia) |
| Reduced platelet aggregation to TXA2 agonist (U46619) and arachidonic acid | Laboratory abnormality | Consistent, defining lab feature; "absent or reduced aggregation to the synthetic TXA2 analog U46619" (PMID 30089223) | `HP:0030402` (Abnormal platelet aggregation) |
| Prolonged bleeding time | Laboratory abnormality | Variable | `HP:0003010` (Prolonged bleeding time) |
| Mild thrombocytopenia | Laboratory abnormality | Reported in the L303P family (~100 ×10⁹/L in several members, PMID 31389738); a co-factor, not universal | `HP:0001873` (Thrombocytopenia) |

**Onset:** Typically infancy/childhood (symptoms "since infancy" in the D304N case). **Severity:** mild, occasionally moderate. **Progression:** stable/episodic (provoked by hemostatic challenge), not progressive. **Quality-of-life impact:** Generally low given mild severity; no formal QoL (EQ-5D/SF-36) data were found for this disorder — **not available**.

---

## 4. Genetic / Molecular Information

**Causal gene:** `HGNC symbol TBXA2R`, NCBI Gene **6915**, cytogenetic location **19p13.3** (MedGen, retrieved). Encodes the thromboxane A2 receptor, a class A (rhodopsin-like) G-protein-coupled receptor with two splice isoforms, **TPα and TPβ**; the platelet-relevant and principally studied isoform is **TPα** (PMID 30089223 refers to "the α isoform of the thromboxane receptor (TPα receptor)"). (I did not retrieve the numeric HGNC/Ensembl/UniProt IDs this session, so I do not assert them.)

**Pathogenic variants and classification:**
- Variant **types**: in-frame/frameshift insertion (c.167dupG), and multiple **missense** substitutions (R60L, D304N, W29C, N42S, L303P). No large structural/chromosomal abnormality is associated — **not applicable**.
- **Functional consequences** (from PMID 30089223 and primary papers):
  - c.167dupG → quantitative **loss of function** via reduced receptor protein.
  - R60L → impaired **Gq coupling / signal transduction** with *normal ligand-binding affinity* — proposed **dominant-negative** mechanism (Hirata T et al., *J Clin Invest* 1994;94(4):1662–1667, **PMID 7929844**; Okuma M et al., *Pol J Pharmacol* 1996;48(1):77–82, **PMID 9112632**).
  - D304N → **abrogated ligand binding** (loss of function); in CHO-K1 cells "U46619 did not increase cytosolic free Ca2+ concentration, indicating loss of receptor function," and [3H]-SQ29548 binding was absent in D304N-expressing cells (abstract, PMID 19828703).
  - W29C, N42S → reduced surface expression and impaired dimerization (loss of function) (PMID 30089223).
- **ACMG/AMP classification & population allele frequency:** Not retrieved per-variant this session (ClinVar/gnomAD/VarSome not directly queried); the variants are rare/private to the reported families. The Gene is curated **green (high evidence)** on the Genomics England PanelApp "Bleeding and platelet disorders" panel and **amber (moderate)** on the Australian panel (per search). **Specific ACMG codes: not available.**
- **Origin:** **Germline**. No somatic/cancer association (COSMIC not applicable).

**Modifier genes:** The "second hit" model implicates co-inherited mild hemostatic defects, e.g. other coagulation genes; in the L303P family a **TUBB1** (β1-tubulin) R307H polymorphism and an unexplained paternal thrombocytopenia were described as contributors (PMID 31389738). MedGen notes the second hit may lie "in TBXA2R or in another coagulation gene."

**Epigenetics / chromosomal abnormalities:** No disease-specific epigenetic or cytogenetic findings were identified — **not available / not applicable**.

---

## 5. Environmental Information

No specific environmental agents, lifestyle factors, or infectious triggers cause this Mendelian disorder. On mechanism, **aspirin/NSAIDs and other antiplatelet agents** would be expected to compound the defect (they act on the same TXA2 pathway) and should be used cautiously — this is clinical inference, not a retrieved disease-specific study. Infectious agents: **not applicable**.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A germline **TBXA2R variant** (reduced expression, e.g. c.167dupG; or a coding substitution, e.g. R60L, D304N, W29C, N42S, L303P) **leads to** either fewer functional TPα receptors on the platelet surface or a receptor that is present but signaling-incompetent (PMID 30089223).
2. This **results in** a defective thromboxane A2 receptor on platelets (MedGen/OMIM 614009) — depending on the variant, via *reduced surface expression* (W29C, N42S, c.167dupG), *abrogated ligand binding* (D304N; PMID 19828703), or *impaired receptor–Gq coupling despite normal ligand binding* (R60L; PMID 7929844).
3. Upon platelet activation, TXA2 generated from arachidonic acid normally binds TPα; the defect **leads to** failure of receptor engagement of heterotrimeric G proteins. Per the review, "stimulation of Gq/11 and G12/13 heterotrimeric G proteins activates downstream signaling proteins including phospholipase C and RhoA to promote platelet activation" (PMID 30089223); the variants interrupt this step.
4. Reduced **Gq → phospholipase C** signaling **results in** blunted inositol-phosphate generation and **reduced cytosolic Ca²⁺ mobilization** (shown for R60L homozygotes as "a reduction in downstream TXA2-induced calcium signaling," PMID 30089223; and directly for D304N, where U46619 failed to raise cytosolic Ca²⁺, PMID 19828703).
5. Blunted Ca²⁺/RhoA signaling **leads to** impaired granule secretion (reduced ATP/dense-granule release) and impaired integrin activation, hence **reduced/absent platelet aggregation** to TXA2 analogs (U46619) and to arachidonic acid, with responses to other agonists (ADP, collagen) largely retained (PMID 19828703; 30089223).
6. Defective TXA2-driven platelet amplification **results in** impaired secondary aggregation and thrombus consolidation, which — **when combined with a second mild hemostatic defect** — manifests as the clinical **mild mucocutaneous bleeding tendency** (PMID 30089223). (Branch: a single heterozygous variant alone typically yields the in-vitro defect but clinically asymptomatic carriers — the "second-hit" branch determines whether bleeding is expressed.)

**Mechanistic notes by category:**
- **Molecular pathway:** TXA2 → TPα GPCR → **Gq/11 and G12/13** → phospholipase C / RhoA → Ca²⁺ and cytoskeletal activation. Suggested GO terms (verified OLS4): `GO:0004930` (G protein-coupled receptor activity); `GO:0007200` (phospholipase C-activating G protein-coupled receptor signaling pathway); `GO:0007204` (positive regulation of cytosolic calcium ion concentration); `GO:0070527` (platelet aggregation); `GO:0007596` (blood coagulation).
- **Protein dysfunction:** Position-specific — ICL1 (R60L, G-protein coupling), TM7/NPxxY (D304N, ligand binding, receptor activation), TM1 (W29C/N42S, folding/surface trafficking/dimerization). Mechanisms span loss of function (most), with R60L proposed to be **dominant-negative** (hypothesis from PMID 7929844, not definitively proven).
- **Cellular process:** Platelet activation/aggregation and dense-granule secretion.
- **Chemical entities:** `CHEBI:15627` (thromboxane A2), `CHEBI:15843` (arachidonic acid) — verified OLS4.
- **Immune/metabolic/fibrotic mechanisms, omics (transcriptomics/proteomics/metabolomics), single-cell/spatial/CRISPR screens:** **Not available / not applicable** — no such studies retrieved for this disorder.

---

## 7. Anatomical Structures Affected

- **Body system:** Hematologic / hemostatic system; the pathology is cellular rather than organ-destructive.
- **Primary cell type:** **Platelets** — `CL:0000233` (platelet, verified OLS4); their progenitors **megakaryocytes** — `CL:0000556` (megakaryocyte) are relevant to expression and to the co-existing thrombocytopenia seen in the L303P family.
- **Tissue/fluid:** **Blood** — `UBERON:0000178` (blood, verified OLS4).
- **Subcellular level:** TPα is a plasma-membrane GPCR; defective variants may be retained intracellularly (reduced surface expression for W29C/N42S). GO cellular-component CURIEs were not individually verified this session — suggested labels: plasma membrane; platelet dense granule (for the secretion defect). (I do not assert their numeric IDs, not having looked them up.)
- **Secondary organ involvement / lateralization:** None characteristic (bleeding sites — nose, gums, skin, surgical sites — are provoked, not fixed). **Not applicable.**

*(Note: the thromboxane A2 receptor has broader vascular/pulmonary roles — the mouse knockout showed altered hemodynamic responses (PMID 9835625) — but the human TBXA2R-platelet disorder is clinically confined to hemostasis in the retrieved reports.)*

---

## 8. Temporal Development

- **Onset:** Congenital/early (symptoms reported "since infancy"; childhood presentation typical). Onset pattern **insidious/chronic**.
- **Progression:** **Stable, non-progressive**, episodic bleeding provoked by hemostatic challenge (surgery, dental work, trauma, menstruation). Lifelong but mild.
- **Disease course:** Chronic, lifelong platelet-function defect; no "stages" apply. No remission/relapse pattern; no defined critical intervention window beyond peri-procedural prophylaxis. Natural-history cohort data: **not available** (too few patients).

---

## 9. Inheritance and Population

- **Inheritance pattern:** The review states the disorder (MIM #614009) "is an autosomal recessive or dominant disorder" (PMID 30089223); OMIM/MedGen classify BDPLT13 as a **susceptibility with autosomal dominant inheritance**. R60L was described in a **dominantly inherited** bleeding disorder (PMID 7929844) and has also been reported homozygous; most other variants are heterozygous.
- **Penetrance / expressivity:** **Incomplete penetrance** and variable expressivity are central features — heterozygous carriers frequently have the in-vitro platelet defect but are clinically asymptomatic ("pedigree members who were also heterozygous for these variants were asymptomatic," PMID 30089223). Clinical expression appears to require a **second hemostatic hit**.
- **Anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** No data retrieved — **not available**. Variants are private/rare.
- **Epidemiology (prevalence/incidence):** No quantitative prevalence or incidence figure could be retrieved (Orphanet and GARD pages were blocked/refused this session). Orphanet classifies it as a rare disease; only a handful of families are reported in the literature. **Prevalence: not available (classified "rare").**
- **Demographics:** No ethnic predilection, geographic clustering, sex ratio, or age distribution established in the retrieved sources — **not available**.

---

## 10. Diagnostics

- **Platelet function testing (central):** Light transmission aggregometry (LTA) / lumi-aggregometry showing **reduced or absent aggregation and dense-granule (ATP) secretion to the TXA2 analog U46619 and to arachidonic acid**, with preserved responses to ADP and collagen (PMID 19828703; patterns summarized PMID 30089223). The review reports aggregation tested with U46619 at 2.5–10 µM and arachidonic acid at ~0.5–1.5 mM (PMID 30089223). Suggested term: `HP:0030402` (Abnormal platelet aggregation).
- **Other labs:** Platelet count (may show mild thrombocytopenia in some families, PMID 31389738); bleeding time may be prolonged (`HP:0003010`). Exclude von Willebrand disease — note TBXA2R variants were found in patients *historically diagnosed as type 1 VWD* (Stockley J et al., *PLoS One* 2015;10(12):e0143913, **PMID 26630678**), underscoring overlap.
- **Specialized functional assays (research):** Radioligand binding ([3H]-SQ29548), heterologous expression in CHO-K1 cells with Ca²⁺ flux (used to characterize D304N, PMID 19828703; and R60L, PMID 7929844).
- **Genetic testing:** TBXA2R single-gene sequencing; inclusion in **bleeding/platelet-disorder NGS gene panels** (e.g. Genomics England PanelApp "Bleeding and platelet disorders," which lists TBXA2R green; GTR lists multiple tests). WES/WGS can detect the coding/frameshift variants. CMA/karyotype/FISH/mtDNA/repeat-expansion testing: **not applicable**.
- **Imaging / electrophysiology / biopsy:** Not applicable.
- **Differential diagnosis:** Type 1 von Willebrand disease (PMID 26630678); other inherited platelet-function disorders (e.g. P2Y12, TXA2-synthesis/TBXAS1 defects, Glanzmann thrombasthenia — distinguished by the agonist-specific aggregation pattern and normal GPIIb/IIIa); aspirin/NSAID effect.
- **Screening:** No population or newborn screening; **cascade genetic testing** of relatives is the relevant approach, with the caveat of low penetrance.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Normal life expectancy; this is a **mild** disorder with no disease-specific mortality reported. No survival statistics apply.
- **Morbidity:** Low — episodic mucocutaneous and peri-procedural bleeding; risk of excess bleeding with surgery/dental extraction and with antiplatelet drugs. No chronic organ disability reported.
- **Complications:** Provoked bleeding (post-surgical, post-partum, menorrhagia-related anemia possible); otherwise none characteristic.
- **Prognostic factors:** Presence/absence of a **second hemostatic defect** is the principal determinant of clinical expression (PMID 30089223). Formal prognostic models/biomarkers and QoL instruments: **not available**.

---

## 12. Treatment

No disease-specific approved therapy or clinical-trial program was identified; management follows **general inherited platelet-function-disorder principles** (clinical inference supported by the mild phenotype described in the sources). Suggested NCIT terms verified via OLS4.

- **Antifibrinolytics:** **Tranexamic acid** — `NCIT:C47765` (Tranexamic Acid) — for mucosal/dental/menstrual bleeding.
- **Desmopressin (DDAVP):** `NCIT:C61701` (Desmopressin) — used empirically in platelet-function disorders to shorten bleeding; efficacy in TBXA2R disorder not specifically established.
- **Platelet transfusion:** `NCIT:C15366` (Platelet Transfusion) — for severe bleeding or major surgery.
- **Recombinant activated factor VII** (eptacog alfa): `NCIT:C81125` (Eptacog Alfa) — rescue option in refractory platelet-disorder bleeding (general principle).
- **Avoidance** of aspirin/NSAIDs and other antiplatelet agents; peri-operative hemostatic planning; iron supplementation for bleeding-related anemia.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **Not applicable / none reported.**
- **Pharmacogenomics / personalized medicine:** None established for this disorder.
- **Experimental trials (NCT):** None specific identified this session.
- **Treatment response rates / adverse-event data:** No disorder-specific outcome data retrieved — **not available**.

---

## 13. Prevention

- **Primary prevention:** Not applicable (germline disorder). Preventive management = avoiding antiplatelet drugs and planning hemostatic cover before invasive procedures (tertiary prevention of bleeding complications).
- **Secondary prevention / screening:** **Cascade genetic testing** and counseling of relatives; no population screening.
- **Genetic counseling:** Important given dominant/recessive uncertainty and **incomplete penetrance** — carriers may be asymptomatic, which must be conveyed (PMID 30089223). Prenatal/PGD are theoretically possible but not indicated for so mild a condition in retrieved guidance.
- **Immunization / public-health / environmental interventions:** Not applicable.
- **Prophylaxis:** Peri-procedural tranexamic acid/desmopressin as above.

---

## 14. Other Species / Natural Disease

- **Orthologue / model species:** *Mus musculus* — `NCBITaxon:10090` (verified OLS4); the mouse gene is *Tbxa2r*.
- **Naturally occurring animal disease (OMIA/companion animals/wildlife):** No naturally occurring animal homolog disease was retrieved (OMIA not queried successfully) — **not available**.
- **Comparative biology / conservation:** The TXA2–TP receptor pathway is conserved; the mouse knockout recapitulates the human bleeding phenotype (see §15), supporting evolutionary conservation of mechanism.
- **Zoonotic potential / cross-species transmission:** Not applicable (non-infectious genetic disorder).

---

## 15. Model Organisms

**Principal model — thromboxane receptor (TP)-deficient mouse** (Thomas DW, Mannon RB, Mannon PJ, et al. "Coagulation defects and altered hemodynamic responses in mice lacking receptors for thromboxane A2." *J Clin Invest* 1998;102(11):1994–2001, **PMID 9835625**). Verbatim findings from the abstract:
- Viability/fertility: *"Tp-/- animals reproduce and survive in expected numbers, and their major organ systems are normal."*
- Receptor ablation: *"Thromboxane agonist binding cannot be detected in tissues from Tp-/- mice."*
- Bleeding phenotype: *"Bleeding times are prolonged in Tp-/- mice and their platelets do not aggregate after exposure to TXA2 agonists."*
- Agonist specificity: *"Aggregation responses after collagen stimulation are also delayed, although ADP-stimulated aggregation is normal."*
- Vascular response: U-46619 *"caused no hemodynamic effect in Tp-/- mice"*; mice were *"resistant to arachidonic acid-induced shock."*
- Summary: *"Tp-/- mice have a mild bleeding disorder and altered vascular responses to TXA2 and arachidonic acid."*

**Model characteristics:**
- **Type:** Mammalian knockout (gene-targeted *Tbxa2r*-null mouse).
- **Phenotype recapitulation:** Good for the human disorder's core features — prolonged bleeding time, absent aggregation to TXA2 agonists, preserved ADP response, mild bleeding (parallels the human agonist-specific aggregation defect).
- **Limitations:** Complete null models loss of function; it does not model the **heterozygous, incompletely penetrant, "second-hit"-dependent** human situation, nor variant-specific mechanisms (e.g. R60L dominant-negative coupling defect vs D304N binding loss). The mouse also exposes vascular/hemodynamic phenotypes not clinically prominent in the human platelet disorder.
- **Research applications:** TP receptor role in platelet aggregation, hemostasis, and cardiovascular TXA2 responses.

**In-vitro cell models:** **CHO-K1** heterologous expression systems were used to characterize variant function (Ca²⁺ flux, ligand binding) for D304N (PMID 19828703) and R60L (PMID 7929844) — in-vitro evidence. Mouse-database (MGI/IMPC) records and other organism models (zebrafish, etc.) were **not retrieved** this session.

---

## Consolidated Evidence / Citation List (retrieved this session)

| PMID | Citation | Role |
|---|---|---|
| **30089223** | Mundell SJ, Mumford A. TBXA2R gene variants associated with bleeding. *Platelets*. 2018;29(7):739–742. doi:10.1080/09537104.2018.1499888 | Primary review; variant list, mechanism, inheritance |
| **19828703** | Mumford AD, Dawood BB, Daly ME, et al. A novel thromboxane A2 receptor D304N variant that abrogates ligand binding in a patient with a bleeding diathesis. *Blood*. 2010;115(2):363–369. doi:10.1182/blood-2009-08-236976 | D304N case + functional study |
| **7929844** | Hirata T, Kakizuka A, Ushikubi F, Fuse I, Okuma M, Narumiya S. Arg60 to Leu mutation of the human thromboxane A2 receptor in a dominantly inherited bleeding disorder. *J Clin Invest*. 1994;94(4):1662–1667. doi:10.1172/JCI117510 | R60L original; dominant-negative hypothesis |
| **9112632** | Okuma M, Hirata T, Ushikubi F, Kakizuka A, Narumiya S. Molecular characterization of a dominantly inherited bleeding disorder with impaired platelet responses to thromboxane A2. *Pol J Pharmacol*. 1996;48(1):77–82 | R60L mechanistic follow-up |
| **31389738** | Bugert P, Fischer L, Althaus K, Knöfler R, Bakchoul T. Platelet dysfunction caused by a novel thromboxane A2 receptor mutation and congenital thrombocytopenia in a case of mild bleeding. *Platelets*. 2020;31(2):276–279. doi:10.1080/09537104.2019.1652264 | L303P case; second-hit/TUBB1 |
| **26630678** | Stockley J, Nisar SP, Leo VC, et al. Identification and characterization of novel variations in platelet GPCR genes in patients historically diagnosed with type 1 von Willebrand disease. *PLoS One*. 2015;10(12):e0143913. doi:10.1371/journal.pone.0143913 | TBXA2R variants overlapping VWD dx |
| **26297398** | Norman JE, Lee KR, Walker ME, et al. Low multiple electrode aggregometry platelet responses are not associated with non-synonymous variants in GPCR genes. *Thromb Res*. 2015;136(4):818–824. doi:10.1016/j.thromres.2015.08.005 | Negative GPCR-variant association |
| **9835625** | Thomas DW, Mannon RB, Mannon PJ, et al. Coagulation defects and altered hemodynamic responses in mice lacking receptors for thromboxane A2. *J Clin Invest*. 1998;102(11):1994–2001. doi:10.1172/JCI5116 | TP-knockout mouse model |

**Verified ontology CURIEs used (OLS4, this session):** `MONDO:0800446`, `MONDO:0800447`, `HP:0000421`, `HP:0000978`, `HP:0030402`, `HP:0003010`, `HP:0000132`, `HP:0000225`, `HP:0001873`, `CL:0000233`, `CL:0000556`, `UBERON:0000178`, `CHEBI:15627`, `CHEBI:15843`, `GO:0004930`, `GO:0007200`, `GO:0007204`, `GO:0070527`, `GO:0007596`, `NCIT:C47765`, `NCIT:C61701`, `NCIT:C15366`, `NCIT:C81125`, `NCBITaxon:10090`.

**Key data gaps (could not be retrieved this session):** quantitative prevalence/incidence (Orphanet/GARD blocked); ICD-10/ICD-11 and MeSH codes; per-variant ACMG classifications and gnomAD frequencies; numeric HGNC/Ensembl/UniProt and GO-cellular-component IDs; the primary reference for the putative V241G variant; OMIA animal-disease and MGI model-registry records. Sections above flag these as *not available* rather than filling from memory.

Sources (web): [MedGen C3279614](https://www.ncbi.nlm.nih.gov/medgen/C3279614); [PMC6183927 (review)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6183927/); [Genomics England PanelApp – TBXA2R](https://panelapp.genomicsengland.co.uk/panels/545/gene/TBXA2R/); [GARD/rarediseases.info.nih.gov record 17132](https://rarediseases.info.nih.gov/assets/singles/17132.json); [JCI 117510 (Hirata 1994)](https://www.jci.org/articles/view/117510); EBI Europe PMC and OLS4 APIs (identifiers verified as listed above).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1182/blood-2009-08-236976` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0143913` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1172/JCI5116` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:30089223`: "significant postoperative … bleeding"
  - Text part not found as substring: 'significant postoperative … bleeding'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:220443` (2 mentions)
- `OMIM:614009` (1 mention)

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0800447` (4 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `CL:0000556` (2 mentions)

23 of 26 terms resolved to a current term; the rest could not be looked up either way.