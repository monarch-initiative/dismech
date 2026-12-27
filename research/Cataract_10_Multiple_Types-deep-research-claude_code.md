---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:06.043868'
end_time: '2026-12-23T22:36:58.670323'
duration_seconds: 472.63
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 10 Multiple Types
  mondo_id: MONDO:0010948
  category: Mendelian
  causal_genes: CRYBA1
  omim_id: OMIM:600881
  synonyms: CRYBA1 early-onset non-syndromic cataract; CTRCT10; early-onset non-syndromic
    cataract caused by mutation in CRYBA1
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
  web_search_requests: 3
  num_turns: 23
  total_cost_usd: 1.7469668449999998
  session_id: 50bfd1aa-2cdf-4035-a9cc-dc85bd678c0c
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 76
  retrieval_calls: 73
  assistant_text_blocks: 9
citation_count: 6
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 19
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 31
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
- **Disease Name:** Cataract 10 Multiple Types
- **MONDO ID:** MONDO:0010948 (if available)
- **Causal gene(s):** CRYBA1
- **OMIM:** OMIM:600881
- **Synonyms:** CRYBA1 early-onset non-syndromic cataract; CTRCT10; early-onset non-syndromic cataract caused by mutation in CRYBA1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 10 Multiple Types** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and gathering sources.

Let me fetch key primary sources in parallel.

PMC and OMIM are blocked. Let me use the Europe PMC API via curl, which is more accessible.

Bash network needs approval (non-interactive). I'll use the web-fetch agent on Europe PMC and other accessible sources.

The Europe PMC REST API works via WebFetch. Let me pull abstracts for the key PMIDs and foundational papers.

I have strong material. Let me look up ontology IDs via the EBI OLS API and grab a couple more mechanistic details.

Let me do a final round: confirm remaining ontology IDs and find the original in vitro G91del characterization.

One more targeted fetch for the UPR mechanism paper and ClinGen curation, then I'll write the report.

I have enough well-sourced material. Note: OMIM (HTTP 403) and PMC full-text pages (bot-check) were inaccessible, so I worked from the Europe PMC REST API (abstracts), MedGen, and the EBI OLS ontology API. Here is the report.

---

# Research Report: Cataract 10, Multiple Types (CTRCT10)

**Interpretation note:** This report covers the disorder indexed as MONDO:0010948 (cataract 10 multiple types) / OMIM 600881, an autosomal dominant non-syndromic cataract caused by pathogenic variants in **CRYBA1** (`hgnc:2394 (CRYBA1)`; NCBI Gene ID 1411; cytoband 17q11.2). CRYBA1 encodes the lens structural protein **βA3/βA1-crystallin** — two proteins (βA3 and the 17-residue-shorter βA1) translated from alternative start codons of a single mRNA. The gene's own OMIM entry is 123610; the disease (phenotype) entry is 600881. Primary OMIM pages and NCBI PMC full texts were not retrievable this session (403 / bot-challenge), so claims below rest on Europe PMC abstract records (PMIDs given), NCBI MedGen, and the EBI OLS ontology service. Where a detail would normally come from OMIM's variant table I flag it as not retrieved.

---

## 1. Disease Information

**Overview.** CTRCT10 is a Mendelian, autosomal dominant, typically bilateral, congenital/early-childhood lens opacity (`NCIT:C26713 (Cataract)`; `UBERON:0000965 (lens of camera-type eye)`) caused by heterozygous variants in CRYBA1. It is notable for *phenotypic heterogeneity* — the same gene, and even the same variant, produces several morphological cataract subtypes. Per NCBI MedGen (concept C1833229), "Mutations in the CRYBA1 gene have been found to cause multiple types of cataract, which have been described as congenital zonular with sutural opacities, congenital nuclear progressive, and progressive lamellar" (MedGen C1833229, definition sourced from OMIM).

**Key identifiers.**
- MONDO: `MONDO:0010948 (cataract 10 multiple types)` (confirmed via EBI OLS)
- OMIM phenotype: 600881 (gene CRYBA1: 123610)
- MedGen: C1833229 (UID 318817)
- Gene: `hgnc:2394 (CRYBA1)`; NCBI Gene 1411; 17q11.2
- ICD-10/ICD-11, MeSH, Orphanet: a dedicated CTRCT10-specific code was not retrieved; the condition falls under hereditary/congenital cataract (ICD-10 Q12.0 congenital cataract, general). Not retrieved at subtype specificity this session.

