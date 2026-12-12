---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T07:56:12.147891'
end_time: '2026-12-05T08:01:07.201604'
duration_seconds: 295.05
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Anterior Segment Dysgenesis 1
  mondo_id: MONDO:0007138
  category: Mendelian
  causal_genes: PITX3
  omim_id: OMIM:107250
  synonyms: anterior segment dysgenesis 1, multiple subtypes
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
  web_search_requests: 7
  num_turns: 13
  total_cost_usd: 1.1071985900000003
  session_id: 9448a84c-8f77-467e-a80d-70cd54a0f67a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 27
  assistant_text_blocks: 5
citation_count: 13
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 12
  quotes_not_checkable: 1
  relevance_assessed: 31
  on_topic: 27
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0007138
    reported_labels:
    - if available
    - MONDO
    ontology_label: anterior segment dysgenesis 1
  - term_id: DOID:0080606
    reported_labels:
    - Disease Ontology
    ontology_label: anterior segment dysgenesis 1
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anterior Segment Dysgenesis 1
- **MONDO ID:** MONDO:0007138 (if available)
- **Causal gene(s):** PITX3
- **OMIM:** OMIM:107250
- **Synonyms:** anterior segment dysgenesis 1, multiple subtypes
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anterior Segment Dysgenesis 1** covering all of the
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


## Output

All 26 PMIDs were retrieved from the two efetch URLs (both HTTP 200, text/plain). The source is not on the preapproved list, so each quoted passage is under 125 characters and longer passages are paraphrased. Full abstracts therefore cannot be reproduced verbatim here. Titles are shortened, and first authors are as listed in the record.

**Batch 1**

1. **9620774**: PITX3 novel homeobox gene (ASMD and cataract). Semina EV. *Nat Genet*, 1998.
   - Conclusion: "These data strongly suggest a role for PITX3 in ASMD and cataracts."
   - Results, paraphrased: two mutations found in independent patients (a 17-bp insertion and a G-to-A substitution); neither found in up to 300 controls.

2. **15665340**: Posterior polar cataract from a recurrent PITX3 mutation. Addison PK. *Br J Ophthalmol*, 2005.
   - Results: "In all three families, an identical 17 base pair duplication mutation in PITX3 was identified"
   - Conclusion: "Mutations in the PITX3 gene in humans result in posterior polar cataract and variable ASMD."

3. **16565358**: PITX3 in a large Lebanese family (posterior polar cataract, neurodevelopmental abnormalities). Bidinost C. *Invest Ophthalmol Vis Sci*, 2006.
   - Conclusion: "This is the first report of homozygous PITX3 mutations in humans."
   - Results, paraphrased: linkage lod score 3.56 on 10q25; heterozygous deletion in 25 of 42 family members; two consanguineous siblings homozygous.

4. **21836522**: Recessive BFSP2 and PITX3 mutations. Aldahmesh MA. *Genet Med*, 2011.
   - Conclusion: "BFSP2 and PITX3, hitherto known to cause eye defects only in a dominant fashion, can also present recessively."
   - Results, paraphrased: a novel PITX3 mutation causes recessive severe anterior segment dysgenesis and microphthalmia.

5. **15286169**: Recurrent 17 bp duplication in PITX3 and posterior polar cataract (CPP4). Berry V. *J Med Genet*, 2004.
   - The record has no abstract. The efetch output reads "No abstract available" in the PubMed listing and contains no abstract text.

6. **16636655**: PITX3 gene in posterior polar congenital cataract in Australia. Burdon KP. *Mol Vis*, 2006.
   - Conclusion: "The 657ins17bp duplication of the PITX3 gene is the cause of the cataract phenotype in the large pedigree"
   - Also: "this gene appears responsible for only a small proportion of congenital cataract in Australia."

7. **24555714**: Novel and recurrent PITX3 mutations in Belgian families. Verdin H. *Orphanet J Rare Dis*, 2014.
   - Conclusion: "Our study identified a second PITX3 mutation leading to congenital cataract with ASD."
   - Results, paraphrased: the recurrent 17-bp duplication found in four families; a novel c.573del variant in a fifth.

8. **29405783**: Identification of PITX3 mutations in various ocular developmental defects. Zazo Seco C. *Ophthalmic Genet*, 2018.
   - Conclusion: "Our study unveils different phenotypes associated with known and novel mutations in PITX3"
   - Results, paraphrased: five families with four PITX3 mutations, two of them novel.

9. **29314435**: Mutation update of FOXE3, HSF4, MAF, and PITX3. Anand D. *Hum Mutat*, 2018.
   - Results: "This effort reveals FOXE3, HSF4, MAF, and PITX3 to have 33, 16, 18, and 7 unique causal mutations"
   - Paraphrased: 19 PITX3 variants documented in total.

10. **18989383**: ASMD in a large Australian family and the recurrent 17 bp PITX3 duplication. Summers KM. *Mol Vis*, 2008.
    - Conclusion, quoted in part: "the same duplication leads to treatable cataract with minimal visual impairment"
    - Paraphrased: in the same family, the duplication also caused severe, functionally blinding disease in some members.

11. **37139083**: Clinical characteristics and PITX3 mutations in a large Chinese family (ASMD and posterior polar cataract). Dang H. *J Ophthalmol*, 2023.
    - Conclusion, quoted in part: "the frameshift mutation (c.640_656dup) in the PITX3 gene was the cause of ocular abnormalities"
    - Results, paraphrased: 36 members across four generations, 11 living affected; all genetically tested carried the heterozygous frameshift.

