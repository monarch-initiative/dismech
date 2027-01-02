---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-02T02:22:45.921263'
end_time: '2027-01-02T02:27:47.412612'
duration_seconds: 301.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hip Dysplasia, Beukes Type
  mondo_id: MONDO:0007726
  category: Mendelian
  causal_genes: UFSP2
  omim_id: OMIM:142669
  synonyms: BFHD; Beukes familial hip dysplasia; Cilliers-Beighton syndrome; premature
    degenerative osteoarthropathy of the hip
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
  web_search_requests: 8
  num_turns: 19
  total_cost_usd: 1.2699082150000003
  session_id: a7be7df4-93e6-44db-a740-1196c80b1ac0
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 119
  retrieval_calls: 116
  assistant_text_blocks: 3
citation_count: 0
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:43141012
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 41
  not_configured: 3
  not_configured_terms:
  - OMIM:142669
  - GARD:0002690
  - ORPHA:2114
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hip Dysplasia, Beukes Type
- **MONDO ID:** MONDO:0007726 (if available)
- **Causal gene(s):** UFSP2
- **OMIM:** OMIM:142669
- **Synonyms:** BFHD; Beukes familial hip dysplasia; Cilliers-Beighton syndrome; premature degenerative osteoarthropathy of the hip
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hip Dysplasia, Beukes Type** covering all of the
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

Bash network access isn't permitted; I'll use WebSearch and the web-fetch agent.

I've finished gathering sources and am writing the report now.

# Hip Dysplasia, Beukes Type (MONDO:0007726): Disease Characteristics Report

**Scope and caveats.** This report covers **hip dysplasia, Beukes type** (MONDO:0007726, OMIM:142669). Its causal gene is **UFSP2** (HGNC:25640, UFM1-specific peptidase 2, chromosome 4q35.1). The related disorder spondyloepimetaphyseal dysplasia, Di Rocco type (MONDO:0060702) is caused by other heterozygous UFSP2 variants. It appears here only where it helps define genotype–phenotype relationships.

Almost everything known about this disease comes from **one extended Afrikaner / South African family**. As a result, frequencies, prevalence and natural history rest on very little data.

Some sources could not be read:
- PubMed record pages, Orphanet, MalaCards and ClinVar blocked automated access.
- I could not read the full text of the Watson 2015 and Roby 1999 papers.
- For Europe PMC abstracts I was restricted to short quotes. Quoted text below is limited to what was retrieved.

Sources used:
- Europe PMC records
- The OLS4 ontology API
- HGNC REST
- KEGG H01817
- NIH GARD (GARD:0002690)
- The full text of Mattern et al. 2023 (PMC10193157)

---

## 1. Disease Information

**Overview.** Beukes hip dysplasia (BHD) is a rare autosomal dominant primary bone dysplasia confined to the hip. The proximal femur is misshapen on both sides, and severe degenerative osteoarthropathy of the hip follows, beginning in childhood.
- Cilliers & Beighton (1990) described 47 affected people across six generations of one Afrikaner family. Hip pain began in early childhood, and the femoral capital epiphyses were severely flattened and irregular. General health and height were largely preserved. They wrote: *"Pedigree data indicate autosomal dominant inheritance with a reasonably consistent phenotypic expression"* (PMID 2389793; Am J Med Genet 1990;36(4):386-390; doi:10.1002/ajmg.1320360403).
- Mattern et al. (2023) contrast it with the other UFSP2 disorder: *"In contrast to SEMDDR, BHD is characterized by isolated premature degenerative osteoarthritis of the hip joints lacking additional skeletal anomalies"* (PMID 37214758; PMC10193157).

**Identifiers** (from MONDO cross-references via OLS4, KEGG H01817 and GARD):

