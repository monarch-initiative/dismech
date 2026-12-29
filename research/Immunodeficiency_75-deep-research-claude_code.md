---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:50:52.658262'
end_time: '2026-12-16T17:57:25.588270'
duration_seconds: 392.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 75
  mondo_id: MONDO:0030858
  category: Mendelian
  causal_genes: TET2
  omim_id: OMIM:619126
  synonyms: IMD75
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
  num_turns: 24
  total_cost_usd: 1.6259933899999996
  session_id: 238ebdf1-cf7a-472f-bfbc-3fb5e5074216
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 154
  retrieval_calls: 152
  assistant_text_blocks: 5
citation_count: 19
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 106
  verified: 99
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 89
  labels_matching: 75
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0030858
    reported_labels:
    - immunodeficiency 75
    - terms endpoint
    ontology_label: immunodeficiency 75
  labels_variant: 13
  not_configured: 6
  not_configured_terms:
  - GARD:0018194
  - MEDGEN:1741014
  - OMIM:619126
  - Orphanet:664729
  - UMLS:C5436860
  - MGI:2443298
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 75
- **MONDO ID:** MONDO:0030858 (if available)
- **Causal gene(s):** TET2
- **OMIM:** OMIM:619126
- **Synonyms:** IMD75
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 75** covering all of the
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

Still gathering sources. Next I'm reading the saved PDF of the original *Blood* 2020 paper, and then a few follow-up reports.

The NCBI Gene searches returned a reCAPTCHA page for both organisms. I'll try the Alliance search pages you suggested as a fallback.

I've started a background lookup to check the ontology IDs. In the meantime I'm searching for details from the follow-up case reports and mouse models.

All requested OLS4 queries ran, but two things could not be completed: the mouse and zebrafish Tet2 NCBI Gene IDs (both sources blocked or returned no data), and the HGNC fetch returned XML because the Accept header cannot be set. Labels below are exactly as the API returned them. "Match" shows whether the query matched a label, an exact synonym, or nothing.

Endpoint used: `https://www.ebi.ac.uk/ols4/api/search?q=<query>&ontology=<ont>&exact=true&rows=3`. Where exact returned nothing I retried without `exact=true`, and the non-exact top hit is reported as a closest match only.

**MONDO**

| Query | CURIE | Label | Match |
|---|---|---|---|
| immunodeficiency 75 | MONDO:0030858 | immunodeficiency 75 | label |

MONDO:0030858 (terms endpoint): label "immunodeficiency 75". Synonyms: "immunodeficiency 75", "IMD75". Xrefs: GARD:0018194, MEDGEN:1741014, OMIM:619126, Orphanet:664729, UMLS:C5436860.

**HP**

| Query | CURIE | Label | Match |
|---|---|---|---|
| Recurrent lower respiratory tract infections | HP:0002783 | Recurrent lower respiratory tract infections | label |
| Lymphadenopathy | HP:0002716 | Lymphadenopathy | label |
| Hepatosplenomegaly | HP:0001433 | Hepatosplenomegaly | label |
| Global developmental delay | HP:0001263 | Global developmental delay | label |
| Autoimmune thrombocytopenia | HP:0001973 | Autoimmune thrombocytopenia | label |
| Autoimmune hemolytic anemia | HP:0001890 | Autoimmune hemolytic anemia | label |
| Lymphoma | HP:0002665 | Lymphoma | label |
| B-cell lymphoma | HP:0012191 | B-cell lymphoma | label |
| T-cell lymphoma | HP:0012190 | T-cell lymphoma | label |
| Hypergammaglobulinemia | HP:0010702 | Increased circulating immunoglobulin concentration | exact synonym |
| Hypogammaglobulinemia | HP:0004313 | Decreased circulating immunoglobulin concentration | exact synonym |
| IgA deficiency | HP:0002720 | Decreased circulating IgA concentration | exact synonym |
| Decreased proportion of class-switched memory B cells | HP:0030388 | Decreased class-switched memory B cell proportion | exact synonym |
| Increased proportion of CD4-negative, CD8-negative, alpha-beta regulatory T cells | none exact | closest non-exact: HP:0002851 "Increased double-negative T cell number"; also HP:0031399 "Abnormal double-negative T cell proportion" | no match |
| Thrombocytopenia | HP:0001873 | Thrombocytopenia | label |
| Monocytosis | HP:0012311 | Increased total monocyte count | exact synonym |
| Neutrophilia | HP:0011897 | Increased total neutrophil count | exact synonym |
| Anemia | HP:0001903 | Anemia | label |
| Failure to thrive | HP:0001508 | Failure to thrive | label |
| Bronchiectasis | HP:0002110 | Bronchiectasis | label |
| Recurrent pneumonia | HP:0006532 | Recurrent pneumonia | label |
| Cytomegalovirus infection | none | closest non-exact: HP:0031692 "Severe cytomegalovirus infection" | no match |
| Chronic EBV infection (also "EBV infection") | none | closest non-exact: HP:0032204 "Chronic active EBV infection" (for "EBV infection" the top hit was HP:0031693 "Severe Epstein Barr virus infection") | no match |
| Splenomegaly | HP:0001744 | Splenomegaly | label |
| Hepatomegaly | HP:0002240 | Hepatomegaly | label |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | label |
| Extramedullary hematopoiesis | HP:0001978 | Extramedullary hematopoiesis | label |
| Idiopathic intracranial hypertension | none | closest non-exact: HP:0002516 "Increased intracranial pressure" (synonym "Intracranial hypertension"; related synonym "Pseudotumor cerebri") | no match |
| Pilomatrixoma | HP:0030434 | Pilomatrixoma | label |
| Nephrotic syndrome | HP:0000100 | Nephrotic syndrome | label |
| Hypothyroidism | HP:0000821 | Hypothyroidism | label |
| Impaired Fas-mediated apoptosis (also "Defective Fas-mediated apoptosis") | none | zero results for both forms, exact and non-exact | no match |
| Diffuse large B-cell lymphoma | none | non-exact top hit HP:0430092 "BCL2 expression" is not a match | no match |
| Feeding difficulties | HP:0011968 | Feeding difficulties | label |
| Proteinuria | HP:0000093 | Proteinuria | label |
| Hematuria | HP:0000790 | Hematuria | label |
| Hodgkin lymphoma | HP:0012189 | Hodgkin lymphoma | label |
| Recurrent infections | HP:0002719 | Recurrent infections | label |
| Elevated circulating soluble Fas ligand (also "soluble Fas ligand") | none exact | closest non-exact: HP:6000017 "Elevated circulating sFASL concentration" | no match |
| Increased circulating interleukin-10 (also "interleukin-10") | none exact | closest non-exact: HP:0033199 "Increased circulating interleukin 10 concentration" (synonym "Increased serum interleukin 10") | no match |

**GO**

