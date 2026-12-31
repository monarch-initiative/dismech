---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:20.082311'
end_time: '2026-12-23T22:34:28.823985'
duration_seconds: 368.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 36
  mondo_id: MONDO:0012170
  category: Mendelian
  causal_genes: ESPN
  omim_id: OMIM:609006
  synonyms: deafness, neurosensory, without vestibular involvement, autosomal dominant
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
  web_search_requests: 8
  num_turns: 19
  total_cost_usd: 1.45488287
  session_id: cd604fd8-d0fb-4374-bfb8-9d747f75d1dd
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 51
  retrieval_calls: 48
  assistant_text_blocks: 8
citation_count: 9
reference_validation:
  total_references: 12
  verified: 11
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.083
  relevance_assessed: 11
  on_topic: 10
  unresolved_references:
  - DOI:10.1136/jmg.2004.018523
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 16
  labels_variant: 5
  not_configured: 1
  not_configured_terms:
  - OMIM:609006
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 36
- **MONDO ID:** MONDO:0012170 (if available)
- **Causal gene(s):** ESPN
- **OMIM:** OMIM:609006
- **Synonyms:** deafness, neurosensory, without vestibular involvement, autosomal dominant
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 36** covering all of the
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

I'll research this disease now. Let me start by retrieving authoritative sources on DFNB36 and the ESPN gene.

Let me retrieve the primary literature and additional details in parallel.

The PMC fetch hit a CAPTCHA. Let me use NCBI E-utilities and Europe PMC directly.

Let me use the web-fetch agent for the abstracts via Europe PMC.

Let me get the correct Donaudy PMID and the Ahmed 2018 abstract, plus ontology IDs.

Let me gather the remaining ontology IDs and the jerker Cell 2000 abstract.

Let me get a few final ontology terms and epidemiology context.

I have enough retrieved material to write the report. Note on identifiers: I'm researching the disease as specified by **MONDO:0012170 / OMIM:609006 / gene ESPN** (DFNB36). The template's synonym line "deafness, neurosensory, without vestibular involvement, autosomal dominant" is a known mislabel carried in some aggregator synonym lists — I confirmed from the MONDO record that this is a recessive disease, and I flag the discrepancy in Section 1.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 36 (DFNB36)

**Disease:** Autosomal recessive nonsyndromic hearing loss 36 · **MONDO:**0012170 (autosomal recessive nonsyndromic hearing loss 36) · **OMIM:**609006 · **Causal gene:** ESPN (encoding espin)

> **Scope note / evidence base.** DFNB36 is an ultra-rare Mendelian disorder described in only a handful of families worldwide. Consequently, much of the literature is at the level of individual consanguineous families and functional/mouse studies rather than aggregated population resources. There are **no** DFNB36-specific epidemiology registries, clinical trials, prognostic cohorts, or disease-specific treatments; where a section would otherwise require such data, I say so explicitly rather than import generic hearing-loss content as if it were DFNB36-specific. All primary genetic claims trace to four papers: Naz et al. 2004 (PMID 15286153), Donaudy et al. 2006 (PMID 15930085), Ahmed et al. 2018 (PMID 29572253), and Zheng et al. 2000 (PMID 10975527).

---

## 1. Disease Information

**Overview.** DFNB36 is a form of autosomal recessive, nonsyndromic (isolated) sensorineural hearing loss caused by biallelic loss-of-function mutations in **ESPN**, the gene encoding **espin**, a calcium-insensitive actin-bundling protein that builds and maintains the parallel actin core of the stereocilia of inner-ear hair cells. The disease was defined when Naz and colleagues mapped a deafness locus (DFNB36) to chromosome 1p36.3 in two consanguineous families and found that deafness co-segregated with ESPN frameshift mutations; the human phenotype can include **vestibular areflexia** (balance-organ failure) in addition to hearing loss, mirroring the mouse *jerker* espin mutant (Naz et al., *J Med Genet* 2004;41(8):591–5, PMID 15286153; PMC1735855). The MONDO definition is: *"Any autosomal recessive nonsyndromic deafness in which the cause of the disease is a mutation in the ESPN gene"* (OLS record for MONDO:0012170).

**Key identifiers** (all retrieved this session):
- **MONDO:**0012170 (autosomal recessive nonsyndromic hearing loss 36)
- **OMIM:**609006 (DEAFNESS, AUTOSOMAL RECESSIVE 36; DFNB36)
- **DOID:**0110494 · **MeSH:**C563815 · **MedGen/UMLS:** MedGen 324662 / UMLS C1837007 · **GARD:**0022611 (xrefs listed on the MONDO:0012170 record)
- **Orphanet / ICD-11:** This entity is subsumed under the broad Orphanet "rare genetic deafness" / autosomal recessive nonsyndromic sensorineural hearing loss grouping and ICD-10 H90.3 / ICD-11 AB52 "sensorineural hearing impairment, bilateral"; I did not retrieve a DFNB36-specific Orphanet or ICD code this session, so I leave those unspecified rather than guess.

