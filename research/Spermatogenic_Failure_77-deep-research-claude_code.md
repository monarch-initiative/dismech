---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T03:59:14.674948'
end_time: '2026-12-23T04:02:49.160999'
duration_seconds: 214.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spermatogenic Failure 77
  mondo_id: MONDO:0031083
  category: Mendelian
  causal_genes: FKBP6
  omim_id: OMIM:620103
  synonyms: SPGF77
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
  web_search_requests: 8
  num_turns: 14
  total_cost_usd: 0.7766166100000002
  session_id: 0c343980-fcb8-4df7-81b2-46dd425fed1f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 59
  retrieval_calls: 57
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC1288354
  relevance_assessed: 10
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 23
  labels_variant: 4
  not_configured: 4
  not_configured_terms:
  - OMIM:620103
  - OMIM:604839
  - DOID:0070576
  - MGI:2137612
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spermatogenic Failure 77
- **MONDO ID:** MONDO:0031083 (if available)
- **Causal gene(s):** FKBP6
- **OMIM:** OMIM:620103
- **Synonyms:** SPGF77
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spermatogenic Failure 77** covering all of the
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

Status: I've collected the main human FKBP6 study and the mouse piRNA study. Next I'm checking identifiers, the mouse knockout paper and newer cohort data before I write the report.

# Spermatogenic Failure 77 (SPGF77; MONDO:0031083; OMIM:620103): research report for a disease knowledge base entry

**How I read the request:** I researched the disease defined by MONDO:0031083 and OMIM:620103. Its causal gene is **FKBP6** (HGNC:3722), and the disease is autosomal recessive.

**Limits on the evidence:** This report rests on web searches, plus one fetch of the main paper's full text (PMC9606565) and a set of ontology lookups. The fetched page was read only in part, so some per-patient details came from a summary. Those are marked "(summary-derived)" and should be checked against the paper. NCBI E-utilities could not be called directly in this session. Where I could not confirm a PMID myself, I say so.

---

## 1. Disease information

