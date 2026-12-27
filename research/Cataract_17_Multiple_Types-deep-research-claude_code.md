---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:47:32.178116'
end_time: '2026-12-23T19:56:19.426072'
duration_seconds: 527.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 17 Multiple Types
  mondo_id: MONDO:0012688
  category: Mendelian
  causal_genes: CRYBB1
  omim_id: OMIM:611544
  synonyms: CRYBB1 early-onset non-syndromic cataract; CTRCT17; early-onset non-syndromic
    cataract caused by mutation in CRYBB1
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
  web_search_requests: 6
  num_turns: 21
  total_cost_usd: 1.6264658550000002
  session_id: 40fd19e3-7cb3-4f7e-a8f2-d5042c4f1147
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 56
  retrieval_calls: 53
  assistant_text_blocks: 9
citation_count: 14
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 14
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 15
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 15
  not_configured: 4
  not_configured_terms:
  - DOID:0110270
  - GARD:0024881
  - MGI:104992
  - MGI:5313510
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 17 Multiple Types
- **MONDO ID:** MONDO:0012688 (if available)
- **Causal gene(s):** CRYBB1
- **OMIM:** OMIM:611544
- **Synonyms:** CRYBB1 early-onset non-syndromic cataract; CTRCT17; early-onset non-syndromic cataract caused by mutation in CRYBB1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 17 Multiple Types** covering all of the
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

I'll research this disease now. Let me load the search tool and begin retrieving sources.

Let me retrieve the key primary sources and additional topics in parallel.

PMC/OMIM are behind bot checks. Let me use NCBI E-utilities directly, which returns clean data.

Bash curl needs approval unavailable here. Let me use Europe PMC via the fetch agent, which isn't bot-gated.

Good PMIDs gathered. Let me retrieve the older landmark papers and key abstracts via targeted Europe PMC queries.

I have the core literature. Let me retrieve mechanism detail and ontology/phenotype specifics.

Let me retrieve precise ontology identifiers and the UniProt record via EBI services.

Let me fill the last gap — Orphanet/ICD/MONDO identifiers — then write the report.

I have retrieved sufficient primary and database sources. Here is the report.

---

# Cataract 17, Multiple Types (CTRCT17) — Disease Characteristics Research Report

**Interpretation note:** This report covers the disease `MONDO:0012688 (cataract 17 multiple types)` = OMIM 611544 = CTRCT17, an **early-onset non-syndromic cataract caused by mutation in the gene CRYBB1** (crystallin beta B1; `HGNC:2397`). All identifiers and the causal gene were confirmed by retrieval during this session. Because CTRCT17 is a rare, essentially lens-restricted Mendelian disorder, the literature is small and dominated by individual-family mutation reports; several sections of the template (immune involvement, metabolomics, zoonosis, survival statistics, etc.) are not applicable and are marked as such rather than filled from memory. Evidence sources are human clinical/genetic unless otherwise noted.

