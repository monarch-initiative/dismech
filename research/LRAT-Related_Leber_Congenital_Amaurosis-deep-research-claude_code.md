---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T17:47:35.308214'
end_time: '2026-12-04T17:52:54.344194'
duration_seconds: 319.04
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LRAT-Related Leber Congenital Amaurosis
  mondo_id: MONDO:0013231
  category: Genetic
  causal_genes: LRAT
  omim_id: OMIM:613341
  synonyms: Leber congenital amaurosis type 14; retinal dystrophy, early-onset severe;
    LCA14; LRAT Leber congenital amaurosis; Leber congenital amaurosis caused by mutation
    in LRAT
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
  web_search_requests: 6
  num_turns: 14
  total_cost_usd: 0.8023412999999999
  session_id: 4fffe0a8-6f06-4f8c-8f47-20c4cdd3a946
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 34
  retrieval_calls: 31
  assistant_text_blocks: 3
citation_count: 17
reference_validation:
  total_references: 28
  verified: 22
  not_found: 0
  unverifiable: 6
  confabulation_rate: 0.0
  relevance_assessed: 22
  on_topic: 17
  off_topic: 1
  off_topic_references:
  - PMID:42580408
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 27
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - MGI
  - RGD
  - EXT_ID
  - ORPHA
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LRAT-Related Leber Congenital Amaurosis
- **MONDO ID:** MONDO:0013231 (if available)
- **Causal gene(s):** LRAT
- **OMIM:** OMIM:613341
- **Synonyms:** Leber congenital amaurosis type 14; retinal dystrophy, early-onset severe; LCA14; LRAT Leber congenital amaurosis; Leber congenital amaurosis caused by mutation in LRAT
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LRAT-Related Leber Congenital Amaurosis** covering all of the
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

Still gathering sources — fetching PubMed abstracts to pin down PMIDs and exact quotes.

## Verification of the 7 PMIDs (hitCount 7)

Five records were checked verbatim. Two (18296659, 18055784) appear only in the model-extracted summary of the truncated tail, so their quotes are unverified.

- **26656277** [V]. Scholl HP et al., *PLoS One* 2015;10(12):e0143846. Title matches. "Eight of 18 patients (44%) showed a ≥20% increase." "There were no serious adverse events." "was highly predictive of treatment responses"
- **26448901** [V]. Wen Y, Birch DG, *Transl Vis Sci Technol* 2015. Title matches. "Nonresponders had average baseline OS thickness of less than 4.6 μm in both cohorts." "there is a close parallel between the thickness of the photoreceptor layer and the potential for functional improvement"
- **22570351** [V]. First author "Dev Borman A" (given name Arundhati), *IOVS* 2012;53(7):3927-3938. Title matches. "LRAT mutations cause a severe, early childhood onset, progressive retinal dystrophy." "Full-field electroretinograms were undetectable or showed severe rod-cone dysfunction."
- **22559933** [V]. Littink KW et al., *Ophthalmology* 2012;119(9):1899-1906. Title matches. "A homozygous frameshift mutation was identified in LRAT in 4 patients with RPA." "LRAT is therefore the fourth gene involved in the visual cycle that may cause a white-dot retinopathy."
- **21268677** [V]. Koenekoop RK, *Ophthalmic Genet* 2011;32(2):126-128. Title matches. "continuous activation of the phototransduction cascade activates Bcl-2 apoptotic pathways." "Knockout out of Bax revealed rescue from apoptosis" (verbatim, including the typo). The earlier summary called this record incomplete; it is complete in the verbatim JSON.
- **18296659** [S] (Fan J, *IOVS* 2008). Title and quotes come from the summary only.
- **18055784** [S] (Ruiz A, *IOVS* 2007). Title and quotes come from the summary only.

Still unverified from earlier: 17438524 and 9767084.

## (a) HGNC via rest.genenames.org (returned XML, not JSON)

- HGNC:6685; symbol LRAT; "lecithin retinol acyltransferase"; status Approved
- Entrez ID 9227
- Ensembl ENSG00000121207
- Location 4q32.1
- OMIM gene ID 604863
- Orphanet ID 168360 (gene-level, as listed by GeneNames)
- Other IDs: UniProt O95237; MANE NM_004744.5 / ENST00000336356.4; MGI:1891259; RGD:68362
- Alias LCA14; EC 2.3.1.135

## (b) OMIM 613341 (failed)