| Resource | ID |
|---|---|
| MONDO | MONDO:0007726 (hip dysplasia, Beukes type) |
| OMIM | 142669 (phenotype); 611482 (UFSP2 gene) |
| Orphanet | ORPHA:2114 (from the MONDO xref; the Orphanet page itself was not reachable) |
| MeSH | C564185 (supplementary concept) |
| UMLS | C1840572 |
| MedGen | 333593 |
| SNOMED CT | 721148005 |
| DOID | 0111367 |
| GARD | 0002690 |
| ICD-11 | LB74 "Structural developmental anomalies of pelvic girdle" (KEGG mapping) |
| ICD-10 | No specific code. GARD's ICD-10 field is empty. |
| KEGG DISEASE | H01817 |

**Synonyms** (MONDO): Beukes familial hip dysplasia; BFHD; BHD; Cilliers-Beighton syndrome; premature degenerative osteoarthropathy of the hip; hip dysplasia, Beukes type.

**Type of evidence.** The data come from aggregated disease-level resources (OMIM, MONDO, GARD, KEGG) and from family-based clinical and genetic studies of a single kindred. No EHR-derived data exist.

---

## 2. Etiology

**Causal factors.** The cause is genetic: a heterozygous germline missense variant in **UFSP2**, c.868T>C, p.(Tyr290His), in exon 8.
- Watson et al. (2015) found this variant in all 17 affected family members genotyped, with a LOD score of 10.4 (PMID 26428751; S Afr Med J 2015;105(7):558-563; doi:10.7196/SAMJnew.7917).
- From the abstract: *"The mutation predicts the substitution of a highly conserved amino acid, p.Tyr290His, in the encoded protein."*
- Recombinant mutant protein could no longer cleave the C terminus of Ufm1. The PubMed snippet reads: *"the BHD mutation abolishes UFSP2-mediated C-terminal cleavage of its substrate, Ufm1."*

**How the locus was found.** Linkage placed the locus in an 11-cM region of 4q35 (Roby et al. 1999, PMID 10053028; Am J Hum Genet 64:904-908; doi:10.1086/302291). Watson et al. (2015) then narrowed it to 1.33 Mb, cutting the candidate genes from 25 to 16 (PMID 26428751).

**Risk factors.**
- *Genetic:* Having an affected parent gives a 50% risk of inheriting the variant (autosomal dominant). Penetrance is incomplete: the LOD analysis assumed 80%. No susceptibility loci, GWAS hits or modifier genes have been reported.
- *Environmental:* None are reported. Sex is not a factor (24 females and 23 males in the original kindred, per Mattern 2023, Table 1).

**Protective factors.** None are reported, genetic or environmental.

**Gene–environment interactions.** None are documented. By analogy with common hip osteoarthritis, it is plausible that mechanical loading and body weight speed up joint wear in dysplastic hips, but this has not been studied in BHD.

---

## 3. Phenotypes

The core phenotype comes from Cilliers & Beighton 1990 (PMID 2389793) as summarised in Mattern 2023, Table 1 (PMC10193157). Frequencies are from GARD/Orphanet annotations (GARD:0002690).

