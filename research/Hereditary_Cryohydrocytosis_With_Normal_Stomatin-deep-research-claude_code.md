---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T12:15:08.393507'
end_time: '2026-12-31T12:22:12.111880'
duration_seconds: 423.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Cryohydrocytosis With Normal Stomatin
  mondo_id: MONDO:0008494
  category: Mendelian
  causal_genes: SLC4A1
  omim_id: OMIM:185020
  synonyms: CHC; stomatocytosis, cold-sensitive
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
  web_search_requests: 4
  num_turns: 17
  total_cost_usd: 1.121853085
  session_id: fc2c90be-ec0b-4719-886a-c4b8578aa2cc
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 101
  retrieval_calls: 99
  assistant_text_blocks: 3
citation_count: 11
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 12
  relevance_assessed: 27
  on_topic: 19
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 30
  labels_variant: 1
  not_configured: 4
  not_configured_terms:
  - OMIM:185020
  - Orphanet:398088
  - ORPHA:398088
  - MIM:185020
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Cryohydrocytosis With Normal Stomatin
- **MONDO ID:** MONDO:0008494 (if available)
- **Causal gene(s):** SLC4A1
- **OMIM:** OMIM:185020
- **Synonyms:** CHC; stomatocytosis, cold-sensitive
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Cryohydrocytosis With Normal Stomatin** covering all of the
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

Status: I have the OMIM data and the list of PubMed papers. Next I'm getting the abstracts of the key papers and checking ontology IDs.

Each fragment below is copied from the Europe PMC abstractText field I fetched earlier. Each is under 125 characters, and every fragment is marked as a verbatim quote.

**PMID 16227998**
- "a series of single amino-acid substitutions in the intramembrane domain of the erythrocyte band 3 anion exchanger, AE1."
- "convert the protein from an anion exchanger into an unregulated cation channel."

Amino-acid substitutions named in this abstract: none. The abstract refers only to "single amino-acid substitutions" in general terms and gives no specific residue changes.

**PMID 20015879**
- "these mutations may convert the anion exchanger into a non-selective cation channel."
- "the patient's cells have abnormally high activities of the cation-proton exchanger and the K(+),Cl(-) co-transporter"

**PMID 21255002**
- "We report two patients, one showing a novel cryohydrocytosis variant (Ser762Arg in SLC4A1)"
- "the cation leak in SAO is indistinguishable from that in cryohydrocytosis"

**PMID 11442486**
- "Both show a mild stomatocytic anaemia with Hb levels of 12-16 g/dl and reticulocyte counts of 4.3-24%"
- "very marked autohaemolysis at refrigerator temperatures and pseudohyperkalaemia"

**PMID 10554820**
- "The cells show a 5-6-fold increase in passive permeability at 37 degrees C"
- "the minimum in the passive permeability, which is seen in normal cells at 8-10 degrees C"

**PMID 10050708**
- "intracellular Na and K levels of 41-48 and 44-53 mmol/(l cells) respectively"
- "No protein or lipid abnormality was found in the membrane of these cells."

**PMID 12930402**
- "the red cell membrane is abnormally permeable to Na and K+"
- "very markedly ameliorated this overnight lysis"

**PMID 15142123**
- "the profile was flat between 37 degrees C and about 32 degrees C"
- "All pedigrees showed an abnormality in the temperature dependence of the 'passive leak' of the membrane to K(+)."

**PMID 19261491**
- "results from amino acid substitutions in the membrane domain of band 3"
- "These substitutions appear to convert band 3 from an anion exchanger into a cation channel."

None of these nine abstracts mentions stomatin.

# Hereditary Cryohydrocytosis With Normal Stomatin (MONDO:0008494; OMIM #185020; gene: SLC4A1)

**Scope.** This report covers **MONDO:0008494 (cryohydrocytosis)**, OMIM #185020. The causal gene is ***SLC4A1*** (HGNC:11027, which encodes erythrocyte band 3, also called anion exchanger 1 or AE1). A different disease, **MONDO:0012143 (hereditary cryohydrocytosis with reduced stomatin)**, OMIM 608885, is caused by *SLC2A1*/GLUT1 and has neurological features. It is mentioned here only as a differential diagnosis.