The fetch failed with "proxy refused the connection." This is a permanent proxy rejection, so I did not retry. I could not confirm the OMIM 613341 clinical synopsis, inheritance, or variants. The only OMIM ID I could confirm is the gene entry 604863 from GeneNames.

## (c) MONDO via OLS4 (numFound 2)

- **MONDO:0013231**, "Leber congenital amaurosis 14." Description: "Any Leber congenital amaurosis in which the cause of the disease is a mutation in the LRAT gene." Exact synonyms include "LCA14," "Leber congenital amaurosis type 14," and "retinal dystrophy, early-onset severe."
- The second hit is the HGNC gene entity (obo_id 6685), not a disease. Searching for "LRAT" did not return RP or EOSRD MONDO terms.

## (d) Orphanet (failed)

The fetch of https://www.orpha.net/en/disease/gene/LRAT failed with "proxy refused the connection." This is a permanent rejection, so I did not retry. No disease ORPHA codes were retrieved. The GeneNames Orphanet ID 168360 above is the only Orphanet identifier I have.

## (e) LRAT structure/mechanism (hitCount 1502; the query is too loose)

No LRAT structure or enzyme-mechanism paper appeared in the top hits. Most hits are off-target: the query matched "LRAT" as an abbreviation or on generic terms.

- **42580408** (Gardiner JH, *J Biol Chem* 2026; PMID 42580408). Staphylococcus LnsA, a bacterial NlpC/P60 enzyme, not human LRAT. "a Cys-His catalytic dyad common to NlpC/P60 superfamily members is defined"
- **41843574** (Nicastro GG, *PLoS Biol* 2026; PMID 41843574). Salmonella T6SS toxin, not LRAT. "Evolutionary analysis revealed its relationship with acyltransferases."
- **42939526** (Li Z, *Curr Issues Mol Biol* 2026; PMID 42939526). Hepatic stellate cell review that mentions LRAT as a retinoid-storage enzyme. "We emphasize the roles of lecithin retinol acyltransferase (LRAT) and retinol-binding protein 1 (RBP1) in retinoid metabolism"
- **41623170** (Moshiri A, *J Clin Invest* 2026; PMID 41623170) [S]. Summary only. Uses LRAT expression to trap retinols in the retina.
- **42653100** (Regmi Bagale L, *IJMS* 2026; PMID 42653100). Reviews CRBP/CRALBP/CRABP structures. It does not cover LRAT.

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22570351%20OR%20EXT_ID:22559933%20OR%20EXT_ID:18296659%20OR%20EXT_ID:26656277%20OR%20EXT_ID:21268677%20OR%20EXT_ID:26448901%20OR%20EXT_ID:18055784&resultType=core&format=json (first 39,741 of 57,403 characters verbatim, rest summarized)
- https://rest.genenames.org/fetch/symbol/LRAT
- https://www.ebi.ac.uk/ols4/api/search?q=LRAT&ontology=mondo
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=LRAT%20AND%20(structure%20OR%20%22NlpC%2FP60%22%20OR%20%22retinyl%20ester%22)%20AND%20(crystal%20OR%20mechanism)&resultType=core&format=json&pageSize=8 (first 39,771 of 59,629 characters verbatim, rest summarized)

Not read because the proxy refused them: https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/613341 and https://www.orpha.net/en/disease/gene/LRAT

# LRAT-Related Leber Congenital Amaurosis (LCA14): Research Report

**Scope and interpretation.** This report covers the disease with identifier **MONDO:0013231 / OMIM #613341**. Its causal gene is ***LRAT*** (lecithin retinol acyltransferase; HGNC:6685; OMIM *604863). It includes the clinical range that *LRAT* produces: Leber congenital amaurosis (LCA), early-onset severe retinal dystrophy (EOSRD), early-onset retinitis pigmentosa (RP) and retinitis punctata albescens. The literature treats these together as one LRAT-associated retinal degeneration.

**What could and could not be retrieved:**
- PubMed pages returned a browser check. OMIM pages, Orphanet pages and the PubMed E-utilities API could not be reached through the proxy.
- Abstracts came through the Europe PMC REST API instead. Gene identifiers came from HGNC and the MONDO term from OLS4.
- Items marked **[V]** were checked word for word against Europe PMC abstract text. Items marked **[S]** come from a summary of a truncated record and their quotes are not verified.
- ClinVar, gnomAD, Orphanet disease codes, ICD and MeSH could not be checked. Those gaps are flagged in each section.
- Ontology term IDs (HPO, GO, CL, UBERON, CHEBI, NCIT) are suggestions written from memory and were **not checked in this session**. Confirm them before loading them into a database. The two exceptions, checked here, are MONDO:0013231 and HGNC:6685.

