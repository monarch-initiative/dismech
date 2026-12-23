---
provider: claude_code
cached: false
start_time: '2026-12-23T19:49:11.499183'
end_time: '2026-12-23T19:58:09.813967'
duration_seconds: 538.31
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Genetic LCAT Deficiency
  mondo_id: MONDO:0018999
  category: Mendelian
  causal_genes: LCAT
  omim_id: not recorded
  synonyms: lecithin-cholesterol acyltransferase deficiency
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
  web_search_requests: 8
  num_turns: 37
  total_cost_usd: 2.081070505
  session_id: b087d8e9-0b14-42d5-9422-027036672e6b
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 193
  retrieval_calls: 187
  assistant_text_blocks: 3
citation_count: 24
reference_validation:
  total_references: 65
  verified: 64
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.015
  quotes_checked: 14
  quotes_valid: 14
  relevance_assessed: 64
  on_topic: 46
  unresolved_references:
  - PMID:10073988
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 83
  verified: 76
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 70
  labels_matching: 70
  not_configured: 6
  not_configured_terms:
  - ORPHA:650
  - ORPHA:79292
  - GARD:0016539
  - OMIM:245900
  - MGI:96755
  - RGD:2993
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Genetic LCAT Deficiency
- **MONDO ID:** MONDO:0018999 (if available)
- **Causal gene(s):** LCAT
- **OMIM:** not recorded
- **Synonyms:** lecithin-cholesterol acyltransferase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Genetic LCAT Deficiency** covering all of the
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

PubMed access isn't permitted here, so I'll read the papers through the page-reading tool and web search.

One gap remains worth closing: how the red cells are affected, plus the glomerular lipid paper.

# Genetic LCAT Deficiency: Disease Characteristics Report

**Scope.** This report covers MONDO:0018999 (LCAT deficiency), caused by biallelic loss-of-function variants in **LCAT**, HGNC:6522 (LCAT). MONDO:0018999 is the parent term. It has two clinical forms, and I report them separately where the data allow:
- **Familial LCAT deficiency (FLD, complete):** MONDO:0009515 (Norum disease), OMIM 245900.
- **Fish-eye disease (FED, partial):** MONDO:0007620 (fish eye disease), OMIM 136120.

Autoimmune (acquired) LCAT deficiency is covered only as a differential diagnosis.

