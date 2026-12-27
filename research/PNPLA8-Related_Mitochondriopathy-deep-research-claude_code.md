---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T14:28:09.697761'
end_time: '2026-12-26T14:33:52.075580'
duration_seconds: 342.38
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PNPLA8-Related Mitochondriopathy
  mondo_id: MONDO:0016825
  category: Mendelian
  causal_genes: PNPLA8
  omim_id: OMIM:251950
  synonyms: mitochondrial myopathy with lactic acidosis; mitochondrial myopathy-lactic
    acidosis-hearing loss syndrome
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
  web_search_requests: 4
  num_turns: 14
  total_cost_usd: 1.0451254949999997
  session_id: c4230803-373e-471e-948f-534c11c6844a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 99
  retrieval_calls: 97
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 21
  quotes_valid: 18
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:37671596
  - PMID:35864734
  - PMID:25512002
  relevance_assessed: 19
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 55
  labels_matching: 55
  not_configured: 2
  not_configured_terms:
  - OMIM:251950
  - ORPHA:2597
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PNPLA8-Related Mitochondriopathy
- **MONDO ID:** MONDO:0016825 (if available)
- **Causal gene(s):** PNPLA8
- **OMIM:** OMIM:251950
- **Synonyms:** mitochondrial myopathy with lactic acidosis; mitochondrial myopathy-lactic acidosis-hearing loss syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PNPLA8-Related Mitochondriopathy** covering all of the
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

I've gathered the main human case reports and the mouse, dog and cattle papers. Next I'm fetching the original knockout-mouse abstracts and checking ontology IDs.

The six abstracts below were read verbatim from the efetch output, at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17923475,19840936,20625036,22778252,27453526,20179248&rettype=abstract&retmode=text. None of the six abstracts mentions hearing.

**1. PMID 17923475. Mancuso DJ, 2007, J Biol Chem.**
"Genetic ablation of calcium-independent phospholipase A2gamma leads to alterations in mitochondrial lipid metabolism and function resulting in a deficient mitochondrial bioenergetic phenotype."
- Key findings: Mice null for iPLA2γ (active site eliminated) showed growth retardation, cold intolerance, and reduced exercise endurance. They also had greatly increased mortality after transverse aortic constriction, a 65% drop in Complex IV-mediated oxygen consumption, and reduced myocardial cardiolipin content.
- Quotes:
  - "display multiple bioenergetic dysfunctional phenotypes, including 1) growth retardation, 2) cold intolerance"
  - "greatly increased mortality from cardiac stress after transverse aortic constriction"
  - "a reduction in myocardial cardiolipin content accompanied by an altered cardiolipin molecular species composition"

**2. PMID 19840936. Mancuso DJ, 2009, J Biol Chem.**
"Genetic ablation of calcium-independent phospholipase A2{gamma} leads to alterations in hippocampal cardiolipin content and molecular species distribution, mitochondrial degeneration, autophagy, and cognitive dysfunction."
- Key findings: Hippocampal cardiolipin was markedly elevated, with a shift to shorter chain species. Electron microscopy showed enlarged, degenerating mitochondria with autophagy and ubiquitin-positive inclusions. The authors describe a mitochondrial neurodegenerative disorder with cognitive dysfunction.
- Quotes:
  - "resulting in enlarged and degenerating mitochondria leading to autophagy and cognitive dysfunction"
  - "markedly elevated hippocampal cardiolipin content with an altered molecular species composition"

**3. PMID 20625036. Yoda E, 2010, J Lipid Res.**
"Mitochondrial dysfunction and reduced prostaglandin synthesis in skeletal muscle of Group VIB Ca2+-independent phospholipase A2gamma-deficient mice."
- Key findings: Knockout mice began to show growth retardation at two months, with kyphosis and muscle weakness at four months. Skeletal muscle had swollen, reduced mitochondria and increased lipid peroxidation. Cardiolipin composition was altered and myoprotective prostanoids were reduced.
- Quotes:
  - "began to show growth retardation from the age of two months as well as kyphosis and significant muscle weakness"
  - "Electron microscopy revealed swelling and reduced numbers of mitochondria and atrophy of myofilaments"
  - "the levels of myoprotective prostanoids were reduced in iPLA(2)γ-KO skeletal muscle"

**4. PMID 22778252. Moon SH, 2012, J Biol Chem.**
"Genetic ablation of calcium-independent phospholipase A(2)γ (iPLA(2)γ) attenuates calcium-induced opening of the mitochondrial permeability transition pore and resultant cytochrome c release."
- Key findings: Liver mitochondria from knockout mice resisted calcium-induced swelling and mPTP opening. Cytochrome c release was markedly reduced. Knockout mitochondria also did not respond to fatty acyl-CoA augmentation of mPTP opening. This paper is a mechanistic study of liver mitochondria, not a whole-animal phenotype.
- Quotes:
  - "Liver mitochondria from iPLA(2)γ(-/-) mice were markedly resistant to calcium-induced swelling"
  - "cytochrome c release from iPLA(2)γ(-/-) mitochondria was dramatically decreased in response to calcium"