**Synonyms / alternative names** (MedGen C1833229): "CATARACT 10, CONGENITAL ZONULAR, WITH SUTURAL OPACITIES"; abbreviations **CTRCT10** and **CCZS**; former OMIM preferred title "Cataract, Congenital Zonular, with Sutural Opacities; CCZS"; gene alias **CRYB1**. Research-literature synonyms: CRYBA1/CRYBA3 cataract, βA3/A1-crystallin cataract.

**Source type.** The knowledge base here is **aggregated disease-level** (OMIM/MedGen/ClinGen curations) supplemented by **individual-patient/family reports** (the cataract genetics literature is dominated by single multigenerational pedigrees). It is not EHR-derived.

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic: heterozygous pathogenic variants in CRYBA1 disrupting the βA3/A1-crystallin protein. The gene–disease relationship has been formally curated as **Definitive** for autosomal dominant pediatric cataract using ClinGen protocols (Ing A et al., *Ophthalmic Genet* 2026; PMID 42091610): the abstract reports CRYBA1 among seven crystallin genes that "scored as Definitively associated with autosomal dominant (AD) inherited pediatric cataracts." Genomics England's PanelApp lists CRYBA1 as Green (high evidence) for bilateral congenital/childhood cataract, and GenCC aggregates the association as Definitive, AD.

**Genetic risk factors.** The causal variants *are* the risk factor — this is a highly penetrant Mendelian disorder, not a susceptibility-locus disease. No established common-variant/GWAS susceptibility loci or modifier genes specific to CTRCT10 were retrieved. One report raises a possible **digenic interaction**: co-segregating CRYBA1 c.346A>T (p.Ile116Phe) and GJA3 c.776C>A (p.Ser259Tyr), both VUS, in a four-generation Chinese cataract family (Zhou C et al., *Front Med* 2025; PMID 41608432) — a possible gene–gene modifier effect, not demonstrated mechanistically.

**Environmental risk / protective / gene–environment factors.** None established for this Mendelian subtype. (General age-related cataract has well-known environmental drivers — UV, smoking, corticosteroids, diabetes — but these pertain to acquired cataract, not CTRCT10.) No protective alleles or diet/lifestyle modifiers for CTRCT10 were retrieved. **Information not available / not applicable** for a congenital crystallin cataract.

---

## 3. Phenotypes

The defining feature is **intra- and inter-familial variability in cataract morphology** (the "multiple types" in the name). Phenotype types below are all clinical signs/physical manifestations of the lens (`NCIT:C26713 (Cataract)`), generally present at birth or in early childhood, usually bilateral, and progressive in several reported subtypes.

| Phenotype | HPO term (OLS-confirmed) | Notes / source |
|---|---|---|
| Congenital/developmental cataract (core) | `HP:0000519 (Developmental cataract)` — "congenital cataract" is its exact synonym | Core feature; present in essentially all affected (MedGen C1833229) |
| Nuclear cataract (progressive) | `HP:0100018 (Nuclear cataract)` | MedGen; nuclear + microphthalmia recapitulated in mouse model (PMID 38558092) |
| Zonular (lamellar) cataract | `HP:0010920 (Zonular cataract)`; `HP:0007971 (Lamellar cataract)` | The original CCZS phenotype (PMID 9788845); "progressive lamellar" per MedGen |
| Sutural opacities | `HP:0010695 (Sutural cataract)`; `HP:0008031 (Posterior Y-sutural cataract)` | The "with sutural opacities" of CCZS (PMID 9788845) |
| Pulverulent cataract | `HP:0010693 (Pulverulent cataract)`; `HP:0010698 (Nuclear pulverulent cataract)` | Reported across families in reviews |
| Posterior polar cataract | `HP:0001115 (Posterior polar cataract)` | CRYBA1 c.516A>C (p.G172H) in adult-onset posterior polar cataract (Sharma A et al., *Indian J Ophthalmol* 2026; PMID 41669784) |
| Associated strabismus / nystagmus | `HP:0000565 (Esotropia)`; `HP:0000639 (Nystagmus)` / `HP:0006934 (Congenital nystagmus)` | Secondary to early visual deprivation; reported segregating with CRYBA1 cataract (Li D et al. 2019; PMID 31488069) |
| Microphthalmia (model) | `HP:0000568 (Microphthalmia)` | Seen in βA3ΔG91 mice (PMID 38558092); human association weaker |

