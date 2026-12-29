---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T01:29:33.336228'
end_time: '2026-12-28T01:33:56.239116'
duration_seconds: 262.9
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 56
  mondo_id: MONDO:0014283
  category: Mendelian
  causal_genes: TNC
  omim_id: OMIM:615629
  synonyms: DFNA56; autosomal dominant deafness 56; autosomal dominant nonsyndromic
    deafness 56; autosomal dominant nonsyndromic deafness type 56; deafness, autosomal
    dominant 56; TNC autosomal dominant nonsyndromic deafness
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
  num_turns: 13
  total_cost_usd: 0.8130938699999998
  session_id: 28ae9816-0fdf-41b8-a89e-93305e73d031
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 58
  retrieval_calls: 56
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23936043
  relevance_assessed: 11
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 27
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 22
  not_configured: 2
  not_configured_terms:
  - OMIM:615629
  - DOID:0110581
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 56
- **MONDO ID:** MONDO:0014283 (if available)
- **Causal gene(s):** TNC
- **OMIM:** OMIM:615629
- **Synonyms:** DFNA56; autosomal dominant deafness 56; autosomal dominant nonsyndromic deafness 56; autosomal dominant nonsyndromic deafness type 56; deafness, autosomal dominant 56; TNC autosomal dominant nonsyndromic deafness
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 56** covering all of the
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

Looking up HGNC/MONDO identifiers via public APIs, then I'll check the remaining TNC case report.

# Autosomal Dominant Nonsyndromic Hearing Loss 56 (DFNA56, *TNC*): research report

**How I scoped this:** I researched MONDO:0014283 / OMIM:615629, the disease caused by heterozygous variants in ***TNC*** (tenascin C, HGNC:5318) on chromosome 9q33.1. Very little has been published on it: one founding linkage study, one splice-variant family, and two single-case reports with variants of uncertain significance. Many sections of the template therefore have no disease-specific data, and I say so in each one. I could not retrieve primary data from ClinVar, gnomAD, ClinGen or Orphanet records, and I have not filled those gaps from memory.

---

## 1. Disease information