| Query | CURIE | Label | Match |
|---|---|---|---|
| DNA demethylation | GO:0044029 | positive regulation of gene expression via chromosomal CpG island demethylation | broad synonym only |
| 5-methylcytosine dioxygenase activity (also "methylcytosine dioxygenase activity") | GO:0070579 | DNA 5-methylcytosine dioxygenase activity | none for primary form; broad synonym for alternate |
| class switch recombination | GO:0045190 | isotype switching | exact synonym |
| plasma cell differentiation | GO:0002317 | plasma cell differentiation | label |
| extrinsic apoptotic signaling pathway via death domain receptors | GO:0008625 | extrinsic apoptotic signaling pathway via death domain receptors | label |
| myeloid cell differentiation | GO:0030099 | myeloid cell differentiation | label |
| T-helper cell differentiation | GO:0042093 | T-helper cell differentiation | label |
| nucleus | GO:0005634 | nucleus | label |
| chromatin | GO:0000785 | chromatin | label |
| hematopoietic stem cell differentiation | GO:0060218 | hematopoietic stem cell differentiation | label |

**CL**

| Query | CURIE | Label | Match |
|---|---|---|---|
| B cell | CL:0000236 | B cell | label |
| T cell | CL:0000084 | T cell | label |
| hematopoietic stem cell | CL:0000037 | hematopoietic stem cell | label |
| plasma cell | CL:0000786 | plasma cell | label |
| class switched memory B cell | CL:0000972 | class switched memory B cell | label |
| T follicular helper cell | CL:0002038 | T follicular helper cell | label |
| double negative thymocyte | CL:0002489 | double negative thymocyte | label (exact synonym "double negative T cell") |
| monocyte | CL:0000576 | monocyte | label |
| induced pluripotent stem cell | none | zero results, exact and non-exact | no CL term |
| megakaryocyte | CL:0000556 | megakaryocyte | label |
| erythroid progenitor cell | CL:0000038 | erythroid progenitor cell | label |

**UBERON**

| Query | CURIE | Label | Match |
|---|---|---|---|
| lymph node | UBERON:0000029 | lymph node | label |
| spleen | UBERON:0002106 | spleen | label |
| liver | UBERON:0002107 | liver | label |
| bone marrow | UBERON:0002371 | bone marrow | label |
| lung | UBERON:0002048 | lung | label |
| blood | UBERON:0000178 | blood | label |
| thymus | UBERON:0002370 | thymus | label |
| skull | UBERON:0003129 | skull | label |
| mediastinum | UBERON:0003728 | mediastinum | label |

**CHEBI**

| Query | CURIE | Label | Match |
|---|---|---|---|
| 5-methylcytosine | CHEBI:27551 | 5-methylcytosine | label |
| 5-hydroxymethylcytosine | CHEBI:76792 | 5-(hydroxymethyl)cytosine | related synonym "5-hydroxymethylcytosine" |
| 2-oxoglutarate | CHEBI:16810 | 2-oxoglutarate(2-) | related synonym |
| iron(2+) | CHEBI:29033 | iron(2+) | label |
| vitamin C (L-ascorbic acid) | CHEBI:29073 | L-ascorbic acid | related synonym "Vitamin C" (exact zero; non-exact top hit) |
| sirolimus | CHEBI:9168 | sirolimus | label |
| rituximab | none | zero results, exact and non-exact | no ChEBI term |
| ganciclovir | CHEBI:465284 | ganciclovir | label |
| cyclophosphamide | CHEBI:4027 | cyclophosphamide | label (also CHEBI:4026 "cyclophosphamide hydrate") |
| vincristine | CHEBI:28445 | vincristine | label |

**NCIT**

| Query | CURIE | Label | Match |
|---|---|---|---|
| Hematopoietic Stem Cell Transplantation | NCIT:C15431 | Hematopoietic Cell Transplantation | exact synonym |
| Allogeneic Hematopoietic Stem Cell Transplantation | NCIT:C46089 | Allogeneic Hematopoietic Stem Cell Transplantation | label |
| Intravenous Immunoglobulin (also "Immune Globulin") | NCIT:C121331 | Intravenous Immunoglobulin Therapy | exact synonym |
| Rituximab | NCIT:C1702 | Rituximab | label |
| Sirolimus | NCIT:C1212 | Sirolimus | label |
| Corticosteroid | NCIT:C2322 | Corticosteroid | label |
| R-CHOP Regimen | NCIT:C9760 | R-CHOP Regimen | label |
| Splenectomy | NCIT:C15328 | Splenectomy | label |
| Ganciclovir | NCIT:C517 | Ganciclovir | label |
| Antibiotic prophylaxis (also "Prophylactic Antibiotic") | NCIT:C51993 | Antibiotic Prophylaxis | label, differs only in capitalization |
| Cytotoxic T-cell therapy (also "EBV-Specific Cytotoxic T Lymphocytes") | none exact | closest non-exact: NCIT:C12920 "EBV-Specific Cytotoxic T-Lymphocyte" | no match |

Notes on the NCIT rows:
- "Immune Globulin" exact returned three records, all with that synonym: NCIT:C2701 "Therapeutic Immune Globulin", NCIT:C121331 "Intravenous Immunoglobulin Therapy", and NCIT:C572 "Immunoglobulin". Only NCIT:C121331 is IVIG-specific.
- "Prophylactic Antibiotic" had no exact match. Its non-exact top hits were NCIT:C28394 "Topical Anti-Infective Agent" and NCIT:C29637 "Anti-Infective Preparation", which are not matches.
- The R-CHOP facet data lists both isObsolete=false and isObsolete=true counts for a single result. Verify the record before relying on it.

**HGNC (TET2, from rest.genenames.org)**

The response was XML, not JSON, because the Accept header cannot be set through this tool.
- hgnc_id: HGNC:25941
- location: 4q24
- entrez_id: 54790
- ensembl_gene_id: ENSG00000168769
- uniprot_ids: Q6N021
- omim_id: 612839
- The same record lists mgd_id MGI:2443298 for mouse. This is not an NCBI Gene ID.

**NCBITaxon**

| Query | CURIE | Label | Match |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | label |
| Mus musculus | NCBITaxon:10090 | Mus musculus | label |
| Danio rerio | NCBITaxon:7955 | Danio rerio | label |

**Mouse Tet2 and zebrafish tet2 NCBI Gene IDs: not found**
- Both NCBI Gene search URLs (`term=Tet2[sym]+AND+mouse[orgn]` and `term=tet2[sym]+AND+zebrafish[orgn]`) returned a reCAPTCHA interstitial.
- Both Alliance search pages returned only the page title, so they are JavaScript-rendered and contain no gene data.
- Retrying these URLs will fail the same way. A different source, such as the NCBI E-utilities or the Alliance API, would be needed.

URLs read: the OLS4 search and terms endpoints listed above (all HTTP 200), `https://rest.genenames.org/fetch/symbol/TET2`, `https://www.ncbi.nlm.nih.gov/gene/?term=Tet2[sym]+AND+mouse[orgn]` and `https://www.ncbi.nlm.nih.gov/gene/?term=tet2[sym]+AND+zebrafish[orgn]` (both reCAPTCHA), and `https://www.alliancegenome.org/search?q=Tet2` and `https://www.alliancegenome.org/search?q=tet2` (both empty shells).

I have the key primary sources now, so I'm writing the report.

# Immunodeficiency 75 (IMD75; biallelic germline TET2 deficiency): disease characteristics report