---

## 1. Disease Information

**Overview.** LCA14 is an autosomal recessive, early-onset, severe retinal dystrophy. It is caused by biallelic loss-of-function variants in *LRAT*, an enzyme of the retinoid (visual) cycle in the retinal pigment epithelium (RPE).
- The MONDO definition (via OLS4) reads: *"Any Leber congenital amaurosis in which the cause of the disease is a mutation in the LRAT gene."*
- The founding report (Thompson et al., 2001, PMID 11381255) [V] found *LRAT* mutations *"in three individuals with severe, early-onset disease"* and concluded: *"Our findings highlight the importance of genetic defects in vitamin A metabolism as causes of retinal dystrophies."*

**Identifiers.**

| System | ID | Status |
|---|---|---|
| MONDO | MONDO:0013231, "Leber congenital amaurosis 14" | Verified (OLS4) |
| OMIM (disease) | #613341 | Given in the brief; the OMIM page could not be fetched |
| OMIM (gene) | *604863 | Verified (HGNC) |
| HGNC | HGNC:6685 | Verified |
| Orphanet | Gene-level ID 168360 (from HGNC). Disease codes not retrieved; LCA is ORPHA:65 in general | Disease codes unverified |
| ICD-10 / ICD-11 / MeSH | Not retrieved. LCA usually maps to ICD-10 H35.5 (hereditary retinal dystrophy) and to the MeSH heading "Leber Congenital Amaurosis" | Unverified |

**Synonyms.** MONDO lists LCA14, "Leber congenital amaurosis type 14" and "retinal dystrophy, early-onset severe" as exact synonyms. Other names in use: LRAT-associated retinal degeneration, LRAT-RP, early-onset severe retinal dystrophy (EOSRD).

**Data source type.** The evidence is aggregated from case reports, small case series and one long-term retrospective cohort (PMID 31448181). It does not come from EHR-scale data.

---

## 2. Etiology

**Causal factors.**
- The disease is purely genetic: biallelic germline pathogenic *LRAT* variants.
- Loss of LRAT stops the RPE from esterifying all-trans-retinol. As a result, 11-cis-retinal chromophore is not regenerated. The supporting mouse work is in Section 6.

**Genetic risk factors.**
- The only risk factor is carrying biallelic *LRAT* variants.
- Founder alleles raise local risk:
  - **c.12del (c.12delC)** in a Dutch genetic isolate. Twelve of 13 patients in Talib 2019 were homozygous (PMID 31448181) [V]. A 2026 rat gene-therapy paper calls it *"the most common cause of LRAT-associated RP"* in a Dutch RP cohort (PMID 41807804) [V].
  - A 2-bp deletion shared by French Canadian probands, as summarized from OMIM via a search snippet. Unverified.

**Environmental risk factors.** None identified. Section 5 notes a possible interaction with light and dietary vitamin A, based on mouse data only.

**Protective factors.** No protective variants or modifier alleles have been reported. The milder course than *RPE65* disease (PMID 31448181) may reflect allele effects, but no protective modifier has been identified.

**Gene–environment interactions.** No human data. In *Lrat*/visual-cycle mouse models, light exposure and exogenous 9-cis retinoids change outcomes (Section 6). This is model-organism evidence only.

---

## 3. Phenotypes