**How the evidence was gathered**
- Most claims rest on PubMed abstracts.
- The main quantitative source, Vitali 2022, was read in full text (Results and Discussion). Mehta 2021 was read only in part.
- StatPearls, the Orphanet disease page, GeneReviews and several full texts could not be opened.
- Sections that rest on thin evidence say so.
- PMIDs resolve at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`.

**Key points**
- FLD causes corneal opacity, very low HDL-C, anemia and progressive kidney disease. FED causes corneal opacity and very low HDL-C, with no kidney disease in pooled cases (PMID 35065092).
- Kidney failure drives prognosis. Median age at end-stage renal disease (ESRD) was 39.5 years in pooled published cases (PMID 35065092). Median age at renal failure was 46 years in the Italian cohort (PMID 32998975).
- Lipoprotein X (LpX), an abnormal particle rich in free cholesterol and phospholipid, is the best-supported cause of the kidney injury (PMID 26919698).
- I found no approved disease-specific therapy. Recombinant enzyme, an HDL mimetic and engineered adipocytes have each been reported in a single FLD patient.

---

## 1. Disease Information

**Overview.** LCAT is the plasma enzyme that esterifies cholesterol on lipoproteins. In FLD, esterification is lost on both HDL and apoB-containing lipoproteins. In FED, it is lost only on HDL (Kuroda 2021, PMID 33867422). Both forms cause marked HDL-C reduction and corneal opacity. FLD adds anemia, proteinuria and progressive renal failure (PMID 33867422).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0018999 (LCAT deficiency); subtypes MONDO:0009515 (Norum disease) and MONDO:0007620 (fish eye disease) | [OLS](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0018999) |
| Orphanet | ORPHA:650 (parent); ORPHA:79292 (fish-eye disease) | [OLS](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0018999), [HPO](https://ontology.jax.org/api/network/annotation/ORPHA:79292) |
| OMIM | 245900 (FLD); 136120 (FED); gene 606967 | PMID 33867422; [HGNC](https://rest.genenames.org/fetch/symbol/LCAT) |
| MeSH | D007863 | [NLM](https://id.nlm.nih.gov/mesh/D007863) |
| ICD-10 | E78.6 (from an Orphanet-derived mirror, seen only as a search excerpt) | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6021) |
| Other | GARD:0016539; UMLS C5779633; SNOMED CT 49227001 | [OLS](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0018999) |
| ICD-11 | Not retrieved | – |

**Synonyms**
- FLD: Norum disease, complete LCAT deficiency, lecithin:cholesterol acyltransferase deficiency ([MedlinePlus](https://medlineplus.gov/genetics/condition/complete-lcat-deficiency), updated Aug 2013).
- FED: partial LCAT deficiency, alpha-LCAT deficiency, dyslipoproteinemic corneal dystrophy ([MedlinePlus](https://medlineplus.gov/genetics/condition/fish-eye-disease), updated Aug 2013).

**Source type.** The evidence is aggregated from published cases rather than health records. Vitali 2022 notes its studies were "mainly case reports, family studies, or small population studies, published over 53 years" (PMID 35065092).

---

## 2. Etiology

**Cause.** The cause is genetic: germline biallelic variants in LCAT, with autosomal recessive inheritance (MedlinePlus, above). The gene lies at 16q22.1 ([HGNC](https://rest.genenames.org/fetch/symbol/LCAT)).

**Genetic risk factors**
- Two loss-of-function alleles cause disease. Residual activity largely separates FLD from FED (Section 4).
- Heterozygotes show an intermediate lipid phenotype, described as "a semidominant trait in respect to the major lipoprotein classes" (PMID 35065092).
- No validated modifier gene was found. In one patient, co-inherited α⁰-thalassemia explained an unusually severe microcytic anemia (Zhu 2026, PMID 42080096).

**Environmental risk factors.** None is known to cause the disease. Factors linked to worse kidney outcome are metabolic: total, unesterified and non-HDL cholesterol (PMID 35065092).

**Protective factors**
- Partial residual activity appears protective. The authors infer that "restoring LCAT activity to subnormal levels may be sufficient to prevent renal disease progression" (PMID 35065092).
- No protective allele or environmental exposure was found.

**Gene–environment interaction**
- No formal human studies were found.
- In a mouse model, a specialized (PRCL) diet raised the urine albumin/creatinine ratio 30-fold compared with chow (Vaisman 2019, PMID 30563940).
- LCAT-knockout hamsters developed severe steatohepatitis only on a high-fat, high-cholesterol diet (Zhang 2025, PMID 41195480).
- Whether diet has a similar effect in patients is an inference.

---

## 3. Phenotypes

### Frequencies in pooled published cases
Source: Vitali 2022 (PMID 35065092), covering 146 FLD and 53 FED patients.

| Phenotype | HPO term | FLD | FED | Median age at diagnosis, FLD / FED (years) |
|---|---|---|---|---|
| Corneal opacity | HP:0007957 (Corneal opacity) | 146/146 (100%) | 53/53 (100%) | 29.5 / 33.0 |
| Anemia | HP:0001895 (Normochromic anemia); HP:0001878 (Hemolytic anemia) | 109/119 (91.6%) | 8/33 (24.2%) | 33.0 / 44.5 |
| Proteinuria | HP:0000093 (Proteinuria) | 119/136 (87.5%) | 0/49 | 30.5 / – |
| Hematuria | HP:0000790 (Hematuria) | 44/46 (95.7%) | 0/2 | – |
| CKD stage III–V | HP:0000083 (Renal insufficiency); HP:0012213 (Decreased glomerular filtration rate) | 55/103 (53.4%) | 0/16 | 38.0 / – |
| ESRD | HP:0003774 (Stage 5 chronic kidney disease) | 34 patients | not reported | 39.5 / – |
| Clinically significant atherosclerotic disease | HP:0002621 (Atherosclerosis) | 7/68 (10.3%) | 12/45 (26.7%) | – |

These figures probably overstate frequency, because severe cases are more likely to be published. Hematuria was recorded in few patients.

### Laboratory phenotypes
- **HP:0003233 (Decreased circulating HDL-C concentration):** most patients have HDL-C below 10 mg/dL (PMID 35065092).
- **HP:0025433 (Decreased lecithin cholesterol acyl transferase level):** annotated for FLD ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:245900)).
- **HP:0031799 (Decreased circulating apolipoprotein A-I concentration) and HP:0002155 (Hypertriglyceridemia):** annotated "very frequent" for ORPHA:650 ([HPO](https://ontology.jax.org/api/network/annotation/ORPHA:650)).
- **HP:0034280 (Target cells):** reported in patients with complete deficiency ([StatPearls](https://www.statpearls.com/point-of-care/148895), search excerpt only).
- **HP:0020181 (Decreased circulating haptoglobin concentration):** proteomics found lower haptoglobin in homozygotes, specifically the beta subunit (Simonelli 2019, PMID 30529744).

### Less common features
- **Annotated "occasional" for FED:** HP:0001744 (Splenomegaly), HP:0002240 (Hepatomegaly), HP:0002716 (Lymphadenopathy), HP:0001681 (Angina pectoris) and HP:0000505 (Visual impairment) ([HPO](https://ontology.jax.org/api/network/annotation/ORPHA:79292)).
- **In FLD:** MedlinePlus also reports enlarged liver, spleen and lymph nodes in some patients. A Croatian index case had hepatosplenomegaly (Fistrek Prlic 2022, PMID 36644204).
- **HP:0000100 (Nephrotic syndrome) and HP:0000822 (Hypertension):** the same case had 12 g/24 h proteinuria and blood pressure above 200/100 mmHg (PMID 36644204).

### Course by phenotype
- **Cornea:** opacity "is often first noted during childhood or adolescence" (PMID 35065092). It is progressive. In one patient followed for 30 years it advanced steadily and did not track lipid, blood or kidney markers (Alfaro 2024, PMID 38910105).
- **Kidney:** disease typically begins in adolescence or early adulthood (MedlinePlus) and progresses at a variable rate.
- **Anemia:** usually chronic. Anemia markers may be early predictors of kidney decline, based on one patient (PMID 38910105).

### Quality of life
No EQ-5D or SF-36 data were found. In a small Japanese case-control study (4 patients, 4 controls), best-corrected visual acuity was similar. Light scatter was higher (P=0.007) and contrast sensitivity was lower (P=0.017) (Ono 2025, PMID 41542003). Standard acuity testing may therefore understate visual disability.

---

## 4. Genetic and Molecular Information

**Gene and protein.** LCAT is HGNC:6522 (LCAT), NCBI Gene 3931, UniProt P04180, MANE transcript NM_000229.2 ([HGNC](https://rest.genenames.org/fetch/symbol/LCAT)). It is secreted into plasma and expressed mainly in liver, brain and testes ([UniProt](https://rest.uniprot.org/uniprotkb/P04180.txt)).

**Structure**
- The enzyme has an α/β-hydrolase core, solved at 2.65 Å (Piper 2015, PMID 26195816).
- A mobile lid blocks the active site and is thought to retract on activation by apoA-I (Manthei 2017, PMID 29030428).

**Variant spectrum**
- 89 different variants were counted across FLD and FED patients (PMID 35065092).
- An earlier review counted 88 mutations worldwide, 13 of them from Japan (Hirashio 2014, PMID 24174160).

Kuivenhoven 1997 (PMID 9162740) proposed four functional classes:

| Class | Effect | Phenotype |
|---|---|---|
| 1 | Null; complete or near-complete loss | FLD |
| 2 | Missense causing FLD | FLD |
| 3 | Partial impairment | FED |
| 4 | Partial impairment with altered lipoprotein substrate specificity | FED |

**Functional consequence.** The mechanism is loss of function. FLD-associated variants abolished plasma activity in 80.4% of cases, compared with 14.3% for FED-associated variants (PMID 35065092). No somatic or gain-of-function mechanism was found.

**Selected variants**

| Variant (NM_000229.2 unless noted) | Type | Classification and context | Source |
|---|---|---|---|
| c.803G>A (p.Arg268His) | Missense | ClinVar Pathogenic; gnomAD 0.00003; Brazilian founder candidate | [ClinVar VCV002736369](https://www.ncbi.nlm.nih.gov/clinvar/variation/2736369/); PMID 35242572 |
| c.511C>T (p.Arg171Trp) | Missense | ClinVar Pathogenic | [VCV003581207](https://www.ncbi.nlm.nih.gov/clinvar/variation/3581207/) |
| c.496G>A (p.Ala166Thr) | Missense | Pathogenic/Likely pathogenic; Croatian family | [VCV003581208](https://www.ncbi.nlm.nih.gov/clinvar/variation/3581208/); PMID 36644204 |
| c.491G>A (p.Arg164His) | Missense | Pathogenic/Likely pathogenic; gnomAD 0.00001 | [VCV001458807](https://www.ncbi.nlm.nih.gov/clinvar/variation/1458807/) |
| c.837_838del (p.Arg280fs) | Frameshift | Pathogenic/Likely pathogenic | [VCV001454135](https://www.ncbi.nlm.nih.gov/clinvar/variation/1454135/) |
| c.849G>A (p.Trp283Ter) | Nonsense | Pathogenic | [VCV002879462](https://www.ncbi.nlm.nih.gov/clinvar/variation/2879462/) |
| p.Thr147Ile | Missense | Typical FED variant, about 3% alpha-activity | PMID 39537502 |
| p.Asn154Asp (c.460A>G) | Missense | Novel; mild FED | PMID 39537502 |
| c.355G>C (p.Gly119Arg) | Missense | Homozygous FLD, Chinese patient | PMID 42080096 |
| c.757 p.(Gln253Argfs*11) | Frameshift | FLD mimicking Fabry disease | PMID 41720735 |

Except for p.Ala166Thr, the ClinVar rows were read through automated extraction of the records. Confirm them before curation.

**Numbering caution.** Older papers number the mature protein. For example, "Arg147→Trp" (Taramelli 1990, PMID 2370048) appears to be p.Arg171Trp in current nomenclature, an offset of 24 residues. This mapping is my inference.

**ClinVar totals.** There were 316 single-gene LCAT records. The pathogenic filter returned 47, of which 12 were multi-gene copy-number variants ([ClinVar query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=LCAT[gene]+AND+clinsig_pathogenic[prop]&retmode=json&retmax=60)).

**Chromosomal abnormalities.** No recurrent abnormality is established as a cause of this phenotype.

**Epigenetics.** No disease-specific data were found.

---

## 5. Environmental Information

- **Toxins, radiation, occupation:** no causal role was found.
- **Lifestyle:** diet and blood pressure are management targets, not causes. One patient stabilized briefly on a fat- and protein-restricted diet plus renin-angiotensin blockade, then declined (Yamazaki 2026, PMID 42159827).
- **Infectious agents:** not applicable to the genetic disease. Schistosomiasis with decompensated liver disease has been linked to secondary LCAT reduction (PMID 746348).

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain
1. **Biallelic LCAT variants** lead to absent, unstable or inactive enzyme. *Demonstrated* for tested variants (e.g., Klein 1993, PMID 8445342).
2. **Loss of LCAT activity** results in failure to esterify cholesterol on plasma lipoproteins. *Demonstrated:* median cholesteryl ester was 11% of total cholesterol in FLD against a reference of 60–80% (PMID 35065092).
3. **Failed esterification** leads to retained unesterified cholesterol and arrested HDL maturation. *Demonstrated:* Lcat-/- mice carry many discoidal HDL particles (Ng 1997, PMID 9188474).
4. The pathway then branches:
   - **4a. Kidney (FLD).** Loss of activity on apoB lipoproteins leads to accumulation of LpX and other abnormal particles.
     - LpX deposits in glomeruli and is taken up by glomerular cells (*demonstrated in mice*, PMID 26919698).
     - Uptake leads to oxidative stress, apoptosis and cytokine release (*demonstrated in vitro*, PMIDs 37627492, 26919698).
     - This results in proteinuria, glomerulosclerosis and ESRD. The full sequence is *inferred in humans* from biopsies, recurrence after transplant and animal models.
   - **4b. Red cells (mainly FLD).** Abnormal plasma lipids alter red-cell membrane lipid content. This leads to shortened red-cell survival and anemia. *Membrane change is demonstrated; the causal link to hemolysis is partly inferred.*
   - **4c. Cornea (both forms).** Impaired HDL-associated esterification leads to stromal lipid accumulation and opacity. *Deposits are demonstrated; the mechanism is inferred.*
   - **4d. Arteries (mainly FED).** Loss of HDL-restricted activity with preserved apoB esterification is associated with more atherosclerosis. *Association only.*

### Supporting detail

**Protein dysfunction.** Some variants can be rescued. Compound 2, an allosteric activator, restored activity for K218N, N228K and G230R, but had limited or no effect on M252K and F382V (Manthei 2024, PMID 39151949; in vitro).

**Biochemical distinction between forms** (median, PMID 35065092):

| Measure | FLD | FED | Reference |
|---|---|---|---|
| Activity on exogenous substrate (alpha) | 1.4% | 5.8% | 100% |
| Activity on endogenous lipoproteins (total) | 0.0% | 53.6% | 100% |
| Esterified cholesterol, % of total | 11% | 54% | 60–80% |
| Unesterified cholesterol | 118.5 mg/dL | 74 mg/dL | <60 mg/dL |

**LpX kidney injury**
- In Lcat-/- mice, "Plasma clearance of exogenous LpX was markedly delayed." LpX deposited in all glomerular compartments and caused proteinuria. Cells took it up by macropinocytosis and degraded it in lysosomes. It also induced podocyte IL-6 and renal Cxl10 (Ossoli 2016, PMID 26919698).
- In human samples, "Both LpX and HDL from LCAT-deficient carriers triggered oxidative stress in renal cells." Enrichment in unesterified cholesterol and ceramides partly explained this (Gomaraschi 2023, PMID 37627492).
- Oxidized phosphatidylcholine may contribute. Modified LDL was 1.30 versus 0.42 ng/5 µg LDL in controls (Jimi 1999, PMID 10073988; 4 patients).

**Red cells**
- One patient had a red-cell half-life of 15 days, with raised membrane free cholesterol and phosphatidylcholine (Murayama 1984, PMID 6695915).
- Reports on membrane fluidity conflict: near normal (PMID 6320877), decreased (PMID 1630033) or slightly increased (PMID 6267314).

**Immune involvement**
- The disease is not autoimmune, although inflammatory signals occur downstream.
- Kidney biopsies stained for C3 in 10/16 and IgM in 8/15 (PMID 35065092).

**Molecular profiling**
- *Proteomics:* homozygotes had lower apoA-I and apoA-II, and higher apoC-III, alpha-1-antitrypsin and RBP4 (PMID 30529744).
- *Transcriptomic, single-cell, spatial and CRISPR-screen data:* no patient datasets were found.

### Suggested ontology terms

**Molecular function and biological process**
- GO:0004607 (phosphatidylcholine-sterol O-acyltransferase activity)
- GO:0060228 (phosphatidylcholine-sterol O-acyltransferase activator activity)
- GO:0034375 (high-density lipoprotein particle remodeling)
- GO:0034376 (conversion of discoidal high-density lipoprotein particle to spherical high-density lipoprotein particle)
- GO:0043691 (reverse cholesterol transport)
- GO:0008203 (cholesterol metabolic process)
- GO:0044351 (macropinocytosis)
- GO:0006979 (response to oxidative stress)
- GO:0006915 (apoptotic process)

**Cell types**
- CL:0000653 (podocyte)
- CL:0000650 (mesangial cell)
- CL:0002188 (glomerular endothelial cell)
- CL:0002306 (epithelial cell of proximal tubule)
- CL:0000232 (erythrocyte)
- CL:0000182 (hepatocyte)
- CL:0002363 (keratocyte)
- CL:0000891 (foam cell)

**Chemicals**
- CHEBI:16113 (cholesterol)
- CHEBI:17002 (cholesteryl ester)
- CHEBI:64482 (phosphatidylcholine)
- CHEBI:60479 (lysophosphatidylcholine)
- CHEBI:17761 (ceramide)

---

## 7. Anatomical Structures Affected

- **Cornea (both forms):** UBERON:0000964 (cornea), specifically UBERON:0001777 (substantia propria of cornea).
  - Involvement is bilateral. LCAT deficiency is among the HDL-deficiency states causing "Diffuse bilateral opacification of the cornea with accentuation towards the limbus" (Crispin 1989, PMID 2695354).
  - Histology in one patient showed vacuoles in all stromal layers up to 2.5 µm, plus amyloid (Viestenz 2002, PMID 12410048).
- **Kidney (FLD):** UBERON:0002113 (kidney), UBERON:0000074 (renal glomerulus) and UBERON:0005777 (glomerular basement membrane).
  - In mice, LpX was found in "glomerular endothelial cells, podocytes, the glomerular basement membrane, and the mesangium" (PMID 30563940).
- **Blood:** UBERON:0000178 (blood), with red-cell and lipoprotein changes.
- **Secondary or occasional:** UBERON:0002106 (spleen), UBERON:0002107 (liver), lymph nodes and arteries.
- **Subcellular:** GO:0005576 (extracellular region), where LCAT acts. GO:0005764 (lysosome), where LpX is degraded.

---

## 8. Temporal Development

**Onset.** Onset is insidious. MedlinePlus places corneal clouding in early childhood for FLD and in adolescence or early adulthood for FED. Diagnosis is usually delayed: mean age was 41 ± 14.7 years for FLD and 55 ± 13.8 years for FED (Mehta 2021, PMID 34256778).

**Progression in FLD** (a practical sequence, not a validated staging system)
1. Low HDL-C and corneal opacity.
2. Proteinuria and hematuria, the first renal signs (PMID 35065092).
3. Falling eGFR, with a median change of −6.18 mL/min/1.73 m² per year among 46 patients (PMID 35065092).
4. ESRD.

**Pattern.** The disease is lifelong and progressive. Kidney decline can be rapid, and one Algerian patient presented with rapidly progressive glomerulonephritis (Khellaf 2023, PMID 36420900). FED is generally limited to the eye and lipids. No spontaneous remission of the genetic disease was found.

**Critical period.** The logical treatment window is before heavy proteinuria or eGFR loss. This is an inference, because no trial has tested timing.

---

## 9. Inheritance and Population

**Prevalence**
- It is unknown: "There is no reliable estimate of the prevalence of the disease" (PMID 34256778).
- Published case counts: 215 cases, comprising 154 FLD, 41 FED and 20 unclassified (PMID 34256778).
- MedlinePlus figures of about 70 FLD and 30 FED cases are older and too low.
- No incidence figure was found.

**Inheritance:** HP:0000007 (Autosomal recessive inheritance).

**Penetrance and expressivity**
- Corneal opacity was universal in reported patients.
- Kidney disease varies. Fifteen reported FLD patients had no renal symptoms at the time of report (PMID 35065092).
- Two affected brothers reached ESRD at different ages (Stoekenbroek 2013, PMID 23412821).

**Heterozygotes.** In 98 Dutch patients with HDL-C below the 5th percentile, 29% carried a heterozygous LCAT variant (Holleboom 2011, PMID 21901787). This was a selected group, not a population carrier frequency.

**Founder effect.** In Piauí, Brazil, all six index families shared c.803G>A (p.R268H). Screening found 7 more FLD cases and 52 heterozygotes. Consanguinity did not explain the cluster, "suggesting the occurrence of a possible founder effect" (de Serpa Brandão 2022, PMID 35242572).

**Geography.** Cases span 33 ethnic or racial groups. Brazil accounts for 38 of 48 published Latin American cases (PMID 34256778).

**Sex ratio.** Males were 63.0% of FLD and 47.2% of FED cases (PMID 35065092). For a recessive autosomal disease, the FLD excess may reflect ascertainment or severity.

**Anticipation and germline mosaicism.** No evidence was found.

---

## 10. Diagnostics

### Practical approach
No formal consensus criteria were found. The following sequence is my synthesis:
1. **Suspect** the disease with bilateral corneal opacity plus HDL-C below 10 mg/dL, or with unexplained proteinuria and very low HDL-C.
2. **Measure** free and total cholesterol and calculate percent esterified. Add apoB, blood count, haptoglobin, creatinine and urine protein.
3. **Assay LCAT activity** on both exogenous substrate (alpha) and endogenous lipoproteins (cholesterol esterification rate).
4. **Sequence LCAT.**
5. **Biopsy the kidney** if the cause of proteinuria remains unclear.

LCAT activity and percent esterified cholesterol were the best discriminators between FLD and FED (PMID 35065092). A normal esterified fraction does not exclude FED. One patient with about 20% alpha-activity had a normal ratio but still developed corneal opacity (Miyata 2025, PMID 39537502).

### Biomarkers
- **LpX:** its cholesterol can be misreported as LDL-C, mimicking homozygous familial hypercholesterolemia. Detection needs apoB, NMR, gel electrophoresis or free-cholesterol measurement (Kalra 2025, PMID 40555623). An NMR quantification method has been published (Garcia 2024, PMID 38338310).
- **Unesterified cholesterol:** a prognostic marker (Section 11).

### Kidney biopsy
- Segmental glomerular sclerosis and lipid deposits are typical. Sclerosis was present in 18/20 biopsies (PMID 35065092). Terms: HP:0000096 (Glomerular sclerosis), HP:0000097 (Focal segmental glomerulosclerosis), HP:0033493 (Mesangial matrix expansion).
- Electron microscopy may show lamellar "zebra bodies," suggesting Fabry disease. In one such case alpha-galactosidase A was normal and LCAT testing confirmed FLD (Rodriguez Mori 2026, PMID 41720735).
- With residual enzyme activity, biopsies "may not show significant vacuolization and may be misdiagnosed as membranous nephropathy" (Castro-Ferreira 2018, PMID 28983876).

### Eye imaging
Anterior-segment OCT showed diffuse hyperreflective opacities, mainly in the anterior stroma, in two FED patients (Ustaoglu 2019, PMID 30394912).

### Genetic testing
- NCIT:C15709 (Genetic Testing). Single-gene sequencing suits a classic presentation.
- Panels or exome sequencing suit unexplained low HDL-C, corneal opacity or proteinuria. This is my judgment, as no comparative yield study was found.
- Microarray, karyotype, FISH, mitochondrial and repeat-expansion testing have no established role.

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| Acquired autoimmune LCAT deficiency | Late onset with falling HDL-C, anti-LCAT antibodies, no LCAT variants (Sato 2026, PMID 42178263). May accompany membranous nephropathy (Bu 2025, PMID 40975265) |
| Tangier disease | Also causes low HDL-C and corneal opacity (Weiss 2011, PMID 21540632). Genetic testing separates them |
| Schnyder corneal dystrophy | Lipid corneal opacity; listed with LCAT deficiency in the differential (PMID 21540632) |
| Fabry disease | Zebra bodies; low alpha-galactosidase A or a GLA variant |
| Membranous nephropathy | One FLD patient failed steroids, cyclosporine and cyclophosphamide under this label (PMID 36644204) |
| Cholestasis | Also produces LpX (Fellin 2019, PMID 30503707); liver tests are abnormal |

### Screening
No newborn or population screening program was found. Family testing after a diagnosis is reasonable, and it identified additional affected people in Brazil (PMID 35242572).

---

## 11. Outcome and Prognosis

**Survival.** No life-expectancy or 5- and 10-year survival figures were found. Renal disease is the leading cause of morbidity and mortality in FLD (Pavanello 2020, PMID 32998975).

**Renal outcome**

| Source | Finding |
|---|---|
| Vitali 2022 (pooled cases) | 53.4% reached CKD III–V; 34 reached ESRD at a median of 39.5 years (IQR 33–48) |
| Pavanello 2020 (18 Italian patients, average follow-up 12 years) | "renal failure occurs at the median age of 46 years, with a median time to a second recurrence of 10 years" |

The gap may reflect selection of severe cases in the literature. That is my interpretation.

**Prognostic factors**
- Total, non-HDL and unesterified cholesterol were associated with severe CKD after adjustment for age and sex. LDL-C was associated with faster eGFR decline. Percent esterified cholesterol predicted neither (PMID 35065092).
- High unesterified cholesterol also predicted rapid decline in the Italian cohort (PMID 32998975).

**Cardiovascular risk is contested**
- *Higher risk:* 47 heterozygotes had greater carotid intima-media thickness than family controls (Hovingh 2005, PMID 16061733). MRI in 40 carriers showed 10% higher wall index (Duivenvoorden 2011, PMID 22133847).
- *No higher risk:* an Italian-led review found "the absence of enhanced preclinical atherosclerosis in carriers" (Calabresi 2012, PMID 22189200).
- *Likely reconciliation:* risk depends on variant type. In 74 heterozygotes, "FLD and FED mutations were shown to be associated with decreased and increased atherosclerosis, respectively" (Oldoni 2018, PMID 29748187). LDL-C was lower in FLD carriers.

**Other complications.** A 10-year case report described aortic stenosis, complete heart block, heart failure and cerebellar infarction (PMID 42159827). Whether LCAT deficiency caused these is unproven.

**Quality of life.** No standardized data were found.

---

## 12. Treatment

**Status.** "There is currently no therapy for FLD, but novel therapeutics are at different stages of development" (Vitali 2023, PMID 36473023). I found no later approval. The evidence below is mostly from single patients.

### Current management

| Treatment | NCIT term | Evidence |
|---|---|---|
| ACE inhibitor or ARB | NCIT:C247 (ACE Inhibitor); NCIT:C66930 (Angiotensin II Receptor Antagonist) | Case-level benefit. Edema improved with an ACE inhibitor plus diuretic (PMID 42080096) |
| Fat-restricted diet | none matched | Brief stabilization in one case (PMID 42159827) |
| Lipid-lowering drugs | NCIT:C1655 (HMG-CoA Reductase Inhibitor) | Usual agents do not effectively lower LpX (PMID 40555623). Controlling triglycerides and cholesterol may help, based on one case (PMID 38910105) |
| Corticosteroids | NCIT:C2322 (Corticosteroid) | Reported benefit with RAAS blockade in one family (Miarka 2011, PMID 21327698); no benefit in another case (PMID 36644204) |
| Hemodialysis | NCIT:C15248 (Hemodialysis) | For ESRD; rapidly corrected erythropoietin-resistant anemia in one case (PMID 42159827) |
| Kidney transplant | NCIT:C15265 (Kidney Transplantation) | Effective replacement, but recurrence is common |
| Combined or sequential liver transplant | NCIT:C15271 (Liver Transplantation) | One patient had functioning grafts at 5 years, though lipid abnormalities recurred within a year (Ahmad 2016, PMID 27490864) |
| Corneal transplant | NCIT:C210959 (Corneal Transplantation) | For severe visual loss; opacity can recur, mainly in the anterior stroma (Abu Dail 2024, PMID 39177400) |
| Plasma exchange | NCIT:C15304 (Plasmapheresis) | Proposed as an emerging option (Ratnayake 2024, PMID 39081770; abstract unavailable) |

**Transplant recurrence.** Of 20 transplanted patients, 4 had graft failure or rejection. Histology showed recurrence in 10 of 12 kidneys examined (PMID 35065092). Lesions have been studied in graft biopsies taken as early as 2 days after transplant (Strøm 2011, PMID 21323422). Recurrence does not preclude transplant, given the 10-year median interval reported in Italy.

### Experimental therapies

| Approach | Stage | Key result |
|---|---|---|
| Recombinant LCAT (ACP-501), NCIT:C16221 (Protein Replacement Therapy) | One FLD patient, 2013; [NCT04737720](https://clinicaltrials.gov/study/NCT04737720), completed, no posted results | Well tolerated. "Renal function generally stabilized or improved" and anemia improved. LCAT returned near baseline within 7 days (Shamburek 2016, PMID 27055967) |
| HDL mimetic CER-001 | One FLD patient, 12 weeks | LpX disappeared and kidney decline slowed. Biopsy showed a slight reduction in lipid deposits (Pavanello 2022, PMID 34761839) |
| LCAT-secreting autologous adipocytes (LCAT-GMAC), NCIT:C15238 (Gene Therapy) | One patient reported; three-patient trial jRCT2033200096 | LCAT activity rose "by approximately 50% of the baseline and sustained over three years." The proteinuria reduction was temporary (Aso 2022, PMID 36387451; protocol PMID 35734220) |
| AAV8-hLCAT | Hamsters only | One dose normalized HDL within two weeks and improved urine protein, anemia and atherosclerosis (Guo 2021, PMID 33980035; [abstract via search excerpt](https://www.sciencegate.app/document/10.1161/atvbaha.120.315719)) |
| Small-molecule activators | Preclinical | Response depends on the variant (PMID 39151949) |

An ACP-501 phase 1 trial in coronary disease, [NCT01554800](https://clinicaltrials.gov/study/NCT01554800), did not enroll for this disease.

**Natural history study.** The University of Pennsylvania study [NCT06217588](https://clinicaltrials.gov/study/NCT06217588) is recruiting an estimated 40 patients. Primary completion is expected in August 2027.

**Personalized treatment.** Genotype-guided use of activators is plausible for cap- and lid-domain variants. It is untested in patients.

**Pharmacogenomics.** No relevant data were found.

---

## 13. Prevention

- **Primary:** the genetic defect cannot be prevented. NCIT:C15240 (Genetic Counseling) is appropriate. Under autosomal recessive inheritance, each full sibling of an affected person has a 25% risk.
- **Reproductive options:** carrier, prenatal and preimplantation testing are technically possible once both variants are known. No disease-specific guideline was found.
- **Secondary:** test siblings, especially with HDL-C below 10 mg/dL or corneal clouding. Cascade testing in Brazil found 7 new FLD cases (PMID 35242572).
- **Tertiary:** monitor urine protein, eGFR, blood pressure, lipids and blood count, and control blood pressure. One author group advises close follow-up "because renal failure may develop" (Bellan 1988, PMID 3203243). No evidence-based monitoring interval was found.
- **Avoiding harm:** early recognition may prevent unnecessary immunosuppression, as the Croatian case illustrates (PMID 36644204).
- **Immunization, public health and environmental measures:** no disease-specific role was found.

---

## 14. Other Species and Natural Disease

- **Natural disease:** none was found. A search of [OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=LCAT) for LCAT returned no phene records, so no breed term applies.
- **Orthologs:** mouse Lcat (MGI:96755) and rat Lcat (RGD:2993) ([HGNC](https://rest.genenames.org/fetch/symbol/LCAT)).
- **Comparative biology:** loss of LCAT lowers HDL in humans, NCBITaxon:10090 (Mus musculus) and NCBITaxon:10036 (Mesocricetus auratus). The core lipid function therefore appears conserved, while eye and kidney effects differ.
- **Transmission:** not applicable; the disease is not infectious.

---

## 15. Model Organisms

| Model | Recapitulates | Does not recapitulate |
|---|---|---|
| Lcat-/- mouse (Sakai 1997, PMID 9054454) | LCAT activity down 99%; HDL-C about 7% of normal; raised triglycerides in males | No corneal opacity or renal insufficiency at 4 months |
| Lcat-/- mouse subset with LpX (Lambert 2001, PMID 11278414) | Normochromic anemia, target cells, proteinuria, glomerulosclerosis | Only a subset affected; aortic atherosclerosis *reduced* 35–99% |
| Lcat-/- mouse given synthetic LpX (Ossoli 2016, PMID 26919698) | Histological and functional hallmarks of FLD kidney disease | Requires exogenous LpX |
| LCAT-deleted mouse on PRCL diet (Vaisman 2019, PMID 30563940) | High LpX; albuminuria up 30-fold; responds to recombinant LCAT | Diet-dependent |
| LCAT-knockout hamster (PMIDs 33980035, 41195480) | Dyslipidemia, anemia, renal injury, atherosclerosis | Corneal phenotype not established here |
| Transfected cells | Variant-level enzyme activity (PMID 8445342) | No organ-level disease |

**Atherosclerosis conflict in mice.** Lambert found less atherosclerosis with LCAT loss. Furbee 2002 found more aortic cholesterol in Ldlr- and Apoe-deficient backgrounds (PMID 11719520). Background strain and diet probably matter, so mouse data should not be used alone to infer human cardiovascular risk.

**Additional mouse findings**
- Oxidative stress: plasma isoprostane rose 4.9-fold (Ng 2002, PMID 11809774).
- Adrenal glucocorticoid output under stress was 40–50% lower (Hoekstra 2013, PMID 23178225). No equivalent adrenal phenotype in patients was found.

**Uses.** These models support testing of enzyme replacement, HDL mimetics and gene therapy, and study of LpX toxicity. No zebrafish, organoid or iPSC model was identified, although I did not search for these specifically.

---

## Main Evidence Gaps

1. **Prevalence and survival** are not reliably known.
2. **Treatment evidence** consists of single patients and families. No randomized trial was found.
3. **The activity level that protects the kidney** is not established. About 66% of normal activity on endogenous substrate, or 48% on exogenous substrate, was sufficient to normalize percent esterified cholesterol (PMID 35065092). That is a lipid endpoint, not a renal one.
4. **FLD versus FED labels may be wrong in some cases.** The authors caution that some FLD patients without renal symptoms "may have been misclassified as FED" (PMID 35065092).
5. **Corneal mechanism and quality of life** are poorly studied.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 65 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 64 |
| On topic | 46 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:10073988` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 83 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 70 |
| Terms named correctly | 70 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:650` (4 mentions)
- `ORPHA:79292` (4 mentions)
- `GARD:0016539` (1 mention)
- `OMIM:245900` (2 mentions)
- `MGI:96755` (1 mention), reported as "Orthologs:** mouse Lcat"
- `RGD:2993` (1 mention)

76 of 83 terms resolved to a current term; the rest could not be looked up either way.