**Synonyms / alternative names** (from the MONDO:0012170 OLS record): *deafness, autosomal recessive 36*; *deafness, autosomal recessive 36, with or without vestibular involvement*; *autosomal recessive nonsyndromic deafness 36*; *DFNB36*; *ESPN autosomal recessive nonsyndromic deafness*.

> **⚠ Naming discrepancy.** One synonym propagated into GARD/NORD and some aggregator lists reads *"deafness, autosomal dominant, without vestibular involvement."* The MONDO curators flag this as a probable mislabeled, OMIM-derived synonym; **DFNB36 is a recessive disease**. A genuinely dominant ESPN hearing-loss phenotype *does* exist (see §4, Donaudy 2006) but is a distinct allelic entity, not DFNB36. Note also that ESPN carries a third allelic phenotype — Usher syndrome type 1M (USH1M, OMIM/locus 1p36.32-p36.22), which is syndromic (adds vision loss) and therefore outside DFNB36 (Ahmed et al., *J Med Genet* 2018;55(7):479–488, PMID 29572253; PMC6232856).

**Source type.** The disease-level knowledge is derived from aggregated ontology/database resources (MONDO, OMIM, MedGen) layered on top of **individual-patient data** from a small number of consanguineous pedigrees reported in primary literature; it is not derived from large EHR cohorts.

---

## 2. Etiology

**Disease causal factor — genetic.** DFNB36 is a **monogenic, autosomal recessive** disorder. The primary cause is biallelic (homozygous or compound-heterozygous) loss-of-function variation in **ESPN** (HGNC:13281; NCBI Gene 83715; Ensembl ENSG00000187017; OMIM 606351), located at chromosome **1p36.31** (gene record; Naz et al. mapped the locus to 1p36.3, PMID 15286153). There is no environmental or infectious cause; the hearing loss is intrinsic and congenital.

**Genetic risk factors.** The disease-causing variants themselves are the risk factor. Reported DFNB36 alleles are the frameshift mutations **1988delAGAG** and **2469delGTCA** (Naz et al. 2004, PMID 15286153). Being a child of two carriers (each heterozygous) confers a 25% recurrence risk per pregnancy (standard AR, see §9).

**Environmental risk factors.** None established as causal for DFNB36. The single most important non-genetic *risk amplifier* is **consanguinity**: both founding families were consanguineous, which raises the probability of homozygosity for a rare recessive ESPN allele (Naz et al. 2004, PMID 15286153). Consanguinity is an epidemiological/demographic risk factor, not a biological cause.

**Protective factors.** No genetic or environmental protective factors, modifier alleles, or protective dietary/lifestyle exposures have been reported for DFNB36. (Not available — the disease is too rare for modifier studies.)

**Gene–environment interactions.** None documented. Unlike aminoglycoside-sensitivity deafness (mitochondrial MT-RNR1) there is no reported drug/toxin interaction for ESPN. (Not available.)

---

## 3. Phenotypes

Phenotype data derive from the small reported pedigrees; "frequency among affected individuals" is therefore qualitative, not a validated percentage. Phenotype type is **clinical sign / laboratory (audiometric and vestibular) abnormality**.

| Phenotype | Type | Onset / severity / course | Frequency | Suggested term |
|---|---|---|---|---|
| Bilateral sensorineural hearing loss | Audiometric sign | Prelingual/congenital; typically **profound**; stable (nonprogressive in reported recessive cases) | Obligate (all affected) | HP:0000407 (Sensorineural hearing impairment); HP:0011476 (Profound sensorineural hearing impairment); HP:0008527 (Congenital sensorineural hearing impairment); HP:0000399 (Prelingual sensorineural hearing impairment) |
| Vestibular areflexia / absent caloric response | Vestibular lab sign | Congenital; "with or without vestibular involvement" — present in the original DFNB36 families | Variable (part of "with or without vestibular involvement" designation) | HP:0008568 (Vestibular areflexia); HP:0001751 (Abnormal vestibular function) |
| Delayed gross-motor / walking milestones (secondary to vestibular deficit) | Developmental sign | Infancy; mild–moderate | Where vestibular involvement present | HP:0002194 (Delayed gross motor development) |