**How I read the request and what this report covers.** This report covers **MONDO:0030858 (immunodeficiency 75)** / OMIM:619126. It is caused by **biallelic (autosomal recessive) germline loss-of-function variants in *TET2*** (HGNC:25941; 4q24; gene MIM 612839). Only a few patients have been described:
- **Three children from two related consanguineous kindreds** (Stremenova Spegarova et al., *Blood* 2020, PMID 32518946).
- **One compound-heterozygous patient** (López-Nevado et al., *J Clin Immunol* 2023, PMID 36066697).

Heterozygous (monoallelic) germline *TET2* variants cause a related but separate risk state. This includes ALPS-like disease and lymphoma (PMID 40031954) and constitutional *TET2* haploinsufficiency (PMID 30890702). They are mentioned only for contrast.

I read the full texts of PMID 32518946 (the author-accepted manuscript on White Rose eprints) and PMID 36066697 (the institutional repository PDF). Other papers were seen through search results only, and this is marked where relevant.

**What could not be retrieved:**
- PubMed and PMC pages were blocked by bot checks.
- NCBI Gene IDs for the mouse and zebrafish orthologs could not be retrieved, so they are left out.
- No Orphanet prevalence, quality-of-life, registry or clinical-trial data exist for this disease, as far as I could find.

**About the quotes.** Text marked as a verbatim quote comes from the abstract or main text of PMID 32518946 (author manuscript) or PMID 36066697 (published version).

---

## 1. Disease information

**What it is.** IMD75 is an autosomal recessive inborn error of immunity. Its features are:
- immunodeficiency (susceptibility to infection and defective class-switched B-cell differentiation)
- immune dysregulation with an autoimmune lymphoproliferative syndrome (ALPS)-like picture (lymphadenopathy, hepatosplenomegaly, autoimmune cytopenias, expanded double-negative T cells)
- developmental delay
- a marked predisposition to childhood lymphoma

The original description reads: *"We studied three children with an immunodysregulatory syndrome of susceptibility to infection, lymphadenopathy, hepatosplenomegaly, developmental delay, autoimmunity and lymphoma of either B- (n=2) or T-cell (n=1) origin."* It concludes: *"These are the first reported cases of autosomal recessive germline TET2 deficiency in humans, causing clinically significant immunodeficiency and an autoimmune lymphoproliferative syndrome with marked predisposition to lymphoma"* (PMID 32518946; [White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/161804/)).

MedGen describes IMD75 as an AR disorder *"characterized by immunodeficiency, immune dysregulation, and the development of lymphoproliferative disorders, including lymphoma"*. It adds that HSCT may be effective but many patients die in childhood ([MedGen C5436860 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/eade6ae6e46c5bc2a2228c4c8510309416c6194b/www.ncbi.nlm.nih.gov/medgen/C5436860/index.html)).

**Identifiers.** These are from the MONDO record retrieved through EBI OLS4:

| Resource | ID |
|---|---|
| MONDO | MONDO:0030858 (immunodeficiency 75) |
| OMIM | 619126 |
| Orphanet | Orphanet:664729 (MONDO cross-reference; the Orphanet page itself was not opened) |
| GARD | 0018194 |
| MedGen / UMLS | 1741014 / C5436860 |
| ICD-10 / ICD-11 / MeSH | No disease-specific code was found. A general primary-immunodeficiency code (for example ICD-10 D84.9) would be used in practice; this is not verified in a source. |
| IUIS | TET2 was added as a new gene in the **2022 IUIS update**, in Table 4 (diseases of immune dysregulation) ([Tangye et al. 2022, J Clin Immunol](https://link.springer.com/article/10.1007/s10875-022-01289-3)). |

**Synonyms.** IMD75; "Immunodeficiency 75 with lymphoproliferation" (MedGen); germline/autosomal recessive TET2 deficiency; TET2-deficiency ALPS-like syndrome.

**Source of the information.** Everything is from individual patient case reports and descriptions of families (n=4 biallelic patients). There are no registry or EHR cohorts, and these are aggregated in OMIM, MONDO and MedGen.

---

## 2. Etiology

**Causal factors.** The disease is caused by germline, biallelic *TET2* loss of function. This means either:
- the TET2 protein is absent (nonsense or frameshift variants), or
- the protein is expressed but catalytically dead (missense p.His1382Arg in the Fe²⁺-binding motif) (PMID 32518946).

The 2020 authors state: *"Mutated TET2 protein was either absent or enzymatically defective for 5-hydroxymethylating activity, resulting in whole blood DNA hypermethylation."*

**Genetic risk factors:**
- **Consanguinity.** Both 2020 kindreds were consanguineous and came from the same community: *"three children from two unrelated consanguineous families"*, and P3 was *"born to related parents from the same community as P1 and P2"* (PMID 32518946).
- **Second somatic hits.** These drive lymphomagenesis on the germline background:
  - *KRAS* p.K117N in P1's EBV+ Hodgkin-like B-cell lymphoproliferative disorder (LPD)
  - *ERBIN* p.R1194H in P2's peripheral T-cell lymphoma (PMID 32518946)
  - *STAT3* p.Asn647Ile and *KMT2D* p.Leu1837Phe (VOUS) in the ALK-negative anaplastic large-cell lymphoma (ALCL) of the compound-heterozygous patient (PMID 36066697)

**Environmental risk factors.** These are infectious triggers or cofactors, not causes:
- Epstein–Barr virus. There was persistent EBV viremia in P1, and P3 had EBV-associated follicular hyperplasia.
- Early cytomegalovirus infection (P1, P2) (PMID 32518946).

No toxin, lifestyle, sex or age risk factors have been described.

**Protective factors.** None are known. No protective variants or modifying exposures have been reported.

**Gene–environment interaction.** This is inferred, not demonstrated. EBV-driven B-cell proliferation in a TET2-deficient host, with impaired apoptosis and germinal-centre exit, plausibly contributes to the EBV+ lymphoproliferation seen in P1. No formal G×E studies exist.

---

## 3. Phenotypes

Denominators below are biallelic patients only: 3 from PMID 32518946 and 1 from PMID 36066697, so 4 in total.

| Phenotype | HPO term | Frequency | Onset, course and notes |
|---|---|---|---|
| Recurrent lower respiratory tract infections | HP:0002783 (Recurrent lower respiratory tract infections) | 2/3 (2020 cohort) | Infancy. P1 had RSV/CMV LRTI at 4 weeks. P3 had frequent LRTIs from 18 months, with ventilatory support at least twice. |
| Recurrent pneumonia / bronchiectasis | HP:0006532 (Recurrent pneumonia); HP:0002110 (Bronchiectasis) | Bronchiectasis 1/3 | P3 *"progressed to bronchiectasis with an overnight oxygen requirement"*. Progressive. |
| CMV infection | Closest available term: HP:0031692 (Severe cytomegalovirus infection) | 2/3 | P1 and P2 in early infancy, treated with ganciclovir. |
| Chronic or persistent EBV infection | Closest available term: HP:0032204 (Chronic active EBV infection) | 2/3 (EBV viremia or EBV-associated histology) | — |
| Lymphadenopathy | HP:0002716 (Lymphadenopathy) | 4/4 | Chronic and progressive. |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly); HP:0001744 (Splenomegaly) | 4/4 | P1: "massive" at 4 years. |
| Autoimmune cytopenias | HP:0001973 (Autoimmune thrombocytopenia); HP:0001873 (Thrombocytopenia) | Clinically significant autoimmunity 2/3; chronic thrombocytopenia 3/3 | P1 needed frequent transfusions from 18 months. P2 was Coombs-negative. P3 had moderate thrombocytopenia without proven autoimmunity. |
| Increased double-negative (CD4−CD8−) TCRαβ T cells | HP:0002851 (Increased double-negative T cell number) | 3/3 (2020); P1 2023 also elevated | P1 20%, P2 1.9%, P3 9%. |
| Lymphoma / LPD | HP:0002665 (Lymphoma); HP:0012191 (B-cell lymphoma); HP:0012190 (T-cell lymphoma); HP:0012189 (Hodgkin lymphoma) | 4/4 | See details below this table. |
| Global developmental delay | HP:0001263 (Global developmental delay) | 2/3 in 2020 (P1; P3 severe) | P3 walked at 4 years and could not attend mainstream school. |
| Failure to thrive / feeding difficulties | HP:0001508 (Failure to thrive); HP:0011968 (Feeding difficulties) | P1 failure to thrive; P3 feeding problems needing fundoplication and gastrostomy | — |
| Decreased class-switched memory B cells | HP:0030388 (Decreased class-switched memory B cell proportion) | 3/3 (2020) | P2 0.03%; P3 had none. |
| Hypergammaglobulinemia | HP:0010702 (Increased circulating immunoglobulin concentration) | P1 (2020); P1 2023 (polyclonal IgG) | Described as a "tendency towards hypergammaglobulinemia". |
| Hypogammaglobulinemia / IgA deficiency | HP:0004313 (Decreased circulating immunoglobulin concentration); HP:0002720 (Decreased circulating IgA concentration) | P2 (attributed to renal losses); P3 IgA-deficient with low IgM and IgG2; P1 2023 IgA deficiency | — |
| Monocytosis, neutrophilia | HP:0012311 (Increased total monocyte count); HP:0011897 (Increased total neutrophil count) | 2/3 (P1, P3) | — |
| Anemia | HP:0001903 (Anemia) | P1, transfusion-dependent over time | Chemotherapy effect not excluded. |
| Extramedullary hematopoiesis | HP:0001978 (Extramedullary hematopoiesis) | 1/3 (P3, skull thickening) | — |
| Raised intracranial pressure | HP:0002516 (Increased intracranial pressure) | 1/3 (P3, "idiopathic intracranial hypertension") | — |
| Benign skin tumours | HP:0030434 (Pilomatrixoma) | 1/3 (P3; also cellular dermatofibroma) | — |
| Neonatal nephrotic-range proteinuria, hematuria, hypothyroidism | HP:0000093 (Proteinuria); HP:0000790 (Hematuria); HP:0000821 (Hypothyroidism) | 1/3 (P2) | Relationship to TET2 is uncertain. |
| Lab markers: raised soluble FasL and IL-10 | HP:6000017 (Elevated circulating sFASL concentration); HP:0033199 (Increased circulating interleukin 10 concentration) | P1 and P2 (2020) with raised sCD25, FasL and IL-10; P1 2023 with raised IL-10 and vitamin B12 | — |
| Defective Fas-mediated apoptosis (in vitro) | No HPO term found | 2/3 (2020; normal in P3) | — |

**Lymphoma details (4/4):**
- **P1:** EBV+ Hodgkin-like polymorphic B-cell LPD at 4 years.
- **P2:** nodal peripheral T-cell lymphoma, T follicular helper phenotype, in infancy.
- **P3:** primary mediastinal large B-cell lymphoma at 12 years.
- **Compound-heterozygous patient:** DLBCL at 16 years, then ALK-negative ALCL at about 26 years.

**Supporting quotes:**
- Phenotype summary: *"All three patients showed features of ALPS in the form of variable combinations of hepatosplenomegaly and lymphadenopathy (progressing to lymphoma/lymphoproliferative disorder; n=3), clinically significant autoimmunity (n=2), and raised proportion of double negative (CD4-CD8-) T-cells on one or more occasions (DNT, n=3)"* (PMID 32518946).
- 2023 patient: *"Both patients presented a history of chronic lymphoproliferation with lymphadenopathies and splenomegaly, cytopenias, and immune dysregulation."* This patient also had *"inverted myeloid/plasmacytoid dendritic cells ratio, elevated terminally differentiated effector memory CD8+T-cells re-expressing CD45RA"* (PMID 36066697).
- Mode of inheritance: HP:0000007 (Autosomal recessive inheritance).

**Quality of life.** No formal measures (EQ-5D, SF-36) exist. Burden is reported qualitatively: frequent hospitalisation, transfusion dependence, oxygen requirement, gastrostomy feeding, and inability to attend mainstream school (P3).

---

## 4. Genetic and molecular information

**Causal gene.** *TET2*, HGNC:25941. Details:
- Location 4q24; Entrez 54790; Ensembl ENSG00000168769; UniProt Q6N021; gene MIM 612839 ([HGNC REST](https://rest.genenames.org/fetch/symbol/TET2)).
- TET2 is a *"2-oxoglutarate- and Fe²⁺-dependent methylcytosine dioxygenase"* (PMID 32518946).
- Gene-disease validity: PanelApp (Genomics England) rates TET2 green (high evidence) for this phenotype, and GenCC lists an AR classification ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/TET2); [GenCC](https://search.thegencc.org/genes/HGNC:25941)).

**Pathogenic variants in biallelic patients:**

| Variant | Type | Zygosity / patients | Functional effect | Source |
|---|---|---|---|---|
| c.4145A>G, p.His1382Arg (exon 9) | Missense in the Fe²⁺-binding motif | Homozygous; brothers P1 and P2 | Protein expressed normally. *"no increase of 5hmC staining in cells expressing mutated TET2H1382R"*, i.e. catalytically dead. Also seen as a heterozygous somatic or germline variant in 3/1221 AML and 1/286 CMML. | PMID 32518946 |
| c.4894C>T, p.Gln1632* | Nonsense | Homozygous; P3 | *"loss of TET2 protein expression in the proband, whereas heterozygous relatives showed intermediate levels"*. Also seen in 2/1221 AML and 2/286 CMML. | PMID 32518946 |
| c.277G>T, p.Gly93Ter + c.1793delA, p.Asn598IlefsTer3 | Nonsense + frameshift, in trans (confirmed by PCR-SSP) | Compound heterozygous; adult woman, non-consanguineous Caucasian parents | Absent mRNA and protein. p.Gly93Ter was probably de novo; p.Asn598IlefsTer3 was presumed paternal and previously reported as a somatic variant in CMML. Neither was in gnomAD. | PMID 36066697 |

Transcript notes: the 2020 paper does not name a transcript in the main text, and the 2023 transcript was not captured.

**ClinVar.** A search result listed NM_001127208.3(TET2):c.2188del (p.Thr730fs) as likely pathogenic for IMD75 ([ClinVar RCV003150599](https://ncbi.nlm.nih.gov/clinvar/RCV003150599.2)). I did not open the record, so its details are unverified.

**ACMG classes.** These were not formally reported in the primary papers. The 2023 paper describes its variants as "predicted as pathogenic or likely pathogenic by in silico tools".

**Population frequency.** The 2020 authors note *"inborn homozygous null mutations of this gene are absent from databases of human genomic variation"*. The 2023 variants were absent from gnomAD.

**Germline vs somatic.** The disease variants are germline. Importantly, the same alleles occur as **somatic** driver mutations in clonal hematopoiesis (CHIP), AML, CMML and lymphomas (PMID 32518946). Somatic second hits are listed in §2.

**Mechanism class.** Loss of function. This is either null (absent protein) or catalytic-dead (H1382R). The authors suggest H1382R might separate enzymatic from non-enzymatic functions. This is a hypothesis: *"the hypomorphic nature of the H1382R mutation dissociates the enzymatic and non-enzymatic epigenetic activities of TET2"* (PMID 32518946).

**Gene dosage.** Heterozygous carriers show *"a smaller but measurable increase in global methylation associated with a reduction in 5hmC"* (PMID 32518946). In the 2023 family, a heterozygous healthy brother had increased 5-mC in CD8 TEMRA cells and *"some markers of immune dysregulation"* (PMID 36066697).

Monoallelic germline *TET2* loss of function causes a separate, partially penetrant risk state:
- lymphoma and mild developmental delay (Kaasinen et al. 2019, PMID 30890702)
- ALPS-like disease or NLPHL in four kindreds (Harrop et al. 2025, *Br J Haematol*, PMID 40031954; seen via search results only)
- the monoallelic patient P2 in PMID 36066697, a 56-year-old woman with AITL and a 4q24 deletion

**Modifier genes.** None have been established. In the 2023 paper, a heterozygous *LRBA* variant (c.7880C>T, p.Thr2627Ile) in the monoallelic patient was proposed as a possible "phenotype-modifier gene". That patient is not IMD75.

**Epigenetic information.** This is central to the disease:
- Global DNA hypermethylation and loss of 5hmC in PBMC, patient fibroblast-derived iPSC and iPSC-derived hematopoietic progenitors (PMID 32518946).
- In the compound-heterozygous patient: *"TET2 loss of function resulting in absent TET2 expression and profound increase in DNA methylation"* (PMID 36066697).

**Chromosomal abnormalities.** None are known in the biallelic patients. A 4q24 deletion (chr4:105,477,859–106,196,146) caused monoallelic loss in the non-IMD75 patient P2 of PMID 36066697.

---

## 5. Environmental information

- **Environmental or lifestyle factors:** none are described.
- **Infectious agents.** These act as complications or cofactors:
  - Epstein–Barr virus (human gammaherpesvirus 4)
  - Cytomegalovirus
  - Respiratory syncytial virus
  - *Stenotrophomonas* pneumonia and sepsis
  - post-HSCT CMV reactivation (PMIDs 32518946, 36066697)
- **NCBITaxon IDs** were retrieved only for *Homo sapiens*: NCBITaxon:9606 (Homo sapiens).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic germline *TET2* loss-of-function variants** (null, or catalytic-dead H1382R in the Fe²⁺-binding motif) **lead to** absent or enzymatically inactive TET2 in every cell, including hematopoietic stem and progenitor cells. This is demonstrated by immunoblot and the HEK293T 5hmC assay (PMID 32518946).
2. Loss of TET2 dioxygenase activity **results in** failure to oxidise 5-methylcytosine to 5-hydroxymethylcytosine. **This leads to** global DNA hypermethylation and 5hmC depletion in blood, iPSC and hematopoietic progenitors, with a gene-dosage effect. This is demonstrated (PMID 32518946; PMID 36066697).
3. Altered methylation at enhancers and lineage-specific regulatory regions **leads to** dysregulated hematopoietic transcriptional programmes. This step is inferred from mouse and in vitro literature cited by the authors and was not profiled in patients. From here the mechanism branches:
   - **3a. Myeloid skewing.** iPSC-derived progenitors show *"a skewed and boosted clonogenic potential … towards the myeloid lineage, whereas erythroid and megakaryocytic colony formation was severely impaired"*. **This leads to** monocytosis, neutrophilia, chronic thrombocytopenia, anemia and extramedullary hematopoiesis. The in vitro finding is demonstrated; the link to the clinical findings is inferred.
   - **3b. B-cell terminal differentiation block.** Patient B cells start plasmablast differentiation but *"failed to progress to phenotypically mature plasma cells"*. There is a *"complete failure to generate IgG"* and absent class-switched memory B cells. **This leads to** humoral immunodeficiency (IgA deficiency, poor pneumococcal response) and recurrent LRTI and bronchiectasis. Demonstrated in vitro and in vivo (PMID 32518946).
   - **3c. T-cell dysregulation.** Patients have reduced Th1, Th17 and circulating Tfh cells, relatively more Th2, normal Treg, and expanded DNT cells. In 2/3 there is *"impaired Fas-dependent apoptosis"*. **This leads to** an ALPS-like phenotype: lymphadenopathy, hepatosplenomegaly, autoimmune cytopenias, and raised sFasL, IL-10 and sCD25. Demonstrated. Fas surface expression was normal, so the apoptotic defect is downstream of Fas or regulatory.
   - **3d. Cell-autonomous pro-proliferative lymphocytes.** *"all of the patients reconstituted autologous T-cells strikingly early after conditioned hematopoietic stem cell transplantation, suggesting a cell-autonomous pro-proliferative phenotype"*. **This leads to** graft failure or mixed chimerism after HSCT. The observation is demonstrated; the mechanism is inferred.
4. Chronic lymphoproliferation plus TET2 loss as an initiating event, with an EBV drive in some patients, **leads to** acquisition of cooperating somatic hits: *KRAS* gain of function, *ERBIN*, *STAT3*, *KMT2D*. **This results in** childhood or young-adult B- or T-cell lymphoma (4/4 patients). The somatic hits are demonstrated; their causal cooperation is inferred from myeloid literature.
5. Lymphoma, infections and HSCT complications **lead to** early death. Three of the four reported biallelic patients have died (§11).

**Where the developmental delay fits.** This branch is **unexplained**. TET2 is expressed outside blood, but no neural mechanism has been studied.

### Mechanism details by category

- **Molecular pathway: active DNA demethylation** (TET-mediated oxidation of 5mC). GO terms: GO:0070579 (DNA 5-methylcytosine dioxygenase activity); GO:0044029 (positive regulation of gene expression via chromosomal CpG island demethylation).
  - Cofactors: CHEBI:16810 (2-oxoglutarate(2-)) and CHEBI:29033 (iron(2+)).
  - Substrate and product: CHEBI:27551 (5-methylcytosine) → CHEBI:76792 (5-(hydroxymethyl)cytosine).
  - Secondary pathway: RAS signalling through somatic hits.
- **Cellular processes:**
  - GO:0045190 (isotype switching)
  - GO:0002317 (plasma cell differentiation)
  - GO:0008625 (extrinsic apoptotic signaling pathway via death domain receptors)
  - GO:0042093 (T-helper cell differentiation)
  - GO:0030099 (myeloid cell differentiation)
  - GO:0060218 (hematopoietic stem cell differentiation)
- **Protein dysfunction.** Loss of catalytic function: H1382R disrupts Fe²⁺ binding, and the nonsense and frameshift alleles are null. The authors found *"no evidence of compensation of TET2 deficiency by upregulation of other TET family members"*.
- **Immune involvement.** Combined immunodeficiency with autoimmunity and lymphoproliferation (ALPS-like).
- **Molecular profiling.** Global methylation was measured by MspI/HpaII glucosylation assay in 2020 and by LINE-1 ELISA in 2023. No patient transcriptomic, proteomic, metabolomic or single-cell data were generated. The authors say: *"Had sufficient material been available, it would have been ideal to explore our observations further at a transcriptomic and epigenomic level"* (PMID 32518946).
- **Cell types:**
  - CL:0000037 (hematopoietic stem cell)
  - CL:0000236 (B cell)
  - CL:0000972 (class switched memory B cell)
  - CL:0000786 (plasma cell)
  - CL:0000084 (T cell)
  - CL:0002038 (T follicular helper cell)
  - CL:0002489 (double negative thymocyte), used here as the closest term; its exact synonym is "double negative T cell"
  - CL:0000576 (monocyte)
  - CL:0000556 (megakaryocyte)
  - CL:0000038 (erythroid progenitor cell)

---

## 7. Anatomical structures affected

- **Primary systems:** the hematopoietic and immune systems, namely UBERON:0002371 (bone marrow), UBERON:0000178 (blood), UBERON:0000029 (lymph node), UBERON:0002106 (spleen) and UBERON:0002107 (liver).
- **Secondary involvement:**
  - UBERON:0002048 (lung): LRTI, bronchiectasis.
  - UBERON:0003728 (mediastinum): primary mediastinal large B-cell lymphoma.
  - UBERON:0003129 (skull): thickening from extramedullary hematopoiesis.
  - Central nervous system: developmental delay and raised intracranial pressure.
  - Kidney: neonatal proteinuria in P2.
  - Gut: terminal ileum and cecum mass from ALCL in the 2023 patient.
  - Skin: pilomatrixoma.
- **Subcellular:** GO:0005634 (nucleus) and GO:0000785 (chromatin), where TET2 acts on genomic DNA.
- **Laterality:** systemic and bilateral (generalised lymphadenopathy).

---

## 8. Temporal development

- **Onset:** from the neonatal period to early childhood. P1 at 4 weeks; P2 within the first 4 weeks; P3 at about 18 months (PMID 32518946). The non-consanguineous compound-heterozygous patient first presented with DLBCL at 16 years (PMID 36066697), which suggests variable onset.
- **Progression:** chronic and progressive. The typical sequence is infections and failure to thrive, then autoimmune cytopenias and lymphoproliferation, then lymphoma. Lymphoma appeared at 4 years (P1), in infancy (P2), at 12 years (P3), and at 16 and about 26 years (2023 patient).
- **Remission:** treatment-induced only. Chemotherapy brought lymphoma remission in P3 (R-CHOP) and in the 2023 patient (FAB/LMB protocol). Disease relapsed or progressed afterwards. No spontaneous remission has been reported.
- **Critical window (inferred):** before the lymphoma transforms. This is when HSCT might be considered, but graft outcomes have been poor (§11–12).

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). The 2020 authors write: *"each healthy family member carried at least one wild type allele of TET2, consistent with autosomal recessive inheritance"* (PMID 32518946).
- **Penetrance:** apparently complete in biallelic patients (4/4 affected), although the number of cases is very small. Heterozygotes show partial molecular effects and a possibly increased cancer risk: *"At present we must consider healthy heterozygous family members as being at some increased risk of hematologic malignancy, but this is difficult to quantify"* (PMID 32518946).
- **Expressivity:** variable. Impaired T-cell apoptosis and autoimmunity were present in the H1382R brothers but absent in the null-allele P3: *"impaired T-cell apoptosis shows variable expressivity in TET2 deficiency"*.
- **Anticipation and germline mosaicism:** not reported. One 2023 allele was probably de novo.
- **Founder effect, geography and consanguinity:** the 2020 families were consanguineous and from one community. Ethnicity is not stated in the main text, and a founder effect has not been formally shown. The 2023 patient was Spanish (Madrid), with non-consanguineous Caucasian parents.
- **Prevalence, incidence and carrier frequency:** unknown. Fewer than 10 patients have been reported (4 found here). Homozygous null genotypes are absent from gnomAD.
- **Sex ratio:** 2 males and 2 females in the reported cases.

---

## 10. Diagnostics

**Laboratory tests and biomarkers:**
- Lymphocyte immunophenotyping: increased TCRαβ+ CD4−CD8− DNT cells, absent class-switched memory B cells (CD19+CD27+IgD−), reduced circulating Tfh, Th1 and Th17.
- ALPS serum biomarkers: sFasL, IL-10, sCD25, vitamin B12.
- Immunoglobulins: hypergammaglobulinemia or IgA deficiency.
- In vitro Fas-induced apoptosis assay (annexin V/PI): abnormal in 2/3.
- **Disease-specific biomarkers:** TET2 immunoblot on PBMC (absent or reduced protein) and global DNA methylation or 5hmC quantification. These are research assays (PMIDs 32518946, 36066697).

**Imaging and pathology:**
- Imaging: CT or PET-CT for lymphadenopathy, organomegaly and lymphoma staging; skull imaging showed extramedullary hematopoiesis.
- Lymph-node biopsy findings:
  - EBV-associated follicular hyperplasia
  - Hodgkin-like polymorphic B-LPD
  - Tfh-phenotype PTCL with clonal *TCRG* rearrangement
  - PMBCL, DLBCL, and ALK-negative ALCL (CD30+)

**Genetic testing:**
- Whole exome sequencing identified all reported cases. The 2023 patient was missed by a 192-gene IEI panel and found by WES (PMID 36066697).
- *TET2* should be on IEI/ALPS-like panels. It is on PanelApp's immune-dysregulation panels.
- Chromosomal microarray can detect 4q24 deletions (shown for a monoallelic case).
- Phasing by PCR-SSP or parental testing is needed to confirm compound heterozygosity.
- **Germline versus somatic caution:** *TET2* variants are common somatic CHIP and lymphoma mutations. Confirmation in non-hematopoietic tissue (fibroblasts) or remission marrow, plus segregation, is advisable. The 2023 paper used remission marrow to support germline origin in the monoallelic patient.

**Differential diagnosis:**
- Classic ALPS (*FAS*, *FASLG*, *CASP10*)
- ALPS-like disorders (*CTLA4*, *LRBA*, *STAT3* gain of function, *PIK3CD*, *KRAS*/*NRAS* RALD, *MAGT1*). The 2020 WES excluded these explicitly.
- DOCK8 and TPP2 deficiency, which have a similar lack of class-switched memory B cells (PMID 32518946)
- Monoallelic germline *TET2* deficiency

**Screening.** No newborn screening exists. Cascade testing of relatives is appropriate. The 2020 authors suggest *"targeted screening among children with lymphoid malignancy, especially on a background of consanguinity and immunodeficiency"*.

---

## 11. Outcome and prognosis

**Outcomes of the four biallelic patients:**
- **P2** rejected a haploidentical maternal transplant and died of sepsis in infancy.
- **P3** died after HSCT, with graft loss, multi-organ failure and grade III GVHD, then palliative care.
- **P1** survived with mixed chimerism, *"symptomatic relapse of ALPS and disordered hematopoiesis"*, and transfusion-dependent anemia (PMID 32518946). The authors summarise: *"outcomes were universally poor"*.
- **2023 compound-heterozygous patient:** *"died early due to transplant related toxicity"* after a matched unrelated donor HSCT in March 2021 (PMID 36066697).

**Summary:**
- Mortality is 3/4 reported patients. Death occurred in infancy, adolescence and young adulthood.
- Survival rates and life expectancy cannot be calculated.
- **Main complications:** lymphoma, sepsis, tumour lysis syndrome with renal failure, bronchiectasis, graft failure, GVHD.
- **Prognostic factors:** these are unknown. Lymphoma development and HSCT toxicity are the main determinants of death in the reported cases.

---

## 12. Treatment

No disease-specific therapy or trials exist. The treatments that were used are listed below.

| Intervention | NCIT term | Use and outcome |
|---|---|---|
| IVIG / immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | High-dose immunomodulation (P1), replacement (P2, P3). P1 initially responded well. |
| Rituximab | NCIT:C1702 (Rituximab) | Immunomodulation and B-LPD treatment (P1). |
| Corticosteroids | NCIT:C2322 (Corticosteroid) | Autoimmunity (P1), and methylprednisolone for lymphoma (P2). |
| Antiviral therapy | NCIT:C517 (Ganciclovir); CHEBI:465284 (ganciclovir) | CMV infection (P1, P2). |
| Antibiotic prophylaxis and physiotherapy | NCIT:C51993 (Antibiotic Prophylaxis) | P3. Bronchiectasis still progressed. |
| EBV-specific cytotoxic T cells | Closest term: NCIT:C12920 (EBV-Specific Cytotoxic T-Lymphocyte) | Four doses in P1, *"with therapeutic benefit"*. |
| Chemotherapy | NCIT:C9760 (R-CHOP Regimen) | Vincristine + rituximab (P1, complicated by tumour lysis syndrome); cyclophosphamide + methylprednisolone + one dose of vincristine (P2); R-CHOP with remission (P3); FAB/LMB protocol, then BV-CHP and BV-ESHAP (2023 patient). |
| Splenectomy | NCIT:C15328 (Splenectomy) | P1, before HSCT. |
| Allogeneic HSCT | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation); NCIT:C15431 (Hematopoietic Cell Transplantation) | 4/4 transplanted. Outcomes were 1 graft rejection with death, 1 graft loss with death, 1 mixed chimerism with relapse, and 1 transplant-related death. Early autologous T-cell reconstitution occurred *"despite a T-depleting conditioning regimen containing full dose serotherapy"*. |
| Sirolimus | NCIT:C1212 (Sirolimus) | **No report of use in IMD75 was retrieved.** It is used in ALPS and ALPS-like disease generally; this is not verified for TET2. |

Chemical terms for the drugs: CHEBI:4027 (cyclophosphamide), CHEBI:28445 (vincristine), CHEBI:9168 (sirolimus).

**Implications for treatment strategy.** These are inferred from the case reports:
- The cell-autonomous proliferative advantage of TET2-deficient lymphocytes may argue for more intensive or myeloablative conditioning and close chimerism monitoring. The authors do not set out a protocol.
- No targeted epigenetic therapy, gene therapy, CAR-T or vitamin C (TET-activating) approach has been tried in IMD75.
- Pharmacogenomics: none known.
- ClinicalTrials.gov was not searched successfully, and no IMD75 trials were identified.

---

## 13. Prevention

- **Primary prevention:** genetic counselling for consanguineous families with an affected child (25% recurrence risk). Carrier testing of relatives, and prenatal or preimplantation diagnosis once familial variants are known, follow standard AR practice; no TET2-specific guideline exists. Heterozygous carriers may carry some increased risk of hematologic malignancy (PMID 32518946).
- **Secondary prevention:** early WES in children with ALPS-like disease and lymphoma, plus surveillance of lymphadenopathy for transformation to lymphoma.
- **Tertiary prevention:** immunoglobulin replacement and antibiotic prophylaxis, CMV and EBV monitoring, and timely HSCT evaluation.
- **Immunization:** pneumococcal response was impaired in P3. Live vaccines would normally be avoided in combined immunodeficiency, but this is general IEI practice and not TET2-specific.
- **Public health and environmental measures:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring TET2-deficiency disease was found in companion animals or livestock (no OMIA entry was located).
- **Orthologs:** mouse *Tet2* (MGI:2443298, from the HGNC record) in NCBITaxon:10090 (Mus musculus), and zebrafish *tet2* in NCBITaxon:7955 (Danio rerio). Their NCBI Gene IDs could not be retrieved.
- **Conservation:** the TET-mediated 5mC oxidation mechanism is conserved. The authors say murine 5hmC reduction in homozygous mutants mirrors the patients.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

**Tet2 knockout and conditional mice** (Moran-Crusio et al., *Cancer Cell* 2011, PMID 21723200; findings seen via secondary sources):
- *"Tet2 loss leads to a progressive enlargement of the hematopoietic stem cell compartment and eventual myeloproliferation in vivo including splenomegaly, monocytosis, and extramedullary hematopoiesis."*
- The mice develop a CMML-like disease with incomplete penetrance and long latency.
- This model recapitulates the myeloid skewing, monocytosis, splenomegaly and extramedullary hematopoiesis seen in patients.

**B-cell Tet2 loss** (Dominguez et al., *Cancer Discov* 2018, PMID 30274972):
- Title: "TET2 deficiency causes germinal center hyperplasia, impairs plasma cell differentiation, and promotes B-cell lymphomagenesis".
- This recapitulates the plasma-cell differentiation block and the B-lymphoma predisposition. The 2020 authors cite it as concordant.

**T-cell and Tfh findings:**
- Tet2-deficient mice accumulate Tfh-like cells and develop Tfh-like lymphoma (per secondary sources; a 2022 *Blood* study reported "Tet2 loss accelerates the development of TFH-like lymphomas"). This matches P2's Tfh-type PTCL.
- TET2 loss affects T-helper subset differentiation, and Treg instability needs Tet2/Tet3 double knockout (PMID 32518946 discussion).

**Limitations of the mouse models:**
- *"Whereas an immunodeficiency phenotype has not been reported for TET2 KO mice to date…"*.
- KO mice *"develop normally"*, so there is no developmental delay.
- Impaired T-cell apoptosis and autoimmunity were *"absent from both P3 and the knockout mouse model"* (PMID 32518946).

**Human cellular models:**
- Patient fibroblast-derived iPSC (H1382R) differentiated into hematopoietic progenitors. These showed DNA hypermethylation, myeloid-biased clonogenicity and impaired erythroid and megakaryocytic colonies, with normal reprogramming and pluripotency (PMID 32518946). There is no CL term for iPSC.
- In vitro B-cell to plasma-cell differentiation cultures (CD40L + anti-IgG/M) model the humoral defect.

**Resources:** MGI (MGI:2443298), IMSR, and JAX strains for *Tet2* floxed and KO alleles. Specific strain IDs were not retrieved.

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 32518946 | Stremenova Spegarova J, Lawless D, et al. Germline TET2 loss of function causes childhood immunodeficiency and lymphoma. *Blood* 2020;136(9):1055–1066. doi:10.1182/blood.2020005844 ([eprint](https://eprints.whiterose.ac.uk/id/eprint/161804/)) | Human clinical, in vitro, iPSC |
| 36066697 | López-Nevado M, et al. Novel germline TET2 mutations in two unrelated patients with ALPS-like phenotype and hematologic malignancy. *J Clin Immunol* 2023;43:165–180. doi:10.1007/s10875-022-01361-y ([PubMed](https://pubmed.ncbi.nlm.nih.gov/36066697/)) | Human clinical, functional |
| 40031954 | Harrop et al. Heterozygous germline TET2 loss-of-function variants associated with an ALPS-like phenotype. *Br J Haematol* 2025 ([PMC12078887](https://pmc.ncbi.nlm.nih.gov/articles/PMC12078887/)); abstract only via search | Human clinical, monoallelic |
| 30890702 | Kaasinen E, et al. Impact of constitutional TET2 haploinsufficiency on molecular and clinical phenotype in humans. *Nat Commun* 2019;10:1252 ([PMC6424975](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6424975/)) | Human, monoallelic |
| 21723200 | Moran-Crusio K, et al. Tet2 loss leads to increased hematopoietic stem cell self-renewal and myeloid transformation. *Cancer Cell* 2011 ([PMC3194039](https://pmc.ncbi.nlm.nih.gov/articles/PMC3194039)) | Mouse |
| 30274972 | Dominguez PM, et al. TET2 deficiency causes germinal center hyperplasia, impairs plasma cell differentiation, and promotes B-cell lymphomagenesis. *Cancer Discov* 2018;8:1632–1653 ([PMC6279514](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279514)) | Mouse |
| — | Tangye SG, et al. Human inborn errors of immunity: 2022 update on the classification from the IUIS Expert Committee. *J Clin Immunol* 2022 ([Springer](https://link.springer.com/article/10.1007/s10875-022-01289-3)) | Classification |

Other sources used: [MedGen C5436860](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/eade6ae6e46c5bc2a2228c4c8510309416c6194b/www.ncbi.nlm.nih.gov/medgen/C5436860/index.html), [PanelApp TET2](https://panelapp.genomicsengland.co.uk/panels/398/gene/TET2), [GenCC HGNC:25941](https://search.thegencc.org/genes/HGNC:25941), [ClinVar RCV003150599](https://ncbi.nlm.nih.gov/clinvar/RCV003150599.2), [HGNC REST TET2](https://rest.genenames.org/fetch/symbol/TET2), and the EBI OLS4 API for all ontology CURIEs. A 2026 case report of a heterozygous germline *TET2* carrier with sequential lymphoid malignancies ([PMC12995931](https://pmc.ncbi.nlm.nih.gov/articles/PMC12995931/)) was seen in search results only and is not IMD75.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 106 |
| Resolved | 99 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 89 |
| Terms named correctly | 75 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 13 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030858` (4 mentions) - the report calls it "immunodeficiency 75", "terms endpoint"; MONDO calls it **immunodeficiency 75**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0010702` (2 mentions) - the report calls it "Hypergammaglobulinemia", "Increased circulating immunoglobulin concentration"; HP calls it **Increased circulating immunoglobulin concentration**, and lists "Hypergammaglobulinemia" among its other names
- `HP:0004313` (2 mentions) - the report calls it "Hypogammaglobulinemia"; HP calls it **Decreased circulating immunoglobulin concentration**, and lists "Hypogammaglobulinemia" among its other names
- `HP:0002720` (2 mentions) - the report calls it "IgA deficiency"; HP calls it **Decreased circulating IgA concentration**, and lists "IgA deficiency" among its other names
- `HP:0030388` (2 mentions) - the report calls it "Decreased proportion of class-switched memory B cells", "Decreased class-switched memory B cell proportion"; HP calls it **Decreased class-switched memory B cell proportion**, and lists "Decreased proportion of class-switched memory B cells" among its other names
- `HP:0012311` (2 mentions) - the report calls it "Monocytosis"; HP calls it **Increased total monocyte count**, and lists "Monocytosis" among its other names
- `HP:0011897` (2 mentions) - the report calls it "Neutrophilia"; HP calls it **Increased total neutrophil count**, and lists "Neutrophilia" among its other names
- `GO:0044029` (2 mentions) - the report calls it "DNA demethylation", "positive regulation of gene expression via chromosomal CpG island demethylation"; GO calls it **positive regulation of gene expression via chromosomal CpG island demethylation**, and lists "DNA demethylation" among its other names
- `GO:0070579` (2 mentions) - the report calls it "5-methylcytosine dioxygenase activity (also "methylcytosine dioxygenase activity")", "DNA 5-methylcytosine dioxygenase activity"; GO calls it **DNA 5-methylcytosine dioxygenase activity**
- `GO:0045190` (2 mentions) - the report calls it "class switch recombination", "isotype switching"; GO calls it **isotype switching**, and lists "class switch recombination" among its other names
- `CHEBI:76792` (2 mentions) - the report calls it "5-hydroxymethylcytosine"; CHEBI calls it **5-(hydroxymethyl)cytosine**, and lists "5-hydroxymethylcytosine" among its other names
- `CHEBI:29073` (1 mention) - the report calls it "vitamin C (L-ascorbic acid)"; CHEBI calls it **L-ascorbic acid**
- `NCIT:C121331` (4 mentions) - the report calls it "Intravenous Immunoglobulin (also "Immune Globulin")", "Intravenous Immunoglobulin Therapy"; NCIT calls it **Intravenous Immunoglobulin Therapy**, and lists "Intravenous Immunoglobulin" among its other names
- `NCIT:C51993` (2 mentions) - the report calls it "Antibiotic prophylaxis (also "Prophylactic Antibiotic")", "Antibiotic Prophylaxis"; NCIT calls it **Antibiotic Prophylaxis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0030858` - called "immunodeficiency 75", "terms endpoint"
- `HP:0010702` - called "Hypergammaglobulinemia", "Increased circulating immunoglobulin concentration"
- `HP:0030388` - called "Decreased proportion of class-switched memory B cells", "Decreased class-switched memory B cell proportion"
- `GO:0044029` - called "DNA demethylation", "positive regulation of gene expression via chromosomal CpG island demethylation"
- `GO:0070579` - called "5-methylcytosine dioxygenase activity (also "methylcytosine dioxygenase activity")", "DNA 5-methylcytosine dioxygenase activity"
- `GO:0045190` - called "class switch recombination", "isotype switching"
- `NCIT:C121331` - called "Intravenous Immunoglobulin (also "Immune Globulin")", "Intravenous Immunoglobulin Therapy"
- `NCIT:C51993` - called "Antibiotic prophylaxis (also "Prophylactic Antibiotic")", "Antibiotic Prophylaxis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0018194` (1 mention)
- `MEDGEN:1741014` (1 mention)
- `OMIM:619126` (2 mentions)
- `Orphanet:664729` (2 mentions), reported as "MONDO cross-reference; the Orphanet page itself was not opened"
- `UMLS:C5436860` (1 mention)
- `MGI:2443298` (3 mentions)