| Phenotype | HPO term | Type | Onset / course | Frequency |
|---|---|---|---|---|
| Hip dysplasia (bilateral proximal femoral dysmorphism) | HP:0001385 (Hip dysplasia) | Clinical and radiographic sign | Childhood; progressive | Very frequent (80–99%) |
| Hip pain (discomfort before age 2 in 24 people; one starting at age 35) | HP:0003365 (Arthralgia of the hip) | Symptom | Infancy to childhood, rarely the 30s | Very frequent (inferred from the descriptions) |
| Broad femoral neck (early childhood radiographic sign) | HP:0006429 (Broad femoral neck) | Radiographic | Early childhood | Very frequent |
| Flattened femoral head (coxa plana) | HP:0008812 (Flattened femoral head) | Radiographic | Childhood; progressive | Described as consistent |
| Irregular femoral capital epiphyses | HP:0005041 (Irregular capital femoral epiphysis) | Radiographic | Childhood | Described as consistent (PMID 2389793) |
| Abnormal femoral head epiphysis | HP:0010574 (from GARD) | Radiographic | Childhood | Very frequent |
| Abnormal epiphysis morphology / ossification of the femoral head and neck | HP:0005930; HP:0009107 (from GARD) | Radiographic | Childhood | Very frequent |
| Secondary osteoarthritis of the hip, with severe destruction of the femoral head and marked joint-space narrowing in older adults | HP:0008843 (Hip osteoarthritis); HP:0002758 (Osteoarthritis) | Sign / radiographic | Early adulthood; progressive to end stage | Very frequent |
| Gait disturbance | HP:0001288 (Gait disturbance); HP:0002515 (Waddling gait) is plausible but not specifically documented | Sign | Childhood; progressive | Frequent (Table 1) |
| Limited hip movement | HP:0008800 (Limited hip movement) | Sign | Progressive | Not quantified (inferred from the OA course) |
| Coxa vara | HP:0002812 (Coxa vara) | Radiographic | — | Occasional (5–29%) |
| Kyphosis / scoliosis (one young adult needed spinal fusion for severe kyphoscoliosis) | HP:0002808; HP:0002650 (from GARD) | Sign | — | Occasional |
| Normal stature | — (a pertinent negative) | — | — | Typical |

**Quality of life.** No formal QoL studies (EQ-5D, SF-36) exist. The clinical course is hip pain from childhood, steadily worsening gait, and disabling degenerative arthropathy in early adulthood, with some adults needing prosthetic joint replacement (Mattern 2023, Table 1). Mattern et al. note that joint pain *"must be evaluated and treated to avoid a significant reduction in quality of life"* (PMC10193157).

**Inheritance and onset terms:** HP:0000006 (Autosomal dominant inheritance), HP:0003829 (Typified by incomplete penetrance), HP:0011463 (Childhood onset).

---

## 4. Genetic / Molecular Information

**Causal gene.** UFSP2 (HGNC:25640; NCBI Gene 55325; Ensembl ENSG00000109775; OMIM 611482; MANE Select NM_018359.5 / ENST00000264689.11; location 4q35.1), from HGNC REST. The protein is a thiol (cysteine) protease specific for the ubiquitin-like modifier UFM1 (HGNC:20597).

**Pathogenic variants.**

| Variant | Disorder | Type | Origin | Evidence |
|---|---|---|---|---|
| NM_018359.3:c.868T>C, p.(Tyr290His), exon 8 | **BHD** | Missense; Tyr290 forms the oxyanion hole | Germline, inherited, AD | LOD 10.4; abolishes Ufm1 cleavage in vitro (PMID 26428751) |
| c.1277A>C, p.(Asp426Ala) | SEMD Di Rocco type | Missense at a catalytic triad residue | Germline, AD, three generations | PMID 28892125 |
| c.1283A>G, p.(His428Arg), exon 11 | SEMD Di Rocco type | Missense at a catalytic triad residue | De novo | Zhang et al. 2020, Eur J Med Genet, doi:10.1016/j.ejmg.2020.104021 (PMID not retrieved) |
| c.905G>C, p.(Cys302Ser), exon 8 | SEMD Di Rocco type | Missense at the catalytic Cys | De novo; ACMG likely pathogenic (PM1, PM2, PP3, PP5); absent from gnomAD, dbSNP and ClinVar | PMID 37214758 |
| c.344T>A, p.(Val115Glu), homozygous | Autosomal recessive neurodevelopmental disorder with epilepsy (no skeletal dysplasia) | Missense in the N-terminal domain | Germline, biallelic | Ni et al. 2021, Genet Med 23:900-908, PMID 33473208 |