Key supporting evidence: Naz et al. report that deafness co-segregated with ESPN frameshift mutations in two consanguineous families and that affected individuals had **vestibular dysfunction/areflexia**, concluding "espin is essential for hearing and vestibular function in humans" and that the vestibular phenotype "is a useful clinical marker" for narrowing the differential of nonsyndromic deafness (PMID 15286153). The MONDO/OMIM title "with or without vestibular involvement" captures that the balance phenotype is not obligate.

**Quality-of-life impact.** No DFNB36-specific QoL instrument data (EQ-5D/SF-36) were retrieved. In general terms, congenital profound bilateral deafness impairs spoken-language acquisition without intervention, and added vestibular areflexia impairs balance/gait in the dark and delays independent walking; these are inferences from the phenotype, not DFNB36-specific QoL measurements. (DFNB36-specific QoL data: not available.)

---

## 4. Genetic / Molecular Information

**Causal gene.** **ESPN** (espin), HGNC:13281; NCBI Gene 83715; Ensembl ENSG00000187017; OMIM 606351; cytoband **1p36.31**. Gene aliases include **DFNB36**, **LP2654**, and **USH1M** (gene record, retrieved this session; Wikipedia/GeneCards ESPN). Espin is a multifunctional, calcium-insensitive **actin-bundling protein** with multiple isoforms generated by alternative promoters/splicing (longest isoform espin-1).

**Pathogenic variants reported in the recessive (DFNB36) phenotype:**
- **c.1988delAGAG** — frameshift (Naz et al. 2004, PMID 15286153)
- **c.2469delGTCA** — frameshift (Naz et al. 2004, PMID 15286153)

Both are small **deletion/frameshift** variants predicted to truncate the protein and remove C-terminal functional sequence → **loss of function**. Classification per the segregation and functional context is **pathogenic** (ACMG-style: null variant in a gene where LoF is the mechanism, co-segregating in consanguineous pedigrees); I did not retrieve the ClinVar accession IDs this session.

**Allelic/related ESPN phenotypes (for disambiguation, not DFNB36):**
- **Autosomal dominant hearing loss (DFNA, "without vestibular involvement"):** missense **S719R, D744N, R774Q** and in-frame **delK848** (Donaudy et al. 2006, *J Med Genet* 43(2):157–61, PMID 15930085; PMC2564636). These act via dominant mechanisms disturbing microvillar elongation/organization (see §6), distinct from the recessive null mechanism of DFNB36.
- **Usher syndrome 1M (USH1M):** a homozygous **18-bp in-frame deletion** removing six residues "essential for the actin bundling function of espin," causing deafness + vestibulopathy + vision impairment (Ahmed et al. 2018, PMID 29572253; PMC6232856) — syndromic, hence not DFNB36.

**Allele frequency.** DFNB36 alleles are private/ultra-rare family-specific mutations; I did not retrieve specific gnomAD frequencies for the two DFNB36 frameshifts. ESPN loss-of-function alleles are individually very rare in population databases. (Specific gnomAD values: not retrieved this session.)

**Somatic vs germline.** **Germline**, biallelic. No somatic involvement (not a neoplastic disease).

**Functional consequence.** **Loss of function** (recessive, null) for DFNB36 — supported by the *jerker* mouse being effectively espin-null (Zheng et al. 2000, PMID 10975527). (The dominant DFNA alleles instead appear to be dominant-negative/gain-of-dysfunction with respect to microvillar organization — Donaudy 2006, PMID 15930085.)

**Modifier genes / epigenetics / chromosomal abnormalities.** No modifier genes, epigenetic mechanisms, or chromosomal/structural abnormalities are reported for DFNB36. (Not available / not applicable — single-gene point/frameshift mutations.)

**Suggested terms:** HGNC:13281 (ESPN).

---

## 5. Environmental Information

