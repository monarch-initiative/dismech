---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T16:41:27.936566'
end_time: '2026-12-29T16:46:37.128257'
duration_seconds: 309.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: REEP6-Related Retinopathy
  mondo_id: MONDO:1040066
  category: Mendelian
  causal_genes: REEP6
  omim_id: not recorded
  synonyms: retinitis pigmentosa 77; RP77; REEP6-associated retinopathy; REEP6-associated
    retinitis pigmentosa; REEP6-related retinitis pigmentosa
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
  web_search_requests: 10
  num_turns: 16
  total_cost_usd: 1.0836419449999999
  session_id: e7d0acdf-8e56-41f1-ba9d-c48b97385fd7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 58
  retrieval_calls: 56
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 5
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:27889058
  - PMC:PMC5142109
  - PMID:28475715
  quotes_not_checkable: 1
  relevance_assessed: 15
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** REEP6-Related Retinopathy
- **MONDO ID:** MONDO:1040066 (if available)
- **Causal gene(s):** REEP6
- **OMIM:** not recorded
- **Synonyms:** retinitis pigmentosa 77; RP77; REEP6-associated retinopathy; REEP6-associated retinitis pigmentosa; REEP6-related retinitis pigmentosa
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **REEP6-Related Retinopathy** covering all of the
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

I'm gathering sources on REEP6 retinopathy and have the main papers so far. Next I'm pulling the key abstract details and PMIDs.

# REEP6-Related Retinopathy (MONDO:1040066): Research Report

**How I scoped this:** This report covers MONDO:1040066 (REEP6-related retinopathy), the autosomal-recessive rod-cone dystrophy, or retinitis pigmentosa (RP), caused by biallelic variants in **REEP6** (HGNC:30078, "receptor accessory protein 6"). Most sources are human case series and mouse or zebrafish studies. I could not retrieve OMIM, Orphanet, ClinVar, gnomAD, ICD or MeSH records in this session, so those identifiers and data are marked as not retrieved. They are not filled in from memory.

**Source limits:**
- The PubMed pages returned a cookie wall. The PMIDs below come from PMC or PubMed-mirror records I did retrieve.
- Text in quotation marks is a short phrase taken from retrieved abstracts and full texts. The abstracts were not checked verbatim, so check the quotes against the abstracts before using them as evidence text.

---

## 1. Disease Information