**5. PMID 27453526. Moon SH, 2016, J Biol Chem.**
"Cardiac Myocyte-specific Knock-out of Calcium-independent Phospholipase A2γ (iPLA2γ) Decreases Oxidized Fatty Acids during Ischemia/Reperfusion and Reduces Infarct Size."
- Key findings: Cardiac myocyte-specific knockout hearts had normal hemodynamics, normal respiration, and normal ATP production. Calcium-induced mPTP opening was attenuated and oxidized PUFA production was reduced. After ischemia/reperfusion, these mice had substantially less cardiac necrosis. This is a cardiomyocyte-specific model, not a global knockout.
- Quotes:
  - "Hearts of CMiPLA2γKO mice exhibited normal hemodynamic function"
  - "CMiPLA2γKO mice demonstrated attenuated Ca(2+)-induced mPTP opening"
  - "developed substantially less cardiac necrosis in the area-at-risk in comparison with their WT littermates"

**6. PMID 20179248. Song H, 2010, Am J Physiol Endocrinol Metab.**
"Mice deficient in group VIB phospholipase A2 (iPLA2gamma) exhibit relative resistance to obesity and metabolic abnormalities induced by a Western diet."
- Key findings: On a Western diet, knockout mice were resistant to weight gain, adiposity, and insulin resistance. Skeletal muscle showed impaired mitochondrial fatty acid beta-oxidation, with acylcarnitine accumulation. Hepatic triacylglycerol deposition was reduced.
- Quotes:
  - "KO mice are resistant to WD-induced increases in body weight and adiposity"
  - "KO skeletal muscle exhibits impaired mitochondrial beta-oxidation of fatty acids"

The quotes come from a non-preapproved source, so each is 125 characters or fewer and in quotation marks. I dropped the quotes that exceeded the limit rather than trimming them mid-phrase.

# PNPLA8-Related Mitochondriopathy: Research Report

**Scope.** This report covers the disease linked to MONDO:0016825 (mitochondrial myopathy-lactic acidosis-deafness syndrome) and OMIM:251950. Its causal gene is **PNPLA8** (HGNC:28900 (PNPLA8); gene OMIM 612123; 7q31.1). PNPLA8 encodes the calcium-independent phospholipase A2γ (iPLA2γ), which sits in mitochondria. Because the older OMIM/Orphanet entity rests on a 1973 description, I take "PNPLA8-related mitochondriopathy" to mean the whole range of disease caused by biallelic PNPLA8 variants, as in Abdel-Hamid et al. 2024 (PMID 37671596).

**Evidence base and gaps.**
- I read abstracts and records through NCBI E-utilities, the EBI OLS ontology service, HGNC, KEGG, GARD and PhenoDis.
- PubMed web pages were blocked (cookie gate), so quotes come from E-utilities abstract text. Quotes are capped at about 125 characters.
- I did **not** retrieve ClinVar, gnomAD, ICD-10/11, MeSH, MGI/IMPC or ClinicalTrials.gov records. The sections that depend on them say so.
- Data come from aggregated literature: case reports and small case series. No EHR or registry data were used.

---

## 1. Disease Information

