---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:32:13.065899'
end_time: '2026-12-24T08:40:46.346040'
duration_seconds: 513.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MYCBP2-Related Developmental Delay With Corpus Callosum Defects
  mondo_id: MONDO:1060117
  category: Mendelian
  causal_genes: MYCBP2
  omim_id: not recorded
  synonyms: MDCD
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
  web_search_requests: 5
  num_turns: 27
  total_cost_usd: 1.85549675
  session_id: 1085c718-c48e-40d3-8bf0-b8f04f351887
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Read
  tool_calls: 83
  retrieval_calls: 77
  assistant_text_blocks: 12
citation_count: 8
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  quotes_checked: 6
  quotes_valid: 5
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:36200388
  relevance_assessed: 8
  on_topic: 8
  unresolved_references:
  - DOI:10.1101/2024.12.18.24319147
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 22
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MYCBP2-Related Developmental Delay With Corpus Callosum Defects
- **MONDO ID:** MONDO:1060117 (if available)
- **Causal gene(s):** MYCBP2
- **OMIM:** not recorded
- **Synonyms:** MDCD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MYCBP2-Related Developmental Delay With Corpus Callosum Defects** covering all of the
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

I'll research this disease now. Let me start by searching for primary literature on MYCBP2-related disorder.

Let me fetch the primary 2023 paper and the follow-up reports for detailed content.

The primary paper hit a CAPTCHA. Let me try alternate sources for it, plus gather ontology/mechanism data.

The given MedGen ID was wrong, and key pages hit CAPTCHAs. Let me use reliable API endpoints via curl for the primary paper and ontology lookups.

I'll run the curl commands individually.

Curl needs approval unavailable here. Let me use the web-fetch agent on Europe PMC and ontology API endpoints, which return clean data.

MONDO confirmed. Let me try the NCBI BioC API (plain-text, often bypasses the CAPTCHA) and Semantic Scholar for the primary paper, plus gene IDs via alternate hosts.

Let me read the proxy README for WebFetch fixes, and retry the primary paper on PMC/PubMed (PMC worked for the other articles).