- **Catalytic triad.** The triad is Cys302, Asp426 and His428 (human numbering). *"Tyr290 forms the oxyanion hole with the backbone amide of the catalytic cysteine"* (paraphrase of Mattern 2023).
- **ClinVar classification of Tyr290His.** Not retrieved, because ClinVar was blocked.
- **gnomAD frequency of Tyr290His.** Not retrieved. Watson et al. describe the variant as "unique" to this family.
- **Functional consequence.** In vitro, the variant causes loss of catalytic (deUFMylase) activity (PMID 26428751). Full loss of function through haploinsufficiency seems unlikely: the recessive p.Val115Glu carriers have no reported skeletal disease, and heterozygous parents are unaffected (PMID 33473208). A **dominant-negative or substrate-trapping effect** of catalytically dead UFSP2 is therefore a reasonable hypothesis, but it has not been tested. Mattern et al. state that *"the exact molecular mechanism of SD caused by impaired UFSP2 function has not been deciphered yet."*
- **Genotype–phenotype correlation** (Mattern 2023): *"pathogenic variants affecting the catalytic triad lead to a more severe phenotype (SEMDDR) than variants in Tyr290."* The key clinical difference is short stature: *"disproportionate short stature, which is only present in SEMDDR."*
- **Somatic variants.** Not relevant. All reported variants are germline.
- **Modifier genes.** None reported.
- **Epigenetics.** No data.
- **Chromosomal abnormalities.** None. Chromosomes were normal in 10 affected individuals (Mattern 2023, Table 1, citing Cilliers & Beighton).

---

## 5. Environmental Information

No environmental, toxic, lifestyle or infectious factors are known to cause or trigger BHD. Lifestyle factors that affect hip joint loading (weight, high-impact activity) are plausible modifiers of osteoarthritis progression, but no evidence specific to BHD exists. Infectious agents are not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (D = demonstrated; I = inferred or hypothesised):

1. A heterozygous germline UFSP2 c.868T>C p.(Tyr290His) variant **changes** a conserved oxyanion-hole residue in the catalytic domain (D: PMID 26428751; PMC10193157).
2. The mutant protein **loses** its cysteine-protease (deUFMylase) activity, so it can no longer cleave the C terminus of pro-UFM1 (D, in vitro with recombinant protein: PMID 26428751). Normal UFSP2 function is defined in Kang et al. 2007: *"UfSP1 and UfSP2 are novel thiol proteases that specifically process the C terminus of Ufm1"*, and the active-site Cys→Ser mutation abolishes activity (PMID 17182609).
3. Loss of deUFMylation **is expected to disturb** the UFMylation cycle. Substrates such as ER-bound ribosomal RPL26 would stay UFMylated, impairing ER ribosome-associated quality control and ER proteostasis.
   - (I for BHD.) Mao et al. 2026 showed this for the ER-anchored UFSP2–ODR4 complex, where loss of the interaction causes accumulation of UFMylated RPL26 and defective ER-RQC (PMID 42425078, Mol Cell).
   - Biallelic p.Val115Glu patient fibroblasts showed more UFMylated targets (PMID 33473208).
4. Disturbed UFMylation and ER homeostasis in skeletal cells **probably cause** abnormal ER stress responses during chondro-osteogenic differentiation (I). Dudek & Wallis (2019 bioRxiv, doi:10.1101/720490, not peer reviewed) reported that Ufsp2 is expressed mainly in bone and secondary ossification centres of 10-day-old mice, and that the Ufm1 system is upregulated during osteogenic differentiation and by ER stress. Loss of the related UFMylation component DDRGK1 in mice causes defects in growth-plate cartilage and epiphyses (e.g., PMID 35377455), which supports a role for this pathway in skeletal development.
5. Faulty endochondral ossification of the capital femoral epiphysis **results in** a broad femoral neck, a flattened and irregular femoral head (coxa plana) and later superior migration of the femoral head (radiographic sequence D; cellular link I).
6. The joint surfaces no longer fit properly and load is abnormal. This **leads to** premature wear of the articular cartilage and secondary osteoarthritis, with severe femoral head destruction and loss of joint space in adults (D, clinical: PMID 2389793; Mattern 2023, Table 1).
7. End-stage arthropathy **results in** pain, gait disturbance, disability and the need for total hip replacement (D, clinical).