| Phenotype | Suggested HPO term (unverified) | Onset | Severity / progression | Frequency and evidence |
|---|---|---|---|---|
| Night blindness | Nyctalopia HP:0000662 | First decade | Usually the first symptom | First symptom in 11/13 patients (PMID 31448181 abstract, via search snippet) |
| Severe early visual impairment / LCA presentation | Visual impairment HP:0000505; Congenital blindness? | Infancy or early childhood | Severe | Thompson 2001; Sénéchal 2006: *"The phenotype of patients with mutations in LRAT is similar to that of patients with mutations in RPE65"* (PMID 17011878) [V] |
| Progressive rod-cone dystrophy | Rod-cone dystrophy HP:0000510 | Early childhood | Progressive | *"LRAT mutations cause a severe, early childhood onset, progressive retinal dystrophy"* (Dev Borman 2012, PMID 22570351) [V] |
| Undetectable or severely reduced ERG | Abnormal electroretinogram HP:0000512; Extinguished ERG | Childhood | Severe | *"Full-field electroretinograms were undetectable or showed severe rod-cone dysfunction"* (PMID 22570351) [V] |
| Reduced visual acuity, progressing to low vision | Reduced visual acuity HP:0007663 | Childhood to adulthood | Slowly progressive | *"Seven patients (54%) reached low vision (visual acuity < 20/67)"* (PMID 31448181) [V] |
| Central vision loss | Central scotoma / macular involvement | Variable | Variable | First symptom in 1/13 patients (PMID 31448181) |
| Light-gazing | Not specified | Childhood | — | First symptom in 1/13 patients (PMID 31448181) |
| Constricted visual fields | Constriction of peripheral visual field HP:0001133 | Childhood | Progressive | Inferred from RP presentation and the field outcomes in treatment trials (PMIDs 25030840, 26656277) |
| White dots (retinitis punctata albescens) | Retinal white dots | Childhood or adolescence | — | *"A homozygous frameshift mutation was identified in LRAT in 4 patients with RPA"* (Littink 2012, PMID 22559933) [V] |
| Nystagmus, photophobia, fundus pigmentation | Nystagmus HP:0000639; Photophobia HP:0000613; Pigmentary retinopathy HP:0000580 | — | — | Typical of LCA in general; LRAT-specific frequencies not retrieved |
| Inheritance | Autosomal recessive HP:0000007 | — | — | — |

**Quality of life.** No LRAT-specific EQ-5D or VFQ-25 data were found. Low vision in about 54% of patients over long-term follow-up (PMID 31448181) points to substantial impairment of mobility, reading and independence.

---

## 4. Genetic and Molecular Information

**Gene.** *LRAT*, lecithin retinol acyltransferase. Identifiers retrieved from HGNC:

| Field | Value |
|---|---|
| HGNC | HGNC:6685 |
| Entrez Gene | 9227 |
| Ensembl | ENSG00000121207 |
| Location | 4q32.1 |
| UniProt | O95237 |
| MANE transcript | NM_004744.5 / ENST00000336356.4 |
| Enzyme class | EC 2.3.1.135 |
| Mouse ortholog | MGI:1891259 |
| Rat ortholog | RGD:68362 |

**Reported pathogenic variants (germline, biallelic).** The NM_004744 transcript is used unless noted.

| Variant | Type | Phenotype | Source |
|---|---|---|---|
| p.Ser175Arg (S175R) | Missense | Severe early-onset disease | PMID 11381255 [V] |
| 396delAA | Frameshift | Severe early-onset disease | PMID 11381255 [V] |
| c.217_218delAT (homozygous) | Frameshift, *"leading to a premature stop at codon 120"* | LCA | PMID 17011878 [V] |
| c.12del (homozygous; Dutch founder) | Frameshift | RP/LCA spectrum, milder than RPE65 disease | PMIDs 31448181, 41807804 [V] |
| c.326G>T (homozygous) | Missense (p.Arg109Leu by codon arithmetic, not verified) | Retinal degeneration | PMID 31448181 |
| c.541-15T>G (homozygous) | Intronic splice | Early-onset RP. *"the primary effect of the sequence change was to weaken the nearby authentic acceptor site and cause exon skipping"* | PMID 29973277 [V] |
| c.578G>T p.(Arg193Ile) (homozygous) | Missense | EOSRD | PMID 40394841 [V] |
| Homozygous frameshift (exact allele not retrieved) | Frameshift | Retinitis punctata albescens | PMID 22559933 [V] |

