---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:32:33.933661'
end_time: '2026-12-24T08:45:18.870486'
duration_seconds: 764.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Khan-Khan-Katsanis Syndrome
  mondo_id: MONDO:0032764
  category: Mendelian
  causal_genes: NCAPG2
  omim_id: OMIM:618460
  synonyms: not recorded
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
  web_search_requests: 4
  num_turns: 18
  total_cost_usd: 1.6368926000000001
  session_id: 84b02462-a034-4de4-831e-26b8f6b9af6e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - Read
  tool_calls: 51
  retrieval_calls: 49
  assistant_text_blocks: 13
citation_count: 12
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:618460
  - Gene:54892
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Khan-Khan-Katsanis Syndrome
- **MONDO ID:** MONDO:0032764 (if available)
- **Causal gene(s):** NCAPG2
- **OMIM:** OMIM:618460
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Khan-Khan-Katsanis Syndrome** covering all of the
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

I'll research Khan-Khan-Katsanis Syndrome (NCAPG2-related). Let me start by retrieving primary sources.

The key paper is Khan et al. 2019 (PMID 30609410, PMC6323578). Let me retrieve the full text and search for any additional cases.

PMC is behind a bot-check. Let me try Europe PMC (which mirrors PMC full text) and the Duke repository copy.

Let me try the Duke repository full text, OMIM, and MedGen.

Let me try the NCBI E-utilities and Europe PMC REST APIs directly via curl — these are machine-friendly endpoints.

I have the abstract. Let me get the specific variants and the zebrafish model details (ZFIN), plus ClinVar.

Let me get the variants via ClinVar E-utilities and the LOVD disease page, plus ZFIN model data via the Alliance of Genome Resources.

Let me get the specific disease variants from KEGG and retry the full text.

Several sources are hitting proxy issues. Let me check the proxy README for fixes.

Let me make a final attempt for the exact variants and zebrafish model via other routes.

Let me gather gene identifiers (HGNC) and check the Wikipedia NCAPG2 page, then write the report.

Let me confirm the gene identifiers via NCBI E-utilities (which worked reliably).

I have enough verified material to write the report, with the exact variant notation flagged as a gap (the full text was persistently inaccessible). Here is the report.

---

# Research Report: Khan-Khan-Katsanis Syndrome (3KS)

**Disease:** Khan-Khan-Katsanis syndrome (`MONDO:0032764`) · **Causal gene: NCAPG2** · OMIM:618460

**Interpretation note / scope:** This report covers the autosomal-recessive condensinopathy caused by biallelic variants in **NCAPG2** (non-SMC condensin II complex subunit G2), as defined by Khan et al. 2019 and indexed under OMIM 618460, MONDO:0032764, and MedGen C5193110. The disease name is an eponym (for authors Khan, Khan, and Katsanis), not a serial number, and the identifiers are internally consistent (the gene itself carries a separate MIM, 608532).

**A central caveat on sourcing:** The single defining primary publication — Khan TN, Khan K, Sadeghpour A, et al. "Mutations in NCAPG2 Cause a Severe Neurodevelopmental Syndrome that Expands the Phenotypic Spectrum of Condensinopathies." *Am J Hum Genet* 2019;104(1):94–111 (PMID 30609410, PMC6323578, DOI 10.1016/j.ajhg.2018.11.017) — was **not retrievable in full text during this session**. PMC, Europe PMC HTML, the Duke repository, OMIM, KEGG, and ZFIN were all blocked (bot-check or proxy refusal), and the Europe PMC full-text XML endpoint returned repeated HTTP 500 errors. I was able to retrieve: the PubMed/Europe PMC **abstract and metadata**, the **NCBI MedGen** clinical/HPO summary, **NCBI Gene** and OMIM identifier records, **ClinVar** (via E-utilities), and secondary condensin-biology literature. Consequently, **exact cDNA/protein (c./p.) notation of the two disease-causing variants and per-individual phenotype frequency counts could not be retrieved**, and those gaps are flagged explicitly in the relevant sections rather than filled from memory.

---

## 1. Disease Information