**Overview.** REEP6-related retinopathy is a non-syndromic, autosomal-recessive RP.
- **Discovery:** Arno et al. (2016) found "biallelic mutations in REEP6 in seven individuals with autosomal-recessive RP from five unrelated families" ([PMID 27889058](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/); AJHG 99:1305–1315; DOI 10.1016/j.ajhg.2016.10.008).
- **Protein:** REEP6 belongs to the REEP/DP1/Yop1 family of ER-shaping proteins.
- **Tissue specificity:** Its retina-specific isoform, REEP6.1, is expressed in rod photoreceptors under the control of NRL ([PMID 24691551](https://pmc.ncbi.nlm.nih.gov/articles/PMC4103675/)).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:1040066 (REEP6-related retinopathy) | Confirmed via OLS4 |
| Parent concept | MONDO:0019200 (retinitis pigmentosa) | Confirmed via OLS4 |
| HGNC | HGNC:30078 (REEP6) | Confirmed via OLS4 |
| OMIM, Orphanet, ICD-10/11, MeSH | — | Not retrieved; OMIM is "not recorded" in the brief |

**Synonyms:** retinitis pigmentosa 77 (RP77); REEP6-associated retinopathy; REEP6-associated or REEP6-related retinitis pigmentosa. The gene's former symbol is C19orf32, according to the HGNC synonym list in OLS4.

**Nature of the evidence:** Everything comes from individual published patients (about 14 probands across 5 reports) plus experimental models. No registry or EHR-level datasets were found.

---

## 2. Etiology

**Cause:** The disease is monogenic. It is caused by biallelic germline loss-of-function variants in REEP6, either homozygous or compound heterozygous ([PMID 27889058](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/); [PMID 28369466](https://pmc.ncbi.nlm.nih.gov/articles/PMC5458339/); [PMID 31538292](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310602/); [PMID 33917198](https://pmc.ncbi.nlm.nih.gov/articles/PMC8068040/)).

**Genetic risk factors:**
- Consanguinity: several families were consanguineous (for example, the Han Chinese E75K family in PMID 28369466).
- A possible recurrent Chinese allele: Zhang et al. suggest c.268G>C "may be a recurrent causative variant in Chinese autosomal recessive retinitis pigmentosa patients" ([PMID 33917198](https://pmc.ncbi.nlm.nih.gov/articles/PMC8068040/)).

**Possible modifier:** One Chinese proband with a late, severe phenotype (homozygous c.268G>C) also carried NPHP4 c.3160C>T (p.R1054C). The authors suggested it might contribute (PMID 33917198). This is speculative and comes from a single patient.

**Environmental risk or protective factors and gene–environment interactions:** None have been reported. No CTD or GxE data were found.

---

## 3. Phenotypes

The findings below are pooled from Arno 2016 (n=7), Veleri 2017 (n=2), Lin 2019 (n=1) and Zhang 2021 (n=3). Frequencies are approximate and based on small numbers.

| Phenotype | HPO term | Characteristics / frequency | Source |
|---|---|---|---|
| Night blindness (first symptom) | HP:0000662 (Nyctalopia) | Essentially all patients. Onset from early childhood (about age 5) to the late 30s. | 27889058; 31538292; 33917198 |
| Rod-cone dystrophy pattern | HP:0000510 (Rod-cone dystrophy) | All patients; progressive | All |
| Peripheral field loss / tunnel vision | HP:0001133 (Constriction of peripheral visual field) | Common. Fields were under 10–30° in the Arno cohort; tunnel fields in Chinese probands; central islands in the African E75K patient. | 27889058; 28369466; 33917198 |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Variable. Ranged from 0.18 to 1.3 logMAR in the Arno cohort; late stages reached hand motions or light perception. | 27889058; 28369466; 33917198 |
| Bone-spicule pigment | HP:0007737 (Spicular pigmentation of the retina) | Most patients (absent in D-II:5 of the Arno cohort; one Chinese proband had RP sine pigmento) | 27889058; 33917198 |
| Attenuated retinal vessels | HP:0007843 (Attenuation of retinal blood vessels) | Frequent | 27889058; 31538292 |
| Cystoid macular edema | HP:0011505 (Cystoid macular edema) | About 4 of 13. Responded to topical carbonic anhydrase inhibitors in the Arno cohort. | 27889058; 31538292; 33917198 |
| Posterior subcapsular cataract | HP:0007787 (Posterior subcapsular cataract) | 4 of 7 in the Arno cohort | 27889058 |
| Optic disc pallor (waxy) | HP:0000543 (Optic disc pallor) | Reported in the Cameroonian patient | 31538292 |
| Abnormal ERG | HP:0000512 (Abnormal electroretinogram) | Rod responses extinguished or severely reduced; cone responses also reduced. Generalized dystrophy, undetectable in some patients by their 20s. | 27889058; 31538292 |
| Parafoveal hyperautofluorescent ring (FAF) | No HPO term retrieved | Common in the Arno cohort; NIR-AF shows an "avocado"-shaped ring | 27889058; 31538292 |

Other reported findings, for which I did not look up HPO terms: tiny temporal yellow dots (Lin 2019), bilateral macular holes and epiretinal membranes (one Chinese proband), and nummular pigment (3 Arno patients).

**Quality of life:** No disease-specific QoL data (EQ-5D, SF-36) were found. The functional effects follow from night blindness, progressive field constriction, and late loss of central vision.

---

## 4. Genetic and Molecular Information

**Gene:** REEP6, HGNC:30078. The former symbol C19orf32 points to chromosome 19, but I did not retrieve the exact cytoband or the NCBI Gene ID.

**Isoforms:**
- REEP6.1 includes exon 5, which adds 27 amino acids. It is rod-specific and NRL-dependent.
- REEP6.2 lacks exon 5 and is the canonical non-retinal isoform, for example in liver ([PMID 24691551](https://pmc.ncbi.nlm.nih.gov/articles/PMC4103675/)).

**Reported pathogenic variants** (germline; reference transcript NM_138393 unless noted):

| Variant | Protein | Type | Zygosity / ancestry | Source |
|---|---|---|---|---|
| c.404T>C + c.448delG | p.Leu135Pro + p.Ala150Profs*2 | Missense + frameshift | Compound heterozygous; Asian | 27889058 |
| c.557dup (REEP6.1-specific exon) | p.Val187Glyfs*13 | Retina-isoform frameshift | Homozygous; Sudanese | 27889058 |
| c.-5835_115+936delins (6.9 kb deletion with inverted insertion; REEP6 exon 1 plus PCSK4 exons 1–8) | Predicted null | Structural rearrangement | Homozygous; Turkish | 27889058 |
| c.383C>T | p.Pro128Leu | Missense | Homozygous; Iranian | 27889058 |
| c.279_280del | p.Leu94Valfs*86 | Frameshift | Homozygous; Asian Indian | 27889058 |
| c.223G>A | p.Glu75Lys | Missense | Homozygous; African and Han Chinese families | 28369466 |
| c.295G>A | p.Glu99Lys | Missense | Homozygous; Cameroonian | 31538292 |
| c.268G>C | p.Val90Leu | Missense; possibly recurrent in China | Homozygous or compound heterozygous; Chinese | 33917198 |
| c.468delC | p.Asn156Lysfs*14 | Frameshift | Compound heterozygous; Chinese | 33917198 |
| c.598+1G>C | — | Canonical splice donor | Compound heterozygous; Chinese | 33917198 |

**Classification:** Zhang et al. classified their three variants as likely pathogenic under ACMG/AMP criteria (PMID 33917198). I did not retrieve ClinVar or ClinGen classifications for the other variants.

**Allele frequencies:** Not retrieved from gnomAD in this session.

**Functional consequences: loss of function.**
- Missense variants destabilized the protein in cultured cells: "missense variants … destabilize the protein" ([PMID 27889058](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/)).
- In HEK293T cells, c.268G>C and c.468delC gave unstable proteins that formed intracellular inclusions (PMID 33917198).
- The c.557dup frameshift affects only REEP6.1. Combined with the exon-5 deletion mouse (PMID 34104971), this shows that losing the retinal isoform alone is enough to cause disease.

**Not reported:** modifier genes (beyond the speculative NPHP4 case above), epigenetic changes, somatic variants, and chromosomal abnormalities other than the single 6.9 kb rearrangement.

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors have been reported. This is not applicable for a Mendelian loss-of-function disease.

---

## 6. Mechanism / Pathophysiology

**Causal chain:**

1. **Biallelic REEP6 loss-of-function variants** (frameshift, unstable missense, splice, or structural) lead to **absent or unstable REEP6.1 protein in rods**. This step is shown in cells (PMID 27889058, 33917198) and in mice (PMID 28475715, 34104971).
2. **Loss of REEP6.1** leads to **disordered ER architecture in the rod inner segment.** The KO mice had an enlarged distal ER and more mitochondria per rod. REEP6 normally sits in the ER, sometimes at ER–mitochondria contacts ([PMID 28475715](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808736/)). A 2026 preprint also reports altered ER and Golgi morphology.
3. **ER and Golgi dysfunction branches into several effects:**
   - **3a. Defective trafficking or stability of selected outer-segment membrane proteins.** Retinal guanylate cyclases GC1 and GC2 were "undetectable in the OS" at P20 and PDE6 was mislocalized, while rhodopsin, ROM1 and PRPH2 trafficked normally (PMID 28475715).
     - **Caveat:** An independent KO found guanylate cyclases reduced by only about a third, with normal PDE6 trafficking (bioRxiv 10.1101/2025.03.02.641069, v3 posted 2026; not peer-reviewed).
   - **3b. Impaired clathrin-coated vesicle trafficking.** REEP6 "is detected in a subset of Clathrin-coated vesicles and interacts with the t-SNARE, Syntaxin3" ([PMID 28369466](https://pmc.ncbi.nlm.nih.gov/articles/PMC5458339/)). Vacuole-like structures build up at the apical inner segment.
   - **3c. ER stress / unfolded protein response:** CHOP rises and caspase-12 is activated (PMID 28475715).
4. **Reduced phototransduction machinery** (fewer guanylate cyclases leading to disturbed cGMP homeostasis, which is inferred; plus lower rhodopsin and GRK1 in the preprint) leads to **early rod dysfunction**. Scotopic ERG a- and b-waves are reduced from P20, before cell loss in mice (PMID 28475715). In another KO line, rod dysfunction appears "as early as one month of age" (PMID 28369466).
5. **ER stress** leads to **rod apoptosis**: "ER stress … preceded apoptosis" (PMID 28475715). Inflammatory transcriptional activation has also been reported (preprint).
6. **Progressive rod loss** (in mice, about 40% of outer nuclear layer (ONL) rows remain at 4 months) leads to **secondary cone degeneration**. In humans this is inferred from the rod-cone ERG pattern. It results in nyctalopia, then field constriction, then loss of central vision, with bone-spicule pigment migration.

**Upstream determinant:** NRL drives REEP6.1 expression through an intron-1 enhancer, which explains why the disease is restricted to rods (PMID 24691551).

**Suggested GO terms:** GO:0071786 (endoplasmic reticulum tubular network organization); GO:0034976 (response to endoplasmic reticulum stress); GO:0001895 (retina homeostasis); GO:0005789 (endoplasmic reticulum membrane); GO:0001917 (photoreceptor inner segment).

**Cell type:** CL:0000604 (retinal rod cell).

**Not reported:** immune-driven mechanisms beyond the preprint's inflammation signature, metabolomics, and single-cell or spatial data. The preprint includes bulk retinal RNA-seq showing reduced phototransduction transcripts.

---

## 7. Anatomical Structures Affected

- **Organ:** the eye, specifically UBERON:0000966 (retina). It is bilateral and symmetric in all reported cases. There is no systemic involvement; the disease is non-syndromic.
- **Tissue and layers:** UBERON:0001789 (outer nuclear layer of retina), which thins progressively. On OCT the outer retina atrophies while the central ellipsoid zone is preserved until late. Mouse studies also localize REEP6 to UBERON:0001790 (outer plexiform layer of retina).
- **Cells:** CL:0000604 (retinal rod cell) are affected first; cones are affected secondarily.
- **Subcellular:**
  - GO:0005789 (endoplasmic reticulum membrane)
  - GO:0001917 (photoreceptor inner segment)
  - ER–mitochondria contact sites (PMID 28475715)
- **Secondary eye findings:** the lens (posterior subcapsular cataract), the macula (cystoid macular edema, holes) and the optic disc (pallor).

---

## 8. Temporal Development

- **Onset:** insidious, with night blindness first.
  - Reported diagnosis ages run from 5 to 20 years in the Arno cohort ([PMID 27889058](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/)).
  - Symptoms began at age 8–9 in the African E75K patient and around 18 in the Cameroonian patient.
  - Onset was later (21–39 years) in the Chinese probands with c.268G>C (PMID 33917198). This hints at a genotype effect, with a milder allele, but the numbers are too small to be sure.
- **Progression:** chronic, lifelong and progressive.
  - Night blindness leads to field constriction and then loss of acuity.
  - ERGs became severely reduced or undetectable in some patients by their 20s.
  - In the African E75K patient, acuity fell from 20/400 and 20/40 at 52 to 20/400 and hand motions at 73 (PMID 28369466).
- **Remission:** none.
- **Critical period:** Not defined in humans. In mice, dysfunction comes before cell loss (P20 to 2 months), which suggests a treatment window before the photoreceptors are lost (inferred).

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** appears complete for biallelic genotypes. No formal estimates exist.
- **Expressivity:** variable in onset and severity.
- **Not reported:** anticipation and germline mosaicism.
- **Consanguinity:** present in several families.
- **Ancestries reported:** South and East Asian, Sudanese, Turkish, Iranian, Asian Indian, African/African-American, Han Chinese and Cameroonian. The disease occurs worldwide.
- **Possible founder or recurrent alleles:** c.268G>C in Chinese patients; E75K in two unrelated families of different ancestry.
- **Variant count:** "ten causative variants" had been reported by 2021 (PMID 33917198).
- **Not available:** prevalence, incidence and carrier frequency. No Orphanet or gnomAD data were retrieved. It is clearly an ultra-rare cause of RP, with about 14 published probands.
- **Sex ratio:** All 7 Arno probands were male. Across the reported cases there is no clear sex bias, as expected for autosomal-recessive inheritance.

---

## 10. Diagnostics

**Clinical and functional tests:**
- **Full-field ERG:** a rod-cone pattern, with rod responses extinguished early.
- **SD-OCT:** outer retinal and ellipsoid-zone loss with central sparing; cystoid macular edema; hyperreflective foci.
- **FAF:**
  - Short-wavelength FAF shows a parafoveal hyperautofluorescent ring (Arno 2016) or a hypoautofluorescent perifoveal ring (Lin 2019).
  - Near-infrared FAF shows an elliptical "avocado" ring, which Lin et al. proposed as a possible sign of REEP6 disease ([PMID 31538292](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310602/)).
- **Other:** visual fields and fundus photography.

**Genetic testing:**
- Variants have been found by whole-exome sequencing (PMID 28369466, 31538292), targeted NGS panels (PMID 33917198) and whole-genome sequencing (Arno 2016, UK Inherited Retinal Disease Consortium).
- WGS or CNV-aware analysis is useful: one causal allele was a 6.9 kb rearrangement that exome sequencing could miss ([PMID 27889058](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/)).
- Panels must include the retina-specific exon 5, since c.557dup lies in the REEP6.1 exon.
- Not relevant here: karyotype, FISH, mtDNA testing and repeat-expansion testing.

**Biomarkers and omics:** none clinically established.

**Differential diagnosis:** other non-syndromic autosomal-recessive RP genes, syndromic RP, and X-linked or autosomal-dominant RP. These are told apart mainly by molecular testing and family pedigree. I did not retrieve formal criteria.

**Screening:** cascade carrier testing of relatives and siblings once familial variants are known. There is no newborn screening.

---

## 11. Outcome / Prognosis

- **Survival:** No effect on survival or life expectancy has been reported; the disease is limited to the eye.
- **Long-term outcome:**
  - Severe visual disability: hand motions or light perception in some patients in their 40s to 70s (PMID 28369466, 33917198).
  - Some patients keep useful central acuity into middle age; for example, 0.6/0.4 decimal at age 51 (PMID 33917198).
- **Complications:** cataract, cystoid macular edema, macular hole and epiretinal membrane.
- **Recovery:** none expected.
- **Prognostic factors:** Genotype may matter: c.268G>C was linked to later onset, but this rests on n=3.
- **Not available:** validated biomarkers and QoL data.

---

## 12. Treatment

- **No disease-modifying therapy exists.**
- **Supportive care:**
  - Topical carbonic anhydrase inhibitors for cystoid macular edema; patients improved in the Arno cohort. NCIT:C29577 (Carbonic Anhydrase Inhibitor).
  - Cataract surgery (2 Arno patients). No NCIT term was found.
  - Low-vision rehabilitation and genetic counseling, NCIT:C15240 (Genetic Counseling).
- **Gene therapy (preclinical):** In Reep6-knockout mice, overexpressing Reep6.1, but not Reep6.2, rescued rod degeneration (Liang et al., "Transcript isoforms of Reep6 have distinct functions in the retina," Hum Mol Genet 2021, DOI 10.1093/hmg/ddab157, [PMID 34104971](https://www.pubmed.gov/34104971/); [BCM record](https://www.hgsc.bcm.edu/biblio/transcript-isoforms-reep6-have-distinct-functions-retina)). This supports isoform-specific gene augmentation.
- **Clinical trials:** No REEP6-specific trials were found. The Foundation Fighting Blindness "Universal Rare Gene Study" natural-history protocol (NCT05589714) exists, but I could not confirm that REEP6 is on its gene list because the PDF could not be read.
- **Not applicable or no data:** pharmacogenomics, cell therapy, RNA therapy and immunotherapy for this gene.

---

## 13. Prevention

- **Primary prevention:** none apart from reproductive options: genetic counseling, carrier testing of partners in consanguineous families, prenatal diagnosis or PGT once familial variants are known.
- **Secondary prevention:** early molecular diagnosis in symptomatic siblings.
- **Tertiary prevention:** monitoring and treating cystoid macular edema and cataract.
- **Not applicable:** vaccines, public-health measures and environmental interventions.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** No REEP6 disease was found in animals; OMIA was not searched successfully.
- **Conservation:** The gene is conserved in mouse (NCBITaxon:10090, Mus musculus) and zebrafish (NCBITaxon:7955, Danio rerio). Mouse Reep6.1 is rod-specific and NRL-regulated, like the human gene (PMID 24691551).
- **Ortholog IDs:** I did not retrieve NCBI Gene IDs for the orthologs.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Description | Phenotype / recapitulation | Source |
|---|---|---|---|
| Reep6 p.Leu135Pro knock-in mouse | Carries a patient missense variant | Progressive photoreceptor degeneration and rod dysfunction | [PMID 27889058](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/) |
| Reep6⁻/⁻ mouse (CRISPR 1-bp insertion in exon 4; C57BL/6J) | Viable and fertile | Scotopic ERG reduced from P20; ONL thinning from P20, about 40% of rows left at 4 months; GC1/GC2 lost from OS; PDE6 mislocalized; CHOP and caspase-12 up; ER expansion; more mitochondria | [PMID 28475715](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808736/) |
| Reep6⁻/⁻ mouse (Swaroop lab) | Knockout | Rod dysfunction by 1 month; inner-segment vacuoles; reduced phototransduction proteins; links to clathrin-coated vesicles and STX3 | [PMID 28369466](https://pmc.ncbi.nlm.nih.gov/articles/PMC5458339/) |
| Reep6^E5/E5 (REEP6.1-specific) mouse | Exon 5 deleted | Rod degeneration comparable to the full KO; Reep6.1 (not Reep6.2) rescues the KO | PMID 34104971 |
| Independent Reep6 KO (Zou et al.) | Knockout | Progressive degeneration; guanylate cyclases only about 30% reduced; normal PDE6 trafficking; ER and Golgi changes; inflammation on RNA-seq | bioRxiv 10.1101/2025.03.02.641069 (preprint) |
| Mouse in vivo shRNA knockdown | Electroporation at P0 | Fewer transfected cells, thinner ONL | PMID 24691551 |
| Zebrafish morphants (translation- and splice-blocking MOs) | Transient knockdown | At 72 hpf, "severely compromised eye development," disrupted retinal lamination | PMID 24691551 |
| Human iPSC-derived 3D optic cups | In vitro | Express REEP6.1; used to show the isoform's relevance | PMID 27889058 |

**Limitations:**
- Mouse degeneration is much faster than in humans: weeks to months, versus decades.
- Labs disagree on the guanylate cyclase and PDE6 findings.
- Mice do not model human macular features such as CME and cataract, nor late cone loss in detail.
- Zebrafish morpholino results may include off-target developmental effects.

**Resources:** MGI and IMPC entries were not retrieved.

---

## Sources
- Arno et al. 2016, AJHG (PMID 27889058): https://pmc.ncbi.nlm.nih.gov/articles/PMC5142109/
- Veleri et al. 2017, HMG (PMID 28369466): https://pmc.ncbi.nlm.nih.gov/articles/PMC5458339/
- Agrawal et al. 2017, HMG (PMID 28475715): https://pmc.ncbi.nlm.nih.gov/articles/PMC5808736/
- Hao et al. 2014, HMG (PMID 24691551): https://pmc.ncbi.nlm.nih.gov/articles/PMC4103675/
- Lin et al. 2019/2020, Doc Ophthalmol (PMID 31538292): https://pmc.ncbi.nlm.nih.gov/articles/PMC7310602/
- Zhang et al. 2021, Genes (PMID 33917198): https://pmc.ncbi.nlm.nih.gov/articles/PMC8068040/
- Liang et al. 2021, HMG (PMID 34104971): https://www.pubmed.gov/34104971/ ; https://www.hgsc.bcm.edu/biblio/transcript-isoforms-reep6-have-distinct-functions-retina
- Zou et al., bioRxiv preprint: https://www.biorxiv.org/content/10.1101/2025.03.02.641069
- FFB Universal Rare Gene Study protocol (NCT05589714): https://cdn.clinicaltrials.gov/large-docs/14/NCT05589714/Prot_002.pdf
- Ontology IDs checked via the EBI OLS4 API: https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 15 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:27889058`: "biallelic mutations in REEP6 in seven individuals with autosomal-recessive RP from five unrelated families"
  - closest text in source: "Here we report the identification of biallelic mutations in Receptor Expression Enhancer Protein 6 (REEP6) in seven individuals with autosomal-recessive RP from five unrelated families"
- `PMC:PMC5142109`: "biallelic mutations in REEP6 in seven individuals with autosomal-recessive RP from five unrelated families"
  - closest text in source: "Here we report the identification of biallelic mutations in Receptor Expression Enhancer Protein 6 (REEP6) in seven individuals with autosomal-recessive RP from five unrelated families"
- `PMID:27889058`: "missense variants … destabilize the protein"
  - closest text in source: "Expression of the two missense variants (c.383C>T [p.Pro128Leu] and c.404T>C [p.Leu135Pro]) and the REEP6.1 frameshift mutant in cultured cells suggest that these changes destabilize the protein"
- `PMC:PMC5142109`: "missense variants … destabilize the protein"
  - closest text in source: "Expression of the two missense variants (c.383C>T [p.Pro128Leu] and c.404T>C [p.Leu135Pro]) and the REEP6.1 frameshift mutant in cultured cells suggest that these changes destabilize the protein"
- `PMID:28475715`: "ER stress … preceded apoptosis"
  - closest text in source: "We also observed the induction of ER stress, which preceded apoptosis in Reep6 KO mice"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2016.10.008`: "biallelic mutations in REEP6 in seven individuals with autosomal-recessive RP from five unrelated families"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

26 of 27 terms resolved to a current term; the rest could not be looked up either way.