**Phenotype characteristics.**
- *Age of onset:* predominantly **congenital / early childhood**; one CRYBA1 variant (p.G172H) is linked to **adult-onset** posterior polar cataract (PMID 41669784), showing the allelic spectrum spans onset ages.
- *Severity:* variable, from visually significant dense bilateral opacity requiring infant surgery (Ahmed MR et al. 2026; PMID 43028222) to milder forms.
- *Progression:* several subtypes explicitly **progressive** ("congenital nuclear progressive," "progressive lamellar"; MedGen C1833229).
- *Frequency among affected:* cataract ~ fully penetrant in reported pedigrees; strabismus/nystagmus are secondary and variable.

**Quality-of-life impact.** Congenital cataract is a leading treatable cause of childhood blindness/amblyopia; untreated or late-treated bilateral opacity causes deprivation amblyopia, nystagmus and lifelong visual disability. Per-phenotype validated QoL instruments specific to CTRCT10 were not retrieved; the Ahmed 2026 case stresses the lifelong burden including post-surgical **glaucoma surveillance** (PMID 43028222).

---

## 4. Genetic / Molecular Information

**Causal gene.** `hgnc:2394 (CRYBA1)` (gene OMIM 123610), 17q11.2; encodes βA3- and βA1-crystallin via alternative translation initiation; a β/γ-crystallin with two Greek-key motif domains. GO molecular role: `GO:0005212 (structural constituent of eye lens)`.

**Representative pathogenic variants** (retrieved from primary reports; the full OMIM allelic table was not accessible):

| Variant (as reported) | Type | Phenotype / family | Evidence |
|---|---|---|---|
| Intron 3 donor splice-site change (5′ GC[g→a]tgagt; lowers splice information content 6.0 → −6.8 bits) | Splice-site | AD zonular cataract with sutural opacities (CCZS); absent in 140 control chromosomes | Kannabiran C et al., *Mol Vis* 1998; PMID 9788845 |
| c.215+1G>A (causes skipping of exons 3 & 4 → in-frame p.Ile33_Ala119del) | Splice-site → in-frame deletion | AD zonular cataract with sutural opacities, Indian family | Ma Z et al., *Biochim Biophys Acta* 2016; PMID 26851658 |
| c.269_271del / c.272_274del, **p.Gly91del** (in-frame single-codon deletion in a Greek-key domain) | In-frame deletion (recurrent) | Congenital nuclear/lamellar cataract; reported in Chinese, Caucasian/British, Swiss and Iranian families | Li D et al., *BMC Med Genet* 2019 (PMID 31488069); Ahmed MR et al., *Int J Mol Sci* 2026 (PMID 43028222) |
| c.346A>T, p.Ile116Phe (VUS) | Missense | Possible digenic with GJA3, Chinese cataract family | Zhou C et al. 2025; PMID 41608432 |
| c.516A>C, p.G172H | Missense | Adult-onset posterior polar cataract | Sharma A et al. 2026; PMID 41669784 |

Note the nucleotide numbering discrepancy for the recurrent Gly91 deletion (c.269_271del in PMID 31488069 vs NM_005208.5:c.272_274del in PMID 43028222) — both denote in-frame loss of Gly91.

**Variant classification (ACMG/AMP).** The recurrent p.Gly91del and the splice variants are treated as pathogenic/likely pathogenic in the primary literature; the digenic missense pair (p.Ile116Phe + GJA3 p.Ser259Tyr) are classified **VUS** (PMID 41608432). Check ClinVar directly for current assertions (MedGen links ClinVar CRYBA1 variations; specific accessions not retrieved this session).

**Allele frequency.** Causal CRYBA1 cataract variants are private/rare; the recurrent p.Gly91del recurs across unrelated populations (recurrent independent or founder — see §9). gnomAD frequencies for specific alleles were not retrieved this session.

**Somatic vs germline.** **Germline**, heterozygous, dominant.

