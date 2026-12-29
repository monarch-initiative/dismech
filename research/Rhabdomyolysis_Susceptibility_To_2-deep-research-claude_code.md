---
provider: claude_code
cached: false
start_time: '2026-12-12T18:45:17.197533'
end_time: '2026-12-12T18:49:25.395724'
duration_seconds: 248.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Rhabdomyolysis Susceptibility To 2
  mondo_id: MONDO:0980721
  category: Mendelian
  causal_genes: ATP2A2
  omim_id: OMIM:621236
  synonyms: RHABDO2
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
  web_search_requests: 4
  num_turns: 11
  total_cost_usd: 0.728761305
  session_id: 2ea82b6c-dfe9-4c01-acea-6cee0527a999
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 72
  retrieval_calls: 70
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 2
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39970126
  relevance_assessed: 4
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 34
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0003236
    reported_labels:
    - Elevated circulating creatine kinase activity
    - High CK between episodes in some
    ontology_label: Elevated circulating creatine kinase activity
  - term_id: NCIT:C28009
    reported_labels:
    - Hydration"; this term defines the chemical process, so use with caution
    ontology_label: Hydration
  not_configured: 1
  not_configured_terms:
  - MGI:2158235
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Rhabdomyolysis Susceptibility To 2
- **MONDO ID:** MONDO:0980721 (if available)
- **Causal gene(s):** ATP2A2
- **OMIM:** OMIM:621236
- **Synonyms:** RHABDO2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Rhabdomyolysis Susceptibility To 2** covering all of the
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

I'm checking the remaining sources: a related recessive ATP2A2 myopathy paper, the gene identifiers and the ontology terms.

# Rhabdomyolysis Susceptibility to 2 (RHABDO2; ATP2A2-related autosomal dominant recurrent rhabdomyolysis): research report

**How I read the request:** This report covers MONDO:0980721 (rhabdomyolysis, susceptibility to, 2), OMIM #621236. **The causal gene is *ATP2A2*** (HGNC:812; Entrez Gene 488; 12q24.11; OMIM *108740; UniProt P16615). It encodes SERCA2, the calcium pump of the sarcoplasmic and endoplasmic reticulum. The HGNC values come from https://rest.genenames.org/fetch/symbol/ATP2A2, and the MONDO label was confirmed through EBI OLS4.

**Main limitation:** Almost all of the evidence comes from one primary paper:

- Malaichamy S, …, Barić I, Lochmüller H. "Dominant rhabdomyolysis linked to a recurrent ATP2A2 variant reducing SERCA2 function in muscle." *Brain* 2025;148(8):2869–2882. **PMID 39970126**, doi:10.1093/brain/awaf067, PMC12316008 (https://pmc.ncbi.nlm.nih.gov/articles/PMC12316008/).

The full text was only partly retrieved because the page was cut off at about 40,000 characters. Items below marked **[summary]** come from an automated summary of the Results and Table 1 and should be checked against the paper.

Several sources could not be accessed (HTTP 403): the OMIM page (https://omim.org/entry/621236), PanelApp Australia, and medRxiv. I did not retrieve Orphanet, ICD or MeSH codes, ClinVar, or gnomAD records.

---

## 1. Disease information

**Overview.** RHABDO2 is an autosomal dominant tendency to repeated episodes of acute rhabdomyolysis.

- **Cause:** a recurrent heterozygous *ATP2A2* missense variant, c.1583G>A, p.(Arg528Gln).
- **Main trigger:** fever or infection.
- **Episode features:** myalgia, myoglobinuria and very high creatine kinase (CK). Episodes are sometimes complicated by acute kidney injury.

The authors write that they "propose a novel association between this heterozygous ATP2A2 variant and autosomal dominant recurrent rhabdomyolysis" (PMID 39970126).

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0980721 (rhabdomyolysis, susceptibility to, 2) | Confirmed through OLS4 |
| OMIM | #621236, "RHABDOMYOLYSIS, SUSCEPTIBILITY TO, 2; RHABDO2" | Entry title seen in search results; page not accessible |
| Orphanet | Not found | No specific entry retrieved |
| ICD-10/11 | Not retrieved | Would only map to general rhabdomyolysis codes |
| MeSH | Not retrieved | Would only map to general "Rhabdomyolysis" |

**Synonyms:** RHABDO2; ATP2A2-related dominant rhabdomyolysis. Genomics England PanelApp lists the phenotype as "Dominant rhabdomyolysis."

**Source of the information:** Aggregated case-level data from three multigenerational families, plus database curation. There are no EHR or registry data.

**Curation status**

- **Genomics England PanelApp**, "Rhabdomyolysis and metabolic muscle disorders" panel 66 (https://panelapp.genomicsengland.co.uk/panels/66/gene/ATP2A2/):
  - Rated **Green (high evidence)**, MONOALLELIC.
  - The fetched page dates the Amber→Green change to 11 Mar 2026, "following NHS Genomic Medicine Service approval." A search-result snippet dated it to February 2025; the fetched page is used here.
  - The only publication cited is PMID 39970126.
- **PanelApp Australia**, panel 3084: rated Amber with the note "Association established for this variant only." This comes from a search snippet only; the page returned 403.

## 2. Etiology

**Causal factor**

- Germline heterozygous *ATP2A2* c.1583G>A, p.(Arg528Gln).
- It is a missense change in the cytoplasmic nucleotide-binding (N) domain of SERCA2.
- It reduces how fast SERCA pumps Ca²⁺ back into the sarcoplasmic reticulum (SR) (PMID 39970126).

**Genetic risk factors**

- p.R528Q is the only reported variant.
- No other *ATP2A2* variants have been linked to rhabdomyolysis.
- No modifier genes have been identified.

**Environmental triggers / risk factors**

- **Fever or infection:** the trigger in all affected individuals [summary].
- **Exercise:** reported in 3 individuals [summary].
- The authors contrast this with RYR1-related rhabdomyolysis, where exertion is the more common trigger.

**Protective factors**

- None have been established.
- Family 3 reported taking maximum-dose acetaminophen during infections. The authors suggest testing pre-emptive control of high body temperature [summary]. This is anecdotal and not proven.

**Gene–environment interaction**

- The disease is essentially a gene × trigger condition: carriers are well between episodes, and fever or infection (and less often exercise) sets off an attack.
- The authors' proposed model is that "SR Ca²⁺ reuptake" is impaired and "cytosolic Ca²⁺ overload follow[s] a trigger" (PMID 39970126, abstract paraphrase).
- The model is inferred. There is no direct experimental test of the fever interaction.

## 3. Phenotypes

Frequencies are from the paper's Table 1 [summary]: 16 affected individuals plus 1 asymptomatic carrier. Totals are reported inconsistently in the paper (14, 15, 16/17 or 19 affected, depending on the section).

| Phenotype | HPO | Frequency / details | Type |
|---|---|---|---|
| Rhabdomyolysis, recurrent | HP:0003201 (Rhabdomyolysis); HP:0025303 (Episodic) | 16/16 | Sign |
| Myalgia | HP:0003326 (Myalgia) | 16/16 | Symptom |
| Myoglobinuria | HP:0002913 (Myoglobinuria) | 15/16 | Lab/sign |
| High CK during episodes | HP:0003236 (Elevated circulating creatine kinase activity) | Range 450–100,000 U/L, median 38,000 (13 values) | Lab |
| High CK between episodes in some | HP:0003236 | 315–1,500 U/L in 3 individuals in Family 1; normal in 2 individuals in Family 3 | Lab |
| Muscle weakness | HP:0001324 (Muscle weakness); HP:0003701 (Proximal muscle weakness) | 13 documented; proximal plus distal in Family 1, proximal only in Family 3 | Sign |
| Acute kidney injury | HP:0001919 (Acute kidney injury) | Renal insufficiency 8/13 with known status; dialysis in 2 | Complication |
| Fever as trigger | HP:0001945 (Fever) | All affected | Trigger |
| Exercise-related symptoms | HP:0003738 (Exercise-induced myalgia) | Exercise trigger in 3 | Symptom |
| Calf hypertrophy | HP:0008981 (Calf muscle hypertrophy) | 3 (Family 2) | Sign |
| Biopsy: type 1 fibre predominance / fibre-type uniformity | HP:0003803 (Type 1 muscle fiber predominance) | Index biopsy, individual F3P1 | Histology |
| Biopsy: core-like structures | HP:0030230 (Central core regions in muscle fibers) | F3P1 | Histology |
| Biopsy: Z-band streaming | HP:0020203 (Z-band streaming) | F3P1 (electron microscopy) | Ultrastructure |
| Biopsy: internal nuclei | HP:0031237 (Internally nucleated skeletal muscle fibers) | F3P1 | Histology |

Key abstract quote: biopsy showed "mild myopathic changes with fibre type uniformity, core-like structures and Z-band streaming" (PMID 39970126).

**Onset, severity and course**

- **Onset:** first episode at 3–60 years (median 10) [summary]. HP:0011463 (Childhood onset) fits most cases.
- **Severity:** variable, from mild CK rises to episodes needing dialysis.
- **Course:** episodic, with a normal or near-normal state between attacks.
- **Other organs:** no heart involvement or Darier-type skin features were reported.

**Quality of life:** No formal measures (SF-36, EQ-5D) have been reported. Effects come from 12 documented hospital admissions, the dialysis episodes, and having to avoid triggers.

## 4. Genetic and molecular information

**Gene**

- *ATP2A2*, HGNC:812, OMIM 108740, 12q24.11.
- Two main protein forms:
  - SERCA2a: heart and slow-twitch skeletal muscle.
  - SERCA2b: found in most tissues.

**The variant**

| Feature | Value |
|---|---|
| Nomenclature | c.1583G>A, p.(Arg528Gln) |
| Genomic position | chr12:110777348G>A (genome build not stated [summary]) |
| Reference transcript | Not stated in the text retrieved |
| Variant type | Missense, germline, heterozygous |
| Location in protein | Cytoplasmic N-domain |
| gnomAD | Absent from v4 [summary] |
| In silico predictions | Damaging across tools (Supplementary Table 3; not retrieved) |
| Constrained coding region score | 98.22 [summary] |
| ACMG classification | Not stated in the paper; no ClinVar record retrieved |
| Segregation | 3 unrelated families (Croatia, Hungary, Netherlands); Family 1 LOD 2.4 from 8 dominant segregations [summary] |
| Founder analysis | No shared haplotype, so the variant arose independently, i.e. recurrent [summary; also stated on PanelApp] |

**Functional consequence**

- The protein is made at normal levels but works poorly. "Western blotting revealed no reduction of SERCA2 protein abundance," which argues against haploinsufficiency (search-result abstract text).
- Structural modelling predicts loss of salt bridges between Arg528 and Glu412/Asp567 [summary].
- Whether the effect is dominant-negative or simply reduced function in heterozygotes has not been settled.

**Same gene, different diseases (allelic disorders)**

- Heterozygous loss-of-function *ATP2A2* variants cause Darier–White disease and acrokeratosis verruciformis.
- A homozygous variant, c.1117G>A p.(Glu373Lys), causes an adult-onset vacuolar myopathy restricted to type I fibres in four siblings. This is from a medRxiv preprint, doi:10.1101/2024.05.14.24307284 (https://medrxiv.org/content/10.1101/2024.05.14.24307284.full.pdf), with a later version in a UWA repository (https://research-repository.uwa.edu.au/en/publications/a-homozygous-atp2a2-variant-alters-sarcoendoplasmic-reticulum-cas/). No journal PMID was retrieved.

**Not applicable or no data:** modifier genes, epigenetic changes, chromosomal abnormalities, somatic origin.

## 5. Environmental information

- **Triggers:** fever or infection (main); strenuous exercise (minor).
- **Infectious agents:** no specific pathogen has been identified; the trigger appears to be the fever itself.
- **Toxins and drugs:** no data. Whether anaesthetic (malignant-hyperthermia-type) triggers apply is unknown and was not reported.

## 6. Mechanism and pathophysiology

**Causal chain** (step 1 is demonstrated; later steps are partly inferred)

1. Heterozygous *ATP2A2* c.1583G>A **leads to** p.R528Q in the SERCA2 N-domain. Modelling predicts this disrupts salt bridges. *(Computational.)*
2. The altered SERCA2a **results in** slower Ca²⁺ pumping into the SR, with normal amounts of protein. *(Shown in vitro in patient myotubes.)*
   - Time to peak: 2.24 vs 1.23 s.
   - Decay time constant: 5.02 vs 2.03 s.
   - Both differences significant [summary].
   - Abstract: Ca²⁺ reuptake "was significantly slower in myotubes derived from patient fibroblasts."
3. Because SERCA2a is mainly in slow-twitch (type I) fibres, **slow fibres are expected to have a reduced Ca²⁺-buffering reserve**. *(Inferred.)*
4. A trigger such as fever, infection or exercise increases Ca²⁺ cycling and energy demand, which **results in cytosolic Ca²⁺ overload**. *(Proposed in the abstract; not tested directly.)*
5. Ca²⁺ overload **leads to** muscle fibre breakdown (rhabdomyolysis). *(Inferred by analogy with general rhabdomyolysis biology.)*
   - **Branch A:** release of CK and myoglobin, which **results in** high blood CK and myoglobinuria.
   - **Branch B:** myoglobin passing through the kidneys **leads to** acute kidney injury in some patients, sometimes needing dialysis.
6. Repeated injury **may lead to** chronic myopathic changes: cores, Z-band streaming, internal nuclei, type I predominance or fibre-type uniformity, and reduced SERCA1 and calsequestrin-1 (proteomics: SERCA1 fold change 0.19) [summary]. *(Correlative; the authors note other possible explanations for the shift towards slow fibres.)*

**Supporting animal evidence**

- Zebrafish *atp2a2a* knockdown (morphants) shows "morphological and functional muscle abnormalities."
- "Co-injection of wild-type human SERCA2a mRNA, but not variant SERCA2a mRNA, resulted in complete rescue of the phenotype" (PMID 39970126).

**Suggested ontology terms**

- **GO, biological process:**
  - GO:1990036 (calcium ion import into sarcoplasmic reticulum)
  - GO:0070296 (sarcoplasmic reticulum calcium ion transport)
  - GO:0006874 (intracellular calcium ion homeostasis)
  - GO:0090076 (relaxation of skeletal muscle)
  - GO:0014819 (regulation of skeletal muscle contraction)
- **GO, molecular function:** GO:0005388 (P-type calcium transporter activity)
- **CL:**
  - CL:0000189 (slow muscle cell)
  - CL:0002211 (type I muscle cell)
  - CL:0008002 (skeletal muscle fiber)
  - Experimental cell types: CL:0002372 (myotube), CL:0000057 (fibroblast)
- **CHEBI:** CHEBI:29108 (calcium(2+)), CHEBI:7044 (myoglobin)

**Omics:** Proteomics of one biopsy (DIA-LC-MS/MS) found 84 of 1,350 proteins changed (59 up, 25 down) [summary]. No transcriptomic, single-cell or metabolomic data exist.

## 7. Anatomical structures affected

- **Primary:** UBERON:0001134 (skeletal muscle tissue), mainly slow-twitch fibres (CL:0002211, type I muscle cell). MRI in one patient showed oedema and fatty infiltration of UBERON:0001388 (gastrocnemius).
- **Secondary:** UBERON:0002113 (kidney), through myoglobin-related acute kidney injury.
- **Not reported to be involved:** UBERON:0000948 (heart) and UBERON:0002097 (skin of body), even though SERCA2 is expressed there.
- **Subcellular:** GO:0033017 (sarcoplasmic reticulum membrane), GO:0005789 (endoplasmic reticulum membrane). Small SERCA2-positive deposits in the cytoplasm and small vacuoles were seen in F3P1 [summary].
- **Distribution:** both sides; proximal muscles more than distal.

## 8. Temporal development

- **Onset:** acute episodes, first at 3–60 years (median 10).
- **Course:** recurrent and episodic. Some patients show mild chronic myopathy and persistently raised CK [summary].
- **Penetrance over time:** one young carrier with no symptoms at first testing later developed episodes [summary].
- **Recovery:** episodes resolve spontaneously or with treatment.
- **Natural history:** no staging and no long-term natural-history studies.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance), across three generations.
- **Penetrance:** incomplete or age-dependent; not formally estimated. One asymptomatic carrier (age 6) was noted on PanelApp.
- **Expressivity:** variable.
- **Mechanisms not reported:** anticipation, mosaicism, consanguinity.
- **Founder effect:** none. The variant is recurrent on different haplotypes.
- **Families reported:** three European families (Croatia, Hungary, Netherlands).
- **Sex:** 10 males and 6 females affected [summary].
- **Prevalence and incidence:** unknown. The variant is absent from gnomAD v4, so carrier frequency is extremely low.

## 10. Diagnostics

**Laboratory and imaging**

- Serum CK during and between episodes.
- Urine myoglobin.
- Kidney function tests.
- Muscle MRI: oedema or fat in the calves.
- EMG: normal in 2 patients tested.

**Biopsy**

- Mild myopathic changes, type I predominance or fibre-type uniformity, core-like areas and Z-band streaming.
- SERCA2 levels are normal on Western blot, so a normal blot does not rule out the disease.

**Genetic testing**

- Testing uses WES or WGS, or a rhabdomyolysis / metabolic myopathy panel. *ATP2A2* is on the Genomics England panel 66 and the Australian panel 3084.
- The variant was found by WGS in Family 1 and WES in Families 2 and 3, analysed through RD-Connect GPAP.
- Targeted testing for c.1583G>A is suitable for at-risk relatives.

**Differential diagnosis**

- RYR1-related rhabdomyolysis or malignant hyperthermia susceptibility (more often triggered by exertion).
- *ATP2A1* Brody disease (recessive; exercise-induced delayed relaxation of fast fibres).
- *LPIN1* deficiency (fever-triggered, mostly in childhood).
- Fatty-acid oxidation defects (for example CPT2 deficiency, also fever- or exercise-triggered).
- Recessive *ATP2A2* vacuolar myopathy.

*LPIN1* and CPT2 are standard differential diagnoses that I did not source in this session.

**Formal criteria and screening:** none exist.

## 11. Outcome and prognosis

- **Mortality:** no deaths from the disease were reported. Three individuals in Family 3 had died (at ages 49, 62 and 75) but no causes were given [summary].
- **Morbidity:**
  - Acute kidney injury in about 8 of 13 with known status; dialysis in 2.
  - Repeated hospital admissions.
  - Possible chronic mild myopathy.
- **Prognostic factors:** unknown.

## 12. Treatment

No specific therapy has been studied. Management is based on standard rhabdomyolysis care and expert suggestion [summary]:

| Approach | Details | NCIT |
|---|---|---|
| Fluids | Aggressive IV fluids during episodes | NCIT:C28009 ("Hydration"; this term defines the chemical process, so use with caution) |
| Dialysis | Renal replacement therapy for acute kidney injury | NCIT:C15248 (Hemodialysis) |
| Fever control | Antipyretics and active cooling. Families used acetaminophen during infections; the authors suggest testing pre-emptive control of high temperature. | NCIT:C198 (Acetaminophen); CHEBI:46195 (paracetamol) |
| Dantrolene | Not mentioned. Use would be speculative, by analogy with RYR1 disease. | NCIT:C61697 (Dantrolene); CHEBI:4317 (dantrolene) |
| Genetic counselling | Recommended for families | NCIT:C15240 (Genetic Counseling) |

- **Clinical trials, gene/RNA therapies, pharmacogenomics:** none.
- **Possible research direction:** SERCA activators are a theoretical option but untested; this is not a sourced claim.

## 13. Prevention

- **Primary:** none.
- **Secondary:**
  - Cascade testing of relatives for c.1583G>A.
  - Early CK and urine checks when a known carrier develops fever.
- **Tertiary:**
  - Prompt fever control and active cooling.
  - Avoiding strenuous or unusually long exercise.
  - Keeping well hydrated during illness [summary].
- **Counselling:** each child of a carrier has a 50% chance of inheriting the variant. Prenatal testing or PGT is technically possible but has not been reported.
- **Vaccination:** reducing infections (for example through vaccination) is a logical way to avoid triggers, but there is no evidence for it.

## 14. Other species / natural disease

- No naturally occurring animal disease linked to *ATP2A2* rhabdomyolysis was found (OMIA not searched).
- *ATP2A2* is highly conserved. Zebrafish have two paralogs (*atp2a2a*, *atp2a2b*); the ZFIN gene ID could not be retrieved (404).
- No zoonotic relevance.

## 15. Model organisms

**Zebrafish (NCBITaxon:7955, Danio rerio)** (PMID 39970126)

- **Model:** *atp2a2a* morpholino knockdown in a Gal4:s1020t;UAS:ChR2(H134)-mCherry line.
- **Phenotype [summary]:**
  - Shorter body and smaller trunk muscle.
  - Survival at 6 days post-fertilisation: 67.1% vs 87.1%.
  - Less spontaneous coiling (0.03 vs 0.17/s).
  - Less swimming (0.24 vs 1.14 mm/s), plus fatigable swimming.
  - Smaller slow fibres.
- **Rescue:** wild-type human SERCA2a mRNA rescued the phenotype; R528Q mRNA did not.
- **Limitation:** this is a knockdown, not a knock-in of the heterozygous missense variant, and episodes triggered by fever were not modelled.

**Mouse (NCBITaxon:10090, Mus musculus)**

- *Atp2a2*⁺/⁻ null mice show mildly impaired heart contractility and relaxation (Periasamy et al., J Biol Chem 1999) and squamous cell tumours with age (Liu et al., J Biol Chem 2001; MGI allele MGI:2158235). PMIDs were not retrieved.
- No skeletal-muscle rhabdomyolysis phenotype has been reported.
- No p.R528Q knock-in mouse exists.

**Cell models**

- Patient fibroblasts transdifferentiated into myotubes (Families 1 and 2), used for Fluo-4 Ca²⁺ imaging (PMID 39970126).

---

## Evidence gaps

- There is only one primary publication, with an inconsistent case count.
- No ClinVar or ACMG classification has been retrieved.
- There is no knock-in model.
- There are no data on treatment or on anaesthetic risk.
- OMIM, Orphanet and ICD content was not retrieved.

## Sources

- PMID 39970126 / PMC12316008: https://pmc.ncbi.nlm.nih.gov/articles/PMC12316008/ ; https://academic.oup.com/brain/article/148/8/2869/8024349
- OMIM #621236 (title only): https://omim.org/entry/621236
- Genomics England PanelApp, ATP2A2: https://panelapp.genomicsengland.co.uk/panels/66/gene/ATP2A2/
- PanelApp Australia (search snippet only): https://panelapp-aus.org/panels/3084/gene/ATP2A2/
- Homozygous *ATP2A2* vacuolar myopathy preprint: https://medrxiv.org/content/10.1101/2024.05.14.24307284.full.pdf ; https://research-repository.uwa.edu.au/en/publications/a-homozygous-atp2a2-variant-alters-sarcoendoplasmic-reticulum-cas/
- MGI *Atp2a2* allele: https://www.informatics.jax.org/allele/MGI:2158235
- HGNC REST: https://rest.genenames.org/fetch/symbol/ATP2A2
- Ontology IDs: EBI OLS4: https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 4 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39970126` *(abstract only)*: "propose a novel association between this heterozygous ATP2A2 variant and autosomal dominant recurrent rhabdomyolysis"
  - closest text in source: "This study reveals a novel association between a heterozygous ATP2A2 variant and autosomal dominant recurrent rhabdomyolysis"
- `PMID:39970126` *(abstract only)*: "cytosolic Ca²⁺ overload follow[s] a trigger"
  - closest text in source: "We hypothesize that the ATP2A2 variant impairs SERCA2a function in slow-twitch muscle, disrupting SR Ca2+ reuptake and causing cytosolic Ca2+ overload following a trigger, leading to recurrent rhabdomyolysis"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 36 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0003236` (2 mentions) - the report calls it "Elevated circulating creatine kinase activity", "High CK between episodes in some"; HP calls it **Elevated circulating creatine kinase activity**
- `NCIT:C28009` (1 mention) - the report calls it "Hydration"; this term defines the chemical process, so use with caution"; NCIT calls it **Hydration**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0003236` - called "Elevated circulating creatine kinase activity", "High CK between episodes in some"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:2158235` (3 mentions)