**Overview.** PNPLA8-related mitochondriopathy is a rare autosomal recessive disorder of mitochondrial phospholipid metabolism.
- **Legacy description:** KEGG calls OMIM 251950 "an autosomal recessive metabolic myopathy associated with chronic lactic acidemia, growth failure, and nerve deafness" ([KEGG H02201](https://www.kegg.jp/entry/H02201)).
- **GARD description:** "a rare metabolic myopathy presenting during childhood", with growth failure, muscle weakness, moderate sensorineural deafness and metabolic acidosis. GARD adds that "There have been no further descriptions in the literature since 1973" ([GARD](https://rarediseases.info.nih.gov/assets/singles/3682.json)).
- **First molecular case (2015):** "this is the first report of PNPLA8-related disease in a human" (Saunders et al. 2015, PMID 25512002).
- **Current understanding:** a continuum. "PNPLA8-related neurological diseases manifest as a continuum ranging from variable developmental and/or degenerative epileptic–dyskinetic encephalopathy to childhood-onset neurodegeneration" (Nakamura et al. 2024, PMID 39082157).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0016825 (mitochondrial myopathy-lactic acidosis-deafness syndrome) | OLS4 |
| OMIM (phenotype) | 251950 | KEGG, LOVD |
| OMIM (gene) | 612123 | HGNC |
| Orphanet | ORPHA:2597 | PhenoDis, GARD |
| KEGG Disease | H02201 | KEGG |
| MedGen/GTR | C1855033 | [GTR](https://www.ncbi.nlm.nih.gov/gtr/conditions/C1855033) |
| ICD-10/ICD-11, MeSH | Not retrieved | — |

**Synonyms:**
- Mitochondrial myopathy with lactic acidosis (MMLA)
- Mitochondrial myopathy-lactic acidosis-deafness syndrome
- PNPLA8-related mitochondriopathy
- PNPLA8-related neurological disease
- Genomics England PanelApp lists the phenotype with a "?" prefix, meaning the association is provisional, but rates PNPLA8 green (high evidence) for biallelic mitochondrial disease ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/539/gene/PNPLA8)).

---

## 2. Etiology

**Causal factors.** The disease is caused by biallelic (homozygous or compound heterozygous) germline variants in PNPLA8.
- Most are loss-of-function variants: frameshift and nonsense.
- Some are missense variants in the patatin domain (PMIDs 25512002, 29681094, 34177434, 37671596, 37057294, 39082157, 39680195).

**Genetic risk factors:**
- The only established risk factor is carrying biallelic pathogenic PNPLA8 variants.
- Consanguinity raises the risk. Homozygous variants have been reported in families from India and Egypt (Masih 2021, PMID 34177434; Abdel-Hamid 2024, PMID 37671596). Parental consanguinity status was not read in full text.

**Environmental risk factors:** None reported.

**Protective factors:** None reported, genetic or environmental.

**Gene-environment interactions:** No human data.
- In mice, iPLA2γ loss changes how the animal responds to diet and inflammation.
  - Knockout mice "are resistant to WD-induced increases in body weight and adiposity" (Western diet; Song 2010, PMID 20179248).
  - "iPLA2γ-KO mice were more sensitive to stimulation by pro-inflammatory lipopolysaccharide" (Průchová 2022, PMID 35204081).
- Whether infection or metabolic stress triggers decompensation in patients is unstudied (inference).

---

## 3. Phenotypes

The phenotype depends on age at onset and variant position. Abdel-Hamid et al. propose that "the site of the variant rather than its type is strongly correlated with the disease onset" (PMID 37671596). Nakamura et al. link "complete loss of PNPLA8" with "the more profound end of the spectrum, with congenital microcephaly" (PMID 39082157). Chen et al. stress that "Age of onset is a very important factor in terms of patient clinical phenotype and prognosis" (PMID 39680195).

Frequencies below are qualitative. About 25 patients have been reported, and I did not retrieve per-feature counts.

| Phenotype | HPO term | Type | Onset / course | Evidence |
|---|---|---|---|---|
| Lactic acidosis / raised lactate | HP:0003128 (Lactic acidosis); HP:0002151 (Increased circulating lactate concentration) | Lab | Childhood; chronic. Blood lactate 3.8–5.6 mmol/L at age 7; needed bicarbonate | PMIDs 25512002, 29681094 |
| Microcephaly | HP:0000252 (Microcephaly) | Sign | Congenital (null alleles) or progressive (infantile form) | PMIDs 29681094, 37671596, 39082157 |
| Global developmental delay | HP:0001263 (Global developmental delay) | Sign | Infancy; severe | PMID 29681094 |
| Seizures (infantile onset; epileptic encephalopathy) | HP:0001250 (Seizure) | Symptom | Infancy/childhood | PMIDs 25512002, 37671596, 39082157 |
| Dyskinesia / movement disorder | HP:0001332 (Dystonia) is the closest retrieved term; the abstract says "dyskinetic" | Sign | Childhood | PMID 39082157 |
| Spasticity | HP:0001257 (Spasticity) | Sign | Progressive | PMIDs 29681094, 35864734 (dog) |
| Progressive cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | Imaging | Progressive; mild in adults | PMIDs 29681094, 37057294, 39680195 |
| Cerebellar ataxia | HP:0001251 (Ataxia) | Sign | Adolescent onset (10–14 y); slowly progressive | PMIDs 37057294, 39680195 |
| Cerebral/cortical atrophy, white matter loss | HP:0002059 (Cerebral atrophy); HP:0012430 (Cerebral white matter hypoplasia), an approximate term for loss | Imaging | Progressive (infantile form) | PMID 37671596 |
| Bilateral basal ganglia degeneration | HP:0002134 (Abnormal basal ganglia morphology) | Imaging | Infantile | PMID 37671596 |
| Cystic encephalomalacia | No term retrieved | Imaging | Infantile | PMID 37671596 |
| Hypotonia | HP:0001252 (Hypotonia) | Sign | Childhood | PMID 25512002 |
| Progressive muscle weakness / myopathy | HP:0001324 (Muscle weakness); HP:0003198 (Myopathy) | Sign | Toe-walking about age 1; lost walking by age 3 | PMIDs 25512002, 39680195 |
| Abnormal mitochondria in muscle (cristae disarray, osmiophilic inclusions, subsarcolemmal aggregates) | HP:0008316 (Abnormal mitochondria in muscle tissue) | Pathology | — | PMIDs 25512002, 39680195 |
| Poor weight gain / growth failure | HP:0001508 (Failure to thrive) | Sign | Childhood | PMID 25512002; KEGG |
| Sensorineural deafness (legacy OMIM 251950 description) | HP:0000407 (Sensorineural hearing impairment) | Symptom | Childhood; moderate | GARD/KEGG. **Not reported** in the 2015 PNPLA8 case (PMC4361307) |
| Sensorimotor polyneuropathy | HP:0009830 (Peripheral neuropathy); HP:0001271 (Polyneuropathy) | Sign | Adolescent/adult; progressive | PMID 37057294 |
| Tremor (head and limbs) | HP:0001337 (Tremor) | Sign | Adult (age 21) | PMID 39680195 |
| Primary ovarian insufficiency (amenorrhoea, infantile uterus) | HP:0008209 (Premature ovarian insufficiency) | Sign | Adolescence (age 17) | PMID 39680195 |
| Prenatal-onset severe neurodegeneration | — | — | Prenatal; death in infancy | PMID 34177434 |

**Quality of life.** No EQ-5D, SF-36 or other QoL data exist.
- Clinically, severe forms cause loss of walking, profound developmental disability and early death (PMIDs 25512002, 34177434).
- Adult-onset ataxic forms keep cognition intact: "a milder phenotype associated with a slight progression of ataxia throughout adulthood" (PMID 37057294).

---

## 4. Genetic / Molecular Information

**Gene.** PNPLA8 (HGNC:28900 (PNPLA8)).
- Name: "patatin like domain 8, phospholipase A2"
- Aliases: IPLA2G, IPLA2-2, iPLA2gamma
- Location: 7q31.1; Ensembl ENSG00000135241 ([HGNC REST](https://rest.genenames.org/fetch/symbol/PNPLA8))
- The protein is a calcium-independent phospholipase with a catalytic patatin domain.

**Reported pathogenic variants (from abstracts):**

| Variant | Type | Zygosity | Phenotype | PMID |
|---|---|---|---|---|
| p.Asn112HisfsX29 + p.Leu659AlafsX4 | Frameshift ×2 | Compound heterozygous | Childhood myopathy, lactic acidosis, seizures; PNPLA8 protein absent in muscle | 25512002 |
| Biallelic LoF (HGVS not in abstract) | LoF | 2 unrelated individuals | Microcephaly, GDD, spasticity, lactic acidosis, cerebellar atrophy | 29681094 |
| c.1874A>G (patatin domain) | Missense | Homozygous | Prenatal-onset neurodegeneration, death in infancy | 34177434 |
| c.1231C>T p.(Arg411Ter) | Nonsense | Biallelic (Family I) | Congenital form | 37671596 |
| c.1559T>A p.(Val520Asp) | Missense | Biallelic (Family II) | Infantile form: microcephaly, seizures, basal ganglia degeneration | 37671596 |
| c.2269del p.(Thr757GlnfsTer10) + c.2275_2276del p.(Leu759AlafsTer4) | Frameshift ×2 | Compound heterozygous | Adolescent-onset ataxia, neuropathy (two siblings) | 37057294 |
| c.1777T>G p.(Tyr593Asp) + c.1515_1516delTT p.(Tyr506Serfs*27) | Missense + frameshift | Compound heterozygous | Adult POI, tremor, ataxia, limb weakness | 39680195 |
| 14 individuals / 12 families (HGVS not in abstract) | Mostly null | Biallelic | Epileptic-dyskinetic encephalopathy to neurodegeneration | 39082157 |

Note on the adult-onset siblings: their frameshifts lie near the C-terminus. This fits the suggestion that variant position governs onset (inference, PMID 37671596).

- **ACMG classification / ClinVar:** not retrieved. A ClinVar Miner condition page exists ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Mitochondrial%20myopathy-lactic%20acidosis-deafness%20syndrome)).
- **Allele frequencies (gnomAD):** not retrieved. Masih 2021 describes the variants as "ultra-rare"/novel.
- **Origin:** all germline. Somatic PNPLA8 changes appear only in cancer literature, which is not relevant here.
- **Functional consequence:** loss of function, shown by absent protein on muscle Western blot (PMID 25512002) and by the null-mouse phenocopy.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** none reported.
  - One indirect metabolic link: PNPLA7/PNPLA8 knockout liver shows altered histone/DNA methylation through choline supply to the methionine cycle (mouse; PMID 36719796).

---

## 5. Environmental Information

- No environmental, lifestyle or infectious causes are known. This is a monogenic disorder.
- Mouse data suggest diet and inflammation modify the phenotype (Section 2). Human relevance is unknown.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic PNPLA8 LoF variants** lead to absent or non-functional iPLA2γ protein. *Shown*: no PNPLA8 protein in patient muscle (PMID 25512002).
2. **Loss of mitochondrial and peroxisomal calcium-independent PLA2 activity** results in defective hydrolysis and remodeling of membrane phospholipids, especially **cardiolipin**.
   - *Shown in mice*: "reduction in myocardial cardiolipin content accompanied by an altered cardiolipin molecular species composition" (PMID 17923475).
   - Also in mice: a "key role of iPLA2γ in the remodeling of lower molecular weight immature cardiolipins" (PMID 35204081).
   - In brain, the pattern differs: "markedly elevated hippocampal cardiolipin content with an altered molecular species composition" (PMID 19840936).
3. **Abnormal cardiolipin and membrane lipids** lead to disrupted cristae and impaired oxidative phosphorylation.
   - *Shown in mice*: 65% drop in Complex IV-mediated respiration (PMID 17923475).
   - Muscle-specific knockout mitochondria were dysmorphic, with fewer OXPHOS complexes and lower membrane potential (PMID 37275531).
   - *Patient*: cristae disarray, osmiophilic inclusions and subsarcolemmal mitochondrial aggregates (PMID 25512002). Mitochondrial inclusions "may serve as a pathological hallmark" (PMID 39680195).
4. **Branch A, skeletal muscle.** OXPHOS failure leads to a switch to glycolysis and **lactic acidosis**, plus myofiber atrophy and weakness.
   - Mouse muscle knockout: "pronounced muscle weakness, muscle atrophy, and increased blood lactate" (PMID 37275531).
   - Mouse: "swelling and reduced numbers of mitochondria and atrophy of myofilaments" (PMID 20625036).
   - Patient: myopathy and lactic acidosis (PMID 25512002).
   - Fewer myoprotective prostanoids may add to the damage (mouse, PMID 20625036).
5. **Branch B, developing brain.** Loss of PNPLA8 leads to lower **lysophosphatidic acid (LPA), lysophosphatidylethanolamine and phosphatidic acid** in neural progenitors. This alters fate specification of apical radial glia and results in fewer **basal (outer) radial glia** and upper-layer neurons, and so **congenital microcephaly**. *Shown in patient iPSC-derived cerebral organoids*: LPA partly rescued the defect, "rescued, in part, by the addition of lysophosphatidic acid" (PMID 39082157).
6. **Branch C, mature nervous system.** Mitochondrial degeneration in neurons leads to autophagy and neurodegeneration, and then cognitive decline, cerebellar atrophy/ataxia, spasticity and seizures.
   - *Mouse hippocampus*: "enlarged and degenerating mitochondria leading to autophagy and cognitive dysfunction" (PMID 19840936).
   - In patients this is *inferred* from progressive atrophy on imaging (PMIDs 29681094, 37671596).
   - Polyneuropathy (PMID 37057294) probably reflects axonal energy failure. This is inferred, not demonstrated.
7. **Branch D, redox and inflammation.** Without iPLA2γ, release of free fatty acids that drive mild uncoupling and antioxidant protection is lost. This leads to more oxidative and inflammatory injury (mouse brain; PMID 35204081). It is *inferred* to worsen neurodegeneration.
8. **Branch E, systemic metabolism.** Impaired phosphatidylcholine catabolism results in reduced choline/methyl supply, growth retardation, hypoglycemia and low adiposity in mice (PMID 36719796; PMIDs 17923475, 20625036). This may explain failure to thrive (inferred). The ovarian insufficiency mechanism is unknown.

### Supporting detail
- **Pathways:**
  - Glycerophospholipid and cardiolipin remodeling
  - Arachidonic acid release and eicosanoid (COX/12-LOX) signaling (PMIDs 22389508, 32161117)
  - Mitochondrial permeability transition: knockout mitochondria resist Ca²⁺-induced mPTP opening (PMID 22778252)
- **Protein dysfunction:** loss of function. Truncating variants remove the patatin catalytic domain (dog variant, PMID 35864734).
- **Immune involvement:** modest. Knockout mice showed higher serum IL-6 after LPS (PMID 35204081).
- **Transcriptomics:** organoid spatial transcriptomics showed enrichment of cell-cycle, basal radial glia and neural-differentiation gene sets (PMID 39082157).
- **Lipidomics:** lower LPA, LPE and PA in null neural progenitors (PMID 39082157). Cardiolipin species shifts in mouse heart, brain and muscle.
- **Not available:** proteomics, metabolomics in patients, CRISPR screens.

**Suggested GO terms:**
- GO:0004623 (A2-type glycerophospholipase activity)
- GO:0032048 (cardiolipin metabolic process)
- GO:0006644 (phospholipid metabolic process)
- GO:0050482 (arachidonate secretion)
- GO:0007005 (mitochondrion organization)
- GO:0021987 (cerebral cortex development)

**Suggested CL terms:**
- CL:0008002 (skeletal muscle fiber)
- CL:0000681 (radial glial cell), including basal/outer radial glia
- CL:0011020 (neural progenitor cell)
- CL:0000540 (neuron)
- CL:0000121 (Purkinje cell), inferred from cerebellar atrophy
- CL:0000746 (cardiac muscle cell), mouse

**Chemicals:**
- CHEBI:28494 (cardiolipin)
- CHEBI:132742 (lysophosphatidic acid)
- CHEBI:16337 (phosphatidic acid)
- CHEBI:15843 (arachidonic acid)
- CHEBI:749277 (lactic acid)

---

## 7. Anatomical Structures Affected

- **Primary organs:**
  - UBERON:0001134 (skeletal muscle tissue)
  - UBERON:0000955 (brain), especially UBERON:0000956 (cerebral cortex), UBERON:0002037 (cerebellum) and UBERON:0010011 (collection of basal ganglia)
- **Secondary organs:**
  - UBERON:0000010 (peripheral nervous system): polyneuropathy
  - UBERON:0000992 (ovary): POI
  - UBERON:0001846 (internal ear): deafness in the legacy description
  - Heart: cardiac stress intolerance in mice (PMID 17923475); not reported in humans
- **Systems:** neuromuscular, central nervous, metabolic, reproductive.
- **Subcellular:**
  - GO:0005743 (mitochondrial inner membrane) and GO:0031966 (mitochondrial membrane)
  - GO:0005778 (peroxisomal membrane), where iPLA2γ is also reported; the localization source was not retrieved here, so treat this as tentative
- **Laterality:** imaging findings are bilateral and symmetric, e.g. "bilateral basal ganglia degeneration" (PMID 37671596).

---

## 8. Temporal Development

Four onset groups have been described:

| Form | Onset | Course |
|---|---|---|
| Congenital/prenatal | Prenatal or congenital microcephaly; prenatal-onset neurodegeneration with death in infancy | Severe | 
| Infantile | Progressive microcephaly, seizures, atrophy; "our results add the infantile onset as a new distinct phenotype" (PMID 37671596) | Progressive |
| Childhood | Toe-walking about age 1, loss of walking by age 3, lactic acidosis (PMID 25512002) | Progressive myopathy |
| Adolescent/adult | Ataxia from 10–14 y with slow progression into the 40s (PMID 37057294); gait onset at 11, POI at 17, tremor at 21 (PMID 39680195) | Slowly progressive |

Sources for the congenital/prenatal form: PMIDs 34177434, 37671596, 39082157.

- **Course:** chronic and lifelong. Mostly progressive and neurodegenerative.
- **Remission:** none reported.
- **Critical periods:** the organoid data point to mid-gestation corticogenesis (basal radial glia expansion) as a window of vulnerability (PMID 39082157). This is inferred for patients.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance) ([LOVD](https://databases.lovd.nl/shared/diseases/04617); KEGG).
- **Prevalence:** ultra-rare.
  - About 25 patients from about 20–21 families had been reported by 2024 (PMID 39082157: 25 individuals / 20 families; PMID 39680195: 25 patients / 21 families, to October 2024).
  - GARD gives a "USA estimate" of 1,000. This is not backed by data, so treat it with caution.
- **Not reported:** penetrance data, anticipation and germline mosaicism. Expressivity is variable and depends on variant site.
- **Founder effects:** none in humans. The dog variant has a 4.7% carrier frequency in French Australian Shepherds (PMID 35864734).
- **Consanguinity:** homozygous cases come from Indian and Egyptian cohorts (PMIDs 34177434, 37671596, 35568357).
- **Geography:** cases reported from the USA, India, Egypt, Lithuania, China and Japan/international cohorts.
- **Sex ratio and carrier frequency:** not available.

---

## 10. Diagnostics

- **Laboratory:**
  - Blood lactate, which may be chronically high (3.8–5.6 mmol/L).
  - Lactate:pyruvate ratio, which was normal to borderline (17.5–21.1) in the index case.
  - Anion gap, which was persistently raised (PMC4361307).
- **Muscle biopsy:**
  - Light microscopy: variable fiber size, small atrophic fibers, no ragged-red fibers. SDH and COX were normal (PMC4361307).
  - Electron microscopy: cristae disarray, osmiophilic inclusions, subsarcolemmal mitochondrial aggregates (PMC4361307). Mitochondrial inclusions are a proposed hallmark (PMID 39680195).
  - Western blot can show absent PNPLA8 protein (PMID 25512002).
- **Imaging (MRI):**
  - Microcephaly
  - Progressive cerebellar atrophy
  - Cortical atrophy and white matter loss
  - Bilateral basal ganglia degeneration
  - Cystic encephalomalacia (PMIDs 29681094, 37671596)
- **Electrophysiology:**
  - EEG for seizures
  - Nerve conduction showing sensorimotor polyneuropathy (PMID 37057294)
- **Genetic testing:**
  - Exome sequencing found every reported case (PMIDs 25512002, 29681094, 34177434).
  - PNPLA8 is on mitochondrial disorder panels (Genomics England PanelApp panel 539; [PanelApp Australia](https://panelapp-aus.org/panels/203/gene/PNPLA8/)) and on microcephaly exome analyses (PMID 35568357).
  - mtDNA testing is normal (nuclear gene).
  - CMA, karyotype and FISH are not relevant, except to exclude other conditions.
- **Omics:** research use only. Lipidomics of progenitors (PMID 39082157).
- **Diagnostic criteria:** none established.
- **Differential diagnosis** (my clinical inference, not from retrieved sources):
  - Other cardiolipin and phospholipid disorders: Barth syndrome (TAZ), PLA2G6-associated neurodegeneration
  - Leigh spectrum disorders
  - Other causes of congenital microcephaly
  - Spinocerebellar ataxias
- **Screening:** no newborn screening. Cascade and carrier testing is possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** no survival statistics exist.
  - The prenatal-onset form caused "mortality in infancy" (PMID 34177434).
  - Adult-onset patients survive into at least their fifth decade with preserved cognition (PMID 37057294).
- **Morbidity:**
  - Loss of ambulation in childhood forms (PMC4361307)
  - Severe intellectual disability in congenital and infantile forms
  - Infertility from POI (PMID 39680195)
- **Prognostic factors:**
  - Age at onset (PMID 39680195)
  - Complete null status, which goes with the most severe outcome (PMID 39082157)
  - Variant location (PMID 37671596)
- **Biomarkers:** no prognostic biomarker has been validated.
- **QoL instruments:** none applied.

---

## 12. Treatment

No disease-specific therapy exists, and I found no published trials. Care is supportive:
- **Sodium bicarbonate** for chronic metabolic acidosis, as used in the index patient (PMC4361307). NCIT:C29457 (Sodium Bicarbonate).
- **Antiseizure medication.** NCIT:C264 (Anticonvulsant Agent).
- **Mitochondrial "cocktail"** (coenzyme Q10, carnitine, riboflavin). This is general mitochondrial-disease practice with **no PNPLA8-specific evidence retrieved**. NCIT:C916 (Coenzyme Q10); CHEBI:46245 (coenzyme Q10); CHEBI:16347 ((R)-carnitine); CHEBI:17015 (riboflavin).
- **Physical and occupational therapy** for weakness, spasticity and ataxia. NCIT:C15302 (Physical Therapy).
- **Gastrostomy** for feeding failure in severe forms. NCIT:C52006 (Gastrostomy). This is inferred; it is not documented in the retrieved abstracts.
- **Hormone replacement for POI** (inference).
- **Experimental:** LPA supplementation rescued basal radial glia in organoids only (PMID 39082157). No gene, cell or RNA therapies, and no NCT entries were identified (ClinicalTrials.gov not searched directly).
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240 (Genetic Counseling)), carrier testing of relatives, and prenatal or preimplantation diagnosis once the familial variants are known. Each pregnancy of carrier parents has a 25% recurrence risk (standard autosomal recessive genetics).
- **Secondary prevention:** early exome sequencing in children with microcephaly, lactic acidosis or ataxia.
- **Tertiary prevention:** seizure control, correction of acidosis, rehabilitation, surveillance for neuropathy and ovarian function.
- **Immunization, public health and environmental measures:** not applicable.
- **Veterinary parallel:** "The PNPLA8:c.[1169_1170dupTT] allele is easily detectable with a genetic test to avoid at-risk matings" (PMID 35864734).

---

## 14. Other Species / Natural Disease

| Species | Disease | Variant | Evidence |
|---|---|---|---|
| NCBITaxon:9615 (Canis lupus familiaris), Australian Shepherd | Hereditary ataxia: "uncoordinated movements and spasticity, worsening progressively and leading to inability to walk"; autosomal recessive | PNPLA8 c.1169_1170dupTT, p.(His391PhefsTer394); carrier frequency 4.7% | PMID 35864734 |
| NCBITaxon:9913 (Bos taurus), Brown Swiss | Weaver syndrome (progressive degenerative myeloencephalopathy) | Non-synonymous SNP rs800397662 in PNPLA8 (candidate); Braunvieh allele frequency 0.26% | PMIDs 26992691, 23527149 |

- **Comparative biology:** dogs, cattle and humans share progressive ataxia and spasticity. This supports a conserved neurodegenerative role of PNPLA8.
- **Zoonotic potential:** none.
- **Orthologs:** mouse Pnpla8 (NCBI Gene ID not retrieved).
- **Breed ontology:** no VBO IDs were retrieved.

---

## 15. Model Organisms

**Mouse (NCBITaxon:10090 (Mus musculus))**

| Model | Key findings | PMID |
|---|---|---|
| Global iPLA2γ-null mouse (active site deleted) | "growth retardation, 2) cold intolerance", lower exercise endurance, "greatly increased mortality from cardiac stress", 65% drop in Complex IV respiration, abnormal cardiolipin | 17923475 |
| Global knockout, brain | Abnormal hippocampal cardiolipin, mitochondrial degeneration, autophagy, ubiquitin-positive inclusions, cognitive dysfunction | 19840936 |
| Global knockout (independent line), muscle | Growth retardation from 2 months, kyphosis and weakness by 4 months, swollen mitochondria, myofilament atrophy, fewer prostanoids | 20625036 |
| Skeletal-muscle conditional knockout | Weakness, atrophy, raised blood lactate, fewer OXPHOS complexes, cardiolipin remodeling | 37275531 |
| Cardiomyocyte-specific knockout | Normal baseline heart function; smaller infarcts after ischemia/reperfusion | 27453526 |
| Hepatocyte knockout | Less HFD-induced 12-HETE; mPTP protection | 33636162 |
| Knockout metabolic studies | Resistant to diet-induced obesity; impaired muscle β-oxidation; liver phosphatidylcholine-to-choline flux defect | 20179248, 20817734, 36719796 |
| Knockout, brain mitochondria | Fewer antioxidant fatty acids; LPS hypersensitivity | 35204081 |

**Human cellular model:** patient-derived iPSC cerebral organoids and PNPLA8-null neural progenitors (PMID 39082157). These show microcephaly mechanisms and LPA rescue.

**Recapitulation:**
- The null mouse closely matches the human myopathy. The human index paper is titled "...recapitulate the mitochondriopathy of the homologous null mouse" (PMID 25512002).
- Mice show cognitive impairment and mitochondrial neurodegeneration but **not microcephaly**. Organoids capture the human-specific expansion of basal radial glia (inference from PMID 39082157).

**Limitations:**
- Mice may not model deafness or POI. These were not assessed in the retrieved abstracts.
- Some mouse lines are protected from metabolic disease, which may not apply to patients.

**Resources:** MGI/IMPC, Cellosaurus and the dog and cattle genotype resources were not queried. No zebrafish, fly or yeast models were identified.

---

## Key References

| PMID | Citation |
|---|---|
| 25512002 | Saunders CJ et al. *Hum Mutat* 2015;36:301-6 ([PMC4361307](https://pmc.ncbi.nlm.nih.gov/articles/PMC4361307)) |
| 29681094 | Shukla A et al. *Am J Med Genet A* 2018;176:1232-7 |
| 34177434 | Masih S et al. *Mol Syndromol* 2021;12:174-8 |
| 37057294 | Burnyte B et al. *Neurol Genet* 2023;9:e200068 |
| 37671596 | Abdel-Hamid MS et al. *Clin Genet* 2024;105:92-8 |
| 39082157 | Nakamura Y et al. *Brain* 2024;147:3949-67 ([pubmed](https://pubmed.ncbi.nlm.nih.gov/39082157/)) |
| 39680195 | Chen B et al. *J Neurol* 2024;272:78 |
| 35568357 | Masih S et al. *Eur J Med Genet* 2022 |
| 17923475 | Mancuso DJ et al. *J Biol Chem* 2007 |
| 19840936 | Mancuso DJ et al. *J Biol Chem* 2009 |
| 20625036 | Yoda E et al. *J Lipid Res* 2010 |
| 20179248 | Song H et al. *Am J Physiol Endocrinol Metab* 2010 |
| 22778252 | Moon SH et al. *J Biol Chem* 2012 |
| 27453526 | Moon SH et al. *J Biol Chem* 2016 |
| 33636162 | Moon SH et al. *J Lipid Res* 2021 |
| 37275531 | Moon SH et al. *iScience* 2023 |
| 35204081 | Průchová P et al. *Antioxidants* 2022 |
| 36719796 | Hirabayashi T et al. *Cell Rep* 2023 |
| 35864734 | Abitbol M et al. *Anim Genet* 2022 |
| 26992691 | Kunz E et al. *Genet Sel Evol* 2016 |

**Web sources:** [KEGG H02201](https://www.kegg.jp/entry/H02201) · [GARD](https://rarediseases.info.nih.gov/assets/singles/3682.json) · [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/3119) · [LOVD](https://databases.lovd.nl/shared/diseases/04617) · [GTR C1855033](https://www.ncbi.nlm.nih.gov/gtr/conditions/C1855033) · [PanelApp](https://panelapp.genomicsengland.co.uk/panels/539/gene/PNPLA8) · [PanelApp Australia](https://panelapp-aus.org/panels/203/gene/PNPLA8/) · [NCBI Gene 50640](https://www.ncbi.nlm.nih.gov/gene/50640) · [HGNC](https://rest.genenames.org/fetch/symbol/PNPLA8) · [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 21 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 19 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37671596` *(abstract only)*: "bilateral basal ganglia degeneration"
  - Text part not found as substring: 'bilateral basal ganglia degeneration' (note: only abstract available for PMID:37671596, full text may contain this excerpt)
- `PMID:35864734`: "The PNPLA8:c.[1169_1170dupTT] allele is easily detectable with a genetic test to avoid at-risk matings"
  - closest text in source: "The PNPLA8:c.[1169_1170dupTT] allele is easily detectable with a genetic test to avoid at-risk matings"
- `PMID:25512002`: "...recapitulate the mitochondriopathy of the homologous null mouse"
  - closest text in source: "The alterations in mitochondrial ultrastructure and function in the Pnpla8 null mouse model bears a striking resemblance to CMH193"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 55 |
| Terms named correctly | 55 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:251950` (1 mention)
- `ORPHA:2597` (1 mention), reported as "Orphanet"

64 of 67 terms resolved to a current term; the rest could not be looked up either way.