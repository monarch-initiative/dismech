---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:48:10.593555'
end_time: '2026-12-16T17:53:45.810453'
duration_seconds: 335.22
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 72 With Autoinflammation
  mondo_id: MONDO:0033551
  category: Mendelian
  causal_genes: NCKAP1L
  omim_id: OMIM:618982
  synonyms: IMD72; HEM1 deficiency; NCKAP1L deficiency; HEM1 actin immunodysregulatory
    disorder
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
  web_search_requests: 3
  num_turns: 13
  total_cost_usd: 1.046682485
  session_id: 7e34b7f3-dcca-4800-8743-5c8772a3d42b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 126
  retrieval_calls: 124
  assistant_text_blocks: 2
citation_count: 7
reference_validation:
  total_references: 18
  verified: 17
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.056
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32647003
  relevance_assessed: 17
  on_topic: 15
  unresolved_references:
  - DOI:10.3389/fimmu.2024.1402139
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 81
  verified: 80
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 72 With Autoinflammation
- **MONDO ID:** MONDO:0033551 (if available)
- **Causal gene(s):** NCKAP1L
- **OMIM:** OMIM:618982
- **Synonyms:** IMD72; HEM1 deficiency; NCKAP1L deficiency; HEM1 actin immunodysregulatory disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 72 With Autoinflammation** covering all of the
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

I'm still collecting sources. Next I'll get the newer case reports, the mouse model papers, and the ontology IDs.

**Interpretation:** This report covers MONDO:0033551 (immunodeficiency 72 with autoinflammation), OMIM 618982, caused by biallelic loss-of-function variants in **NCKAP1L** (HGNC:4862; previous symbol HEM1; OMIM 141180), which encodes HEM1, the blood-cell-specific subunit of the WAVE regulatory complex. No disease of a similar name with a different gene was used.

**Retrieval limits:** OMIM (HTTP 403), Orphanet (anti-bot page), ClinVar and the PubMed article pages (browser checks) could not be read in this session. So this report has no OMIM clinical synopsis, no ORPHA code, no ClinVar classification counts and no gnomAD frequencies. The PMIDs, titles and abstracts were confirmed through the PubMed search results page and the Europe PMC API, and the full texts were read on PMC. Long abstract quotes were shortened to fragments of at most 125 characters, because of how the text was fetched.

---

# Immunodeficiency 72 with Autoinflammation (HEM1 / NCKAP1L deficiency)

## 1. Disease information

**Overview.** IMD72 is an autosomal recessive inborn error of immunity. Its features are:
- recurrent bacterial and viral infections;
- lymphoproliferation (hepatosplenomegaly, lymphadenopathy);
- allergic (atopic) disease;
- autoimmunity, including lupus-like disease;
- in some patients, hyperinflammation that meets the criteria for hemophagocytic lymphohistiocytosis (HLH).

It was first reported in 2020 in three back-to-back papers:
- Cook et al., *Science*, PMID 32647003;
- Salzer et al., *Sci Immunol*, PMID 32646852;
- Castro et al., *J Exp Med*, PMID 32766723.

The 2022 NIH review (Cook, Lenardo & Freeman, *J Clin Immunol* 42:1583–1592, PMID 35869404, PMC9700602) calls it the "HEM1 actin immunodysregulatory disorder". It states that "HEM1 deficiency … has been reported in nine individuals from seven kindreds."

Castro et al. (PMID 32766723) summarise it as: "Biallelic mutations in NCKAP1L, a regulator of the actin cytoskeleton, cause immunodeficiency, lymphoproliferation, and hyperinflammation with features of HLH."

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0033551 (immunodeficiency 72 with autoinflammation), confirmed in OLS |
| OMIM, phenotype | 618982 (given in the template; page not accessible) |
| OMIM, gene | 141180 (NCKAP1L), from the HGNC record |
| HGNC | HGNC:4862 (NCKAP1L) |
| NCBI Gene | 3071 |
| Ensembl | ENSG00000123338 |
| UniProt | P55160 |
| Chromosome location | 12q13.13-q13.2 |
| Orphanet, ICD-10/11, MeSH | Not retrieved. ICD-10 would fall under the general immunodeficiency codes (unverified). |