**Other molecular attributes.**
- **ACMG classification and allele frequencies:** ClinVar and gnomAD could not be reached, so no classifications or frequencies were retrieved. The disease is rare. In a North American screen, *"LRAT mutations are likely a rare cause of LCA among patients from North America"* (Sweeney 2007, PMID 17438524). In a French series of 216 patients, *"Only nonpathogenic variants were found in this series"* (PMID 17011878) [V].
- **Functional consequence:** Loss of function. No dominant-negative or gain-of-function mechanism has been reported.
- **Origin:** Germline. There is no somatic role.
- **Modifier genes, epigenetic features, chromosomal abnormalities:** None reported.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** None established in humans.
- **Dietary vitamin A:** Biologically relevant, because LRAT is *"essential for accumulation of all-trans-retinyl esters in the eye and in the liver"* (Batten 2004 title, PMID 14684738) [V]. No human dietary risk data exist.
- **Infectious agents:** Not applicable.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. **Biallelic loss-of-function *LRAT* variants** (frameshift, nonsense, splice, missense) **lead to** absent or nonfunctional LRAT protein in RPE cells (PMIDs 11381255, 17011878, 29973277).
2. **Loss of LRAT acyltransferase activity results in** failure to esterify all-trans-retinol. LRAT normally transfers an acyl group from the sn-1 position of phosphatidylcholine to retinol through a thioester intermediate on its active-site cysteine; it belongs to the NlpC/P60 / papain-like enzyme family (structural work on LRAT-like proteins, PMC3390653 and PMC4270908). In *Lrat*−/− mice this is demonstrated as absent retinyl esters in eye and liver (PMID 14684738) [V].
3. **Lack of all-trans-retinyl esters leads to** loss of substrate for RPE65 isomerohydrolase. **This results in** no 11-cis-retinal production (the visual-cycle step is demonstrated in mice; in human patients it is inferred).
4. **Chromophore deficiency results in** unliganded rod and cone opsins. From here the pathway branches:
   - **4a. Rods:** Opsin without chromophore keeps signalling weakly ("noise"), and rods respond very poorly to light. **This leads to** night blindness and extinguished rod ERG. Continuous phototransduction activation *"activates Bcl-2 apoptotic pathways"* and *"Knockout out of Bax revealed rescue from apoptosis"* (Koenekoop 2011 review, PMID 21268677) [V; the typo is in the original].
   - **4b. Cones:** Cone opsin is mistrafficked and cones degenerate early. In Fan 2008, *"Cone opsin mistrafficking in both models was arrested on 11-cis retinal administration"* (PMID 18296659) [S, mouse].
5. **Photoreceptor dysfunction and gradual cell death result in** outer-segment shortening. In mice, *"the rod outer segments are approximately 35% shorter than those of Lrat+/+ mice"* (PMID 14684738) [V]. In rats, retinal thickness fell *"to roughly 80% by four months of age"* (PMID 34281288) [V].
6. **This leads to** the clinical picture: early-onset severe visual loss, nyctalopia, constricted fields, progressive rod-cone dystrophy and low vision.
   - **Key window:** Photoreceptors survive for some time without chromophore. This is the basis for chromophore replacement and gene therapy (PMIDs 25030840, 26448901).

### Mechanism checklist

| Category | Content |
|---|---|
| **Pathways** | Visual cycle / retinoid metabolism (Reactome "The canonical retinoid cycle in rods"; KEGG retinol metabolism hsa00830, IDs unverified); phototransduction; intrinsic apoptosis (Bcl-2/Bax) |
| **Protein dysfunction** | Loss of catalytic or protein function; frameshift alleles likely cause truncation or nonsense-mediated decay (inferred) |
| **Metabolic changes** | Absent retinyl-ester stores in RPE and liver (mouse, PMID 14684738) |
| **Immune involvement** | None reported |
| **Omics, single-cell, CRISPR screens** | None LRAT-disease-specific retrieved |

**Suggested GO terms (unverified):**
- retinoid metabolic process GO:0001523
- retinol metabolic process GO:0042572
- visual perception GO:0007601
- phosphatidylcholine-retinol O-acyltransferase activity GO:0047173
- photoreceptor cell degeneration (term to be confirmed)
- apoptotic process GO:0006915

**Suggested CL terms (unverified):**
- retinal pigment epithelial cell CL:0002586
- retinal rod cell CL:0000604
- retinal cone cell CL:0000573

**Suggested CHEBI terms (unverified):**
- all-trans-retinol CHEBI:17336
- 11-cis-retinal CHEBI:16066
- all-trans-retinyl palmitate
- 9-cis-retinal

---

## 7. Anatomical Structures Affected

- **Organs:** Eye and retina, bilaterally. LRAT is also expressed in liver and other tissues, but the mouse *"develops normally"* (PMID 14684738) [V]. No systemic disease has been reported in humans.
- **Tissues and cells:**
  - RPE: the primary site of the enzyme defect.
  - Rod and cone photoreceptors: the cells that degenerate (secondary effect).
- **Subcellular:** LRAT is an ER-membrane enzyme (general knowledge; suggested GO term endoplasmic reticulum membrane GO:0005789, unverified). Photoreceptor outer segments are the site of structural loss.
- **Suggested UBERON terms (unverified):**
  - eye UBERON:0000970
  - retina UBERON:0000966
  - pigmented layer of retina UBERON:0001782
  - photoreceptor layer of retina