**Branch.** When the variant hits the catalytic triad itself (Cys302, Asp426, His428) rather than Tyr290, the skeletal dysplasia is more widespread: spine, metaphyses, knees, ankles and ribs are involved and there is short stature (SEMD Di Rocco). A recessive N-terminal variant instead gives a neurodevelopmental disorder with no skeletal signs (PMIDs 37214758, 28892125, 33473208). Why only the hip is affected in BHD is unexplained.

**Checklist items:**
- *Pathways:* the UFMylation / deUFMylation cycle; ER ribosome-associated quality control; ER-phagy. TEX264 UFMylation promotes ER-phagy (PMID 43141012), but this has not been tested in BHD.
- *Proteins:* UFSP2 loss of catalytic function. A crystal structure of UfSP2 is available (PMID 21228277).
- *Immune, metabolic and epigenetic mechanisms:* no data.
- *Omics, single-cell and CRISPR screens:* none performed for BHD.
- *Suggested GO terms:* GO:0071567 (deUFMylase activity); GO:0008234 (cysteine-type peptidase activity); GO:0071569 (protein ufmylation); GO:0034976 (response to endoplasmic reticulum stress); GO:0061709 (reticulophagy); GO:0002062 (chondrocyte differentiation); GO:0001958 (endochondral ossification); GO:0051216 (cartilage development); GO:0001503 (ossification).
- *Suggested CL terms:* CL:0000138 (chondrocyte); CL:0000743 (hypertrophic chondrocyte); CL:1001607 (articular chondrocyte); CL:0000062 (osteoblast). All are inferred; no cell-level studies exist in BHD.

---

## 7. Anatomical Structures Affected

- **Primary site:** UBERON:0001486 (hip joint), specifically UBERON:0006767 (head of femur), UBERON:0007119 (neck of femur), UBERON:0001437 (epiphysis) and UBERON:0010996 (articular cartilage of joint). The acetabulum, UBERON:0001269 (acetabular part of hip bone), is presumably affected secondarily.
- **Growth structures (inferred):** UBERON:0002516 (epiphyseal plate); UBERON:0004129 (growth plate cartilage).
- **Secondary or minor sites:** UBERON:0001130 (vertebral column). There was one case of severe kyphoscoliosis. Involvement of other joints is minimal.
- **Body system:** musculoskeletal only. Height and general health are normal.
- **Subcellular (from UFSP2 biology, inferred for the disease):** GO:0005783 (endoplasmic reticulum); GO:0005789 (endoplasmic reticulum membrane), where ODR4 anchors UFSP2 (PMID 42425078); GO:0005737 (cytoplasm).
- **Laterality:** bilateral (PMID 2389793; KEGG).

---

## 8. Temporal Development

- **Onset:** childhood and insidious. Of the original patients, 24 had hip discomfort before age 2, and one person's symptoms began at 35 (Mattern 2023, Table 1). GARD says onset is usually in infancy or later childhood but can be as late as the mid-30s.
- **Progression** (radiographic stages, Table 1):
  - Early childhood: broadening of the femoral necks.
  - Then: flattened femoral heads (coxa plana).
  - Then: superior migration of the femoral head.
  - Early adulthood: secondary degenerative arthropathy.
  - Older adults: severe femoral head destruction with extreme narrowing of the joint space.