**Synonyms:** IMD72; HEM1 deficiency; NCKAP1L deficiency; HEM1 actin immunodysregulatory disorder (PMID 35869404); "familial hyperinflammatory immunodeficiency with features of HLH" (the term used by Castro et al.).

**Source of evidence:** All evidence comes from individual case reports and small case series, about 12 patients in total. There are no registries or EHR-based cohorts.

## 2. Etiology

**Causal factors**
- Germline biallelic NCKAP1L variants cause the disease.
- Most variants either destabilise HEM1 and the whole WAVE regulatory complex, or stop the complex being activated by Arf1 (PMID 32647003).
- There is no environmental cause.

**Genetic risk factors**
- Homozygosity, mostly from consanguinity. The reported families include:
  - a consanguineous Iranian family;
  - a Saudi family whose parents were first cousins (PMID 32766723);
  - a pedigree with consanguinity marked in the figure (PMID 32646852).
- No modifier genes have been reported.

**Environmental triggers that modify the disease**
- Infections can trigger hyperinflammation or HLH: EBV-induced HLH was reported in a sibling pair (Thalhammer et al., 2026, PMID 42169992).
- Live BCG vaccine caused BCG lymphadenitis in Castro's patient 1 (PMID 32766723).

**Protective factors and gene–environment interactions:** None reported. Severity varies within families, for example between the siblings in PMIDs 32646852 and 42169992, which suggests unknown modifiers or environmental influences (this is an inference).

## 3. Phenotypes