Primary paper is CAPTCHA-blocked on NCBI and proxy-refused elsewhere. Let me try remaining reachable sources (GeneCards, phenomegene, Seattle Children's) and one more route for the primary paper.

Most hosts are proxy-refused; EBI OLS and some PMC articles work. Let me retrieve the ontology CURIEs I need (so I cite only looked-up terms) via the EBI OLS4 API.

I have ontology terms and the two follow-up papers. Let me do targeted searches to recover the primary paper's per-patient variants and phenotype frequencies, since direct access is CAPTCHA-blocked.

I have enough verified material to write the report. Direct access to the 2023 primary paper (AlAbdi et al.) was CAPTCHA-blocked, but its content is recoverable through two follow-up papers I accessed in full and through search-surfaced abstract/figure text; I attribute accordingly and flag gaps. Writing the report now.

---

# Research Report: MYCBP2-Related Developmental Delay With Corpus Callosum Defects (MDCD)

**MONDO:1060117 · Causal gene: MYCBP2 (HGNC:23386) · Category: Mendelian neurodevelopmental disorder**

**Interpretation note (stated up front, per instructions):** This report concerns the disorder defined by `MONDO:1060117 (MYCBP2-related developmental delay with corpus callosum defects)`, whose causal gene is **MYCBP2** (MYC-binding protein 2; an atypical RING-family E3 ubiquitin ligase, also called PAM/Phr1). The abbreviation is **MDCD**. The disorder was delineated in 2023 and is distinct from the MYCBP2 associations incidentally listed by some gene aggregators (e.g., GeneCards lists Knobloch syndrome 2 and an "alacrima, achalasia, impaired intellectual development" entry against this gene; those are not the MDCD entity and are treated separately only where noted).

**Evidence-base and access caveat:** The entire human literature on MDCD is very small — essentially one eight-patient delineating cohort (AlAbdi, Desbois et al., *Brain* 2023) plus two 2025–2026 single-family follow-up reports. I was **unable to directly retrieve the full text of the primary 2023 paper** (NCBI/PMC returned CAPTCHA pages and publisher/mirror hosts were refused by the environment proxy). Claims attributed to AlAbdi et al. 2023 below are drawn from (a) the two follow-up papers that I read in full and that quote it, and (b) search-engine-surfaced abstract and figure-caption text. Where a figure I could not read matters, I say so. The two follow-up reports (`PMC12588063`, `PMC12811285`) and the MONDO record (`OLS4`) were retrieved directly in this session.

---

## 1. Disease Information

**Overview.** MDCD is a rare autosomal-dominant neurodevelopmental disorder caused by heterozygous loss-of-function variants in *MYCBP2*. Its core features are **variable corpus callosum defects** (ranging from mild thinning to complete agenesis) together with a **broad spectrum of neurobehavioural deficits**: developmental delay, intellectual disability, epilepsy/seizures, and autistic features. The MONDO definition describes it as "a neurodevelopmental disorder caused by a mutation in the MYCBP2 gene, with variable corpus callosum defects … and neurobehavioural deficits (developmental delay, intellectual disability, epilepsy, autistic features)" (paraphrased from the OLS4 record for `MONDO:1060117`, definition citation PMID 36200388; https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_1060117).

**Key identifiers:**
- **MONDO:** `MONDO:1060117 (MYCBP2-related developmental delay with corpus callosum defects)` — confirmed directly via OLS4.
- **OMIM (phenotype):** None as of mid-2025. The 2025 familial report states MYCBP2 "is not associated to any phenotype in OMIM, ClinGen or GenCC (accessed 20 June 2025)" (Maleva Kostovska et al. 2025, PMID 41200582; https://pmc.ncbi.nlm.nih.gov/articles/PMC12588063/).
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No dedicated code found; the OLS4 MONDO record carries **no OMIM, Orphanet, or MedGen cross-references** (`obo_xref: null`). Not available.
- **MONDO term-tracker:** monarch-initiative/mondo issue #9033 (from the OLS4 record).

**Synonyms / alternative names:** "MDCD" (abbreviation; from the MONDO record). The disorder is also referred to descriptively as "MYCBP2-associated neurodevelopmental disorder" (Pham et al. 2026, PMID 41543631; https://pmc.ncbi.nlm.nih.gov/articles/PMC12811285/). The 2025 paper contains two apparent typographical expansions ("developmental and degenerative"); the correct expansion is "developmental delay with corpus callosum defects."

**Note on a MedGen ID mismatch I encountered:** The MedGen UID 1841073 that appeared in a search result does **not** correspond to MDCD — it is RFX7-related MRD71. I flag this so the knowledge-base entry is not cross-linked to the wrong MedGen concept.

**Data derivation:** Information is derived from **aggregated disease-level resources** (MONDO) and from **individual patient reports** in primary literature (deep-phenotyped case series/reports; no EHR-scale cohort exists).

---

## 2. Etiology

**Primary cause.** MDCD is a **monogenic (Mendelian) genetic disorder**. It is caused by heterozygous, predominantly **loss-of-function variants in *MYCBP2***. The delineating study reported that eight unrelated patients each carried a **distinct de novo variant** and argued the mechanism is **haploinsufficiency / loss of function** (AlAbdi, Desbois et al., *Brain* 2023, PMID 36200388; title: "Loss-of-function variants in MYCBP2 cause neurobehavioural phenotypes and corpus callosum defects"; https://academic.oup.com/brain/article/146/4/1373/6749032). No environmental, infectious, or toxic cause is implicated.

**Genetic risk factors.** The causal variant in *MYCBP2* is itself the determinant; no separate susceptibility loci or modifier genes have been established for MDCD. *MYCBP2* is a highly constraint-intolerant gene: the 2025 report cites **gnomAD pLI = 1** and **LOEUF = 0.204**, indicating strong intolerance to loss-of-function variation (Maleva Kostovska et al. 2025, PMID 41200582). *MYCBP2* is also flagged as an autism candidate by SFARI (search-surfaced; direct access blocked).

**Environmental risk factors / protective factors / gene-environment interactions.** **Not applicable / none reported.** As a de-novo-dominant Mendelian condition, no environmental risk, protective, dietary, lifestyle, or gene–environment-interaction factors have been described in the literature. (One confounder noted: a proband born at 34 weeks had prematurity-attributable white-matter lesions — an environmental/perinatal overlay, not a disease mechanism; Pham et al. 2026.)

---

## 3. Phenotypes

The phenotype spectrum is defined chiefly by AlAbdi et al. 2023 (8 patients) and expanded by the two follow-up families. Frequencies below should be read as approximate given the tiny N; I give exact counts where I could verify them.

**Core spectrum (per MONDO definition and Pham et al. 2026 intro):** intellectual disability, developmental delay, epilepsy, facial dysmorphism, ocular abnormalities, corpus callosum abnormalities, and autistic features (Pham et al. 2026, PMID 41543631, quoting the delineating spectrum).

| Phenotype | Type | Frequency (verified detail) | HPO term (looked up this session) |
|---|---|---|---|
| Global developmental delay | clinical/developmental | Core feature; defining | `HP:0001263 (Global developmental delay)` |
| Intellectual disability | cognitive | Core; e.g., one 2023 patient (R2669*) "severe intellectual disability" | `HP:0001249 (Intellectual disability)` |
| Corpus callosum abnormality | imaging/structural | **4 of 5 imaged patients** in the 2023 cohort had CC defects, "from mild thinning to complete agenesis" (search-surfaced from AlAbdi et al.) | `HP:0001274 (Agenesis of corpus callosum)`; `HP:0002079 (Hypoplasia of the corpus callosum)` |
| Seizures / epilepsy | neurological | Present in a subset (e.g., 2023 R2669* patient had seizures; mother in 2025 family had childhood-onset seizures) | `HP:0001250 (Seizure)` |
| Autistic features / ASD | behavioral | Reported across cohort; proband in 2026 report had DSM-5-TR-diagnosed ASD | `HP:0000729 (Autistic behavior)` |
| Delayed speech / nonverbal | developmental | Common; 2023 R2669* patient nonverbal; 2026 proband "no expressive speech" at 3 y; 2025 son "largely non-verbal" | `HP:0000750 (Delayed speech and language development)` |
| Facial dysmorphism | morphological | Reported in 2023 cohort and in the 2025 family (mother + both sons) | `HP:0001999 (Abnormal facial shape)` |
| Microcephaly | growth/structural | Both sons in 2025 family had microcephaly | `HP:0000252 (Microcephaly)` |
| Ocular abnormalities | ophthalmologic | Listed in the core spectrum; strabismus in 2025 son 1 | `HP:0000486 (Strabismus)` |
| Hypotonia | neuromuscular | Part of broader NDD phenotype (not confirmed per-patient in accessible text) | `HP:0001290 (Generalized hypotonia)` / `HP:0001252 (Hypotonia)` |
| Constipation / GI dysfunction | GI/autonomic | Proband in 2026 report: chronic constipation with fecal impaction | `HP:0002019 (Constipation)` |
| Feeding difficulties | GI/developmental | Reported in NDD context | `HP:0011968 (Feeding difficulties)` |
| Aggression / sleep disturbance / behavioral | behavioral | 2026 proband: aggression (biting, scratching), night terrors, sleep disturbance | `HP:0000718 (Aggressive behavior)` |

**Phenotype characteristics.**
- **Age of onset:** Congenital/neonatal to early childhood. Corpus callosum defects are developmental (prenatal). Developmental delay is typically recognized in infancy (e.g., 2026 proband: language delay flagged at the 15-month check; ASD assessed at 31 months).
- **Severity:** **Highly variable** — from severe intellectual disability with agenesis of the corpus callosum and seizures (2023 R2669* patient) to **mild, isolated executive dysfunction with normal IQ and normal corpus callosum** in a carrier adult (mother in Pham et al. 2026, FSIQ 103). The authors explicitly emphasize "highly variable expressivity" (Pham et al. 2026, PMID 41543631).
- **Progression:** Generally **static/non-progressive** (a congenital/structural neurodevelopmental disorder). No clear neurodegenerative course is established; the 2025 "degenerative" wording appears to be a typo.
- **Frequency among affected individuals:** Not every carrier shows every feature; some carriers are only mildly affected (see Section 9, penetrance/expressivity).

**Quality-of-life impact.** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist for MDCD. Functional impact is inferred from severe cases (nonverbal status, dependence) versus mild cases (near-normal function). Per-phenotype QoL data: **not available.**

---

## 4. Genetic / Molecular Information

**Causal gene.** `HGNC:23386` **MYCBP2** (MYC-binding protein 2), chromosome **13q** (the 2025 report gives genomic position **chr13:77,140,935 (hg38)** for its variant, consistent with 13q22). Reference transcripts used in the literature: **NM_015057.5 / NM_015057.4**. The gene encodes a very large (~4,600-aa) protein of the **PHR family** (named for **P**am/MYCBP2, **H**ighwire in *Drosophila*, **R**PM-1 in *C. elegans*), functioning as an **atypical RING-type E3 ubiquitin ligase** and intracellular signalling hub with conserved roles in axon development (AlAbdi et al. 2023; NCBI gene description surfaced in search: "member of the PHR … family").

**Pathogenic variants (all verified instances in MDCD literature):**

| Patient/source | cDNA | Protein | Type | Origin | Classification |
|---|---|---|---|---|---|
| 2023 cohort (one of 8) | c.8005C>T | p.(Arg2669*) | nonsense/truncating | de novo | pathogenic (per cohort) |
| 2023 cohort | one distinct variant per patient (8 total; mix includes missense and truncating) | — | missense + LoF; one modeled as p.Leu3948Gln (RPM-1 L3948Q construct) | **all de novo** | LoF-supporting |
| Maleva Kostovska 2025 (familial) | NM_015057.5 c.7311del | p.(Leu2438Trpfs*3) [p.(L2438Wfs*3)] | frameshift (truncating; NMD + C-terminal truncation, removes RING + TC domains) | inherited (mother → 2 sons) | **likely pathogenic** (PVS1, PM2; CADD 22.5) |
| Pham 2026 (familial) | NM_015057.4 c.4409dup | p.(Leu1470Phefs*7) | frameshift duplication (truncation) | maternally inherited | "pathogenic" (ACMG criteria not stated) |

Sources: AlAbdi et al. 2023 (PMID 36200388); Maleva Kostovska et al. 2025 (PMID 41200582, PMC12588063); Pham et al. 2026 (PMID 41543631, PMC12811285).

- **Variant classes:** nonsense, frameshift (both NMD-predicted truncating), and missense (the 2023 cohort included missense variants functionally modeled in *C. elegans*). One de novo missense variant (RPM-1 equivalent V682F) was reported in a separate context linked to highly superior autobiographical memory (medRxiv 2024 preprint, doi 10.1101/2024.12.18.24319147 — unverified beyond search).
- **Allele frequency:** The verified variants are **absent from gnomAD** (v2.1.1 and v4.1.0) and from a ~1,415-exome in-house set (2025 report). Gene-level constraint: **pLI = 1, LOEUF = 0.204** (loss-of-function intolerant).
- **Somatic vs germline:** **Germline** throughout (de novo or transmitted).
- **Functional consequence:** **Loss of function** is the mechanism argued by the delineating study ("Loss-of-function variants…"; haploinsufficiency). Truncating variants eliminate the C-terminal **RING** and **TC (tensin-C2-like)** catalytic domains required for ubiquitin-ligase activity (2025 report).
- **Domains affected:** RING (E3 ligase catalytic), TC domain, and MYC-binding domain (MBD) — the 2025 variant lies in the MBD, "the same domain" as the 2023 R2669* variant (Maleva Kostovska et al. 2025).

**Modifier genes / epigenetics / chromosomal abnormalities.** No MDCD-specific modifier genes, methylation signature (episignature), or recurrent chromosomal rearrangement has been reported. Chromosomal microarray was normal in the 2026 proband. **Not available / none reported.**

Relevant molecular-function GO terms (looked up): `GO:0004842 (ubiquitin-protein transferase activity)`, `GO:0000209 (protein polyubiquitination)`.

---

## 5. Environmental Information

**Not applicable.** MDCD is a monogenic germline disorder. No environmental factors, lifestyle factors, or infectious agents are implicated in its causation. (The only environmental element in the case literature is unrelated prematurity in two probands, producing confounding perinatal white-matter findings rather than disease pathology.)

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. A heterozygous **loss-of-function variant in *MYCBP2*** (nonsense/frameshift causing NMD and truncation of the RING+TC catalytic region, or a damaging missense) **leads to** reduced/abolished MYCBP2 E3 ubiquitin-ligase activity (haploinsufficiency). *(Demonstrated for truncating alleles by domain loss; inferred for missense via worm modeling.)*
2. Reduced MYCBP2 ligase activity **results in** failure to **polyubiquitinate and inhibit the autophagy-initiating kinase UNC-51/ULK** (the conserved RPM-1→UNC-51/ULK brake on autophagy). *(Demonstrated in C. elegans; the human orthologous step is inferred.)*
3. Loss of this brake **leads to** **de-repressed, increased neuronal autophagy** — in the worm model, abnormal axonal accumulation of the autophagy marker **LGG-1/LC3** and increased axonal autophagosome formation. (Search-surfaced from AlAbdi et al.: variants "caused abnormal axonal accumulation of the autophagy marker LGG-1/LC3 … increased axonal autophagosome formation.")
4. Excess axonal autophagy and disrupted MYCBP2/PHR signalling **result in** **abnormal axon development/termination** and impaired synapse maintenance. *(Demonstrated for RPM-1 in C. elegans; some patient variants did NOT produce an axon-termination defect — e.g., the RPM-1 L3948Q CRISPR edit behaved like control — indicating variant-specific/partial effects. Branch point.)*
5. Aberrant axon guidance/termination during brain development **leads to** **corpus callosum maldevelopment** (commissural axons fail to cross/terminate correctly → thinning to complete agenesis) and to broader cortical mis-wiring. *(Inferred link between the conserved axonal mechanism and the human callosal phenotype; the delineating authors propose this.)*
6. Disrupted neural circuit formation **results in** the **clinical phenotype**: developmental delay, intellectual disability, autistic features, seizures; in the worm, an analogous circuit readout is **abnormal behavioural habituation**. (Search-surfaced: variants cause "abnormal behavioral habituation.")

**Molecular pathways / cellular processes.** Core pathway = **PHR-family E3 ubiquitin ligase signalling → ubiquitin-proteasome regulation of autophagy**. RPM-1/MYCBP2 polyubiquitinates UNC-51/ULK to **restrict autophagy** (`GO:0006914 (autophagy)`, `GO:0000209 (protein polyubiquitination)`, `GO:0004842 (ubiquitin-protein transferase activity)`). Downstream neuronal processes: **axon development / axon guidance / growth-cone dynamics** (`GO:0030424 (axon)`, `GO:0007411 (axon guidance)`, `GO:0030426 (growth cone)`). In other PHR-biology contexts MYCBP2 also regulates **DLK/MAPK (p38/PMK-3) stress signalling**, though my accessible sources did not confirm DLK-1 involvement specifically in the MDCD variant study.

**Protein dysfunction.** Truncation removes the catalytic **RING** and **TC** domains → loss of ubiquitin-transfer activity; missense variants are modeled to impair function variably (loss-of-function, not gain). **UniProt accession not retrievable this session** (host proxy-refused), so I do not cite a specific UniProt ID.

**Cell types / compartments.** Principal cell type: **`CL:0000540 (neuron)`** (commissural/projection neurons of the forebrain). Subcellular locus of mechanism: the **axon (`GO:0030424`)** and **growth cone (`GO:0030426`)**; the regulated process is cytoplasmic **autophagosome** formation.

**Metabolic, immune, metabolomic/proteomic/lipidomic, single-cell/spatial, functional-genomics screen data:** No MDCD-specific datasets identified. **Not available.**

---

## 7. Anatomical Structures Affected

- **Primary organ / system:** **Central nervous system / brain** — `UBERON:0001017 (central nervous system)`. The hallmark structure is the **`UBERON:0002336 (corpus callosum)`**, the major interhemispheric white-matter commissure. Involvement is typically **midline / bilateral** (agenesis or diffuse thinning).
- **Tissue level:** **Nervous tissue / white matter** — `UBERON:0002316 (white matter)` (callosal and, in one premature proband, incidental centrum semiovale lesions attributed to prematurity, not MDCD).
- **Cell level:** **Neurons** (`CL:0000540`), specifically commissural/projection neurons whose axons form the corpus callosum.
- **Subcellular level:** **Axon** (`GO:0030424`) and **growth cone** (`GO:0030426`); the pathology centres on axonal autophagosome regulation.
- **Secondary involvement:** eyes/ocular structures (ophthalmologic abnormalities, strabismus), and possibly the **enteric/GI system** (constipation in one proband — plausibly reflecting broad neuronal/axonal involvement, though unproven).
- **Lateralization:** Corpus callosum defects are **midline and bilateral/symmetric** by nature.

---

## 8. Temporal Development

- **Onset:** **Congenital** for the structural (corpus callosum) component; **infancy/early childhood** for recognized developmental delay and autism (e.g., 2026 proband flagged at 15 months, ASD-assessed at 31 months). Onset pattern is **insidious/developmental**, not acute.
- **Progression:** Generally **static/stable** (a developmental, non-progressive encephalopathy). No validated staging system exists. Seizures, when present, can begin in childhood and persist (2025 family mother, on anti-seizure medication since childhood).
- **Course:** Chronic, **lifelong**. No remission of the structural or cognitive features is described; seizures may be treatment-responsive.
- **Critical period:** The vulnerable window is **prenatal/early-postnatal neurodevelopment** (commissural axon guidance and synaptogenesis). No intervention window is established.

---

## 9. Inheritance and Population

- **Epidemiology:** **Ultra-rare.** No prevalence or incidence estimate exists. The entire reported literature comprises ~8 original patients plus two families (≈3 + 2 further individuals). Prevalence/incidence: **not available.**
- **Inheritance pattern:** **Autosomal dominant.** Originally described exclusively with **de novo** variants (all 8 in AlAbdi et al. 2023; "Previously all known individuals (N = 8) have been described with de novo variants" — Pham et al. 2026). **Inherited (transmitted) cases are now documented**: a frameshift transmitted mother→two sons (Maleva Kostovska et al. 2025) and a maternally inherited frameshift (Pham et al. 2026, read counts: mother 47%/55, proband 40%/52, father 0%/81).
- **Penetrance / expressivity:** **Incomplete penetrance and markedly variable expressivity.** The clearest evidence: a carrier mother with a truncating variant had **near-normal cognition (FSIQ 103)**, only subtle executive inefficiency, **normal corpus callosum**, and no ID diagnosis, while her son was globally delayed with ASD (Pham et al. 2026 — authors stress "highly variable expressivity"). In the 2025 family, the carrier mother had mild-to-moderate ID and seizures while her young sons showed microcephaly and speech delay. Two maternal uncles in that family had mild ID but declined testing (carrier status unconfirmed).
- **Genetic anticipation:** Not established (no repeat-expansion mechanism; MDCD is not a repeat disorder).
- **Germline mosaicism:** Not assessed/reported (2026 report explicitly did not assess mosaicism).
- **Founder effects / consanguinity / carrier frequency:** None reported; variants are private and absent from gnomAD, so carrier frequency is effectively ~0 in reference populations.
- **Population demographics:** No ethnic/geographic predilection established; reported families span Middle Eastern, Balkan (North Macedonia), and US cohorts. **Sex ratio and age distribution:** not meaningfully estimable from the tiny N (reported probands include both sexes; the two detailed inherited probands are male, with carrier mothers).

---

## 10. Diagnostics

- **Genetic testing is the diagnostic cornerstone.** Diagnosis is made by identifying a heterozygous pathogenic/likely-pathogenic *MYCBP2* variant.
  - **Exome (WES) / genome (WGS) sequencing**, typically **trio** (proband + parents), is the principal route — it identified variants in all reported cases and established de novo vs inherited status (trio WES in Pham et al. 2026; research/clinical exome in the others).
  - **Chromosomal microarray** and **Fragile X testing** were performed and **normal** in the 2026 proband (used to exclude alternatives), i.e., MDCD is a **sequence-level**, not copy-number, diagnosis.
  - Single-gene testing / gene panels: *MYCBP2* would be included on broad intellectual-disability/autism/epilepsy/corpus-callosum NGS panels (no MDCD-specific panel documented).
- **Variant interpretation** follows **ACMG/AMP** criteria; truncating variants invoke **PVS1** (NMD predicted by AutoPVS1) plus **PM2** (absence from gnomAD) — classified likely pathogenic in the 2025 report.
- **Imaging:** **Brain MRI** is central to the phenotype — defining corpus callosum thinning/dysgenesis/agenesis. Note that a normal MRI does **not** exclude the diagnosis (2026 proband had a **normal corpus callosum** with only nonspecific, prematurity-attributed white-matter foci).
- **Neuropsychological assessment:** Used to characterize ID/ASD and, in carriers, subtle executive dysfunction (2026 report used WAIS-IV, Stroop, Trail Making, Grooved Pegboard, DP-4, ABAS-3, Beery VMI, CARS2, STAT).
- **Laboratory tests / biomarkers / electrophysiology / biopsy:** No disease-specific blood/urine biomarker, enzyme assay, or histopathologic test exists. EEG would be used clinically if seizures occur. **Not available** as diagnostic markers.
- **Omics-based diagnostics (RNA-seq, proteomics, metabolomics, episignature, liquid biopsy):** None validated for MDCD. **Not available.**
- **Differential diagnosis:** Other genetic causes of corpus callosum agenesis/hypoplasia with developmental delay (e.g., other commissural/axon-guidance disorders) and syndromic ID/ASD; distinguished by *MYCBP2* genotype. (The dysgenesis-of-posterior-CC differential SPG45 appeared in search but is a separate gene/entity.)

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No disease-specific mortality or reduced-life-expectancy data reported; MDCD is **not described as life-limiting** per se. Survival/life-expectancy figures: **not available.**
- **Morbidity / function:** Dominated by **neurodevelopmental disability** — intellectual disability, nonverbal or delayed speech, autism, and (in a subset) epilepsy, which drive long-term dependency in severe cases. Milder carriers may be largely independent (isolated executive dysfunction, normal IQ).
- **Disease course:** Chronic, static. Complications include **seizures**, **GI dysfunction (chronic constipation/impaction)**, behavioral problems (aggression, sleep disturbance), and vision issues.
- **Prognostic factors:** Correlation between genotype/variant location and severity is **not yet established**; the same gene produces both severe (agenesis, severe ID, seizures) and mild (normal IQ/MRI) phenotypes, so **variable expressivity limits prognostication**. Presence/absence and degree of corpus callosum defect on MRI, and seizure burden, are pragmatic prognostic indicators. No molecular prognostic biomarker exists.
- **QoL measures:** Not formally studied. **Not available.**

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy for MDCD.** Management is **supportive and symptomatic**, standard for syndromic neurodevelopmental disorders:

- **Pharmacotherapy (symptom-targeted, from the case literature):**
  - **Anti-seizure medication** for epilepsy (2025 family mother, lifelong).
  - **Guanfacine** for behavioral dysregulation/aggression (2026 proband).
  - **Polyethylene glycol** and **sennosides** for chronic constipation; inpatient disimpaction when needed (2026 proband).
  - In a mildly affected carrier adult: **bupropion** and **buspirone** plus psychotherapy for anxiety/depression (2026 mother) — comorbidity management, not disease-directed.
- **Rehabilitative/supportive:** Early intervention, special education (IEP under autism eligibility in the 2026 proband), and speech, occupational, and physical therapy are the mainstays (standard of care; inferred).
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **None.** No gene therapy, ASO, or targeted agent exists or is in trials for MDCD.
- **Surgical/interventional:** None specific (routine care for complications only).
- **Experimental / clinical trials:** **None identified** (no NCT entries for MDCD).
- **Pharmacogenomics / personalized medicine:** Not applicable.
- **Mechanistic outlook (research only):** Because the worm model implicates **de-repressed autophagy** (loss of the MYCBP2→UNC-51/ULK brake), autophagy-modulating strategies are a conceptual target, but this is **entirely preclinical and speculative**.

Relevant NCIT clinical-intervention terms were **not looked up this session** (NCIT lookups were not performed), so I leave NCIT CURIEs unassigned rather than guess.

---

## 13. Prevention

- **Primary prevention:** Not possible for de novo cases. For families with a known transmitted variant, options are **genetic counseling**, **prenatal diagnosis**, and **preimplantation genetic testing** — standard for autosomal-dominant conditions (inferred; no MDCD-specific guideline exists).
- **Secondary prevention / screening:** No population or newborn screening. **Cascade testing** of at-risk relatives is reasonable once a familial variant is known; the 2026 authors note that testing maternal relatives "could yield important information about both inheritance and variable expressivity."
- **Genetic counseling:** Central — must convey **autosomal-dominant inheritance with incomplete penetrance and highly variable expressivity**, which complicates recurrence-risk and prognosis counseling (a mildly affected or apparently unaffected carrier parent can have a severely affected child).
- **Immunization / behavioral / public-health / environmental / prophylaxis measures:** **Not applicable.**

---

## 14. Other Species / Natural Disease

- **Orthologues (functional models, not naturally occurring disease):**
  - *Caenorhabditis elegans* `NCBITaxon:6239` — single orthologue **RPM-1**.
  - *Drosophila melanogaster* `NCBITaxon:7227` — orthologue **Highwire (hiw)**.
  - *Mus musculus* `NCBITaxon:10090` — orthologue **Phr1 / Mycbp2 (Pam)**.
  - (*Danio rerio* `NCBITaxon:7955` has a PHR orthologue but was not a focus of the MDCD study.)
- **Naturally occurring disease in other species:** **None reported.** No OMIA entry or companion-animal/wildlife natural disease was identified for MYCBP2/MDCD. Veterinary relevance: none established.
- **Comparative biology / evolutionary conservation:** The PHR family (Pam/MYCBP2–Highwire–RPM-1) is **strongly evolutionarily conserved** in structure and in its role regulating axon development/termination and synapse formation; this conservation is what makes *C. elegans* a valid model for patient variants (AlAbdi et al. 2023). 
- **Zoonotic potential / cross-species transmission:** **Not applicable** (genetic disorder).

---

## 15. Model Organisms

- **Primary functional model — *C. elegans* (RPM-1):** The delineating study introduced **patient-equivalent variants into the worm orthologue RPM-1** (CRISPR knock-in, e.g., RPM-1 L3948Q; GFP-tagged constructs) to test pathogenicity in vivo. Readouts: **axon development/termination**, **axonal autophagosome/LGG-1(LC3) accumulation**, and **behavioural habituation**. Key findings (search-surfaced from AlAbdi et al.): variants affecting ligase activity caused abnormal axonal LGG-1/LC3 accumulation and increased autophagosome formation, abnormal axon development, and abnormal habituation — supporting **loss of function**; importantly, **some patient variants did not reproduce the axon-termination defect** (e.g., L3948Q behaved like control while null mutants showed severe defects), evidencing **variant-specific/partial** effects.
- **Mechanistic model context:** RPM-1 **polyubiquitinates and inhibits UNC-51/ULK** to restrain autophagy, coupling the E3-ligase to autophagy control of axon termination and synapse maintenance (search-surfaced mechanistic summary).
- **Other systems:** *Drosophila* **Highwire** and mouse **Phr1** are established PHR-pathway models of axon/synapse development (cited background), though the MDCD paper's functional validation centered on *C. elegans*.
- **Model types available:** Invertebrate knock-in/transgenic (worm, fly); mouse knockout/conditional alleles of Phr1 exist in the broader literature. **Model databases:** WormBase (RPM-1), FlyBase (hiw), MGI (Mycbp2/Phr1) — not directly queried this session.
- **Phenotype recapitulation / limitations:** The worm reproduces **cellular/axonal and behavioral** correlates and allows direct variant functional testing, but **cannot model the human corpus callosum** (invertebrates lack it) or higher cognition/autism — so the callosal and neurobehavioural human phenotypes are inferred by homology rather than directly recapitulated.

---

## Summary of Confidence and Gaps

- **Well-supported (directly verified this session):** MONDO identity and definition; autosomal-dominant inheritance with both de novo and inherited variants; incomplete penetrance and highly variable expressivity (including a near-normal carrier); specific variants in the two follow-up families (c.7311del p.L2438Wfs*3; c.4409dup p.L1470Ffs*7); absence from gnomAD; gene constraint (pLI 1, LOEUF 0.204); no OMIM/Orphanet mapping as of mid-2025; symptomatic-only management.
- **Supported but drawn from secondary/quoted/search sources (primary 2023 paper not directly accessible):** the 8-patient de novo cohort; corpus callosum defects in 4/5 imaged patients ranging from thinning to agenesis; the RPM-1/UNC-51/autophagy mechanism and habituation findings; the R2669* phenotype. These should be re-verified against the full text of AlAbdi et al., *Brain* 2023 (PMID 36200388; DOI 10.1093/brain/awac364) when accessible.
- **Not available for MDCD:** quantitative epidemiology; formal penetrance estimates; genotype–phenotype correlation; biomarkers; omics datasets; QoL instruments; any approved or trial therapy; NCIT intervention CURIEs (not looked up).

### Key references
- AlAbdi L, Desbois M, et al. **Loss-of-function variants in MYCBP2 cause neurobehavioural phenotypes and corpus callosum defects.** *Brain* 2023;146(4):1373–1387. PMID **36200388**; DOI 10.1093/brain/awac364. https://academic.oup.com/brain/article/146/4/1373/6749032 (full text not directly retrievable this session).
- Maleva Kostovska I, Noveski P, Sukarova-Angelovska E, Plaseska-Karanfilska D. **First Report of a Familial MYCBP2 Pathogenic Variant.** *Balkan J Med Genet* 2025;28(1):20250007. PMID **41200582**; PMCID PMC12588063; DOI 10.2478/bjmg-2025-0007. https://pmc.ncbi.nlm.nih.gov/articles/PMC12588063/
- Pham A, Harmon J, Thibodaux LK, Flashman LA, Curtin M. **First report of an inherited MYCBP2 neurodevelopmental disorder: review of proband and parent presentation.** *Neurogenetics* 2026;27(1):8. PMID **41543631**; PMCID PMC12811285; DOI 10.1007/s10048-025-00854-3. https://pmc.ncbi.nlm.nih.gov/articles/PMC12811285/
- MONDO ontology record for `MONDO:1060117` (EBI OLS4). https://www.ebi.ac.uk/ols4/
- Supporting (search-surfaced, not fully retrieved): medRxiv 2024 preprint on a de novo MYCBP2 variant and highly superior autobiographical memory, DOI 10.1101/2024.12.18.24319147; SFARI Gene MYCBP2 entry.

**Sources (URLs used):**
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12588063/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12811285/
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_1060117
- https://academic.oup.com/brain/article/146/4/1373/6749032
- https://www.medrxiv.org/content/10.1101/2024.12.18.24319147v1.full
- https://gene.sfari.org/database/human-gene/MYCBP2
- https://www.ebi.ac.uk/ols4/api/search (HPO/UBERON/GO/CL/NCBITaxon/HGNC term lookups)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 8 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1101/2024.12.18.24319147` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36200388` *(abstract only)*: "a neurodevelopmental disorder caused by a mutation in the MYCBP2 gene, with variable corpus callosum defects … and neurobehavioural deficits (developmental delay, intellectual disability, epilepsy, autistic features)"
  - closest text in source: "Here, we describe a cohort of eight patients with a neurodevelopmental disorder characterized by a range of deficits including corpus callosum abnormalities, developmental delay, intellectual disability, epilepsy and autistic features"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 22 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 0 |

30 of 31 terms resolved to a current term; the rest could not be looked up either way.