12. **22223473**: Improvement of aggressive neurobehavioral phenotype with a PITX3 deletion. Derwińska K. *Am J Med Genet B Neuropsychiatr Genet*, 2012.
    - Quoted: "L-DOPA treatment of our patient has led to mild mitigation of his aggressive behavior"
    - Paraphrased: a ~317 kb hemizygous 10q24.32 deletion involving PITX3 in a 17-year-old male; no eye anomalies were found.

**Batch 2**

13. **10861284**: Deletion in the promoter region of Pitx3 in aphakia mice. Semina EV. *Hum Mol Genet*, 2000.
    - Conclusion, quoted in part: "the abnormal ocular development in the aphakia mouse is due to the deletion upstream of the Pitx3 gene"
    - Results, paraphrased: a 652 bp deletion 2.5 kb upstream of the 5' UTR; Pitx3 transcripts not detected in ak/ak mice.

14. **11247667**: Double-deletion mutation in Pitx3 in aphakia mice. Rieger DK. *Genomics*, 2001.
    - Conclusion: "We conclude that the ak mutation consists of two deletions, the larger of which removes part of Pitx3"

15. **9328475**: New Pitx/Rieg homeobox gene and mapping to the aphakia region. Semina EV. *Hum Mol Genet*, 1997.
    - Quoted: "Pitx3 was mapped close to aphakia on mouse chromosome 19."
    - Also: "Pitx3 mRNA was seen only in the developing lens starting at day 11."

16. **19334279**: Pitx3 controls multiple aspects of lens development. Medina-Martinez O. *Dev Dyn*, 2009.
    - Conclusion: "in the absence of Pitx3 expression multiple aspects of lens development are disrupted."

17. **25347445**: Truncated PITX3 in the developing lens causes microphthalmia and aphakia. Wada K. *PLoS One*, 2014.
    - Results, quoted in part: "we identified the nonsense mutation c.444C>A outside the genomic region that encodes the homeodomain"
    - Conclusion, paraphrased: the microphthalmia/aphakia is attributed to expression of truncated PITX3.

18. **15804565**: Zebrafish pitx3 in normal lens and retinal development. Shi X. *Mech Dev*, 2005.
    - Quoted: "These results demonstrate zebrafish pitx3 represents a true ortholog of the human PITX3 gene"
    - Paraphrased: morphants showed small eyes, lens abnormalities, and retinal pyknotic nuclei.

19. **16963235**: Zebrafish foxe3 and pitx3 in lens morphogenesis. Shi X. *Mech Dev*, 2006.
    - Conclusion: "foxe3 lies genetically downstream of pitx3 in a zebrafish lens development pathway."

20. **24307298**: Pitx3 directly regulates Foxe3 in early lens development. Ahmad N. *Int J Dev Biol*, 2013.
    - Quoted: "Pitx3 binds to an evolutionary conserved bicoid-binding site on the 5'-upstream region of Foxe3."
    - Conclusion, quoted in part: "Identification of Foxe3 as a transcriptional target of Pitx3 explains at least in part"

21. **21698120**: MIP/Aquaporin 0 as a direct PITX3 target in the lens. Sorokina EA. *PLoS One*, 2011.
    - Conclusion, quoted in part: "PITX3 is involved in direct regulation of MIP/AQP0 expression"

22. **19007884**: Pitx3 maintains the mitotic activity of lens epithelial cells. Ho HY. *Mech Dev*, 2009.
    - Conclusion, quoted in part: "Pitx3 is essential to maintain lens epithelial phenotype and prevent inappropriate fibre cell differentiation"

23. **12829322**: Selective loss of dopaminergic neurons in the substantia nigra of Pitx3-deficient aphakia mice. Hwang DY. *Brain Res Mol Brain Res*, 2003.
    - Results, quoted in part: "DA levels are reduced to 10% of the wild type mice in the dorsal striatum"
    - Conclusion, quoted in part: "Pitx3 is the first known transcription factor that may critically and selectively control"

24. **12655058**: Pitx3 is required for development of substantia nigra dopaminergic neurons. Nunes I. *PNAS*, 2003.
    - Quoted: "mice lacking the bicoid-related homeoprotein Pitx3 fail to develop DA neurons of the substantia nigra."
    - Paraphrased: VTA and retrorubral dopamine neurons were unaltered.

25. **15950611**: Pitx3 regulates tyrosine hydroxylase in the substantia nigra. Maxwell SL. *Dev Biol*, 2005.
    - Quoted: "the aphakia allele of Pitx3 is a hypomorph"
    - Conclusion, quoted in part: "Pitx3 is required for the regulation of TH expression in midbrain dopaminergic neurons"

26. **36153513**: Unilateral buphthalmos, corneal staphyloma and corneal fistula from a PITX3 variant (case report). Zhou L. *BMC Ophthalmol*, 2022.
    - Conclusion, quoted in part: "A novel phenotype characterized by unilateral buphthalmos, corneal staphyloma and corneal fistula in an infant"
    - Paraphrased: a 4-month-old girl with the c.640_656dup variant, absent in her healthy parents.

Read URLs:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=9620774,15665340,16565358,21836522,15286169,16636655,24555714,29405783,29314435,18989383,37139083,22223473
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=10861284,11247667,9328475,19334279,25347445,15804565,16963235,24307298,21698120,19007884,12829322,12655058,15950611,36153513

Still gathering sources. I have the core PITX3 papers; now checking identifiers (Orphanet/MONDO) and functional variant studies.

The MedGen page loaded. The four PMC URLs returned 301 redirects to pmc.ncbi.nlm.nih.gov, the same article paths on NCBI's current host, so I will follow them.

All five sources loaded. The four PMC URLs returned 301 redirects to pmc.ncbi.nlm.nih.gov, the same article paths on NCBI's current host, so I followed them. Quotes are under 125 characters; anything longer is paraphrased. Where a model-written summary contradicted the verbatim page text, I used the verbatim text.