**Sources retrieved this session (consolidated):** MONDO/OLS ([MONDO:0012688 term record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012688)), UniProt [P53674 via EBI Proteins API](https://www.ebi.ac.uk/proteins/api/proteins/P53674), [GeneCards CRYBB1](https://www.genecards.org/card/CRYBB1), [MedGen 854781](https://https.ncbi.nlm.nih.gov/medgen/854781), and PubMed/Europe PMC records PMID [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/), [18432316](https://pubmed.ncbi.nlm.nih.gov/18432316/), [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/), [19461930](https://pubmed.ncbi.nlm.nih.gov/19461930/), [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/), [33243271](https://pubmed.ncbi.nlm.nih.gov/33243271/), [37356717](https://pubmed.ncbi.nlm.nih.gov/37356717/), [41559635](https://pubmed.ncbi.nlm.nih.gov/41559635/), [42091610](https://pubmed.ncbi.nlm.nih.gov/42091610/), and the epidemiology reviews PMID [27334676](https://pubmed.ncbi.nlm.nih.gov/27334676/). OMIM and PMC HTML pages were bot-gated and could not be read directly; data from them was recovered via E-utilities/Europe PMC APIs and MONDO/UniProt cross-references.

---

## 1. Disease Information

**Overview.** CTRCT17 is a form of hereditary, early-onset (typically congenital) non-syndromic cataract — an opacification of the crystalline lens — caused by mutations in **CRYBB1**, the gene encoding β-crystallin B1 (βB1-crystallin), a major structural protein of the lens. The MONDO definition retrieved verbatim is: *"Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the CRYBB1 gene"* ([MONDO:0012688](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012688)). The "multiple types" designation reflects that different CRYBB1 variants produce several morphological lens phenotypes (congenital nuclear, nuclear pulverulent, and Y-suture/polar opacities) and both dominant and recessive inheritance ([MedGen 854781](https://https.ncbi.nlm.nih.gov/medgen/854781); UniProt [P53674](https://www.ebi.ac.uk/proteins/api/proteins/P53674)).

**Key identifiers** (all retrieved from the MONDO:0012688 cross-reference list):
- **MONDO:** MONDO:0012688
- **OMIM:** 611544
- **MeSH:** C566923
- **UMLS:** C3888124
- **MedGen:** 854781 (UID)
- **DOID:** DOID:0110270
- **GARD:** GARD:0024881
- **Orphanet (ORPHA):** none listed in the MONDO xref set; CTRCT17 falls under the broader Orphanet concept of early-onset/congenital non-syndromic cataract (specific ORPHA ID not confirmed this session — **data not retrieved**).
- **ICD-10/ICD-11:** no specific code in the MONDO xref set; hereditary congenital cataract is coded generically (ICD-10 Q12.0 "congenital cataract") — **specific mapping not verified this session**.
- **Causal gene:** `HGNC:2397 (CRYBB1)`; NCBI Gene 1414; Ensembl ENSG00000100122; UniProt P53674 (CRBB1_HUMAN); cytoband 22q12.1 ([MedGen 854781](https://https.ncbi.nlm.nih.gov/medgen/854781); [GeneCards](https://www.genecards.org/card/CRYBB1)). (Note: early linkage papers localized the β-crystallin cluster to 22q11.2–q12; MedGen/current assemblies place CRYBB1 at 22q12.1.)

**Synonyms / alternative names** (verbatim exact synonyms from MONDO:0012688): "CRYBB1 early-onset non-syndromic cataract"; "CTRCT17"; "early-onset non-syndromic cataract caused by mutation in CRYBB1". A clinically overlapping allelic entity is **congenital cataract, microcornea syndrome** ("CRYBB1 mutations may be a cause of congenital cataract and microcornea syndrome" — UniProt disease comment, [P53674](https://www.ebi.ac.uk/proteins/api/proteins/P53674)).

**Information source type.** Aggregated disease-level resources (OMIM/MONDO/UniProt/MedGen) plus individual-family case/mutation reports (EHR-adjacent clinical pedigrees). This is **not** derived from large EHR cohorts; the disease is defined from Mendelian family studies.

---

## 2. Etiology

**Primary causal factor — genetic.** CTRCT17 is a monogenic disorder caused by germline mutations in **CRYBB1**. It is one of ~13 crystallin genes implicated in pediatric/congenital cataract; a 2026 ClinGen-protocol curation rated **CRYBB1 as "Definitive" for autosomal dominant pediatric cataract** (alongside CRYAA, CRYAB, CRYBA1, CRYBB2, CRYGC, CRYGD) (Ing et al. 2026, PMID [42091610](https://pubmed.ncbi.nlm.nih.gov/42091610/)).

**Genetic risk/causal factors.** The causal variants are CRYBB1 coding mutations (nonsense, frameshift, start-loss, in-frame/large deletions, and some missense — see Section 4). There are no established common-variant *susceptibility loci* specific to CTRCT17; it is a classic high-penetrance Mendelian cataract rather than a complex trait. **Consanguinity** is a major risk factor for the recessive forms: both the Bedouin (Cohen et al. 2007, PMID [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/)) and the Somali/consanguineous (Meyer et al. 2009, PMID [19461930](https://pubmed.ncbi.nlm.nih.gov/19461930/)) recessive families were consanguineous, and **founder effects** operate (a recurrent Saudi CRYBB1 founder deletion in 10 families; Khan et al. 2015, PMID [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/)).

**Environmental risk factors.** For this *genetic* entity, environmental factors are **not causal**. (General age-related and secondary cataract risk factors — UV, smoking, corticosteroids, diabetes — relate to age-related cataract, a distinct phenotype, not CTRCT17.)

**Protective factors.** No genetic or environmental protective factors specific to CTRCT17 have been reported (**data not available**).

**Gene–environment interactions.** None established for CTRCT17 (**not applicable / data not available**). One functional study implicates oxidative stress as a *downstream* mechanism (see Section 6), but no environmental modifier of penetrance is documented.

---

## 3. Phenotypes

The phenotype is essentially confined to the **ocular lens**. Reported manifestations (clinical signs/physical) with suggested HPO terms (all IDs verified via OLS this session):

| Phenotype | HPO term | Characteristics |
|---|---|---|
| Cataract (lens opacity) | `HP:0000518 (Cataract)` | Core feature; bilateral; visually significant |
| Nuclear cataract | `HP:0100018 (Nuclear cataract)` | Most common morphology reported for CRYBB1; central/nuclear opacity |
| Pulverulent ("dust-like") cataract | `HP:0010693 (Pulverulent cataract)` | Reported in dominant (Mackay 2002) and recessive (Meyer 2009) families; Khan 2015 recessive families all had bilateral central pulverulent cataract |
| Congenital/developmental onset | `HP:0000519 (Developmental cataract)` (exact synonym "Congenital cataract") | Onset at/near birth |
| Microcornea | `HP:0000482 (Microcornea)` | In the allelic cataract–microcornea phenotype (UniProt S129R) |
| Nystagmus | `HP:0000639 (Nystagmus)` | Listed among CRYBB1 clinical features (MedGen, "From HPO") — secondary to early visual deprivation |
| Amblyopia | `HP:0000646 (Amblyopia)` | Listed among CRYBB1 features (MedGen) — secondary |

MedGen's HPO-derived feature list for CTRCT17 includes "amblyopia, developmental cataract, nystagmus, microcornea, nuclear cataract, pulverulent cataract" ([MedGen 854781](https://https.ncbi.nlm.nih.gov/medgen/854781)). Dominant pedigrees also describe Y-suture and polar opacities.

**Phenotype characteristics.**
- **Age of onset:** congenital / early childhood (the lens opacity is present at or shortly after birth).
- **Severity:** variable — from visually significant dense nuclear cataract requiring surgery to milder pulverulent opacities; recessive founder cases (Khan 2015, PMID [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/)) were bilateral central pulverulent.
- **Progression:** congenital cataracts are generally stable-to-slowly-progressive; early dense opacity causes form-deprivation effects.
- **Frequency/penetrance among affected individuals:** high in dominant families (Mackay 2002: 8 affected across 4 generations cosegregating; PMID [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/)). Marked **phenotypic variability "even among patients with the same mutation"** has been noted for recurrent CRYBB1 variants (Alsugair et al. 2026, Saudi cohort, PMID 41899338 — reported via Europe PMC search; abstract-level).

**Quality-of-life impact.** Bilateral congenital cataract is a leading cause of treatable childhood blindness; untreated or late-treated dense cataract causes irreversible deprivation amblyopia, nystagmus, and lifelong visual disability. No CTRCT17-specific EQ-5D/SF-36 data were retrieved (**disease-specific QoL instruments not available**); impact is inferred from the childhood-cataract literature (see Section 9/11).

---

## 4. Genetic / Molecular Information

**Causal gene.** `HGNC:2397 (CRYBB1)` / NCBI Gene 1414 / Ensembl ENSG00000100122 / UniProt P53674, at 22q12.1, within the β-crystallin gene cluster (with CRYBA4, CRYBB2, CRYBB3) ([GeneCards](https://www.genecards.org/card/CRYBB1); [MedGen](https://https.ncbi.nlm.nih.gov/medgen/854781)). The protein is 252 aa, ~28,023 Da ([UniProt P53674](https://www.ebi.ac.uk/proteins/api/proteins/P53674)).

**Pathogenic variants (retrieved):**

| Variant (protein / cDNA) | Type | Inheritance / phenotype | Source (PMID) |
|---|---|---|---|
| **G220X** (p.Gly220Ter; exon 6 G→T) | nonsense (truncation, disrupts 4th Greek key) | **AD** pulverulent cataract; first AD CRYBB1 mutation | Mackay et al. 2002, [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/) |
| **p.Q223X** (exon 6 C→T) | nonsense | **AD** congenital nuclear cataract (Chinese pedigree, LOD 3.31) | Yang et al. 2008, [18432316](https://pubmed.ncbi.nlm.nih.gov/18432316/) |
| **delG168 / c.168delG** (exon 2) | frameshift → missense at aa57, truncation at aa107 | **AR** congenital nuclear cataract; two consanguineous Bedouin founder families (LOD >6.57) | Cohen et al. 2007, [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/) |
| **c.2T>A (p.Met1Lys)** | start-loss (initiation codon) | **AR** nuclear pulverulent cataract; "first initiation codon mutation in a human crystallin gene" | Meyer et al. 2009, [19461930](https://pubmed.ncbi.nlm.nih.gov/19461930/) |
| **Recurrent Saudi founder deletion** | deletion (truncating) | **AR**; 10 families, bilateral central pulverulent | Khan et al. 2015, [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/) |
| **W219\*** and **Y206\*** | nonsense (truncating) | **AD** congenital cataract (British families) | Berry et al. 2020, [33243271](https://pubmed.ncbi.nlm.nih.gov/33243271/) |
| **Y204X** | nonsense → 49-residue C-terminal truncation | congenital cataract; structural/aggregation study | Jing et al. 2023, [37356717](https://pubmed.ncbi.nlm.nih.gov/37356717/) |
| **c.688_733del** | deletion (reported heterozygous) | **AD** congenital nuclear cataract (Han Chinese); functional LEC assays | Li et al. 2026, [41559635](https://pubmed.ncbi.nlm.nih.gov/41559635/) |
| **V96F** (VAR_070030) | missense | CTRCT17 | UniProt, PMID 23508780 |
| **S129R** (VAR_065296, rs1114167433) | missense, likely pathogenic | AD congenital cataract **+ microcornea** | UniProt, PMID 21972112 |
| **D170Y** (VAR_084783) | missense, VUS | CTRCT17 | UniProt, PMID 29914532 |
| **p.206–252del / p.219–252del** (VAR_084784/5) | C-terminal deletions, VUS | CTRCT17 | UniProt, PMID 33243271 |
| **R230C** (VAR_084786, rs762942964) | missense, VUS | CTRCT17 | UniProt, PMID 29386872 |

**Variant classification (ACMG/AMP).** The spectrum spans Pathogenic/Likely pathogenic truncating and start-loss variants to several Uncertain-significance missense/C-terminal deletions (per UniProt curation above). **Variant types:** predominantly loss-of-function–type truncating (nonsense, frameshift, start-loss, large deletion), plus a minority of missense.

**Allele frequency.** These are rare, often family-private or founder alleles; dbSNP IDs exist for S129R (rs1114167433) and R230C (rs762942964). Specific gnomAD frequencies were **not retrieved this session** (expected to be absent/ultra-rare).

**Somatic vs germline:** all germline. (No COSMIC/somatic relevance — **not applicable**.)

**Functional consequences:** truncating variants reduce βB1-crystallin solubility and promote misfolding/aggregation (loss of function with a likely **dominant-negative/aggregation** component in AD families; see Section 6). Recessive start-loss/frameshift alleles are effectively null.

**Modifier genes / epigenetics / chromosomal abnormalities.** No CTRCT17-specific modifier genes, epigenetic marks, or chromosomal abnormalities were retrieved (**data not available**). The disease is a single-gene coding disorder, not a contiguous-gene/structural syndrome.

---

## 5. Environmental Information

**Not applicable.** CTRCT17 is a monogenic disorder with no established environmental, lifestyle, toxic, or infectious contributors. No CTD/exposure associations specific to CRYBB1 cataract were retrieved (**data not available**). (Environmental factors such as UV, smoking, and corticosteroids pertain to *age-related/secondary* cataract, a different disease.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A germline **CRYBB1 mutation** (truncating, start-loss, deletion, or destabilizing missense) **leads to** an abnormal or absent βB1-crystallin protein. *(Demonstrated — multiple families, Section 4.)*
2. For truncating variants (e.g., G220X), loss of the C-terminal region **disrupts the fourth Greek key motif** of the two-domain β/γ-crystallin fold. *(Inferred from structure + proposed by Mackay 2002, PMID [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/).)*
3. This **results in** a protein that is **significantly less soluble than wild type** — recombinant G220X βB1-crystallin was markedly less soluble in bacteria. *(Demonstrated in vitro, PMID [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/).)*
4. Reduced solubility / altered inter-protein interactions **lead to** protein **misfolding, higher-order oligomerization, aggregation, and increased degradation**; the Y204X truncation (loss of 49 C-terminal residues) was shown biochemically and in cells to be "significantly more prone to aggregate and degrade than WT," with altered surface properties driving abnormal inter-protein interactions. *(Demonstrated — crystal structure at 1.2 Å + cell assays, Jing et al. 2023, PMID [37356717](https://pubmed.ncbi.nlm.nih.gov/37356717/).)*

   **Branch (recessive null alleles):** c.2T>A (Met1Lys) abolishes translation initiation and delG168 frameshifts early → effective **loss of βB1-crystallin**, depleting a normal structural component of the lens. *(Inferred from molecular nature, PMIDs [19461930](https://pubmed.ncbi.nlm.nih.gov/19461930/), [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/).)*

5. Aggregation/depletion of crystallin **disrupts the highly ordered short-range protein packing** required for lens transparency, **leading to** light scattering. *(Inferred from crystallin biology.)*
6. In lens epithelial cells, the mutant protein **additionally triggers** elevated intracellular **ROS**, impaired proliferation/migration, **G1 cell-cycle arrest**, and **mitochondrial apoptosis** via Bax/Bcl-2 imbalance and caspase-3 activation. *(Demonstrated for c.688_733del in human LECs, Li et al. 2026, PMID [41559635](https://pubmed.ncbi.nlm.nih.gov/41559635/).)*
7. The resulting lens opacity **results in** the clinical cataract (nuclear/pulverulent), and when dense and congenital, **leads to** form-deprivation amblyopia and nystagmus. *(Clinical, Section 3.)*

**Supporting detail by category:**
- **Protein dysfunction:** βB1-crystallin has a "two-domain beta-structure, folded into four very similar Greek key motifs" (UniProt DOMAIN annotation, [P53674](https://www.ebi.ac.uk/proteins/api/proteins/P53674)); four PROSITE Greek-key domains span residues 59–98, 99–143, 149–190, 191–233. Truncations remove the 4th motif → instability/misfolding (GO:0005212 structural constituent of eye lens is lost or impaired).
- **Cellular processes:** apoptosis, cell-cycle arrest, impaired proliferation/migration, oxidative stress (Li 2026).
- **Molecular pathways:** intrinsic/mitochondrial apoptosis (Bax/Bcl-2/caspase-3) (Li 2026). Canonical signaling cascades (Wnt/MAPK/mTOR) were **not implicated** in retrieved data.
- **Metabolic / immune involvement:** no metabolic defect; **no immune involvement** (not an inflammatory or autoimmune disease) — **not applicable**.
- **Tissue damage mechanism:** oxidative stress and protein aggregation in lens tissue; no ischemia/fibrosis/necrosis (a Crybb2 "Philly" mouse shows EMT/fibrosis, but that is a different gene — not CRYBB1).
- **Molecular profiling (omics):** no CTRCT17-specific transcriptomic/proteomic/metabolomic signatures retrieved (**data not available**). One structural proteomics datum: the 1.2 Å crystal structure of the Y204X-truncated N-terminal domain forming an atypical dimer (PMID [37356717](https://pubmed.ncbi.nlm.nih.gov/37356717/)).

**Upstream vs downstream:** mutation → protein destabilization/aggregation (upstream) → lens light-scattering + LEC oxidative/apoptotic damage (downstream) → cataract → amblyopia/nystagmus (most downstream, secondary).

**Suggested ontology terms:** `GO:0005212 (structural constituent of eye lens)`, `GO:0002088 (lens development in camera-type eye)`, `GO:0007601 (visual perception)`, `GO:0042803 (protein homodimerization activity)`; cell type `CL:0011004 (lens fiber cell)`; location `UBERON:0000965 (lens of camera-type eye)`.

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** the crystalline lens of the eye — `UBERON:0000965 (lens of camera-type eye)`. The opacity is typically in the **lens nucleus** (nuclear cataract). **Body system:** visual/sensory (ocular). **Secondary:** retina/visual cortex functionally (form deprivation → amblyopia) and ocular motor system (nystagmus); microcornea involves the cornea in the allelic syndrome.
- **Tissue/cell level:** lens fiber cells — `CL:0011004 (lens fiber cell)` — which synthesize and lifelong-retain crystallins; lens epithelial cells are the site of the demonstrated ROS/apoptosis phenotype (Li 2026, PMID [41559635](https://pubmed.ncbi.nlm.nih.gov/41559635/)).
- **Subcellular level:** cytoplasm of lens fiber cells (crystallins are dominant cytoplasmic structural proteins); mitochondria are implicated in the apoptotic branch (Li 2026). No specific GO cellular-component term is annotated for CRYBB1 in UniProt (**CC not listed**).
- **Localization / lateralization:** **bilateral** in reported families (e.g., Khan 2015 "bilateral central pulverulent cataract", PMID [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/)).

---

## 8. Temporal Development

- **Onset:** congenital / early childhood ("early-onset non-syndromic cataract," MONDO:0012688). Pattern is essentially **congenital (present at or near birth)**.
- **Progression:** congenital lens opacities are generally stable or slowly progressive; the critical determinant of outcome is the **critical period of visual development** — dense bilateral cataract must be removed early (classically within the first weeks–few months of life) to prevent irreversible deprivation amblyopia.
- **Course:** chronic/lifelong structural lesion; "remission" does not occur spontaneously — resolution requires surgery.
- No formal disease-staging system exists for congenital cataract (**not applicable**); morphology (nuclear, pulverulent, polar, sutural) rather than stage is used.

---

## 9. Inheritance and Population

**Inheritance.** CTRCT17 shows **both autosomal dominant and autosomal recessive** inheritance depending on the variant. GenCC/ClinGen-type curation rates **AD as Definitive and AR as Strong** for CRYBB1 (GenCC summary via GeneBe; ClinGen curation "Definitive" AD, Ing 2026, PMID [42091610](https://pubmed.ncbi.nlm.nih.gov/42091610/)). AD: G220X (PMID [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/)), Q223X (PMID [18432316](https://pubmed.ncbi.nlm.nih.gov/18432316/)), W219\*/Y206\* (PMID [33243271](https://pubmed.ncbi.nlm.nih.gov/33243271/)). AR: delG168 (PMID [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/)), c.2T>A (PMID [19461930](https://pubmed.ncbi.nlm.nih.gov/19461930/)), Saudi founder deletion (PMID [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/)).

- **Penetrance:** high in dominant families (full cosegregation in Mackay 2002). Precise penetrance figures **not quantified** in retrieved data.
- **Expressivity:** variable — "phenotypic variability even among patients with the same mutation" reported (Alsugair 2026, Europe PMC).
- **Founder effects:** yes — recurrent founder deletions in Saudi (Khan 2015, PMID [26622071](https://pubmed.ncbi.nlm.nih.gov/26622071/)) and Bedouin delG168 (Cohen 2007, PMID [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/)) populations.
- **Consanguinity:** central to the recessive forms (consanguineous Bedouin, Somali, Saudi families).
- **Anticipation / germline mosaicism / carrier frequency:** no evidence of anticipation (not a repeat-expansion disorder); no mosaicism reports; carrier frequency not established (**data not available**).

**Epidemiology.** No CTRCT17-specific prevalence exists; it is a rare subset of hereditary congenital cataract. For context, pooled **congenital cataract prevalence ≈ 4.24 per 10,000** (meta-analysis of 27 studies; Wu et al. 2016, Sci Rep, PMID [27334676](https://pubmed.ncbi.nlm.nih.gov/27334676/)), with childhood-cataract prevalence ranging 0.32–22.9 per 10,000 and congenital 0.63–9.74 per 10,000 (median 1.71), incidence 1.8–3.6 per 10,000/year (Sheeladevi et al., *Eye*). CRYBB1's exact contribution to this burden is unclear (a minority of crystallin-gene cataracts). **Sex ratio:** autosomal, no strong sex bias expected (not specifically quantified). **Geographic variation:** founder alleles concentrate cases in specific Middle Eastern/African consanguineous populations.

---

## 10. Diagnostics

- **Clinical diagnosis:** slit-lamp biomicroscopy / ophthalmoscopy identifies and classifies the lens opacity (nuclear, pulverulent, sutural); red-reflex screening in neonates. Visual acuity assessment, keratometry/biometry (to detect microcornea in the allelic phenotype).
- **Genetic testing (confirmatory, the key diagnostic modality for CTRCT17):**
  - **Single-gene testing / crystallin & congenital-cataract gene panels** — CRYBB1 is included on inherited-cataract NGS panels (used in the Bulgarian and Chinese cohort studies).
  - **Whole-exome sequencing (WES)** is the common discovery approach in families (e.g., Berry et al. 2020 WES of British families, PMID [33243271](https://pubmed.ncbi.nlm.nih.gov/33243271/)).
  - **Homozygosity/autozygosity mapping** was decisive for recessive founder variants (SNP-array autozygosity in Meyer 2009, PMID [19461930](https://pubmed.ncbi.nlm.nih.gov/19461930/); microsatellite homozygosity in Cohen 2007, PMID [17460281](https://pubmed.ncbi.nlm.nih.gov/17460281/)).
  - **Sanger confirmation / RFLP** (e.g., BfaI RFLP for Q223X, PMID [18432316](https://pubmed.ncbi.nlm.nih.gov/18432316/)).
  - WGS, chromosomal microarray, karyotyping, FISH, mtDNA, and repeat-expansion testing are **not indicated** for this single-gene coding disorder.
- **Biomarkers / labs / imaging / electrophysiology / biopsy:** no blood/urine biomarker; diagnosis is clinical + molecular. No disease-specific imaging beyond ophthalmic exam. (**Other modalities not applicable.**)
- **Omics-based diagnostics:** not used clinically (**not applicable**).
- **Differential diagnosis:** other crystallin-gene cataracts (CRYAA, CRYAB, CRYBA1, CRYBB2, CRYBB3, CRYGC/D), connexin cataracts (GJA3/GJA8), and syndromic/metabolic congenital cataracts (e.g., galactosemia, Lowe syndrome — distinguished by systemic features); CRYBB1 cataract is **non-syndromic** (±microcornea).
- **Screening:** universal neonatal **red-reflex screening** detects congenital cataract; **cascade/carrier and prenatal/PGT testing** are possible once a family variant is known (see Section 13).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** CTRCT17 is **not life-limiting**; mortality/survival statistics are **not applicable** (normal life expectancy).
- **Morbidity / function:** the key outcome is visual. With **timely surgery and amblyopia management**, good functional vision is achievable; untreated or late-treated dense bilateral congenital cataract causes **irreversible deprivation amblyopia, nystagmus, and lifelong low vision/blindness** — congenital cataract is a leading cause of treatable childhood blindness (childhood-blindness literature; see Section 9 epidemiology reviews).
- **Prognostic factors:** cataract density and location (dense central/nuclear worse), **laterality** (bilateral dense), and above all **age at surgery** relative to the visual critical period; presence of microcornea or other anterior-segment anomaly can worsen surgical prognosis.
- **Complications of the condition/treatment:** deprivation amblyopia, strabismus, nystagmus; post-surgical aphakia/pseudophakia management, risk of secondary glaucoma and posterior capsule opacification (general pediatric-cataract-surgery risks).
- No disease-specific QoL/PROM data retrieved (**data not available**).

---

## 12. Treatment

**There is no pharmacological or gene therapy for CTRCT17; management is surgical and rehabilitative.**

- **Surgical (primary, definitive):** **cataract extraction (lensectomy)** with visual rehabilitation — the mainstay for visually significant congenital cataract. Timing within the visual critical period is critical. Suggested NCIT concept: *cataract surgery / lens extraction* (NCIT term not individually verified this session — **ontology ID not confirmed**).
- **Rehabilitative/supportive:** optical correction of resulting aphakia (aphakic glasses, contact lenses, or intraocular lens depending on age), and **aggressive amblyopia therapy** (occlusion/patching) — essential to outcome.
- **Pharmacotherapy / advanced therapeutics (gene, cell, RNA, targeted, immuno-):** **none approved or in trials specific to CTRCT17** (**not applicable / data not available**). Pharmacogenomics not relevant.
- **Experimental treatments:** no CTRCT17-specific clinical trials (NCT) were retrieved (**data not available**). Research is at the mechanistic stage (protein-aggregation and oxidative-stress biology; PMIDs [37356717](https://pubmed.ncbi.nlm.nih.gov/37356717/), [41559635](https://pubmed.ncbi.nlm.nih.gov/41559635/)).
- **Treatment strategy:** genotype does not currently alter the (surgical) treatment algorithm; management follows standard pediatric cataract pathways.

*NCIT clinical-intervention terms were not individually looked up this session; none are asserted to avoid guessing IDs.*

---

## 13. Prevention

- **Primary prevention:** not possible for a germline Mendelian disorder; options are reproductive — **genetic counseling**, carrier/cascade testing in affected families (especially consanguineous pedigrees with recessive founder alleles), and **prenatal diagnosis / preimplantation genetic testing (PGT)** once the family's CRYBB1 variant is known.
- **Secondary prevention (early detection):** **universal neonatal red-reflex screening** and prompt referral — the single most impactful intervention, enabling surgery within the critical period to prevent deprivation amblyopia.
- **Tertiary prevention:** amblyopia therapy and refractive/surgical follow-up to prevent lifelong visual disability and manage complications (glaucoma, PCO).
- **Counseling:** genetic counseling on AD (50% offspring risk) vs AR (consanguinity/carrier) transmission; founder-population awareness (Bedouin, Saudi).
- **Immunization / public-health / environmental / prophylaxis:** **not applicable** (non-infectious, non-environmental genetic disease).

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** mouse *Crybb1* (NCBI Gene 12960; MGI gene MGI:104992) — reported via mouse-phenotype resources. CRYBB1 is part of a conserved vertebrate β-crystallin cluster ([GeneCards](https://www.genecards.org/card/CRYBB1); Alliance of Genome Resources `HGNC:2397`).
- **Natural animal disease:** no well-characterized naturally occurring *CRYBB1* cataract in companion animals was retrieved this session (OMIA not confirmed — **data not available**). (Note: the classic spontaneous mouse "Philly" cataract is a **Crybb2** mutation, a *different* gene — do not attribute it to CRYBB1.)
- **Comparative biology:** β/γ-crystallin Greek-key architecture and lens-transparency function are evolutionarily conserved across vertebrates, so crystallin-destabilization mechanisms translate conceptually across species.
- **Taxonomy / zoonosis / cross-species transmission:** **not applicable** (non-infectious genetic disease). `NCBITaxon:9606 (Homo sapiens)` is the species of the human disease.

---

## 15. Model Organisms

- **Mouse (primary model system):** a reported **transgenic line expressing a human CRYBB1–CRYGC fusion** shows lens fiber degeneration and nuclear cataract (MGI genotype record, MGI:5313510) — a transgene, not a loss-of-function allele. A dedicated, published *Crybb1* knockout cataract model was **not located this session** (**data not available / gap**); large-scale IMPC data for *Crybb1* exist but a specific lens phenotype was not confirmed here.
- **Zebrafish:** reviewed as a general model for crystallin-associated congenital cataract (Rossen et al. 2025, Europe PMC) — not CRYBB1-specific.
- **In vitro / cellular models:** **human lens epithelial cells** transfected with mutant CRYBB1 (c.688_733del) recapitulate ROS elevation, G1 arrest, impaired proliferation/migration, and mitochondrial apoptosis (Li et al. 2026, PMID [41559635](https://pubmed.ncbi.nlm.nih.gov/41559635/)); **bacterial recombinant expression** demonstrated reduced solubility of G220X βB1-crystallin (Mackay 2002, PMID [12360425](https://pubmed.ncbi.nlm.nih.gov/12360425/)); **crystallographic/biochemical** characterization of the Y204X truncation showed aggregation and higher-order oligomerization (Jing 2023, PMID [37356717](https://pubmed.ncbi.nlm.nih.gov/37356717/)).
- **Phenotype recapitulation / limitations:** cellular and in-vitro models capture the **molecular** mechanism (misfolding, aggregation, solubility loss, oxidative/apoptotic stress) but not the organ-level developmental lens phenotype; no mouse model confirmed to fully recapitulate the human CTRCT17 cataract was retrieved.

---

## Summary of Ontology Term Suggestions (verified this session)

- **Disease:** `MONDO:0012688 (cataract 17 multiple types)`
- **Gene:** `HGNC:2397 (CRYBB1)`
- **Phenotypes:** `HP:0000518 (Cataract)`, `HP:0100018 (Nuclear cataract)`, `HP:0010693 (Pulverulent cataract)`, `HP:0000519 (Developmental cataract)`, `HP:0000482 (Microcornea)`, `HP:0000639 (Nystagmus)`, `HP:0000646 (Amblyopia)`
- **GO:** `GO:0005212 (structural constituent of eye lens)`, `GO:0002088 (lens development in camera-type eye)`, `GO:0007601 (visual perception)`, `GO:0042803 (protein homodimerization activity)`
- **Cell type:** `CL:0011004 (lens fiber cell)`
- **Anatomy:** `UBERON:0000965 (lens of camera-type eye)`
- **Species:** `NCBITaxon:9606 (Homo sapiens)`
- **CHEBI / NCIT:** no specific chemical entity or treatment term IDs are asserted (no drug therapy exists; IDs not looked up).

---

### Evidence/citation index (PMIDs)
12360425 (Mackay 2002, G220X, AD, solubility) · 18432316 (Yang 2008, Q223X, AD) · 17460281 (Cohen 2007, delG168, AR Bedouin founder) · 19461930 (Meyer 2009, c.2T>A Met1Lys, AR, first crystallin start-codon mutation) · 26622071 (Khan 2015, Saudi recessive founder deletion) · 33243271 (Berry 2020, W219*/Y206*, crystallin landscape) · 37356717 (Jing 2023, Y204X structure/aggregation) · 41559635 (Li 2026, c.688_733del, LEC apoptosis/ROS) · 42091610 (Ing 2026, ClinGen "Definitive" AD) · 27334676 (Wu 2016, congenital cataract prevalence meta-analysis).

**Caveats on retrieval:** OMIM's HTML entry 611544 and PMC full-text HTML were bot-gated in this session; variant annotations attributed to "UniProt" (V96F, S129R, D170Y, R230C, the C-terminal deletions, with their PMIDs 23508780/21972112/29914532/29386872) come from the retrieved UniProt P53674 record and were not independently cross-read in their source papers. Orphanet/ICD mappings and a confirmed *Crybb1* knockout phenotype were not retrieved and are flagged as data gaps above.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 14 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 15 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110270` (1 mention)
- `GARD:0024881` (1 mention)
- `MGI:104992` (1 mention)
- `MGI:5313510` (1 mention)

15 of 20 terms resolved to a current term; the rest could not be looked up either way.