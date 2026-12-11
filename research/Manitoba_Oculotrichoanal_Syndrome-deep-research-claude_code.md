---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T19:20:51.825531'
end_time: '2026-12-09T19:29:46.003459'
duration_seconds: 534.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Manitoba Oculotrichoanal Syndrome
  mondo_id: MONDO:0009560
  category: Mendelian
  causal_genes: FREM1
  omim_id: OMIM:248450
  synonyms: MOTA syndrome; Marles syndrome; Marles-Greenberg-Persaud syndrome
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 18
  num_turns: 32
  total_cost_usd: 3.285143615000001
  session_id: ec6913ec-d051-4300-8e0d-9ac06feed7e8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 147
  retrieval_calls: 144
  assistant_text_blocks: 20
citation_count: 28
reference_validation:
  total_references: 41
  verified: 41
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 14
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:33478401
  - PMID:1554017
  - PMID:19291776
  relevance_assessed: 41
  on_topic: 26
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 67
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 48
  labels_matching: 48
  not_configured: 4
  not_configured_terms:
  - EXT_ID:20301721
  - ORPHA:2717
  - HSA:158326
  - MGI:2670972
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Manitoba Oculotrichoanal Syndrome
- **MONDO ID:** MONDO:0009560 (if available)
- **Causal gene(s):** FREM1
- **OMIM:** OMIM:248450
- **Synonyms:** MOTA syndrome; Marles syndrome; Marles-Greenberg-Persaud syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Manitoba Oculotrichoanal Syndrome** covering all of the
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

Fetching GeneReviews, key PubMed abstracts, and ontology IDs in parallel.

The GeneReviews chapter could not be read. The fetch of https://www.ncbi.nlm.nih.gov/books/NBK1728/ returned HTTP 200 with a reCAPTCHA challenge page ("Checking your browser before accessing www.ncbi.nlm.nih.gov"), not the chapter text.

I did not fetch the fallback index at https://www.ncbi.nlm.nih.gov/books/n/gene/mota/. It is on the same host, which is refusing automated fetches, so it would likely hit the same challenge. I also did not try other hosts, such as PubMed or PMC, because that would work around the block. The NBK id is unverified, so I cannot say whether NBK1728 is the correct chapter.

Nothing from the requested sections (diagnosis, clinical features, molecular genetics, management, counseling, revision date, or PMIDs) is available from this fetch, so I have no quotes or figures to report.

Options:
- Open the chapter in a browser and paste the sections you need, or the text of the sections you care about most.
- Give me a different URL on a host that serves automated fetches, such as a PMC or Bookshelf copy, and I will fetch it.
- Retry later. A reCAPTCHA block is likely to persist for repeated automated requests, so sending the same URL again would probably fail the same way.

I'll run the HP lookups first, in parallel, using the search pattern you gave.

Waiting on the abstract, ontology, and case-report fetches.

The HP batch is complete. Next I'll run the MONDO, HGNC, GO, UBERON, CL, NCBITaxon and NCIT lookups in one batch.

## Part 1: Five PubMed records (efetch, all five returned)

**21507892**
- Title: "Manitoba-oculo-tricho-anal (MOTA) syndrome is caused by mutations in FREM1."
- Authors: Slavotinek AM, Baranzini SE, Schanze D, et al. (23 authors)
- Journal: J Med Genet, 2011 Jun;48(6):375-82
- Key sentences:
  - Methods: "MOTA syndrome is caused by mutations in FREM1" (the abstract continues with "a gene previously mutated in bifid nose, renal agenesis, and anorectal malformations (BNAR) syndrome").
  - Conclusions: "Together, Fraser, BNAR and MOTA syndromes constitute a clinically overlapping group of FRAS-FREM complex diseases."

**17352387**
- Title: "Manitoba Oculotrichoanal (MOTA) syndrome: report of eight new cases."
- Authors: Li C, Marles SL, Greenberg CR, Chodirker BN, van de Kamp J, Slavotinek A, Chudley AE
- Journal: Am J Med Genet A, 2007 Apr 15;143A(8):853-7
- Key sentences:
  - "We describe here seven new patients of the same extended kindred of Cree/Ojibway ethnicity"
  - Also describes an eighth patient of Dutch parents. "Due to the obvious clinical overlap with Fraser syndrome, FRAS1 gene was screened in two of the affected and no mutation was found"

**1554017**
- Title: "New familial syndrome of unilateral upper eyelid coloboma, aberrant anterior hairline pattern, and anal anomalies in Manitoba Indians."
- Authors: Marles SL, Greenberg CR, Persaud TV, Shuckett EP, Chudley AE
- Journal: Am J Med Genet, 1992 Apr 1;42(6):793-9
- Key sentences:
  - Describes 6 children from 4 related families, with unaffected parents.
  - "The inbred, isolated population and distribution make autosomal recessive inheritance more likely."

**19291776**
- Title: "Familial upper eyelid coloboma with ipsilateral anterior hairline abnormality: two new reports of MOTA syndrome."
- Authors: Yeung A, Amor D, Savarirayan R
- Journal: Am J Med Genet A, 2009 Feb 15;149A(4):767-9
- Key sentences:
  - "represents a disorder of craniofacial clefting"
  - The authors link the phenotype to Tessier number 10 clefts and suggest "a combined functional and positional approach" for gene mapping.

**11332973**
- Title: "Micro-ablepharon of the upper eyelids and vaginal atresia."
- Author: Fryns JP
- Journal: Genet Couns, 2001;12(1):101-2
- The PubMed record has no abstract. It is a single-author item.

## Part 2: PubMed searches

