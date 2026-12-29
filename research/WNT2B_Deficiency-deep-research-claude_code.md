---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:14.925293'
end_time: '2026-12-08T21:45:07.291991'
duration_seconds: 472.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: WNT2B Deficiency
  mondo_id: MONDO:0032575
  category: Mendelian
  causal_genes: WNT2B
  omim_id: OMIM:618168
  synonyms: DIAR9; WNT2B-related congenital enteropathy; congenital enteropathy with
    ocular dysgenesis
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
  - claude-opus-5-5
  web_search_requests: 5
  num_turns: 18
  total_cost_usd: 1.4351557899999996
  session_id: 6bac9162-070e-46cf-9170-546b2c905f07
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 86
  assistant_text_blocks: 3
citation_count: 10
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 46
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  obsolete_terms:
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  not_configured: 1
  not_configured_terms:
  - OMIM:618168
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** WNT2B Deficiency
- **MONDO ID:** MONDO:0032575 (if available)
- **Causal gene(s):** WNT2B
- **OMIM:** OMIM:618168
- **Synonyms:** DIAR9; WNT2B-related congenital enteropathy; congenital enteropathy with ocular dysgenesis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **WNT2B Deficiency** covering all of the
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

Quick update: PubMed and PMC pages are blocked for automated access, so I'm getting the remaining abstracts from Europe PMC instead.

# WNT2B Deficiency (Diarrhea 9; DIAR9): research report for a disease knowledge base

**How I interpreted the request and what I could retrieve.** This report covers the disease with ID MONDO:0032575 (diarrhea 9), OMIM:618168, which is caused by biallelic loss-of-function variants in **WNT2B** (HGNC:12781). PubMed, PMC, OMIM, bioRxiv and Cell.com pages all blocked automated access, so I read sources through Europe PMC's REST service (records and partial full text), the EBI OLS ontology service, NCBI MedGen and the HGNC REST service. Some full-text details were only returned to me as a summary written by the fetch tool, not as text I could read word for word. I mark those as *(tool summary; check against the full text)*. Where I could not retrieve a quote word for word, I quote short excerpts or paraphrase. I give PMIDs only for articles whose records I retrieved.

---

## 1. Disease information

**Overview.** NCBI MedGen (C4748517) carries OMIM's definition: "Diarrhea-9 (DIAR9) is a form of neonatal-onset chronic diarrhea characterized by an osmotic diarrhea that is not substrate specific, abnormal crypt and villus architecture, and significant fat malabsorption (O'Connell et al., 2018)" ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4748517)). Later reports widen the picture:
- Ocular dysgenesis and possible gonadal involvement were added in 2021 (Zhang et al., PMID 33526876).
- Gastric atrophy, osteoporosis with fractures and gastrointestinal dysplasia were added in 2025 (PMID 40221090).

**Identifiers**