**Functional consequence.** Predominantly a **toxic/dominant mechanism via protein destabilization** rather than simple haploinsufficiency: in-frame deletions/splice products yield unstable, misfolding βA3/A1 protein. The Ahmed 2026 case notes Gly91 "lies in a β/γ-crystallin Greek-key domain" and "its deletion is predicted to disturb local protein folding and stability" (PMID 43028222). Prior in vitro work (cited within Boateng AK et al. 2025, PMID 40622998) reported βA3ΔG91 has "defective folding, decreased solubility, and aberrant oligomerization" with other crystallins — consistent with a **dominant-negative / proteotoxic** effect (see §6). Loss of protein (lower expression) was also observed for p.Gly91del in patient lens epithelium and transfected cells (PMID 31488069), so loss-of-function and gain-of-toxicity likely both contribute.

**Modifier genes / epigenetics / chromosomal abnormalities.** No validated modifier genes (beyond the speculative GJA3 digenic report). No epigenetic mechanism or chromosomal abnormality is implicated — CTRCT10 is a point-mutation/small-indel disorder, not a structural/CNV disorder. Not applicable.

---

## 5. Environmental Information

Not applicable to this Mendelian subtype. No toxin, radiation, infectious, or lifestyle factor is required for or established in CTRCT10; disease is determined by the germline CRYBA1 variant. (This contrasts with acquired/age-related cataract.) No infectious agents. **Information not available / not applicable.**

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical cataract)

**Pathway A — destabilizing splice/deletion variants (toxic misfolding; best evidence: PMID 26851658):**
1. Germline CRYBA1 variant (e.g., c.215+1G>A) **disrupts pre-mRNA splicing**, leading to skipping of exons 3 and 4. *(demonstrated; PMID 26851658)*
2. Because the deletion is in-frame, the transcript **escapes nonsense-mediated decay**, resulting in a stable mRNA encoding an internally deleted, **unstable protein (p.Ile33_Ala119del)**. *(demonstrated; PMID 26851658)*
3. The misfolded mutant βA3/A1 **accumulates in differentiating lens fiber cells** and is **not buffered by α-crystallin chaperones** (the authors argue severely misfolded crystallins escape α-crystallin binding, unlike mild destabilizing mutants). *(mechanistic model; PMID 26851658)*
4. Accumulation **activates the unfolded protein response (UPR)** and **inhibits normal protein synthesis**. *(demonstrated in transgenic mice; PMID 26851658)*
5. This **leads to apoptosis of differentiating fiber cells** and **abnormal fiber maturation/orientation**. *(demonstrated; PMID 26851658)*
6. Result: **small spherical lens, cataract, and frequent lens-capsule rupture** → clinical lens opacity and light scattering (loss of `GO:0007601 (visual perception)`). *(demonstrated; PMID 26851658)*

**Pathway B — recurrent p.Gly91del (folding/solubility failure + aggregation):**
1. In-frame deletion of Gly91 in a **Greek-key motif** disrupts the local fold. *(predicted/structural; PMID 43028222)*
2. Leads to **defective folding, decreased solubility, and aberrant oligomerization** of βA3/A1 (impaired `GO:0051260 (protein homooligomerization)`). *(in vitro, cited in PMID 40622998)*
3. Results in **reduced soluble protein expression** and **aggregation at the cell membrane** in patient lens epithelium and transfected cells. *(demonstrated; PMID 31488069)*
4. In vivo (βA3ΔG91 mouse), leads to **reduced lens epithelial-cell proliferation and migration, abnormal suture lines, disorganized F-actin**, a larger high-molecular-weight (aggregate) protein peak, and **insolubilization and degradation of crystallins**. *(demonstrated; PMID 40622998)*
5. Branch — **dysregulated autophagy/proteostasis**: βA3ΔG91 mice show elevated autophagy markers (p62, LC3, LAMP2), increased apoptosis, and raised cleaved caspase-3/-9 (`GO:0006914 (autophagy)`, `GO:0016236 (macroautophagy)`). *(demonstrated; PMID 38558092)*
6. Branch — **calpain-mediated proteolysis**: lens-specific βA3/A1 loss activates **calcium-dependent calpain-3**, which degrades and insolubilizes β-tubulin, phakinin, αA-crystallin and others. *(demonstrated; PMID 36989286)*
7. Converging endpoint: **protein aggregation/insolubilization → increased light scattering → lens opacity** (`GO:1990000 (amyloid fibril formation)`; `GO:0140453 (protein aggregate center)`). *(demonstrated across models)*