**What could and could not be retrieved:**
- PubMed web pages were blocked by a cookie wall. Abstracts came instead from Europe PMC records. Where they are marked "verbatim", quotes are copied from those records and kept to 125 characters or fewer; longer abstract content is paraphrased.
- Parts of the OMIM 109270 allelic-variant text and the OMIM Animal Model section came only from automated summaries. These are labelled "(unverified)".
- No prevalence data, gnomAD frequencies, ClinVar classifications, clinical trials or QoL instruments were retrieved. Those gaps are noted in the relevant sections.

---

## 1. Disease Information

**Overview.** OMIM describes cryohydrocytosis (CHC) as an exceedingly rare, mild stomatocytic haemolytic state with hyperbilirubinaemia. Its main features ([OMIM 185020 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/185020)):
- red cells lyse when stored at 4 °C;
- cation permeability is raised at 37 °C;
- cells take up sodium in the cold;
- patients have fatigue, mild anaemia and **pseudohyperkalaemia** from potassium leaking out of red cells.

The red cells are cation-leaky, and the leak worsens when cells are cooled. Flatt & Bruce (2018, PMID 29713289) explain the name: "Cryohydrocytosis (CHC) is so named because of the temperature-dependence of the cation leak" (verbatim, [PMC5911802](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911802)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0008494 (cryohydrocytosis). OLS lists the xrefs OMIM:185020 and Orphanet:398088 |
| OMIM | #185020 "Cryohydrocytosis; CHC"; gene OMIM *109270 |
| Orphanet | ORPHA:398088 (via the MONDO xref and [Pharos](https://pharos.nih.gov/idg/diseases/MIM:185020)) |
| GARD | 10184 ([GARD](https://rarediseases.info.nih.gov/diseases/10184/cryohydrocytosis)) |
| Parent class | MONDO:0020102 (hereditary stomatocytosis) |
| ICD-10/ICD-11, MeSH | Not retrieved. No disease-specific code was confirmed. |

**Synonyms:** CHC; stomatocytosis, cold-sensitive; "cryohydrocytosis form of hereditary stomatocytosis"; band 3 cryohydrocytosis. Variant names include "familial pseudohyperkalaemia Cardiff" (described as "a mild version of cryohydrocytosis", PMID 11918557, title only) and HSt Blackburn.

**Data source type.** All evidence is aggregated from case reports and family pedigrees, mostly British. There are no registry or EHR cohorts.

## 2. Etiology

**Cause.** The disease is caused by heterozygous germline missense mutations in the transmembrane domain of band 3/AE1 (*SLC4A1*).

Bruce et al. 2005 (PMID 16227998, *Nat Genet*) described "a series of single amino-acid substitutions in the intramembrane domain of the erythrocyte band 3 anion exchanger, AE1" (verbatim).

According to OMIM, that study covered 11 dominant haemolytic-anaemia pedigrees (3 spherocytic, 8 stomatocytic) with **normal stomatin levels**. It found 5 heterozygous missense mutations that segregated fully with disease. Within the 8 CHC families, 3 mutations were found (109270.0033–.0035) ([OMIM 185020](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/185020), [OMIM 109270](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/109270)).

**Genetic risk factors:**
- The *SLC4A1* variants themselves (see §4).
- Family history consistent with autosomal dominant inheritance.
- De novo cases occur. The Zurich H734R patient had no affected relatives (PMID 20015879; [Haematologica](https://www.haematologica.org/content/95/2/189)).

**Environmental factors and gene–environment interaction:**
- **Cold** is the main interacting factor. In vitro, cold exaggerates the leak and causes lysis. Haines et al. (PMID 11442486) report "very marked autohaemolysis at refrigerator temperatures and pseudohyperkalaemia" (verbatim).
- **Sample handling** affects the result. Cooling blood to room temperature, and delay before separating the cells, produce artefactual hyperkalaemia (PMID 7831176, paraphrased; PMID 10050708).
- In vivo, no environmental risk factor has been shown to trigger haemolysis.
- **Splenectomy** acts as an iatrogenic risk modifier for thrombosis (see §11).

**Protective factors:** None identified. No modifier genes have been reported.

## 3. Phenotypes

| Phenotype | HPO | Type | Onset / course | Frequency / severity, with evidence |
|---|---|---|---|---|
| Stomatocytosis | HP:0004446 (Stomatocytosis) | Lab/film | Congenital, stable | Common but not universal. In Gore 2004, only the Darlington pedigree had frank stomatocytes ([OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/185020); PMID 15142123) |
| Haemolytic anaemia (mild, often compensated) | HP:0001878 (Hemolytic anemia) | Sign/lab | Childhood to adult, chronic | "mild stomatocytic anaemia with Hb levels of 12-16 g/dl and reticulocyte counts of 4.3-24%" (PMID 11442486, verbatim). The index case of Miller 1965 had moderately severe haemolysis (PMID 14296416) |
| Reticulocytosis | HP:0001923 (Reticulocytosis) | Lab | Chronic | 4.3–24% (PMID 11442486) |
| Pseudohyperkalaemia | HP:4000194 (Pseudohyperkalemia) | Lab artefact | Lifelong, temperature- and time-dependent | Characteristic finding (PMIDs 10050708, 11442486, 15142123) |
| Hyperbilirubinaemia / jaundice | HP:0002904 (Hyperbilirubinemia); HP:0000952 (Jaundice) | Sign/lab | Childhood onset in the 1965 case (jaundice from age 13) | Part of the OMIM description |
| Splenomegaly | HP:0001744 (Splenomegaly) | Sign | Childhood to adult | Reported in the Miller and Zurich cases ([OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/185020)) |
| Fatigue | HP:0012378 (Fatigue) | Symptom | Chronic | Part of the OMIM description; frequency unknown |
| Spherocytes / macrospherocytes after cold storage | HP:0004444 (Spherocytosis) | Lab | In vitro | Cold storage caused marked osmotic fragility and macrospherocytosis (PMID 11442486, paraphrased) |
| Increased osmotic fragility (cold-stored cells) | HP:0005502 (Increased red cell osmotic fragility) | Lab | In vitro | PMID 11442486 |
| Thrombosis / pulmonary embolism (mainly after splenectomy) | HP:0002204 (Pulmonary embolism); HP:0002625 (Deep venous thrombosis) | Complication | Adult | Blackburn proband had multiple pulmonary emboli after splenectomy (PMID 7831176; OMIM). Gore 2004 linked the "shallow-slope" profile to thrombosis even without splenectomy |
| Pulmonary hypertension | HP:0002092 (Pulmonary arterial hypertension) | Complication | Adult | Blackburn proband died at age 51; OMIM attributes this to likely post-splenectomy thrombotic disease |

- **No neurological features:** OMIM states that, unlike stomatin-deficient CHC, *SLC4A1* cases have no neurological problems.
- **Quality of life:** No QoL instruments or data were retrieved. The main burdens appear to be fatigue, mild anaemia and diagnostic confusion from spurious hyperkalaemia.

## 4. Genetic / Molecular Information

**Gene.** *SLC4A1*, HGNC:11027, "solute carrier family 4 member 1 (Diego blood group)", located at 17q21.31, OMIM 109270 ([HGNC REST](https://rest.genenames.org/fetch/symbol/SLC4A1)).

**Pathogenic variants.** All are heterozygous germline missense changes.

| Variant | Band 3 name | Phenotype | IDs | Notes |
|---|---|---|---|---|
| p.Ser731Pro (S731P) | Hemel (also Watford, Bushey, Milton Keynes) | Classic CHC | OMIM 109270.0033; rs863225461 (unverified summary) | Several unrelated British families (PMID 16227998; PMC5911802 Table 1) |
| p.His734Arg (H734R) | Hurstpierpoint / Zurich | Classic CHC | 109270.0034; rs863225462 (unverified) | Includes the de novo Zurich patient (PMID 20015879). Flatt & Bruce's text says "His734Gln", but their Table 1 lists His734Arg |
| p.Leu687Pro (L687P) | Blackburn (also Darlington, Bergen, St Etienne) | HSt "shallow-slope" variant of CHC | 109270.0035; rs863225463 (unverified) | Initially reported as spherocytosis with pseudohyperkalaemia |
| p.Ser762Arg (S762R) | — | CHC (stomatocytes plus spherocytes) | — | "a novel cryohydrocytosis variant (Ser762Arg in SLC4A1)" (PMID 21255002, verbatim) |
| p.Asp705Tyr, p.Arg760Gln (R760Q; 109270.0028, rs121912755) | Eastbourne; Prague II / Cricklewood | Spherocytosis with low-temperature leak (allelic disorder, not classic CHC) | — | PMID 16227998; OMIM |
| p.Arg730Cys, p.Glu758Lys, p.Gly796Arg | Stanford; New Haven; Ceinge | Related cation-leaky stomatocytic phenotypes | PMIDs 21209359, 19907019, 19644137 | Reviewed in PMC5911802 |

Flatt & Bruce (2018) note that "all of the band 3 HSt mutations identified so far occur within the transmembrane domain between spans 8 and 12" ([PMC5911802](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911802)).

**Other variant information:**
- **ACMG classifications:** ClinVar records exist (for example RCV000202410, RCV000202413, RCV000202408; from an unverified summary), but their current classifications were not retrieved.
- **Allele frequencies:** gnomAD frequencies were not retrieved. These variants are expected to be absent or ultra-rare, but this was not verified.
- **Functional consequence:** The variants cause a combined loss and gain of function. Anion exchange is lost: "the mutant band 3 proteins were unable to transport anions even when expressed in the RBC membrane" ([PMC5911802](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911802)). A monovalent cation leak is gained, which fits dominant expression in heterozygotes.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported. Not applicable.

**Allelic disorders of *SLC4A1*:** Southeast Asian ovalocytosis (MONDO:0008165), spherocytosis type 4, and distal renal tubular acidosis.

## 5. Environmental Information

- **Temperature (cold) and ex vivo storage** are the only environmental modifiers documented, and they act mainly in vitro (see §2).
- **Anticoagulant and storage medium:** CHC cells lysed overnight on ice in heparin or EDTA. CPDa "very markedly ameliorated this overnight lysis" (PMID 12930402, verbatim). This is relevant to sample handling and to donated or banked blood.
- **Lifestyle, toxins, infection:** None implicated. Infection is not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous missense mutation in the band 3 membrane domain (spans 8–12) **leads to** expression of a misfolded band 3 protein that still reaches the red cell membrane. Band 3 abundance is roughly 74–82% of normal for S731P and H734R ([PMC3163022](https://pmc.ncbi.nlm.nih.gov/articles/PMC3163022)).
2. The mutant band 3 **loses** Cl⁻/HCO₃⁻ exchange. 36Cl influx is abolished when the mutants are expressed in oocytes (PMC3163022, PMID 16227998).
3. In parallel, it **results in** an abnormal monovalent cation (Na⁺/K⁺) leak. The leak is about 4× normal at 37 °C for classic CHC and much larger in the cold: "this leak becomes much more pronounced when the cells are cooled to below 10°C" ([PMC5911802](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911802)). The normal U-shaped temperature curve, with its minimum at 8–10 °C, is shifted (PMID 10554820).
   - **Branch A, the "channel" hypothesis** (in vitro, oocytes): the substitutions "convert the protein from an anion exchanger into an unregulated cation channel" (PMID 16227998, verbatim).
   - **Branch B, the "activation of carriers" hypothesis** (patient red cells): the H734R patient's cells had normal cation conductance but "abnormally high activities of the cation-proton exchanger and the K(+),Cl(-) co-transporter" (PMID 20015879, verbatim). Patch-clamp recordings of R730C and H734R cells did not show increased conductance (PMC3163022).
   - Barneaud-Rocca et al. (2011) state that the two hypotheses are "not exclusive" (PMC3163022).
4. The cation leak **leads to** compensatory upregulation of the Na⁺/K⁺-ATPase. In the H734R patient, K⁺ leak was about 8-fold normal and pump activity 2–3-fold normal ([Haematologica](https://www.haematologica.org/content/95/2/189)).
5. Pump–leak imbalance **results in** abnormal intracellular cation content. One family had intracellular Na and K of "41-48 and 44-53 mmol/(l cells)" (PMID 10050708, verbatim). Bogdanova et al. concluded that red cell dehydration, producing high-density cells, is the primary event in vivo ([OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/185020)). The cells form stomatocytes.
6. Altered volume and deformability **lead to** reduced red cell survival, probably through splenic clearance. This step is inferred: it is supported by splenomegaly and partial response to splenectomy, but was not shown directly. The result is compensated haemolysis, reticulocytosis, hyperbilirubinaemia and splenomegaly.
7. **Ex vivo branch:** cooling to ≤ room temperature inhibits the pump while the leak continues or increases. This **results in** K⁺ loss into plasma (pseudohyperkalaemia), Na⁺ gain, swelling and cold lysis (PMIDs 10050708, 12930402).
8. **Thrombotic branch** (association, mechanism not established): after splenectomy, abnormal cells persist in the circulation and are associated with venous thromboembolism and pulmonary hypertension (PMIDs 7831176, 15142123).

**Process categories:**
- **Molecular:** loss of anion exchange together with a gained cation leak. This is a membrane transport defect; no signalling pathway is primarily involved.
- **Immune and inflammatory involvement:** none described.
- **Omics:** no transcriptomic, proteomic, single-cell or other omics studies were retrieved.

**Suggested terms:**
- **GO:** GO:1902476 (chloride transmembrane transport), GO:0015701 (bicarbonate transport), GO:0006813 (potassium ion transport), GO:0006884 (cell volume homeostasis), GO:0070417 (cellular response to cold), GO:0034101 (erythrocyte homeostasis), GO:0005886 (plasma membrane).
- **CL:** CL:0000232 (erythrocyte), CL:0000558 (reticulocyte).
- **CHEBI:** CHEBI:29103 (potassium(1+)), CHEBI:29101 (sodium(1+)), CHEBI:17996 (chloride), CHEBI:17544 (hydrogencarbonate).

## 7. Anatomical Structures Affected

- **Primary site:** circulating erythrocytes, CL:0000232 (erythrocyte), in UBERON:0000178 (blood).
- **Secondary sites:**
  - UBERON:0002106 (spleen): splenomegaly.
  - UBERON:0002371 (bone marrow): compensatory erythropoiesis (inferred).
  - Pulmonary vasculature: emboli and pulmonary hypertension after splenectomy.
- **Subcellular:** red cell plasma membrane (GO:0005886).
- **Lateralization:** not applicable (systemic disorder).

## 8. Temporal Development

- **Onset:** congenital (germline). It is recognized in childhood or adulthood, often incidentally through pseudohyperkalaemia; the Zurich patient was diagnosed at 44 (OMIM).
- **Course:** chronic, lifelong and generally stable. No staging exists.
- **Remission:** splenectomy improved, but did not fully resolve, haemolysis in the 1965 case (OMIM).

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance). Variants segregate fully in families (PMID 16227998, via OMIM).
- **De novo cases:** documented (PMID 20015879).
- **Penetrance:** appears complete within the reported pedigrees, but data are limited.
- **Expressivity:** variable. Classic CHC (S731P, H734R), the shallow-slope Blackburn form (L687P) and milder forms such as "pseudohyperkalaemia Cardiff" differ in severity and in leak temperature profile (PMIDs 15142123, 11918557).
- **Anticipation, mosaicism, consanguinity:** none reported.
- **Prevalence and incidence:** no quantitative data were retrieved; OMIM calls it "exceedingly rare".
- **Geography:** most reported families are British. Swiss, Norwegian (Bergen) and French (St Etienne) cases are also listed (PMC5911802).
- **Sex ratio and carrier frequency:** not reported.

## 10. Diagnostics

**Laboratory clues and confirmatory tests:**
- Full blood count with reticulocytes, and a blood film for stomatocytes.
- Potassium measured in blood separated immediately at 37 °C versus delayed or cooled samples. A rise with time and cold indicates pseudohyperkalaemia.
- Red cell Na⁺/K⁺ content and the temperature dependence of K⁺ flux, which gives the CHC profile (PMIDs 10554820, 15142123). These are specialist tests.
- Cold-storage autohaemolysis and osmotic fragility (PMID 11442486).
- Red cell membrane SDS-PAGE showing **normal stomatin**. This separates CHC from stomatin-deficient CHC (PMID 10050708 found "No protein or lipid abnormality"; Bruce 2005 found normal stomatin, via OMIM).

**Genetic testing:**
- Sequencing of *SLC4A1*, either as a single gene or within an NGS red cell membrane/haemolytic anaemia panel. Such panels also cover *PIEZO1*, *KCNN4*, *RHAG*, *SLC2A1* and *SPTB*. Allegrini et al. 2023 (PMID 37516005, title only) illustrates NGS of these genes.
- WES/WGS are reasonable options for unresolved cases.
- CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.

**Differential diagnosis:**
- Dehydrated hereditary stomatocytosis/xerocytosis (*PIEZO1*, *KCNN4*).
- Overhydrated HSt (*RHAG*), where stomatin is secondarily deficient (PMC5911802).
- Stomatin-deficient CHC (*SLC2A1*): reduced stomatin, seizures and cataracts (PMIDs 21791420, 15180870).
- Familial pseudohyperkalaemia.
- Southeast Asian ovalocytosis, which has a leak "indistinguishable from that in cryohydrocytosis" (PMID 21255002, verbatim).
- Hereditary spherocytosis. The Blackburn family was first misdiagnosed as HS (PMID 7831176).
- True hyperkalaemia.

**Screening:** no newborn or population screening exists. Cascade testing of relatives is appropriate once a familial variant is known (standard practice; no disease-specific guideline was retrieved).

## 11. Outcome / Prognosis

- **Survival:** no survival data. Most patients have mild, compensated disease.
- **Main serious morbidity:** thromboembolism, especially after splenectomy. The Blackburn proband had multiple pulmonary emboli after splenectomy and died at 51 of pulmonary hypertension (OMIM; PMID 7831176).
- **Prognostic factors:** Gore et al. (2004) noted that patients with the "shallow-slope" K⁺ flux profile were prone to thrombosis even without splenectomy (OMIM).
- **Other complications:** iatrogenic harm from misreading pseudohyperkalaemia as true hyperkalaemia. Cholelithiasis is plausible in chronic haemolysis but was not documented in the retrieved sources.
- **Quality of life:** no QoL data.

## 12. Treatment

No disease-specific or approved therapy exists, and no clinical trials were found. Management is supportive:
- **Splenectomy (NCIT:C15328):** partially effective for haemolysis, but carries a documented risk of thromboembolism and pulmonary hypertension (PMID 7831176; OMIM). For the related PIEZO1 disorder, Flatt & Bruce state that "splenectomy is not recommended … because it often results in thrombo-embolic events", citing PMID 8639421. That statement concerns DHSt, but the same caution is commonly applied to cation-leak stomatocytoses.
- **Folic acid (NCIT:C510)** and **blood transfusion (NCIT:C15192):** standard options for haemolytic anaemia. No CHC-specific evidence was retrieved.
- **Anticoagulant agent (NCIT:C263):** may be used to treat thrombotic events. No CHC-specific trial evidence exists.
- **Laboratory management:** process potassium samples promptly at 37 °C to avoid wrongly treating pseudohyperkalaemia. For stored samples or blood, CPDa reduces cold lysis (PMID 12930402).
- **Pharmacogenomics, gene or cell therapy, RNA therapy:** none.

## 13. Prevention

- **Primary prevention:** none. Genetic counselling covers the 50% recurrence risk to offspring of an affected person. Prenatal or preimplantation testing is technically possible once the variant is known.
- **Tertiary prevention:**
  - avoid or carefully weigh splenectomy, because of thrombosis risk;
  - record the diagnosis so that pseudohyperkalaemia is recognized;
  - correct sample handling.
- No vaccination or public-health measures apply.

## 14. Other Species / Natural Disease

- **Natural CHC in animals:** no naturally occurring CHC-equivalent disease was retrieved.
- **Cattle (unverified, OMIM summary):** total hereditary band 3 deficiency (Inaba et al. 1996, PMID 8621763). This is a loss-of-protein spherocytic phenotype, not a cation-leak CHC.
- **Orthologs:** *SLC4A1* is conserved. Zebrafish has two paralogues, *slc4a1a* (retsina, erythroid) and *slc4a1b* ([search summary](https://www.zfin.org/ZDB-PUB-030408-10)). NCBI Gene IDs for the orthologs were not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

- **Mouse** (NCBITaxon:10090 (Mus musculus)), unverified OMIM summary: erythroid band 3 knockout mice show spherocytosis and severe haemolysis with a normal membrane skeleton (Southgate 1996, PMID 8841202; Peters 1996, PMID 8808627). These are null models; they do not reproduce the dominant missense cation leak.
- **Zebrafish** *retsina*: an *slc4a1a* mutant with erythroid mitotic defects and dyserythropoiesis (Paw et al. 2003, *Nat Genet*, [doi:10.1038/ng1137](https://dx.doi.org/10.1038/ng1137); PMID 12669066 per unverified summary). It does not model the CHC leak.
- **Main experimental systems:**
  - Patient red cells (flux, patch clamp and cold-storage studies).
  - *Xenopus* oocytes expressing mutant AE1, which reproduce loss of anion exchange and gain of cation flux (PMIDs 16227998, 21255002). Caveat: in oocytes, part of the extra cation transport may come from the oocyte's own pathways (Stewart 2010, PMID 19907019, E758K).
- **Gap:** no knock-in animal carrying S731P, H734R or L687P was identified.

---

## Key references

- Bruce LJ et al. 2005, *Nat Genet* 37:1258. PMID 16227998.
- Bogdanova A et al. 2010, *Haematologica* 95:189. PMID 20015879.
- Guizouarn H et al. 2011, *Br J Haematol*. PMID 21255002.
- Haines PG et al. 2001. PMID 11442486.
- Coles SE et al. 1999. PMIDs 10554820 and 10050708.
- Gore DM et al. 2004. PMID 15142123.
- Jarvis HG et al. 2003. PMID 12930402.
- Alani FS et al. 1994. PMID 7831176.
- Miller G et al. 1965. PMID 14296416.
- Bruce LJ 2009 (review). PMID 19261491.
- Barneaud-Rocca D et al. 2011. PMID 21876696 ([PMC3163022](https://pmc.ncbi.nlm.nih.gov/articles/PMC3163022)).
- Flatt JF & Bruce LJ 2018. PMID 29713289 ([PMC5911802](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911802)).
- Flatt JF et al. 2011 (stomatin-deficient CHC due to *SLC2A1*, differential). PMID 21791420.
- Ntoumaziou A et al. 2026, *Am J Hematol* (case report; no abstract). PMID 41793238.

**Sources consulted:** [OMIM 185020 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/185020) · [OMIM 109270 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/109270) · [Pharos](https://pharos.nih.gov/idg/diseases/MIM:185020) · [GARD](https://rarediseases.info.nih.gov/diseases/10184/cryohydrocytosis) · [Haematologica 95:189](https://www.haematologica.org/content/95/2/189) · [PMC3163022](https://pmc.ncbi.nlm.nih.gov/articles/PMC3163022) · [PMC5911802](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911802) · [PMC2822494](https://pmc.ncbi.nlm.nih.gov/articles/PMC2822494) · [ZFIN retsina](https://www.zfin.org/ZDB-PUB-030408-10) · Europe PMC REST records for the PMIDs above · EBI OLS4 (ontology IDs) · HGNC REST.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 27 |
| On topic | 19 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 31 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005886` (2 mentions) - the report calls it "plasma membrane", "Subcellular:** red cell plasma membrane"; GO calls it **plasma membrane**, and lists "cellular membrane" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005886` - called "plasma membrane", "Subcellular:** red cell plasma membrane"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:185020` (1 mention)
- `Orphanet:398088` (1 mention)
- `ORPHA:398088` (1 mention)
- `MIM:185020` (3 mentions)

39 of 44 terms resolved to a current term; the rest could not be looked up either way.