- **Course:** chronic, lifelong and progressive. No remission.
- **Critical period:** childhood, during ossification of the capital femoral epiphysis. This is the likely window in which intervention could in theory help, but none has been tested.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (PMID 2389793; PMID 26428751).
- **Penetrance:** incomplete. The LOD calculation assumed 80% (PMID 26428751 abstract, per the search summary).
- **Expressivity:** described as *"reasonably consistent"* (PMID 2389793), though onset ranges from infancy to age 35.
- **Anticipation and mosaicism:** none reported.
- **Founder effect:** the disease has been reported in only one extended Afrikaner / South African family of European (Dutch) descent, spanning six generations in 1990 and eight generations in later reports. The variant is described as unique to this family.
- **Consanguinity:** not relevant for a dominant disorder.
- **Prevalence:** effectively unknown. It has been documented in a single family of at least 47 affected people. GARD lists prevalence estimates, but because only one kindred is known they are not meaningful. Orphanet's prevalence class could not be retrieved.
- **Sex ratio:** about 1:1 (23 males, 24 females).
- **Geographic distribution:** South Africa.
- **Carrier frequency:** not applicable. Tyr290His is a private variant, and its gnomAD frequency could not be retrieved.

---

## 10. Diagnostics

- **Imaging is central.** Pelvic radiographs show broad femoral necks, flattened and irregular capital femoral epiphyses, coxa plana, superior migration of the femoral head and then secondary OA. Spine and other joints should look essentially normal, which separates BHD from SEMD. In SEMD Di Rocco, MRI has been used to show a cartilaginous femoral head and neck with coxa vara (PMID 37214758).
- **Laboratory tests and biomarkers:** none are specific. Chromosomes are normal.
- **Genetic testing:**
  - Targeted testing for UFSP2 c.868T>C in at-risk relatives. Watson et al. proposed a PCR-based assay for diagnosis or presymptomatic testing (PMID 26428751).
  - For people without a family history: skeletal dysplasia gene panels or exome sequencing. UFSP2 is on Genomics England PanelApp skeletal dysplasia panels, with a monoallelic mode of inheritance.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Omics diagnostics:** not applicable.
- **Diagnostic criteria:** there are no formal criteria.
- **Differential diagnosis:**
  - Spondyloepimetaphyseal dysplasia, Di Rocco type (other UFSP2 variants; short stature, spine and metaphyseal involvement)
  - Multiple epiphyseal dysplasia and spondyloepiphyseal dysplasias
  - Legg-Calvé-Perthes disease (usually unilateral and sporadic)
  - Developmental dysplasia of the hip (acetabular rather than primarily femoral; e.g., a TENM3 family, PMID 30273960)
  - Mucopolysaccharidoses
- **Screening:** cascade testing of relatives in the known family. There is no population or newborn screening.

---

## 11. Outcome / Prognosis

- **Survival:** no reduction in life expectancy has been reported, and general health is unimpaired (PMID 2389793; GARD).
- **Morbidity:** progressive hip pain, gait disturbance and severe disability by early adulthood. Premature, disabling OA often needs arthroplasty. Mattern et al. write that *"many adults had to undergo early prosthetic joint replacement"* (PMC10193157).
- **Prognostic factors and biomarkers:** none identified. The genotype (Tyr290 versus catalytic-triad variants) predicts how widespread the skeletal disease is (PMID 37214758).
- **QoL instruments:** no published data.

---

## 12. Treatment

There is no disease-modifying therapy. Management is orthopaedic and supportive, and no trials exist.
- **Surgery:** total hip arthroplasty in adults with end-stage arthropathy ("prosthetic joint replacement in some adults"; Mattern 2023, Table 1). There is no NCIT term: the OLS search for "Total Hip Replacement" and "Hip Arthroplasty" returned nothing. Osteotomy, NCIT:C51903 (Osteotomy), could be considered in theory, but no outcomes are reported for BHD. In SEMD Di Rocco, hip replacements were done at ages 27–28 and 48–49 (PMID 28892125 via Mattern Table 1).
- **Medicines:** analgesics and NSAIDs for symptoms, NCIT:C241 (Analgesic Agent) and NCIT:C257 (Nonsteroidal Antiinflammatory Drug). These are standard OA care and have not been studied in BHD.
- **Rehabilitation:** NCIT:C15302 (Physical Therapy). Orthoses were used for genu varum in SEMD Di Rocco (PMID 37214758).
- **Pharmacogenomics, gene therapy, cell therapy, RNA-based or targeted therapies:** none. No ClinicalTrials.gov entries were found for BHD.
- **Counselling:** NCIT:C15240 (Genetic Counseling).