**1) MedGen C1864567 (https://www.ncbi.nlm.nih.gov/medgen/C1864567)**
- Disease name: "Cataract 11 multiple types" (MedGen UID 351162).
- Synonyms: "Cataract 11"; the title line also lists "CTPP4; CTRCT11".
- OMIM: 610623. MONDO: MONDO:0012527. Orphanet ID: not shown on the page.
- Inheritance: not stated on the MedGen page.
- Gene: PITX3 (10q24.32), NCBI Gene ID 5309.
- Definition: "Mutations in the PITX3 gene have been found to cause multiple types of cataract, which have been described as congenital total and posterior polar."
- HPO features listed: chorea, diminished deep tendon reflex, intellectual disability, increased muscle tone, congenital cataract, microphthalmos, cataract, blindness. The page groups these under abnormality of the eye, musculoskeletal system, and nervous system. The neurological entries are as listed on the page and I did not verify their source.

**2) Verdin 2014, PMC3937428 (PMID 24555714)**
- Cataract types and ASD features, by family (verbatim text):
  - Family 1 (three generations, posterior subcapsular cataract, PSC): the index patient had severe corneal clouding in one eye, corneal autografting, and corneal transplant at 15. Her brother had congenital cataract with ASD. Her father had isolated cataract, extracted at 18.
  - Family 2 (three generations, ADCC): the index patient had microcornea (9 mm), corneal opacities, iridocorneal adhesions, glaucoma and nystagmus, and retinal detachment in one eye. Cataract surgery was at age 7.
  - Family 3 (four generations, PSC, nine affected): the index patient had congenital cataract with ASD and severe central corneal clouding, treated with optical iridectomy. His mother had isolated congenital cataract.
  - Family 4 (three generations, ADCC): the index patient (3.5 years old) had nystagmus, corneal haze and iridocorneal adhesions. Her IOP was 12 mmHg.
  - Family 5 (Belgo-Romanian, novel c.573del): the index patient had congenital cataract, extracted at 1 year. At 25 she had bilateral microcornea (6 mm), corneal opacities and iridocorneal adhesions, and underwent optical iridectomy of both eyes. Her brother had microcornea (5 mm) with corneal opacities. Her father had microcornea and congenital cataract.
- Number affected: the text names six affected members in Family 2 and nine in Family 3. The other families are not given a total.
- Age at surgery: given per individual above (ages 1, 7, 8, 12, 13, 17, 18 in various members).
- Penetrance: not discussed in the verbatim text.
- Functional results (novel p.(Ser192Alafs*117) vs recurrent p.(Gly220Profs*95)):
  - Both proteins localized to the nucleus, as wild type did.
  - EMSA: the mutants lost the slower-migrating complexes; the fast monomer band remained.
  - Transactivation on the bcd-TK-luc reporter: novel ~1.7-fold (16.8% of wild type); recurrent ~3.2-fold (31.5%).
  - On the MIP656 reporter: 39.2% and 43.4% of wild type, respectively.
- Prevalence statement (verbatim, Discussion): "PITX3 mutations represent a rare cause of congenital cataract with or without ASD."
- Correction: the model-written summary of this page included a table listing families with Lebanese, Hispanic and other origins. Those rows do not come from this paper's text and I have not used them.

**3) Summers 2008, PMC2579936 (PMID 18989383; Mol Vis 2008 Nov 5;14:2010-2015)**
- Phenotypes: a four-generation family with variable ASMD. Seven individuals had some ASMD signs and eight had cataract only. The text notes "from one individual with clouding of both corneas resulting in blindness" to "several family members with bilateral early onset cataracts only."
- Severity range: cataracts detected as early as age 1 and extracted between ages 8 and 38.
- Proband (IV-2): right eye with severe corneal clouding since birth, hand-movement vision only; left eye with peripheral corneal opacity, displaced Schwalbe's line, iris adhesions and progressive posterior subcapsular cataract.
- Glaucoma: not diagnosed in the text. Right-eye IOP was 33 mmHg (left 12 mmHg), with no glaucoma label.
- Corneal opacity: present in the proband and in ASMD-affected members.
- Number affected: "the majority of affected individuals are female (14 out of 16)", so 16 affected is the total cited in that discussion. Of the 21 members tested, all affected had the duplication.
- Prevalence context (Introduction): "Very few affected individuals in these families (5/106) had ASMD."

**4) Sakazume 2007, PMC2093940 (PMID 17888164)**
- Title: "Functional analysis of human mutations in homeodomain transcription factor PITX3."
- First author: Satoru Sakazume. Journal: BMC Mol Biol 2007 Sep 21;8:84.
- Correction: the model-written summary said the PMID and abstract were not on the page. The verbatim text does include the PMID and the full abstract.
- Key conclusions (verbatim):
  - Results: "suggest a partial loss-of-function in both mutants with the G219fs form being more severely affected."
  - Results: "No anomalies in cellular distribution and no dominant-negative effects were discovered for these mutants."
  - Conclusion: "may be determined by secondary factors that are expressed in the developing anterior segment structures"
- Mutants tested: S13N (N-terminal) and G219fs (the recurrent 17-bp insertion).

**5) Dang 2023, PMC10151149 (PMID 37139083; J Ophthalmol 2023;2023:1397107)**
- Family: 36 members across four generations, 11 living affected (ages 68 days to 70 years). Genotyping covered 23 members.
- Phenotypes: five with congenital posterior polar cataract; three with corneal leukoplakia and small cornea; three with leukoplakia, small cornea and cataract.
- Treatments and outcomes (verbatim, Results):
  - Cataract extraction with intraocular lens in several patients. Best vision is at least 10/20 in the first four. Patient IV:4, who had no surgery, has best vision of 8/20.
  - Penetrating keratoplasty in three patients. Two had graft rejection and now have hand-motion vision (HM).
  - Patient II:3 improved from HM to finger counting at 20 cm after surgery.