Frequencies below come from Table 1 of the review of 9 patients (PMID 35869404) unless stated otherwise. Onset is usually in infancy: the 2024 review summary says most patients present in the first year (PMID 39026677). Onset ranges from fetal or neonatal (PMID 43082233) to age 5 (Castro's patient 2).

| Phenotype | HPO term | Frequency | Notes and source |
|---|---|---|---|
| Recurrent infections (bacterial and viral; skin, respiratory, ear) | HP:0002718 (Recurrent bacterial infections); HP:0004429 (Recurrent viral infections); HP:0001581 (Recurrent skin infections) | 9/9 | "recurrent bacterial and viral skin infections" and "severe respiratory infections" (PMID 32647003) |
| Pneumonia, bronchiectasis | HP:0002090 (Pneumonia); HP:0002110 (Bronchiectasis) | several | Cook patients 1.1 and 2.2; Castro patient 2 (PMIDs 32647003, 32766723) |
| Interstitial lung disease | HP:0006515 (Interstitial pneumonitis) | in the review text | PMID 35869404 |
| Recurrent otitis media and sinusitis, eardrum perforation | HP:0000403 (Recurrent otitis media); HP:0011108 (Recurrent sinusitis) | several | PMIDs 32646852, 32766723 |
| Skin abscesses | HP:0031292 (Cutaneous abscess) | Salzer patient 2 | PMID 32646852 |
| Splenomegaly | HP:0001744 (Splenomegaly) | 7/9 | PMID 35869404 |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | 6/9 | PMID 35869404 |
| Lymphadenopathy | HP:0002716 (Lymphadenopathy) | 4/9 | PMID 35869404 |
| Atopic disease (eczema, asthma, food allergy) | HP:0000964 (Eczematoid dermatitis); HP:0002099 (Asthma); HP:0500093 (Food allergy) | 5/9 atopic | Which atopic features each patient had is not itemised in the retrieved text |
| HLH (fever, hepatosplenomegaly, high ferritin and triglycerides, hemophagocytosis) | HP:0012156 (Hemophagocytosis); HP:0003281 (Increased circulating ferritin concentration); HP:0002155 (Hypertriglyceridemia); HP:0001945 (Fever) | 3/9 met HLH criteria | Castro patient 1: ferritin 1,190 ng/ml, triglycerides 1,140 mg/dl, sIL-2R 3,202 U/ml. Castro patient 2: hemophagocytosis in marrow and liver |
| Autoimmunity: SLE, lupus nephritis class III, anti-dsDNA, ANA | HP:0002960 (Autoimmunity); HP:0003493 (Antinuclear antibody positivity); HP:0000099 (Glomerulonephritis) | autoantibodies 3/9 | Salzer patient 1: SLE by ACR criteria, anti-dsDNA positive; Castro patient 1: ANA 1/1,280 |
| Nephrotic syndrome | HP:0000100 (Nephrotic syndrome) | 1 | Treated with rituximab (PMID 35869404) |
| Hepatic fibrosis | HP:0001395 (Hepatic fibrosis) | reported | PMID 35869404 |
| Failure to thrive | HP:0001508 (Failure to thrive) | 2 | Salzer patient 1: height and weight below the 3rd centile |
| Poor specific antibody response | HP:0032140 (Decreased specific antibody response to vaccination) | 6/9 | PMID 35869404 |
| High IgG; high IgE | HP:0003237 (Increased circulating IgG concentration); HP:0003212 (Increased circulating IgE concentration) | 5/9; 4/9 | Castro patient 1: IgM >1,000 mg/dl |
| Low CD4:CD8 ratio, fewer naive T cells | HP:0033222 (Inverted CD4:CD8 ratio); HP:0410378 (Decreased naive CD4+ T cell proportion) | 4/9; 6/9 | T-cell exhaustion signature (PMID 32766723) |
| High B cells, more CD21-low B cells | No HPO term found for CD21-low B cells | B cells high 6/9 | PMID 32646852 |
| Low NK cells | HP:0040089 (Abnormal total natural killer cell count) | 3/9 | PMID 32647003 |
| High white cells, lymphocytes and monocytes; anaemia; cytopenias | HP:0001974 (Increased total leukocyte count); HP:0012311 (Increased total monocyte count); HP:0001903 (Anemia); HP:0001873 (Thrombocytopenia) | Castro cases | White cells up to 85,500/µl (patient 1); pancytopenia (patient 2) |
| Fetal hydrops, "blueberry muffin" rash (extramedullary blood formation), liver injury | No HPO term found for blueberry muffin rash | 1 neonate and 1 fetus | Fatal at 30 days (PMID 43082233) |

**Inheritance and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0003593 (Infantile onset).

**Quality of life:** No formal quality-of-life data (EQ-5D, SF-36) exist. The burden comes from chronic infections, long-term immunosuppression and hearing loss after eardrum perforation (PMID 32646852).

## 4. Genetic and molecular information

**Gene:** NCKAP1L (HGNC:4862), transcript NM_005337.5, 31 exons (PMID 35869404). It is expressed only in blood-forming cells.

**Reported variants** (NM_005337; from Table 1 of PMID 35869404 and the primary papers)

| Variant | Type | State | Families | Effect |
|---|---|---|---|---|
| c.1076C>T p.(Pro359Leu) | missense | homozygous | Cook patient 1.1 | loss of the WAVE complex |
| c.1076C>T / c.1555G>C p.(Pro359Leu)/p.(Val519Leu) | missense | compound heterozygous | Cook patients 2.1 and 2.2 (siblings) | loss of the WAVE complex |
| c.1111A>G p.(Met371Val) | missense | homozygous | Cook patient 3.1 | WAVE complex levels normal, but Arf1 binding and complex activation lost |
| c.773G>T p.(Arg258Leu) | missense | homozygous | Cook patient 4.1 | loss of the WAVE complex |
| c.385C>T p.(Arg129Trp) | missense | homozygous | Salzer patients 1 and 2 | WAVE complex destabilised; variant absent from ExAC and gnomAD |
| c.421G>T p.(Val141Phe) | missense | homozygous | Castro patient 1 | no HEM1 or WAVE2 protein |
| c.2862+1G>A (review table) / c.2821+1G>A (Castro figure legend, as extracted) | splice donor, exon 26 skipped | homozygous | Castro patient 2 | no HEM1 or WAVE2 protein. The two sources disagree on the position; check the original. |
| c.843G>A p.(Trp281*) | nonsense | homozygous | Evrard 2026 (PMID 43082233) | predicted to abolish HEM1; fatal in the neonatal period |

Variants in the Thalhammer 2026 siblings (PMID 42169992) were not retrievable.

- **Classification:** ClinVar and ACMG classifications were not retrieved. In the papers, the variants are rare, at conserved residues and predicted damaging, and the missense variants are absent as homozygotes in gnomAD (PMIDs 32647003, 32646852). Gene pLI is 0.85 (PMID 32646852).
- **Mechanism:** All variants are germline and cause loss of function, either by losing the protein or by blocking activation. There is no evidence of gain of function or dominant-negative effects. Heterozygous carriers are reported as healthy.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental information

There is no environmental cause. Infections are the main triggers or complications:
- EBV-driven HLH (PMID 42169992);
- BCG infection after vaccination (PMID 32766723);
- bacterial skin and respiratory infections.

No lifestyle or toxic factors are known.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic NCKAP1L loss-of-function variants **lead to** loss or instability of HEM1 protein. This was shown in patient PBMCs, B-lymphoblastoid cell lines and T cells (PMIDs 32647003, 32646852, 32766723).
2. Loss of HEM1 **results in** loss of the whole WAVE regulatory complex: HEM1, CYFIP1 and WAVE2 all disappear. The Met371Val variant is the branch point: it leaves the complex intact but **prevents** Arf1 binding and activation of the complex (PMID 32647003).
3. A missing or inactive WAVE complex **leads to** failed Arp2/3-driven branched actin polymerisation. Cells have less cortical F-actin and cannot form lamellipodia (PMIDs 32646852, 32647003).
4. **Branch A, cytoskeleton and migration:** defective cell spreading, immune synapse formation and leading edges **lead to** poor T-cell activation (lower CD69 and CD25), slower migration of T cells and neutrophils, and NK-cell synapse defects. These **result in** infections (PMIDs 32647003, 32766723). Zebrafish nckap1l knockdown also disrupts neutrophil migration.
5. **Branch B, loss of cortical actin control:** with less cortical actin, perforin, granzymes and cytokines are secreted without control. This **leads to** immune hyperresponsiveness and cytokine overproduction, and a JAK inhibitor blocked this release in vitro (PMID 32647003). Linking this to clinical HLH is an inference.
6. **Branch C, mTORC2 signalling:** HEM1, but not WAVE2, binds RICTOR. Loss of HEM1 **blocks** mTORC2-dependent AKT Ser473 phosphorylation. This **leads to** poor T-cell proliferation and effector function, which adds to immunodeficiency (PMID 32647003, from the extracted summary of the full text). In the abstract's words, "HEM1 loss also blocked mTORC2-dependent AKT phosphorylation, T cell proliferation, and selected effector functions".
7. **Branch D, B cells:** B cells lose the extracellular signals that keep BCR signalling at the right level. AKT is reduced, FOXO1 stays in the nucleus and BAFFR is lower. This **shifts B-cell fate toward autoreactive B cells**, with CD21-low B cells and anti-dsDNA antibodies, and **results in** SLE-like autoimmunity (PMID 32646852; mechanism mainly from mice). Quote: the balance shifts "towards autoreactive B cells and thus autoimmunity."
8. Chronic stimulation **leads to** T-cell exhaustion and a skew toward memory cells, which **results in** a low CD4:CD8 ratio and lymphoproliferation (PMID 32766723, from RNA-seq and proteomics).
9. Combined, these produce the clinical picture: infections, hepatosplenomegaly or lymphadenopathy, atopy, autoimmunity and HLH.

**GO terms**
- Processes: GO:0008154 (actin polymerization or depolymerization); GO:0030032 (lamellipodium assembly); GO:0038203 (TORC2 signaling); GO:0042110 (T cell activation); GO:0030593 (neutrophil chemotaxis); GO:0030183 (B cell differentiation).
- Components: GO:0031209 (SCAR complex); GO:0001772 (immunological synapse); GO:0030864 (cortical actin cytoskeleton).

**Cell types:** CL:0000084 (T cell); CL:0000624 (CD4-positive, alpha-beta T cell); CL:0000625 (CD8-positive, alpha-beta T cell); CL:0000236 (B cell); CL:0000623 (natural killer cell); CL:0000775 (neutrophil); CL:0000583 (alveolar macrophage), from mice; CL:0000815 (regulatory T cell), which was normal in number in Cook's patients.

**Molecular profiling**
- RNA-seq and proteomics in patient T cells show an exhaustion signature (PMID 32766723).
- Mouse single-cell RNA-seq shows disrupted FOXO1 target genes in B cells (PMID 32646852).
- No metabolomic, lipidomic or epigenomic data have been published.

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary system | Blood and immune system: UBERON:0000178 (blood), UBERON:0002371 (bone marrow), UBERON:0002106 (spleen), UBERON:0000029 (lymph node) |
| Secondary organs | UBERON:0002107 (liver): hepatomegaly, fibrosis, hemophagocytosis, neonatal liver injury; UBERON:0002048 (lung): pneumonia, bronchiectasis, interstitial lung disease, and pulmonary alveolar proteinosis in mice; UBERON:0002113 (kidney): lupus nephritis, nephrotic syndrome; UBERON:0002097 (skin of body): abscesses, eczema, rashes, blueberry muffin lesions |
| Subcellular | Cortical actin cytoskeleton, lamellipodia, immunological synapse, WAVE (SCAR) complex |
| Laterality | Systemic and bilateral; hearing loss was one-sided in one patient |

## 8. Temporal development

- **Onset:** Usually in infancy. The range runs from in utero or neonatal onset with fatal hydrops (PMID 43082233), through fever and massive splenomegaly at 1.5 months (Castro patient 1), to age 5 (Castro patient 2).
- **Course:** Lifelong and chronic. Infection is persistent, while autoimmunity and HLH come in flares. Steroids, cyclosporine or sirolimus can induce remission; no spontaneous remission has been reported.
- **Critical period:** Infancy and early childhood carry the highest risk. Siblings in 3 of 7 kindreds died before age 3 (PMID 35869404).

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (HP:0000007).
- **Penetrance and expressivity:** Penetrance appears complete in biallelic carriers. Expressivity varies even between siblings: Salzer patient 1 had severe SLE while patient 2 was milder (PMID 32646852).
- **Not reported:** genetic anticipation, mosaicism, founder effects.
- **Prevalence:** Ultra-rare, with about 12 patients reported worldwide by 2026: 9 in 7 kindreds by 2022, plus Evrard 2026 and the Thalhammer 2026 sibling pair. No prevalence or incidence data exist.
- **Populations:** Consanguineous Middle Eastern families (Iranian, Saudi) and families from the Iranian cohort (Salzer), US/NIH-referred families (Cook), and a French neonatal case.
- **Sex:** Both sexes are affected. Carrier frequency is not retrieved.

## 10. Diagnostics

- **Genetic testing:** Whole-exome or whole-genome sequencing, or primary immunodeficiency and HLH gene panels that include NCKAP1L. All reported diagnoses were made by exome sequencing. CMA, karyotype, FISH, mitochondrial and repeat-expansion testing are not relevant.
- **Functional tests** (PMID 35869404):
  - Immunoblot for HEM1, WAVE2 and CYFIP1. This misses activation-defective variants such as Met371Val, where protein levels are normal.
  - Flow-cytometric F-actin measurement.
  - T- and B-cell activation tests (CD69, CD25).
  - Neutrophil migration assays.
- **Laboratory tests:**
  - lymphocyte subsets: low naive T cells, low CD4:CD8, high or CD21-low B cells, low NK and iNKT cells;
  - immunoglobulins: high IgG, IgE and sometimes IgM;
  - specific vaccine antibody responses;
  - autoantibodies: ANA, anti-dsDNA;
  - HLH-2004 markers: ferritin, triglycerides, sCD25, hemophagocytosis on bone marrow or liver biopsy.
- **Biopsy:** Kidney biopsy shows lupus nephritis class III; bone marrow or liver may show hemophagocytosis.
- **Clinical criteria:** No disease-specific criteria exist. The review recommends considering HEM1 deficiency in infants with recurrent infections, poor vaccine responses, lymphoproliferation and autoimmune serology after negative genetic testing for autoimmune lymphoproliferative syndrome (ALPS), and in HLH-like presentations (PMID 35869404).
- **Differential diagnosis:**
  - Familial HLH: in HEM1 deficiency, NK and CTL degranulation and cytotoxicity are normal (PMID 32766723).
  - ALPS: FAS markers are normal.
  - Other actin-related diseases, such as Wiskott-Aldrich syndrome, ARPC1B deficiency and CORO1A deficiency.
  - Monogenic SLE; activated PI3Kδ syndrome; congenital infection or leukaemia in blueberry muffin neonates.
- **Screening:** No newborn screening exists. Cascade testing of siblings and parents is possible.

## 11. Outcome and prognosis

- **Mortality:** High in early childhood. Siblings in 3 of 7 kindreds died before age 3 (PMID 35869404), and one neonate died at 30 days after a fetal loss at 24 weeks (PMID 43082233). No survival rates exist.
- **Morbidity:** Bronchiectasis, chronic lung disease, lupus nephritis, hearing loss, failure to thrive, and side effects of long-term immunosuppression.
- **Prognostic factors:** Not established. The only nonsense variant reported so far was associated with the most severe, fetal-onset course; whether genotype predicts severity is not yet clear.

## 12. Treatment

| Intervention | NCIT term | Evidence |
|---|---|---|
| Corticosteroids, e.g. methylprednisolone pulses, dexamethasone | NCIT:C2322 (Corticosteroid); NCIT:C422 (Dexamethasone); CHEBI:41879 (dexamethasone) | Control lymphoproliferation, autoimmunity and HLH; most patients need long-term use (PMIDs 35869404, 32766723) |
| Cyclosporine | NCIT:C406 (Cyclosporine); CHEBI:4031 (cyclosporin A) | Used with steroids for HLH in Castro patient 1 |
| Sirolimus | NCIT:C1212 (Sirolimus); CHEBI:9168 (sirolimus) | Called "clinically effective" (PMID 35869404) |
| Azathioprine, mycophenolate | NCIT:C290 (Azathioprine); NCIT:C1468 (Mycophenolate Mofetil) | Steroid-sparing treatment; Salzer patient 1 is stable on steroids plus azathioprine |
| Rituximab | NCIT:C1702 (Rituximab) | Partial kidney response during a nephrotic flare |
| HLH-2004 protocol with etoposide | NCIT:C491 (Etoposide) | Castro patient 2 had no major improvement |
| Immunoglobulin replacement, antibiotic prophylaxis | NCIT:C121331 (Intravenous Immunoglobulin Therapy); NCIT:C51993 (Antibiotic Prophylaxis) | Recommended for consideration (PMID 35869404) |
| JAK inhibition | NCIT:C172200 (JAK Inhibitor) | Blocked constitutive cytokine release in vitro only (PMID 32647003); no clinical data retrieved |
| Allogeneic HSCT | NCIT:C15431 (Hematopoietic Cell Transplantation) | First successful curative HSCT for recurrent infections and EBV-HLH (Thalhammer 2026, PMID 42169992); as of 2022, "no data currently available" (PMID 35869404) |
| Gene therapy | — | Gene-modified autologous HSCT was proposed as "appealing"; no trials exist |

No NCT-registered trials were identified. No pharmacogenomic data exist.

## 13. Prevention

- **Primary prevention:** Genetic counselling for families, with a 25% recurrence risk for each pregnancy. Prenatal or preimplantation testing is possible once the family variants are known, and is relevant given the fetal losses.
- **Tertiary prevention:** Antibiotic prophylaxis, immunoglobulin replacement, and avoiding live vaccines such as BCG (inferred from BCG lymphadenitis in PMID 32766723). Early HSCT may also help.
- **Public health:** No public-health or environmental interventions apply.

## 14. Other species and natural disease

- No naturally occurring animal disease has been identified; OMIA was not checked.
- Orthologues are well conserved and are studied in NCBITaxon:10090 (Mus musculus), Nckap1l (Hem1), and NCBITaxon:7955 (Danio rerio), nckap1l.
- A zebrafish nckap1l minor splice variant regulates bile-duct network formation in the liver (PMID 33739979).
- There is no zoonotic relevance.

## 15. Model organisms

- **ENU mouse with a nonsense mutation** (Park et al., *J Exp Med* 2008, PMID 19015308). The mutation causes loss of the WAVE complex and defective F-actin. It causes:
  - a T-cell development block at the double-negative to double-positive stage;
  - impaired T-cell activation and adhesion;
  - failed neutrophil migration and phagocytosis;
  - more Th17 cells;
  - according to the extracted summary of Castro's paper: leukocytosis, lymphocytosis, and microcytic anaemia with reticulocytosis.
- **Hem1⁻/⁻ mice** (PMID 32646852). These develop systemic autoimmunity "phenocopying the human disease": splenomegaly, glomerular disease, anti-dsDNA antibodies by 3–4 weeks, near absence of follicular B cells, and more germinal-centre B cells and T follicular helper cells.
- **B-cell-specific knockout** (PMID 35531955). T-independent antibody responses are almost abolished, protection against *S. pneumoniae* fails, BCR signalling is hyperresponsive and autoantibodies increase.
- **T-cell-specific knockout** (PMID 40627451). Effects include:
  - a shift toward memory cells, lymphopenia, and reduced activation and proliferation;
  - higher PD-1, Tim3 and IL-10;
  - after stimulation in vitro, more Th1, Th2, Th17 and regulatory T-cell cytokines, plus increased granzyme release with reduced F-actin.
- **Myeloid-specific knockout** (PMID 33600594). Alveolar macrophages fail to develop, causing pulmonary alveolar proteinosis, and morbidity after influenza A or pneumococcal infection is higher. This suggests a mechanism for human lung disease.
- **Other models:** zebrafish morpholino knockdown (neutrophil migration; PMID 32766723); HEM1-knockout NKL cells and patient-derived EBV-transformed B cells (PMIDs 32647003, 32646852).
- **Limitations:** Mice show lymphopenia, neutrophilia, anaemia or bone marrow failure, which "differs from" the human phenotype (PMID 32647003). The fatal human neonate had no anaemia, unlike the mice (PMID 43082233).
- **Further review:** Christodoulou et al., *Front Immunol* 2024, PMID 39026677.

---

### Key references
- Cook SA et al. *Science* 2020;369:202–207. PMID 32647003. doi:10.1126/science.aay5663. [PMC8383235](https://pmc.ncbi.nlm.nih.gov/articles/PMC8383235/)
- Salzer E et al. *Sci Immunol* 2020;5:eabc3979. PMID 32646852. [PMC7116756](https://pmc.ncbi.nlm.nih.gov/articles/PMC7116756/)
- Castro CN et al. *J Exp Med* 2020;217:e20192275. PMID 32766723. [PMC7526481](https://pmc.ncbi.nlm.nih.gov/articles/PMC7526481/)
- Cook S, Lenardo MJ, Freeman AF. *J Clin Immunol* 2022;42:1583–1592. PMID 35869404. [PMC9700602](https://pmc.ncbi.nlm.nih.gov/articles/PMC9700602/)
- Christodoulou A et al. *Front Immunol* 2024. PMID 39026677. [doi:10.3389/fimmu.2024.1402139](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2024.1402139/full)
- Evrard O et al. *Pediatr Blood Cancer* 2026. PMID 43082233.
- Thalhammer J et al. *J Hum Immun* 2026;2:e20250228. PMID 42169992.
- Park H et al. *J Exp Med* 2008;205:2899–2913. PMID 19015308.
- Avalos A et al. *JCI Insight* 2022. PMID 35531955.
- Suwankitwat N et al. *J Exp Med* 2021. PMID 33600594.
- Christodoulou A et al. *JCI Insight* 2025. PMID 40627451.
- Ghaffari K et al. *PLoS Genet* 2021. PMID 33739979.
- [HGNC NCKAP1L record](https://rest.genenames.org/fetch/symbol/NCKAP1L); ontology IDs from [EBI OLS4](https://www.ebi.ac.uk/ols4/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fimmu.2024.1402139` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32647003`: "severe respiratory infections"
  - Text part not found as substring: 'severe respiratory infections'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 81 |
| Resolved | 80 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** Autosomal recessive"

80 of 81 terms resolved to a current term; the rest could not be looked up either way.