---

## 13. Prevention

- **Primary prevention:** genetic counselling about the 50% transmission risk. Prenatal or preimplantation testing is possible once the familial variant is known; this is an inference and is not specifically reported.
- **Secondary prevention:** presymptomatic PCR-based testing of at-risk relatives (PMID 26428751), with early orthopaedic follow-up.
- **Tertiary prevention:** managing pain and load, physiotherapy and timely arthroplasty.
- **Vaccines, public health measures and prophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

No naturally occurring UFSP2-related hip dysplasia has been reported in animals. I did not retrieve any OMIA entry.

Canine hip dysplasia in Canis lupus familiaris (NCBITaxon:9615) is a common polygenic disorder. I found no evidence linking it to UFSP2.

Orthologues exist in Mus musculus (NCBITaxon:10090). The mouse protein was the one first characterised biochemically (PMID 17182609). I did not retrieve orthologue Gene IDs.

---

## 15. Model Organisms

- **Mouse:** no Ufsp2 knockout skeletal model has been published. A PubMed search for "UFSP2 knockout mice" returned no results. Knock-in mice carrying a catalytically inactive UFSP2 show perinatal lethality, microcephaly and neuronal apoptosis (Mao et al. 2026, PMID 42425078). Skeletal findings were not mentioned in the abstract. This model is relevant to the "catalytically dead" mechanism, but it does not reproduce the heterozygous hip-limited phenotype.
- **Related pathway models:** conditional Ddrgk1 knockout mice show defects in growth-plate chondrogenesis and epiphyses (e.g., PMID 35377455).
- **In vitro:** recombinant wild-type and mutant UFSP2 cleavage assays (PMID 26428751); oste

My last reply was stopped partway through Section 15 (Model Organisms) and I won't regenerate that part.

Sections 1 to 14 were delivered in full, along with the first two items of Section 15:
- **Mouse:** no Ufsp2 skeletal knockout has been published. The catalytically inactive knock-in mouse (PMID 42425078) mainly shows effects on the nervous system.
- **Related models:** conditional Ddrgk1 knockout mice have cartilage and growth-plate defects (PMID 35377455).

The rest of Section 15 is missing: in vitro systems, model limitations, applications and model databases. For the knowledge base, those fields should be left unfilled rather than treated as covered.

The report has three other gaps, because some sources blocked automated access:
- **ClinVar and gnomAD:** the ClinVar classification and gnomAD frequency of UFSP2 c.868T>C p.(Tyr290His) were not retrieved.
- **Orphanet:** I couldn't read the Orphanet page, so the prevalence class is unconfirmed.
- **Full texts:** I couldn't read the full papers by Watson et al. 2015 (PMID 26428751) or Roby et al. 1999 (PMID 10053028). Details from them come from abstracts and other papers' summaries.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 11 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:43141012` (1 mention) - UFMylation of TEX264 promotes ER-phagy by facilitating the TEX264-LC3B interaction.
  - shared terms: none

Weighed against this report's own most characteristic terms: `hip`, `ufsp2`, `joint`, `mattern`, `variant`, `disease`, `dysplasia`, `bhd`, `gene`, `severe`, `gard`, `skeletal`, `femoral`, `family`, `affected`, `genetic`, `disorder`, `secondary`, `head`, `exist`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 41 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:142669` (1 mention)
- `GARD:0002690` (2 mentions), reported as "NIH GARD"
- `ORPHA:2114` (1 mention)

53 of 58 terms resolved to a current term; the rest could not be looked up either way.