**Environmental factors / lifestyle factors / infectious agents:** **None / not applicable.** DFNB36 is a purely genetic, congenital disorder; no toxins, radiation, occupational exposures, smoking/diet/alcohol factors, or infectious agents are implicated. The only relevant non-genetic epidemiological variable is **consanguinity** (a population-structure factor, not an environmental exposure) that increases homozygosity for the rare recessive allele (Naz et al. 2004, PMID 15286153).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic ESPN frameshift mutation** (e.g., 1988delAGAG / 2469delGTCA) **leads to** a premature stop / truncated transcript and **loss of functional espin protein**. *(Demonstrated for the human alleles by co-segregation (PMID 15286153); the null-protein consequence is directly demonstrated in the espin-null* jerker *mouse, where espin mRNA is normal but espin protein does not accumulate — PMID 10975527.)*
2. Loss of espin **results in** failure of its **actin-filament-bundling activity** (GO:0051017, actin filament bundle assembly) within the stereocilium core. *(Espin is a calcium-insensitive actin-bundling protein — PMID 15286153; the deleted/truncated region corresponds to the C-terminal actin-bundling module — PMID 10975527; residues essential for actin bundling are shown by in-vitro assays in Ahmed 2018 — PMID 29572253.)*
3. Without espin bundling, the **parallel paracrystalline actin bundle that forms the stereocilium core fails to assemble/stabilize**, so **stereocilia are abnormally short, thin and unstable** (GO:0032421 stereocilium bundle; GO:0098860 actin filament bundle of stereocilium; GO:0060122 inner ear receptor cell stereocilium organization). *(Demonstrated in jerker mouse hair cells — PMID 10975527; consistent with espin's bundling role.)*
4. Defective stereocilia **lead to progressive hair-cell dysfunction and degeneration** of cochlear and vestibular sensory hair cells (CL:0000855 sensory hair cell; CL:0000589 cochlear inner hair cell; CL:0000601 cochlear outer hair cell). *(Hair-cell degeneration demonstrated in jerker — PMID 10975527; inferred for human by analogy.)*
5. **Branch A — cochlea:** loss of functional cochlear hair-cell stereocilia **results in** failure of mechanoelectrical transduction → **sensorineural hearing loss** (HP:0000407), congenital and profound.
6. **Branch B — vestibular organs:** loss of vestibular hair-cell stereocilia (in utricle, saccule, cristae) **results in** loss of vestibular transduction → **vestibular areflexia** (HP:0008568) and, secondarily, **delayed motor/gait development** (HP:0002194). *(Vestibular dysfunction demonstrated in jerker; vestibular areflexia observed in the human DFNB36 families — PMID 15286153.)*

### Mechanistic detail by category

- **Molecular pathway / cellular process:** actin cytoskeleton assembly — specifically **actin-filament bundle assembly** (GO:0051017) and **stereocilium bundle organization** (GO:0160194) during **inner ear receptor cell differentiation** (GO:0060113). Espin also drives **microvillus** (GO:0005902) elongation; the dominant ESPN alleles cause "defects in microvillar elongation or organisation" when expressed in brush-border-forming LLC-PK1-CL4 epithelial cells (Donaudy et al. 2006, PMID 15930085).
- **Protein dysfunction:** truncation/removal of the C-terminal actin-bundling module → **loss of actin-crosslinking function** (PMID 10975527; PMID 29572253). The *jerker* frameshift leaves mRNA intact but abolishes protein accumulation — a post-transcriptional/protein-stability failure (PMID 10975527).
- **Tissue damage mechanism:** mechanically unstable stereocilia → stereociliary shortening/loss → **hair-cell degeneration** (demonstrated in jerker, PMID 10975527).
- **Metabolic / immune / epigenetic involvement:** none implicated (not applicable).
- **Molecular profiling / single-cell / multi-omics:** No DFNB36-specific transcriptomic, proteomic, metabolomic, or single-cell datasets were retrieved; ESPN expression in inner-ear hair cells is captured in general inner-ear single-cell atlases but I did not retrieve a DFNB36-specific dataset. (Not available for this specific disease.)

**Upstream vs downstream:** the ESPN null mutation and loss of actin-bundling are the upstream lesion; stereociliary malformation is the proximate intermediate; hair-cell degeneration and the audiometric/vestibular deficits are downstream.

**Suggested terms:** GO:0051017 (actin filament bundle assembly); GO:0032420 (stereocilium); GO:0032421 (stereocilium bundle); GO:0098860 (actin filament bundle of stereocilium); GO:0060122 (inner ear receptor cell stereocilium organization); GO:0060088 (auditory receptor cell stereocilium organization); GO:0060121 (vestibular receptor cell stereocilium organization); GO:0060113 (inner ear receptor cell differentiation); GO:0005902 (microvillus). Cell types: CL:0000855, CL:0000589, CL:0000601.

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** the **inner ear** — specifically the **cochlea** (UBERON:0001844) and its sensory epithelium, the **spiral organ of Corti** (UBERON:0002227), and the **vestibular labyrinth** (UBERON:0001862) with its **vestibular epithelium** (UBERON:0006932). Body system: **nervous/special sense (auditory and vestibular)**.
- **Secondary involvement:** none (nonsyndromic — no other organ systems in DFNB36; vision involvement defines the separate USH1M entity).
- **Tissue / cell level:** mechanosensory **sensory hair cells** (CL:0000855) — **cochlear inner hair cells** (CL:0000589), **cochlear outer hair cells** (CL:0000601), and vestibular hair cells; neuroepithelial (specialized epithelial) tissue.
- **Subcellular level:** the **stereocilium** (GO:0032420) / **stereocilium bundle** (GO:0032421) and its **actin filament bundle** (GO:0098860) at the apical hair-cell surface; **stereocilium base** (GO:0120044). Compartment is the actin cytoskeleton of the apical membrane protrusion.
- **Localization / lateralization:** **bilateral** (both ears), symmetric sensorineural loss; vestibular involvement likewise bilateral when present (HP:0000407; HP:0008568).

**Suggested terms:** UBERON:0001844 (cochlea); UBERON:0002227 (spiral organ of cochlea); UBERON:0001862 (vestibular labyrinth); UBERON:0006932 (vestibular epithelium); CL:0000855, CL:0000589, CL:0000601; GO:0032420, GO:0032421.

---

## 8. Temporal Development

- **Onset:** **congenital / prelingual** (HP:0000399 Prelingual sensorineural hearing impairment; HP:0008527 Congenital sensorineural hearing impairment). The hearing loss is present from birth; vestibular areflexia is likewise congenital where present (Naz et al. 2004, PMID 15286153).
- **Onset pattern:** chronic/static from birth rather than acute.
- **Progression:** In the recessive DFNB36 families the loss is described as profound and essentially **stable/nonprogressive**; however the underlying biology (hair-cell degeneration in the espin-null mouse — PMID 10975527) indicates a degenerative component, so a progressive course cannot be excluded. Natural-history cohort data are lacking. (DFNB36-specific progression data: limited.)
- **Disease course / duration:** lifelong, non-remitting, non-episodic. There is no spontaneous remission.
- **Critical period for intervention:** the early-childhood window for auditory habilitation (hearing aids / cochlear implantation before language acquisition) is the key intervention window — a general principle for congenital profound deafness, not DFNB36-specific trial data.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **autosomal recessive** (OMIM 609006; MONDO:0012170). Biallelic ESPN LoF variants; carrier parents are unaffected. Recurrence risk 25% per pregnancy for carrier couples.
- **Penetrance:** appears **complete** for hearing loss in biallelic individuals in reported families; the **vestibular component shows variable expressivity** ("with or without vestibular involvement"). (Formal penetrance/expressivity estimates: not available given rarity.)
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** none reported.
- **Consanguinity / founder effects:** strongly associated with consanguinity — both original families were consanguineous and the alleles were homozygous (Naz et al. 2004, PMID 15286153). No broad founder effect established; alleles appear private/family-specific.
- **Carrier frequency:** not established (ultra-rare). (Not available.)

**Epidemiology.**
- **DFNB36-specific prevalence/incidence:** **not available** — DFNB36 is reported in only a few families; it is a very rare contributor to recessive deafness. Note GARD/NORD classify it as a rare disease (MONDO:0012170 subsets include *gard_rare*, *nord_rare*, *rare*).
- **Context (not DFNB36-specific):** Congenital profound hearing loss affects ~1 in 1,000–2,000 newborns, and bilateral permanent SNHL ≥40 dB ~1 in 500; ~50–80% of congenital hearing loss is genetic, of which ~**80% is autosomal recessive nonsyndromic**, ~19% autosomal dominant, and <1% mitochondrial/X-linked, with >150 nonsyndromic deafness genes known and GJB2/DFNB1 accounting for ~50% of AR cases — DFNB36/ESPN is one of the many rare non-GJB2 genes (GeneReviews, *Hereditary Hearing Loss Overview*, NCBI Bookshelf NBK1434).
- **Populations / geographic distribution:** reported families are of South Asian (Pakistani) consanguineous background for the recessive and USH1M phenotypes (Naz 2004, PMID 15286153; Ahmed 2018, PMID 29572253); the dominant ESPN families include Italian/European origin (Donaudy 2006, PMID 15930085). No endemic geographic concentration established for DFNB36 specifically.
- **Sex ratio:** autosomal → **1:1 male:female**, no sex bias expected.

---

## 10. Diagnostics

- **Audiometric testing (core):** pure-tone/behavioral audiometry showing **bilateral profound SNHL**; otoacoustic emissions (OAE, absent with hair-cell loss) and **auditory brainstem response (ABR)** for infants; newborn hearing screening is the usual entry point. (Suggested HP phenotype markers: HP:0000407, HP:0011476.)
- **Vestibular testing:** **caloric testing / rotary chair / VNG** demonstrating vestibular areflexia (absent caloric nystagmus) — a distinguishing feature that Naz et al. proposed as a clinical marker to narrow the nonsyndromic-deafness differential (PMID 15286153). (HP:0008568.)
- **Imaging:** temporal-bone CT/MRI is used clinically to exclude structural causes; no DFNB36-specific imaging signature reported (ESPN deafness is a molecular/cytoskeletal defect without a characteristic malformation).
- **Genetic testing (definitive):**
  - **Next-generation sequencing hearing-loss gene panels** (which include ESPN) are the practical first-line molecular test; **whole-exome sequencing (WES)** was used to identify ESPN variants in these families (Ahmed 2018 used exome + Sanger, PMID 29572253; Naz 2004 used linkage mapping + Sanger of ESPN, PMID 15286153).
  - **Single-gene ESPN sequencing** confirms a candidate; **WGS** adds little beyond panels/WES for this coding/frameshift mechanism.
  - CMA/karyotype/FISH, mitochondrial DNA testing, and repeat-expansion testing are **not applicable** (mechanism is small frameshift/missense, not structural/mitochondrial/repeat).
- **Omics-based diagnostics / liquid biopsy / proteomics:** not applicable/not used clinically.
- **Differential diagnosis:** other recessive nonsyndromic deafness (esp. GJB2/DFNB1); **Usher syndrome** (if vision involved — note the ESPN USH1M overlap; distinguish by retinal exam/ERG, Ahmed 2018, PMID 29572253); other causes of congenital deafness-with-vestibular-areflexia. The **combination of congenital profound SNHL + vestibular areflexia + normal vision + recessive inheritance** points toward ESPN/DFNB36.
- **Screening:** universal **newborn hearing screening** (OAE/ABR) detects the hearing phenotype; **carrier/cascade genetic testing** of relatives once the familial ESPN variants are known; **prenatal/preimplantation** testing feasible for known-mutation families.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB36 is **not life-limiting**; normal life expectancy. No disease-specific mortality.
- **Morbidity/function:** the principal morbidity is **lifelong profound bilateral deafness** with its consequences for spoken-language and communication development, plus **balance/gait impairment** where vestibular areflexia is present (notably oscillopsia/unsteadiness in darkness and delayed independent walking in infancy). These are functional sensory disabilities, not progressive systemic illness.
- **Recovery potential:** the sensory deficit is **not reversible**; outcomes depend on **habilitation** — hearing aids and especially **cochlear implantation** can restore functional hearing/speech perception, and this is the main determinant of communication outcome. (General principle for congenital profound SNHL; no DFNB36-specific outcome cohort retrieved.)
- **Prognostic factors:** timing of auditory intervention (earlier = better language outcome), severity of residual hearing, and presence/degree of vestibular involvement (affecting motor milestones). No molecular prognostic biomarkers established for DFNB36.
- **QoL measures:** no DFNB36-specific EQ-5D/SF-36/PROMIS data retrieved. (Not available.)

---

## 12. Treatment

There is **no gene-specific or disease-modifying therapy** for DFNB36; management follows standard congenital sensorineural hearing-loss care. No DFNB36-specific clinical trials (ClinicalTrials.gov NCTs) were retrieved.

- **Pharmacotherapy:** none that treats the underlying defect (not applicable).
- **Devices / habilitation (mainstay):**
  - **Hearing aids** — amplification for any residual hearing. (NCIT suggestion: hearing-aid intervention; I did not verify a specific NCIT code this session.)
  - **Cochlear implantation** — standard for congenital profound SNHL unresponsive to amplification; the preferred intervention for profound DFNB36-type loss.
  - **Speech-language therapy** and early-intervention/aural rehabilitation.
  - **Vestibular/physical therapy and balance rehabilitation** where vestibular areflexia causes gait/motor delay.
- **Advanced/experimental therapeutics:** **Gene therapy and RNA-based approaches** for monogenic hair-cell deafness are an active research field (e.g., AAV-based inner-ear gene delivery), but I retrieved **no ESPN/DFNB36-specific gene-therapy program or trial**; espin's large multi-isoform structure and the need to restore an actin-bundling scaffold make it a mechanistically challenging target. (Not available for ESPN specifically.)
- **Pharmacogenomics / immunotherapy / targeted therapy / surgery beyond implantation:** not applicable.

> Treatment ontology terms (NCIT): I did not retrieve/verify specific NCIT clinical-intervention CURIEs this session, so I am not asserting NCIT IDs rather than guessing them. Candidate concepts to code: cochlear implantation, hearing-aid fitting, speech-language therapy, vestibular rehabilitation.

---

## 13. Prevention

- **Primary prevention:** none for the genetic lesion itself. The main population-level lever is **genetic counseling** for consanguineous/carrier couples; **preconception/prenatal/preimplantation genetic testing** can prevent recurrence in families with a known ESPN genotype.
- **Secondary prevention / early detection:** **universal newborn hearing screening** (OAE/ABR) enables early identification and timely auditory habilitation during the critical language-acquisition window; **cascade carrier screening** of relatives.
- **Tertiary prevention:** early cochlear implantation / amplification and speech-language therapy to prevent language-deprivation sequelae; vestibular rehabilitation to mitigate falls/motor delay.
- **Immunization / public-health / environmental / prophylaxis / behavioral intervention:** not applicable (no infectious or environmental component).
- **Counseling:** **genetic counseling** is central — autosomal recessive 25% recurrence risk, carrier testing, reproductive options.

---

## 14. Other Species / Natural Disease

- **Model/natural species:** the **house mouse (*Mus musculus*)** carries a spontaneous recessive espin mutation, the ***jerker*** mutant, which is the natural animal correlate of human ESPN deafness (Zheng et al. 2000, *Cell* 102(3):377–85, PMID 10975527; PMC2850054). *(I did not look up the NCBITaxon CURIEs for mouse/human this session, so I am not asserting them.)*
- **Orthologous gene:** mouse *Espn* (the gene mutated in *jerker*) is the ortholog of human **ESPN** (HGNC:13281). The *jerker* locus maps to mouse chromosome 4 in the same region as the espin gene (PMID 10975527).
- **Comparative biology / evolutionary conservation:** espin's actin-bundling role in stereocilia is **conserved across mammals**; the mouse phenotype (hair-cell degeneration, deafness, vestibular dysfunction) directly parallels the human disease, which is precisely why the mouse precedent motivated the human gene search (Naz et al. 2004, PMID 15286153; Zheng et al. 2000, PMID 10975527).
- **Zoonosis / cross-species transmission:** not applicable (genetic, non-transmissible).

---

## 15. Model Organisms

- **Primary model — mouse (*jerker*):** a spontaneous recessive mutant with a **single-nucleotide frameshift in the espin gene affecting the C-terminal actin-bundling module**; *jerker* mice have **normal espin mRNA but fail to accumulate espin protein** (effectively **espin-null**) and show **hair-cell degeneration, deafness, and vestibular dysfunction** (circling, head-tossing) (Zheng et al. 2000, PMID 10975527; PMC2850054). This is an excellent **phenotypic recapitulation** of human ESPN deafness (congenital SNHL + vestibular failure), establishing espin as essential for stereocilia.
- **Stereocilia biology in the model:** in espin-deficient hair cells, stereocilia are abnormally **short, thin, and unstable**; espin overexpression conversely lengthens row-1 stereocilia, confirming espin as a dose-dependent regulator of stereociliary actin-bundle length (jerker/espin studies; corroborating actin-bundling role).
- **In-vitro / heterologous models:** **LLC-PK1-CL4 epithelial cells** (which form brush-border microvilli) were used to show that ESPN mutant alleles cause microvillar elongation/organization defects (Donaudy et al. 2006, PMID 15930085); **transfected mouse organ-of-Corti explants** and actin binding/bundling **ultracentrifugation assays** were used to demonstrate loss of actin-bundling by the USH1M in-frame deletion (Ahmed et al. 2018, PMID 29572253).
- **Model limitations:** the *jerker* mouse models the recessive null (DFNB36) mechanism well but does not capture the dominant DFNA alleles; and the human "with/without vestibular involvement" variability is not fully explained by the mouse.
- **Resources:** mouse model/allele records are curated at MGI (the OMIM:609006 ↔ mouse mapping appears in MGI's disease records). I did not retrieve the specific MGI allele accession for *jerker* this session.
- **Model-type / genetic-model categories:** spontaneous mutant (natural knockout-equivalent); heterologous cell lines; explant culture; (engineered knockout/knock-in ESPN mouse lines also exist in the broader literature but I did not retrieve specific strain identifiers this session).

---

## Evidence summary (primary sources retrieved this session)

| Finding | Citation | ID |
|---|---|---|
| DFNB36 mapped to 1p36.3; ESPN frameshifts 1988delAGAG & 2469delGTCA; deafness + vestibular dysfunction; espin = Ca²⁺-insensitive actin-bundling protein; "essential for hearing and vestibular function in humans" | Naz S, Griffith AJ, Riazuddin S, et al. *J Med Genet* 2004;41(8):591–5 | PMID 15286153; PMC1735855; DOI 10.1136/jmg.2004.018523 |
| Dominant ESPN alleles (S719R, D744N, R774Q, delK848) cause AD hearing loss **without** vestibular involvement via microvillar elongation/organization defects | Donaudy F, Zheng L, Ficarella R, et al. *J Med Genet* 2006;43(2):157–61 | PMID 15930085; PMC2564636; DOI 10.1136/jmg.2005.032086 |
| ESPN 18-bp in-frame deletion → USH1M (deafness + vestibulopathy + vision loss); deleted residues essential for actin bundling | Ahmed ZM, Jaworek TJ, Sarangdhar GN, et al. *J Med Genet* 2018;55(7):479–488 | PMID 29572253; PMC6232856; DOI 10.1136/jmedgenet-2017-105221 |
| *jerker* mouse = espin-gene frameshift (C-terminal bundling module), normal mRNA/no protein → espin-null; hair-cell degeneration, deafness, vestibular dysfunction | Zheng L, Sekerková G, Vranich K, et al. *Cell* 2000;102(3):377–85 | PMID 10975527; PMC2850054; DOI 10.1016/s0092-8674(00)00042-8 |
| Hereditary hearing-loss epidemiology context (~80% of nonsyndromic genetic HL is AR; >150 genes; GJB2 ~50% of AR) | Shearer AE, Hildebrand MS, Schaefer AM, Smith RJH. *Hereditary Hearing Loss and Deafness Overview*, GeneReviews | NCBI Bookshelf NBK1434 |

**Ontology terms suggested in this report:** MONDO:0012170; HGNC:13281 (ESPN); HP:0000407, HP:0011476, HP:0008527, HP:0000399, HP:0008568, HP:0001751, HP:0005101, HP:0002194, HP:0000365; GO:0051017, GO:0032420, GO:0032421, GO:0160194, GO:0098860, GO:0120044, GO:0060122, GO:0060121, GO:0060088, GO:0060113, GO:0005902; CL:0000855, CL:0000589, CL:0000601, CL:4023120, CL:0002374; UBERON:0001844, UBERON:0002227, UBERON:0001862, UBERON:0006932. (All retrieved via EBI OLS this session.)

**Gaps / not available for DFNB36 specifically:** disease-specific prevalence/incidence; penetrance/expressivity quantification; gnomAD frequencies of the two DFNB36 alleles; modifier genes, epigenetics; QoL instrument data; clinical-trial/gene-therapy programs; verified Orphanet code, ICD-11 code, ClinVar accessions, NCIT intervention CURIEs, and NCBITaxon/MGI allele IDs (not looked up this session).

**Sources (URLs):**
- MONDO:0012170 — https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0012170
- Naz 2004 — https://pmc.ncbi.nlm.nih.gov/articles/PMC1735855 (PMID 15286153)
- Donaudy 2006 — https://pmc.ncbi.nlm.nih.gov/articles/instance/2564636/ (PMID 15930085)
- Ahmed 2018 — https://pmc.ncbi.nlm.nih.gov/articles/PMC6232856 (PMID 29572253)
- Zheng 2000 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2850054 (PMID 10975527)
- ESPN gene — https://www.ncbi.nlm.nih.gov/gene/83715 ; https://en.wikipedia.org/wiki/Espin_(protein)
- GeneReviews Hereditary Hearing Loss Overview — https://www.ncbi.nlm.nih.gov/books/NBK1434
- OMIM 609006 — https://omim.org/entry/609006

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1136/jmg.2004.018523` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 21 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002194` (3 mentions) - the report calls it "Delayed gross motor development", "delayed motor/gait development"; HP calls it **Delayed gross motor development**
- `GO:0098860` (4 mentions) - the report calls it "actin filament bundle of stereocilium", "actin filament bundle"; GO calls it **actin filament bundle of stereocilium**
- `CL:0000855` (5 mentions) - the report calls it "sensory hair cells", "Tissue / cell level:** mechanosensory **sensory hair cells"; CL calls it **sensory hair cell**
- `GO:0032420` (4 mentions) - the report calls it "stereocilium", "Subcellular level:** the **stereocilium"; GO calls it **stereocilium**
- `UBERON:0002227` (3 mentions) - the report calls it "spiral organ of Corti", "spiral organ of cochlea"; UBERON calls it **spiral organ of cochlea**, and lists "spiral organ of Corti" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0002194` - called "Delayed gross motor development", "delayed motor/gait development"
- `GO:0051017` - called "actin-filament bundle assembly", "actin filament bundle assembly"
- `GO:0098860` - called "actin filament bundle of stereocilium", "actin filament bundle"
- `CL:0000855` - called "sensory hair cells", "Tissue / cell level:** mechanosensory **sensory hair cells"
- `GO:0032420` - called "stereocilium", "Subcellular level:** the **stereocilium"
- `UBERON:0002227` - called "spiral organ of Corti", "spiral organ of cochlea"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:609006` (2 mentions)

30 of 32 terms resolved to a current term; the rest could not be looked up either way.