- **Laterality:** Bilateral and symmetric (typical of the disease; inferred).

---

## 8. Temporal Development

- **Onset:**
  - Congenital or infantile in LCA cases (PMIDs 11381255, 17011878).
  - Early childhood in EOSRD cases (PMID 22570351).
  - First decade in the Dutch cohort, where symptoms were *"noticed in the first decade of life"* (PMID 31448181, via search snippet).
- **Onset pattern:** Insidious.
- **Course:** Chronic and progressive, lifelong. In the Dutch cohort, followed for a mean of 25.3 years, 54% reached low vision. Phenotypes were *"generally milder than those seen in RPE65-associated disease"* (PMID 31448181) [V].
- **Remission:** No spontaneous remission. Oral 9-cis retinoid produced temporary improvement (Section 12).
- **Critical window:** Outcomes depend on how many photoreceptors are still present. *"Nonresponders had average baseline OS thickness of less than 4.6 μm in both cohorts"* (Wen & Birch 2015, PMID 26448901) [V]. This supports treating early.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive. Reported patients are homozygous or compound heterozygous.
- **Penetrance and expressivity:**
  - Penetrance in biallelic carriers is presumed complete; no formal studies were found.
  - Expressivity varies. Phenotypes range from LCA to RP to retinitis punctata albescens, and the Dutch cohort was called *"variable and unusual"* (PMID 31448181).
- **Anticipation and mosaicism:** None reported.
- **Prevalence:**
  - All LCA: 1 in 33,000 to 1 in 81,000 (GeneReviews NBK531510; AAO).
  - *LRAT* accounts for roughly 1% of LCA, or "<1%" (reviews cited via search). One source gave a conflicting figure of 6–8%; that figure appears to be wrong and should not be used.
  - Implied LCA14 prevalence is roughly 1 in 3–8 million. This is a derived estimate.
- **Founder effects and consanguinity:**
  - c.12del in a Dutch genetic isolate (PMID 31448181).
  - A shared 2-bp deletion in French Canadians (OMIM summary, unverified).
  - Consanguinity is common in homozygous cases (e.g., PMIDs 29973277 and 40394841, in Chinese families).
- **Carrier frequency and sex ratio:** Carrier frequency was not retrieved (gnomAD could not be reached). The sex ratio is expected to be 1:1.

---

## 10. Diagnostics

**Clinical evaluation:**
- Full-field ERG, which is undetectable or shows severe rod-cone dysfunction (PMID 22570351).
- Fundus examination: pigmentary changes; white dots in retinitis punctata albescens cases.
- Optical coherence tomography (OCT): outer-segment thickness predicts treatment response (PMID 26448901).
- Fundus autofluorescence: reduced in visual-cycle disease, as in *RPE65* disease. This is an inference; no LRAT-specific data were retrieved.
- Goldmann perimetry.
- Visual acuity.

**Genetic testing:**
- First-line testing is a multigene inherited retinal disease (IRD) panel or exome sequencing that includes *LRAT*. GeneReviews notes that 24 genes explain 70–80% of LCA/EOSRD (NBK531510).
- Genome sequencing, or RNA studies, can detect deep-intronic or splice variants such as c.541-15T>G (PMID 29973277).
- Not relevant here: chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing.

**Biomarkers:** No blood biomarker exists. OCT outer-segment thickness serves as a predictive imaging biomarker (PMID 26448901).

**Differential diagnosis:**
- ***RPE65*-LCA:** Nearly identical phenotype; LRAT disease is usually milder (PMIDs 17011878, 31448181).
- **Other LCA genes:** *CEP290*, *GUCY2D*, *CRB1*, and others.
- **Other white-dot disorders:** *RLBP1*, *RDH5* and *RPE65* related disease (PMID 22559933).
- **Vitamin A deficiency.**

**Screening:** No newborn screening. Cascade carrier testing is possible in affected families.

---

## 11. Outcome and Prognosis

- **Survival:** Life expectancy is normal; no systemic involvement has been reported.
- **Morbidity:** Progressive visual disability. 54% reach low vision (PMID 31448181).
- **Prognostic factors:**
  - Genotype: c.12del is relatively mild.
  - Remaining photoreceptor outer-segment thickness (PMID 26448901).
  - Age at intervention.
- **Recovery:** No natural recovery. Treatment-induced gains were partial and often lost over time (Section 12).

---

## 12. Treatment