- **Overview:** SPGF77 is a male infertility disorder caused by biallelic loss-of-function variants in **FKBP6**. MedGen describes it as "characterized by male infertility due to extreme oligozoospermia or azoospermia," with "arrest at the round spermatid stage" in testicular tissue. It adds that most sperm have amorphous, enlarged and/or fragmented heads, and some have several flagella ([MedGen C5774245 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5774245/index.html)).
- **Identifiers:**
  - MONDO:0031083 (spermatogenic failure 77), confirmed via OLS4.
  - Parent concept: MONDO:0005372 (male infertility).
  - OMIM:620103 for the disease; OMIM:604839 for the gene.
  - DOID:0070576 ([MGI disease page](https://www.informatics.jax.org/disease/OMIM:620103)).
  - UMLS C5774245.
  - No disease-specific Orphanet, ICD-10/11 or MeSH code was found. The broad codes N46 (male infertility) and ICD-11 GB04 would apply, but I did not verify them in this session.
- **Synonyms:** SPGF77; spermatogenic failure-77.
- **Source of the data:** All of it comes from published case series of individual patients, built up into disease-level resources (OMIM, MedGen, DO). There is no data from health records or registries.

## 2. Etiology

- **Cause:** Homozygous or compound heterozygous loss-of-function variants in FKBP6 (DO definition, via MGI). The key primary paper is Wyrwoll et al. 2022, *Am J Hum Genet* 109(10):1850–1866, **PMID:36150389**, DOI 10.1016/j.ajhg.2022.09.002 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/36150389/), [PMC9606565](https://pmc.ncbi.nlm.nih.gov/articles/PMC9606565)). Its abstract begins: "We initially identified a homozygous frameshift variant in *FKBP6* in a man with extreme oligozoospermia."
- **Genetic risk factors:**
  - Biallelic variants are the only established risk factor.
  - The recurrent allele c.508_529dup is found in Western Europeans. A Dutch control cohort had "a total of 18 heterozygous carriers" among about 11,600 parents (PMID:36150389).
  - Heterozygous loss does not seem to impair fertility. FKBP6 lies in the Williams–Beuren syndrome deletion region and is deleted in "40/40 WS individuals" (Meng et al. 1998, **PMID:9782077**). A father–son case of Williams–Beuren syndrome suggested that haploinsufficiency "does not appear to preclude male fertility" ([PMC1288354](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288354)).
- **Environmental risk factors, protective factors, gene–environment interactions:** None reported. Nothing is listed in CTD, GWAS or the literature for this disease.

## 3. Phenotypes

All phenotypes appear only in males, are present at the start of reproductive life (they are found at infertility work-up, ages 26–43 in the cohort), and do not change over time.

| Phenotype | HPO | Frequency (n = 6, PMID:36150389) | Notes |
|---|---|---|---|
| Male infertility | HP:0003251 (Male infertility) | 6/6 | Main effect on quality of life is involuntary childlessness and its psychological burden. No QoL instrument has been studied for SPGF77. |
| Severe (extreme) oligozoospermia, defined as <100,000 sperm/mL | HP:0034818 (Severe oligozoospermia) | 5/6 | |
| Azoospermia | HP:0000027 (Azoospermia) | 1/6 | Patient M1813 |
| Non-obstructive azoospermia / spermatogenic failure | HP:0011961 (Non-obstructive azoospermia) | Inferred | Based on histology |
| Arrest at the round-spermatid stage | HP:0031038 (Spermatogenesis maturation arrest) | 4/4 biopsied, plus round spermatids on fine-needle aspiration (FNA) in a fifth | Round spermatids were the most advanced cells in about 30–62% of tubules (summary-derived) |
| Abnormal sperm head morphology (amorphous, enlarged, fragmented) | HP:0012865 (Abnormal sperm head morphology); HP:0012864 (Abnormal sperm morphology), which has teratozoospermia as a synonym | Most men with ejaculated sperm | |
| Multiflagellated sperm | HP:0034309 (Multiflagellar spermatozoa) | At least 3 men (summary-derived) | |

**Endocrine findings:** Hormone levels were mostly normal or mildly raised. FSH ranged from 1.8 to 12.4 U/L, LH from 2.2 to 4.5 U/L, and testosterone from 13.4 to 20.2 nmol/L. Testicular volumes were normal to reduced, from 6 to 39 mL (summary-derived table).

**Not reported:** No features outside the reproductive tract have been described. No phenotype was seen in women: a sister of M2546 with the same compound heterozygous genotype has at least two children (summary-derived).

## 4. Genetic and molecular information

**Gene:** FKBP6 (HGNC:3722), at 7q11.23. UniProt O75344, NCBI Gene 8468, gene OMIM 604839 ([HGNC REST](https://rest.genenames.org/fetch/symbol/FKBP6); [NCBI Gene](https://https.ncbi.nlm.nih.gov/gene/8468)). The protein is an FK506-binding-protein family member whose prolyl isomerase domain is inactive. It also has a TPR domain that binds HSP90.

**Reported variants** (transcript NM_003602.4, PMID:36150389; table is summary-derived):

| Variant | Type | gnomAD MAF | ACMG (from the paper) | Patients |
|---|---|---|---|---|
| c.508_529dup p.(Phe177CysfsTer20) | Frameshift | ~1.5–1.9×10⁻⁴ | Pathogenic | RU02135 and M2548 (homozygous); M2546 (compound heterozygous) |
| c.589-2A>G | Canonical splice site | 4×10⁻⁶ | Pathogenic | M1400 (homozygous, Syria) |
| c.610C>T p.(Arg204Ter) | Nonsense | 1.78×10⁻⁵ | Likely pathogenic | M1813 (homozygous, Brazil) |
| c.832C>T p.(Arg278Ter) | Nonsense | 4×10⁻⁶ | Likely pathogenic | M2546, with c.508_529dup (Kyrgyzstan) |
| c.469-2A>T | Splice site; causes exon skipping in vitro and affects the TPR domain | Absent | Likely pathogenic | Imp001 (homozygous) |

- **ClinVar submissions:** SCV002507290–SCV002507295 (summary-derived).
- **Variant origin:** All germline.
- **Mechanism:** Loss of function. FKBP6 protein was absent on immunostaining of the tested testes, and transcripts were reduced.
- **Gene–disease validity:** The authors rate the link as "strong" under ClinGen criteria (PMID:36150389).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. The Williams–Beuren 7q11.23 deletion removes one copy of FKBP6 but does not cause SPGF77.

## 5. Environmental information

No environmental, lifestyle or infectious factors are known. The disease is purely genetic (not applicable).

## 6. Mechanism and pathophysiology

**Causal chain:**
1. Biallelic truncating or splice variants in FKBP6 **lead to** loss of FKBP6 protein in germ cells. This is shown by absent immunostaining and reduced transcripts in patient testes (PMID:36150389).
2. Loss of FKBP6, an HSP90 co-chaperone, **results in** defective HSP90-assisted loading of piRNAs onto PIWI proteins. This step is shown in mice and insect cells (Xiol et al. 2012, *Mol Cell*, **PMID:22902560**, [pubmed.gov](https://www.pubmed.gov/22902560/)) and inferred in humans. The HSP90 link is supported by the Drosophila orthologue *shutdown* and by work on HSP90α in mice ([PMC4231750](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4231750/)), which found that "the Fkbp6 mutation reduced piRNAs of 28–32 nucleotides."
3. This **leads to** a marked drop in testicular piRNAs. Small-RNA sequencing showed significant loss of 28–32-nt piRNAs in 3 of 4 patients, with p ≈ 0.03–0.05 (PMID:36150389; per-patient values summary-derived).
4. The mechanism then branches:
   - **4a. Mouse:** The piRNA defect **results in** LINE-1 de-repression and reduced DNA methylation, through "deficient nuclear accumulation of Miwi2" (PMID:22902560). Separately, loss of Fkbp6 **causes** "abnormal pairing and misalignments between homologous chromosomes, nonhomologous partner switches, and autosynapsis of X chromosome cores," followed by spermatocyte death (Crackower et al. 2003, *Science* 300:1291–1295, [PMC2882960](https://pmc.ncbi.nlm.nih.gov/articles/PMC2882960); PMID 12764197 is cited by secondary sources but I could not confirm it directly).
   - **4b. Human:** LINE-1 is **not** de-repressed: "we did not detect an increase in LINE-1 expression in men with pathogenic *FKBP6* variants" (PMID:36150389). Asynapsis was not seen, but apoptotic meiotic cells were increased (summary-derived).
5. In humans, germ cells **therefore** fail after meiosis. Development stops at the round-spermatid stage, before elongation. How piRNA loss causes this arrest is not established; it is inferred to involve pachytene piRNA-dependent regulation of post-meiotic mRNAs.
6. **Clinical result:** Few or no sperm reach the ejaculate, and those that do are malformed (abnormal heads, several flagella). This produces azoospermia or extreme oligozoospermia and infertility.

**Ontology terms:**
- GO: GO:0034587 (piRNA processing), GO:0051879 (Hsp90 protein binding), GO:0141196 (transposable element silencing by piRNA-mediated DNA methylation; mouse), GO:0007129 (homologous chromosome pairing at meiosis; mouse), GO:0000795 (synaptonemal complex; mouse localization), GO:0007140 (male meiotic nuclear division), GO:0007286 (spermatid development), GO:0007283 (spermatogenesis).
- Nuage maps to GO:0043186 (P granule), but only as a narrow synonym.
- CL: CL:0000017 (spermatocyte), CL:4030036 (early spermatid; "round spermatid" is a synonym), CL:0000019 (sperm), CL:0000015 (male germ cell).

**Areas with no data:** There are no metabolic, immune or omics findings beyond the small-RNA sequencing, and no single-cell studies.

## 7. Anatomical structures affected

- **Organ and tissue:** UBERON:0000473 (testis), specifically UBERON:0001343 (seminiferous tubule of testis). The defect shows up in UBERON:0001968 (semen). Only the reproductive system is involved, and both testes are affected.
- **Cells:** Germ cells from spermatocytes through round spermatids. FKBP6 is absent from spermatogonia. CL:0000216 (Sertoli cell) shows only background staining (summary-derived).
- **Subcellular:** Cytoplasmic piRNA machinery (nuage; GO:0043186 P granule, narrow synonym). In mice, FKBP6 is also found on meiotic chromosome cores (GO:0000795 synaptonemal complex).

## 8. Temporal development

The defect is congenital, since it is a developmental failure of spermatogenesis. It becomes apparent in adulthood when a couple seeks infertility evaluation (ages 26–43 in the cohort). The condition is stable and lifelong. There is no staging system and no spontaneous remission.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive.
- **Penetrance:** Appears complete in males (6/6). The condition is sex-limited: an adult woman with the same genotype was fertile.
- **Other inheritance features:** No anticipation and no mosaicism reported. Consanguinity was not reported for any patient.
- **Frequency:**
  - 6 cases are reported.
  - 5 came from screening 2,699 men with spermatogenic failure (MERGE n = 1,671, GEMINI n = 1,011, Imperial n = 17), about 0.2% of men with severe spermatogenic failure (PMID:36150389).
  - Population prevalence is unknown.
- **Founder effects:** c.508_529dup is recurrent in Northern and Western Europeans (Dutch, German, and a Kyrgyz compound heterozygote). Other patients came from Syria and Brazil.
- **Related genes:** Biallelic variants in other piRNA-pathway genes explained infertility in 39 men across 14 genes (Stallmeyer et al. 2024, *Nat Commun*, [DOAJ](https://doaj.org/article/f298226160c54693a03e5498d577cfea); PMID not retrieved).

## 10. Diagnostics

- **Semen analysis:** Shows azoospermia or cryptozoospermia/extreme oligozoospermia (HP:0030974 Cryptozoospermia would fit low-count cases), with teratozoospermia and multiflagellated sperm.
- **Hormones and imaging:** FSH, LH and testosterone are usually normal or near-normal. Scrotal ultrasound for testicular volume.
- **Histology:** Testicular biopsy shows round-spermatid arrest. FKBP6 immunohistochemistry is absent, which can serve as a research biomarker.
- **Genetic testing:**
  - Exome sequencing (NCIT:C101295 Whole Exome Sequencing) or an infertility gene panel that includes FKBP6, after karyotype and AZF Y-microdeletion testing have excluded common causes.
  - Panels should be able to detect the 22-bp duplication.
  - FKBP6 has a "strong" ClinGen-level gene–disease association that the authors say is "directly applicable for clinical diagnostics."
- **Differential diagnosis:** Other genetic causes of spermatid arrest or meiotic arrest, including other piRNA-pathway genes (PIWIL1, TDRD1, MAEL, DDX4, GTSF1, among others), Klinefelter syndrome and AZFc deletions.
- **Screening:** No population screening. Cascade testing of brothers is possible.

## 11. Outcome and prognosis

The condition does not affect survival or overall health. The main outcome is male infertility. Sperm retrieval has been poor: TESE or FNA failed in all 5 men in whom it was attempted, with no viable sperm usable for assisted reproduction (summary-derived). The authors suggest the diagnosis helps predict the chance of successful surgical sperm retrieval (PMID:36150389). No ICSI pregnancies have been reported.

## 12. Treatment

- **Disease-modifying therapy:** None. There are no drugs, pharmacogenomic considerations, gene or cell therapies, or clinical trials specific to SPGF77 (none found).
- **Options in practice:**
  - Testicular sperm extraction followed by NCIT:C185482 (Intracytoplasmic Sperm Injection). This has not succeeded so far, and the available evidence argues against invasive retrieval. No NCIT term was found for TESE.
  - Donor sperm or adoption.
  - NCIT:C15240 (Genetic Counseling).

## 13. Prevention

There is no primary prevention. Genetic counseling covers the 25% recurrence risk for siblings of carrier parents, testing of brothers, and the observation that female homozygotes appear fertile. Carrier testing or preimplantation genetic testing could be considered in families with a known variant. There are no environmental measures and no prophylaxis.

## 14. Other species and natural disease

- **Rat (NCBITaxon:10116, *Rattus norvegicus*):** The spontaneous aspermic *as/as* rat carries an exon-8 deletion in Fkbp6 (Crackower 2003, [PMC2882960](https://pmc.ncbi.nlm.nih.gov/articles/PMC2882960)). *as/as* rats show similar pairing abnormalities, and sex-chromosome inactivation still occurs normally (J Reprod Dev 54(3), [PMID:18408354](https://www.pubmed.gov/18408354/); [J-STAGE](https://www.jstage.jst.go.jp/article/jrd/54/3/54_19158/_article/-char/en)).
- **Fly (NCBITaxon:7227, *Drosophila melanogaster*):** The orthologue *shutdown* is an HSP90 co-chaperone in piRNA biogenesis, which shows the mechanism is conserved.
- **Other animals:** No OMIA entry or natural disease in companion or farm animals was found. Not zoonotic.

## 15. Model organisms

- **Mouse (NCBITaxon:10090, *Mus musculus*):** Fkbp6 MGI:2137612. The *Fkbp6⁻/⁻* knockout produces "aspermic males and the absence of normal pachytene spermatocytes," while "fertility and meiosis are normal in Fkbp6 mutant females" (Crackower 2003). Xiol et al. 2012 (PMID:22902560) found LINE-1 de-repression and loss of DNA methylation, together with a 28–32-nt piRNA loss.
- **How well the mouse matches the human disease:**
  - The mouse correctly shows male-only infertility and piRNA loss.
  - It differs from humans in the stage of arrest (meiotic, pachytene, in mouse versus round spermatid in human) and in LINE-1 de-repression, which is absent in humans.
  - MGI lists no formal model for DOID:0070576 ([MGI](https://www.informatics.jax.org/disease/OMIM:620103)).
- **Rat:** The *as/as* rat is a natural null model.
- **Cell lines:** A commercial human FKBP6-knockout cell line exists ([Horizon](https://www.horizondiscovery.com/human-fkbp6-knockout-cell-line-hzghc8468)), but it is not a germline model.

---

**Main gaps:** SPGF77 has no Orphanet or ICD-specific codes and no prevalence, QoL or treatment-outcome studies. All human data come from a single 6-patient series (PMID:36150389).

**Sources:**
- [Wyrwoll et al. 2022, PubMed 36150389](https://pubmed.ncbi.nlm.nih.gov/36150389/)
- [Wyrwoll et al. 2022, PMC9606565](https://pmc.ncbi.nlm.nih.gov/articles/PMC9606565)
- [Xiol et al. 2012, PMID 22902560](https://www.pubmed.gov/22902560/)
- [Crackower et al. 2003, PMC2882960](https://pmc.ncbi.nlm.nih.gov/articles/PMC2882960)
- [as/as rat, PMID 18408354](https://www.pubmed.gov/18408354/)
- [HSP90α and Fkbp6 piRNAs, PMC4231750](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4231750/)
- [Meng et al. 1998, PMID 9782077](https://pubmed.ncbi.nlm.nih.gov/9782077/)
- [Williams–Beuren father–son case, PMC1288354](https://pmc.ncbi.nlm.nih.gov/articles/PMC1288354)
- [Stallmeyer et al. 2024, Nat Commun (DOAJ)](https://doaj.org/article/f298226160c54693a03e5498d577cfea)
- [MedGen C5774245 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5774245/index.html)
- [MGI OMIM:620103](https://www.informatics.jax.org/disease/OMIM:620103)
- [NCBI Gene 8468](https://https.ncbi.nlm.nih.gov/gene/8468)
- [GeneCards FKBP6](https://www.genecards.org/card/FKBP6)
- [Wikipedia FKBP6](https://en.wikipedia.org/wiki/FKBP6)
- [HGNC REST: FKBP6](https://rest.genenames.org/fetch/symbol/FKBP6)
- [Horizon FKBP6-knockout cell line](https://www.horizondiscovery.com/human-fkbp6-knockout-cell-line-hzghc8468)
- [J-STAGE as/as rat article](https://www.jstage.jst.go.jp/article/jrd/54/3/54_19158/_article/-char/en)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 10 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC1288354` *(abstract only)*: "does not appear to preclude male fertility"
  - Text part not found as substring: 'does not appear to preclude male fertility' (note: only abstract available for PMID:10631136, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 27 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 4 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0141196` (1 mention) - the report calls it "transposable element silencing by piRNA-mediated DNA methylation; mouse"; GO calls it **transposable element silencing by piRNA-mediated DNA methylation**
- `GO:0007129` (1 mention) - the report calls it "homologous chromosome pairing at meiosis; mouse"; GO calls it **homologous chromosome pairing at meiosis**
- `GO:0000795` (2 mentions) - the report calls it "synaptonemal complex; mouse localization"; GO calls it **synaptonemal complex**
- `CL:4030036` (1 mention) - the report calls it "early spermatid; "round spermatid" is a synonym"; CL calls it **early spermatid**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620103` (8 mentions)
- `OMIM:604839` (1 mention)
- `DOID:0070576` (2 mentions)
- `MGI:2137612` (1 mention)

34 of 39 terms resolved to a current term; the rest could not be looked up either way.