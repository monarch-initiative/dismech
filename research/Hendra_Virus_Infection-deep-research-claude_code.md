---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T21:16:35.603946'
end_time: '2026-11-30T21:37:33.850406'
duration_seconds: 1258.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hendra Virus Infection
  mondo_id: MONDO:0017942
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Hendra henipavirus caused disease or disorder; Hendra henipavirus disease
    or disorder; Hendra henipavirus infectious disease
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 20
  num_turns: 54
  total_cost_usd: 4.99483307
  session_id: 58edf9ca-d99f-41df-9d4c-eeeef8407bfd
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 202
  retrieval_calls: 201
  assistant_text_blocks: 12
citation_count: 63
reference_validation:
  total_references: 68
  verified: 68
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 68
  on_topic: 52
  validator_version: 0.8.0
term_validation:
  total_terms: 102
  verified: 75
  not_found: 0
  obsolete: 0
  unverifiable: 27
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 16
  labels_variant: 1
  unresolvable_prefixes:
  - ORPHA
  - EXT_ID
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hendra Virus Infection
- **MONDO ID:** MONDO:0017942 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Hendra henipavirus caused disease or disorder; Hendra henipavirus disease or disorder; Hendra henipavirus infectious disease
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hendra Virus Infection** covering all of the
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

I'll research Hendra virus infection comprehensively. Let me start by loading the search tools and gathering sources.

I'll research Hendra virus infection thoroughly. Note at the outset: this is an infectious disease with no human causal gene — I'll confirm the identifiers and build the report from primary literature.

Let me run a broad set of searches in parallel.

One search was blocked by a filter; I'll rephrase. Meanwhile, let me pull verbatim abstracts from PubMed via NCBI E-utilities, which gives me exact PMIDs and quotable text.

Curl requires approval in this non-interactive session, so I'll use the fetch agent and web search. Launching several retrievals in parallel.

PMC blocks automated fetches. I'll route through the Europe PMC REST API, which returns verbatim abstracts with PMIDs.

The bulk-API route is unreliable through the fetch agent. I'll pivot to targeted searches plus fetches of fetchable authoritative pages.

Good — and the MONDO:0017940 control confirms the ID mapping. Now the ontology terms and the mechanism/model literature.

Strong PMID set now. Let me pull verbatim abstracts for the key papers and read the WOAH PDF that was saved locally.

Europe PMC HTML is 403 but its REST API works. Retrying via the API, batched by PMID.

One final round to close gaps on equine disease, dogs, and human mAb use.

**Interpretation note:** MONDO:0017942 (Hendra virus infection) is an **infectious disease, not a Mendelian disorder**. It has **no human causal gene and no OMIM entry**; the "causal gene(s): not recorded" field in the template is correct and is not an omission. Where the template asks for causal variants, inheritance, penetrance, carrier frequency, or genetic counselling, I report these as not applicable and substitute the corresponding *pathogen* genetics (viral gene/protein set) and *host receptor* genetics (EFNB2/EFNB3/CTSL), which are the closest meaningful analogues. Statements below are limited to what I retrieved in this session; several template sub-fields returned nothing and are marked as such.

---

# Hendra Virus Infection (MONDO:0017942) — Disease Characteristics Report

## 1. Disease Information

### Overview