**Supportive care (standard of care):**
- Low-vision rehabilitation, optical aids, mobility and orientation training.
- Educational support.
- Suggested NCIT concepts: "Low Vision Rehabilitation", "Genetic Counseling" (IDs not verified).

**Oral synthetic chromophore: QLT091001 (9-cis-retinyl acetate).** Investigational; not approved.
- **Phase 1b in LCA (NCT01014052; Koenekoop 2014, Lancet, PMID 25030840)** [V]:
  - 14 patients aged 6–38 years; 7 days of dosing at 10–40 mg/m²/day.
  - *"Ten (71%) of 14 patients had an improvement in GVF areas"*
  - *"three (21%) patients had a sustained GVF response and four (30%) had a sustained visual acuity response"*
  - *"No serious adverse events occurred."*
  - Transient headache and photophobia were reported (press coverage).
- **RP cohort (Scholl 2015, PMID 26656277)** [V]:
  - *"Eight of 18 patients (44%) showed a ≥20% increase"* in visual field.
  - *"There were no serious adverse events."*
- **Mechanism:** 9-cis-retinal acts as a substitute chromophore, bypassing the LRAT/RPE65 block. It forms isorhodopsin.
- **Development status after these trials:** Not retrieved.

**Gene therapy:**
- Voretigene neparvovec, approved for *RPE65* disease, does **not** treat *LRAT* disease.
- **Preclinical *LRAT* gene therapy (El-Kalaani 2026, Gene Ther, PMID 41807804)** [V]: subretinal AAV2-h*LRAT* in a rat model *"led to morphological improvements of the retina, significantly increased the electrical response to light, and enhanced functional vision."*
- No human *LRAT* gene therapy trial NCT number was identified.
- Suggested NCIT concepts: "Gene Therapy", "Adeno-Associated Virus Vector" (IDs unverified).

**Not applicable:** Cell therapy, RNA therapy, immunotherapy, surgery and pharmacogenomics have no established role.

**Genotype-guided treatment:** A molecular diagnosis decides eligibility for chromophore-replacement and gene-replacement trials. The paper describes LRAT disease as *"may be particularly amenable to treatment"* (PMID 31448181).

---

## 13. Prevention

- **Primary prevention:** Genetic counseling for at-risk couples, carrier testing, prenatal testing and preimplantation genetic testing (PGT-M). These are general options for autosomal recessive disease; no LRAT-specific guidelines exist. Each pregnancy of two carriers has a 25% recurrence risk.
- **Secondary prevention:** Early molecular diagnosis to make use of the treatment window (PMID 26448901).
- **Tertiary prevention:** Low-vision services. Light protection is sometimes advised for retinal dystrophies, but there is no LRAT-specific evidence for it.
- **Not applicable:** Vaccines and public-health measures.

---

## 14. Other Species and Natural Disease

- No naturally occurring *LRAT* disease in animals was found. OMIA was not checked. The canine model of visual-cycle LCA is *RPE65* (Briard dogs), not *LRAT*.
- **Orthologs:**
  - Mouse *Lrat*: MGI:1891259.
  - Rat *Lrat*: RGD:68362.
  - NCBI Gene IDs for the orthologs were not retrieved.
- **Conservation:** LRAT belongs to the conserved NlpC/P60 thiol-enzyme superfamily (PMC3390653).
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

| Model | Key findings | Source |
|---|---|---|
| **Lrat−/− mouse** (targeted knockout; *Mus musculus*, NCBITaxon:10090) | No retinyl esters in eye or liver; rod outer segments about 35% shorter. *"Lrat-/- mice may serve as an animal model with early onset severe retinal dystrophy."* | Batten 2004, PMID 14684738 [V] |
| Lrat−/− and Rpe65−/− mouse comparison | Cone opsin mistrafficking reversed by 11-cis-retinal | Fan 2008, PMID 18296659 [S] |
| RPE-specific conditional Lrat ablation (mouse) | *"no detectable Lrat message, lack of protein expression"* | Ruiz 2007, PMID 18055784 [S] |
| Lrat−/− and Rdh8/Abca4 combination knockouts | 9-cis-retinyl acetate gavage bypasses the defect and partly protects cones | Reviews (PMC2685698 and related, via search) |
| **Lrat−/− rat** (CRISPR/Cas9; *Rattus norvegicus*, NCBITaxon:10116) | *"progressively reduced ERG potentials ... from two weeks of age onwards"*; retinal thickness about 80% of normal by 4 months | Koster 2021, PMID 34281288 [V] |
| Lrat−/− rat, AAV gene therapy | Structural and functional rescue | PMID 41807804 [V] |