- Penetrance (Discussion): "suggesting that the penetrance of PITX3 mutation is not complete."
- Internal inconsistency: the Results say 23 members were sequenced, but also that 11 affected and 13 unaffected carried or lacked the mutation, which totals 24.

Read URLs:
- https://www.ncbi.nlm.nih.gov/medgen/C1864567
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3937428/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC2579936/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC2093940/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10151149/

# Anterior Segment Dysgenesis 1 (ASGD1; OMIM 107250; MONDO:0007138): research report

**How I interpreted the request.** This report covers the condition with MONDO:0007138 and OMIM 107250. The causal gene is **PITX3** (paired-like homeodomain transcription factor 3, chromosome 10q24.32, NCBI Gene 5309). OMIM keeps a separate, closely related entry for the cataract-only form: "Cataract 11, multiple types" (CTRCT11 / CTPP4; OMIM 610623; MONDO:0012527). The same PITX3 alleles, most often the recurrent 17-bp duplication, cause both, and families often have members with each. I use evidence from both entries and say where a finding is specific to the anterior segment dysgenesis (ASD) form.

**Limits of the method.** The PubMed tools were unavailable and the PubMed article pages were blocked. I retrieved abstracts through the NCBI E-utilities and open-access full texts on PMC. Because of copyright limits, abstract quotes are short excerpts of at most about 125 characters.

**Ontology IDs.** I could not open the HPO, GO, CL, UBERON, NCIT or CHEBI databases in this session. Ontology terms below are given as **labels only**, and their IDs need to be looked up before entry into the knowledge base. The only IDs given are those I retrieved: MONDO:0007138, MONDO:0012527, DOID:0080606, OMIM 107250, 610623 and 602669, and NCBI Gene 5309.

---

## 1. Disease information

**Overview.** ASGD1 is an autosomal dominant developmental disorder of the front part of the eye. It is caused by heterozygous variants in PITX3. The main finding is congenital or early-onset cataract, usually **posterior polar** or posterior subcapsular. Some carriers also have anterior segment mesenchymal dysgenesis (ASMD): corneal opacity, microcornea, iridocorneal adhesions, displaced Schwalbe's line and glaucoma.

PITX3 was linked to this condition by Semina et al. in 1998. They reported a novel homeobox gene mutated in families with dominant cataract and ASMD: "These data strongly suggest a role for PITX3 in ASMD and cataracts" (PMID 9620774; Nat Genet 1998;19:167-170, doi:10.1038/527).