### Category detail
- **Molecular pathways:** UPR/ER-stress signaling (PMID 26851658); autophagy–lysosomal pathway (PMID 38558092); calpain proteolysis (PMID 36989286). No canonical Wnt/MAPK/mTOR axis drives the lens phenotype (mTOR appears in the *non-lens RPE* role, §below).
- **Cellular processes:** apoptosis of lens fiber cells (PMID 26851658, 38558092); impaired lens epithelial proliferation/migration (PMID 40622998); disrupted fiber-cell differentiation and suture formation; cytoskeletal (F-actin) disorganization (PMID 40622998).
- **Protein dysfunction:** misfolding, loss of solubility, aberrant oligomerization, aggregation of βA3/A1 — the central lesion (PMID 43028222, 40622998).
- **Protein aggregation / light scattering** is the proximate biophysical cause of opacity in the normally transparent, highly protein-concentrated lens.
- **Immune/metabolic:** no primary autoimmune or metabolic mechanism; calcium dysregulation enabling calpain activation is the relevant "metabolic" node (PMID 36989286).

### Non-lens (pleiotropic) biology of βA3/A1 — mechanistically informative, not part of the cataract phenotype
βA3/A1-crystallin has crystallin-independent roles in the **retinal pigment epithelium (RPE)** and astrocytes, characterized largely in the Nuc1 rat and Cryba1-knockout mouse: regulation of **lysosomal V-ATPase/lysosomal clearance and autophagy**, EMT control via cortactin (PMID 30098172), STAT3/Notch co-regulation in astrocytes and retinal vascular remodeling (PMID 25736717; PMID 22427112), inhibition of **PTP1B** by βA1 (PMID 33627831), and mTORC1/2 and **HDAC3** regulation relevant to age-related macular degeneration (PMID 39957408; PMID 40662679). These illuminate protein function but are **not features of CTRCT10**.

**Suggested ontology terms:** processes — `GO:0002088 (lens development in camera-type eye)`, `GO:0051260 (protein homooligomerization)`, `GO:0006914 (autophagy)`, `GO:1990000 (amyloid fibril formation)`; function — `GO:0005212 (structural constituent of eye lens)`; component — `GO:0005737 (cytoplasm)`; cells — `CL:0011004 (lens fiber cell)`, `CL:0002224 (lens epithelial cell)`.

---

## 7. Anatomical Structures Affected

- **Organ:** the **crystalline lens** — `UBERON:0000965 (lens of camera-type eye)`; body system: visual/ophthalmic. Primary and essentially sole organ in non-syndromic CTRCT10.
- **Secondary involvement:** deprivation **amblyopia**, **strabismus** (`HP:0000565 (Esotropia)`), **nystagmus** (`HP:0000639 (Nystagmus)`); post-surgical **secondary glaucoma** (PMID 43028222); **microphthalmia** in the βA3ΔG91 model (`HP:0000568 (Microphthalmia)`; PMID 38558092).
- **Tissue/cell level:** lens **fiber cells** (`CL:0011004 (lens fiber cell)`, `CL:0002225 (secondary lens fiber)`) and the anterior **lens epithelium** (`CL:0002224 (lens epithelial cell)`) — proliferation, migration and differentiation are disturbed (PMID 40622998).
- **Subcellular:** `GO:0005737 (cytoplasm)` (crystallins are abundant cytoplasmic proteins; aggregates form in the cytoplasm/at the cell membrane, PMID 31488069); autophagosome/lysosome pathway engaged (PMID 38558092).
- **Localization / laterality:** bilateral in most reports; variable morphology/location within the lens (nuclear, zonular/lamellar, sutural, polar). Unilateral forms are uncommon for inherited crystallin cataract.

---

## 8. Temporal Development