**Overview.** DFNA56 is a non-syndromic, bilateral, symmetric, postlingual sensorineural hearing loss that worsens over time and is inherited as an autosomal dominant trait. It was first described in a five-generation Chinese family (F013). Linkage mapped it to "a critical region spanning 28.54 Mb on chromosome 9q31.3–q34.3", which the authors named DFNA56. Exome sequencing then found a *TNC* missense variant (Zhao et al., 2013, PLoS One, PMID 23936043, https://pmc.ncbi.nlm.nih.gov/articles/PMC3728356/).

The OMIM summary, as reproduced by NCBI GTR/MedGen, describes the hearing impairment as having "postlingual onset and is progressive" (https://www.ncbi.nlm.nih.gov/gtr/conditions/C3810170; https://ncbi.nlm.nih.gov/medgen/816500).

**Identifiers** (from the MONDO record via OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0014283 (autosomal dominant nonsyndromic hearing loss 56) |
| OMIM | 615629 (phenotype); gene *TNC* OMIM 187380 |
| DOID | DOID:0110581 |
| GARD | 0018137 |
| MedGen | 816500 |
| UMLS | C3810170 |
| LOVD disease | #04034 (https://databases.lovd.nl/shared/diseases/04034) |

- **Orphanet, MeSH and ICD-10/11:** the MONDO record has no disease-specific cross-reference to any of them, and I found no Orphanet code for DFNA56. In practice the condition falls under generic hereditary/sensorineural hearing loss codes. I did not retrieve or verify any specific ICD code.

**Synonyms** (MONDO): DFNA56; autosomal dominant deafness 56; autosomal dominant nonsyndromic deafness 56; autosomal dominant nonsyndromic deafness type 56; deafness, autosomal dominant 56; deafness, autosomal dominant type 56; TNC autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in TNC. HGNC also lists DFNA56 as a previous symbol for *TNC*.

**Type of evidence.** Everything comes from family pedigree studies and individual case reports (human clinical data). There are no registry, EHR or population-level data.

## 2. Etiology

- **Cause:** heterozygous germline variants in *TNC*, which encodes the extracellular-matrix glycoprotein tenascin-C (PMID 23936043; PMID 39020321).
- **Genetic risk factors:** only the causal variants listed in Section 4. No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Possible confounding variant:** in the second family in Zhao et al. (family 6957), three patients also carried mitochondrial m.1555A>G (PMID 23936043). That variant is a known aminoglycoside-sensitivity deafness allele and could confound or modify the phenotype there. Its role was not resolved.
- **Environmental risk factors:** none described. In the He et al. family, trauma, noise and ototoxic exposure were explicitly excluded (PMID 39020321).
- **Protective factors and gene–environment interactions:** none reported.

**Strength of the gene–disease association.** Genomics England PanelApp rates *TNC* **Amber** (moderate evidence) on its hearing-loss panel and notes there are no functional data (https://panelapp.genomicsengland.co.uk/panels/126/gene/TNC). I could not retrieve a ClinGen Hearing Loss Expert Panel classification for *TNC*. Users should check https://clinicalgenome.org before relying on clinical validity.

## 3. Phenotypes

| Phenotype | HPO term | Details and source |
|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | All affected members in both reported families (PMID 23936043; PMID 39020321) |
| Bilateral, symmetric loss | HP:0008619 (Bilateral sensorineural hearing impairment) | "bilateral, symmetrical" (PMID 23936043) |
| Low-frequency loss early on | HP:0008573 (Low-frequency sensorineural hearing impairment) | Zhao: "initially presented as mild in low frequencies with subsequent gradual progression to severe level involving all frequencies"; proband "most affected in low frequencies with ascending audiological curve" (PMID 23936043). He: "The affected individuals initially had low frequency hearing loss, which gradually worsened as they aged" (PMID 39020321) |
| Progressive course | HP:0000408 (Progressive sensorineural hearing impairment) | Both families |
| Postlingual onset | HP:0008596 (Postlingual sensorineural hearing impairment) | Onset 8–30 years in F013 (PMID 23936043); 6–16 years in the HBD family (PMID 39020321) |
| Onset terms | HP:0011463 (Childhood onset), HP:0003621 (Juvenile onset), HP:0003581 (Adult onset) | Onset ranges from childhood to young adulthood |
| Tinnitus | HP:0000360 (Tinnitus) | Not reported in either family. One 9-year-old with a *TNC* VUS had "intermittent non-pulsatile tinnitus" (PMID 40203778) |
| Fluctuating hearing | no exact HPO term found | Single case only (PMID 40203778); not established for DFNA56 |

**Additional findings in the He et al. family (PMID 39020321):**
- Severity at examination was "Severe" in two older members and "Moderately severe" in three younger members.
- Distortion-product otoacoustic emissions were absent at all frequencies in all five affected members.
- ABR results were reported as "normal" in all five, which is unusual given the degree of loss.
- Two members had a slight speech abnormality.
- Intelligence was normal, and CT of the middle and inner ear was normal.

**Negative findings:** no vestibular symptoms were reported, and CT showed normal inner-ear structures (PMID 23936043). There are no syndromic features.

**Quality of life:** no DFNA56-specific QoL data exist. One can reasonably infer the burden of progressive moderately-severe-to-severe hearing loss developing in adolescence or young adulthood, but this is an inference.

## 4. Genetic and molecular information

**Gene:** *TNC* — HGNC:5318 (tenascin C); 9q33.1; NCBI Gene 3371; Ensembl ENSG00000041982; UniProt P24821; OMIM 187380 (HGNC REST record).

**Reported variants** (transcript NM_002160.2 unless noted):

| Variant | Type | Family / evidence | Source |
|---|---|---|---|
| c.5317G>A, p.(Val1773Met) | Missense, exon 19, 13th fibronectin type-III (FN-III) domain | F013: five generations, 11 affected; segregates with linkage; SIFT deleterious; conserved from human to zebrafish; absent in 387 ancestry-matched controls | PMID 23936043 |
| c.5368A>T, p.(Thr1796Ser) | Missense, exon 19 | Family 6957: three generations, 5 patients, later onset; co-segregates; found by screening 587 NSHL probands. Three patients also carried m.1555A>G | PMID 23936043 |
| c.5247A>T, p.(Gly1749=) | Synonymous; last nucleotide of exon 18, so it alters the splice donor | HBD family (Anhui, China), five generations. Blood RT-PCR in affected members showed an extra 537-bp band beside the normal 660-bp band, interpreted as "complete exon 18 skipping" | PMID 39020321 (He et al. 2024, BMC Med Genomics 17:189); ClinVar VCV002775398 per the paper's data statement (not verified by me) |
| c.2852C>T, p.(Thr951Ile) | Missense, exon 8 | Single family; co-occurs with a *TBC1D24* VUS; authors classed it VUS (PM1, PP3) | PMID 38640279 (Medicine 2024) |
| c.1615C>T, p.(Gln539*) | Nonsense, exon 3 | Sporadic 9-year-old with fluctuating loss; VUS (PP3, BS2) | PMID 40203778 (Braz J Otorhinolaryngol 2025) |
| c.1641C>A, p.(Cys547*) | Nonsense | Sporadic case among 92 Chinese Han families (Jin et al., BMC Med Genomics 2022;15:12). Cited only secondhand by PMID 40203778; not verified | — |

- **Frame of the exon 18 skip:** the 123-nt size difference suggests an in-frame deletion of 41 amino acids within an FN-III repeat. This is my inference from the band sizes; the paper does not state it.
- **Wording in the He et al. abstract:** the authors say the synonymous variant "disrupts the splicing process of exon 18" (PMID 39020321).

**Variant classification and frequency:**
- I did not retrieve ClinVar classifications or gnomAD allele frequencies for any variant.
- He et al. report c.5247A>T absent from 1000 Genomes, ESP and ClinVar at the time of publication.
- The 2025 case report gives gnomAD frequency < 0.0001 for c.1615C>T. It also notes that truncating variants "are not a known mechanism of pathogenicity for this gene."

**Origin:** germline in all reports.

**Functional consequence:** unknown. The pathogenic variants found in families are missense or in-frame splice changes clustered in FN-III repeats 13–14 (exons 18–19). This is consistent with an altered-protein (dominant-negative or gain-of-function) mechanism rather than haploinsufficiency, but that is an inference. Truncating variants are poorly supported as causal.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported. The co-occurring m.1555A>G in family 6957 is the only candidate modifier.

## 5. Environmental information

No environmental, lifestyle or infectious factors are known for DFNA56. General otoprotective advice (avoiding noise and ototoxic drugs) is reasonable but has not been studied for this disease.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps 3–6 are mostly inferred, not demonstrated.

1. A heterozygous germline *TNC* variant (missense in FN-III repeat 13/14, or exon 18 splice-donor) **leads to** production of an altered tenascin-C protein. This is shown at the RNA level for c.5247A>T (exon 18 skipping, PMID 39020321) and predicted in silico for the missense variants (PMID 23936043).
2. The altered FN-III region **is predicted to** change tenascin-C's interactions with binding partners. PolyPhen-2 structural modeling suggested p.V1773M "may alter its ability to bind to other molecules" (PMID 23936043). This is computational only.
3. Abnormal tenascin-C in the cochlear extracellular matrix — basilar membrane and osseous spiral lamina (PMID 23936043) — **is hypothesized to result in** impaired ECM maintenance and repair. He et al. propose that TNC "primarily functions in repairing the basement membrane in the cochlea" and that variants "may disrupt basement membrane ion homeostasis" (PMID 39020321). This is a hypothesis.
4. Defective ECM repair or homeostasis **is hypothesized to lead to** cumulative cochlear injury. Zhao et al.: "the absence of normal tenascin-C was supposed to cause irreversible injuries in cochlea and caused hearing loss" (PMID 23936043).
5. Outer hair cell dysfunction **then results in** loss of cochlear amplification. This is supported by absent DPOAEs in all affected members of the HBD family (PMID 39020321). The cell-level cause is inferred.
6. The result is progressive sensorineural loss, low-frequency first and later affecting all frequencies, which **manifests as** postlingual hearing impairment in childhood to young adulthood.

A possible alternative branch at step 3: a developmental role in guiding spiral ganglion neurites. In the developing mouse cochlea, tenascin-C lines neural pathways along pillar and Deiters' cells during nerve-fibre ingrowth (developmental immunocytochemistry; https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_69660965). Kwiatkowska et al. (Neuroscience 2016, PMID 26812032, cited secondhand via PMID 40203778) describe an inhibitory, boundary-forming role for spiral ganglion fibre growth. The post-developmental onset makes this branch less likely to be the main mechanism.

**Suggested ontology terms:**
- GO: GO:0031012 (extracellular matrix), GO:0005604 (basement membrane), GO:0030198 (extracellular matrix organization), GO:0007155 (cell adhesion), GO:0048839 (inner ear development), GO:0007605 (sensory perception of sound).
- CL: CL:0000601 (cochlear outer hair cell), CL:0000589 (cochlear inner hair cell), CL:1000191 (pillar cell), CL:0011113 (spiral ganglion neuron).

**Not reported:** no specific signaling pathway, metabolic, immune, transcriptomic, proteomic, single-cell or CRISPR data exist for DFNA56.

## 7. Anatomical structures affected

- **Organ:** UBERON:0001844 (cochlea), within the auditory system.
- **Tissue:** UBERON:0002226 (basilar membrane of cochlea). The osseous spiral lamina is also cited; I found no exact UBERON label match for it.
- **Cells:** see the CL terms in Section 6.
- **Subcellular:** extracellular, namely GO:0031012 (extracellular matrix) and GO:0005604 (basement membrane).
- **Laterality:** bilateral and symmetric.
- **Other organs:** no secondary involvement; the disease is non-syndromic.

## 8. Temporal development

- **Onset:** postlingual and insidious — 6–16 years in the HBD family, 8–30 years in F013. Family 6957 had later onset (PMID 23936043; PMID 39020321).
- **Course:** slowly progressive and lifelong. It starts as mild low-frequency loss and reaches severe loss across all frequencies in older members.
- **Stages and remission:** no formal staging exists, and there is no remission. Apparent fluctuation was seen in only one VUS case (PMID 40203778).
- **Critical periods:** early audiological monitoring in at-risk children and adolescents would allow timely amplification. This is a general inference.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance).
- **Penetrance:** not quantified. Linkage analysis assumed 90% penetrance. Zhao et al. noted that some carriers younger than the usual onset age did not yet have hearing loss, which suggests age-dependent penetrance (PMID 23936043).
- **Expressivity:** variable in age of onset and severity.
- **Not reported:** anticipation, mosaicism, founder effect, consanguinity role and carrier frequency.
- **Epidemiology:** prevalence and incidence are unknown. The disease is ultra-rare: about 3–4 families have been reported.
- **Geography:** all confirmed families are Chinese; the one sporadic VUS case is Colombian.
- **Sex ratio:** no sex bias was reported, and none is expected for an autosomal trait.

## 10. Diagnostics

- **Clinical tests:**
  - Pure-tone audiometry, which shows a low-frequency or ascending configuration progressing to flat severe loss.
  - DPOAEs, which may be absent.
  - ABR.
  - CT or MRI of the temporal bone, which is normal (PMID 23936043; PMID 39020321).
- **Biomarkers:** none for this disease.
- **Genetic testing:**
  - Multigene hearing-loss panels or exome sequencing that include *TNC*. *TNC* is on the Genomics England panel as Amber.
  - Both Chinese family studies first excluded common causes such as *GJB2*, *SLC26A4* and m.1555A>G (PMID 23936043).
  - Segregation analysis is essential because so few variants have been reported.
  - For synonymous or splice-region variants, RNA studies — RT-PCR from blood, which worked for c.5247A>T — can support pathogenicity (PMID 39020321).
- **Not relevant:** CMA, karyotype, FISH and repeat-expansion testing. Mitochondrial testing for m.1555A>G is relevant as a differential or co-occurring finding.
- **Differential diagnosis:** other low-frequency dominant hearing losses, notably *WFS1* (DFNA6/14/38) and *DIAPH1* (DFNA1); other progressive DFNA forms; Ménière disease when hearing fluctuates. These are named from general clinical knowledge, not from retrieved sources.
- **Diagnostic criteria and screening:** no standardized criteria exist. Cascade audiological and genetic testing of relatives is the reasonable approach.

## 11. Outcome and prognosis

- **Survival:** life expectancy is expected to be normal, since the disease is non-syndromic. No mortality data exist.
- **Morbidity:** progressive hearing disability that reaches severe loss across frequencies. There is no recovery without intervention.
- **Prognostic factors and biomarkers:** none established.
- **QoL measurements:** none published.

## 12. Treatment

No disease-specific therapy exists. Management is the standard approach to sensorineural hearing loss:
- Hearing aids — NCIT:C183182 (Hearing Aid).
- Cochlear implantation for severe-to-profound loss. I found no exact NCIT label match for it, and no DFNA56-specific outcome data.
- Genetic counseling — NCIT:C15240 (Genetic Counseling).

One VUS case had adenoidectomy and tympanostomy tubes with no reported improvement (PMID 40203778).

There are no gene, RNA or cell therapies, no clinical trials and no pharmacogenomic data. Avoiding aminoglycosides is prudent in families that also carry m.1555A>G (inference).

## 13. Prevention

- **Primary:** genetic counseling covering the 50% recurrence risk, plus prenatal or preimplantation testing options once a familial variant is confirmed.
- **Secondary:** serial audiometry in at-risk relatives from childhood onward.
- **Tertiary:** timely amplification, and avoiding noise and ototoxic drugs.
- **Vaccination, public-health or prophylaxis measures:** not applicable.

## 14. Other species and natural disease

- I found no naturally occurring *TNC*-related hearing loss in animals.
- Tenascin-C is conserved from humans to zebrafish (NCBITaxon:7955, Danio rerio) at the variant sites (PMID 23936043).
- Ortholog Gene IDs were not retrieved.

## 15. Model organisms

- **Mouse** (NCBITaxon:10090, Mus musculus): I found no published *Tnc* knockout or knock-in carrying a human DFNA56 variant with ABR or DPOAE phenotyping. Mouse evidence is limited to developmental expression and neurite-guidance studies (PMID 26812032; developing mouse cochlea immunocytochemistry, see Section 6).
- **Related gene, not a DFNA56 model:** heterozygous knockouts of the paralog *Tnn* (tenascin-W) show reduced spiral ganglion neuron density and progressive hearing loss (PMID 36206596, https://pubmed.ncbi.nlm.nih.gov/36206596).
- **Gap:** a variant-specific animal model, or an iPSC-derived otic model, is a key unmet need for proving pathogenicity. PanelApp notes the absence of functional data.

---

**Summary of evidence quality:** DFNA56 rests on one linkage family with two missense variants (PMID 23936043) and one splice-variant family (PMID 39020321). Additional cases are VUS-level (PMID 38640279, PMID 40203778). Pathogenicity of *TNC* variants should be interpreted cautiously.

### Sources
- [Zhao et al. 2013, PLoS One (PMC3728356)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3728356/)
- [He et al. 2024, BMC Med Genomics (PMC11256465)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11256465/)
- [Medicine 2024 *TNC* case report (PMC11029965)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11029965/)
- [Castellanos-Acevedo et al. 2025 (PMC12008520)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12008520/)
- [NCBI GTR C3810170](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3810170)
- [MedGen 816500](https://ncbi.nlm.nih.gov/medgen/816500)
- [Genomics England PanelApp – *TNC*](https://panelapp.genomicsengland.co.uk/panels/126/gene/TNC)
- [LOVD disease #04034](https://databases.lovd.nl/shared/diseases/04034)
- [NORD/MONDO page](https://rarediseases.org/mondo-disease/autosomal-dominant-nonsyndromic-hearing-loss-56/)
- [Tenascin-C in the developing mouse cochlea](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_69660965)
- [*TNN* and auditory neuropathy (PMID 36206596)](https://https.ncbi.nlm.nih.gov/pubmed/36206596)
- [ClinGen hearing-loss curation framework (PMC6188673)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6188673)
- [Jin et al. 2022, BMC Med Genomics (DOAJ)](https://doaj.org/article/a0465ed23d514541b7fd3a0264e18424)
- HGNC REST (https://rest.genenames.org/fetch/symbol/TNC); EBI OLS4 (MONDO, HP, UBERON, CL, GO, NCIT, NCBITaxon lookups)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 11 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:23936043`: "bilateral, symmetrical"
  - Text part not found as substring: 'bilateral, symmetrical'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 22 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:615629` (1 mention)
- `DOID:0110581` (1 mention), reported as "DOID"

27 of 30 terms resolved to a current term; the rest could not be looked up either way.