**Search page 1 of "FREM1"** (https://pubmed.ncbi.nlm.nih.gov/?term=FREM1) shows 134 results over 14 pages. I read only page 1. Its entries include:
- 20301721: GeneReviews, "FREM1 Autosomal Recessive Disorders" (Li C, Slavotinek A)
- 34360591: Kashem MA et al., Int J Mol Sci 2021, on FREM1 and its isoform TILRR in HIV-1 acquisition. Snippet: "FREM1 (Fras-related extracellular matrix 1) and its splice variant TILRR (Toll-like interleukin-1 receptor regulator) have been identified as integral components of innate immune systems."
- 38097983: Chen X et al., BMC Pediatr 2023, "Two novel mutations within FREM1 gene in patients with bifid nose." Snippet: "FREM1 c.870_876del and c.2 T > C were detected with Whole exome sequencing, which have not been reported before."
- 37470964: Siddiqi S et al., Mol Biol Rep 2023, "Variants in FREM1 and trisomy 18 identified in a neonatal progeria patient."
- 33038106: Dawson AJ et al., Clin Dysmorphol 2021, "Heterozygous intragenic deletions of FREM1 are not associated with trigonocephaly." Snippet: "Chromosomal microarray analysis revealed heterozygous FREM1 deletions in 18 patients and in 4 phen..."
- 36495293: McLaughlin MT et al., Dev Dyn 2023, "Frem1 activity is regulated by Sonic hedgehog signaling in the cranial neural crest mesenchyme during midfacial morphogenesis."

**(a) Alazami 2009 (BNAR):** Not retrieved. The search URL https://pubmed.ncbi.nlm.nih.gov/?term=Alazami+FREM1+bifid+nose+renal+agenesis returned HTTP 203 (a cookies-required interstitial). Per the fetch rules I did not retry or try a variant.

**(b) Smyth 2004 (Frem1/heb):** Not found. https://pubmed.ncbi.nlm.nih.gov/?term=Smyth+Frem1+heb+epidermis+adhesion returned zero results.

**(c) Vissers 2011 (trigonocephaly):** Not retrieved. https://pubmed.ncbi.nlm.nih.gov/?term=Vissers+FREM1+trigonocephaly returned HTTP 203. Not retried.

**(d) Beck 2013 PLoS One:** Found, PMID **23536828**. Beck TF et al., PLoS One 2013;8(3):e58830. Title: "Novel Frem1-related mouse phenotypes and evidence of genetic interactions with Gata4 and Slit3." Snippet: "In humans, recessive mutations in FREM1 cause eye defects, congenital diaphragmatic hernia, renal anomalies and anorectal malformations including anteriorly placed anus." This came from the diaphragmatic hernia search, not the Beck-specific query, which returned HTTP 203.

**(e) Kiyozumi/Sekiguchi Fras1/Frem papers:** Not retrieved. The Kiyozumi 2006 query returned HTTP 203. Not retried.

**(f) Congenital diaphragmatic hernia, eyes2, TILRR:**
Search https://pubmed.ncbi.nlm.nih.gov/?term=FREM1+diaphragmatic+hernia returned 7 results:
- **23221805**, Beck TF et al., Hum Mol Genet 2013. Snippet: "Congenital diaphragmatic hernia (CDH) is a common life-threatening birth defect. Recessive mutations in the FRAS1-related extracellular matrix 1 (FREM1) gene have been shown to cause bifid nose..."
- **32016392**, Beck TF et al., Hum Mol Genet 2020. Erratum for the above. No abstract.
- **26382659**, Takahashi T et al., Eur J Pediatr Surg 2016, "Gene Expression of FRAS1-Related Extracellular Matrix 1 Is Decreased in Nitrofen-Induced Congenital Diaphragmatic Hernia." Snippet: "Decreased expression of FREM1 in the nitrofen-induced CDH model may disturb the formation of the..."
- **29618029**, Jordan VK et al., Hum Mol Genet 2018, "The role of FREM2 and FRAS1 in the development of congenital diaphragmatic hernia." This is FRAS1/FREM2, not FREM1.
- **25736269**, Beck TF et al., Am J Med Genet A 2015, "FBN1 contributing to familial congenital diaphragmatic hernia." Not FREM1.
- **26519041**, Takahashi T et al., Pediatr Surg Int 2016, FRAS1/FREM2 in nitrofen CDH. Not FREM1.

No eyes2 mouse paper appeared. The TILRR result is 34360591, listed in Part 2 above.

**(g) MOTA case reports and variant papers since 2012:** Search https://pubmed.ncbi.nlm.nih.gov/?term=Manitoba+oculotrichoanal+syndrome+FREM1&sort=date returned 7 results:
- **42392200**: Kryshtalskyj MT et al., Can J Ophthalmol 2026, "Management of eyelid colobomas associated with FREM1-related disorder (Manitoba oculotrichoanal syndrome)." No abstract available.
- **40605465**: Feng X et al., Clin Genet 2026, "Non-Canonical Splice Site Variant in FREM1 Result in Fetal Renal Agenesis." Snippet: "Loss-of-function variants in FREM1 have been demonstrated in Manitoba oculotrichoanal syndrome (MOTA) and bifid nose, renal agenesis, and anorectal malformations (BNAR) syndrome..."
- **28111185**: Chacon-Camacho OF et al., Eur J Med Genet 2017, "Novel FREM1 mutations in a patient with MOTA syndrome: Clinical findings, mutation update and review of FREM1-related disorders literature." Snippet: "Manitoba-oculo-tricho-anal (MOTA) syndrome is an uncommon condition arising from biallelic mutations of FREM1 gene..."
- **23401257**: Nathanson J et al., Am J Med Genet A 2013, "Novel FREM1 mutations expand the phenotypic spectrum associated with MOTA syndrome and BNAR syndrome." Snippet: "the wider phenotypic spectrum that is associated with FREM1 mutations remains to b..."
- **22690109**: Mateo RK et al., Mol Vis 2012;18:1301-11, "Evidence for additional FREM1 heterogeneity in Manitoba oculotrichoanal syndrome." Snippet: "The location of the IBD region 16 kb from FREM1 suggests the ph..."
- Also 2023 and later items from Part 2 above (37470964, 38097983).

## Summary of gaps
- Not retrieved (HTTP 203 on the PubMed search URL, not retried): Alazami 2009, Vissers 2011, Kiyozumi 2006 and any other Kiyozumi/Sekiguchi paper. Their PMIDs are unverified here.
- Not found: Smyth 2004 (zero results for the query used).
- Not found: an eyes2 mouse paper.
- Beck 2013 PLoS One (23536828) was found through a different query.

Final URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21507892,17352387,1554017,19291776,11332973&rettype=abstract&retmode=text
- https://pubmed.ncbi.nlm.nih.gov/?term=FREM1
- https://pubmed.ncbi.nlm.nih.gov/?term=Smyth+Frem1+heb+epidermis+adhesion
- https://pubmed.ncbi.nlm.nih.gov/?term=FREM1+diaphragmatic+hernia
- https://pubmed.ncbi.nlm.nih.gov/?term=Manitoba+oculotrichoanal+syndrome+FREM1&sort=date

All requested lookups returned HTTP 200 from the OLS4 search API (`https://www.ebi.ac.uk/ols4/api/search?q=<term>&ontology=<ont>`, using `rows=3` or `rows=5`, and `exact=true` where noted). Where no label matched exactly, I give the closest retrieved term and flag it. Every ID below came from a retrieved result.

**HP**
- Coloboma of upper eyelid: no exact label. Closest is **HP:0000636 "Upper eyelid coloboma"** (exact synonym "Coloboma of the upper eyelid"). Also retrieved: HP:0000625 "Eyelid coloboma".
- Cryptophthalmos: **HP:0001126 "Cryptophthalmos"**
- Anophthalmia: **HP:0000528 "Anophthalmia"**
- Microphthalmia: **HP:0000568 "Microphthalmia"**
- Hypertelorism: **HP:0000316 "Hypertelorism"**
- Bifid nasal tip: **HP:0000456 "Bifid nasal tip"**
- Broad nasal tip: **HP:0000455 "Broad nasal tip"**
- Abnormality of the anterior hairline / Anterior hairline wedge: no exact match for either. Retrieved: **HP:0000294 "Low anterior hairline"** (exact synonym "Low frontal hairline"), HP:0009890 "High anterior hairline", HP:6001507 "Irregular anterior hairline".
- Anal stenosis: **HP:0002025 "Anal stenosis"**
- Imperforate anus: no exact label. HP:0002023 "Anal atresia" carries "Imperforate anus" as a related synonym.
- Anteriorly placed anus: **HP:0001545 "Anteriorly placed anus"**
- Omphalocele: **HP:0001539 "Omphalocele"**
- Umbilical hernia: **HP:0001537 "Umbilical hernia"**
- Renal agenesis: **HP:0000104 "Renal agenesis"**
- Corneal opacity: **HP:0007957 "Corneal opacity"**
- Nasolacrimal duct obstruction: **HP:0000579 "Nasolacrimal duct obstruction"**
- Telecanthus: **HP:0000506 "Telecanthus"**
- Trigonocephaly: **HP:0000243 "Trigonocephaly"**
- Congenital diaphragmatic hernia: **HP:0000776 "Congenital diaphragmatic hernia"**
- Autosomal recessive inheritance: **HP:0000007 "Autosomal recessive inheritance"**
- Ablepharon: **HP:0011224 "Ablepharon"**
- Vaginal atresia: **HP:0000148 "Vaginal atresia"**
- Ectopic anus: **HP:0004397 "Ectopic anus"**
- Bifid nose: **HP:0011803 "Bifid nose"**
- Wide nasal bridge: **HP:0000431 "Wide nasal bridge"**
- Cleft lip: **HP:0410030 "Cleft lip"**

**MONDO**
- MONDO:0009560: **"oculotrichoanal syndrome"** (lowercase in OLS; exact synonyms "MOTA syndrome", "Manitoba oculotrichoanal syndrome", "Marles syndrome")
- Bifid nose with or without anorectal and renal anomalies: **MONDO:0012165 "BNAR syndrome"** (exact synonym "bifid nose with or without anorectal and renal anomalies")
- Fraser syndrome: **MONDO:0009046 "Fraser syndrome"**

**HGNC**
- FREM1: **hgnc:23399** (OLS obo_id, label "FREM1"; HGNC numeric ID 23399)

**GO**
- basement membrane: **GO:0005604 "basement membrane"**
- extracellular matrix: **GO:0031012 "extracellular matrix"**
- cell-matrix adhesion: **GO:0007160 "cell-matrix adhesion"**
- epidermal basement membrane: no GO term found. The search returned CL:0000240 "stratified squamous epithelial cell", which is not a GO term, so I have not reported it as one.
- morphogenesis of an epithelium: **GO:0002009 "morphogenesis of an epithelium"**
- eye development: **GO:0001654 "eye development"**
- eyelid development in camera-type eye: **GO:0061029 "eyelid development in camera-type eye"**
- kidney development: **GO:0001822 "kidney development"**
- face morphogenesis: **GO:0060325 "face morphogenesis"**
- extracellular region: **GO:0005576 "extracellular region"**

**UBERON**
- eyelid: **UBERON:0001711 "eyelid"**
- upper eyelid: **UBERON:0001712 "upper eyelid"**
- eye: **UBERON:0000970 "eye"** (also UBERON:0000019 "camera-type eye")
- nose: **UBERON:0000004 "nose"**
- anus: **UBERON:0001245 "anus"**
- scalp: **UBERON:0000403 "scalp"**
- kidney: **UBERON:0002113 "kidney"**
- basement membrane of epidermis: no exact match. Closest is **UBERON:0008877 "epidermal-dermal junction"**.
- cornea: **UBERON:0000964 "cornea"**
- abdominal wall: **UBERON:0003697 "abdominal wall"**
- face: **UBERON:0001456 "face"**

**CL**
- epidermal cell: **CL:0000362 "epidermal cell"**
- keratinocyte: **CL:0000312 "keratinocyte"**
- fibroblast: **CL:0000057 "fibroblast"**
- mesenchymal cell: **CL:0008019 "mesenchymal cell"**
- periderm cell: the exact label "periderm cell" is not in CL. The match is **CL:0000078 "peridermal cell"**.

**NCBITaxon**
- Homo sapiens: **NCBITaxon:9606 "Homo sapiens"**
- Mus musculus: **NCBITaxon:10090 "Mus musculus"**
- Danio rerio: **NCBITaxon:7955 "Danio rerio"**

**NCIT**
- Genetic counseling: **NCIT:C15240 "Genetic Counseling"**
- Plastic surgery / Reconstructive surgery: **NCIT:C18192 "Plastic Surgery"** (also NCIT:C39766 "Plastic Surgery Procedure")
- Ocular prosthesis: no match
- Eyelid reconstruction / Blepharoplasty: **NCIT:C157852 "Eyelid Reconstruction"**. Blepharoplasty had no exact match.
- Anoplasty: no match
- Omphalocele repair: no match
- Genetic testing: **NCIT:C15709 "Genetic Testing"**

Every query was a GET to `https://www.ebi.ac.uk/ols4/api/search` with the term in `q` and the ontology in `ontology`. No other pages were fetched.

I've started a further batch of abstract fetches and am waiting on that and the ontology lookup.

The Alazami esearch returned HTTP 429 with Retry-After: 2, so I'll retry that one URL once. I'll also efetch the PMIDs from the esearch results that succeeded.

All five articles and the search were retrieved from the Europe PMC REST API. I did not fetch the PMC full texts, so the HGVS variants below come from the abstracts (or are absent from them). The PMC7818766 variant notation and any ancestry beyond the abstract text are unverified.

## Articles

**1. PMC7818766 / PMID 33478401**
- Authors: Gu S, Khoong Y, Huang X, Zan T
- Year and journal: 2021, BMC Pediatr 21:46 (DOI 10.1186/s12887-021-02506-5)
- Title: "Facial cleft? The first case of manitoba-oculo-tricho-anal syndrome with novel mutations in China: a case report."
- FREM1 variants: two novel stop-gain variants. The abstract gives no HGVS notation.
- Ancestry: Chinese. The abstract says "A 12-year-old Chinese girl."
- Phenotype: "facial cleft-like deformities including aberrant hairline, blepharon-coloboma and broad bifid nose since birth."
- Case count: "only 27 cases reported worldwide so far, but none was reported in the population of Eastern Asia."

**2. PMC3369896 / PMID 22690109**
- Authors: Mateo RK, Johnson R, Lehmann OJ
- Year and journal: 2012, Mol Vis 18:1301-1311
- Title: "Evidence for additional FREM1 heterogeneity in Manitoba oculotrichoanal syndrome."
- FREM1 variants: none found. The abstract says sequencing "did not reveal any mutations." The finding was a 330 Kb homozygous segment on 9p22.3 about 16 kb downstream of FREM1.
- Ancestry: Cree (First Nations). The abstract says "four probands of Cree ancestry."
- Phenotype: MOTA is described as "ocular (cryptophthalmos), facial, and genital anomalies."
- Case count: none given.

**3. PMC3473350 / PMID 23112756**
- Authors: Mitter D, Schanze D, Sterker I, Müller D, Till H, Zenker M
- Year and journal: 2012, Mol Syndromol 3:136-139
- Title: "MOTA Syndrome: Molecular Genetic Confirmation of the Diagnosis in a Newborn with Previously Unreported Clinical Features."
- FREM1 variants: compound heterozygous. c.4629delC (p.F1544SfsX62), a frameshift deletion in exon 24, and c.3971T>G (p.L1324R), a missense variant in exon 21.
- Ancestry: not stated in the abstract. The patient is a "3.5 months old" male.
- Phenotype: bilateral incomplete cryptophthalmos, hypertelorism, broad nasal tip, forehead whorl, low anorectal malformation, dysplastic ears, and cutaneous syndactyly of the hands and right foot.
- Case count: "Eight patients with MOTA syndrome and a pathogenic FREM1 mutation have previously been documented."

**4. PMC6251612 / PMID 29688405**
- Authors: Yu Q, Lin B, Xie S, Gao S, Li W, Liu Y, Liu Y, Wang H, Huang D, Xie Z
- Year and journal: 2018, Hum Mol Genet 27:2357-2366
- Title: "A homozygous mutation p.Arg2167Trp in FREM2 causes isolated cryptophthalmos."
- This is not a FREM1 MOTA study. The variants are in FREM2: c.6499C>T (p.Arg2167Trp), homozygous in one family, and compound heterozygous with c.15delG in the other. Both families are Chinese. No FREM1 variant is reported.
- Phenotype: isolated unilateral cryptophthalmos in one patient, and unilateral cryptophthalmos with renal agenesis in the other.
- Case count: none for MOTA.

**5. PMID 28111185**
- Authors: Chacon-Camacho OF, Zenker M, Schanze D, Ledesma-Gil J, Zenteno JC
- Year and journal: 2017, Eur J Med Genet 60:190-194 (DOI 10.1016/j.ejmg.2017.01.005)
- Title: "Novel FREM1 mutations in a patient with MOTA syndrome: Clinical findings, mutation update and review of FREM1-related disorders literature."
- FREM1 variants: compound heterozygous. c.305A>G (p.Asp102Gly) and c.2626delG (p.Val876Tyrfs*16).
- Ancestry: not stated in the abstract. The authors are from Mexico City.
- Phenotype: "aberrant anterior hair line, hypertelorism, unilateral anophthalmia, and bifid and broad nasal tip."
- Case count: none. The abstract says only "We performed a literature review."

## Europe PMC search

The query returned hitCount 75. I read the first page of 50 hits, and 25 more are available by cursor. The query is broad, so many hits are not MOTA papers.

Hits on the first page (PMID, year, short title):
1. 41923049, 2026, FREM1 splicing variant, BNAR syndrome (BMC Med Genomics)
2. 20301721, 1993 (per record), FREM1 Autosomal Recessive Disorders (GeneReviews)
3. 40605465, 2026, Non-canonical FREM1 splice variant, fetal renal agenesis (Clin Genet)
4. 42392200, 2026, Eyelid colobomas in FREM1 disorder (Can J Ophthalmol)
5. 38719265, 2024, Congenital glottic stenosis, FREM1 neonate (BMJ Case Rep)
6. 38097983, 2023, Two novel FREM1 mutations, bifid nose (BMC Pediatr)
7. 41288877, 2025, Egyptian kidney disease genetics (Mol Cell Pediatr)
8. 42894799, 2026, Fraser syndrome narrative review (Cureus)
9. 41052809, 2025, MOTA diagnosis after neonatal death (BMJ Case Rep)
10. 33478401, 2021, Gu et al., first Chinese MOTA case (BMC Pediatr)
11. 33038106, 2021, FREM1 intragenic deletions and trigonocephaly (Clin Dysmorphol)
12. 37353237, 2023, Bilateral cryptophthalmos, MOTA/Fraser overlap (BMJ Case Rep)
13. 36495293, 2023, Frem1 and Sonic hedgehog in midface (Dev Dyn)
14. 41827886, 2026, Midfacial hypoplasia genes in mice (Cells)
15. 32926405, 2020, Bifid nose as sole BNAR manifestation (Clin Genet)
16. 31554749, 2020, Frem3 mutant mice (Exp Anim)
17. 36503923, 2023, Novel FREM1 homozygous variant, BNAR/MOTA intermediate (Clin Dysmorphol)
18. 29688405, 2018, FREM2 cryptophthalmos (Hum Mol Genet)
19. 36691971, 2023, 9p22.3-p24.3 deletion and 18p duplication (J Cell Mol Med)
20. 37535131, 2024 (per record), CAKUT prenatal exome (Arch Gynecol Obstet)
21. 40692799, 2025, VACTERL review (Front Pediatr)
22. 36249757, 2022, FRAS1/FREM family in renal cancer (Front Pharmacol)
23. 33058542, 2020, FREM1 expression in breast cancer (Cancer Med)
24. 40038803, 2025, Newborn anophthalmia/coloboma review (Ital J Pediatr)
25. 23401257, 2013, Novel FREM1 mutations, MOTA and BNAR (Am J Med Genet A)
26. 24700879, 2014, Mild recessive mutations in Fraser-related genes (J Am Soc Nephrol)
27. 23221805, 2013, FREM1 deficiency and diaphragmatic hernia (Hum Mol Genet)
28. 23112756, 2012, Mitter et al. (Mol Syndromol)
29. 37493047, 2023, Cryptophthalmos syndromes review (Ophthalmic Genet)
30. 40225364, 2025, Trio exome in VACTERL (Kidney Int Rep)
31. 22690109, 2012, Mateo et al. (Mol Vis)
32. 21507892, 2011, MOTA caused by FREM1 mutations (J Med Genet)
33. 25736269, 2015, FBN1 and familial CDH (Am J Med Genet A)
34. 34338422, 2021, Exome survey in VATER/VACTERL (Am J Med Genet A)
35. 19732862, 2009, FREM1 mutations cause BNAR (Am J Hum Genet)
36. 28441456, 2017, GWAS of facial morphology, FREM1 (PLoS One)
37. 31438902, 2019, Fraser syndrome diagnosis at six months (BMC Pediatr)
38. 23536828, 2013, Frem1 mouse phenotypes (PLoS One)
39. 30873160, 2019, TOLLIP and inflammation (Front Immunol)
40. 33828019, 2021, ECM3/QBRICK in sea urchin (Exp Anim)
41. 24046351, 2013, FREM1 and PDGFC signalling in mice (Dis Model Mech)
42. 36619412, 2022, Axenfeld-Rieger Chinese family (Heliyon)
43. 24232570, 2014, AMACO in the Fraser complex (J Invest Dermatol)
44. 21931569, 2011, FREM1 and metopic craniosynostosis (PLoS Genet)
45. 36208064, 2022, Monogenic CAKUT mechanisms (Am J Med Genet C)
46. 28111185, 2017, Chacon-Camacho et al. (Eur J Med Genet)
47. 35037267, 2022, Genetic causes of CDH (Prenat Diagn)
48. 37468646, 2024, Ocular manifestations of CAKUT (Pediatr Nephrol)
49. 27856617, 2016, PDGFRβ craniofacial development (Genes Dev)
50. 23197915, 2012, Wedge-shaped anterior hairline, Tessier 10 cleft (Ann Dermatol)

Titles are abbreviated here. The full titles are in the search output.

## Notes
- Only the Gu 2021 article gives an explicit case count ("27 cases"). The Mitter 2012 article gives "Eight patients" with pathogenic FREM1 mutations at that time.
- The Gu 2021 HGVS notation for the two stop-gain variants is not in the abstract. Fetching the Europe PMC full text (https://europepmc.org/articles/PMC7818766) would be needed to confirm it.
- The Europe PMC record for PMC7818766 is marked open access (CC BY). The Chacon-Camacho 2017 paper (PMID 28111185) is not open access, so its full text was not available.

## Part 1: efetch of the 11 requested PMIDs

All 11 records were returned. Quotes are verbatim, kept under 125 characters because the source is non-preapproved. Most abstracts give no HGVS, ancestry, or mouse percentages, and I say so where that applies.

**22690109**: Mateo RK, Johnson R, Lehmann OJ. *Mol Vis* 2012;18:1301-11. "Evidence for additional FREM1 heterogeneity in Manitoba oculotrichoanal syndrome."
- "using DNA samples from four probands of Cree ancestry"
- "one 330 Kb segment on chromosome 9p22.3 present in all 4 probands"
- "did not reveal any mutations." (after sequencing of the IBD region and FREM1; no FREM1 variant found)
- Conclusion: "the phenotype in these patients is attributable to a variant outside of FREM1"

**23401257**: Nathanson J, Swarr DT, ... Slavotinek A. *Am J Med Genet A* 2013;161A(3):473-8. "Novel FREM1 mutations expand the phenotypic spectrum associated with Manitoba-oculo-tricho-anal (MOTA) syndrome and bifid nose renal agenesis anorectal malformations (BNAR) syndrome."
- Three probands. "we found two nonsense mutations that likely result in complete loss of FREM1 function"
- "Another male who was homozygous for a novel stop mutation"
- "had a homozygous splice site mutation in FREM1"
- No HGVS in the abstract.
- Conclusion: "The phenotype of FREM1-related disorders is thus more pleiotropic than for MOTA and BNAR syndrome alone"

**28111185**: Chacon-Camacho OF, Zenker M, Schanze D, Ledesma-Gil J, Zenteno JC. *Eur J Med Genet* 2017;60(3):190-194. "Novel FREM1 mutations in a patient with MOTA syndrome: Clinical findings, mutation update and review of FREM1-related disorders literature."
- One patient, compound heterozygous. "c.305 A > G, p.Asp102Gly; and c.2626delG, p.Val876Tyrfs*16"
- "broadening the mutational spectrum of the disease"
- Ancestry not stated. The paper includes a literature review.

**23221805**: Beck TF, Veenma D, ... Scott DA. *Hum Mol Genet* 2013;22(5):1026-38. "Deficiency of FRAS1-related extracellular matrix 1 (FREM1) causes congenital diaphragmatic hernia in humans and mice."
- Human: "a female child with an isolated left-sided posterolateral CDH". "carries a maternally-inherited ~86 kb FREM1 deletion"
- "a paternally-inherited splice site mutation that causes activation of a cryptic splice site"
- Mouse: "Frem1(eyes2) embryos had decreased levels of cell proliferation in their developing diaphragms" (no percentages)
- Conclusion: "We conclude that FREM1 plays a critical role in the development of the diaphragm"

**23536828**: Beck TF, Shchelochkov OA, ... Scott DA. *PLoS One* 2013;8(3):e58830. "Novel frem1-related mouse phenotypes and evidence of genetic interactions with gata4 and slit3."
- "we identify a homozygous Frem1 missense mutation (c.1687A>T, p.Ile563Phe)" in the crf11 strain
- "lung lobulation defects and decreased anogenital distance in males as novel phenotypes"
- "Frem1 interacts genetically with Gata4 in the development of lung lobulation defects"
- No percentages in the abstract.

**33038106**: Dawson AJ, Hovanes K, ... Zenker M. *Clin Dysmorphol* 2021;30(2):83-88. "Heterozygous intragenic deletions of FREM1 are not associated with trigonocephaly."
- "20 patients evaluated for developmental delay"
- "heterozygous FREM1 deletions in 18 patients and in 4 phenotypically normal parents"
- "Two patients were diagnosed with MOTA and had homozygous FREM1 deletions"
- Conclusion: "we report no association between heterozygous FREM1 deletions and trigonocephaly in this cohort."

**38097983**: Chen X, Yu B, Wang Z, Li Q, Dai C, Wei J. *BMC Pediatr* 2023;23(1):631. "Two novel mutations within FREM1 gene in patients with bifid nose."
- "FREM1 c.870_876del and c.2 T > C were detected with Whole exome sequencing"
- "Three underage patients (a pair of twins and a girl) from two family lines"
- "Most patients were satisfied with the outcome (96.2%)." This percentage is patient satisfaction, not a genetic statistic.
- Conclusion: "The newly detected mutations of FREM1 have a certain heritability"

**40605465**: Feng X, Hu Y, ... Xi H. *Clin Genet* 2026;109(1):194-198 (Epub 2025 Jul 2). "Non-Canonical Splice Site Variant in FREM1 Result in Fetal Renal Agenesis."
- "c.5622G>A (p.Trp1874*) and c.3274+4A>G (p.Gly1030_Ile1091del)"
- "compound heterozygous variants in a prenatal case of bilateral renal agenesis"
- "Minigene and bioinformatic analyses confirmed that the splice site variant induces aberrant splicing"

**36495293**: McLaughlin MT, Sun MR, ... Lipinski RJ. *Dev Dyn* 2023;252(4):483-494. "Frem1 activity is regulated by Sonic hedgehog signaling in the cranial neural crest mesenchyme during midfacial morphogenesis."
- "FREM1 is sufficient to induce cNCC proliferation in a concentration-dependent manner"
- Conclusion: "By demonstrating that the Shh signaling pathway regulates Frem1 expression in cNCCs"
- Mouse study, no percentages.

**20419147**: Carney TJ, Feitosa NM, ... Hammerschmidt M. *PLoS Genet* 2010;6(4):e1000907. "Genetic analysis of fin development in zebrafish identifies furin and hemicentin1 as potential novel fraser syndrome disease genes."
- "Three of them are due to mutations in zebrafish orthologues of FRAS1, FREM1, or FREM2"
- Zebrafish fin mutants; no patient data.

**34360591**: Kashem MA, Li H, ... Luo M. *Int J Mol Sci* 2021;22(15):7825. "The Potential Role of FREM1 and Its Isoform TILRR in HIV-1 Acquisition through Mediating Inflammation."
- "the minor allele of a FREM1 SNP rs1552896 is highly enriched in the HIV-1 resistant female sex workers"
- This is a review. The cohort is the Pumwani sex worker cohort in Nairobi. No HGVS.

## Part 2: esearch results and efetch of their abstracts

The Alazami query returned HTTP 429 with Retry-After: 2 on the first attempt. I retried once and it succeeded.

**1. Alazami[au] AND FREM1**: Count 1. PMID **19732862**.
- Alazami AM, Shaheen R, ... Alkuraya FS. *Am J Hum Genet* 2009;85(3):414-8. "FREM1 mutations cause bifid nose, renal agenesis, and anorectal malformations syndrome."
- "in a consanguineous Egyptian sibship"
- "Candidate-gene analysis revealed homozygous frameshift and missense mutations in FREM1"
- "In situ hybridization experiments demonstrated gene expression of Frem1 in the midline of E11.5 mouse embryos"
- No HGVS in the abstract.

**2. Smyth[au] AND Frem1 AND 2004[dp]**: Count 1. PMID **15345741**.
- Smyth I, Du X, ... Jackson IJ. *Proc Natl Acad Sci U S A* 2004;101(37):13560-5. "The extracellular matrix gene Frem1 is essential for the normal adhesion of the embryonic epidermis."
- "we report the identification of mutations in an extracellular matrix gene" (the abstract continues with "Frem1" and the mutant alleles)
- "in both the classic head blebs mutant and in an N-ethyl-N-nitrosourea-induced allele"
- "inactivation of the gene results in the formation of in utero epidermal blisters beneath the lamina densa"
- "renal agenesis" is also reported in the abstract.

**3. Vissers[au] AND FREM1**: Count 1. PMID **21931569**.
- Vissers LE, Cox TC, ... Roscioli T. *PLoS Genet* 2011;7(9):e1002278. "Heterozygous mutations of FREM1 are associated with an increased risk of isolated metopic craniosynostosis in humans and mice."
- Cohort of 109 patients. "Five CNVs involving FREM1, all of which were de novo variants, were identified by array-based analyses"
- "identified 3 further mutant alleles, one of which was de novo"
- Mouse: "advanced fusion in all mice homozygous for either of two different Frem1 mutant alleles"
- "heterozygotes exhibited variably penetrant PF suture anomalies"
- Ancestry not stated.

**4. Kiyozumi[au] AND (Frem1 OR QBRICK)**: Count 9. PMIDs **33828019, 31554749, 22613833, 21931569, 21756877, 20419147, 17462874, 16880404, 15878328**. All 9 were efetched. Records 4 and 5 are PMID 33828019 and PMID 31554749; the rest are listed in the table below.

| PMID | Citation | Title | Key sentence (verbatim) |
|---|---|---|---|
| 33828019 | Kiyozumi D. *Exp Anim* 2021;70(3):378-386 | Human disease-associated extracellular matrix orthologs ECM3 and QBRICK regulate primary mesenchymal cell migration in sea urchin embryos | "ECM3 and QBRICK are necessary for mesenchymal cell migration during sea urchin embryogenesis" |
| 31554749 | Kiyozumi D. *Exp Anim* 2020;69(1):104-109 | Genetic mutation of Frem3 does not cause Fraser syndrome in mice | "The FREM3 mutant homozygotes were born at the expected Mendelian ratio"; conclusion "the dysfunction of FREM3 is not associated with Fraser syndrome" |
| 22613833 | Kiyozumi D. *J Cell Biol* 2012;197(5):677-89 | Basement membrane assembly of the integrin α8β1 ligand nephronectin requires Fraser syndrome-associated proteins | "integrin α8β1 binding to basement membranes was significantly impaired in Qbrick-null mice" |
| 21756877 | Kiyozumi D. *Biochem Biophys Res Commun* 2011;411(2):440-4 | Fused pulmonary lobes is a rat model of human Fraser syndrome | "identified a nonsense mutation that introduced a stop codon at serine 2005 in Frem2" (Frem2, not Frem1) |
| 17462874 | Kiyozumi D. *Matrix Biol* 2007;26(6):456-62 | Frem3, a member of the 12 CSPG repeats-containing extracellular matrix protein family, is a basement membrane protein ... | "Frem3 is a basement membrane protein that is distinct from other 12-CSPG proteins" |
| 16880404 | Kiyozumi D. *Proc Natl Acad Sci U S A* 2006;103(32):11981-6 | Breakdown of the reciprocal stabilization of QBRICK/Frem1, Fras1, and Frem2 at the basement membrane provokes Fraser syndrome-like defects | "Targeted disruption of Qbrick/Frem1 also resulted in diminished expression of Fras1 and Frem2" |
| 15878328 | Kiyozumi D. *Exp Cell Res* 2005;306(1):9-23 | Identification of a novel cell-adhesive protein spatiotemporally expressed in the basement membrane of mouse developing hair follicle | "indicate that QBRICK is an adhesive ligand of basement membrane" |

PMIDs 20419147 and 21931569 are already listed above under Part 1 and in query 3.

**5. Frem1 AND (eyes2 OR bat OR crf11)**: Count 3. PMIDs **23536828, 23221805, 21507892**. All were efetched and are covered above (23536828 and 23221805 in Part 1). 21507892 is below.
- Slavotinek AM, Baranzini SE, ... Zenker M. *J Med Genet* 2011;48(6):375-82. "Manitoba-oculo-tricho-anal (MOTA) syndrome is caused by mutations in FREM1"
- Mouse: "with anal prolapse, eyelid colobomas, telecanthus, a shortened snout and reduced philtral height present in the mutant mice"
- Conclusion: "Together, Fraser, BNAR and MOTA syndromes constitute a clinically overlapping group of FRAS-FREM complex diseases"

Note that the translation of "bat" in this query was "Behav Anal Today"[Journal] OR "bat"[All Fields]. The three hits are nonetheless the Frem1 papers, and the bat (Frem1(bat)) mutant appears in 21507892.

**6. Slavotinek[au] AND Tifft[au] AND Fraser**: Count 1. PMID **12205104**.
- Slavotinek AM, Tifft CJ. *J Med Genet* 2002;39(9):623-33. "Fraser syndrome and cryptophthalmos: review of the diagnostic criteria and evidence for phenotypic modules in complex malformation syndromes."
- "We have reviewed 117 cases diagnosed as Fraser syndrome or cryptophthalmos"
- "Eighty-eight patients satisfied the diagnostic criteria for Fraser syndrome (75%)."
- This is a clinical review with no FREM1 variants.

## URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22690109,23401257,28111185,23221805,23536828,33038106,38097983,40605465,36495293,20419147,34360591&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15345741,21931569,33828019,31554749,22613833,21756877,17462874,16880404,15878328,21507892,12205104&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19732862&rettype=abstract&retmode=text
- The six esearch URLs in the request (the Alazami URL was fetched twice, the first time with a 429 response)

Still waiting on one fetch (Gu 2021 full text, MedlinePlus wording, UniProt entry). After that I'll write the report.

I've started a fetch of a mirrored copy of the GeneReviews chapter. I'll write the report once that and the other pending fetch return.

The primary URL returned HTTP 420. You specified a fallback, so I'll try that one.

**1. PMC7818766 (Gu et al. 2021, BMC Pediatr 21:46, doi 10.1186/s12887-021-02506-5, PMID 33478401)**

Full text was read from the JATS XML. Figure 2e (a schematic of FREM1) was not read.

- **Variants** (both described as novel stop-gain, found by whole exome sequencing and confirmed by Sanger):
  - "heterozygous c.3939 A > C (p.Y1313X) variant at exon 23"
  - "heterozygous c.580G > A (p.R194X) variant at exon5"
- **Zygosity and origin:** Both variants are heterozygous in the patient. The paper does not state phase, but the two variants are described as separate alleles. c.3939A>C was also found in the healthy father; c.580G>A was not ("whereas the latter 1 was not"). The mother was not tested, so the origin of c.580G>A is not stated.
- **Clinical description:** "A 12-year-old Chinese girl presented with facial cleft-like deformities existing from birth without any remarkable family history." Exam showed "an aberrant unilateral wedge-shaped anterior hairline with the loss of ipsilateral eyebrow, hypertelorism, ipsilateral medial eyelid colobomas and a broad bifid nose." The left eye was "almost normal except for slight symblepharon; the vision was however reduced to light perception." The right eye was normal. "Gastrointestinal anomalies were not found in this patient."
- **Surgery and outcome:** The paper reports no surgical treatment and no follow-up outcome. The only statement on outcome is that "this particular case of MOTA syndrome in our report showed no abnormalities in her internal organs."
- **Case counts:** The Background says "currently only 27 cases of MOTA syndrome have been reported worldwide." The Discussion says "Of the 28 reported cases of MOTA syndrome to date, 15 merely suffered from facial deformities, and 5 with no observable nasal defect," citing Chacon-Camacho et al. 2017 (ref 7). The paper gives 27 in one place and 28 in another, and does not reconcile them. There is no literature summary table.

**2. MedlinePlus Description** (https://medlineplus.gov/genetics/condition/manitoba-oculotrichoanal-syndrome, page "Last updated May 1, 2011")

This source is non-preapproved, so quotes are kept to 125 characters or fewer and the remaining sentences are paraphrased.

- Eyes: "People with Manitoba oculotrichoanal syndrome have widely spaced eyes." Other eye features include microphthalmia, upper eyelid coloboma, corneopalpebral synechiae, and cryptophthalmos, "These abnormalities may affect one or both eyes."
- Hair: "Individuals with Manitoba oculotrichoanal syndrome usually have abnormalities of the front hairline." One or both eyebrows may be missing.
- Nose: "Most people with this disorder also have a wide nose with a notched tip." In some cases the notch extends up so the nose looks divided in two (bifid nose).
- Abdominal wall: "About 20 percent of people with Manitoba oculotrichoanal syndrome have defects in the abdominal wall." These are umbilical hernia or omphalocele.
- Anus: a narrow anus (anal stenosis) or an anal opening "farther forward than usual."
- Other: "Umbilical wall defects or anal malformations may require surgical correction. Some affected individuals also have malformations of the kidneys."
- Severity varies even within one family.
- Growth, intelligence, life expectancy: "affected individuals generally have normal growth and development, intelligence, and life expectancy" when they receive appropriate treatment.

The Frequency section, which is outside the Description, says the condition is estimated at "2 to 6 in 1,000 people" in an Ojibway-Cree community in northern Manitoba.

**3. Europe PMC search for EXT_ID:20301721** (JSON, HTTP 200, hitCount 1)

- Title: "FREM1 Autosomal Recessive Disorders." Authors: Li C, Slavotinek A. Source MED; isOpenAccess Y; bookid NBK1728.
- The record has dateOfRevision and firstPublicationDate 2025-05-01. The pubYear field reads "1993", which is the first-edition year, not the revision date.
- The abstract covers clinical characteristics, diagnosis, management, and genetic counseling. It does not include a prevalence section.
- Clinical characteristics: MOTA is "characterized by an aberrant hairline" and eye, nose, abdominal wall, and anus anomalies. "Growth and psychomotor development are normal." It also describes BNAR syndrome and FREM1-related CAKUT, reported in "two boys from Macedonia."
- Diagnosis: established in "a proband with biallelic pathogenic variants in FREM1 identified by molecular genetic testing."
- Management: intensive ocular lubrication before surgery, release of synechiae, rhinoplasty for bifid nose, dilation for anal stenosis, surgical closure of omphalocele or conservative or surgical management of umbilical hernia, and kidney-preserving care with dialysis and transplant if indicated.
- Genetic counseling: for two carrier parents, each sib has a 25% chance of being affected, 50% of being a carrier, and 25% of being unaffected and not a carrier.

**Europe PMC NBK page** (https://europepmc.org/article/NBK/nbk1728): HTTP 403 Forbidden. This is a permanent failure. A first attempt timed out, and the retry returned the 403. Resending the URL would fail the same way. No content was obtained from this page.

**4. UniProt Q5H8C1** (https://rest.uniprot.org/uniprotkb/Q5H8C1.txt)

- Entry: FREM1_HUMAN, reviewed (Swiss-Prot), 2179 AA, sequence version 3, entry version 181. Also named "Protein QBRICK."
- **CC FUNCTION:** "Extracellular matrix protein that plays a role in epidermal differentiation and is required for epidermal adhesion during embryonic development."
- **CC SUBCELLULAR LOCATION:** "Secreted, extracellular space, extracellular matrix, basement membrane." The note says it "Localizes at the basement membrane zone of embryonic epidermis and hair follicles."
- **Domains and features:**
  - Signal peptide 1–21.
  - 12 CSPG repeats (PROSITE CSPG 1–12). These are REPEAT features at 296–390, 413–500, 521–615, 642–754, 776–867, 887–982, 1024–1126, 1147–1254, 1275–1372, 1393–1485, 1506–1596, and 1628–1724.
  - One Calx-beta DOMAIN at 1731–1830.
  - One C-type lectin DOMAIN at 2060–2174.
  - Cell attachment sites at 199–201 and 1907–1909.
  - N-glycosylation at 335, 560, 622, 1014, and 1566.
  - Disulfide bond 2151–2165.
- **Disease annotations:** MOTA is described as "A rare condition defined by eyelid colobomas, cryptophthalmos, and anophthalmia/microphthalmia." MOTA variants annotated here are D102G, L1324R, and V2091I. The variants reported in PMC7818766 (p.Y1313X and p.R194X) are not in this entry.
- **Tissue specificity:** The retrieved text has no CC TISSUE SPECIFICITY line. The DR section lists HPA as "Tissue enhanced (epididymis)," and Bgee as "Expressed in smooth muscle tissue and 116 other cell types or tissues."

Sources read (all non-preapproved, so quotes are limited to 125 characters):
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7818766/fullTextXML
- https://medlineplus.gov/genetics/condition/manitoba-oculotrichoanal-syndrome
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20301721&format=json&resultType=core
- https://rest.uniprot.org/uniprotkb/Q5H8C1.txt

Waiting on the GeneReviews mirror fetch; it's the last one.

The verbatim text stopped at character 39884 and the rest was a model summary, so I'll read the next sections directly.

The verbatim text is still missing from about character 79768 to 139884, which covers treatment, surveillance, counseling, and references. I'll read that span.

## FREM1 Autosomal Recessive Disorders (GeneReviews NBK1728, PMID 20301721): mirror report

**Source status.** The primary URL (`.../raw/commit/a3492137.../index.html%3Freport=reader`) returned HTTP 420 and no body. I used your fallback, which returned HTTP 200 as text/plain: https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/books/NBK1728/index.html

This is a non-preapproved mirror of NCBI Bookshelf content, so quotes are kept short. I read most of the chapter verbatim. Two spans were only returned as tool summaries and are marked below: the Surveillance-to-Genetic-Counseling area is verbatim, but the reference list between about characters 119,652 and 139,884 is not, and the PMIDs I took from it are unverified.

**Not in the text I read:** the chapter has no "Surveillance" or "Agents/Circumstances to Avoid" section. I did not find either heading between "Treatment of Manifestations" and "Evaluation of Relatives at Risk," so I can't report them.

### Revision date and authors
- Initial posting July 9, 2008; last update May 9, 2019 (verbatim).
- Authors: Chumei Li, MD, PhD, FRCPC, FCCMG and Anne Slavotinek, MBBS, PhD. Author history lists Albert E Chudley for 2011–2019.
- Revision history: 9 May 2019 comprehensive update; 13 Oct 2011 comprehensive update; 9 Jul 2008 review posted; 16 May 2008 original submission.

### Disorders covered
MOTA syndrome, BNAR syndrome, and FREM1-CAKUT. Verbatim: "FREM1 autosomal recessive disorders include Manitoba oculotrichoanal (MOTA) syndrome, bifid nose with or without anorectal and renal anomalies (BNAR syndrome), and isolated congenital anomalies of kidney and urinary tract (CAKUT)."

### Suggestive findings for MOTA
A FREM1 autosomal recessive disorder "should be suspected" with:
- Widely spaced eyes.
- Aberrant anterior hairline extending to the ipsilateral eye, unilateral or bilateral, often wedge-shaped.
- Ocular abnormalities: ipsilateral upper-eyelid colobomas (a Tessier number 10 cleft), corneopalpebral synechiae, and microphthalmia/anophthalmia and/or cryptophthalmos.
- Absent or interrupted ipsilateral eyebrow.
- Bifid nose, notch at the nasal tip, or broad nose.
- Anal stenosis and/or anteriorly placed anus.
- Omphalocele or umbilical hernia.
- Family history consistent with autosomal recessive inheritance.
- Aboriginal Oji-Cree ancestry.

BNAR suggestive findings: median nose cleft or notch, or wide bulbous nasal tip; anorectal anomalies; renal malformations; eye manifestations typically absent. FREM1-CAKUT: renal malformations such as vesicoureteral reflux or renal hypodysplasia.

### How diagnosis is established
Verbatim: diagnosis "is established in a proband by identification of biallelic pathogenic (or likely pathogenic) variants in FREM1 on molecular genetic testing." Biallelic variants of uncertain significance neither establish nor rule out the diagnosis.

### Molecular testing approach
- Option 1 (phenotype suggests the diagnosis): single-gene testing or a multigene panel. For Oji-Cree ancestry, deletion/duplication analysis may be considered first, then sequence analysis. For other ethnicities, sequence analysis first, then deletion/duplication analysis. The chapter states: "For this disorder a multigene panel that also includes deletion/duplication analysis is recommended."
- Option 2 (diagnosis not considered): comprehensive genomic testing, with exome sequencing most commonly used and genome sequencing also possible. Verbatim: "If exome sequencing is not diagnostic, exome array (when clinically available) may be considered to detect (multi)exon deletions or duplications."

**Table 1, Molecular Genetic Testing Used in FREM1 Autosomal Recessive Disorders (verbatim values):**

| Gene | Method | Proportion of pathogenic variants detectable |
|---|---|---|
| FREM1 | Sequence analysis | "~80%-90%" |
| FREM1 | Gene-targeted deletion/duplication analysis | "7 persons" |

Table footnotes:
- Sequence analysis detects small intragenic deletions/insertions and missense, nonsense, and splice-site variants; "typically, exon or whole-gene deletions/duplications are not detected."
- Sequence-analysis proportion cites Alazami 2009, Slavotinek 2011, and Nathanson 2013.
- Deletion/duplication methods include quantitative PCR, long-range PCR, MLPA, and a gene-targeted microarray.
- Footnote 6: a deletion of exons 8–23 (c.824+627_c.3840-1311del) was found in six individuals of Oji-Cree ancestry (Slavotinek 2011). An upstream deletion in compound heterozygous form was found in one individual with isolated congenital diaphragmatic hernia (Beck 2013).

### Clinical description

**MOTA syndrome (verbatim-based; no count table):**
- Ocular: colobomas, corneopalpebral synechiae, microphthalmia/anophthalmia and/or cryptophthalmos; may be unilateral or bilateral. "Visual impairment may result directly from the ocular malformations or indirectly from exposure keratopathy." Vision is poor with bilateral complete cryptophthalmos and typically intact with milder findings such as upper-eyelid colobomas. Corneal clouding was described in one individual.
- Anal: anal stenosis and/or anteriorly placed anus. No sacral, vertebral, or tethered-cord anomalies reported. No affected individual has had refractory constipation, incontinence, or procedure-related stenosis or fistula.
- Facial: widely spaced eyes, wedge-shaped (sometimes thin-stripe or tongue-shaped) hairline, absent or interrupted ipsilateral eyebrow, broad or notched/bifid nasal tip.
- Omphalocele or umbilical hernia: "approximately one third of affected individuals." Surgery is "usually well tolerated and outcomes are excellent."
- Other: renal pelviectasis, renal dysplasia, hydrometrocolpos and vaginal atresia, cutaneous syndactyly, high forehead, dysplastic ears, maxillary hypoplasia, short philtrum, thin upper lip, relative microstomia.
- Growth and development: "age-appropriate growth and cognition." Development may be influenced by severe eye defects.
- The manifestations "vary even among affected members of the same family."

**BNAR syndrome** (ten individuals from three consanguineous families of Egyptian, Afghani, and Pakistani origin; Al-Gazali 2002, Alazami 2009):
- Broad and/or bifid nose (100%), widely spaced eyes, short thick oral frenula.
- Renal malformations in 6/9 evaluated.
- Anorectal malformations in 2/9 evaluated.
- Airway malformations in 2/8 evaluated.

**FREM1-CAKUT:** bilateral VUR grade III in one individual, and right VUR grade V with right renal hypodysplasia in another (Kohl 2014).

**Other biallelic phenotypes:** isolated congenital diaphragmatic hernia (Beck 2013); one fetus with severe hydrocephalus and shortened limbs (Yang 2017).

### Genotype-phenotype correlations
Verbatim: "Genotype-phenotype correlations have not been possible to date given the rarity of the condition and limited number of pathogenic variants described."

### Prevalence
- Verbatim: "The prevalence of FREM1 autosomal recessive disorders are unknown. To date, the authors are aware of 27 published individuals with MOTA syndrome."
- Oji-Cree Island Lake region, northern Manitoba: incidence "estimated at 2:1,000-6:1,000 births," which "may be an underestimate." All affected individuals identified there are presumed related.

### Nomenclature
- Reference transcript NM_144966.5, protein NP_659403.4.
- Table 7 note: "GeneReviews follows the standard naming conventions of the Human Genome Variation Society." Footnote 1 marks a designation as "does not conform to current naming conventions." By my reading this is the alias "IVS7+631_IVS23-1311 del; del8-23 exon" in the alias column.

### Genetically related (allelic) disorders
- Heterozygous FREM1 variants: nonsyndromic metopic craniosynostosis (OMIM 614485; Vissers 2011). This is out of scope for the chapter.
- Larger 9p22.3 deletions including FREM1 in metopic craniosynostosis (Swinkels 2008). Possible added features: developmental delay, short stature, congenital cardiac defect (e.g., pulmonary stenosis, VSD).

### Differential diagnosis (Table 2, verbatim gene and MOI column)

| Disorder (OMIM PS) | Gene(s) | MOI | Overlap with MOTA/BNAR | Distinguishing features |
|---|---|---|---|---|
| Fraser syndrome (PS219000) | FRAS1, "REM2" (as printed; likely FREM2), GRIP1 | AR | Eye anomalies (anophthalmia/microphthalmia, cryptophthalmos, colobomas, widely spaced eyes); wedge-shaped lateral anterior hairline; bifid nasal tip/notched ala; anal stenosis or imperforate anus | Cognitive impairment; often early mortality |
| Frontonasal dysplasia (PS136760) | ALX1, ALX3, ALX4 | AR | Widely spaced eyes; broad forehead; widow's peak; notched ala to bifid nose | Cranium bifidum; no omphalocele or anorectal abnormalities |
| Craniofrontonasal dysplasia (304110) | EFNB1 | XL | Widely spaced eyes; broad nasal bridge, bifid tip (females, who show greater severity) | Craniosynostosis; cranium bifidum; no omphalocele or anorectal abnormalities |
| Oculoauriculofrontonasal syndrome (601452) | Unknown | Unknown | Upper-eyelid colobomas; widely spaced eyes; notched/bifid nose | Normal intelligence; hemifacial microsomia; ear malformations, preauricular tags; epibulbar dermoids; frontal bone abnormalities |
| FG syndrome type 1 | MED12 | XL | Widely spaced eyes; anteriorly placed anus; anal stenosis (male infant) | Often thumb and vertebral anomalies |
| Townes-Brocks syndrome | SALL1 | AD | Anteriorly placed anus; anal stenosis | Often additional findings |
| VACTERL (192350) | Unknown | Unknown | Anal, renal, limb anomalies | Multiple associated anomalies |
| Donnai-Barrow syndrome | LRP2 | AR | Widely spaced eyes; omphalocele | Agenesis of corpus callosum; sensorineural hearing loss; diaphragmatic hernia |

Also: isolated CAKUT has been associated with more than 20 genes, with AD, AR, or multifactorial inheritance; the genetic etiology in most isolated CAKUT is unknown.

Table 2 cites for FRAS1/FREM2/GRIP1 are Slavotinek & Tifft 2002, McGregor 2003, Vrontou 2003. The FND-related citations are Jones 2006; the CFND citations are Twigg 2004 and Wieland 2004.

### Management

**Evaluations following initial diagnosis (Tables 3–5):**
- MOTA (Table 3): ophthalmologic evaluation for coloboma and/or keratopathy; surgeon referral for omphalocele, umbilical hernia, and/or anal anomalies; ENT evaluation for bifid/notched nose with plastic surgeon referral as needed; consultation with a clinical geneticist and/or genetic counselor.
- BNAR (Table 4): renal imaging and renal functional analysis; surgeon referral; ENT evaluation for bifid or notched nose and airway evaluation; geneticist and/or counselor.
- FREM1-CAKUT (Table 5): genitourinary clinical exam, imaging, and surgical evaluation; geneticist and/or counselor.

**Treatment of manifestations (Table 6, verbatim-based):**
- Upper-eyelid colobomas and synechiae: conservative management with intensive ocular lubrication, or surgical release of synechiae, to avoid exposure keratopathy before surgery.
- Anophthalmia/microphthalmia and cryptophthalmos: may warrant surgery and prosthesis insertion to facilitate development of the ocular region (Seah 2002).
- Visual impairment (e.g., refractive errors): per ophthalmologist.
- Notched ala nasi or bifid nose: rhinoplasty, which may be performed for cosmetic purposes.
- Omphalocele and umbilical hernia: conservative or surgical management. "To date, all persons w/a FREM1 AR disorder managed surgically have tolerated the procedure w/out complications."
- Anal stenosis: serial dilations.
- Anteriorly placed anus: conservative or surgical, decided individually.
- Renal malformations: supportive treatment to preserve renal function and electrolyte balance; surgical correction when indicated; dialysis and transplant may be indicated in renal failure.
- Psychosocial stressors: psychosocial support, which may be indicated for parents and the affected child.

Multidisciplinary team: "clinical geneticist, general surgeon, ophthalmologist, otolaryngologist, plastic surgeon, and social worker."

**Surveillance and agents to avoid:** not present in the text read (see the note at the top).

**Evaluation of relatives at risk:** refer to the Genetic Counseling section (below).

**Therapies under investigation:** the chapter says to search ClinicalTrials.gov and the EU Clinical Trials Register, and "There may not be clinical trials for this disorder." No specific therapies are named.

### Genetic counseling
- Mode of inheritance: autosomal recessive for MOTA, BNAR, and FREM1-CAKUT.
- Parents of a proband: obligate heterozygotes (carriers). Heterozygotes are not affected, and "have not been reported to have FREM1 trigonocephaly."
- Sibs of a proband: "each sib of an affected individual has a 25% chance of being affected, a 50% chance of being heterozygous, and a 25% chance of being unaffected and not a carrier."
- Offspring of a proband: obligate carriers.
- Other family members: "Each sib of the proband's parents is at a 50% risk of being a carrier."
- Carrier testing: "requires prior identification of the FREM1 pathogenic variants in the family."
- Family planning: genetic risk, carrier status, and prenatal or preimplantation testing options are best discussed before pregnancy. Genetic counseling is appropriate for affected young adults, carriers, or those at risk of being carriers.
- DNA banking: consider for probands without a confirmed molecular diagnosis (Huang 2022).
- Prenatal and preimplantation testing: possible once the FREM1 variants are identified in an affected family member.
- Ultrasound at high a priori risk may be diagnostic if omphalocele, cryptophthalmos, anophthalmia/microphthalmia, widely spaced eyes, or a wide nose are seen, though "mild findings may be difficult to detect on prenatal imaging."
- Low a priori risk: consider chromosome analysis and possibly DNA testing for other disorders when omphalocele and craniofacial features are found on fetal ultrasound.

### Molecular genetics
- Gene: FREM1 at 9p22.3; protein "FRAS1-related extracellular matrix protein 1."
- Function (Pavlakis 2011): the FREM1 protein is "a member of the FRAS1/FREM family of extracellular matrix proteins" located in the sublamina densa of epithelial basement membranes during embryogenesis. It forms a ternary complex with FRAS1, FREM2, and FREM3, which "is critical for maintenance of epithelial-mesenchymal cohesion during embryonic development in mammals."
- Vissers 2011: FREM1 variants are predicted to disturb interactions within this complex, although FRAS1 and FREM2 levels are not decreased.
- Mechanism: "All pathogenic variants reported to date in FREM1 are hypothesized to result in loss of function."

**Table 7, Notable FREM1 Pathogenic Variants (NM_144966.5 / NP_659403.4):**
- c.824+627_3840-1311del (alias del8-23 exon; p.385_1327del): common deletion associated with MOTA in Oji-Cree (Slavotinek 2011). This is the Oji-Cree founder deletion.
- c.3971T>G (p.Leu1324Arg): one person with MOTA and features of Fraser syndrome (Mitter 2012).
- c.4629delC (p.Phe1544SerfsTer62): no comment given.
- c.2721delG (p.Val908SerfsTer17), c.1945C>T (p.Arg649Trp), c.4318G>A (p.Gly1440Ser): observed homozygous in persons with BNAR (Alazami 2009).
- c.5334+1G>A / ~86-kb upstream deletion: complex deletion associated with isolated CDH (Beck 2013).
- c.4879G>T (p.Ala1627Ser): observed in persons with CAKUT (Kohl 2014).

Table 7 notes that variants "have been provided by the authors. GeneReviews staff have not independently verified the classification of variants."

### PMIDs

**Verbatim in the text read:**
- 20301721: chapter (citation metadata).
- 19732862: Alazami 2009.
- 11822703: Al-Gazali 2002.
- 23221805: Beck 2013.
- 28111185: Chacon-Camacho 2017.
- 35834113: Huang 2022.
- 24700879: Kohl 2014.
- 12766769: McGregor 2003.
- 23112756: Mitter 2012.
- 23401257: Nathanson 2013.
- 26281895: Nicolaou 2015.
- 12352825: Nouby 2002.

**From the tool summary of the unread reference span (unverified):** Pavlakis 2011 21182980; Richards 2015 25741868; Seah 2002 12021649; Slavotinek 2011 21507892; Slavotinek & Tifft 2002 12205104; Swinkels 2008 18452192; Twigg 2004 15166289; Vissers 2011 21931569; Vrontou 2003 12766770; Wieland 2004 15124102; Yang 2017 28622873.

Several other cited works have no PMID in the text read, so I did not list them.

**Scope note:** This report covers Manitoba oculotrichoanal (MOTA) syndrome, MONDO:0009560 (oculotrichoanal syndrome), OMIM #248450, caused by biallelic loss-of-function variants in **FREM1** (HGNC:23399 (FREM1); OMIM *608944; 9p22.3). Two other conditions come from the same gene: BNAR syndrome, MONDO:0012165 (BNAR syndrome), OMIM 608980, and dominant metopic trigonocephaly 2, OMIM 614485. They are discussed only where they bear on MOTA.

**Retrieval limits:**
- NCBI web pages (PubMed, PMC, Bookshelf) returned CAPTCHA pages to automated fetching.
- Abstracts came from NCBI E-utilities and the Europe PMC REST API.
- OMIM and GeneReviews text came from a public mirror (git.lsit.ucsb.edu). The GeneReviews mirror is the **9 May 2019 revision**, but Europe PMC lists a **2025-05-01 revision** of the same chapter (PMID 20301721) that I could not read. Some GeneReviews details may therefore be out of date.
- Quotes from mirrored or non-open sources are kept short.

---

## 1. Disease information

**Overview.** MOTA is a rare autosomal recessive congenital malformation syndrome. It was first described in First Nations (Oji-Cree / Ojibway-Cree) families of northern Manitoba, Canada. The main features are:
- an aberrant anterior hairline (often a wedge running toward the eye)
- widely spaced eyes
- upper eyelid coloboma, cryptophthalmos and anophthalmia/microphthalmia
- a broad, notched or bifid nasal tip
- anal anomalies
- abdominal wall defects

OMIM summarizes it this way: "Manitoba oculotrichoanal syndrome (MOTA) is a rare condition defined by eyelid colobomas, cryptophthalmos, and anophthalmia/microphthalmia…", and the entry is marked # because MOTA "is caused by homozygous or compound heterozygous mutation in the FREM1 gene (608944) on chromosome 9p22" ([OMIM 248450 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/248450)). KEGG describes it as "characterized by aberrant anterior hairline, upper-eyelid colobomas, hypertelorism, cryptophthalmos, a bifid or notched nose, and anal anomalies" ([KEGG H00686](https://www.kegg.jp/entry/H00686)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0009560 (oculotrichoanal syndrome) | OLS4 |
| OMIM | 248450 | OMIM |
| Orphanet | ORPHA:2717 | Cited by NIH GARD and MedGen-derived sources ([GARD json](https://rarediseases.info.nih.gov/assets/singles/3395.json)); the Orphanet page itself was not opened |
| ICD-11 | LD2F.1Y | KEGG H00686 |
| MeSH | C536022 (supplementary concept) | KEGG H00686 |
| UMLS / MedGen | C1855425 | [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C1855425) |
| ICD-10 | No specific code retrieved | — |
| KEGG | H00686 | — |
| GeneReviews | "FREM1 Autosomal Recessive Disorders", NBK1728, PMID 20301721 | — |

**Synonyms:** MOTA syndrome; Marles syndrome; Marles-Greenberg-Persaud syndrome; Marles Greenberg Persaud syndrome; oculotrichoanal syndrome ([MedlinePlus](https://medlineplus.gov/genetics/condition/manitoba-oculotrichoanal-syndrome); OLS4 MONDO synonyms).

**Evidence base.** All knowledge comes from published case reports and small case series plus aggregated resources (OMIM, GeneReviews, Orphanet, MedlinePlus). There are no EHR cohorts or registries. Published counts:
- Gu et al. 2021: "currently only 27 cases of MOTA syndrome have been reported worldwide" (PMID 33478401).
- Their Discussion separately says "28 reported cases".
- GeneReviews (2019 mirror) also says "the authors are aware of 27 published individuals with MOTA syndrome."

## 2. Etiology

**Causal factors.** MOTA is a genetic disease caused by biallelic (homozygous or compound heterozygous) loss-of-function variants in FREM1.
- Slavotinek et al. 2011, J Med Genet 48:375-82 (PMID 21507892): "MOTA syndrome is caused by mutations in FREM1, a gene previously mutated in bifid nose, renal agenesis, and anorectal malformations (BNAR) syndrome."
- They concluded: "Together, Fraser, BNAR and MOTA syndromes constitute a clinically overlapping group of FRAS-FREM complex diseases."
- GeneReviews: "All pathogenic variants reported to date in FREM1 are hypothesized to result in loss of function."

**Genetic risk factors**
- Biallelic FREM1 pathogenic variants (Section 4).
- A founder intragenic deletion, c.824+627_3840-1311del (exons 8–23, ~60.1 kb), in the Oji-Cree population (GeneReviews Table 7; OMIM 608944.0004).
- Consanguinity and population isolation. Marles et al. 1992 wrote: "The inbred, isolated population and distribution make autosomal recessive inheritance more likely" (PMID 1554017).

**Possible additional locus or regulatory heterogeneity.** Mateo et al. 2012 studied "four probands of Cree ancestry" and found "one 330 Kb segment on chromosome 9p22.3 present in all 4 probands". Sequencing "did not reveal any mutations", and they suggested "the phenotype in these patients is attributable to a variant outside of FREM1" (PMID 22690109).
- *Inference, not tested here:* sequencing alone would not detect the exon 8–23 founder deletion, so some of these unsolved Cree cases may carry it.
- The two Yeung et al. 2009 cousins (Greek/Malaysian ancestry) had no FREM1 mutation, and OMIM states that segregation made a causal role "very unlikely" (PMID 19291776).

**Environmental risk factors:** none known.

**Protective factors (genetic or environmental):** none reported.

**Gene–environment interactions:** none reported.
- There is one indirect, animal-only link. In the nitrofen-induced rat congenital diaphragmatic hernia model, *Frem1* expression is reduced: "Decreased expression of FREM1 in the nitrofen-induced CDH model…" (Takahashi et al. 2016, PMID 26382659).
- This concerns CDH, not MOTA.

## 3. Phenotypes

**Frequencies.** Per-feature percentages for MOTA have not been published as a systematic table. The counts below come from the cited sources. GeneReviews and MedlinePlus give the core list ([MedlinePlus](https://medlineplus.gov/genetics/condition/manitoba-oculotrichoanal-syndrome); GeneReviews PMID 20301721). Onset of all features is congenital, and the malformations themselves do not progress.

| Phenotype | HPO term | Frequency / notes | Source |
|---|---|---|---|
| Widely spaced eyes | HP:0000316 (Hypertelorism) | Core and very common. Li 2007: "the most consistent features were hypertelorism and a broad or notched tip of the nose". MedlinePlus: "People with Manitoba oculotrichoanal syndrome have widely spaced eyes." | PMID 17352387; MedlinePlus |
| Aberrant anterior hairline: wedge-shaped scalp-hair extension toward the ipsilateral eye, uni- or bilateral, sometimes a thin stripe or tongue-shaped | HP:6001507 (Irregular anterior hairline) — closest retrieved term; no exact "wedge" term found | Very common; "usually" present per MedlinePlus | GeneReviews; PMID 1554017 |
| Absent or interrupted ipsilateral eyebrow | No term retrieved | Frequent | GeneReviews; Gu 2021 |
| Upper eyelid coloboma (Tessier no. 10 cleft-like) | HP:0000636 (Upper eyelid coloboma); HP:0000625 (Eyelid coloboma) | Frequent; typically unilateral | PMID 1554017, 19291776 |
| Cryptophthalmos (complete or incomplete) | HP:0001126 (Cryptophthalmos) | Variable | PMID 21507892, 23112756 |
| Anophthalmia / microphthalmia | HP:0000528 (Anophthalmia); HP:0000568 (Microphthalmia) | Variable; often unilateral. In Marles 1992, unilateral clinical anophthalmia was among the eye findings in 6 children | PMID 1554017 |
| Corneopalpebral synechiae; keratinized or opaque cornea | HP:0007957 (Corneal opacity) | Occasional; corneal clouding was reported in one individual | GeneReviews; PMID 23112756 |
| Nasolacrimal duct obstruction | HP:0000579 (Nasolacrimal duct obstruction) | Reported in the original series | PMID 1554017 |
| Broad, notched or bifid nasal tip | HP:0000455 (Broad nasal tip); HP:0000456 (Bifid nasal tip); HP:0011803 (Bifid nose) | Very common ("Most people…" per MedlinePlus). Gu 2021 cites a review in which 5 of 28 cases had "no observable nasal defect" | MedlinePlus; PMID 33478401 |
| Anal stenosis | HP:0002025 (Anal stenosis) | Common | GeneReviews |
| Anteriorly placed anus | HP:0001545 (Anteriorly placed anus) | Common | GeneReviews |
| Omphalocele | HP:0001539 (Omphalocele) | Omphalocele and umbilical hernia together are reported in ~20% (MedlinePlus) or "approximately one third" (GeneReviews 2019 mirror). In Li 2007, omphalocele was present in 3 of 7 patients (OMIM) | PMID 17352387 |
| Umbilical hernia | HP:0001537 (Umbilical hernia) | See above | MedlinePlus |
| Telecanthus (bat mouse) | HP:0000506 (Telecanthus) | Described in Frem1 mutant mice; in humans hypertelorism is the usual descriptor | PMID 21507892 |
| Renal pelviectasis / renal dysplasia (minor; renal agenesis is *not* characteristic) | HP:0000104 (Renal agenesis) applies only to BNAR / the allelic spectrum | Uncommon in MOTA. OMIM: "Renal agenesis was characteristic of BNAR but not MOTA" | OMIM; PMID 21507892 |
| Vaginal atresia / hydrometrocolpos | HP:0000148 (Vaginal atresia) | Rare (Fryns 2001 case) | PMID 11332973 |
| Ablepharon / microblepharon of upper eyelids | HP:0011224 (Ablepharon) | Rare (Fryns 2001) | PMID 11332973 |
| Cutaneous syndactyly, dysplastic ears | No term retrieved | Rare; reported in a patient bridging to Fraser syndrome | PMID 23112756 |
| Normal growth and cognition | — | "Growth and psychomotor development are normal" (GeneReviews abstract, Europe PMC); development may be affected by severe eye defects | PMID 20301721 |

Inheritance term: HP:0000007 (Autosomal recessive inheritance).

**Severity and expressivity.** Severity varies a lot, even within one family (OMIM, MedlinePlus). Mitter et al. 2012 (PMID 23112756) described a 3.5-month-old boy with "bilateral incomplete cryptophthalmos", hypertelorism, broad nasal tip, forehead whorl, low anorectal malformation, dysplastic ears and cutaneous syndactyly, which overlaps with Fraser syndrome.

**Quality-of-life impact.** No EQ-5D, SF-36 or disease-specific QoL data exist. Qualitatively:
- Vision loss is the main functional burden. GeneReviews: "Visual impairment may result directly from the ocular malformations or indirectly from exposure keratopathy". Vision is poor with bilateral complete cryptophthalmos but typically intact with upper eyelid coloboma alone.
- In Gu 2021, the affected eye was reduced "to light perception".
- Facial differences carry a psychosocial burden; GeneReviews lists psychosocial support for parents and children.

## 4. Genetic / molecular information

**Causal gene: FREM1**
- HGNC:23399 (FREM1); OMIM *608944.
- Location: 9p22.3; GRCh38 chr9:14,737,152-14,910,995 (OMIM).
- Alias C9orf154; protein alias QBRICK.
- Reference transcript and protein: NM_144966.5 / NP_659403.4 (GeneReviews).

**Protein (UniProt Q5H8C1, FREM1_HUMAN)**
- 2,179 aa.
- Signal peptide at residues 1–21.
- **12 CSPG repeats** (residues 296–1724), **one Calx-beta domain** (1731–1830) and **a C-type lectin domain** (2060–2174).
- RGD-type cell-attachment sites at 199–201 and 1907–1909.
- Function: "Extracellular matrix protein that plays a role in epidermal differentiation and is required for epidermal adhesion during embryonic development."
- Location: "Secreted, extracellular space, extracellular matrix, basement membrane" ([UniProt Q5H8C1](https://rest.uniprot.org/uniprotkb/Q5H8C1.txt)).

**MOTA pathogenic variants (retrieved)**

| Variant (HGVS on NM_144966.5) | Type | Context | Source |
|---|---|---|---|
| c.824+627_3840-1311del (exons 8–23; ~60.1 kb; p.385_1327del) | Intragenic multi-exon deletion | Oji-Cree founder allele. Homozygous in one Oji-Cree male and two Li 2007 patients. Also found in three sisters, whose second allele was **not resolved**: an exon 31 change (c.5556A>G) was judged non-pathogenic because the same splicing was seen in control fibroblasts. ClinVar RCV000023741 | PMID 21507892; OMIM .0004; GeneReviews fn 6 (six Oji-Cree individuals) |
| c.2097_2100delATTA (4-bp deletion, exon 13) | Frameshift | Homozygous in the Fryns 2001 woman; parents heterozygous. rs769407804 | OMIM .0005 |
| c.3971T>G p.(Leu1324Arg) + c.4629delC p.(Phe1544SerfsTer62) | Missense + frameshift (compound heterozygous) | Newborn with Fraser-like features | PMID 23112756 (Mitter 2012) |
| c.3971T>G p.(Leu1324Arg) + a second missense, OMIM ".0007 VAL209ILE (6271G-A)" | Compound heterozygous missense | Li 2007 patient. OMIM labels .0007 inconsistently; UniProt annotates the MOTA variant as **V2091I**, which matches c.6271G>A. rs281875281 / rs281875282 | OMIM .0006/.0007; UniProt |
| c.305A>G p.(Asp102Gly) + c.2626delG p.(Val876Tyrfs*16) | Missense + frameshift | Mexican patient with unilateral anophthalmia | PMID 28111185 (Chacon-Camacho 2017) |
| Reported as c.3939A>C p.(Tyr1313*) [exon 23, paternal] + "c.580G>A p.(Arg194*)" [exon 5, not in father; mother not tested] | Two nonsense variants | First Chinese case. **Caveat:** as printed, a G>A change cannot produce an arginine-to-stop at codon 194, so the nomenclature needs checking against the source | PMID 33478401 (Gu 2021) |
| Two nonsense variants, a homozygous stop variant and a homozygous splice-site variant (HGVS not in abstract) | LoF | Nathanson 2013: "two nonsense mutations that likely result in complete loss of FREM1 function"; phenotype "more pleiotropic than for MOTA and BNAR syndrome alone" | PMID 23401257 |

**Variant classification.** Variants with ClinVar records are listed under RCV identifiers in OMIM (for example RCV000023741–RCV000023743). The current ACMG classifications were not retrieved.

**Variant classes:** multi-exon deletions, frameshifts, nonsense, splice and missense variants. The mechanism is **loss of function**, all germline. No somatic involvement is known.

**Allele frequency.** gnomAD frequencies were not retrieved. The founder deletion's carrier frequency in Oji-Cree communities has not been published (none found).

**Allelic and related disorders**
- **BNAR (AR).** Alazami et al. 2009 found "homozygous frameshift and missense mutations in FREM1" (p.Val908SerfsTer17, p.Arg649Trp, p.Gly1440Ser) in Egyptian, Afghan and Pakistani families (PMID 19732862).
- **FREM1-CAKUT.** p.Ala1627Ser in vesicoureteral reflux (Kohl 2014, PMID 24700879, via GeneReviews).
- **Isolated congenital diaphragmatic hernia (CDH).** A girl carried a "maternally-inherited ~86 kb FREM1 deletion" and "a paternally-inherited splice site mutation" (Beck 2013, PMID 23221805).
- **Fetal bilateral renal agenesis.** Compound heterozygous c.5622G>A p.(Trp1874*) and c.3274+4A>G (Feng 2026, PMID 40605465).
- **Heterozygous FREM1 variants and metopic craniosynostosis (trigonocephaly 2, AD).** Vissers et al. 2011 reported "Five CNVs involving FREM1, all of which were de novo" (PMID 21931569). This was contested: Dawson et al. 2021 found "heterozygous FREM1 deletions in 18 patients and in 4 phenotypically normal parents" and "no association between heterozygous FREM1 deletions and trigonocephaly" (PMID 33038106). GeneReviews states MOTA carriers "have not been reported to have FREM1 trigonocephaly."

**Modifier genes**
- None identified in humans.
- In mice, *Frem1* interacts genetically with *Gata4* (lung lobulation) and *Slit3* (renal agenesis) (Beck 2013, PMID 23536828).

**Epigenetics:** no data.

**Chromosomal abnormalities.** Larger 9p22.3 deletions that include FREM1 occur in 9p deletion syndrome with metopic craniosynostosis (Swinkels 2008, PMID 18452192, cited by GeneReviews; PMID not independently verified). These are not a cause of MOTA.

**Alternative isoform.** TILRR, a short FREM1 isoform transcribed from an intronic start site, acts as an IL-1R1 co-receptor ([PMC4009816](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4009816/); Kashem 2021, PMID 34360591). No link to MOTA has been shown.

## 5. Environmental information

- **Environmental factors:** not applicable or none known.
- **Lifestyle factors:** not applicable.
- **Infectious agents:** not applicable.
- One aside: a FREM1 SNP (rs1552896) was reported as enriched in HIV-1-resistant women in Nairobi (Kashem 2021 review, PMID 34360591). This is unrelated to MOTA.

## 6. Mechanism / pathophysiology

**Causal chain.** [D] means demonstrated (with the model); [I] means inferred.

1. **Biallelic FREM1 loss-of-function variants** (founder exon 8–23 deletion, frameshift, nonsense, destabilizing missense) **lead to** absent or truncated FREM1 protein in the embryonic extracellular matrix.
   - [D, human genetics: PMID 21507892]
   - [I for protein loss in human tissue; mouse crf11 missense is predicted to reduce FREM1 stability, PMID 23536828]
2. **Loss of FREM1 results in** breakdown of the FRAS1/FREM1/FREM2 ternary complex in the sublamina densa of epithelial basement membranes. Kiyozumi et al. 2006: "Targeted disruption of Qbrick/Frem1 also resulted in diminished expression of Fras1 and Frem2" at the epidermal basement membrane, and the proteins "formed a ternary complex".
   - [D, mouse/in vitro, PMID 16880404]
   - Fras1 and Frem2 come from the epidermis, and Frem1 is mainly dermal (mesenchymal) (OMIM 608944 expression).
3. **Loss of the complex leads to** failed anchoring of the epidermis to the underlying dermis or mesenchyme. The result is **in utero epidermal blisters ("blebs") beneath the lamina densa**. Smyth et al. 2004: "inactivation of the gene results in the formation of in utero epidermal blisters beneath the lamina densa".
   - [D, mouse heb and bat alleles, PMID 15345741]
   - Zebrafish frem1a mutants have similar fin blistering (Carney 2010, PMID 20419147) [D, zebrafish].
4. **Branches:**
   - **4a. Eye.** Blistering and impaired epithelial–mesenchymal cohesion at the developing eyelid and ocular surface **leads to** failed eyelid separation or fusion defects. Outcomes are cryptophthalmos, eyelid colobomas and absent corneal epithelium followed by fibrosis, which causes corneal opacity.
     - [D in mouse: Slavotinek 2011 reported "eyelid colobomas" in mutant mice, and OMIM summarizes histology showing "absence of corneal epithelium leading to fibrosis"]
     - [I in human]
   - **4b. Midface, nose and hairline.** Frem1 is expressed "in the midline of E11.5 mouse embryos" (Alazami 2009, PMID 19732862). Frem1 is regulated by Sonic hedgehog in cranial neural crest mesenchyme and "FREM1 is sufficient to induce cNCC proliferation" (McLaughlin 2023, PMID 36495293).
     - Reduced midline mesenchymal proliferation or fusion **leads to** a bifid or notched nasal tip, hypertelorism, a shortened snout and reduced philtral height (mouse), and Tessier no. 10-type clefting with an aberrant hairline in humans.
     - [D mouse craniofacial phenotypes, PMID 21507892]
     - [I for the link to cNCC proliferation in human]
   - **4c. Anorectal and abdominal wall.** Defective epithelial–mesenchymal interaction during hindgut and body-wall closure **leads to** anal stenosis or an anteriorly placed anus and omphalocele or umbilical hernia.
     - [D mouse: anal prolapse in a small but significant proportion of homozygotes (PMID 21507892) and decreased anogenital distance in males (PMID 23536828)]
     - [I in human]
   - **4d. Kidney (mainly BNAR / mouse).** Loss of the Fraser complex **leads to** impaired basement membrane deposition of nephronectin, the integrin α8β1 ligand. Kiyozumi 2012: "integrin α8β1 binding to basement membranes was significantly impaired in Qbrick-null mice" (PMID 22613833). This **results in** failed ureteric bud–metanephric mesenchyme interaction and renal agenesis.
     - [D mouse]
     - Rarely expressed in human MOTA.
   - **4e. Diaphragm (allelic CDH).** Reduced proliferation in the developing diaphragm. Beck 2013: "Frem1(eyes2) embryos had decreased levels of cell proliferation in their developing diaphragms" (PMID 23221805) [D mouse].
5. **These embryonic structural defects result in** the fixed congenital MOTA phenotype. Later morbidity is secondary: exposure keratopathy, vision loss, and surgical needs.

**Mechanism checklist**
- **Pathways:** Fraser (FRAS/FREM) complex / basement membrane assembly; integrin α8β1–nephronectin signaling (kidney); Sonic hedgehog regulation of *Frem1* in cranial neural crest cells. KEGG maps FREM1 to hsa04518 (Integrin signaling).
- **Cellular processes:** GO:0007160 (cell-matrix adhesion); GO:0002009 (morphogenesis of an epithelium); GO:0061029 (eyelid development in camera-type eye); GO:0001654 (eye development); GO:0060325 (face morphogenesis); GO:0001822 (kidney development).
- **Cellular components:** GO:0005604 (basement membrane); GO:0031012 (extracellular matrix); GO:0005576 (extracellular region).
- **Cell types:** CL:0000312 (keratinocyte) and CL:0000362 (epidermal cell) on the epithelial side; CL:0000057 (fibroblast) and CL:0008019 (mesenchymal cell) on the dermal side, where FREM1 is secreted; CL:0000078 (peridermal cell) in the embryonic surface ectoderm (inferred).
- **Protein dysfunction:** loss of function, with no evidence of dominant-negative or gain-of-function effects. Missense variants may destabilize the protein (mouse crf11, PMID 23536828).
- **Not described:** metabolic, immune, tissue-damage, epigenetic or omics changes (transcriptomic, proteomic, metabolomic, single-cell, spatial, CRISPR screens). The only human tissue-level clue is the corneal epithelial absence and fibrosis seen in mice.

## 7. Anatomical structures affected

**Primary**
- UBERON:0001712 (upper eyelid); UBERON:0001711 (eyelid)
- UBERON:0000970 (eye); UBERON:0000964 (cornea)
- UBERON:0000403 (scalp), anterior hairline
- UBERON:0000004 (nose)
- UBERON:0001456 (face)
- UBERON:0001245 (anus)
- UBERON:0003697 (abdominal wall)

**Secondary or occasional**
- UBERON:0002113 (kidney), mainly the allelic BNAR phenotype
- Vagina (Fryns 2001)

**Tissue level**
- Epithelial basement membrane, specifically the sublamina densa zone.
- UBERON:0008877 (epidermal-dermal junction) is the closest retrieved term.

**Body systems:** visual/ocular, integumentary (hair), craniofacial, gastrointestinal (anorectal), body wall, and occasionally renal/genitourinary.

**Subcellular:** extracellular (GO terms above). No intracellular compartment is primarily involved.

**Lateralization**
- Eye, eyelid and hairline anomalies are characteristically **unilateral and ipsilateral**. Marles 1992 described "unilateral upper eyelid coloboma" (PMID 1554017), and Yeung 2009 described "upper eyelid coloboma with ipsilateral anterior hairline abnormality" (PMID 19291776).
- They can also be bilateral; MedlinePlus says "These abnormalities may affect one or both eyes."

## 8. Temporal development

- **Onset:** congenital (present at birth). Several features can be detected prenatally (Section 13).
- **Progression:** the structural malformations are static. Secondary eye complications (exposure keratopathy) can develop if untreated.
- **Course:** lifelong, but growth, intellect and life expectancy are generally normal with treatment (MedlinePlus).
- **Remission:** not applicable.
- **Critical periods:**
  - Embryonic morphogenesis (eyelid fusion, midface fusion, body-wall closure) is the window when the defects arise. Mouse expression is at E11.5 midline (PMID 19732862); blebbing in bat embryos starts around 13.5 dpc (OMIM 608944).
  - Postnatally, early eye protection and timely surgery are the main opportunities for intervention.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM; GeneReviews).
- **Prevalence:** "estimated to occur in 2 to 6 in 1,000 people in a small isolated Ojibway-Cree community in northern Manitoba" (MedlinePlus). GeneReviews gives incidence in the Island Lake region as "2:1,000-6:1,000 births", which "may be an underestimate". Worldwide prevalence is unknown, with about 27–28 published cases (PMID 33478401).
- **Penetrance:** apparently complete for biallelic LoF. Expressivity is highly variable, including within families.
- **Anticipation and germline mosaicism:** none reported.
- **Founder effect:** the exon 8–23 deletion in Oji-Cree. All affected individuals in the region are presumed related (GeneReviews).
- **Consanguinity:** an important factor (PMID 1554017), though Slavotinek 2011 reported no known consanguinity in one Oji-Cree family.
- **Carrier frequency:** not published.
- **Geography and ancestry of reported cases:**
  - Oji-Cree / Cree / Ojibway (Canada): PMID 1554017, 17352387, 21507892, 22690109
  - Dutch: PMID 17352387
  - Belgian: Fryns 2001, PMID 11332973 — ancestry not stated in the abstract
  - Germany (case of unstated ancestry): PMID 23112756
  - Mexico: PMID 28111185
  - China: PMID 33478401
- **Sex ratio:** no sex predilection. Marles 1992 reported 3 males and 3 females.

## 10. Diagnostics

**Clinical suspicion (GeneReviews suggestive findings):**
- widely spaced eyes
- wedge-shaped anterior hairline toward the ipsilateral eye
- upper eyelid coloboma, corneopalpebral synechiae, anophthalmia/microphthalmia and/or cryptophthalmos
- absent or interrupted eyebrow
- bifid, notched or broad nose
- anal stenosis or anteriorly placed anus
- omphalocele or umbilical hernia
- autosomal recessive family history
- Oji-Cree ancestry

No formal consensus diagnostic criteria exist beyond this.

**Confirming the diagnosis.** GeneReviews: diagnosis "is established in a proband by identification of biallelic pathogenic (or likely pathogenic) variants in FREM1 on molecular genetic testing."

**Testing strategy**
- **Oji-Cree ancestry:** test deletion/duplication first (targeting the exon 8–23 founder deletion), then sequence.
- **Other ancestries:** sequence first, then test deletion/duplication. The chapter recommends "a multigene panel that also includes deletion/duplication analysis."
- **Detection rates:** sequence analysis detects about 80–90% of pathogenic variants. Deletion/duplication analysis has found variants in 7 persons. Methods include qPCR, long-range PCR, MLPA and targeted arrays.
- **Exome or genome sequencing:** useful when MOTA is not suspected. Gu 2021 and Chen 2023 both made the diagnosis by exome sequencing (PMID 33478401, 38097983). If exome sequencing is non-diagnostic, an exome array or CNV calling is needed for multi-exon deletions.
- **Chromosomal microarray:** can detect homozygous FREM1 deletions. Dawson 2021: "Two patients were diagnosed with MOTA and had homozygous FREM1 deletions" (PMID 33038106).
- **Not relevant:** karyotype, FISH, mtDNA and repeat-expansion testing.
- **Unsolved cases:** a negative FREM1 sequencing result does not exclude MOTA (PMID 22690109, 19291776).
- **Imaging and other tests:**
  - ophthalmologic examination
  - renal imaging (ultrasound) to exclude BNAR-type renal anomalies
  - assessment of the abdominal wall and anus
- **Biomarkers and omics diagnostics:** none.

**Differential diagnosis (GeneReviews Table 2)**

| Condition | Gene(s) | Distinguishing features |
|---|---|---|
| Fraser syndrome, MONDO:0009046 (Fraser syndrome) | FRAS1, FREM2, GRIP1 | Fraser adds cognitive impairment, often early mortality, syndactyly, and renal, laryngeal and ear anomalies. MOTA probands are "less severely affected" ([MedGen/GTR summary](https://ncbi.nlm.nih.gov/gtr/conditions/C1855425)). Diagnostic criteria: Slavotinek & Tifft 2002, PMID 12205104 |
| BNAR syndrome | FREM1 | Renal agenesis and anorectal anomalies; eye manifestations typically absent |
| Frontonasal dysplasia | ALX1, ALX3, ALX4 | Cranium bifidum; no omphalocele or anorectal anomalies |
| Craniofrontonasal dysplasia | EFNB1 | X-linked; craniosynostosis |
| Oculoauriculofrontonasal syndrome | Unknown | Hemifacial microsomia, epibulbar dermoids, ear tags |
| FG syndrome 1 | MED12 | Thumb and vertebral anomalies |
| Townes-Brocks syndrome | SALL1 | Additional ear, thumb and renal findings |
| VACTERL association | Unknown | Vertebral, cardiac, tracheo-esophageal and limb anomalies |
| Donnai-Barrow syndrome | LRP2 | Agenesis of the corpus callosum, hearing loss |
| Isolated cryptophthalmos | FREM2 (e.g., p.Arg2167Trp) | PMID 29688405 |

**Screening:** no newborn or population screening exists. Targeted carrier testing is possible once the familial variants are known.

## 11. Outcome / prognosis

- **Survival:** "With appropriate treatment, affected individuals generally have normal growth and development, intelligence, and life expectancy" (MedlinePlus). No formal survival statistics exist.
  - A 2025 report of MOTA diagnosed after neonatal death exists (BMJ Case Rep, PMID 41052809, listed by Europe PMC). Its abstract was not retrieved, and it is the only indication of possible severe or lethal presentations.
- **Morbidity:** mainly visual impairment, ranging from intact vision with an eyelid coloboma alone to blindness with bilateral cryptophthalmos or anophthalmia, plus craniofacial differences.
- **Surgical outcomes:**
  - Anal: GeneReviews reports no refractory constipation, incontinence, or procedure-related stenosis or fistula in affected individuals.
  - Abdominal wall: repair is "usually well tolerated and outcomes are excellent".
- **Complications:** exposure keratopathy, corneal opacity, and psychosocial burden.
- **Prognostic factors:** whether the eye involvement is bilateral and how severe it is (cryptophthalmos or anophthalmia versus coloboma). There are no molecular prognostic biomarkers, and GeneReviews states: "Genotype-phenotype correlations have not been possible to date."
- **QoL instruments:** none reported.

## 12. Treatment

There is no disease-modifying therapy. Management is multidisciplinary: "clinical geneticist, general surgeon, ophthalmologist, otolaryngologist, plastic surgeon, and social worker" (GeneReviews).

**At diagnosis (GeneReviews Table 3):** ophthalmology review; surgical referral for omphalocele, umbilical hernia or anal anomalies; ENT and plastic surgery for the nose; genetics consultation.

**Treatment of manifestations (GeneReviews Table 6; Europe PMC abstract of PMID 20301721)**

| Manifestation | Intervention | NCIT term |
|---|---|---|
| Upper eyelid coloboma / synechiae | Intensive ocular lubrication to prevent exposure keratopathy; surgical release of synechiae; eyelid repair | NCIT:C157852 (Eyelid Reconstruction) |
| Anophthalmia / microphthalmia / cryptophthalmos | Surgery and prosthesis insertion to support orbital development (Seah 2002, cited by GeneReviews) | — (no ocular-prosthesis term retrieved) |
| Visual impairment | Ophthalmologic management | — |
| Bifid or notched nose | Rhinoplasty | NCIT:C18192 (Plastic Surgery) |
| Aberrant hairline / facial cleft | Reconstructive plastic surgery | NCIT:C18192 (Plastic Surgery) |
| Omphalocele / umbilical hernia | Surgical closure or conservative management; "all persons … managed surgically have tolerated the procedure w/out complications" | — |
| Anal stenosis | Serial dilations | — |
| Anteriorly placed anus | Conservative or surgical, decided individually | — |
| Renal malformations (if present) | Supportive renal care; dialysis or transplant if renal failure | — |
| Psychosocial | Support for child and parents | — |

Genetic counseling: NCIT:C15240 (Genetic Counseling). Genetic testing: NCIT:C15709 (Genetic Testing).

- A 2026 paper on eyelid coloboma management in FREM1-related disorder exists (Kryshtalskyj et al., Can J Ophthalmol, PMID 42392200). No abstract was available.
- Chen et al. 2023 reported that 96.2% of patients were satisfied after nasal surgery in a bifid-nose (FREM1) cohort (PMID 38097983). That cohort is BNAR-spectrum, not MOTA.
- **Not applicable or none:** pharmacotherapy, pharmacogenomics, gene therapy, cell therapy, RNA therapies, targeted therapies and immunotherapies. GeneReviews: "There may not be clinical trials for this disorder." No NCT identifiers were found.

## 13. Prevention

- **Primary prevention:** none is available except reproductive options.
- **Genetic counseling:**
  - Parents of a proband are obligate carriers.
  - Each sibling has a "25% chance of being affected, a 50% chance of being heterozygous, and a 25% chance of being unaffected and not a carrier."
  - Offspring of an affected person are obligate carriers.
  - Carrier testing "requires prior identification of the FREM1 pathogenic variants in the family" (GeneReviews).
- **Prenatal testing and PGT:** possible once the familial variants are known. Prenatal ultrasound can show omphalocele, cryptophthalmos, anophthalmia/microphthalmia, hypertelorism or a wide nose, but "mild findings may be difficult to detect on prenatal imaging."
- **Population carrier screening:** no programme was found. In principle, testing for the Oji-Cree founder deletion could be offered in at-risk communities; I found no published programme.
- **Tertiary prevention:** early ocular lubrication and eyelid surgery to prevent exposure keratopathy; timely repair of abdominal wall and anal defects.
- **Not applicable:** vaccines, behavioural interventions, public-health and environmental measures, and prophylactic drugs.

## 14. Other species / natural disease

- No naturally occurring FREM1 disease was identified in OMIA. The searches returned only non-FREM1 eye-defect entries in cattle and dogs ([OMIA 000733](https://omia.org/OMIA000733/)).
- **Orthologs:** mouse *Frem1* (NCBITaxon:10090 (Mus musculus)); zebrafish *frem1a* and *frem1b* (NCBITaxon:7955 (Danio rerio)). Mouse and zebrafish NCBI Gene IDs were not retrieved. Human FREM1 is NCBI Gene 158326 (KEGG HSA:158326).
- **Conservation:**
  - The Fraser complex is conserved across vertebrates. Zebrafish fin-blister mutants include "zebrafish orthologues of FRAS1, FREM1, or FREM2" (PMID 20419147).
  - Sea urchin QBRICK and ECM3 are "necessary for mesenchymal cell migration" (Kiyozumi 2021, PMID 33828019).
  - The TILRR isoform appears in tetrapods but not teleosts ([PMC4009816](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4009816/)).
- **Zoonotic potential:** not applicable.

## 15. Model organisms

**Mouse *Frem1* alleles (MGI lists 6 alleles; [MGI](https://www.informatics.jax.org/marker/phenotypes/MGI:2670972))**

| Allele | Type | Phenotypes | Source |
|---|---|---|---|
| *heb* (head blebs) | Spontaneous, truncating | Sub-lamina densa epidermal blebs, cryptophthalmos | Smyth 2004, PMID 15345741 |
| *bat* | ENU-induced (intron 25), hypomorphic | Embryonic blebbing from about 13.5 dpc. About 20% of adult homozygotes have unilateral renal agenesis (OMIM summary of Smyth 2004). Also anal prolapse, eyelid colobomas, telecanthus, shortened snout and reduced philtral height (PMID 21507892), and metopic or posterior-frontal suture fusion. Vissers 2011: "advanced fusion in all mice homozygous for either of two different Frem1 mutant alleles" (PMID 21931569). Blebbing penetrance depends on strain background (MGI) | — |
| *Frem1*^tm1Ksek^ (Qbrick knockout) | Targeted null | Cryptophthalmos, syndactyly, loss of Fras1 and Frem2 at the basement membrane, impaired nephronectin deposition | PMID 16880404, 22613833 |
| *eyes2* | ENU, truncating (p.Lys826* per PLoS One 2013 summary) | Eye defects, CDH (diaphragmatic sac hernia), renal agenesis; reduced diaphragm cell proliferation | PMID 23221805; Jordan 2018, PMID 29618029 |
| *crf11* | ENU missense c.1687A>T p.(Ile563Phe) | Microphthalmia or cryptophthalmos, renal agenesis, rectal prolapse, "lung lobulation defects and decreased anogenital distance in males"; genetic interaction with *Gata4* and *Slit3* | PMID 23536828 |

**Other models**
- **Zebrafish:** *frem1a* (rafels) mutants have fin blistering, with partial redundancy with *frem1b* (PMID 20419147). They are useful for basement membrane anchorage studies but have no eye or anal phenotype relevant to MOTA.
- **Cranial neural crest cell cultures (mouse):** used to show Shh-dependent *Frem1* regulation and its pro-proliferative effect (PMID 36495293).
- **Induced model:** nitrofen-induced CDH in rats reduces *Frem1* expression (PMID 26382659). It is relevant to CDH, not MOTA.
- **Not described:** iPSC or organoid models for MOTA.

**How well the mouse models match MOTA**
- They reproduce the hallmark features: eyelid coloboma and cryptophthalmos, corneal defects, midface and nasal shortening, telecanthus, and anal anomalies (prolapse) (PMID 21507892).
- **Limitations:**
  - Mice show prominent renal agenesis and CDH, which are not features of MOTA (they fit BNAR or CDH).
  - The hairline wedge has no clear mouse counterpart.
  - Penetrance depends on genetic background.
  - In humans the eye defects are typically unilateral, which mice do not specifically model.
- **Uses:** studying basement membrane adhesion, eyelid and midface morphogenesis, kidney induction (nephronectin–integrin α8β1) and diaphragm development.
- **Resources:** MGI; ZFIN (Carney 2010 record ZDB-PUB-100427-24).

---

### Key references (PMIDs retrieved this session)

**MOTA clinical and genetic reports**
- 1554017 — Marles 1992, original description
- 11332973 — Fryns 2001
- 17352387 — Li 2007
- 19291776 — Yeung 2009
- 21507892 — Slavotinek 2011, FREM1 identified as the MOTA gene
- 22690109 — Mateo 2012
- 23112756 — Mitter 2012
- 23401257 — Nathanson 2013
- 28111185 — Chacon-Camacho 2017
- 33478401 — Gu 2021
- 42392200 — Kryshtalskyj 2026
- 41052809 — BMJ Case Rep 2025 (not read)

**Allelic and related FREM1 disorders**
- 19732862 — Alazami 2009, BNAR
- 21931569 — Vissers 2011, trigonocephaly
- 33038106 — Dawson 2021
- 23221805 — Beck 2013, CDH (Hum Mol Genet)
- 38097983 — Chen 2023
- 40605465 — Feng 2026

**Mechanism and model organisms**
- 15345741 — Smyth 2004
- 16880404 — Kiyozumi 2006
- 22613833 — Kiyozumi 2012
- 15878328 — Kiyozumi 2005
- 23536828 — Beck 2013, mouse (PLoS One)
- 29618029 — Jordan 2018
- 20419147 — Carney 2010
- 36495293 — McLaughlin 2023

**Reviews, resources and other**
- 20301721 — GeneReviews
- 12205104 — Slavotinek & Tifft 2002
- 34360591 — Kashem 2021
- 26382659 — Takahashi 2016

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 41 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 41 |
| On topic | 26 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33478401` *(abstract only)*: "currently only 27 cases of MOTA syndrome have been reported worldwide"
  - closest text in source: "BACKGROUND: Manitoba-oculo-tricho-anal (MOTA) syndrome is a rare syndrome with only 27 cases reported worldwide so far, but none was reported in the population of Eastern Asia"
- `PMID:1554017` *(abstract only)*: "unilateral upper eyelid coloboma"
  - Text part not found as substring: 'unilateral upper eyelid coloboma' (note: only abstract available for PMID:1554017, full text may contain this excerpt)
- `PMID:19291776` *(abstract only)*: "upper eyelid coloboma with ipsilateral anterior hairline abnormality"
  - closest text in source: "The phenotype in our patients is consistent with Manitoba Oculotrichoanal syndrome (MOTA syndrome, OMIM 248450), which comprises a variable spectrum of eyelid malformations ranging from cryptophthalmos to upper eyelid colobomas; aberrant ipsilateral anterior hairline, and anal anomalies"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 48 |
| Terms named correctly | 48 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:20301721` (3 mentions)
- `ORPHA:2717` (1 mention), reported as "Orphanet"
- `HSA:158326` (1 mention)
- `MGI:2670972` (2 mentions)

67 of 72 terms resolved to a current term; the rest could not be looked up either way.