| System | ID | Notes |
|---|---|---|
| MONDO | MONDO:0032575 (diarrhea 9) | Synonym "DIAR9". Cross-references: OMIM:618168, MedGen 1648425, UMLS C4748517. MONDO has no definition text and no Orphanet cross-reference ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032575)) |
| OMIM (phenotype) | 618168 | OMIM gene entry: 601968 |
| MedGen / UMLS | 1648425 / C4748517 | MedGen places it under Congenital diarrhea → Diarrheal disorder → Disorder of gastrointestinal tract |
| Gene | WNT2B, HGNC:12781, "Wnt family member 2B" | Locus 1p13.2. NCBI Gene 7482, Ensembl ENSG00000134245. Previous symbol WNT13, alias XWNT2 ([HGNC REST](https://rest.genenames.org/fetch/symbol/WNT2B)) |
| LOVD | Disease #05858 | Autosomal recessive ([LOVD](https://databases.lovd.nl/shared/diseases/05858)) |
| Orphanet, ICD-10/11, MeSH | Not found | No disease-specific code was retrieved. The nearest grouping is congenital diarrhea |

**Synonyms:** DIAR9; diarrhea 9; WNT2B deficiency; congenital enteropathy with ocular dysgenesis (from the 2021 paper title); "oculo-intestinal (and possibly gonadal) syndrome" (Zhang 2021).

**Type of evidence:** almost all of it comes from individual patient case reports (about six published patients) plus mouse and organoid experiments. No registry or aggregated data were found.

---

## 2. Etiology

- **Cause:** the disease is monogenic and autosomal recessive. It is caused by biallelic WNT2B variants, either homozygous nonsense or compound heterozygous loss-of-function/missense/splice-altering (PMIDs 29909964, 33526876, 40221090). Genomics England PanelApp lists WNT2B for "Intestinal failure or congenital diarrhoea" as biallelic. It is rated Green, though one history entry records a change to Amber ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/514/gene/WNT2B/)).
- **Genetic risk factors:** the causal variants are listed in §4. No GWAS, susceptibility or modifier loci have been reported.
- **Environmental risk factors:** none are known; the disease is congenital and genetic. The 2021 paper describes the diarrhea as "diet-induced (osmotic)", so enteral feeding brings out the symptoms.
- **Protective factors:** none reported, genetic or environmental.
- **Gene–environment interaction:** only in mice. Wnt2b knockout mice have normal intestines at baseline but are more susceptible to dextran sodium sulfate (DSS) colitis, which shows a gene × injury interaction (O'Connell 2024, PMID 38697357). In carcinogen models (azoxymethane, AOM, and AOM/DSS), Wnt2b knockout mice develop more tumors (PMID 42358516, 2026 letter; preprint DOI 10.1101/2025.08.21.671161).

---

## 3. Phenotypes

The frequencies below are approximate, from the roughly 6 published patients:
- 3 patients in PMID 29909964.
- 1 new patient (I-4) in PMID 33526876, which also re-described the earlier patients I-1 to I-3.
- 2 patients in PMID 40221090.

| Phenotype | HPO term | Onset / course | Frequency (approx.) | Evidence |
|---|---|---|---|---|
| Neonatal chronic watery diarrhea | HP:0002028 (Chronic diarrhea); HP:0003623 (Neonatal onset) | Neonatal; chronic | 6/6 | All three reports. I-4 had "up to ten times per day since birth" (Zhang 2021) |
| Osmotic, diet-induced diarrhea | HP:0033310 (Osmotic diarrhea) | Improves when enteral feeds are stopped | Reported in all | PMID 29909964 abstract: "severe, neonatal-onset osmotic diarrhea" |
| Fat malabsorption | HP:0002570 (Steatorrhea) | Chronic | Stated in the OMIM/MedGen definition | MedGen |
| Failure to thrive | HP:0001508 (Failure to thrive) | Neonatal | Most patients | MedGen HPO list; I-4 at 2 weeks; both patients in 2025 |
| Villous/crypt abnormalities | HP:0011473 (Villous atrophy) | — | Most patients | MedGen; partial duodenal villous atrophy in both 2025 patients; colonic crypt dropout ("paucity of colonic crypt glands") in I-4 |
| Chronic gastritis / oxyntic atrophy | HP:0002582 (Atrophic gastritis) | From infancy | Most described patients | Chronic inflammation of stomach, duodenum and colon (PMID 29909964); oxyntic atrophy in I-4; "severe gastric atrophy" in both 2025 patients |
| Enterochromaffin-like (ECL) cell hyperplasia | No HP term confirmed | — | 3 of the 2021 cohort (I-2, I-3, I-4) | Zhang 2021, Fig. 4B |
| Colitis / colonic inflammation | HP:0002583 (Colitis) | — | Common | All reports; more neutrophils in biopsies (PMID 38697357) |
| Corneal clouding | HP:0007957 (Corneal opacity) | Congenital, bilateral | ≥1 (I-4) | Zhang 2021 |
| Microcornea | HP:0000482 (Microcornea) | Congenital, bilateral | 2 (I-2, I-4) | Zhang 2021 |
| Iris coloboma, iridocorneal adhesions, congenital cataract | HP:0000612 (Iris coloboma); HP:0000519 (Developmental cataract) | Congenital | 1 (I-3) | Zhang 2021 |
| Esotropia | HP:0000565 (Esotropia) | Infancy | 1 | I-4, sensory esotropia of more than 50 prism diopters |
| Atypical genitalia / 46,XX testicular disorder of sex development | HP:0000062 (Ambiguous genitalia) | Congenital | 1 (I-4) | Zhang 2021; panel testing of other sex-development genes was negative |
| Metabolic acidosis | HP:0001942 (Metabolic acidosis) | Neonatal | 1 (I-4; bicarbonate 9 mmol/L) | Zhang 2021 |
| Iron deficiency anemia | HP:0001891 (Iron deficiency anemia) | Childhood | 1 | Zhang 2021 |
| Osteoporosis with low-trauma fractures | HP:0000939 (Osteoporosis); HP:0002756 (Pathologic fracture) | Childhood | 2/2 in the 2025 report | PMID 40221090: "a previously unreported feature" |
| Gastric metaplasia, adenoma, low- then high-grade dysplasia | No HP term for gastric adenoma | Found at age 9 years | 1/2 in the 2025 report | PMID 40221090. Somatic TP53 and CTNNB1 p.Ser37Phe variants in the lesion |
| Low plasma citrulline (marker of reduced enterocyte mass) | No HP term confirmed | — | 2/2 in the 2025 report | PMID 40221090 |
| Dependence on parenteral nutrition | No HP term confirmed | Chronic | Most patients. One patient weaned at 1 year (Zhang 2021) | — |

**Quality of life:** no EQ-5D, SF-36 or other quality-of-life studies exist. Ongoing parenteral nutrition, oral aversion (I-4), vision loss from corneal opacity, and growth failure (I-2 weight z −2.92 at age 6) all point to a heavy burden of illness. This is inferred, not measured.

---

## 4. Genetic and molecular information

**Gene:** WNT2B (HGNC:12781), a secreted Wnt ligand. The mutation-carrying transcript was NM_024494.2 or .3 in the papers retrieved.

| Variant | Type | Zygosity / patient | Source |
|---|---|---|---|
| c.205C>T, p.Arg69* | Nonsense | Homozygous (2018 cohort) | Listed in Zhang 2021 (PMID 33526876) |
| c.313C>T, p.Arg105* | Nonsense | Homozygous (2018 cohort) | Same |
| c.423del, p.Phe141fs | Frameshift | Compound heterozygous, I-4; inherited from the mother. ClinVar VCV000984423 | PMID 33526876 |
| c.722G>A, p.Gly241Asp | Missense | Compound heterozygous, I-4; de novo or paternal. ClinVar VCV000984424 | PMID 33526876 |
| c.409C>T, p.Arg137* | Nonsense; no protein detected in HEK293T cells | Compound heterozygous, P1 | PMID 40221090 |
| c.794T>C, p.Leu265Pro | Missense | Compound heterozygous, P1 | PMID 40221090 |
| c.681G>A, p.Thr227= | Synonymous, but alters splicing: retains 18 intronic bp and inserts 6 amino acids | Homozygous, P2 | PMID 40221090 |

- **Classification:** these are disease-causing variants in the published reports. I did not retrieve ClinVar ACMG classifications.
- **Allele frequency:** the 2021 study filtered variants at gnomAD allele frequency below 0.001. No frequency for any individual variant was retrieved.
- **Origin:** all germline. Somatic TP53 and CTNNB1 p.Ser37Phe variants were found only in the dysplastic gastric lesion (PMID 40221090).
- **Functional effect:** loss of function. For Gly241Asp, the authors predict (by modeling, not experiment) that it disrupts palmitoylation at the nearby Ser243 and prevents Frizzled binding. RNAscope showed WNT2B mRNA absent in a nonsense patient and "significantly decreased" in I-4 (PMID 33526876).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

There are no toxic, lifestyle or infectious causes. Enteral (dietary) intake brings on the osmotic diarrhea (Zhang 2021). In mice, chemical injury (DSS, AOM) unmasks the phenotype (PMIDs 38697357, 42358516).

---

## 6. Mechanism and pathophysiology

### Causal chain
1. **Biallelic WNT2B loss-of-function variants** (nonsense, frameshift, splice-altering, or missense predicted to prevent palmitoylation) **result in** no WNT2B ligand, or a non-functional one, in the intestinal mesenchyme and lamina propria. RNAscope in normal colon shows WNT2B in lamina propria, stroma and crypts (PMID 33526876).
2. **This leads to** reduced Wnt signaling in the stem-cell niche and **loss of intestinal stem cell number and function**. Patients show "diminished OLFM4" staining and their enteroids cannot be expanded (PMID 29909964). OLFM4, LGR5 and AXIN2 are almost undetectable in gastric biopsies (PMID 40221090).
   - Mice show the same direction of change: Lgr5 is about 40% lower in small intestine and about 10-fold lower in colon (PMID 38697357).
   - CHIR-99021 (CHEBI:91091, a GSK3 inhibitor) does **not** rescue patient enteroids, while recombinant WNT2B keeps them alive but does not expand them (PMID 29909964). This suggests WNT2B acts through more than a simple canonical β-catenin input; this reading is inferred.
3. **Branch A, epithelial architecture and transport.** Fewer stem cells and a defective mesenchymal niche **lead to** abnormal crypts and villi, crypt dropout, mislocalized Paneth cells, and loss of apical NHE3 and DRA transporters (PMID 40221090). Apical digestive-protein trafficking is also altered (PMID 43145394).
   - These changes **result in** reduced absorptive capacity, low citrulline, and **osmotic, non-substrate-specific diarrhea with fat malabsorption**, which **leads to** failure to thrive and parenteral nutrition dependence.
   - Recombination experiments in organoids show that WNT2B-deficient mesenchyme disrupts the epithelium more than deficient epithelium does (BMC Biol 2026, PMID 43145394). This shows the requirement comes mainly from the mesenchyme (non-cell-autonomous).
4. **Branch B, inflammation.** WNT2B loss **leads to** higher epithelial and mucosal CXCR4 and IL6, IL-1β and CCL2 *(tool summary; check against the full text)*, more neutrophils in human biopsies, and more severe colitis after injury in mice (PMID 38697357). This contributes to the chronic gastritis, duodenitis and colitis seen on histology (PMID 29909964).
5. **Branch C, gastric mucosa.** Loss of the niche **leads to** oxyntic/gastric atrophy, ECL hyperplasia and antral (MUC5AC) metaplasia. Over the long term this may progress to adenoma and dysplasia, with somatic CTNNB1 p.Ser37Phe reactivating Wnt/β-catenin signaling in the lesion (PMID 40221090; the causal link is inferred from one patient). Mouse data on colorectal tumor burden support a tumor-suppressive role (PMID 42358516).
6. **Branch D, development outside the gut.** WNT2B loss during eye and gonad development **is associated with** anterior-segment dysgenesis (microcornea, corneal opacity, coloboma) and, in one patient, 46,XX testicular disorder of sex development (PMID 33526876). The mechanism has not been shown.
7. **Bone.** Osteoporosis with fractures (PMID 40221090). Whether this is direct or secondary to malabsorption and parenteral nutrition is unknown.

### Ontology terms for the mechanism
- **Pathway / biological process (GO):** GO:0060070 (canonical Wnt signaling pathway); GO:0005109 (frizzled binding); GO:0019827 (stem cell population maintenance); GO:0060575 (intestinal epithelial cell differentiation); GO:0006954 (inflammatory response).
- **Protein dysfunction:** loss of a secreted ligand. Palmitoylation is predicted to be disrupted for Gly241Asp.
- **Cell types (CL):** CL:0002250 (intestinal crypt stem cell); CL:4047023 (intestinal lamina propria fibroblast), the source of WNT2B in the niche; CL:0000510 (paneth cell); CL:0019033 (enterocyte); CL:0000775 (neutrophil); CL:0000504 (enterochromaffin-like cell).

### Molecular profiling
- Patient enteroids: LEF1 about 10-fold higher and TLR4 about 100-fold lower (PMID 29909964).
- Patient enteroid proteomics: altered apical digestive proteins (PMID 43145394).
- A 2023 report on WNT2B-deficient human intestinal organoids found abnormal epithelial organization and an increased mesenchymal gene signature (PMID 37131772; seen as a search-result snippet only).
- No single-cell, spatial transcriptomic or CRISPR-screen data specific to the disease were found.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - UBERON:0002108 (small intestine), including the duodenum.
  - UBERON:0001155 (colon).
  - UBERON:0000945 (stomach).
- **Tissue level:**
  - UBERON:0001983 (crypt of Lieberkuhn), the site of stem cell loss.
  - UBERON:0000030 (lamina propria), the site of WNT2B expression.
- **Secondary organs:**
  - UBERON:0000964 (cornea), affected bilaterally.
  - UBERON:0000991 (gonad).
  - Bone.
- **Subcellular level:** extracellular WNT2B ligand. GO:0005615 "extracellular space" was not confirmed in OLS, so I give no CURIE for it. Apical brush-border transporters are lost in enterocytes.
- **Body systems:** digestive (primary), visual, reproductive and skeletal.
- **Laterality:** eye findings are bilateral.

---

## 8. Temporal development

- **Onset:** congenital or neonatal, within the first days to weeks of life.
- **Course:** chronic and lifelong. Most patients remain largely dependent on parenteral nutrition, though one weaned at 1 year (PMID 33526876).
- **Progression:** gastric atrophy and metaplasia can progress to adenoma with high-grade dysplasia by late childhood (age 9 to 13 years) (PMID 40221090). The 2025 paper gives conflicting ages for the resection (10 in a figure legend, 13 in the text).
- **Disease stages, remission, critical periods:** no formal staging exists and no spontaneous remission is reported. The neonatal period, when fluid and acid–base status must be managed, is the critical window.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Families included homozygous patients and compound heterozygous patients; in I-4, the frameshift came from the mother.
- **Prevalence and incidence:** unknown; about 6 patients have been published worldwide.
- **Penetrance and expressivity:** penetrance appears complete for the gut disease. Expressivity outside the gut varies: eye, gonad and bone involvement differ between patients.
- **Anticipation, mosaicism, founder effects:** none reported. Consanguinity in the original families could not be confirmed from the abstract I retrieved.
- **Carrier frequency:** not established.
- **Demographics:**
  - Ancestry: one patient was of Haitian descent (Zhang 2021). The 2025 patients were from a French cohort, inferred from the corresponding author's affiliation.
  - Sex: at least 4 of 6 patients were female (I-4 and both 2025 patients). I could not reliably extract the sexes of the original 2018 patients.

---

## 10. Diagnostics

- **Genetic testing:** whole-exome sequencing (NCIT:C101295, Whole Exome Sequencing) of parent–child trios found the original variants (PMID 29909964). WNT2B is on congenital diarrhea and intestinal failure panels (Genomics England panel 514; [PanelApp Australia](https://panelapp-aus.org/panels/89/gene/WNT2B/)).
  - RNA studies are useful for synonymous or splice variants, as shown with c.681G>A (PMID 40221090).
  - Chromosomal microarray, karyotyping, FISH, mitochondrial and repeat-expansion testing are not relevant. The exception is karyotype and SRY testing when genitalia are atypical.
- **Biopsy and histology:**
  - Chronic inflammation of stomach, duodenum and colon.
  - Reduced OLFM4 staining.
  - Oxyntic atrophy and ECL hyperplasia.
  - Colonic crypt dropout.
  - Mislocalized Paneth cells.
  - Absent apical NHE3/DRA, with sucrase-isomaltase and DPPIV preserved.
- **Laboratory:**
  - Low plasma citrulline.
  - Metabolic acidosis.
  - Stool studies consistent with osmotic diarrhea (stool values were not retrieved).
- **Eye examination:** slit lamp, to look for microcornea, corneal opacity and coloboma.
- **Differential diagnosis:** other congenital diarrheas and enteropathies, such as microvillus inclusion disease, tufting enteropathy, congenital chloride diarrhea, enteroendocrine deficiency, and autoimmune or IPEX enteropathy. I-4 was first treated for presumed autoimmune enteropathy (Zhang 2021). Features that point to WNT2B deficiency are eye dysgenesis together with gastric atrophy. These distinguishing features are inferred from the case reports.
- **Screening:** there is no newborn screening. Cascade or carrier testing of relatives is possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no survival data exist and no deaths were reported in the text I could retrieve. I did not obtain 2018 patient outcomes.
- **Morbidity:**
  - Long-term parenteral nutrition dependence, with its associated risks (line infections, liver disease). These risks are general to parenteral nutrition and were not reported specifically for WNT2B deficiency.
  - Growth failure.
  - Vision impairment.
  - Osteoporotic fractures.
  - Risk of gastric neoplasia. The 2025 authors note that "Gastrointestinal malignancies have not been previously reported in WNT2B-deficient patients."
- **Prognostic factors:** none established.

---

## 12. Treatment

Treatment is supportive only; there are no disease-specific drugs.

| Intervention | NCIT term | Notes |
|---|---|---|
| Parenteral nutrition | NCIT:C29484 (Total Parenteral Nutrition) | Mainstay of care, with acetate added for acidosis (PMID 33526876; PMID 40221090) |
| Gastrostomy enteral feeding | — | Cow's milk-based formula worked best in the 2021 cohort. Elemental formula did not reduce stool frequency |
| Immunosuppression (methylprednisolone; sirolimus, CHEBI:9168) | — | Tried for presumed autoimmune enteropathy; response was inconsistent and both were stopped by 5 months (Zhang 2021) |
| Endoscopic mucosal resection of gastric adenoma | — | P1 (PMID 40221090) |
| Intestinal rehabilitation and transplant | NCIT:C157887 (Intestinal Rehabilitation and Transplant) | No WNT2B-specific transplant outcomes retrieved |

- **Experimental approaches:** in organoid experiments, recombinant WNT2B partly sustained patient enteroids (PMID 29909964), which points to ligand replacement or niche restoration as a possible future therapy. No clinical trials were found.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240, Genetic Counseling) for carrier parents, who face a 25% recurrence risk in each pregnancy. Prenatal or preimplantation testing is possible once the familial variants are known; this follows from general recessive-inheritance principles and is not WNT2B-specific guidance.
- **Tertiary prevention (proposed):**
  - Endoscopic surveillance for gastric metaplasia and dysplasia, based on PMID 40221090. This is an author-suggested inference, not a guideline.
  - Bone health monitoring.
  - Eye care.
- **Vaccination, public health and prophylaxis:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring animal disease has been reported; I did not search OMIA.
- **Orthologs:** mouse Wnt2b in NCBITaxon:10090 (Mus musculus). Human is NCBITaxon:9606 (Homo sapiens).
- **Conservation:** Wnt2/Wnt2b act from the mesoderm through β-catenin in the foregut endoderm to specify lung progenitors. Wnt2b knockout mice "did not display an overt lung phenotype", but Wnt2/Wnt2b double knockouts have complete lung agenesis (Goss et al. 2009, Dev Cell; I found it via search and did not retrieve the PMID). This l

Continuing from section 14 (the report above rendered up to the mouse ortholog note):

## 14. Other species and natural disease (continued)

- **Comparative biology:** mouse Wnt2b knockouts have an essentially normal intestine at baseline, unlike the severe human phenotype. The human-specific severity is a recurring theme — the 2026 BMC Biology paper (PMID 43145394) concludes that human organoids model intestinal disorders that murine models do not fully reproduce.
- **Evolutionary conservation:** WNT2B is a conserved Wnt ligand acting via Frizzled/β-catenin across vertebrates; its developmental roles (lung, foregut) are conserved in mouse.
- **Zoonosis / cross-species transmission:** not applicable (non-infectious genetic disease).

## 15. Model organisms

- **Mouse (NCBITaxon:10090):** a floxed *Wnt2b* allele crossed to Cre to make a constitutive knockout is the main model (O'Connell 2024, PMID 38697357). *(Strain background, viability and fertility were not confirmed in text I could read.)*
  - **Phenotype recapitulation:** partial. Baseline intestinal histology, Paneth and goblet cells, and crypt proliferation are normal, so the model does **not** reproduce the human neonatal enteropathy. It does reproduce reduced Lgr5/ISC marker expression (about 40% lower in small intestine, roughly 10-fold lower in colon) and, after DSS, enhanced colitis with increased CXCR4/IL6 — matching the inflammatory arm of the human disease.
  - **Cancer models:** AOM and AOM/DSS in *Wnt2b* knockout mice give increased tumor burden, dysplasia-to-adenocarcinoma progression, bleeding and rectal prolapse (PMID 42358516; preprint DOI 10.1101/2025.08.21.671161) — consistent with the gastric dysplasia seen in a human patient.
  - **Limitation:** the species gap in baseline phenotype is the central limitation.
- **Human iPSC-derived intestinal organoids / enteroids:** the model that best captures the human disease — failed enteroid expansion, loss of OLFM4/single-lumen architecture, altered apical transporter trafficking, and the mesenchyme-dominant requirement shown by recombination experiments (PMIDs 29909964, 40221090, 43145394). Related preprints extend this to esophagoids.
- **Resources:** no MGI/IMPC WNT2B-specific repository entries were retrieved in this session.

---

### Closing notes on completeness and evidence
- **Best-supported, verbatim-confirmed facts:** gene identity and locus (HGNC REST); MONDO/OMIM/MedGen identifiers and the OMIM definition; all ontology CURIEs in this report (OLS); the 2018 abstract (Europe PMC); the 2021 patient I-4 clinical/variant details (Europe PMC partial full text); the 2025 patient findings (PMC page text).
- **Marked as tool-summary, needs full-text verification:** the *Wnt2b* knockout mouse strain origin, viability, and some cytokine/organoid specifics in PMID 38697357.
- **Not retrievable this session (blocked hosts):** the 2018 full text (per-patient ancestry/consanguinity/outcomes), OMIM clinical synopsis, the bioRxiv mesenchymal-WNT2B preprint, and PMID 37131772 (seen only as a search snippet). No Orphanet, ICD, or quality-of-life/epidemiology data exist or were found.

**Key sources:** [PMID 29909964 / PMC6035368](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6035368) · [PMID 33526876 / PMC8187348](https://pmc.ncbi.nlm.nih.gov/articles/PMC8187348/) · [PMID 38697357 / PMC11217757](https://pubmed.ncbi.nlm.nih.gov/38697357/) · [PMID 40221090 / PMC12288505](https://pmc.ncbi.nlm.nih.gov/articles/PMC12288505/) · [MedGen C4748517](https://www.ncbi.nlm.nih.gov/medgen/C4748517) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/514/gene/WNT2B/) · [LOVD disease #05858](https://databases.lovd.nl/shared/diseases/05858)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "Mus musculus", "Mouse"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618168` (2 mentions)

46 of 49 terms resolved to a current term; the rest could not be looked up either way.