- **How well the models match human disease:** They reproduce the biochemical block, ERG loss and photoreceptor degeneration well.
- **Limitations:**
  - Rodents have rod-dominated retinas and no macula.
  - The rate of degeneration differs from humans.
  - Patient-derived iPSC-RPE or organoid models were not identified in this search.
- **Resources:** MGI, RGD, IMSR.

---

## Key Citations

| PMID | Reference | Topic |
|---|---|---|
| 11381255 | Thompson DA et al., Nat Genet 2001 | Discovery |
| 17011878 | Sénéchal A et al., Am J Ophthalmol 2006 | Homozygous c.217_218delAT |
| 17438524 | Sweeney MO et al., Mol Vis 2007 | Low prevalence |
| 22570351 | Dev Borman A et al., IOVS 2012 | Phenotype |
| 22559933 | Littink KW et al., Ophthalmology 2012 | Retinitis punctata albescens |
| 29973277 | Chen Y et al., Hum Genomics 2018 | Splice variant |
| 31448181 | Talib M et al., TVST 2019 | Long-term cohort |
| 40394841 | Deng WL et al., Ophthalmic Genet 2025 | p.Arg193Ile |
| 25030840 | Koenekoop RK et al., Lancet 2014 | QLT091001 phase 1b |
| 26656277 | Scholl HP et al., PLoS One 2015 | QLT091001 in RP |
| 26448901 | Wen Y, Birch DG, TVST 2015 | OCT predictor of response |
| 21268677 | Koenekoop RK, Ophthalmic Genet 2011 | Apoptosis mechanism |
| 14684738 | Batten ML et al., J Biol Chem 2004 | Lrat−/− mouse |
| 18296659 | Fan J et al., IOVS 2008 | Cone opsin mistrafficking (mouse) |
| 18055784 | Ruiz A et al., IOVS 2007 | Conditional Lrat ablation (mouse) |
| 34281288 | Koster C et al., IJMS 2021 | Lrat−/− rat |
| 41807804 | El-Kalaani AM et al., Gene Ther 2026 | AAV-LRAT in rat |

**Web sources:**
- [ClinicalTrials.gov NCT01014052](https://clinicaltrials.gov/study/NCT01014052)
- [GeneReviews LCA/EOSRD overview NBK531510](https://www.ncbi.nlm.nih.gov/books/NBK531510/)
- [AAO LCA review](https://www.aao.org/disease-review/leber-congenital-amaurosis-4)
- [Nature Genetics 2001 correspondence](https://www.nature.com/articles/ng0601_123)
- [Sweeney 2007, PMC2669503](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2669503/)
- [Talib 2019, PMC6703192](https://pmc.ncbi.nlm.nih.gov/articles/PMC6703192)
- [LRAT-like protein structures, PMC3390653](https://pmc.ncbi.nlm.nih.gov/articles/PMC3390653)
- [LRAT-like protein structures, PMC4270908](https://pmc.ncbi.nlm.nih.gov/articles/PMC4270908)
- [9-cis retinoid rescue in mouse models, PMC2685698](https://pmc.ncbi.nlm.nih.gov/articles/PMC2685698/figure/fig4)
- [Koenekoop 2014 Lancet trial, PMC4687523](https://pmc.ncbi.nlm.nih.gov/articles/PMC4687523)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search)
- [HGNC LRAT record](https://rest.genenames.org/fetch/symbol/LRAT)
- [OLS4 MONDO search](https://www.ebi.ac.uk/ols4/api/search?q=LRAT&ontology=mondo)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 6 |
| References weighed for topical relevance | 22 |
| On topic | 17 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42580408` (1 mention) - Reconstitution of the LnsAB lipoprotein N-acylation system complex from Staphylococcus aureus and characterization of substrate preference.
  - shared terms: none

Weighed against this report's own most characteristic terms: `lrat`, `gene`, `disease`, `retinal`, `lca`, `severe`, `visual`, `mouse`, `unverified`, `genetic`, `rpe65`, `patient`, `via`, `dystrophy`, `variant`, `cause`, `photoreceptor`, `cohort`, `human`, `loss`.

22 of 28 references resolved; the rest could not be looked up either way.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`, `RGD`, `EXT_ID`, `ORPHA`.

27 of 32 terms resolved to a current term; the rest could not be looked up either way.