**Identifiers retrieved**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 107250, ASGD1 | [LOVD disease 01180](https://databases.lovd.nl/shared/diseases/01180); [MGI](https://www.informatics.jax.org/disease/OMIM:107250) |
| OMIM (gene) | 602669 (PITX3) | [PMC2093940](https://pmc.ncbi.nlm.nih.gov/articles/PMC2093940/) |
| MONDO | MONDO:0007138 | MedGen C4551992 ([mirror copy](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C4551992/index.html); check against the official MedGen page) |
| MedGen | C4551992 (ASGD1); C1864567 (Cataract 11, OMIM 610623, MONDO:0012527) | [MedGen C1864567](https://www.ncbi.nlm.nih.gov/medgen/C1864567) |
| Disease Ontology | DOID:0080606 | [MGI/JAX](https://www.informatics.jax.org/disease/OMIM:107250) |
| KEGG Disease | H01159 (Anterior segment dysgenesis) | [KEGG](https://www.kegg.jp/entry/H01159) |
| Orphanet, ICD-10/11, MeSH | Not retrieved. These probably map to the umbrella terms "anterior segment mesenchymal dysgenesis" and "congenital cataract", but this is unverified. | — |

**Synonyms.** Anterior segment dysgenesis 1; ASGD1; anterior segment mesenchymal dysgenesis (ASMD), PITX3-related; ASMD with cataract. Related: posterior polar cataract type 4 (CTPP4) and Cataract 11, multiple types (CTRCT11) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1864567)).

One MedGen mirror lists the synonym "FOXE3-related". Since ASMD can also be caused by FOXE3 ([Arizona eye disorders database](https://disorders.eyes.arizona.edu/disorders/anterior-segment-mesenchymal-dysgenesis)), that label most likely belongs to the umbrella ASMD concept and does not apply to ASGD1.

**Type of evidence.** All of the evidence is aggregated at the disease level from family case series: linkage, sequencing and clinical description. There are no EHR or registry data.

---

## 2. Etiology

**Causal factors**
- The cause is genetic: germline heterozygous loss-of-function or hypomorphic variants in PITX3.
- The most common variant is the recurrent 17-bp duplication **c.640_656dup, p.(Gly220Profs*95)**, also written 657ins17 or G219fs. It was found in the original families (PMID 9620774), in three British families (PMID 15665340), in an Australian family (PMID 16636655), in a large Australian ASMD family (PMID 18989383), in four Belgian families (PMID 24555714) and in a Chinese family (PMID 37139083).
- **Recessive form.** Biallelic PITX3 variants cause a more severe disease with microphthalmia (see §4).

**Genetic risk factors**
- Having an affected parent carries a 50% risk of inheriting the variant under autosomal dominant transmission.
- Consanguinity raises the risk of the severe homozygous form (PMIDs 16565358, 21836522).
- No GWAS susceptibility loci or validated modifier genes were found.

**Environmental risk factors, protective factors and gene-environment interactions.** None were found in the literature retrieved. This is a monogenic developmental disorder.

The large variation in expressivity within families suggests modifiers, and Sakazume et al. speculated that the anterior segment phenotype "may be determined by secondary factors that are expressed in the developing anterior segment structures" (PMID 17888164). In the large Australian family, 14 of 16 affected individuals were female (PMID 18989383). This hints at a sex-related modifier, but it has not been studied directly.

---

## 3. Phenotypes

| Phenotype (suggested HPO label) | Type | Onset | Severity / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Posterior polar cataract / Posterior subcapsular cataract / Congenital cataract | Clinical sign | Congenital to early childhood, detected as early as age 1 | Progressive. Extraction between ages 8 and 38 in one family | Nearly all carriers (main feature) | PMIDs 15665340, 18989383, 24555714 |
| Total congenital cataract | Clinical sign | Congenital | Severe | Rare. The S13N family (later considered a possible polymorphism) | PMIDs 9620774, 17888164 |
| Corneal opacity / Sclerocornea-like central clouding | Clinical sign | Congenital | Variable, from peripheral opacity to bilateral clouding causing blindness | Minority. 5/106 of the original families had ASMD; 7 of about 16 affected in the Australian family | PMID 18989383 |
| Microcornea | Clinical sign | Congenital | 5–9 mm reported | Several families | PMIDs 24555714, 37139083 |
| Iridocorneal adhesions / Anterior synechiae; Iris hypoplasia | Clinical sign | Congenital | Variable | Subset with ASD | PMIDs 24555714, 18989383 |
| Posterior embryotoxon (displaced Schwalbe's line) | Clinical sign | Congenital | Mild | Occasional | PMID 18989383 |
| Glaucoma / Elevated intraocular pressure | Clinical sign | Childhood | Variable | Occasional. Glaucoma in a Belgian proband; IOP 33 mmHg in an Australian proband | PMIDs 24555714, 18989383 |
| Nystagmus | Sign (secondary to visual deprivation) | Infancy | — | Occasional | PMID 24555714 |
| Retinal detachment | Complication | — | — | One case | PMID 24555714 |
| Peters anomaly subtype | Clinical sign | Congenital | Severe | Rare | OMIM summary via [MGI/JAX](https://www.informatics.jax.org/disease/OMIM:107250) |
| Buphthalmos, corneal staphyloma, corneal fistula (unilateral) | Clinical sign | Infancy (4-month-old, de novo c.640_656dup) | Severe | Single case | PMID 36153513 |
| Microphthalmia | Clinical sign | Congenital | Severe | **Biallelic carriers only** | PMIDs 16565358, 21836522 |
| Neurodevelopmental impairment (MedGen also lists intellectual disability, chorea, hypertonia and reduced reflexes) | Neurological / behavioural | Childhood | Significant | Homozygous siblings in the Lebanese family | PMID 16565358; [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1864567) |
| Blindness / Visual impairment | Functional | Childhood | Ranges from "treatable cataract with minimal visual impairment" to functionally blinding | Variable | PMID 18989383 |

**Quality of life.** No EQ-5D, SF-36 or eye-specific quality-of-life studies were found. The functional impact depends on the cornea:
- Cataract alone is usually treatable, with good vision after surgery. Best vision after cataract and IOL surgery was at least 10/20 (PMID 37139083).
- Corneal involvement can cause hand-motion vision. Two of three keratoplasty patients in the Chinese family rejected their grafts and were left with hand-motion vision (PMID 37139083).

---

## 4. Genetic and molecular information

**Gene**
- PITX3, chromosome 10q24.32, OMIM 602669, NCBI Gene 5309 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1864567)). The HGNC ID was not retrieved.
- PITX3 is a bicoid-related (paired-like) homeodomain transcription factor with a C-terminal OAR domain.
- A 2018 mutation update listed **7 unique causal PITX3 mutations**: "FOXE3, HSF4, MAF, and PITX3 to have 33, 16, 18, and 7 unique causal mutations" (Anand et al., PMID 29314435).

**Key variants**

| Variant | Type | Phenotype | Function | PMID |
|---|---|---|---|---|
| c.640_656dup, p.(Gly220Profs*95) (17-bp dup, 657ins17, G219fs) | Frameshift (C-terminal, OAR region) | Recurrent; the only variant firmly tied to cataract plus ASD | Partial loss of function. 31.5% of wild-type transactivation on the bicoid reporter and 43.4% on the MIP reporter (PMID 24555714). "partial loss-of-function in both mutants with the G219fs form being more severely affected"; "no dominant-negative effects were discovered" (PMID 17888164) | 9620774, 15665340, 15286169, 16636655, 18989383, 24555714, 37139083 |
| c.573del, p.(Ser192Alafs*117) | Frameshift | Congenital cataract with ASD: microcornea, corneal opacity, iridocorneal adhesions (Belgian-Romanian family) | Stays nuclear. Reduced DNA binding. 16.8% of wild-type transactivation | 24555714 |
| c.38G>A, p.(Ser13Asn) | Missense | Congenital total cataract (mother and son) | Minor effect. Authors say it "may represent a rare polymorphism", so the ClinVar classification should be checked | 9620774, 17888164 |
| 650delG | Frameshift | Heterozygous: posterior polar cataract (25 of 42 relatives carried it; LOD 3.56). Homozygous: microphthalmia and neurological impairment | — | 16565358 |
| Novel homozygous variant (Saudi family) | — | Recessive severe ASD with microphthalmia | — | 21836522 |
| About 317 kb hemizygous 10q24.32 deletion including PITX3 | Structural variant | Aggressive neurobehavioural phenotype with **no eye anomalies**; L-DOPA "led to mild mitigation of his aggressive behavior" | Haploinsufficiency without an eye phenotype | 22223473 |

Other variant reports include Chinese (PMIDs 26885225, 28249924, 30816539), OAR-domain posterior subcapsular cataract (PMID 30894134), Indian 1-bp deletion (PMID 21633712), and multi-phenotype series (PMID 29405783, "different phenotypes associated with known and novel mutations in PITX3"). I listed these but did not review them in detail.

**Classification and population frequency.** ClinVar, ACMG classifications and gnomAD frequencies were not retrieved. The original 17-bp duplication and missense variant were absent from up to 300 controls (PMID 9620774). All reported variants are **germline**, including the de novo case in PMID 36153513.

**Genotype-phenotype pattern**
- Heterozygous variants cause cataract with or without ASD.
- Homozygous or biallelic variants cause microphthalmia with severe ASD, plus neurological involvement in one family (PMIDs 16565358, 21836522).
- The whole-gene deletion without eye disease (PMID 22223473) argues that simple haploinsufficiency is not enough for the eye phenotype. Truncated proteins, especially those lacking the C-terminus, may have additional effects. This is supported in mouse (PMID 25347445), but it is an inference for humans.

**Modifier genes, epigenetics.** None were reported.

**Chromosomal abnormalities.** The only one found is the 10q24.32 microdeletion above.

---

## 5. Environmental information

No environmental, lifestyle or infectious contributors are known or reported. This section does not apply to a monogenic developmental disorder.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. A germline heterozygous PITX3 frameshift (usually c.640_656dup) produces a protein with an abnormal C-terminus, roughly one-third of the protein (PMID 17888164). This **leads to** reduced DNA binding and reduced transactivation: partial loss of function, with no dominant-negative effect seen in vitro (PMIDs 17888164, 24555714).
2. Less PITX3 activity in the lens placode and lens vesicle (from embryonic day 11 in mouse; PMID 9328475) **results in** reduced expression of direct targets:
   - **FOXE3**: "Pitx3 binds to an evolutionary conserved bicoid-binding site on the 5'-upstream region of Foxe3" (PMID 24307298); in zebrafish, "foxe3 lies genetically downstream of pitx3" (PMID 16963235).
   - **MIP/AQP0**: "PITX3 is involved in direct regulation of MIP/AQP0 expression" (PMID 21698120).
3. **Branch A, lens.** Loss of the FOXE3-dependent epithelial programme **leads to** loss of lens epithelial cell proliferation and early fibre-cell differentiation. "Pitx3 is essential to maintain lens epithelial phenotype and prevent inappropriate fibre cell differentiation" (PMID 19007884, mouse). Reduced AQP0 likely **contributes to** loss of fibre-cell transparency (inferred). The result is a posterior polar or subcapsular opacity. Complete loss in mouse **results in** aphakia (PMIDs 10861284, 19334279).
4. **Branch B, anterior segment.** Abnormal lens development, together with PITX3 activity in periocular tissue, **leads to** abnormal neural-crest-derived mesenchymal differentiation of the cornea, iris and trabecular meshwork. The results are corneal opacity, microcornea, iridocorneal adhesions and, through poor outflow, glaucoma. This step is **inferred**: why only some carriers develop ASMD is unexplained and may depend on "secondary factors" (PMID 17888164).
5. **Branch C, biallelic loss only.** Near-complete loss **leads to** microphthalmia (PMID 21836522). It may also affect midbrain dopaminergic neurons, causing neurodevelopmental impairment (PMID 16565358). In mouse, Pitx3 is needed for substantia nigra dopaminergic neurons and regulates tyrosine hydroxylase (PMIDs 12655058, 15950611). The link to human neurology is **inferred** from mouse.

**Checklist**
- **Pathways and processes (suggested GO labels):** lens development in camera-type eye; lens fiber cell differentiation; regulation of transcription by RNA polymerase II; camera-type eye morphogenesis; midbrain dopaminergic neuron differentiation.
- **Protein.** DNA-binding homeodomain plus an OAR domain. Frameshifts cause partial loss of function (PMIDs 17888164, 24555714). One variant, K111E, is described as dominant-negative in the literature, but this was not confirmed for the disease alleles here.
- **Metabolic, immune and epigenetic factors.** None are known.
- **Omics.** No human transcriptomic, proteomic or single-cell disease data were found.
- **Cell types (suggested CL labels):** lens epithelial cell; lens fiber cell; corneal endothelial and stromal cells (neural-crest-derived periocular mesenchyme); dopaminergic neuron (biallelic or mouse).

---

## 7. Anatomical structures affected

- **Primary organ:** the eye (suggested UBERON labels: lens of camera-type eye; cornea; iris; anterior chamber/iridocorneal angle). The posterior pole of the lens is the characteristic site of opacity.
- **Secondary involvement:**
  - The optic nerve, through glaucoma.
  - The retina: detachment in one case (PMID 24555714); pyknotic retinal nuclei in zebrafish morphants (PMID 15804565).
  - The central nervous system, in biallelic cases.
- **Subcellular site:** the nucleus. Mutant proteins keep their nuclear localisation (PMIDs 17888164, 24555714). Suggested GO cellular component label: nucleus; transcription regulator complex.
- **Laterality:**
  - Cataract is usually **bilateral**. All affected members in PMID 15665340 had bilateral progressive posterior polar cataract.
  - Corneal involvement is often **asymmetric**: one eye severely clouded, the other with peripheral opacity (PMIDs 18989383, 24555714).
  - One de novo case was unilateral (PMID 36153513).

---

## 8. Temporal development

- **Onset.** Congenital or early childhood, detected from about age 1 (PMID 18989383).
- **Progression.**
  - The cataract is described as "progressive" (PMID 15665340), and extraction ages ranged widely: 1 to 38 years (PMIDs 18989383, 24555714).
  - The corneal and ASD features are congenital and mostly stable.
  - Glaucoma may develop later.
- **Course.** Lifelong and chronic. There is no remission.
- **Critical period.** The first months of life are the window for amblyopia in dense congenital cataract, so timely surgery matters. This is general paediatric cataract practice; disease-specific data were not retrieved.

---

## 9. Inheritance and population

- **Inheritance.** Autosomal dominant. The original kindred showed variable expression across at least 8 generations ([MGI/JAX OMIM summary](https://www.informatics.jax.org/disease/OMIM:107250)). Autosomal recessive and biallelic cases are more severe (PMIDs 16565358, 21836522).
- **Penetrance.** High for cataract, but described as incomplete: "suggesting that the penetrance of PITX3 mutation is not complete" (PMID 37139083). ASMD has low and variable penetrance: 5/106 in the original families (PMID 18989383).
- **Expressivity.** Strongly variable within families, from "treatable cataract with minimal visual impairment" to functionally blinding disease (PMID 18989383).
- **De novo cases.** Reported (PMID 36153513).
- **Anticipation and germline mosaicism.** Not reported.
- **Recurrent variant and founder effect.** The 17-bp duplication recurs in unrelated families from the UK, US, Australia, Belgium and China. This points to a mutational hotspot rather than a founder effect, which is an inference.
- **Prevalence.** Not established. "PITX3 mutations represent a rare cause of congenital cataract with or without ASD" (PMID 24555714). PITX3 "appears responsible for only a small proportion of congenital cataract in Australia" (PMID 16636655).
- **Sex ratio.** No sex bias is expected. One family was 14 of 16 female (PMID 18989383).
- **Carrier frequency (gnomAD).** Not retrieved.

---

## 10. Diagnostics

- **Clinical examination:**
  - slit-lamp biomicroscopy (posterior polar or subcapsular opacity, corneal opacity, iridocorneal adhesions);
  - gonioscopy;
  - tonometry for intraocular pressure;
  - corneal diameter;
  - B-scan ultrasound or axial length to assess microphthalmia.

  This is drawn from the families described (PMIDs 18989383, 24555714, 37139083). No formal diagnostic criteria exist.
- **Genetic testing.**
  - The first step is a congenital cataract or ASD gene panel, or exome sequencing. Panels typically include PITX3, FOXE3, PAX6, PITX2, FOXC1, CYP1B1 and crystallin genes. This is inferred from the differential diagnosis.
  - The panels and exomes used in the literature: PMID 36161833 (Australian paediatric cataract) and PMID 41669784 (exome sequencing in adult-onset posterior polar cataract).
  - Panel design must cover the GC-rich exon 4 region containing c.640_656dup. This is an inference; the reviewed studies did not discuss it.
  - Chromosomal microarray detects 10q24.32 deletions (PMID 22223473).
- **Laboratory tests and biomarkers.** None.
- **Differential diagnosis:**
  - FOXE3-related ASMD;
  - PITX2- and FOXC1-related Axenfeld–Rieger spectrum;
  - PAX6 aniridia (PMIDs 20806047, 40138169);
  - CYP1B1-related Peters anomaly;
  - other genes for autosomal dominant posterior polar cataract;
  - congenital infection (TORCH).
- **Screening.** No population or newborn screening specific to this disease. Cascade testing of relatives is appropriate.

---

## 11. Outcome and prognosis

- **Survival.** Life expectancy is expected to be normal. No disease-related mortality data were found.
- **Morbidity:**
  - Visual impairment, amblyopia and nystagmus.
  - Blindness when the cornea is involved. One Australian proband had hand-movement vision from birth (PMID 18989383).
  - Glaucoma.
  - Corneal graft rejection: 2 of 3 grafts failed in PMID 37139083.
- **Prognostic factors.** The main factor is how severely the cornea and anterior segment are involved. Isolated cataract carries a good prognosis after surgery. Biallelic status predicts microphthalmia and a poor outcome.
- **Quality-of-life instruments.** None reported.

---

## 12. Treatment

| Intervention (suggested NCIT label) | Details | Outcome | PMID |
|---|---|---|---|
| Cataract extraction with intraocular lens implantation | Ages 1–38 | Best vision ≥10/20 in four of the Chinese family members | 37139083, 18989383, 24555714 |
| Penetrating keratoplasty / corneal transplantation | For central corneal opacity | Frequent graft rejection, with poor outcome (hand-motion vision) | 37139083, 24555714 |
| Optical iridectomy | Alternative to keratoplasty when there is a central corneal opacity | Reported in Belgian probands | 24555714 |
| Glaucoma management (IOP-lowering drugs or surgery) | As needed | Not quantified | — |
| Amblyopia therapy, refractive correction, low-vision rehabilitation | Supportive | Not quantified | — |

- **Pharmacogenomics, gene therapy, RNA therapies and clinical trials.** None found. No NCT trials were identified.
- **L-DOPA.** Used for behaviour in a patient with a 10q24.32 deletion (PMID 22223473). It does not apply to the eye disease.

---

## 13. Prevention

- **Primary prevention.** Not applicable beyond reproductive options: genetic counselling, prenatal testing and preimplantation genetic testing for a known familial variant. Counselling should cover the 50% dominant transmission risk, variable expressivity and the risk of severe disease in consanguineous unions.
- **Secondary prevention.** Early eye examination of at-risk newborns in affected families, and early surgery to prevent amblyopia.
- **Tertiary prevention.** Lifelong IOP monitoring for glaucoma and monitoring after keratoplasty.
- **Vaccines and public health measures.** Not applicable.

---

## 14. Other species and natural disease

- **Orthologues:**
  - Mouse *Pitx3*, on chromosome 19 (PMID 9328475).
  - Zebrafish *pitx3*: "a true ortholog of the human PITX3 gene" (PMID 15804565).
  - *Xenopus pitx3* (PMID 23527636).

  NCBI Gene IDs for the orthologues and NCBI Taxon IDs were not retrieved.
- **Naturally occurring disease.** I did not search OMIA, so naturally occurring PITX3 disease in domestic animals remains unchecked. The aphakia (*ak*) mouse is a spontaneous mutant (PMIDs 10861284, 11247667).
- **Conserved functions.** The lens-development role (the PITX3→FOXE3 axis) is shared across mouse and zebrafish (PMIDs 16963235, 24307298). Zoonotic potential: not applicable.

---

## 15. Model organisms

| Model | Lesion | Phenotype | Relevance | PMID |
|---|---|---|---|---|
| Aphakia (*ak*) mouse | Spontaneous; two deletions including a 652-bp promoter deletion. "the ak mutation consists of two deletions, the larger of which removes part of Pitx3" | Lens development arrests, giving aphakia and microphthalmia. Hypomorphic allele (PMID 15950611) | Models the severe or biallelic eye disease. Also a Parkinson's model (substantia nigra dopaminergic neuron loss; "DA levels are reduced to 10% of the wild type mice in the dorsal striatum") | 10861284, 11247667, 12829322, 15728853 |
| Pitx3 knockout / knock-in mice | Targeted null | "fail to develop DA neurons of the substantia nigra" | Neurological branch | 12655058, 14973278 |
| Pitx3 mutant mice (lens studies) | — | "multiple aspects of lens development are disrupted"; loss of epithelial proliferation | Lens mechanism | 19334279, 19007884 |
| Truncated-PITX3 mouse | Nonsense c.444C>A outside the homeodomain | Microphthalmia and aphakia attributed to the truncated protein | Supports a truncation-specific mechanism | 25347445 |
| Zebrafish *pitx3* morphants | Morpholino knockdown | Small eyes, lens defects, pyknotic retinal nuclei; foxe3 is downstream | Lens and retina; quick functional testing | 15804565, 16963235 |
| In vitro | Reporter assays: bicoid-TK-luc, MIP656 promoter; EMSA; cell lines; human lens epithelial line SRA01/04 | Quantify variant loss of function | Variant interpretation | 17888164, 24555714, 31479653 |
| Stem-cell lentoid bodies | Pluripotent stem cell-derived lens progenitors | Possible platform; not yet used for PITX3 disease modelling | — | 36359912 |

**Limitations of the models.**
- Mice need near-complete Pitx3 loss to show an eye phenotype. Heterozygous *ak* mice do not model the human dominant posterior polar cataract with ASMD. This statement is inferred from the reported phenotypes; I did not retrieve explicit heterozygous mouse data.
- Mouse anterior segment anatomy differs from human.

**Resources.** MGI lists OMIM:107250 associations ([MGI](https://www.informatics.jax.org/disease/OMIM:107250)). The ZFIN, IMPC and MMRRC catalogues were not checked.

---

## Gaps to fill

These were not retrievable in this session:
- the ClinVar and ACMG classifications and gnomAD frequencies of each variant;
- Orphanet, ICD and MeSH codes;
- HPO, GO, CL, UBERON and NCIT identifiers (labels only are given above);
- verbatim abstracts beyond short excerpts;
- the HGNC ID for PITX3 and the NCBI Gene IDs of the orthologues.

The S13N variant needs ClinVar review, because its functional data suggest it may be benign.

## Sources
- PubMed records retrieved through NCBI E-utilities efetch: PMIDs 9620774, 15665340, 16565358, 21836522, 15286169, 16636655, 24555714, 29405783, 29314435, 18989383, 37139083, 22223473, 10861284, 11247667, 9328475, 19334279, 25347445, 15804565, 16963235, 24307298, 21698120, 19007884, 12829322, 12655058, 15950611, 36153513.
- Additional PMIDs taken from the PubMed search listings (titles only, not reviewed in detail): 17888164 (full text read on PMC), 14973278, 15728853, 23527636, 26885225, 28249924, 30816539, 30894134, 21633712, 20806047, 40138169, 36161833, 41669784, 31479653, 36359912.
- Full texts: [Sakazume 2007, PMC2093940](https://pmc.ncbi.nlm.nih.gov/articles/PMC2093940/); [Verdin 2014, PMC3937428](https://pmc.ncbi.nlm.nih.gov/articles/PMC3937428/); [Summers 2008, PMC2579936](https://pmc.ncbi.nlm.nih.gov/articles/PMC2579936/); [Dang 2023, PMC10151149](https://pmc.ncbi.nlm.nih.gov/articles/PMC10151149/)
- [MedGen C1864567](https://www.ncbi.nlm.nih.gov/medgen/C1864567); [MGI OMIM:107250](https://www.informatics.jax.org/disease/OMIM:107250); [LOVD disease 01180](https://databases.lovd.nl/shared/diseases/01180); [KEGG H01159](https://www.kegg.jp/entry/H01159); [Semina 1998, doi:10.1038/527](https://www.nature.com/doifinder/10.1038/527); [Arizona eye disorders, ASMD](https://disorders.eyes.arizona.edu/disorders/anterior-segment-mesenchymal-dysgenesis); [MedGen C4551992 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C4551992/index.html)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 31 |
| On topic | 27 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/527`: "These data strongly suggest a role for PITX3 in ASMD and cataracts"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0007138` (5 mentions) - the report calls it "if available", "MONDO"; MONDO calls it **anterior segment dysgenesis 1**
- `DOID:0080606` (2 mentions) - the report calls it "Disease Ontology"; DOID calls it **anterior segment dysgenesis 1**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0007138` - called "if available", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.