Khan-Khan-Katsanis syndrome is a rare autosomal-recessive multiple-congenital-anomaly/neurodevelopmental disorder caused by biallelic (recessive) mutations in **NCAPG2**, a subunit of the condensin II complex. Affected individuals are born with multiple congenital anomalies, defects in urogenital and limb morphogenesis, poor overall growth with microcephaly, and global developmental delay, with variable involvement of the ocular, renal, skeletal, and sometimes cardiac systems (NCBI MedGen UID 1682553, summarizing OMIM 618460 / Khan et al. 2019; https://www.ncbi.nlm.nih.gov/medgen/1682553).

**Key identifiers (all retrieved this session):**
- **Disease OMIM:** 618460 (confirmed via NCBI E-utilities esearch db=omim, count=1, idlist ["618460"])
- **MONDO:** `MONDO:0032764 (Khan-Khan-Katsanis syndrome)` (NCBI MedGen)
- **MedGen:** UID 1682553; Concept ID **C5193110** (NCBI MedGen)
- **Gene:** NCAPG2; gene OMIM 608532; NCBI Gene ID 54892; cytoband 7q36.3 (NCBI Gene esummary)
- **KEGG DISEASE:** H02707 (KEGG, via search index)
- **Orphanet / ICD-10 / ICD-11 / MeSH / SNOMED CT:** No dedicated identifier was retrieved this session. The condition is ultra-rare and may not have a distinct Orphanet or ICD code; this could not be confirmed and should be verified directly in Orphanet and the ICD browsers.

**Synonyms / alternative names (retrieved):** "3KS," "3K syndrome," "3K SYNDROME" (NCBI MedGen; DrugMap DISLKX2S). The gene-level aliases are CAP-G2, CAPG2, hCAP-G2, LUZP5, MTB ("more than blood homolog"), and 3KS (NCBI Gene esummary for 54892).

**Nature of the evidence:** Information is derived from a single aggregated/primary report of a small number of individual patients from two families (Khan et al. 2019), supplemented by aggregated disease-level knowledge resources (OMIM→MedGen, KEGG). It is **not** derived from large EHR cohorts or registries; this is an N-of-very-few disease.

---

## 2. Etiology

**Disease causal factors — genetic.** The disease is monogenic and Mendelian: biallelic recessive loss-of-function–type variants in **NCAPG2**. From the abstract (Khan et al. 2019, PMID 30609410): two families with recessive mutations in *NCAPG2* share overlapping phenotypes including severe neurodevelopmental defects, failure to thrive, ocular abnormalities, and defects in urogenital and limb morphogenesis. NCAPG2 is a member of the condensin II complex, which is necessary for condensation of chromosomes before cell division.

**Genetic risk factors / causal variants.** The causal variants are the biallelic NCAPG2 variants themselves (rare, family-private). **Exact c./p. notation could not be retrieved** (full text inaccessible; and notably the specific pathogenic alleles do not clearly appear among the small-variant ClinVar records retrieved — see §4). One affected individual (the one with a complex urogenital defect) additionally carried a **heterozygous NPHP1 deletion**, which the authors propose acted as a genetic modifier aggravating the renal phenotype (abstract; see §2 gene–environment and §6).

**Susceptibility loci / modifier genes.** **NPHP1** (nephrocystin-1; the classic juvenile nephronophthisis gene) is implicated as a *trans*-acting modifier of the renal phenotype in this disorder, based on co-occurrence in one patient plus zebrafish co-suppression data (abstract). No other modifier genes were reported.

**Environmental risk factors / protective factors.** None are established or expected; this is a fully penetrant–type recessive developmental disorder with onset in utero/at birth. No environmental, lifestyle, dietary, occupational, or infectious contributors have been reported (no data retrieved, and none biologically anticipated).

**Gene–environment interactions.** None reported. The only interaction described is **gene–gene** (NCAPG2 × NPHP1) — see §6.

---

## 3. Phenotypes

The phenotype spectrum below is compiled from the **HPO feature list on NCBI MedGen** (UID 1682553) for Khan-Khan-Katsanis syndrome, which derives from Khan et al. 2019. **Per-feature frequencies (how many of the affected individuals had each) could not be retrieved** because the full text and tables were inaccessible; features should therefore be read as "reported in the cohort," not as population frequencies. HP numeric IDs are given only as labels where I could not independently look up the CURIE this session; they should be confirmed against the HPO browser before database ingestion.

**Growth / constitutional:** fetal growth restriction, short stature, pediatric failure to thrive (failure to thrive / poor overall growth is a core feature per the OMIM/MedGen definition).

**Head and craniofacial:** microcephaly (core feature), late closure of the anterior fontanelle, frontal bossing, congenital micrognathia, short nose, high-arched eyebrow, tented upper-lip vermilion, triangular mouth.

**Neurologic / neurodevelopmental (core):** global developmental delay, absent speech, delayed ability to walk, ventriculomegaly, colpocephaly, cerebellar vermis hypoplasia, sleep apnea, occult spinal dysraphism sequence (sacral dimple also noted); increased and decreased muscle tone (variable tone abnormalities), joint contractures.

**Ocular:** irido-corneo-trabecular dysgenesis (anterior-segment dysgenesis), glaucoma, buphthalmos, corneal scar, nystagmus, strabismus, epiblepharon/malposition of eyelashes, pigmentary retinopathy, visual impairment.

**Renal / genitourinary:** cyst of kidney (renal cysts — a keyword of the paper), congenital renal hypoplasia, hydronephrosis, vesicoureteric reflux, double (duplex) ureter. Urogenital morphogenesis defects are a defining feature.

**Cardiac:** patent foramen ovale, patent ductus arteriosus (in the context of prematurity), tricuspid valve regurgitation, bilateral superior vena cava without a bridging vein.

**Skeletal / limb:** postaxial polydactyly, congenital clinodactyly, scoliosis (limb-morphogenesis defects are a defining feature).

**Hematologic (laboratory abnormalities):** anemia, lymphocytopenia, neutropenia — consistent with the expected impact of a chromosome-condensation defect on proliferating cells.

**Other:** sensorineural hearing loss; dysphagia / feeding problems.

**Phenotype characteristics (where stated):**
- **Age of onset:** congenital/neonatal — "born with multiple congenital anomalies" (MedGen/OMIM). Developmental and growth features manifest from birth/infancy.
- **Severity:** severe ("a severe neurodevelopmental syndrome," per the title and abstract), with **variable** multi-system involvement.
- **Progression:** the neurodevelopmental deficits appear static/developmental rather than clearly neurodegenerative; precise progression data were not retrievable.
- **Quality-of-life impact:** not formally measured in any retrieved source (no EQ-5D/SF-36/PROMIS data). Qualitatively, severe developmental delay, absent speech, non-ambulation, visual impairment (glaucoma/buphthalmos), hearing loss, and feeding difficulties imply profound impact on daily functioning and dependency for care.

**Suggested HPO term labels** (IDs to be confirmed in HPO; not recalled-from-memory CURIEs): Microcephaly; Global developmental delay; Short stature; Failure to thrive; Buphthalmos; Glaucoma; Anterior segment dysgenesis; Renal cyst; Hydronephrosis; Vesicoureteral reflux; Postaxial polydactyly; Cerebellar vermis hypoplasia; Ventriculomegaly; Sensorineural hearing impairment; Lymphopenia; Neutropenia; Anemia.

---

## 4. Genetic / Molecular Information

**Causal gene.** **NCAPG2** — "non-SMC condensin II complex subunit G2" (NCBI Gene ID 54892; gene OMIM 608532; HGNC symbol NCAPG2; cytoband **7q36.3**; genomic reference NC_000007.14, ~chr7:158,631,168–158,704,803, 33 exons; RefSeq transcript **NM_017760.7**) (NCBI Gene esummary; ClinVar titles). Aliases: CAP-G2, CAPG2, hCAP-G2, LUZP5, MTB, 3KS (NCBI Gene). The encoded protein is a HEAT-repeat regulatory (HAWK) subunit of the condensin II holocomplex (see §6).

> NCBI RefSeq gene summary (opening sentence, verbatim fragment): *"This gene encodes a protein that belongs to the Condensin2nSMC family of proteins."* (NCBI Gene 54892). RefSeq further describes it as a regulatory subunit of condensin II that, with condensin I, functions in chromosome assembly and segregation during mitosis, with a mouse ortholog required for early embryonic development.

**Pathogenic variants (causal).** Khan et al. 2019 reported **biallelic recessive NCAPG2 variants in two families** (abstract). **The exact c./p. notation and variant class (missense vs. truncating vs. splice) could not be retrieved this session** owing to persistent full-text access failure; this is a genuine gap. Functional data (zebrafish rescue with wild-type but not mutant human NCAPG2 mRNA; cellular condensation defects) indicate the alleles are deleterious/loss-of-function in consequence (see §6).

**ClinVar landscape for NCAPG2 (retrieved via E-utilities; 344 records total, first 50 reviewed).** Among single-nucleotide/small variants, the records retrieved were predominantly **Likely benign** or **Uncertain significance (VUS)** — e.g., c.2288A>G (p.Tyr763Cys) VUS; c.1377G>C (p.Gln459His) VUS; c.164A>G (p.Lys55Arg) VUS; multiple synonymous/intronic "Likely benign" entries (all on NM_017760.7). No small NCAPG2 variant in the retrieved subset was classified Pathogenic/Likely pathogenic specifically for 3KS, consistent with the disease alleles being private and possibly not deposited, or residing among the ~294 records not retrieved. **Pathogenic** calls in ClinVar for this locus were **large 7q36.3 / 7q copy-number changes spanning many genes** (e.g., GRCh38 7q36.3 chr7:157,882,016–159,333,620×1 copy-number loss, Pathogenic; several partial-7q-deletion/partial-7q-trisomy entries) — these are contiguous-gene events, not NCAPG2-specific point mutations, and should not be conflated with 3KS.

**Allele frequency.** Not retrieved (gnomAD not accessed this session); the causal alleles are expected to be rare/private.

**Somatic vs. germline.** Germline, biallelic, inherited (autosomal recessive).

**Functional consequence.** Loss/impairment of NCAPG2 function within condensin II (rescue experiments support loss-of-function pathology; see §6). No evidence for gain-of-function or dominant-negative mechanisms was reported.

**Modifier genes.** **NPHP1** — a heterozygous NPHP1 deletion in one proband is proposed to modify (worsen) the renal phenotype (abstract; §6).

**Epigenetic information / methylation signature:** None reported for this disorder (no data retrieved).

**Chromosomal abnormalities:** 3KS is a single-gene disorder, not a cytogenetic syndrome. Separately, large 7q36.3 deletions/duplications that encompass NCAPG2 exist in ClinVar as contiguous-gene CNVs (above), but these are distinct clinical entities.

**Suggested ontology terms:** `NCBI Gene:54892 (NCAPG2)`; disease `MONDO:0032764 (Khan-Khan-Katsanis syndrome)`. (HGNC numeric ID and UniProt accession were not retrievable this session and are therefore omitted rather than guessed.)

---

## 5. Environmental Information

No environmental, toxic, radiation, pollution, occupational, lifestyle, dietary, or infectious factors are implicated in Khan-Khan-Katsanis syndrome. It is a fully genetic, congenital, autosomal-recessive disorder. No data of this kind were found in any retrieved source, and none are biologically expected. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic recessive NCAPG2 mutations** (germline) **result in** a deficient/dysfunctional NCAPG2 (CAP-G2) HEAT-repeat/HAWK subunit of the **condensin II** complex (abstract; condensin biology: Reactome R-HSA-1638144; eLife 78984).
2. Impaired NCAPG2 **leads to** defective condensin II–mediated **chromosome condensation** before and during mitosis — condensin II (SMC2–SMC4 ATPase core + kleisin NCAPH2 + HEAT subunits NCAPD3 and NCAPG2) is required to compact and resolve sister chromatids (Khan et al. 2019 abstract; condensin architecture per eLife 78984 and Reactome).
3. Faulty condensation **results in** mitotic defects demonstrated in proband skin fibroblasts: **abnormal chromosome condensation, increased anaphase chromatin-bridge formation, and micronuclei in daughter cells**, together with **altered mitotic progression** (Khan et al. 2019 abstract).
4. Anaphase bridges and missegregated chromatin **lead to** chromosome missegregation, micronucleus formation, and (inferred) genome instability in dividing progenitor cells.
5. In rapidly proliferating developmental compartments, these mitotic errors **result in increased apoptosis** and reduced/aberrant proliferation, shown in the zebrafish model (abstract) — *mechanistically inferred* to be the link between the mitotic defect and organ hypoplasia.
6. Loss of proliferating progenitors **leads to** the developmental/organ phenotypes: **microcephaly** (reduced neural progenitor expansion), **renal anomalies/dysplasia**, and **defective urogenital and limb morphogenesis**, plus ocular anterior-segment dysgenesis and growth restriction (abstract; MedGen feature list).
7. **Branch (renal modifier):** where an **NPHP1 haploinsufficiency** coexists, the ciliary/nephronophthisis pathway is additionally compromised; **co-suppression of nphp1 and ncapg2 in zebrafish produced significantly more dysplastic renal tubules than either alone**, so the two lesions **combine to** worsen the kidney phenotype (abstract).

### Detail by category

- **Core molecular machine:** Condensin II is one of two condensin complexes (I and II) sharing the SMC2/SMC4 ATPase heterodimer; condensin II's distinctive subunits are the kleisin **NCAPH2** and HEAT-repeat (HAWK) proteins **NCAPD3** and **NCAPG2** (eLife 78984, https://elifesciences.org/articles/78984; Reactome R-HSA-1638144, https://reactome.org/content/detail/R-HSA-1638144). The SMC core hydrolyzes ATP and constrains positive supercoils; the HEAT subunits confer regulation/specificity. In *Xenopus* in-vitro assays NCAPD3 is crucial for axis assembly whereas CAP-G2 (NCAPG2) exerts a strong negative-regulatory influence on the process (eLife 78984) — i.e., NCAPG2 is a **regulatory node**, not merely structural.
- **Regulation of timing:** Inhibition of condensin II by **MCPH1** depends on a short linear motif in MCPH1 binding the **NCAPG2** subunit; this controls when condensin II acts and explains premature chromosome condensation in MCPH1 deficiency (eLife 2021, article 73348, https://eprints.whiterose.ac.uk/id/eprint/221962/1/elife-73348-v2.pdf). This places NCAPG2 at the interface of condensin regulation and the microcephaly (MCPH) pathway — biologically coherent with microcephaly in 3KS.
- **Cellular processes:** mitotic chromosome condensation/segregation; micronucleus formation; apoptosis of progenitors; altered cell-cycle/mitotic progression (Khan et al. 2019 abstract).
- **Protein dysfunction:** loss/impairment of NCAPG2 function (loss-of-function), evidenced by failure of mutant human NCAPG2 mRNA to rescue the zebrafish phenotype that wild-type mRNA rescues.
- **Metabolic / immune / lipidomic involvement:** none reported, beyond cytopenias (anemia, lymphopenia, neutropenia) that plausibly reflect the impact of impaired mitosis on proliferating hematopoietic lineages (MedGen feature list; mechanistic link inferred).
- **Tissue-damage mechanism:** developmental hypoplasia from progenitor depletion/apoptosis rather than degeneration or classical injury.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial/CRISPR screens):** no omics datasets specific to 3KS were retrieved. A CRISPR-Cas9 F0 zebrafish approach was used as a functional confirmation (abstract), not as a genome-wide screen.

**Suggested ontology terms (labels; confirm CURIEs before ingest):** GO biological process — *mitotic chromosome condensation*, *chromosome segregation*, *mitotic nuclear division*, *regulation of apoptotic process*; GO cellular component — *condensin II complex*, *nucleus/chromosome*; CL cell types — *neural progenitor/radial glial cell*, *kidney epithelial/nephron progenitor cell*. (These are supported by the described biology but the numeric GO/CL IDs were not looked up this session and are therefore not asserted as CURIEs.)

---

## 7. Anatomical Structures Affected

**Organ / system level (from the phenotype spectrum, MedGen):**
- **Central nervous system (primary):** brain (microcephaly, ventriculomegaly, colpocephaly, cerebellar vermis), with global developmental delay.
- **Eye (primary):** anterior segment (irido-corneo-trabecular dysgenesis, glaucoma, buphthalmos, corneal scar), retina (pigmentary retinopathy), extraocular alignment (strabismus, nystagmus).
- **Kidney and urinary tract (primary):** kidney (cysts, hypoplasia), ureter (duplex ureter, reflux), renal pelvis (hydronephrosis).
- **Cardiovascular (variable/secondary):** heart (patent foramen ovale, PDA, tricuspid regurgitation), great veins (bilateral SVC).
- **Skeleton/limbs:** digits (postaxial polydactyly, clinodactyly), spine (scoliosis, occult spinal dysraphism).
- **Hematopoietic system:** anemia, lymphopenia, neutropenia.
- **Auditory system:** sensorineural hearing loss.
- **Growth / craniofacial skeleton:** generalized growth restriction, distinctive craniofacial features.

**Tissue/cell level:** proliferating progenitor populations are the presumed vulnerable targets — neural progenitors (brain growth), nephron/renal epithelial progenitors (kidney), and hematopoietic precursors — consistent with a mitosis/condensation defect. (Explicit tissue-level histology not retrieved.)

**Subcellular level:** the **nucleus/chromosomes** are the primary site of the molecular lesion (condensin II acts on mitotic chromosomes); micronuclei are an aberrant subcellular structure produced (abstract). No mitochondrial involvement is implicated for NCAPG2 specifically (a condensin–mitochondria study reported NCAPD3/NCAPH2/SMC2 at mitochondria but **not** NCAPG2 — PMC6899004).

**Localization / lateralization:** multi-organ and generally **bilateral** (e.g., bilateral SVC; bilateral ocular and renal involvement variably). Specific UBERON CURIEs were not looked up this session and are omitted.

---

## 8. Temporal Development

- **Onset:** congenital/neonatal — multiple congenital anomalies present at birth; prenatal onset indicated by fetal growth restriction (MedGen/OMIM). Onset pattern is **chronic/developmental** (structural anomalies fixed at birth; developmental delay evident in infancy).
- **Progression:** developmental/static neurologically rather than degenerative, based on the phenotype description; formal natural-history/longitudinal data were **not retrievable** (no registry or cohort beyond the two index families).
- **Disease course:** chronic/lifelong. Disease stages, progression rate, remission patterns, and critical intervention windows are **not defined** in any retrieved source (N too small).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **autosomal recessive** (OMIM 618460 / MedGen; GeneBe/ClinGen listing cited in search). Biallelic NCAPG2 variants; parents are obligate heterozygous carriers.
- **Epidemiology:** **ultra-rare.** No prevalence or incidence figures exist — the disorder is defined by **two families** in a single 2019 report (Khan et al.). No Orphanet prevalence, registry, or GBD data were retrieved.
- **Penetrance / expressivity:** biallelic genotype appears fully penetrant for a severe multisystem phenotype, with **variable expressivity** (variable ocular/renal/skeletal/cardiac involvement — OMIM/MedGen). Quantitative penetrance not formally established.
- **Consanguinity / founder effects:** recessive inheritance in the reported families is consistent with consanguinity; one author (Baig) is affiliated with Pakistani genetics research and the disorder's recessive architecture fits a consanguineous setting, **but the specific consanguinity status and ancestry of each family could not be confirmed from the retrieved abstract/metadata** and should be verified in the full text. No founder allele has been described.
- **Carrier frequency / genetic anticipation / germline mosaicism:** not reported; anticipation not applicable (not a repeat-expansion disorder).
- **Sex ratio / age / geographic distribution:** not established (insufficient cases). No sex bias expected for an autosomal-recessive condition.

---

## 10. Diagnostics

- **Diagnostic modality:** molecular. Diagnosis rests on identifying **biallelic pathogenic NCAPG2 variants**, typically via **exome or genome sequencing** (the index cases were ascertained through a neonatal/pediatric genomics research effort — the author list includes a "Task Force for Neonatal Genomics"). A targeted single-gene or multigene **neurodevelopmental/multiple-congenital-anomaly panel** that includes NCAPG2 would be the practical test; a dedicated clinical panel was not identified in retrieved sources.
- **Chromosomal microarray (CMA):** relevant for excluding the contiguous-gene **7q36.3 deletions/duplications** that encompass NCAPG2 (ClinVar CNV entries) as a differential/overlapping cause of a 7q-terminal phenotype.
- **Supportive cellular test (research, not routine):** cytogenetic/cell-biology assays on patient fibroblasts can demonstrate **abnormal chromosome condensation, anaphase chromatin bridges, and micronuclei** — the functional signature reported by Khan et al. (abstract). These are research confirmations, not standard clinical diagnostics.
- **Laboratory findings that may prompt workup:** cytopenias (anemia, lymphopenia, neutropenia) on CBC (MedGen).
- **Imaging:** brain MRI (microcephaly, ventriculomegaly/colpocephaly, cerebellar vermis hypoplasia), renal/urinary-tract ultrasound (cysts, hypoplasia, hydronephrosis, duplex ureter, reflux), echocardiography (cardiac defects), ophthalmologic exam (anterior-segment dysgenesis, glaucoma/buphthalmos) — all follow from the feature list (MedGen).
- **Differential diagnosis:** other condensinopathies (MCPH-spectrum microcephaly; NCAPD2/NCAPH/NCAPD3-related microcephaly), other autosomal-recessive primary microcephaly/multiple-congenital-anomaly syndromes, and contiguous 7q36 deletion syndrome. (Khan et al. explicitly frame 3KS as expanding the **condensinopathy** spectrum.)
- **Omics-based diagnostics, newborn/carrier screening criteria, standardized clinical diagnostic criteria:** none established/retrieved (too rare).

---

## 11. Outcome / Prognosis

No formal survival, mortality, morbidity, disability-score, or quality-of-life data exist for this disorder in any retrieved source. Qualitatively, the phenotype is **severe** ("a severe neurodevelopmental syndrome"), with multiple congenital anomalies, profound developmental delay (absent speech, non-ambulation), visual and hearing impairment, feeding difficulty, and renal/cardiac anomalies implying significant morbidity and care dependency. Prognostic factors, prognostic biomarkers, recovery potential, and life expectancy are **not defined** (N too small; no natural-history study retrievable). The coexisting NPHP1 deletion worsens the renal outcome in the one documented instance (abstract).

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists**, and none was reported in any retrieved source. Management is inferred to be **supportive and symptom-directed**, standard for a severe multisystem congenital disorder:
- Developmental support (physical, occupational, speech therapy); management of tone abnormalities and contractures.
- Ophthalmologic management of glaucoma/buphthalmos and anterior-segment disease (IOP control; surgical as indicated).
- Nephro-urologic management of renal anomalies, reflux, hydronephrosis.
- Cardiology follow-up of structural lesions.
- Audiology/hearing support for sensorineural hearing loss.
- Nutritional/feeding support for failure to thrive and dysphagia.
- Hematologic monitoring/management of cytopenias.

**Pharmacogenomics, gene therapy, cell therapy, RNA-based or targeted/immunotherapies, surgical algorithms, combination/personalized regimens, clinical trials (ClinicalTrials.gov):** none identified for this disease. No NCT trials were retrieved. (NCIT intervention CURIEs omitted as none were looked up this session.) This section is largely **not applicable / no data** given the disease's rarity.

---

## 13. Prevention

The only applicable preventive avenue is **genetic/reproductive**:
- **Genetic counseling** for the 25% recurrence risk per pregnancy in couples who are both NCAPG2 carriers (autosomal-recessive).
- **Carrier testing** of at-risk relatives, and **cascade testing** once a family's variants are known.
- **Prenatal diagnosis / preimplantation genetic testing (PGT-M)** are theoretically available once the familial biallelic variants are defined.
Primary (population-level), secondary (screening), and tertiary prevention programs, immunization, behavioral interventions, and public-health measures are **not applicable** to this ultra-rare monogenic condition. No specific guidelines were retrieved.

---

## 14. Other Species / Natural Disease

- **Orthology / model species:** a functional **zebrafish (*Danio rerio*)** ortholog *ncapg2* was used to model the disease (Khan et al. 2019; ZFIN publication ZDB-PUB-190105-10, not directly accessible this session). Mouse has an NCAPG2 ortholog; RefSeq notes a mouse condensin II subunit required for early embryonic development (NCBI Gene 54892). (NCBITaxon CURIEs for zebrafish/mouse/human were not looked up this session and are omitted rather than guessed.)
- **Naturally occurring animal disease / breed predisposition / veterinary relevance / zoonosis:** none reported (OMIA/veterinary sources not retrieved; not applicable — this is a human developmental disorder modeled, not transmitted). 
- **Evolutionary conservation:** condensin II and its NCAPG2/CAP-G2 subunit are **broadly conserved across eukaryotes** (condensin biology literature: eLife 78984; Reactome lists condensin II complexes across species including R-SSC-1638144 for pig), supporting cross-species modeling of the mechanism.

---

## 15. Model Organisms

**Zebrafish (*Danio rerio*) — the principal disease model (Khan et al. 2019 abstract):**
- **Model types generated:** (1) **morpholino knockdown ("morphant")** of *ncapg2*; and (2) **CRISPR-Cas9 F0 mosaic mutants**, which reproduced the morphant phenotypes (confirming specificity).
- **Phenotype recapitulation:** the model reproduced key human features — **renal anomalies (dysplastic/abnormal pronephric tubules), microcephaly/reduced head–brain size, increased apoptosis, and altered mitotic progression** (abstract).
- **Rescue / specificity:** the phenotypes were **rescued by co-injection of wild-type human NCAPG2 mRNA but not by mutant (patient-allele) mRNA** — direct functional evidence that the patient variants are loss-of-function and causal (abstract).
- **Gene–gene interaction model:** **co-suppression of *nphp1* and *ncapg2*** produced **significantly more dysplastic renal tubules** than knockdown of either gene alone, modeling NPHP1 as a renal-phenotype modifier (abstract).
- **Model limitations:** morpholino-based models carry known off-target/specificity caveats (mitigated here by CRISPR F0 corroboration and mRNA rescue); zebrafish cannot model higher cognitive/craniofacial aspects of the human syndrome; precise allele-specific knock-in modeling was not described in retrievable material.

**Mammalian / cellular models:** patient-derived **skin fibroblasts** served as a human cellular model, demonstrating the chromosome-condensation defect, anaphase bridges, and micronuclei (abstract). A mouse Ncapg2 ortholog is required for early embryonic development (NCBI Gene RefSeq note), implying early lethality may complicate a constitutive mouse knockout; no dedicated 3KS mouse model was retrieved. Model-organism-database records (ZFIN, MGI, Alliance) could not be directly accessed this session (proxy/endpoint failures); the correct ZFIN gene ID for *ncapg2* should be looked up to pull allele/phenotype annotations.

---

## Summary of evidence quality and gaps

- **Evidence base:** essentially a **single primary human report** (Khan et al. 2019, PMID 30609410) of **two families**, with strong functional support (patient fibroblasts + zebrafish morphant/CRISPR + mRNA rescue + NPHP1 co-suppression). Disease-level aggregators (OMIM→MedGen C5193110, KEGG H02707, MONDO:0032764) and condensin-biology literature corroborate the mechanism.
- **Evidence types:** human clinical (2 families), human in-vitro (fibroblasts), model-organism (zebrafish), plus computational/aggregator records.
- **Confirmed identifiers:** MONDO:0032764; OMIM 618460 (disease); gene NCAPG2 (NCBI Gene 54892; gene OMIM 608532; 7q36.3; NM_017760.7); MedGen UID 1682553 / C5193110; synonyms 3KS / 3K syndrome.
- **Key unresolved gaps (sources inaccessible this session):** exact c./p. notation and class of the two causal NCAPG2 alleles; per-individual/per-feature phenotype frequencies; family ancestry and consanguinity specifics; Orphanet/ICD/MeSH codes; gnomAD allele frequencies; and direct ZFIN/HPO/GO/CL/UBERON numeric term IDs. These require the full text of PMID 30609410 (PMC6323578) and direct queries to OMIM, Orphanet, gnomAD, ZFIN, and the HPO/GO/CL/UBERON browsers, which were blocked by bot-checks or proxy refusals during this session.

---

## Sources (retrieved this session)

- Khan TN, Khan K, Sadeghpour A, et al. *Mutations in NCAPG2 Cause a Severe Neurodevelopmental Syndrome that Expands the Phenotypic Spectrum of Condensinopathies.* Am J Hum Genet 2019;104(1):94–111. PMID **30609410**; PMC6323578; DOI 10.1016/j.ajhg.2018.11.017 — [PubMed](https://pubmed.ncbi.nlm.nih.gov/30609410/) (abstract/metadata via PubMed & Europe PMC E-utilities; full text was inaccessible).
- NCBI MedGen — Khan-Khan-Katsanis syndrome (3KS), UID 1682553 / C5193110: [https://www.ncbi.nlm.nih.gov/medgen/1682553](https://www.ncbi.nlm.nih.gov/medgen/1682553)
- NCBI Gene — NCAPG2 (Gene ID 54892), via E-utilities esummary.
- NCBI ClinVar — NCAPG2 variants, via E-utilities (344 records; subset reviewed).
- KEGG DISEASE H02707: [https://www.kegg.jp/entry/H02707](https://www.kegg.jp/entry/H02707)
- LOVD disease #06769 (3KS): [https://databases.lovd.nl/shared/diseases/06769](https://databases.lovd.nl/shared/diseases/06769) (not directly accessible)
- DrugMap DISLKX2S: [https://drugmap.idrblab.net/data/disease/details/DISLKX2S](https://drugmap.idrblab.net/data/disease/details/DISLKX2S)
- Condensin II biology: eLife 78984 [https://elifesciences.org/articles/78984](https://elifesciences.org/articles/78984); eLife 73348 (MCPH1–NCAPG2) [https://eprints.whiterose.ac.uk/id/eprint/221962/](https://eprints.whiterose.ac.uk/id/eprint/221962/); Reactome R-HSA-1638144 [https://reactome.org/content/detail/R-HSA-1638144](https://reactome.org/content/detail/R-HSA-1638144); condensin–mitochondria study PMC6899004 [https://pmc.ncbi.nlm.nih.gov/articles/PMC6899004](https://pmc.ncbi.nlm.nih.gov/articles/PMC6899004)
- ZFIN publication record ZDB-PUB-190105-10 (zebrafish *ncapg2* study): [https://zfin.org/ZDB-PUB-190105-10](https://zfin.org/ZDB-PUB-190105-10) (not directly accessible)
- Duke Scholars / repository record for the 2019 paper: [https://scholars.duke.edu/publication/1362865](https://scholars.duke.edu/publication/1362865)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618460` (1 mention)
- `Gene:54892` (1 mention), reported as "NCAPG2"

1 of 3 terms resolved to a current term; the rest could not be looked up either way.