Hendra virus infection is a rare, acute, frequently fatal zoonosis caused by **Hendra virus (HeV)**, an enveloped, negative-sense single-stranded RNA virus of the genus *Henipavirus*, family *Paramyxoviridae*. There is **no human causal gene**: the aetiological agent is the virus itself. The WOAH technical disease card classifies henipaviruses as "zoonotic, enveloped, negative-sense, single-stranded RNA virus within the family Paramyxoviridae," and notes HeV was "historically referred to as 'equine morbillivirus' due to its genetic similarity to morbilliviruses" ([WOAH Technical Disease Card, Henipaviruses (Hendra viruses)](https://www.woah.org/app/uploads/2022/02/henipaviruses-hendra-viruses-infection-with.pdf)).

The virus was first isolated in **1994** during an outbreak of fatal respiratory disease in horses and people in Hendra, a suburb of Brisbane, Queensland, Australia ([CDC, About Hendra Disease](https://www.cdc.gov/hendra-virus/about/index.html); [KEGG H01538](https://www.kegg.jp/entry/H01538)). The natural reservoirs are pteropid fruit bats (flying foxes); horses are the amplifying host and the **only documented source of human infection**. CDC states: *"To date, no spread between people or direct infection from flying foxes to people have been documented."*

Human disease presents as an influenza-like illness progressing to **interstitial pneumonia and/or encephalitis**, and may relapse as encephalitis months after apparent recovery. Only **seven human cases have ever been reported**, all in Australia, with **four deaths (case-fatality 57%)** ([CDC](https://www.cdc.gov/hendra-virus/about/index.html); [WOAH card](https://www.woah.org/app/uploads/2022/02/henipaviruses-hendra-viruses-infection-with.pdf)).

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | **MONDO:0017942** — "Hendra virus infection" | [OLS4/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017942) |
| Orphanet | ORPHA:324632 | MONDO xref |
| UMLS | C4505487 | MONDO xref |
| MedGen | 1388276 | MONDO xref |
| GARD | 0021448 | MONDO xref |
| MeSH (disease) | **D045464** "Henipavirus Infections" (Hendra Virus Infections is a narrower concept) | [MeSH D045464](https://meshb.nlm.nih.gov/record/ui?ui=D045464); [KEGG](https://www.kegg.jp/entry/H01538) |
| MeSH (organism) | **D045404** "Hendra Virus" | [MeSH D045404](https://meshb.nlm.nih.gov/record/ui?ui=D045404) |
| ICD-11 | **1D63** "Henipavirus encephalitis" (01 Certain infectious or parasitic diseases → Certain zoonotic viral diseases) | [KEGG H01538](https://www.kegg.jp/entry/H01538) |
| ICD-10 | **No specific code retrieved.** A secondary database (Haz-Map) lists B33.8 for "Hendra and Nipah viral diseases"; this was **not** verifiable against a WHO source in this session and should be treated as unconfirmed | [Haz-Map](https://haz-map.com/Diseases/410) |
| KEGG DISEASE | H01538 (child of H00391 Henipavirus infection) | [KEGG](https://www.kegg.jp/entry/H01538) |
| OMIM | **Not applicable** — no Mendelian basis | — |
| NCBI Taxonomy (pathogen) | **3052223** *Henipavirus hendraense* (other names: "Hendra virus", "Hendra henipavirus"); genus *Henipavirus* **260964**; family *Paramyxoviridae* **11158** | [UniProt taxonomy REST](https://rest.uniprot.org/taxonomy/search?query=Hendra%20henipavirus&format=json) |

**MONDO parents (subClassOf):** MONDO:0005785 (henipavirus infectious disease) and MONDO:0006009 (viral encephalitis).

**Note on identifier hygiene:** as a control, I retrieved the numerically adjacent MONDO:0017940, which is "autosomal dominant Charcot-Marie-Tooth disease type 2 due to KIF5A mutation" — confirming that MONDO:0017942 is the correct and distinct term for this disease.

### Synonyms

From MONDO:0017942: **"Hendra henipavirus caused disease or disorder"** (hasExactSynonym), "Hendra henipavirus disease or disorder", "Hendra henipavirus infectious disease". Additional literature/clinical synonyms encountered: *Hendra disease*, *Hendra virus disease*, *equine morbillivirus infection* (historical), *acute equine respiratory syndrome* (historical, 1994 outbreak).

### Nature of the evidence base

**Individual-patient derived, not aggregated EHR.** With only seven human cases worldwide, essentially all human-disease knowledge derives from individual case reports, outbreak investigations, and autopsy series (n=2) — not from registries, EHR cohorts, or population databases. Disease-level aggregation exists only for: (a) equine incidents (Biosecurity Queensland incident table), (b) flying-fox surveillance (longitudinal PCR/serology studies), and (c) animal-model challenge studies. This is a critical caveat for every frequency and prognosis statement below.

---

## 2. Etiology

### Disease causal factors

**Primary cause — infectious.** Hendra virus (HeV). Infection requires **direct contact with infective secretions, excretions, body fluids or tissues** of an infected horse ([MSD Veterinary Manual, Hendra Virus Infection in Horses](https://www.msdvetmanual.com/respiratory-system/respiratory-diseases-of-horses/hendra-virus-infection-in-horses)). Every human case has had a strong epidemiological link to a similarly affected horse: Middleton et al. state that since discovery in 1994, *"infections have occurred in 7 humans, each of whom had a strong epidemiologic link to similarly affected horses"* ([Middleton et al., Emerg Infect Dis 2014;20(3):379, DOI 10.3201/eid2003.131159](https://wwwnc.cdc.gov/eid/article/20/3/13-1159_article)).

**Transmission chain (WOAH card):** ingestion of contaminated feed; inhalation of aerosols; close contact with infected horses or their fluids, especially urine; the virus "circulates enzootically in natural flying fox populations"; and "no human-to-human transmission has been documented to date."

**Two circulating genotypes.** HeV-g1 (prototype) and **HeV-g2**, a divergent variant with *"84% pairwise nucleotide identity genomewide to prototype HeV (HeV-g1)"* ([Peel et al., Emerg Infect Dis 2022;28(5):1043–1047, DOI 10.3201/eid2805.212338](https://wwwnc.cdc.gov/eid/article/28/5/21-2338_article)). HeV-g2 caused a fatal equine case near Newcastle, NSW in October 2021 — *"farther south than HeV had previously been detected in horses"* — and was found retrospectively in a 2015 Queensland horse.

### Risk factors

**Genetic risk factors (human): none identified.** No causal variants, susceptibility loci, or modifier genes have been reported for Hendra virus infection. I found no GWAS, ClinVar, or ClinGen entries for human susceptibility. The relevant host-genetic observation is the opposite of a susceptibility locus: the entry receptor **ephrin-B2 is highly conserved across mammals**, which Bonaparte et al. invoke to explain the virus's broad species tropism ([Bonaparte et al., PNAS 2005;102(30):10652–10657, PMID 15998730, DOI 10.1073/pnas.0504887102](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15998730)). No human population is known to be genetically resistant.

**Environmental / occupational risk factors (the dominant determinants):**

- **Occupation.** All seven cases were horse trainers, stable workers, veterinarians, or veterinary nurses ([NSW Health, Summary of human cases of Hendra virus infection](https://www.health.nsw.gov.au/Infectious/controlguideline/Pages/hendra-case-summary.aspx), current as at 28 March 2022).
- **High-intensity procedural exposure without PPE.** Necropsy of an infected horse, nasal cavity lavage, and nasal endoscopy are the specific procedures implicated. Case 7 (2009, Cawarral) performed nasal endoscopy *"without respiratory protection or gloves"* on a febrile horse with visible petechiae and ecchymoses in the respiratory tract; he died. WOAH notes "post-mortem examinations of infected horses are considered particularly high-risk."
- **Attack rate.** Among veterinary clinic staff exposed to infected horses in the 2008 Redlands outbreak, *"The attack rate for veterinary clinic staff exposed to infected horses was 10%"* ([Playford et al., Emerg Infect Dis 2010;16(2):219–223, PMID 20113550, DOI 10.3201/eid1602.090552](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20113550)).
- **Geography.** Residence/work in coastal Queensland and NSW within flying-fox distribution. WOAH: "Outbreaks in horses occur most frequently in the states of Queensland and New South Wales where there is abundant coastal and forested habitat."
- **Season.** Equine incidents cluster sharply in the austral winter: Field et al. note *"(70% have occurred June to October)"* ([Field et al., PLoS One 2011;6(12):e28678, PMID 22174865, DOI 10.1371/journal.pone.0028678](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22174865)). My own tally of the 68 incident rows in the Biosecurity Queensland table gives 46 in June–August (23 in July alone) ([Business Queensland, Summary of Hendra virus incidents in horses](https://www.business.qld.gov.au/industries/service-industries-professionals/service-industries/veterinary-surgeons/guidelines-hendra/incident-summary), last updated 31 Jul 2025).
- **Unvaccinated horse.** Every incident in the Queensland table that records vaccination status (July 2025 SE Queensland, July 2023 Newcastle, July 2022 Mackay, October 2021 West Wallsend) records the horse as **unvaccinated**.
- **Age/sex.** No evidence of an age or sex effect; the 7 cases span the 20s to 55 years and include both men and women (NSW Health). Numbers are far too small to support any inference.
- **Family history:** not applicable.

### Protective factors

**Genetic protective factors: none known.** No protective variants or modifier alleles have been described. gnomAD-type allele-frequency analysis is not meaningful for this disease.

**Environmental protective factors (all demonstrated or strongly inferred):**

- **Equine vaccination.** The only intervention that breaks the transmission chain upstream of humans (see §13).
- **PPE.** CDC: *"If someone must have contact with an infected horse, they should use personal protective equipment, like boots, gloves, protective eyewear, mask or respirator, and gown."*
- **Avoidance of necropsy/airway procedures on undiagnosed sick horses.**
- **Separating horses from flying-fox foraging trees and protecting feed/water.** WOAH: "Prevent contamination of horse feed with secretions/excretions from flying foxes by utilising proper storage and sanitation techniques."
- **Landscape-scale habitat restoration** of native winter-flowering trees, proposed to reduce bat reliance on agricultural/urban areas ([Eby et al., Nature 2023;613:340–344, DOI 10.1038/s41586-022-05506-2](https://www.nature.com/nature-index/article/10.1038/s41586-022-05506-2)).

### Gene–environment interactions

**None documented in humans.** No CTD, PheGenI, or GxE database entries for host genotype × exposure interaction were retrieved. The only mechanistically relevant "gene–environment" statement is species-level rather than individual-level: conservation of the EFNB2 receptor across mammals permits cross-species transmission from bats → horses → humans (Bonaparte, PMID 15998730), and differential EFNB3 expression (present in brainstem, unlike EFNB2) is proposed to shape neuroanatomical tropism ([Negrete et al., J Virol 2007;81(19):10804–10814, PMID 17652392, DOI 10.1128/jvi.00999-07](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17652392)).

---

## 3. Phenotypes

### Caveat on frequencies

Frequencies below are expressed as **n/7 human cases** wherever derived from the human record, because that is the entire global case series. Qualitative HPO frequency bands are suggested but are low-confidence.

### Core clinical course

**Incubation period.** CDC: *"Symptoms in people typically begin 9-16 days after they had contact with an infected horse."* Playford et al. independently report *"After an incubation period of 9-16 days"* (PMID 20113550). Individual NSW Health cases span wider: *"estimated to be five and six days"* (1994 cases), ~7 days (2004 case), *"possible incubation periods of nine and 11 days"* and a *"possible 16-day incubation period"* (2008 cases), and 21 days to onset in the 2009 case.

**Two overlapping syndromes**, both typically preceded by an influenza-like prodrome:

1. **Pulmonary syndrome** — 1994 Brisbane cases. Case 1 *"died after a fulminating pneumonic illness"*; Case 2 *"survived an influenza-like illness"* (NSW Health).
2. **Encephalitic syndrome** — 1995, 2008 and 2009 cases. The 2008 cases *"developed an acute influenza-like illness followed by encephalitis and seroconversion to Hendra virus"* (NSW Health).

Mahalingam et al. summarise human disease as *"acute encephalitic syndrome or relapsing encephalitis"* ([Mahalingam et al., Lancet Infect Dis 2012;12(10):799–807, PMID 22921953, DOI 10.1016/S1473-3099(12)70158-5](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22921953)).

### Phenotype table with suggested HPO terms

| Phenotype | Type | HPO term (retrieved from OLS4) | Onset | Severity | Progression | Approx. frequency |
|---|---|---|---|---|---|---|
| Fever | Sign | **HP:0001945** Fever | 9–16 d post-exposure | Moderate–severe | Acute | Near-universal (7/7 described as ILI or worse) |
| Influenza-like illness (myalgia, headache, lethargy) | Symptom | **HP:0003326** Myalgia; **HP:0002315** Headache; **HP:0001254** Lethargy | Prodrome | Mild–moderate | Acute, may resolve or progress | Near-universal |
| Sore throat | Symptom | **HP:0033050** Pharyngalgia | Prodrome | Mild | Acute | Reported in ILI presentations |
| Cough / dyspnea | Symptom | **HP:0012735** Cough; **HP:0002094** Dyspnea | Days 1–7 of illness | Severe in pulmonary form | Rapidly progressive | Pulmonary form |
| Interstitial pneumonia | Sign/pathology | **HP:0002090** Pneumonia | Early | Severe | Progressive | 1994 fatal case; dominant in equine disease |
| Pulmonary edema | Pathology | **HP:0100598** Pulmonary edema | Late | Severe | Progressive | Prominent in horses; human acute case |
| Respiratory failure | Sign | **HP:0002878** Respiratory failure | Terminal | Fatal | Progressive | Cause of death in pulmonary form |
| Encephalitis | Sign | **No exact HPO match returned** (OLS top hit HP:0012302 "HSV encephalitis" — not appropriate; this needs manual curation) | 1–2 wks | Severe | Progressive | ≥4/7 |
| Aseptic meningitis | Sign | **HP:0001287** Meningitis | Early (Mackay case) | Moderate | Self-limiting initially | 1/7 |
| Drowsiness / altered consciousness | Sign | **HP:0002329** Drowsiness | With encephalitis | Severe | Progressive | Encephalitic cases |
| Confusion | Sign | **HP:0001289** Confusion | With encephalitis | Moderate–severe | Progressive | Encephalitic cases |
| Seizures | Sign | **HP:0001250** Seizure | Relapse phase | Severe | Progressive | Mackay relapse case: "uncontrolled focal and generalised epileptic activity" |
| Myoclonus | Sign | **HP:0001336** Myoclonus | Variable | Moderate | — | Described in horses; human relapse |
| Ataxia | Sign | **HP:0001251** Ataxia | With encephalitis | Moderate | — | Prominent in horses |
| Coma | Sign | **HP:0001259** Coma | Terminal | Fatal | Progressive | Fatal encephalitic cases |
| Post-encephalitic cognitive impairment | Behavioural/cognitive | No specific term retrieved | Post-acute, persistent | Severe | Stable/persistent | 1/3 survivors: *"persistent, postencephalitic, high-level cognitive deficits"* ([Taylor et al., Emerg Infect Dis 2012;18(12):2025–2027, DOI 10.3201/eid1812.120722](https://wwwnc.cdc.gov/eid/article/18/12/12-0722_article)) |
| CSF pleocytosis | Lab | **HP:0012229** CSF pleocytosis | With encephalitis | — | — | Encephalitic cases |
| Increased CSF protein | Lab | **HP:0002922** Increased CSF protein concentration | With encephalitis | — | — | Encephalitic cases |
| Abnormal brain MRI | Imaging | **No general HPO match returned** (OLS top hit HP:0012747, narrower) | With encephalitis | — | — | Reported in Mackay relapse case |

Terms suggested but **not** evidenced for Hendra specifically in retrieved sources (listed for curator triage only, not as annotations): HP:0001873 Thrombocytopenia, HP:0002910 Elevated circulating hepatic transaminase concentration, HP:0002902 Hyponatremia, HP:0000639 Nystagmus, HP:0000651 Diplopia, HP:0010628 Facial palsy, HP:0002321 Vertigo, HP:0002013 Vomiting.

### Quality-of-life impact

No EQ-5D, SF-36, or PROMIS data exist for this disease — the case series is too small. The only retrieved functional-outcome datum is qualitative but important: of the three survivors, Patient 2 (a 21-year-old veterinary nurse whose ILI *"progressed to acute encephalitis"*) *"showed persistent, postencephalitic, high-level cognitive deficits"* at follow-up, whereas Patient 1 (a 25-year-old veterinarian with a self-limited ILI) recovered without reported sequelae (Taylor et al. 2012). This indicates a **bimodal QoL outcome**: full recovery after non-encephalitic illness versus severe, persistent cognitive disability after encephalitis. Additionally, survivors live with the knowledge of relapse risk — the Mackay patient relapsed fatally 13 months after recovery — which is itself a documented driver of long-term medical surveillance (NSW Health; Taylor et al. 2012).

---

## 4. Genetic / Molecular Information

### Causal genes — not applicable

**There is no human causal gene, no pathogenic human variant, no variant classification, no allele frequency, no somatic/germline distinction, no modifier gene, no disease-specific epigenetic signature, and no chromosomal abnormality associated with Hendra virus infection.** I searched for these and found none; they do not exist for an acquired infectious disease. Fields 4a–4g of the template are therefore answered as **not applicable**, with the following substitutions.

### Substitution A — Pathogen genome and proteins

HeV has an **exceptionally large genome for a paramyxovirus**, the basis on which the genus *Henipavirus* was created ([Wang et al., J Virol 2000, PMID 11024125](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22)). Nine reviewed UniProt entries exist (all retrieved from [UniProtKB REST](https://rest.uniprot.org/uniprotkb/search?query=organism_name:%22Hendra%20virus%22%20AND%20reviewed:true)):

| Protein | Gene | UniProt | Entry name | Length (aa) | Role |
|---|---|---|---|---|---|
| Nucleoprotein (N) | N | **O89339** | NCAP_HENDH | 532 | Encapsidates genome |
| Phosphoprotein (P) | P/V/C | **O55778** | PHOSP_HENDH | 707 | Polymerase cofactor; IFN antagonist |
| Non-structural protein V | P/V/C | **O55777** | V_HENDH | 457 | **STAT1/STAT2 sequestration** |
| Protein W | P/V/C | **P0C1C6** | W_HENDH | 448 | IFN antagonist (nuclear) |
| Protein C | P/V/C | **O55779** | C_HENDH | 166 | IFN antagonist |
| Matrix protein (M) | M | **O89341** | MATRX_HENDH | 352 | Assembly/budding |
| Fusion glycoprotein F0 | F | **O89342** | FUS_HENDH | 546 | **Membrane fusion** (cathepsin L–cleaved) |
| Glycoprotein G | G | **O89343** | GLYCP_HENDH | 604 | **Receptor attachment (ephrin-B2/B3)** |
| RNA-directed RNA polymerase L | L | **O89344** | L_HENDH | 2244 | Replication/transcription |

Note the **P/V/C locus** encodes four distinct proteins (P, V, W, C) from one gene by RNA editing and alternative translation — the architectural basis of this virus's interferon antagonism.

### Substitution B — Host entry-factor genes

| Gene | Protein | UniProt | HGNC | NCBI Gene | Role in disease |
|---|---|---|---|---|---|
| **EFNB2** | Ephrin-B2 | P52799 | **HGNC:3227** | **1948** | Principal entry receptor for HeV and NiV |
| **EFNB3** | Ephrin-B3 | Q15768 | **HGNC:3228** | **1949** | Alternative receptor; expressed in brainstem |
| **CTSL** | Procathepsin L | P07711 | **HGNC:2537** | **1514** | Proteolytic activation of HeV F protein |

These are **not disease genes** — no pathogenic variants in them cause or predispose to Hendra virus infection. They are host dependency factors. Their functional consequence is "gain of susceptibility": expressing EFNB2 in non-permissive HeLa-USU cells rendered them permissive for fusion and live-virus infection (Bonaparte et al., PMID 15998730).

### Epigenetics and chromosomal abnormalities

**Not applicable / none retrieved.** No ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth, DECIPHER, or dbVar findings relate to this disease. Virus-induced host epigenetic reprogramming has not been characterised for HeV in any source I retrieved.

---

## 5. Environmental Information

### Infectious agent

**Hendra virus**, NCBI Taxonomy **3052223** (*Henipavirus hendraense*; synonyms "Hendra virus", "Hendra henipavirus"), genus *Henipavirus* (260964), family *Paramyxoviridae* (11158). **BSL-4/PC4 agent**; virus neutralisation testing must be performed under high containment ([WOAH Terrestrial Manual ch. 3.1.14](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahm/3.01.14_NIPAH_HENDRA.pdf); MSD Vet Manual).

**Reservoir hosts.** Isolation of HeV from a grey-headed flying fox and a black flying fox established pteropid bats as the natural reservoir; the authors concluded *"The isolation of HeV from pteropid bats corroborates our earlier serological and epidemiological evidence"* ([Halpin et al., J Gen Virol 2000;81:1927, PMID 10900029, DOI 10.1099/0022-1317-81-8-1927](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10900029)). WOAH: "All 4 species of Australian flying foxes are considered natural hosts of HeV... Seroprevalence is believed to be approximately 9%, and it is believed populations shed the virus intermittently and seasonally."

Peel et al. identified *P. alecto* and *P. poliocephalus* as *"likely competent reservoir hosts"* for HeV-g2 and emphasised that *"Urine is the route of HeV excretion from flying foxes and the source of virus transmission to horses."*

### Environmental persistence

WOAH: virus "does not persist long in the environment and is vulnerable to desiccation; mildly prolonged survival time in urine and in certain fruit juices/flesh." Recovery decreases with increasing temperature; the virus is "generally tolerant to pH extremes" (pH 4–11 tested). Susceptible to soaps, detergents, hypochlorites, iodine compounds, biguanides and quaternary ammonium compounds.

### Ecological drivers of spillover (the true "environmental exposures")

Three complementary lines of evidence:

1. **Reproductive and nutritional stress in bats.** Plowright et al. found *"pregnant and lactating females had significantly higher risk of infection"* and *"The highest seroprevalence was observed when animals showed evidence of nutritional stress"*, linking this to habitat loss and climate change ([Plowright et al., Proc Biol Sci 2008;275(1636):861–869, PMID 18198149, DOI 10.1098/rspb.2007.1260](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:18198149)).
2. **Urban habituation and loss of migration.** Plowright et al. modelled that urban habituation increases bat–horse–human contact and that decreased migration lowers population immunity, producing more intense outbreaks after reintroduction; *"Ten of the 14 known HeV outbreaks occurred near urbanized or sedentary flying fox populations"* ([Plowright et al., Proc Biol Sci 2011;278(1725):3703–3712, PMID 21561971, DOI 10.1098/rspb.2011.0522](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21561971)).
3. **Episodic food shortage after land-use change.** Eby et al. analysed 25 years of data and showed that interactions between land-use change and climate now produce persistent bat residency in agricultural areas, where periodic food shortages — triggered when winter/spring-flowering trees fail to flower, "as occurs every 1 to 4 years owing to variation in temperature and rainfall," producing shortages of typically 3–12 weeks — drive clusters of spillovers. The model predicts risk in space and time, with climate thresholds reportedly enabling prediction up to two years ahead ([Eby et al., Nature 2023;613:340–344](https://www.nature.com/nature-index/article/10.1038/s41586-022-05506-2)).

**Virus excretion is not continuously present.** Field et al. found excretion *"periodic rather than continuous"*, with *"A total of 1672 pooled urine samples from 67 sampling events"* and *"25% of sampling events and 2.5% of urine samples yielding detections"* — and no detections in the Northern Territory. Critically, they concluded that because flying foxes can excrete virus at any time of year, the seasonal clustering of equine and human cases must be attributable to **factors other than virus presence** (PMID 22174865).

### Lifestyle factors

Not applicable in the conventional sense (no smoking/diet/alcohol association). The behavioural determinants are **occupational practice** (PPE use, necropsy technique, early veterinary suspicion) and **horse husbandry** (vaccination, paddock and feed management).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Steps 1–3 are ecological/epidemiological; 4–9 molecular; 10–13 clinical. Inference is flagged explicitly.**

1. Land-use change and episodic winter food shortage **cause** flying foxes to become persistently resident near agricultural land and nutritionally stressed, which **leads to** increased viral excretion and increased bat–horse contact (Eby 2023; Plowright 2008, PMID 18198149; Plowright 2011, PMID 21561971). *Demonstrated epidemiologically/by modelling.*
2. Infected flying foxes **excrete HeV in urine**, which **contaminates** pasture, feed and water beneath roosting/foraging trees (Peel 2022; WOAH). *Demonstrated — virus detected in under-roost urine.*
3. The horse **ingests or inhales** contaminated material, **resulting in** equine infection (WOAH: "Ingestion of contaminated feed; Inhalation of aerosols"). *The exact bat→horse route remains "uncertain" per MSD Vet Manual — partly inferred.*
4. In the horse and subsequently the human, the viral attachment glycoprotein **G binds ephrin-B2 (EFNB2)**, and with lower efficiency ephrin-B3 (EFNB3), on the host cell surface — this **initiates** attachment. Bonaparte et al.: *"EFNB2 serves as a functional receptor for both HeV and NiV"* (PMID 15998730). Structurally, the complex is held by *"[an] extensive protein-protein interface"* including *"a crucial phenylalanine side chain on EFNB2 that fits snugly into a hydrophobic pocket"* ([Bowden et al., Nat Struct Mol Biol 2008;15(6):567–572, PMID 18488039, DOI 10.1038/nsmb.1435](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:18488039)). *Demonstrated — crystal structures + functional assays.*
   - **Branch point (tropism):** NiV binds ephrinB3 ~30-fold more tightly than HeV does; residues W504, E505 and E533 of G govern ephrinB3 versus ephrinB2 usage, and *"ephrinB3, but not ephrinB2, is expressed in the brain stem"* (Negrete 2007, PMID 17652392). This **is proposed to explain** differing neuroanatomical involvement between the two henipaviruses — *inferred, not demonstrated for HeV in humans.*
5. In parallel, the fusion precursor **F0 is cleaved by cathepsin L** into the disulfide-linked F1+F2 heterodimer *"following a single lysine at residue 109"* — unlike most paramyxoviruses, which use furin at a multibasic site. Cathepsin L knockdown abolished cleavage and significantly reduced fusion ([Pager & Dutch, J Virol 2005;79(20):12714–12720, PMID 16188974, DOI 10.1128/jvi.79.20.12714-12720.2005](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16188974)). This **renders** F fusion-competent. *Demonstrated.*
6. Receptor-bound G **triggers** the primed F protein, which **drives** a *"pH-independent membrane fusion process"* at the plasma membrane, **resulting in** delivery of the ribonucleoprotein into the cytoplasm (Bonaparte, PMID 15998730). *Demonstrated.*
7. Expression of G and F on the infected-cell surface **causes fusion with neighbouring cells**, **producing multinucleated syncytia** — the pathognomonic lesion. Hooper et al.: *"Both viruses induced syncytial cells in vascular tissues"* ([Hooper et al., Microbes Infect 2001;3(4):315–322, PMID 11334749, DOI 10.1016/s1286-4579(01)01385-5](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:11334749)). In a human iPSC-derived vascular model, infected artery endothelial cells fused into syncytia of **up to 23 nuclei** that then rapidly died ([Ang et al., Cell 2022;185(14):2523–2541.e30, PMID 35738284, DOI 10.1016/j.cell.2022.05.024](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35738284)). *Demonstrated in vitro and in tissue.*
   - **Arterial preference:** both NiV and HeV *preferentially infected arteries*, which *"expressed higher levels of their viral-entry receptor"* (Ang 2022). *Demonstrated in vitro.*
8. Simultaneously, the **V protein binds and sequesters STAT1 and STAT2 in the cytoplasm**, preventing their nuclear accumulation and thereby **blocking interferon signalling**: *"cytoplasmic sequestration of both STAT1 and STAT2, but not STAT3"* ([Rodriguez, Wang & Horvath, J Virol 2003;77(21):11842–11845, PMID 14557668, DOI 10.1128/jvi.77.21.11842-11845.2003](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:14557668)). Consistent with this, Ang et al. found infection occupied ~6–17% of the host transcriptome while *"minimally eliciting interferon signaling"*. This **permits** unchecked replication. *Demonstrated.*
9. Endothelial infection and syncytium death **cause systemic vasculitis, fibrinoid vascular degeneration and thrombosis**, which **lead to** microinfarction and multi-organ parenchymal seeding. In horses: *"large endothelial syncytial cells"* most prominent in pulmonary capillaries and arterioles, with widespread fibrinoid degeneration of small vessels (MSD Vet Manual). In the human acute case: *"vasculitis was found in the brain, lung, heart and kidney"* ([Wong et al., Neuropathol Appl Neurobiol 2009;35(3):296–305, PMID 19473296, DOI 10.1111/j.1365-2990.2008.00991.x](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:19473296)). *Demonstrated at autopsy.*
   - **Important discrepancy:** Wong et al. found *"multinucleated endothelial syncytia were absent"* in the human cases, despite their presence in horses and in vitro. The human syncytial phenotype is therefore **less consistent than the equine one**; curators should not annotate endothelial syncytia as a human finding without this caveat.

**The chain then branches into three clinical outcomes:**

10. **Branch A — Pulmonary.** Virus infects **type II pneumocytes and alveolar macrophages**, causing severe inflammation and necrosis with viral antigen in these cells (Wong 2009). This **produces** acute interstitial pneumonia with serofibrinous alveolar oedema, haemorrhage, capillary thrombosis and alveolar wall necrosis (MSD Vet Manual, equine), **leading to** respiratory failure and death. *Demonstrated.*
11. **Branch B — Acute encephalitis.** Virus reaches the CNS (haematogenously via infected endothelium, and in animal models via olfactory routes), where it **infects neurones**, **producing** necrotic/vacuolar plaques containing viral antigen and RNA, with *"CD68(+) microglia/macrophages... significantly increased"* (Wong 2009), **leading to** encephalitis, seizures, coma and death. In the IFNAR-knockout mouse model with bioluminescent NiV, intranasal inoculation produced spread confined initially to **olfactory bulbs and salivary glands before neuroinvasion** ([Yun et al., J Virol 2015;89(2):1242–1253, PMID 25392218, DOI 10.1128/jvi.02583-14](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25392218)) — *this olfactory route is demonstrated for NiV in mice and is inferred, not demonstrated, for HeV in humans.*
12. **Branch C — Relapsing encephalitis.** After apparent recovery, virus persists in the CNS and **later reactivates**, **causing** severe widespread meningoencephalitis. Wong et al.'s relapsing case showed neuronal loss, perivascular cuffing, macrophage infiltration, with antigen and RNA **mainly in neurones** and *vasculitis absent in all tissues* — i.e. **no extraneural infection**. The Mackay patient had aseptic meningitis shortly after exposure, recovered, then died of severe encephalitis 13 months later with *"uncontrolled focal and generalised epileptic activity"* (NSW Health; O'Sullivan et al., Lancet 1997;349:93–95 — *citation retrieved via secondary sources only in this session; verify page range before use*). *Demonstrated pathologically; the persistence mechanism itself is inferred.*
13. Importantly, relapse is **not** driven by ongoing systemic shedding: Taylor et al. monitored two survivors and found *"Virus was not detected in blood samples when patients were followed-up at 2 and 6 years. Thus, no evidence was found for prolonged virus shedding."*

### Suggested ontology terms for the mechanism

**GO biological process** (retrieved from OLS4): GO:0061025 membrane fusion; GO:0019079 viral genome replication; **GO:0060337** type I interferon-mediated signaling pathway; **GO:0060339** negative regulation of type I interferon-mediated signaling pathway (the V-protein effect); GO:0000768 syncytium formation by cell-cell fusion; GO:0006954 inflammatory response; GO:0006915 apoptotic process. *A general "viral entry into host cell" term was not returned by the OLS search and should be curated manually.*

**Cell Ontology**: **CL:0000115** endothelial cell; **CL:0002139** endothelial cell of vascular tree; **CL:0000540** neuron; **CL:0002063** pulmonary alveolar type 2 cell; **CL:0000583** alveolar macrophage; **CL:0000125** glial cell; **CL:0000192** smooth muscle cell; **CL:0000738** leukocyte; **CL:4052002** syncytial cell.

### Metabolic, biochemical and proteomic profiling

- **Metabolomics / lipidomics:** no HMDB, MetaboLights, Metabolomics Workbench or LIPID MAPS findings for Hendra virus infection were retrieved. **Not available.**
- **Proteomics:** no PRIDE/ProteomeXchange dataset retrieved. Structural proteomics is well developed (PDB structures of G, G–ephrin-B2 complexes, G–antibody complexes; e.g. [RCSB 6PDL](https://rcsb.org/structure/6PDL)), but expression proteomics of infected human tissue is **not available**.
- **Transcriptomics:** the principal dataset retrieved is Ang et al. 2022 (hPSC-derived artery/vein endothelial cells), reporting that viral transcripts occupied ~6–17% of the transcriptome with minimal interferon induction.
- **Single-cell / spatial transcriptomics:** no Hendra-specific Human Cell Atlas, CELLxGENE or spatial dataset retrieved. **Not available.**
- **Functional genomics screens:** no DepMap/GenomeRNAi/CRISPR screen for HeV retrieved. The historical receptor discovery used a **microarray comparison of non-permissive HeLa-USU versus permissive cell lines** — a precursor approach to modern screens (Bonaparte, PMID 15998730). One high-throughput small-molecule screen identified a broad-spectrum antiviral active against SARS-CoV, Ebola, Hendra and Nipah viruses ([Elshabrawy et al., J Virol 2014, PMID 24501399](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22)).
- **Enzyme deficiencies / ion channel defects:** not applicable. The only enzymatic element is a **host protease requirement** (cathepsin L, EC 3.4.22.15) — a dependency, not a defect.
- **Epigenetic changes:** none retrieved.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary:**
- **Lung** (UBERON:0002048) — interstitial pneumonia, alveolar oedema, necrosis; viral antigen in type II pneumocytes and macrophages (Wong 2009).
- **Brain** (UBERON:0000955) — acute and relapsing encephalitis; neuronal infection, necrotic/vacuolar plaques, perivascular cuffing (Wong 2009).
- **Blood vessels / vasculature** (UBERON:0001981; endothelium UBERON:0001986) — systemic vasculitis is the unifying lesion (Hooper 2001; Wong 2009; MSD Vet Manual).

**Secondary / additional organ involvement** (documented in the human acute case, Wong 2009, unless noted):
- **Kidney** (UBERON:0002113) — glomerular inflammation with viral antigen.
- **Heart** (UBERON:0000948) — vasculitis.
- **Meninges** — meningitis/meningoencephalitis. *(OLS returned no general UBERON "meninges" term in this search; curate manually.)*
- **Spleen** (UBERON:0002106), **lymph node** (UBERON:0000029) — syncytial cells and congestion reported in horses (MSD Vet Manual; WOAH lists both as isolation tissues).
- **Liver, stomach** — WOAH/MSD list as sampling/lesion sites in animals.
- **Placenta** (UBERON:0001987) and fetal tissues — placental and fetal infection demonstrated in **pregnant guinea pigs and fruit bats** ([Williamson et al., J Comp Pathol 2000;122(2–3):201–207, PMID 10684689, DOI 10.1053/jcpa.1999.0364](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10684689)); WOAH lists "uterus, placenta, uterine fluid" and fetal tissues for virus isolation. **No human vertical transmission has been reported.**
- **Nasal cavity** (UBERON:0001707) / upper respiratory tract — shedding site in horses and dogs (MSD Vet Manual).

**Body systems:** respiratory (UBERON:0001004), central nervous (UBERON:0001017), cardiovascular, renal, lymphoreticular.

### Tissue and cell level

| Level | Structure / cell | Ontology ID | Evidence |
|---|---|---|---|
| Tissue | Vascular endothelium | UBERON:0001986 | Primary target; vasculitis (Hooper 2001) |
| Tissue | Pulmonary alveolus | UBERON:0003215 / UBERON:0002299 (alveolus of lung) | Alveolar wall necrosis, oedema |
| Cell | Vascular endothelial cell | **CL:0002139** / CL:0000115 | Arterial preference (Ang 2022) |
| Cell | Neuron | **CL:0000540** | Antigen/RNA mainly in neurones (Wong 2009) |
| Cell | Pulmonary alveolar type 2 cell | **CL:0002063** | Viral antigen (Wong 2009) |
| Cell | Alveolar macrophage | **CL:0000583** | Viral antigen (Wong 2009) |
| Cell | Microglia (CD68+) | (glial cell CL:0000125) | *"CD68(+) microglia/macrophages were significantly increased"* (Wong 2009) |
| Cell | Ependymal cells | — | Viral inclusions and antigen (Wong 2009) |
| Cell | Syncytial cell | **CL:4052002** | Pathognomonic multinucleated cell |
| Cell | Smooth muscle cell | CL:0000192 | Vessel wall involvement (vessel wall degeneration, WOAH) |

### Subcellular level

- **Plasma membrane** — site of receptor binding and pH-independent fusion; site of syncytium formation.
- **Cytoplasm** — site of STAT1/STAT2 sequestration by V protein (Rodriguez 2003) and of viral replication (all paramyxoviruses replicate in cytoplasm).
- **Nucleus** — the compartment from which STAT1/STAT2 are *excluded*; W protein is nuclear.
- **Endosome/lysosome** — cathepsin L–mediated F cleavage occurs in the endocytic pathway (Pager & Dutch 2005).
- **Intracytoplasmic inclusions** — detectable only by electron microscopy in horses (MSD Vet Manual).

*Specific GO Cellular Component IDs were not retrieved in this session and should be curated manually.*

### Localization and lateralization

Disease is **systemic and bilateral**. Pulmonary involvement is diffuse and bilateral; encephalitis is multifocal and widespread rather than lateralised. Wong et al. describe the relapsing case as *"severe widespread meningoencephalitis."* One equine sign is notably asymmetric in presentation — apparent vision loss "in one or both eyes" (MSD Vet Manual) — but no human lateralisation pattern is documented.

---

## 8. Temporal Development

### Onset

- **Age of onset:** Adult. All seven human cases were adults (20s to 55 years) — occupational exposure determines the age distribution, not biology (NSW Health). Not congenital, not paediatric.
- **Onset pattern:** **Acute.** Incubation 9–16 days typically (CDC; Playford 2010), with individual estimates from 5 to 21 days across the case series (NSW Health); Victorian health guidance cites a broader 5–21 day window for monitoring purposes. In horses, *"The incubation period for Hendra virus infection in horses is 4–20 days"*, with ≤12 days in 80% and ≤15 days in 95% of known equine cases (MSD Vet Manual).

### Progression

- **Stages:** (i) prodromal influenza-like illness; (ii) organ-specific phase — pneumonitis and/or encephalitis; (iii) either resolution, or progression to respiratory/neurological failure and death; (iv) in a minority, a **latent interval** followed by (v) relapsing encephalitis. There is no formal staging system.
- **Rate:** **Rapid.** Death occurred within days to a few weeks of symptom onset in fatal cases. In horses, acute-onset fever progresses rapidly to death; untreated non-human primates die by day 8 post-infection ([Bossart et al., Sci Transl Med 2011;3(105):105ra103, PMID 22013123, DOI 10.1126/scitranslmed.3002901](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22013123)).
- **Course pattern:** Acute and monophasic in most; **relapsing/biphasic** in a minority. Wong et al. titled their paper *"Human Hendra virus infection causes acute and relapsing encephalitis."*
- **Duration:** **Self-limited or fatal in the acute phase** — not a chronic lifelong infection. Critically, Taylor et al. found no virus in blood at 2 and 6 years of follow-up in two survivors, arguing against persistent systemic infection, while noting prolonged shedding *"cannot be ruled out"* given the small sample.

### Patterns

- **Remission:** Spontaneous recovery occurred in 3/7 patients. No treatment has been shown to induce remission in humans. The Mackay case demonstrates that clinical remission can be followed by fatal relapse — NSW Health describes *"recovery at the time and a long symptom-free period before his fatal illness."*
- **Relapse interval:** **13 months** in the single well-documented human case (NSW Health; Taylor et al. 2012). By analogy with Nipah, relapsing henipavirus encephalitis is reported in <10% of acute-infection survivors (review-level statement encountered in search results; not independently verified from a primary source in this session).
- **Critical periods / intervention windows:**
  - **Post-exposure, pre-symptomatic (0–72 h+):** the window in which m102.4 is effective in primates — all 12 African green monkeys survived when treatment began at 10, 24 **or 72 hours** post-infection (Bossart 2011). The CDNA exposure assessment process explicitly supports *"referral for consideration of monoclonal antibody post-exposure prophylaxis"* ([CDNA National Guidelines for Public Health Units — Hendra virus](https://www.health.gov.au/resources/publications/hendra-virus-cdna-national-guidelines-for-public-health-units)).
  - **Pre-exposure:** horse vaccination — the only intervention with demonstrated field-scale effect.
  - **Horse infectious period:** the CDNA exposure assessment form advises horses "should be considered potentially infectious from 72 hours prior" to the relevant trace-back point.

---

## 9. Inheritance and Population

### Inheritance — not applicable

**No inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effect, consanguinity role, or carrier frequency applies.** This is an acquired zoonotic infection. Genetic counselling is not indicated. These template fields are answered **not applicable** rather than "unknown."

### Epidemiology — human

| Metric | Value | Source |
|---|---|---|
| Total human cases ever | **7** | CDC; Middleton 2014; WOAH |
| Deaths | **4** | CDC; Broder 2013 |
| Case-fatality rate | **57% (4/7)** | CDC: *"it leads to death in more than half of people who get it (57 percent)"*; WOAH: "The reported case fatality rate of HeV in humans is 57% (4/7)" |
| Prevalence | **<1/1,000,000** (point prevalence, Orphanet-derived) | [MalaCards](https://www.malacards.org/card/hendra_virus_infection) — secondary source; the Orphanet page itself was inaccessible (bot block) in this session |
| Incidence | Effectively **0 per 100,000/year**; last human case 2009 | NSW Health case summary |
| Geographic distribution | **Australia only** — Queensland and northern/mid-coastal NSW | NSW Health; Business Queensland |
| Sex ratio | Not meaningfully estimable (n=7; both sexes represented) | NSW Health |
| Age distribution | Adults, 20s–55 years | NSW Health |

**Human case-by-case record** ([NSW Health](https://www.health.nsw.gov.au/Infectious/controlguideline/Pages/hendra-case-summary.aspx)):

| # | Year | Place | Person | Syndrome | Outcome |
|---|---|---|---|---|---|
| 1 | 1994 | Hendra, Brisbane | 49-y horse trainer | Fulminant pneumonia | **Died** |
| 2 | 1994 | Hendra, Brisbane | 40-y stable worker | Influenza-like illness | Survived |
| 3 | 1995 | Mackay, Qld | 36-y horse trainer | Aseptic meningitis → relapse encephalitis 13 months later | **Died** |
| 4 | 2004 | Cairns, Qld | Veterinarian, 20s | Mild influenza-like illness | Survived (well at 4 y) |
| 5–6 | 2008 | Redlands, Brisbane | 2 veterinary clinic staff | ILI → encephalitis | **1 died** |
| 7 | 2009 | Cawarral, Qld | 55-y veterinarian | ILI → encephalitis | **Died** |

Notably, in each outbreak most exposed people were **not** infected: ~90 exposed people in 1994 yielded no further cases; three others exposed in 2009 "remained well and did not seroconvert."

### Epidemiology — equine (the reservoir-proximal denominator)

- **Biosecurity Queensland incident table** (1994 – July 2025, last updated 31 Jul 2025): **90 confirmed horses, "all deceased"**, plus **20 untested/unresolved, "all deceased"**, across **68 dated incidents**. 24 incidents are explicitly labelled NSW; the remainder are Queensland.
- Year distribution shows the dramatic 2011 cluster: 18 incidents in 2011, 8 in each of 2012 and 2013, 4 in 2014, 4 in 2015, 1 in 2016, 4 in 2017, then 1 per year 2018–2023 and 1 in 2025.
- Middleton et al.: *"During 1994–2010, there were a total of 14 HeV outbreaks, including those with the 7 human infections"*, and in 2011 *"an unprecedented 18 equine incidents, some involving >1 horse, occurred within a 3-month period and over an expanded geographic range."*
- MSD Veterinary Manual gives *"only 67 events were recorded from 1994 to 2023"* and an equine case-fatality of *"75% in horses, 57% in humans"* — note this 75% figure conflicts with the Queensland table's "all deceased," because MSD counts recovered seropositive horses (it states that in 25% of known cases horses recovered with detectable antibodies). **Curators should record both figures with their definitions.**
- WOAH (2020 card): "84 Australian horses developed clinical disease due to HeV, all of which died or were euthanised."

### Population demographics

No ethnic or ancestry-related predisposition exists or would be expected. The affected "population" is defined occupationally (horse owners, stable staff, veterinarians, veterinary nurses) and geographically (eastern Australian coastal regions within flying-fox range).

**Geographic distribution of variants.** HeV-g1 is associated with the historical Queensland/northern-NSW spillover zone. HeV-g2 substantially widens this: Peel et al. detected it in under-roost and individual bat urine from *"Sunnybank in Queensland and Clunes, Lismore, Dorroughby, Maclean, and Nambucca Heads in NSW"*, with earlier tissue detections in South Australia (3/4), Victoria (7/64) and Western Australia (1/2). They conclude their findings *"support expanding the expected geographic risk area for HeV spillover to include the distribution of P. poliocephalus flying foxes."* HeV-g2 prevalence in positive sessions ranged 2.5–6.5%, and it was detected only in sessions where HeV-g1 was also detected.

---

## 10. Diagnostics

### Clinical/laboratory tests

**Molecular detection is the primary route.** The Australian Public Health Laboratory Network case definition states that *"in most circumstances, the diagnosis of HeV infection should be made by detection of HeV RNA, by real-time or conventional RT-PCR"*, with real-time assays having *"significantly greater sensitivity than conventional gel-based PCR"*, and warns that *"failure to detect HeV nucleic acid does not necessarily exclude infection"* — repeat testing or a second target region is recommended ([PHLN Hendra virus laboratory case definition](https://www.cdc.gov.au/system/files/2025-09/hendra-virus-laboratory-case-definition.pdf)).

**Specimen types (human):** CDC advises diagnosis *"by using a combination of tests including detection of antibody in the serum or the cerebrospinal fluid (CSF), viral RNA detection (RT-PCR) in the serum, CSF, or throat swabs"* ([CDC Hendra diagnosis](https://www.cdc.gov/vhf/hendra/diagnosis/index.html)). In the documented human case with detectable RNA, *"Hendra virus RNA was detected in blood, nasopharyngeal swab and urine"* (Taylor 2012).

**Serology.** IgM and IgG ELISA for screening; **virus neutralisation test (VNT) is the reference confirmatory assay** and must be performed in PC4/BSL-4 containment. A bead-based microsphere immunoassay serves as a PC2-compatible surrogate. PHLN lists *"detection of Hendra virus-specific IgM"* as a definitive criterion, with confirmation by an alternative method (ELISA, microsphere immunoassay, IFA, or serum neutralisation). WOAH: ELISA "is currently being used as a screening tool" and VNT "is currently accepted as the reference procedure and confirmatory test."

**WOAH-listed procedures:** immunohistochemistry (IHC), virus isolation, RT-PCR; serology by virus neutralisation assay, IgG/IgM antibody-capture ELISA, and antigen-capture ELISA.

**Suggested LOINC/SNOMED mapping:** not retrieved in this session; the PHLN document is the appropriate source for Australian local codes.

### Biomarkers

No validated prognostic or diagnostic protein/metabolite biomarkers exist beyond direct viral detection and antibody response. No FDA Biomarker/BEST entries were retrieved.

### Imaging and functional/electrophysiological testing

- **Brain MRI** — abnormal in encephalitic cases; the Mackay relapse case had documented MRI and EEG abnormalities including persistent periodic epileptiform discharges (secondary-source report of O'Sullivan 1997; not verified from the primary paper in this session).
- **EEG** — epileptiform activity in relapsing encephalitis.
- **Chest imaging** — not specifically characterised in retrieved sources for human HeV.
- No specific RadLex terms retrieved.

### Biopsy / pathology findings

Human autopsy (Wong 2009) is the definitive description: vasculitis in brain, lung, heart and kidney with viral antigen in vessel walls in the acute case; severe pulmonary inflammation and necrosis with antigen in **type II pneumocytes and macrophages**; glomerular inflammation with antigen; brain necrotic/vacuolar plaques with antigen and viral RNA, increased CD68+ microglia/macrophages, and viral inclusions in neurones and ependyma. In the relapsing case, severe meningoencephalitis with neuronal loss and perivascular cuffing, antigen and RNA mainly in neurones, and **vasculitis absent**.

Methods used: *"Autopsy tissues examined by light microscopy, immunohistochemistry and in situ hybridization."*

### Genetic testing

**Not applicable.** WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mtDNA testing and repeat-expansion testing have **no role** in diagnosing Hendra virus infection. (Note: "sequencing" in this disease means *viral* genome sequencing — next-generation sequencing was how HeV-g2 was characterised after broad panparamyxovirus PCR (Peel 2022), and isolate-level genetic heterogeneity was documented in the 2008 outbreak (Playford 2010).)

### Omics-based diagnostics

RNA-seq, proteomics, metabolomics, epigenomics and liquid biopsy have **no established diagnostic role**. The one forward-looking omics recommendation from the literature is surveillance-oriented: Peel et al. argue for *"a panel of diagnostic tools to detect a more comprehensive range of the viruses capable of spillover"* and for unbiased or family-level (Paramyxoviridae) surveillance, because *"The high specificity of assays limits detection to a narrow range of genotypic diversity, meaning that divergent variants might remain undetected."* They demonstrated this concretely: *"Sequence mismatches between HeV-g1 and HeV-g2 mean that PCR assays used in previous surveillance of reservoir hosts would not have detected the novel HeV-g2."* They developed a multiplexed M-gene qRT-PCR with genotype-specific primers.

### Clinical criteria and differential diagnosis

Diagnosis rests on **epidemiological linkage to a sick/dead horse plus laboratory confirmation**; there is no DSM/ICD-style clinical criteria set. Australian management follows the CDNA National Guidelines for Public Health Units, which classify Hendra as an **urgent** public health priority.

**Differential diagnosis (human):** other causes of viral encephalitis and of community- or occupation-acquired pneumonia; Nipah virus infection (geographically distinct); Australian bat lyssavirus; arboviral encephalitides.
**Differential diagnosis (equine) — practically important** because misdiagnosis is what exposes humans: WOAH lists Nipah virus and African horse sickness; MSD adds anthrax, botulism, equine influenza, peracute EHV-1, bacterial infections such as pasteurellosis, snakebite and poisonings. NSW DPI notes that *signs consistent with colic have been the initial sign described in many cases*, and that many horses are found dead with few prior signs — so Hendra should be considered *"in any sick horse when the cause of illness is unknown"* ([Australian Government Department of Agriculture](https://www.agriculture.gov.au/biosecurity-trade/pests-diseases-weeds/animal/hendra-virus); [NSW DPI](https://www.dpi.nsw.gov.au/about-us/services/laboratory-services/veterinary/hendra-virus)).

### Screening

**No human screening programme exists or is warranted** — newborn screening, carrier screening and cascade screening are all not applicable. Screening in this disease means:
- **Reservoir surveillance:** longitudinal under-roost urine PCR in flying-fox camps (Field 2011; Peel 2022).
- **Contact tracing and exposure assessment** after an equine incident, using the CDNA Hendra virus exposure assessment form, with an expert panel of public health and infectious diseases physicians convened to review contacts where possible.
- **Equine herd serology,** including a **DIVA (Differentiating Infected from Vaccinated Animals) ELISA** developed to distinguish Hendra-infected from vaccinated horses ([PMC11945769](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11945769/)).

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Case-fatality rate: 57% (4 of 7)** (CDC; WOAH; Broder et al. 2013 state HeV *"has caused 7 human infections since 1994, with 4 case fatalities"* — [Broder et al., Antiviral Res 2013;100(1):8–13, PMID 23838047, DOI 10.1016/j.antiviral.2013.06.012](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:23838047)).
- **No 5-year or 10-year survival statistics exist** — the disease is acute, not chronic, and SEER-style analysis is inapplicable. Of the three survivors, one was confirmed well at 4 years (NSW Health) and two were followed to 2 and 6 years without virus detection (Taylor 2012).
- **Disease-specific mortality:** all four deaths were directly attributable to HeV (fulminant pneumonia in one; encephalitis in three).
- **Comparative context:** equine case-fatality 75% (MSD Vet Manual); for Nipah virus, Broder et al. cite *"an estimated 582 human cases, 54% of them fatal."*

### Morbidity and function

- **Survival ≠ recovery.** The best-documented survivor outcome is severe: *"persistent, postencephalitic, high-level cognitive deficits"* (Taylor 2012).
- **Relapse risk is the defining long-term morbidity.** The Mackay case relapsed fatally 13 months after an initially self-limited aseptic meningitis.
- No GBD, ICF, disability-registry, EQ-5D, SF-36 or PROMIS data exist for this disease. **Not available.**

### Complications

Respiratory failure; status epilepticus / uncontrolled focal and generalised seizures; coma; multi-organ vasculitic injury (brain, lung, heart, kidney); late relapsing encephalitis.

### Recovery potential

Binary and largely determined by syndrome: patients with influenza-like illness that does **not** progress to encephalitis recovered fully (Cases 2 and 4). Patients progressing to encephalitis died (Cases 3, 5/6, 7) or survived with major cognitive deficits. No treatment has been demonstrated to alter this in humans.

### Prognostic factors

Retrieved evidence supports, at a descriptive level:
- **Progression to encephalitis** — the strongest adverse indicator.
- **Intensity of exposure** — the fatal cases involved necropsy, nasal lavage and unprotected nasal endoscopy.
- **Delay to treatment** — demonstrated only in animals: in African green monkeys, m102.4 protected when begun at 10, 24 or 72 h post-infection, but the 72-h group *"showed neurological signs"* before recovering by day 16 (Bossart 2011), implying a narrowing therapeutic window.

**Prognostic biomarkers: none validated.**

---

## 12. Treatment

**Bottom line: there is no licensed human treatment.** CDC states an antibody drug *"is in development in Australia."* Management is supportive care plus consideration of investigational post-exposure monoclonal antibody.

### Pharmacotherapy

**Ribavirin (CHEBI:63580; NCIT:C807)** — used empirically in humans; evidence is weak to negative.
- CDC: *"The drug ribavirin has been shown to be effective against Hendra virus in laboratory studies. However, it's not clear how much help it would be in patients sick with Hendra infection."*
- Human use: both 2008 patients were treated with ribavirin, and Playford et al. report measured drug levels against the isolate's susceptibility — *"Basal serum and cerebrospinal fluid levels were 10-13 mg/L"* versus *"(isolate 90% inhibitory concentration 64 mg/L)"*, i.e. **achieved concentrations were several-fold below the isolate's IC90**. One of the two patients died. The 2009 patient received *"a five-day course of ribavirin from day 14 post-exposure"* and died (NSW Health); three co-exposed people who also received ribavirin prophylaxis remained well and did not seroconvert — uninterpretable given they may never have been infected.
- Non-human primate evidence: in African green monkeys, ribavirin given before or after exposure *"delayed disease onset by 1 to 2 days"* with no significant benefit for progression or outcome; the authors judged its use as a standalone therapy *"questionable"* ([Rockx et al., J Virol 2010;84(19):9831–9839, PMID 20660198, DOI 10.1128/jvi.01163-10](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20660198)).

**Chloroquine (CHEBI:3638)** — negative. Freiberg et al. found chloroquine *"did not protect hamsters"* alone or in combination; both chloroquine and ribavirin had strong in vitro activity but *"did not prove to be protective in the in vivo model"*, with no favourable drug–drug interaction. Ribavirin delayed death in NiV-infected hamsters by ~5 days but had **no significant effect in HeV-infected hamsters** ([Freiberg et al., J Gen Virol 2010;91(Pt 3):765–772, PMID 19889926, DOI 10.1099/vir.0.017269-0](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:19889926)). Mahalingam et al. summarise bluntly that ribavirin and chloroquine attempts were unsuccessful.

**Remdesivir (CHEBI:145994; NCIT:C152185)** — **no Hendra data retrieved.** Remdesivir fully protected four African green monkeys from lethal **Nipah** virus when started 24 h post-inoculation and continued for 12 days ([Lo et al. 2019; NIH news release](https://www.nih.gov/news-events/news-releases/experimental-drug-completely-effective-against-nipah-virus-infection-monkeys)). Extrapolation to HeV is plausible but **unproven** — I found no HeV non-human-primate remdesivir study.

**Favipiravir (CHEBI:134722; NCIT:C81605)** — no Hendra-specific efficacy data retrieved in this session.

**Pharmacogenomics:** **not applicable.** No PharmGKB/CPIC entries; no genotype-guided dosing exists for any agent used in this disease.

### Advanced therapeutics

**Monoclonal antibody m102.4 — the lead candidate (NCIT:C15490 Monoclonal Antibody Therapy).**
- *Mechanism:* a fully human mAb targeting the ephrin-B2/B3 receptor-binding site of the henipavirus G glycoprotein; its structural basis was solved by [Xu et al., PLoS Pathog 2013, PMID 24130486](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22). Origin: [Zhu et al., J Virol 2006, PMID 16378991](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22); [Zhu et al., J Infect Dis 2008, PMID 18271743](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22).
- *Primate efficacy:* 14 AGMs were challenged intratracheally with a lethal HeV dose; **12 received two 100-mg infusions** beginning at **10, 24 or 72 h** post-infection (second dose ~48 h later). **All 12 treated animals survived; untreated controls died on day 8.** Viral RNA, infectious virus and HeV-specific immune responses confirmed all animals were genuinely infected (Bossart 2011, PMID 22013123).
- *Human safety (Phase 1):* a randomised, placebo-controlled, single-centre dose-escalation trial in healthy adults aged 18–50, five cohorts, single doses 1–20 mg/kg plus a two-dose 20 mg/kg cohort 72 h apart. Single and repeated dosing were well tolerated; headache was the commonest treatment-related event (40% m102.4 vs 30% placebo); no deaths and no severe adverse events leading to discontinuation; **no anti-m102.4 antibodies detected**; median half-lives ~397–663 h ([Playford et al., Lancet Infect Dis 2020, PMID 32027842](https://pubmed.ncbi.nlm.nih.gov/32027842/); registered on [ANZCTR ACTRN12615000395538](https://anzctr.org.au/ACTRN12615000395538.aspx)).
- *Compassionate human use:* m102.4 has been given on a compassionate basis to people with high-risk HeV exposure in Australia, beginning with the 2010 spillover and again in 2012. Reported cumulative counts differ between sources (≈10 in one 2015 report; ≈15 in an NIH technology-transfer item), and **no authoritative current total was retrievable in this session**. Because no recipient is known to have been truly infected, **efficacy in humans is undetermined**. Queensland Health has manufactured batches to maintain compassionate-use supply.

**Anti-F monoclonal antibody h5B3.1** — humanised, cross-reactive, blocks the F conformational change required for fusion. In ferrets given high-dose oral-nasal challenge, *all subjects receiving h5B3.1 were protected* when treated *"from 1 to several days after infection"*, while all controls died; the authors suggest evaluating combined F+G targeting ([Mire et al., J Infect Dis 2020;221(Suppl 4):S471–S479, PMID 31686101, DOI 10.1093/infdis/jiz515](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31686101)). Related structural/antibody work: [Dang et al., Nat Struct Mol Biol 2019, PMID 31570878](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22) and [Dang et al., Nat Struct Mol Biol 2021 (antibody cocktails), PMID 33927387](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22).

**Fusion-inhibitor peptides** — heptad-repeat peptides that block paramyxovirus fusion also inhibit HeV fusion and entry ([Entry and Fusion of Emerging Paramyxoviruses, PMC2891828](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2891828/)). Pre-clinical only.

**Gene therapy, cell therapy, RNA-based therapy, CAR-T, checkpoint inhibitors:** **not applicable / none in development** for this disease. No ClinicalTrials.gov entries of these classes were retrieved.

### Surgical and interventional

**None.** No surgical intervention is indicated.

### Supportive and rehabilitative

**Supportive care (NCIT:C15747)** is the mainstay: intensive care, **mechanical ventilation (NCIT:C70909)** for respiratory failure, seizure management, and fluid/electrolyte support. Neurorehabilitation is implied for survivors with post-encephalitic cognitive deficits, but no Hendra-specific rehabilitation protocol or outcome data were retrieved.

### Treatment outcomes, strategy, and personalisation

- **Response rates:** no human efficacy data exist for any agent. Animal response rates are as stated above (12/12 AGM with m102.4; 0 benefit with ribavirin/chloroquine in hamsters; 1–2 day delay with ribavirin in AGM).
- **Adverse events:** m102.4 Phase 1 — headache 40% vs 30% placebo; no discontinuations; no immunogenicity. No FAERS signal retrieved (the product is not marketed).
- **Treatment algorithm:** Australia's operative pathway is public-health-led rather than therapeutic: urgent notification → structured exposure assessment via the CDNA form → expert panel review → risk-stratified referral for consideration of monoclonal antibody post-exposure prophylaxis → clinical monitoring through the incubation window → supportive care if illness develops.
- **Combination therapy:** proposed but untested — Mire et al. recommend evaluating combined anti-F plus anti-G antibody therapy.
- **Personalised/genotype-guided medicine:** **not applicable.**

---

## 13. Prevention

### Primary prevention

**Equine vaccination is the central intervention — a textbook One Health strategy.**

**Equivac® HeV** (Zoetis) is a subunit vaccine of **recombinant Hendra virus soluble G glycoprotein (HeVsG)** in a proprietary adjuvant — no live or inactivated virus (Middleton et al. 2014; MSD Vet Manual).

*Efficacy data (Middleton et al., EID 2014;20(3), DOI 10.3201/eid2003.131159):*
- Schedule in trials: two 1-mL intramuscular doses 3 weeks apart; 100 µg HeVsG per dose (7 horses) or 50 µg (3 horses).
- Challenge: oronasal exposure to *"2 × 10^6 50% tissue culture infectious doses"* of HeV/Australia/Horse/2008/Redlands.
- Result: *"2 doses of a commercially formulated HeVsG glycoprotein subunit–based vaccine prevented infection in 7 of 7 horses exposed to HeV at least 21 days after the second vaccine dose,"* and *"Similar results were obtained for 2 of 3 horses exposed to HeV 6 months after vaccination."* Vaccinated horses *"remained clinically healthy"* while controls developed fever then systemic vasculitis and were euthanised.
- Partial exception: one horse (V9, challenged 6 months post-vaccination) had *"low viral gene copy numbers"* in nasal swabs on days 2–4 and 7, *"consistent with self-limiting local replication"*; virus was not reisolated, and the authors concluded this *"[does] not meet the epidemiologic criteria presently associated with transmission of infection to humans."*
- Stated caveat: *"the experimental horses were exposed to considerably higher levels of HeV than have been recovered from flying foxes."*

*Regulatory and field status:* launched November 2012 — *"the first vaccine against a Biosafety Level-4 (BSL-4) agent to be licensed and commercially deployed"* (Broder et al. 2013, PMID 23838047) — with full APVMA registration in August 2015 and 12-monthly boosters approved in May 2016. Field serology over more than seven years concluded the vaccine is effective at inducing neutralising antibody titres ([Sero-Monitoring of Horses…, PMC8310234](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8310234/)) — note this measures immunogenicity, not field protection.

*Current schedule (MSD Vet Manual):* from age 4 months; two primary doses 3–6 weeks apart; third dose 6 months after the second; boosters every 12 months. Foals of vaccinated mares: delay to 6 months. Avoid vaccination in the first 6 weeks of pregnancy and in the 2 weeks before expected foaling.

*The key prevention gap — uptake.* Vaccination rates have been estimated at only **~11–17%** of horses, with cited barriers of vaccine safety concerns, cost and perceived effectiveness; notably, horse owners *"generally would not reconsider vaccinating their horses if advised by their veterinarian"* ([Manyweathers et al., BMC Vet Res 2017, PMC5390447](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5390447/)). A 2023 review found owners' decision processes resemble those of parents facing childhood vaccination decisions ([PMC10221404](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10221404/)). Every incident in the Queensland table with recorded vaccination status involved an **unvaccinated** horse.

**No human vaccine is licensed.** The HeV-sG immunogen is the basis of human henipavirus vaccine candidates; Amaya & Broder review the field ([Annu Rev Virol 2020;7(1):447–473, PMID 32991264, DOI 10.1146/annurev-virology-021920-113833](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32991264)). Cross-protection is a notable property: HeV-sG protected African green monkeys against **Nipah** challenge ([Bossart et al., Sci Transl Med 2012, PMID 22875827](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22)).

**Other primary prevention (NCIT:C173748 Personal Protective Equipment; NCIT:C15346 Vaccination):** PPE for all contact with sick horses; avoidance of necropsy and airway procedures on undiagnosed sick horses; quarantine and movement restriction of infected horses, minimising personnel visits; protecting feed and water from bat excreta; keeping dogs away from sick horses (CDC; WOAH).

### Secondary prevention

Early recognition of equine illness and immediate laboratory testing; urgent public-health notification; structured contact tracing and exposure assessment (CDNA); consideration of m102.4 post-exposure prophylaxis for high-risk contacts within approximately a week of exposure; clinical monitoring of contacts through the incubation window (5–21 days). NSW's checklist advises that for medium-risk exposures, practitioners *discuss as soon as practicable with appropriately-experienced public health practitioners and infectious diseases physician/s to reach consensus on exposure assessment*.

### Tertiary prevention

Supportive intensive care; long-term neurological follow-up of survivors for relapsing encephalitis. Taylor et al.'s demonstration of no virus in blood at 2 and 6 years provides reassurance against onward transmission from survivors but does not exclude CNS persistence.

### Genetic screening, counselling, risk stratification

**Genetic screening, carrier screening, PGD, prenatal testing and genetic counselling are all not applicable.** Risk stratification is exposure-based, operationalised through the CDNA Hendra virus exposure assessment form rather than any genetic or biomarker model.

### Public health and environmental interventions

- **Reservoir surveillance** with genotype-inclusive assays (Peel 2022).
- **Vector/reservoir management:** Middleton et al. record that *"eradication of bat populations was discussed, despite their crucial environmental roles in pollination and reduction of the insect population,"* and argue that vaccine deployment *"should help reduce the current momentum toward the setting of control policies with potential adverse effects on the environment"*; they also note that *"eliminating the interface between bats and horses is impractical for periurban and rural communities."*
- **Habitat restoration** of native winter-flowering trees as an upstream, ecological prevention measure predicted to reduce bats' reliance on urban and agricultural areas (Eby et al. 2023). This is the most novel prevention concept in the recent literature, and is accompanied by a claimed capacity to forecast high-risk periods up to two years in advance.
- **Education and infection control** — Mahalingam et al. note prevention has relied on education, hygiene and infection control.

---

## 14. Other Species / Natural Disease

### Taxonomy of affected species (NCBI Taxon IDs, retrieved via UniProt taxonomy)

| Species | Common name | NCBI Taxon ID | Role |
|---|---|---|---|
| *Pteropus alecto* | Black flying fox | **9402** | Reservoir; confirmed HeV-g2 excretor |
| *Pteropus poliocephalus* | Grey-headed flying fox | **9403** | Reservoir; HeV-g2 host; source of first isolate |
| *Pteropus conspicillatus* | Spectacled flying fox | **328804** | Reservoir; confirmed HeV excretion |
| *Pteropus scapulatus* | Little red flying fox | **94117** | Reservoir; subject of nutritional-stress study |
| *Equus caballus* | Horse | **9796** | Amplifying host; natural severe disease |
| *Homo sapiens* | Human | **9606** | Spillover host; natural severe disease |
| *Canis familiaris* | Dog | (not retrieved) | Natural infection, subclinical |
| *Felis catus* | Cat | (not retrieved) | Experimental disease |
| *Sus scrofa* | Pig | (not retrieved) | Listed as host (WOAH) |
| *Mustela putorius furo* | Ferret | **9669** | Experimental model |
| *Chlorocebus aethiops* | African green monkey | **9534** | Experimental model |
| *Mesocricetus auratus* | Syrian/golden hamster | **10036** | Experimental model |

### Breed

**No breed predisposition is known**, and no VBO identifiers are applicable. Exposure is determined by geography and husbandry, not breed.

### Orthologous genes

The relevant orthologues are of the **host receptor**, not a disease gene: EFNB2 (human NCBI Gene **1948**, HGNC:3227) and EFNB3 (human NCBI Gene **1949**, HGNC:3228). Bonaparte et al. emphasise that the **conservation of ephrin-B2 across species** accounts for the virus's broad tropism — i.e. the molecular basis of zoonosis is receptor conservation. *Equine, canine and bat orthologue Gene IDs were not retrieved in this session.*

### Naturally occurring disease in other species

**Natural disease occurs in only three species: horses, dogs and humans** (MSD Vet Manual: naturally occurring disease has been reported *"only in horses, dogs, and humans"*).

**Horses — the principal veterinary disease.**
- Incubation 4–20 days; ≤12 days in 80% and ≤15 days in 95% of known cases.
- Signs: acute fever, severe tachycardia, depression, anorexia, facial oedema, muscle trembling; respiratory — pulmonary oedema and congestion, tachypnoea, terminal nasal discharge *"clear initially"* progressing to *"stable white or blood-stained froth"*; neurological — ataxia, altered consciousness (apparent vision loss, aimless walking in a dazed state), torticollis, circling, myoclonic spasms, urinary incontinence, recumbency, collapse; also colic-like signs and stranguria.
- Important clinical evolution: neurological signs have predominated since about 2006, and MSD states Hendra *"should no longer be regarded as causing predominantly respiratory disease in horses."*
- Case fatality 75%; 25% of known cases recovered with detectable antibodies.
- Pathology: *"large endothelial syncytial cells"* most prominent in pulmonary capillaries and arterioles, also in lymph nodes, spleen, heart, stomach, kidneys and brain; widespread fibrinoid degeneration of small vessels; acute interstitial pneumonia with serofibrinous alveolar oedema, haemorrhage, capillary thrombosis and alveolar wall necrosis; neurological form shows nonsuppurative meningitis/meningoencephalitis with perivascular cuffing, neuronal degeneration and focal gliosis.
- Horse-to-horse spread is inefficient: usually a single horse is affected per paddock incident, though companion horses have sometimes been infected by close contact before or at death.

**Dogs — natural but subclinical infection, with transmission-risk implications.**
- In two separate equine incidents, a dog on the property became infected but showed no clinical signs, with virus found in dog nasal secretions (MSD Vet Manual).
- The July 2011 Queensland dog was the first reported Hendra antibody detection in a dog outside an experimental setting ([Business Queensland, Hendra virus in dogs](https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/livestock/horses/hendra-virus/dogs)).
- A 2013 naturally infected dog was reported in EID: serum at euthanasia was ELISA-positive with a virus-neutralisation titre of 128, and seroconversion with rising titres ~14 and 16 days after putative exposure was *"consistent with the early stages of HeV infection"*; the authors concluded the evidence *"supports transmission of HeV from horse to dog"* ([Emerg Infect Dis 2015;21(12), 15-1324](https://wwwnc.cdc.gov/eid/article/21/12/15-1324)).
- Management: infected dogs are isolated until PCR-negative and antibody-positive; CDC advises keeping dogs away from horses showing signs of illness.

**Flying foxes — infected but not diseased.** WOAH: *"Experimental infections in Pteropid bats are sub-clinical and produce low titres of neutralizing antibodies,"* with *"No lesions… grossly apparent in experimentally infected fruit bats"*; histopathological lesions are uncommon and consist of arteritis with lymphocytic infiltrate and vessel wall degeneration, associated with higher virus titres. Viral shedding occurs 3–17 days post-infection; not all infected bats shed virus or seroconvert, and pregnancy does not influence shedding duration.

**Pigs:** listed by WOAH as a natural host; WOAH notes pigs produce non-neutralising antibodies to HeV exposure, but their susceptibility to disease and role in transmission "is not understood."

### Comparative pathology and evolutionary conservation

Hooper et al. provide the canonical comparison: both HeV and NiV *"induced syncytial cells in vascular tissues"* and are *vasotropic and/or neurotropic*, causing interstitial pneumonia or encephalitis; the key species-specific divergence is that in pigs, **Nipah** virus is additionally **epitheliotropic** in respiratory epithelium and therefore contagious — a property Hendra lacks (PMID 11334749). Wong et al. independently concluded that Hendra's human pathology and pathogenesis *"are similar to Nipah virus infection"* (PMID 19473296).

Mechanistic conservation extends to immune evasion: Rodriguez et al. concluded the V-protein STAT-sequestration strategy is *a general property of henipaviruses*, shared by Hendra and Nipah (PMID 14557668).

**OMIA:** not applicable — Hendra virus infection is not an inherited animal disorder and would not be catalogued in OMIA.

### Transmission / zoonotic potential

**High zoonotic significance, low transmissibility.** WOAH classifies the public health risk around the horse interface: *"Human disease is associated with close contact with infected horses; preventing horses from becoming infected — whether from bats or other horses — is likely the best mechanism to prevent human disease."* Key constraints: **no human-to-human transmission documented**, and **no direct flying-fox-to-human transmission documented** (WOAH; CDC; CSIRO).

**Cross-species susceptibility** (MSD Vet Manual): experimental disease has been produced in **cats, hamsters, ferrets, monkeys, pigs and guinea pigs**, but **not in mice, rats, rabbits or chickens**. Williamson et al.'s early transmission work found inoculated fruit bats seroconverted with subclinical disease and horses could be infected by oronasal routes, but concluded *"Under the experimental conditions of the study the virus is not highly contagious"* ([Williamson et al., Aust Vet J 1998;76(12):813–818, PMID 9972433, DOI 10.1111/j.1751-0813.1998.tb12335.x](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:9972433)).

**Geographic expansion risk.** WOAH raises a speculative but consequential concern: given the number of fruit bats in parts of Africa, HeV could potentially establish in African bat populations with implications for rural swine farming. Separately, henipavirus-specific antibodies have been detected in fruit bats in Brazil and many sub-Saharan African countries; the Ghanaian bat henipavirus (GhV) genome was fully sequenced from an *Eidolon helvum* bat. Related work shows bats host major mammalian paramyxoviruses with evidence of African origins ([Drexler et al., Nat Commun 2012, PMID 22531181](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22)).

---

## 15. Model Organisms

### Model types and specific systems

**Mammalian in vivo models (all require BSL-4/PC4 containment):**

| Model | Species (taxon) | Key findings | Phenotype recapitulation | Limitations |
|---|---|---|---|---|
| **African green monkey** | *Chlorocebus aethiops* (9534) | Intratracheal HeV is **uniformly lethal**; clinical signs and pathology *"highly consistent with HeV-mediated disease seen in humans"*; untreated controls die ~day 8 (Rockx 2010, PMID 20660198; Bossart 2011, PMID 22013123) | **Best available — gold standard** for both pulmonary and neurological disease | Cost; ethics; BSL-4 capacity; small group sizes; does not model relapsing encephalitis |
| **Ferret** | *Mustela putorius furo* (9669) | HeV produces **systemic vasculitis with pulmonary and CNS involvement**; the model *"closely mirrors the disease seen in humans and horses"* (Pallister 2011, PMID 21689706) | **High** — reproduces the vasculitis-centred systemic disease | Smaller evidence base than AGM; limited reagents |
| **Syrian/golden hamster** | *Mesocricetus auratus* (10036) | HeV RNA/antigen in multiple organs including brain; **vasculitis and multinucleated syncytia in blood vessels**; results *"reveal the similarities between HeV and NiV pathogenesis"* affecting respiratory and neuronal systems (Guillaume 2009, PMID 19328514) | **Moderate–high** for vascular and neurological lesions | Guillaume et al. showed antibody protection only *"if given before infection"* — not a post-exposure therapeutic model; rodent vascular biology differs from primate |
| **Guinea pig** | *Cavia porcellus* | Experimental infection of **pregnant** guinea pigs demonstrated placental and fetal infection (Williamson 2000, PMID 10684689) | Specialised — the main model for **vertical transmission** | Human vertical transmission never observed, so relevance is to animal health |
| **Cat** | *Felis catus* | Experimentally develop signs similar to horses (MSD Vet Manual) | Moderate | No natural cases; MSD notes naturally infected cats "would also constitute a transmission risk" |
| **Pig** | *Sus scrofa* | Susceptible experimentally; non-neutralising antibody response to HeV (WOAH) | Limited/undefined | Role in transmission "not understood" |
| **Horse** | *Equus caballus* (9796) | The **natural amplifying host**; the challenge model used for vaccine licensure (Middleton 2014) | Not a human-disease model but the decisive model for intervention efficacy | High containment; large-animal cost; very small n (e.g. 10 vaccinated horses in the pivotal study) |
| **IFNAR-knockout mouse** | *Mus musculus* (IFN α/β receptor KO) | Bioluminescent (firefly luciferase) **NiV** permitted real-time in vivo imaging under BSL-4; intraperitoneal inoculation gave systemic spread with respiratory replication and neuroinvasion, intranasal gave early confinement to **olfactory bulbs and salivary glands** before neuroinvasion (Yun 2015, PMID 25392218) | Partial — route-dependent neuroinvasion | **Wild-type mice are not susceptible** (MSD: disease not produced in mice, rats, rabbits, chickens); the model requires abolished type I interferon signalling, which is itself the pathway the virus targets, so it cannot be used to study V-protein IFN antagonism in vivo |

**Species explicitly refractory:** mice (wild-type), rats, rabbits, chickens (MSD Vet Manual) — important negative data for model selection.

### In vitro and cellular models

- **hPSC-derived artery and vein endothelial cells** — the most sophisticated recent human-relevant system. Ang et al. generated >90% pure human artery or vein endothelial cells from pluripotent stem cells in 3–4 days by inhibiting vein-specifying signals (and vice versa), then used them to model NiV and HeV infection of human vasculature. Findings: both viruses **preferentially infected arteries**, which *"expressed higher levels of their viral-entry receptor"*; infected artery cells fused into syncytia of up to 23 nuclei that rapidly died; viral transcripts occupied ~6–17% of the transcriptome while *"minimally eliciting interferon signaling"* (PMID 35738284). This is the best available **human** model of the central vascular lesion and is BSL-4-compatible at cell scale.
- **Vero cells** — standard isolation substrate; syncytia appear after ~3 days (MSD Vet Manual).
- **HeLa-USU ± ephrin-B2** — the historical receptor-identification system: non-permissive parental cells rendered permissive by EFNB2 expression (Bonaparte 2005, PMID 15998730).
- **Reverse genetics systems** — recombinant HeV/NiV with reporter genes enabling real-time monitoring of viral spread (Yun 2015, PMID 25392218).
- **Pseudotyped virus systems** — used to dissect ephrinB2 versus ephrinB3 usage at BSL-2 (Negrete 2007, PMID 17652392).

### Genetic models

**No knockout/knock-in/transgenic/conditional/humanised mouse model specific to Hendra virus disease was retrieved.** The single genetic model in use is the **IFNAR−/− mouse** (a host-immunity knockout, not a disease-gene model). No IMPC, KOMP, EuMMCR or IMSR line is relevant, because there is no disease gene to target. A "humanised" model in the sense relevant here would mean ephrin-B2/B3 humanisation — I found no such line in this session.

### Research applications

- **Therapeutic efficacy testing** — AGM and ferret are the regulatory-grade models for mAb and antiviral evaluation (Bossart 2011; Mire 2020; Rockx 2010).
- **Vaccine efficacy** — ferret (Pallister 2011: 100 µg and 20 µg HeVsG+CpG groups remained clinically well with no virus or genome recoverable after 5000 TCID50 challenge; at 4 µg, genome was detected in one animal's nasal washes) and horse (Middleton 2014) are the decisive models; Broder et al. note the HeV-G subunit vaccine protects against challenge in **four animal species** across HeV, NiV-Malaysia and NiV-Bangladesh.
- **Cross-protection** — AGM used to show HeV-sG protects against Nipah (PMID 22875827).
- **Pathogenesis and tropism** — hamster, AGM, and hPSC-endothelial systems.
- **Reservoir biology** — experimental flying-fox infection (subclinical, low neutralising titres, shedding days 3–17; WOAH).

### Model limitations as a whole

Four limitations recur and should be recorded against any model-derived annotation: (1) **no model reproduces relapsing encephalitis**, the most distinctive human feature; (2) challenge doses greatly exceed natural exposure — Middleton et al. explicitly caution that *"the experimental horses were exposed to considerably higher levels of HeV than have been recovered from flying foxes"*; (3) **BSL-4 containment** restricts group sizes, so most studies have n of 2–14, limiting statistical power; and (4) the only widely available small-animal genetic model requires ablation of type I interferon signalling, confounding study of the virus's principal immune-evasion mechanism.

### Model databases

No MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA or MMRRC entry is applicable, since no dedicated genetic disease model exists. Relevant resources are instead: **Cellosaurus/ATCC** (Vero, HeLa-USU), **UniProt** (viral and host proteins), **PDB** (G glycoprotein and G–ephrin-B2 complex structures, e.g. [6PDL](https://rcsb.org/structure/6PDL)), and the BSL-4 facility literature itself (CSIRO Australian Centre for Disease Preparedness; Rocky Mountain Laboratories/NIAID; UTMB Galveston).

---

## Evidence Quality Notes and Gaps

**Evidence source types used:** human clinical/autopsy (Wong 2009 n=2; Playford 2010 n=2; Taylor 2012 n=2; NSW Health n=7); animal in vivo (Rockx, Bossart, Pallister, Guillaume, Freiberg, Mire, Williamson, Middleton); in vitro/structural (Bonaparte, Bowden, Pager, Rodriguez, Negrete, Ang); ecological/observational (Halpin, Field, Plowright ×2, Eby, Peel); authoritative compendia (CDC, WOAH, MSD Vet Manual, Business Queensland, PHLN/CDNA).

**Specific gaps I could not close in this session:**
1. **Orphanet ORPHA:324632** — orpha.net served a bot-verification interstitial; the <1/1,000,000 prevalence figure comes from MalaCards (Orphanet-derived secondary) and should be verified directly.
2. **ICD-10 code** — no authoritative WHO source retrieved; the B33.8 mapping is from a secondary database only.
3. **O'Sullivan et al., Lancet 1997** (the primary report of the relapsing Mackay case) — described only through secondary sources here, with conflicting page numbers (93–95 vs 935); the primary paper should be consulted.
4. **Current cumulative count of m102.4 compassionate-use recipients** — sources disagree (≈10 vs ≈15) and no authoritative current figure was obtainable.
5. **Hendra-specific remdesivir and favipiravir efficacy data** — none found; only Nipah AGM remdesivir data exist.
6. No metabolomics, lipidomics, expression proteomics, epigenomics, single-cell, spatial transcriptomics, or CRISPR-screen datasets exist for this disease.
7. **HPO coverage gap:** OLS returned no general HPO term for "encephalitis" or "abnormal brain MRI"; these need manual curation before annotation.
8. PMC and PubMed HTML, and europepmc.org article pages, were inaccessible to automated fetching; abstracts were obtained through the Europe PMC REST API instead, and long verbatim abstract reproduction was constrained — quotations above are therefore short exact excerpts rather than full abstracts.

---

## Sources

- [NSW Health — Summary of human cases of Hendra virus infection](https://www.health.nsw.gov.au/Infectious/controlguideline/Pages/hendra-case-summary.aspx)
- [NSW Health — Hendra virus control guideline](https://www.health.nsw.gov.au/Infectious/controlguideline/Pages/hendra.aspx)
- [CDC — About Hendra Disease](https://www.cdc.gov/hendra-virus/about/index.html)
- [CDC — Hendra diagnosis](https://www.cdc.gov/vhf/hendra/diagnosis/index.html)
- [Peel et al., Emerg Infect Dis 2022;28(5):1043–1047 — Novel Hendra Virus Variant (HeV-g2)](https://wwwnc.cdc.gov/eid/article/28/5/21-2338_article)
- [Middleton et al., Emerg Infect Dis 2014;20(3):379 — Hendra Virus Vaccine, a One Health Approach](https://wwwnc.cdc.gov/eid/article/20/3/13-1159_article)
- [Taylor et al., Emerg Infect Dis 2012;18(12):2025–2027 — No Evidence of Prolonged Hendra Virus Shedding](https://wwwnc.cdc.gov/eid/article/18/12/12-0722_article)
- [Emerg Infect Dis 2015;21(12) — Hendra virus in a naturally infected dog](https://wwwnc.cdc.gov/eid/article/21/12/15-1324)
- [Business Queensland — Summary of Hendra virus incidents in horses](https://www.business.qld.gov.au/industries/service-industries-professionals/service-industries/veterinary-surgeons/guidelines-hendra/incident-summary)
- [Business Queensland — Hendra virus in dogs and other animals](https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/livestock/horses/hendra-virus/dogs)
- [MSD Veterinary Manual — Hendra Virus Infection in Horses](https://www.msdvetmanual.com/respiratory-system/respiratory-diseases-of-horses/hendra-virus-infection-in-horses)
- [WOAH Technical Disease Card — Henipaviruses (Hendra viruses)](https://www.woah.org/app/uploads/2022/02/henipaviruses-hendra-viruses-infection-with.pdf)
- [WOAH Terrestrial Manual ch. 3.1.14 — Nipah and Hendra virus diseases](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahm/3.01.14_NIPAH_HENDRA.pdf)
- [PHLN — Hendra virus laboratory case definition](https://www.cdc.gov.au/system/files/2025-09/hendra-virus-laboratory-case-definition.pdf)
- [CDNA National Guidelines for Public Health Units — Hendra virus](https://www.health.gov.au/resources/publications/hendra-virus-cdna-national-guidelines-for-public-health-units)
- [Australian Government Dept of Agriculture — Hendra virus](https://www.agriculture.gov.au/biosecurity-trade/pests-diseases-weeds/animal/hendra-virus)
- [NSW DPI — Hendra virus](https://www.dpi.nsw.gov.au/about-us/services/laboratory-services/veterinary/hendra-virus)
- [EBI OLS4 — MONDO:0017942](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017942)
- [UniProt REST — Hendra virus proteins and taxonomy](https://rest.uniprot.org/uniprotkb/search?query=organism_name:%22Hendra%20virus%22%20AND%20reviewed:true)
- [Europe PMC REST API — abstracts by PMID](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Hendra%22&format=json&resultType=lite)
- [KEGG H01538 — Hendra virus infection](https://www.kegg.jp/entry/H01538); [KEGG H00391 — Henipavirus infection](https://www.kegg.jp/entry/H00391)
- [MeSH D045404 — Hendra Virus](https://meshb.nlm.nih.gov/record/ui?ui=D045404); [MeSH D045464 — Henipavirus Infections](https://meshb.nlm.nih.gov/record/ui?ui=D045464)
- [Eby et al., Nature 2023;613:340–344 — Pathogen spillover driven by rapid changes in bat ecology](https://www.nature.com/nature-index/article/10.1038/s41586-022-05506-2)
- [Playford et al., Lancet Infect Dis 2020 — m102.4 Phase 1 trial (PMID 32027842)](https://pubmed.ncbi.nlm.nih.gov/32027842/)
- [ANZCTR ACTRN12615000395538 — m102.4 trial registration](https://anzctr.org.au/ACTRN12615000395538.aspx)
- [Lo et al. 2019 / NIH — Remdesivir protects African green monkeys from Nipah virus](https://www.nih.gov/news-events/news-releases/experimental-drug-completely-effective-against-nipah-virus-infection-monkeys)
- [Manyweathers et al., BMC Vet Res 2017 — "Why won't they just vaccinate?"](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5390447/)
- [Vaccines 2023 — Communication Interventions and Drivers for Hendra Virus Vaccination Uptake](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10221404/)
- [Sero-Monitoring of Horses — Equivac® HeV neutralising antibody titres](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8310234/)
- [DIVA ELISA for Hendra-infected vs vaccinated horses](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11945769/)
- [New Insights into Hendra Virus Attachment and Entry (PMC3489827)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3489827/); [Entry and Fusion of Emerging Paramyxoviruses (PMC2891828)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2891828/); [RCSB PDB 6PDL](https://rcsb.org/structure/6PDL)
- [CSIRO — Hendra virus new genetic type](https://www.csiro.au/en/research/health-medical/diseases/infectious-diseases/hendravirus_newgenetictype)
- [MalaCards — Hendra Virus Infection](https://www.malacards.org/card/hendra_virus_infection)
- [Haz-Map — Hendra and Nipah viral diseases](https://haz-map.com/Diseases/410)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 68 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 68 |
| On topic | 52 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 102 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 27 |
| Terms whose name was checked | 17 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001986` (2 mentions) - the report calls it "Vascular endothelium"; UBERON calls it **endothelium**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0017942` - called "Hendra virus infection", "Hendra henipavirus caused disease or disorder"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `EXT_ID`.

75 of 102 terms resolved to a current term; the rest could not be looked up either way.