- **Onset:** typically **congenital or early childhood**, detected at birth/infancy (PMID 43028222); an adult-onset allele exists (posterior polar, p.G172H; PMID 41669784). Onset pattern insidious/congenital.
- **Progression:** several subtypes are explicitly **progressive** ("congenital nuclear progressive," "progressive lamellar"; MedGen C1833229); others relatively stable. Rate variable.
- **Course / duration:** **chronic, lifelong**; opacity does not spontaneously remit. Definitive improvement is **treatment-induced** (surgery).
- **Critical period:** for bilateral dense congenital cataract, early surgery (generally within the first weeks–months of life) is critical to prevent irreversible deprivation amblyopia — a key window-of-opportunity for intervention (general pediatric-cataract principle; the Ahmed 2026 case illustrates sequential infant bilateral extraction, PMID 43028222).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal dominant** (ClinGen Definitive–AD, PMID 42091610; original CCZS pedigree, PMID 9788845).
- **Penetrance / expressivity:** high (near-complete) penetrance with **highly variable expressivity** — different opacity morphologies within and between families carrying the same variant (the basis of "multiple types"). Formal penetrance figures specific to CTRCT10 were not retrieved.
- **Genetic anticipation / mosaicism:** not a repeat-expansion disorder; no anticipation. Germline mosaicism not specifically documented. Not applicable.
- **Founder effects / population:** the recurrent **p.Gly91del** is reported in unrelated **Chinese, Caucasian/British, Swiss, and Iranian** families (PMID 31488069) — suggesting either a recurrent mutational event or multiple founder events; a single founder is not established. Splice variants reported in **Indian** (PMID 9788845, 26851658) and other families.
- **Consanguinity / carrier frequency:** not relevant to a dominant disorder (affected individuals are heterozygous); carrier-frequency framing does not apply.
- **Epidemiology:** No prevalence/incidence figure exists for CTRCT10 specifically. For context, inherited/hereditary crystallin variants are estimated to cause **~50% of non-syndromic inherited pediatric cataracts** (Ing A et al. 2026; PMID 42091610). Pediatric cataract overall: in a Kazakhstan two-center series, congenital cataract accounted for 412/528 (78.0%) of pediatric cataract-surgery children, mostly bilateral (Ruslanuly K et al., *Medicina* 2026; PMID 42512788); a Swedish register (PECARE) found coexisting systemic disorders in 27.6% of bilateral vs 4.3% of unilateral pediatric cataract (Wackerberg D et al., *Acta Ophthalmol* 2026; PMID 41388285). These are general pediatric-cataract statistics, not CTRCT10-specific.
- **Sex ratio / geographic:** AD → both sexes affected roughly equally; no endemic geography. CTRCT10-specific demographic breakdowns not retrieved.

---

## 10. Diagnostics

- **Clinical diagnosis:** slit-lamp biomicroscopy documenting the cataract morphology (nuclear/zonular/sutural/lamellar/polar); red-reflex screening in neonates; assessment of visual function, strabismus and nystagmus. Imaging (B-scan ultrasound) and measurement for surgery as needed. (General pediatric-cataract workup; specific guideline not retrieved.)
- **Genetic testing (the molecular confirmatory route):**
  - **Gene panels / WES** are the mainstay — crystallin-gene panels and congenital-cataract panels including CRYBA1; MedGen lists GTR CRYBA1 tests (≈11 sequence-analysis, 9 deletion/duplication, 2 targeted-variant tests). Studies here used **whole-exome sequencing** with Sanger confirmation (PMID 31488069, 41669784, 43028222).
  - **Single-gene / targeted** testing for the recurrent p.Gly91del or a known familial variant; **cascade testing** of relatives (PMID 43028222 confirmed proband + affected mother).
  - **CMA/karyotype/FISH/mtDNA/repeat-expansion testing:** not indicated (point-mutation/indel disorder).
- **Biomarkers / labs / omics diagnostics:** no biochemical blood/urine biomarker; diagnosis is morphological + molecular. Not applicable.
- **Diagnostic criteria:** no DSM/ICD-style formal criteria beyond morphologic classification + pathogenic CRYBA1 variant.
- **Differential diagnosis:** other crystallin-gene cataracts (CRYAA, CRYAB, CRYBB1/2, CRYGC/D), connexin (GJA3/GJA8), and syndromic cataracts (e.g., Nance-Horan/NHS) — distinguished by extra-ocular features and gene panel results (PMID 41608432 digenic GJA3; general crystallin curation, PMID 42091610). Importantly, exclude secondary/acquired cataract and syndromic associations.
- **Screening:** newborn red-reflex screening detects congenital cataract; prenatal/preimplantation genetic testing is possible once the familial variant is known (see §13).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** CTRCT10 is **not life-limiting**; normal life expectancy. Mortality not applicable.
- **Visual prognosis:** good with **timely surgery and amblyopia management**; poor if bilateral dense cataract is untreated in infancy (deprivation amblyopia, nystagmus). The Ahmed 2026 case documents sequential bilateral cataract extraction with contact-lens then spectacle correction (PMID 43028222).
- **Morbidity / complications:** deprivation amblyopia, strabismus, nystagmus; **secondary glaucoma** is an important lifelong post-surgical complication (the affected mother developed advanced bilateral glaucoma after infant cataract surgery — hence the paper's emphasis on "lifelong glaucoma surveillance"; PMID 43028222); posterior capsule opacification and other pseudophakia issues (general).
- **Prognostic factors:** laterality (bilateral worse for amblyopia risk without prompt bilateral treatment), density/axial location, timing of surgery, and adequacy of optical/amblyopia follow-up. No molecular prognostic biomarker established.

---

## 12. Treatment

There is no gene-targeted therapy; management is surgical/optical and supportive.

- **Surgical (definitive):** **lensectomy / cataract extraction** for visually significant opacity, with aphakic correction (contact lenses, spectacles) and, in selected older children, intraocular lens implantation; timing early for bilateral dense congenital cataract to prevent amblyopia (PMID 43028222). (NCIT lacked exact "cataract extraction"/"phacoemulsification" labels on lookup this session; `NCIT:C26713 (Cataract)` is the disease term.)
- **Supportive / rehabilitative:** **amblyopia therapy** (patching/optical penalization), refractive correction, strabismus management, low-vision support; **lifelong glaucoma monitoring** post-surgery (PMID 43028222).
- **Pharmacotherapy / pharmacogenomics / advanced therapeutics (gene, cell, RNA, targeted, immuno):** none approved or in trials specifically for CTRCT10; **not applicable**. (Antisense/exon-level strategies are conceptually relevant to the splice variants but are not reported in trials for this gene — not retrieved.)
- **Experimental:** no CTRCT10-specific interventional trials (NCT) retrieved.
- **Treatment outcomes / adverse events:** governed by pediatric cataract surgery outcomes generally — good visual rehabilitation when amblyopia is managed; principal adverse events are secondary glaucoma and visual-axis opacification.

---

## 13. Prevention

- **Primary prevention:** not possible for a germline Mendelian disorder; prevention is **reproductive/genetic**. **Genetic counseling** for AD 50% transmission risk; **preimplantation genetic testing (PGT-M)** and **prenatal testing** are options once the familial CRYBA1 variant is identified. **Cascade genetic testing** of at-risk relatives (demonstrated proband→mother in PMID 43028222).
- **Secondary prevention (early detection):** **newborn red-reflex screening** and prompt referral; early surgery within the critical visual-development window prevents irreversible amblyopia.
- **Tertiary prevention:** amblyopia therapy, correction of aphakia, and **lifelong glaucoma surveillance** to prevent vision loss from post-surgical complications (PMID 43028222).
- **Immunization / public-health / environmental measures:** not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Human:** `NCBITaxon:9606 (Homo sapiens)`.
- **Orthologues / models used experimentally:** mouse *Cryba1* (`NCBITaxon:10090 (Mus musculus)`); crystallin cataract models also exist in zebrafish (`NCBITaxon:7955 (Danio rerio)`) — Rossen JL et al., *Front Cell Dev Biol* 2025 (zebrafish as a model for crystallin-associated congenital cataract; identified in the CRYBA1/cataract literature search).
- **Natural disease in companion animals/wildlife (OMIA):** A dedicated CRYBA1 OMIA cataract entry was **not retrieved** this session. Spontaneous crystallin-related cataracts occur in rodents and other species in the literature (e.g., age-related cataract models in *Microtus*/*Myodes* voles appeared in the search), but a specific naturally occurring CRYBA1 orthologue disease was not confirmed. **Information not available** (verify in OMIA directly).
- **Comparative biology / conservation:** βA3/A1-crystallin and the β/γ-crystallin Greek-key architecture are highly conserved across vertebrates, which is why mouse and zebrafish faithfully model lens crystallin aggregation disease. **Zoonotic/cross-species transmission:** not applicable (genetic, non-transmissible).

---

## 15. Model Organisms

- **Mouse — βA3ΔG91 (CRISPR/Cas9 knock-in of the human-equivalent Gly91 deletion):** develops **congenital nuclear cataract and microphthalmia** by ~1 month; shows reduced lens epithelial proliferation/migration, abnormal sutures, disorganized F-actin, increased high-molecular-weight aggregates, crystallin insolubilization/degradation, **dysregulated autophagy** (↑p62/LC3/LAMP2) and apoptosis (↑cleaved caspase-3/-9). Boateng AK et al., *IOVS* 2024 (PMID 38558092; erratum PMID 40552918) and *PLoS One* 2025 (PMID 40622998). This model **recapitulates** the human nuclear-cataract phenotype and the aggregation/proteostasis mechanism well.
- **Mouse — lens-specific βA3/A1 conditional knockout:** congenital cataract at birth; **calpain-3 activation** degrades and insolubilizes β-tubulin, phakinin, αA-crystallin, calpain-3. Joseph R et al., *PLoS One* 2023 (PMID 36989286). Models the proteolysis/insolubilization arm.
- **Mouse — transgenic human c.215+1G>A / exon-3,4-deleted βA3/A1:** small spherical lens, cataract, capsule rupture, UPR activation, apoptosis in differentiating fibers (three transgenic lines). Ma Z et al., *BBA* 2016 (PMID 26851658). Models the splice-variant toxic-misfolding arm.
- **Rat — Nuc1 (spontaneous Cryba1 mutation) and Cryba1-knockout mouse:** classic models for βA3/A1 biology, including *non-lens* RPE/astrocyte/lysosomal roles (PMID 30098172, 25736717, 22427112, 33627831). Useful for protein function, less so as a pure CTRCT10 cataract model.
- **Zebrafish:** emerging model for crystallin-associated congenital cataract (Rossen JL et al. 2025).

**Model types available:** knock-in (humanized deletion), conditional/lens-specific knockout, global knockout, transgenic (human mutant), spontaneous mutant (Nuc1). **Limitations:** mouse lens anatomy and the dual βA3/βA1 translation differ subtly from human; non-lens pleiotropy complicates interpretation; variable recapitulation of the *full morphologic spectrum* (human "multiple types") in a single line.
**Resources:** MGI (mouse *Cryba1*), ZFIN (zebrafish), RGD (rat Nuc1) — specific accession IDs not retrieved this session.

---

## Evidence source-type summary & key citations

- **Human clinical/genetic (families, cases):** PMID 9788845 (Kannabiran, Mol Vis 1998 — original CCZS splice variant); PMID 31488069 (Li, BMC Med Genet 2019 — p.G91del, functional cell work); PMID 43028222 (Ahmed, Int J Mol Sci 2026 — case report + glaucoma surveillance); PMID 41669784 (Sharma, Indian J Ophthalmol 2026 — p.G172H posterior polar); PMID 41608432 (Zhou, Front Med 2025 — possible GJA3 digenic).
- **Gene–disease curation:** PMID 42091610 (Ing, Ophthalmic Genet 2026 — ClinGen **Definitive, AD**).
- **Model organism / mechanism:** PMID 26851658 (Ma, BBA 2016 — UPR/apoptosis); PMID 38558092 (Boateng, IOVS 2024 — autophagy); PMID 40622998 (Boateng, PLoS One 2025 — βA3ΔG91 lens changes); PMID 36989286 (Joseph, PLoS One 2023 — calpain).
- **Non-lens βA3/A1 biology (context):** PMID 30098172, 25736717, 22427112, 33627831, 39957408, 40662679.
- **Epidemiology (general pediatric cataract):** PMID 42512788, 41388285.
- **Database records:** NCBI MedGen C1833229; EBI OLS (MONDO:0010948, HGNC:2394, HP/GO/CL/UBERON/NCIT/NCBITaxon IDs listed inline).

**Gaps / not retrieved this session:** OMIM 600881 full allelic/variant table (HTTP 403); NCBI PMC full texts (bot-challenge) — abstract-level evidence used; ClinVar accession-level classifications; gnomAD allele frequencies; Orphanet/ICD subtype codes; OMIA animal-disease entry for CRYBA1; MGI/ZFIN/RGD accession IDs. These should be confirmed against the primary databases when populating the knowledge base.

**Sources (web):** [NCBI MedGen C1833229](https://www.ncbi.nlm.nih.gov/medgen/C1833229) · [LOVD CRYBA1](https://databases.lovd.nl/shared/genes/CRYBA1) · [Genomics England PanelApp CRYBA1](https://panelapp.genomicsengland.co.uk/panels/230/gene/CRYBA1) · [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [EBI OLS4](https://www.ebi.ac.uk/ols4/) · [NCBI GTR CRYBA1](https://www.ncbi.nlm.nih.gov/gtr/genes/1411)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 19 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

31 of 32 terms resolved to a current term; the rest could not be looked up either way.