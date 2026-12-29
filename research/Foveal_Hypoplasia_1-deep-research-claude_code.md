---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-07T20:38:06.722308'
end_time: '2026-12-07T20:43:29.793152'
duration_seconds: 323.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Foveal Hypoplasia 1
  mondo_id: MONDO:0007628
  category: Mendelian
  causal_genes: PAX6
  omim_id: OMIM:136520
  synonyms: foveal hypoplasia type 1; PAX6 foveal hypoplasia; foveal hypoplasia caused
    by mutation in PAX6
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
  num_turns: 22
  total_cost_usd: 0.90664264
  session_id: bda0fefc-d7da-4a45-9470-f67c7ec6bfa1
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 102
  retrieval_calls: 95
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 8
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37510387
  relevance_assessed: 20
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 23
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:2253
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Foveal Hypoplasia 1
- **MONDO ID:** MONDO:0007628 (if available)
- **Causal gene(s):** PAX6
- **OMIM:** OMIM:136520
- **Synonyms:** foveal hypoplasia type 1; PAX6 foveal hypoplasia; foveal hypoplasia caused by mutation in PAX6
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Foveal Hypoplasia 1** covering all of the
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

Bash and Write are blocked here, so I'm switching to web search and page fetching for the research.

**Scope:** This report covers **foveal hypoplasia 1 (FVH1)**, MONDO:0007628 (foveal hypoplasia 1), OMIM #136520. The causal gene is **PAX6**, hgnc:8620 (PAX6), on 11p13, inherited as an autosomal dominant trait. I kept the PAX6 hypomorphic/missense spectrum (FVH1) separate from **PAX6 aniridia**, MONDO:0019172 (aniridia). The two are allelic, but MONDO and OMIM treat them as different entities. Wherever an aniridia cohort is used here, it is labelled as such.

**How the sources were retrieved:**
- Shell access to the NCBI E-utilities was blocked, and PMC full text returned a CAPTCHA page.
- Abstracts and metadata came from the Europe PMC REST API through a fetch agent. All quoted text is a short exact excerpt from those abstracts, under 125 characters.
- The OMIM main text came only as an agent summary of a mirror ([git.lsit.ucsb.edu OMIM 136520 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/136520)). Claims from it are marked **[OMIM, summary-level]**.
- Ontology IDs were checked against the EBI OLS4 API in this session.
- Several sections are thin or empty because nothing could be retrieved. Each says so.

---

## 1. Disease information

**Overview.** FVH1 is a congenital, autosomal dominant failure of the foveal pit to form, caused by heterozygous PAX6 variants. It presents with reduced visual acuity and, usually, infantile nystagmus. The iris is normal or only minimally abnormal. In some families it also includes presenile cataract and corneal pannus.

**Supporting sources:**
- OMIM says FVH1 "is caused by heterozygous mutation in the PAX6 gene (607108) on chromosome 11p13" **[OMIM, summary-level, via web search snippet]** ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/136520)).
- The OMIM clinical synopsis lists foveal hypoplasia, presenile cataract, subnormal visual acuity, congenital nystagmus and peripheral corneal pannus **[OMIM, summary-level]**.
- The structural definition of foveal hypoplasia, as given in [MedGen C3805604](https://ncbi.nlm.nih.gov/medgen/C3805604) (structured database), is lack of a foveal depression with continuity of all neurosensory retinal layers over the presumed fovea.

**Identifiers:**

| System | ID | Status |
|---|---|---|
| MONDO | MONDO:0007628 (foveal hypoplasia 1) | OLS4-verified |
| OMIM | #136520 (FVH1) | Retrieved |
| MedGen / UMLS | C3805604 | Retrieved ([MedGen](https://ncbi.nlm.nih.gov/medgen/C3805604)) |
| Parent-type MONDO | MONDO:0034978 (isolated foveal hypoplasia) | OLS4-verified. I did not check its hierarchical relationship to MONDO:0007628. |
| Orphanet | Not verified | NORD and GARD link to an Orphanet "isolated foveal hypoplasia" page, but I could not retrieve the ORPHA code ([NORD](https://rarediseases.org/?p=270522)). ORPHA:2253, "Foveal hypoplasia with anterior segment anomalies", was seen on a [PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2372). It is a separate entity and was not checked. |
| ICD-10/11, MeSH | **Not retrieved** | — |

**Synonyms:** FVH1; foveal hypoplasia, presenile cataract; O'Donnell–Pappas syndrome. The Arizona Hereditary Ocular Diseases database lists these under FVH1 and gives the gene as PAX6 (11p13), autosomal dominant ([disorders.eyes.arizona.edu](https://disorders.eyes.arizona.edu/print/1255)).

**Lump/split flag:** O'Donnell and Pappas (1982) described a dominant syndrome of foveal hypoplasia with presenile cataracts and corneal pannus (PMID 7065945). OMIM files it under #136520. Whether that family carried PAX6 was not shown in anything I retrieved. Treating it as FVH1 is OMIM's lumping decision, not a molecular finding.

**Data source type:** Everything here is aggregated from disease-level resources (OMIM, MedGen, MONDO) and published family case series. No EHR-derived data were found.

## 2. Etiology

**Causal factor.** Heterozygous germline PAX6 variants, mostly missense changes in the paired domain, which act as hypomorphs.

**Primary sources:**
- **Azuma et al. 1996** (Nat Genet 13:141, PMID 8640214, DOI 10.1038/ng0696-141; primary literature, a letter with no abstract). Titled "PAX6 missense mutation in isolated foveal hypoplasia", it reported a missense change segregating in a three-generation Japanese family **[OMIM, summary-level]**.
  - UniProt/Expasy variant pages attribute the Cys-125 and Cys-128 substitutions to this paper ([Expasy VAR_017541](https://web.expasy.org/variant_pages/VAR_017541.html)).
  - **Lead only:** I did not reconcile the exact residue numbering with the original paper.
- **Hanson et al. 1999** (PMID 9931324; primary literature). Paired-domain missense variants were found "in association with atypical phenotypes: ectopia pupillae (displaced pupils) and congenital nystagmus (searching gaze)". The variants "affect amino acids which are highly conserved in all known paired domain proteins".
- **Matsushita et al. 2023** (PMID 37510387; primary literature, human and in vitro). The Introduction describes FVH1 as associated with "hypomorphic mutations of the PAX6 gene".

**Risk factors:** The only established risk factor is a family history consistent with autosomal dominant inheritance, including a parent with mosaicism (§9). No environmental risk factors were found.

**Protective factors and gene–environment interactions:** None found.

## 3. Phenotypes

| Phenotype | HPO (OLS4-verified) | Onset / course | Frequency / notes | Source |
|---|---|---|---|---|
| Foveal hypoplasia | HP:0007750 (Hypoplasia of the fovea) | Congenital, stable | Defining feature. In Matsushita 2023, most FVH1 families had grade 3–4 (severe). Families with p.P20S and p.N365K had grade 1b (mild). | PMID 37510387. Grades come from the agent's reading of Table 1 and are partly summary-level. |
| Nystagmus | HP:0006934 (Congenital nystagmus); HP:0000639 (Nystagmus) | Infantile | Common. Two families had "isolated foveal hypoplasia with nystagmus". | PMID 33024313; PMID 9931324 |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Congenital | Variable. The O'Donnell–Pappas family had "mild foveal hypoplasia (visual acuity, 20/50)". | PMID 7065945 |
| Presenile cataract | HP:0007819 (Presenile cataracts) | Adult | One family described by O'Donnell and Pappas; frequency not established | PMID 7065945 |
| Corneal pannus | No exact HPO term. The nearest OLS hit, HP:0011496 (Corneal neovascularization), is not an exact match. | — | Seen in some families | PMID 7065945; [OMIM, summary-level] |
| Iris hypoplasia / atypical coloboma | No exact HPO term for "iris hypoplasia". The nearest hit is HP:0007676 (Hypoplasia of the iris); HP:0000612 (Iris coloboma) | Congenital | Seen in families at the boundary with aniridia, e.g. "congenital nystagmus, foveal hypoplasia, and iris hypoplasia or atypical coloboma" | PMID 15629294 |
| Ectopia pupillae | HP:0009918 (Ectopia pupillae) | Congenital | Allelic phenotype | PMID 9931324 |
| Peters anomaly, congenital cataract | HP:0000659 (Peters anomaly); HP:0000518 (Cataract) | Congenital | Seen with V54D "in four pedigrees with Peters anomaly, congenital cataract, Axenfeldt anomaly, and/or foveal hypoplasia" | PMID 10441571 |

**Expressivity:** O'Donnell and Pappas wrote "There is variable expressivitly of this trait" (sic; PMID 7065945).

**Quality of life:** No QoL data specific to FVH1 (EQ-5D, SF-36) were found. The effect is low vision from birth with nystagmus, but no studies quantify it for this gene.

## 4. Genetic and molecular information

**Gene:** PAX6, hgnc:8620 (PAX6); OMIM 607108. It is a paired-box/homeobox transcription factor.

**Reported FVH1 variants** (NM_000280.4 unless noted; germline heterozygous):

| Variant | Domain | Study | Source class |
|---|---|---|---|
| c.58C>T p.(Pro20Ser) | Paired domain, N-terminal subdomain | Matsushita 2023, PMID 37510387. Families from Table 1 per the agent. | Primary, human + in vitro |
| c.233T>A p.(Val78Glu) | Paired domain, C-terminal subdomain | Same | Same |
| c.247G>T p.(Val83Phe) | Paired domain, C-terminal subdomain | Same | Same |
| c.383G>A p.(Arg128His) | Paired domain, C-terminal subdomain | Same | Same |
| c.764A>T p.(Gln255Leu) | Homeodomain | Same. The paper's text says c.746A>T, an internal inconsistency. | Same |
| c.1095T>G p.(Asn365Lys) | Proline/serine/threonine-rich domain | Same | Same |
| c.112C>G p.(Arg38Gly); c.214G>C p.(Gly72Arg) | Paired domain | Lima Cunha 2021, PMID 33024313. Variant names are from the agent's paraphrase; the verbatim abstract says "two missense heterozygous variants in the paired domain of PAX6". | Primary |
| p.(Val54Asp), in the exon 5a region | Paired domain (5a insert) | Azuma 1999, PMID 10441571 | Primary |
| IVS4+5G>C | Splice | Vincent 2004, PMID 15629294. "A mutant mRNA lacking exon 4 as the sole defect was evidenced." | Primary |

- **How many variants are known:** Matsushita 2023, citing HGMD 2023.1, gives "approximately 680 different mutations in the PAX6 gene are known to cause aniridia, while only 12 different mutations … are associated with isolated foveal hypoplasia" (PMID 37510387).
- **Functional class:** These are hypomorphic and partial loss-of-function variants, not null alleles (PMID 15629294: "association of variant phenotypes with hypomorphic alleles").
  - Dominant-negative activity was **not directly tested** in Matsushita 2023, according to the agent's reading of the Methods.
- **Not retrieved this session:**
  - ClinVar classifications, gnomAD allele frequencies, and the PAX6 constraint metrics.
  - ClinGen gene–disease validity for PAX6–FVH1 specifically.
- **Modifier genes and epigenetics:** None reported for FVH1.
- **Structural variants:** Derar et al. 2026 (Eur J Hum Genet, PMID 42477408) found likely causal structural variants involving PAX6 in 3 patients with foveal hypoplasia, using long-read sequencing. This is from the agent's paraphrase of the abstract and should be checked.
- **11p13 deletions:** Large 11p13 deletions belong to the aniridia/WAGR spectrum rather than FVH1. That statement is **model inference from background knowledge, not retrieved this session**. It matters for your tumor-predisposition framing (WT1), but not for FVH1, which is caused by point variants.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious factors were found.

## 6. Mechanism and pathophysiology

**Causal chain:**
1. A heterozygous hypomorphic PAX6 variant, usually missense in the paired domain, **leads to** partial loss of PAX6 transcriptional output. It does not abolish the protein as truncating aniridia alleles do (PMID 37510387; PMID 15629294).
2. **Branch A:** paired-domain C-terminal subdomain missense variants (V78E, V83F, R128H) **result in** reduced DNA binding and reduced transactivation. Per the agent's summary of Results, this is in vitro reporter work in PC3 cells.
   **Branch B:** P20S and Q255L keep DNA binding and transactivation. N365K keeps DNA binding but has reduced transactivation by its proline/serine/threonine-rich domain (summary-level).
   The authors' conclusion: "mutations associated with FVH1 underlie a functional divergence between DNA-binding ability and transcriptional activity" (PMID 37510387).
3. Reduced PAX6 activity during retinal development **leads to** failure of foveal specialization.
   - Matsushita's Introduction: "The PAX6(5a) isoform is highly expressed in the fovea, and it is associated with the formation of the fovea by interacting with the canonical PAX6 isoform" (PMID 37510387).
   - Supporting this, V54D in the 5a region "decreased CTS transactivation activity to almost half" (PMID 10441571).
   - **That this step operates in the developing human fovea is inferred from expression data and genotype–phenotype data. It has not been shown experimentally.**
4. Failure of foveal specialization **results in** an absent foveal pit, with inner retinal layers continuous over the presumed fovea. Cone specialization is presumed reduced (inferred; not directly measured in FVH1).
5. Reduced foveal resolution **results in** reduced visual acuity and infantile nystagmus. Structural grade is "the strongest predictor of future VA", shown in a mixed infantile-nystagmus cohort that was not PAX6-specific (PMID 31937464).
6. **Separate branch, lower-dose effect:** more severe or more widespread PAX6 deficiency affects the anterior segment, causing iris hypoplasia, ectopia pupillae, cataract and pannus. This grades into aniridia.
   - In the aniridia cohort of Daruich 2022, "95% of eyes with complete aniridia presenting grade 3 or 4 foveal hypoplasia" (PMID 34942114).
   - The dose–severity continuum is an inference across these papers.

**Population-level support:** A GWAS of foveal pit depth found "Overlap was observed with monogenic FH genes (TYR, OCA2, PAX6, AHR)" (Hunt 2025, PMID 40923693).

**Suggested terms (OLS4-verified):**
- GO: GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific); GO:0060041 (retina development in camera-type eye); GO:0043010 (camera-type eye development); GO:0048592 (eye morphogenesis); GO:0002088 (lens development in camera-type eye), relevant to the cataract branch; GO:0005634 (nucleus).
- CL: CL:0000573 (retinal cone cell); CL:0000740 (retinal ganglion cell); CL:0002672 (retinal progenitor cell).
- Which cell type is primarily involved has not been established for FVH1.

**Molecular profiling** (omics, single-cell, CRISPR screens): none found specific to FVH1.

## 7. Anatomical structures affected

| Level | Structures (OLS4-verified) |
|---|---|
| Primary | UBERON:0001786 (fovea centralis); UBERON:0000053 (macula lutea); UBERON:0000966 (retina) |
| Secondary or variable | UBERON:0000965 (lens of camera-type eye), for cataract; UBERON:0000964 (cornea), for pannus; UBERON:0001769 (iris) |
| Subcellular | GO:0005634 (nucleus). The protein is a transcription factor. In Matsushita 2023 the truncating G65Rfs*5 was mostly cytoplasmic (summary-level). |

**Laterality:** Bilateral in all reported cases. This is implied by the germline mechanism and by the family descriptions; no laterality-specific study was found.

## 8. Temporal development

- **Onset:** Congenital, HP:0003577 (Congenital onset). Nystagmus appears in infancy (PMID 9931324; PMID 33024313).
- **Course:** Foveal structure does not change after development. Presenile cataract may add vision loss in adulthood (PMID 7065945).
- **No natural-history cohort specific to FVH1 was found.**
- **Critical period:** The window for amblyopia and refractive management falls in early childhood. That is general pediatric ophthalmology principle, **not FVH1-specific evidence retrieved here**.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance) (PMID 7065945; [OMIM, summary-level]).
- **Penetrance and mosaicism:** Lima Cunha 2021 reported "clinically unaffected fathers and reduced affected allele fraction" and concluded "paternal postzygotic mosaicism is the cause of inheritance" (PMID 33024313). This matters for recurrence counseling: testing the parents should look for low-level mosaicism.
- **Expressivity:** Variable within families (PMID 7065945; PMID 15629294).
- **Proportion of foveal hypoplasia due to PAX6:** Among 907 molecularly diagnosed patients with foveal hypoplasia, typical FH was due to "albinism (67.5%), followed by PAX6 (21.8%)" (Kuht 2022, PMID 35157951).
  - This PAX6 fraction includes aniridia, not only FVH1.
- **Not found:** prevalence or incidence of FVH1, founder variants, sex ratio, or geographic distribution. EyeWiki notes there is no widely accepted prevalence figure for isolated foveal hypoplasia ([EyeWiki](https://eyewiki.aao.org/Foveal_Hypoplasia)).
- **No anticipation** is expected; this is a non-repeat mechanism (inference).

## 10. Diagnostics

**Imaging:**
- OCT, NCIT:C20828 (Optical Coherence Tomography), is central. It shows continuous inner retinal layers over the fovea, graded on the Leicester scale.
- Structural grading predicts later acuity (PMID 31937464, in a nystagmus cohort).
- OMIM cites Recchia 2002 (PMID 12427081) for OCT diagnosis [OMIM reference list, verbatim].
- I did not retrieve the original Thomas 2011 grading paper. An update is Sukkarieh 2024 (PMID 38662268; title only).

**Genetic testing:**
- PAX6 sequencing with copy-number analysis, within a foveal hypoplasia / nystagmus panel. The panel should include albinism genes (TYR, OCA2), SLC38A8 (FVH2) and AHR (FVH3) ([OMIM, summary-level]; PMID 35157951).
- Structural-variant and long-read testing can resolve some unsolved cases (PMID 42477408, paraphrase).
- Testing for parental mosaicism (PMID 33024313).

**Differential diagnosis:**
- Albinism, the commonest cause (PMID 35157951).
- PAX6 aniridia (MONDO:0019172).
- FVH2/SLC38A8, which is recessive and includes optic nerve decussation defects (OLS4 returned MONDO:0012216 for that syndrome label).
- FVH3/AHR.
- Achromatopsia ("atypical FH", with worse acuity; PMID 35157951).
- O'Donnell and Pappas also listed differentials, but the specific list was not retrieved (PMID 7065945).

**Not available or not applicable:** clinical diagnostic criteria, biomarkers, laboratory tests and newborn screening.

## 11. Outcome and prognosis

- No mortality effect has been reported. Life expectancy is presumably normal (inference; no data retrieved).
- Morbidity is lifelong reduced vision, which ranges from mild (20/50 in PMID 7065945) to severe. Matsushita 2023 associates C-terminal subdomain missense variants with severe foveal hypoplasia and P20S and N365K with milder disease (PMID 37510387).
- Prognostic factor: OCT structural grade (PMID 31937464, not PAX6-specific).
- Complication: presenile cataract (PMID 7065945).
- No QoL or disability data specific to FVH1 were found.

## 12. Treatment

- There is no disease-modifying therapy.
- O'Donnell and Pappas state that cataract surgery is indicated for patients with substantial visual impairment (PMID 7065945, paraphrase). OLS4 returned no exact NCIT term for "cataract extraction".
- Low-vision support and correction of refractive error are standard supportive care but were not retrieved as FVH1-specific evidence. No exact NCIT match was found for "low vision aid".
- **No clinical trials, gene therapy or pharmacogenomics** for FVH1 were found. I did not search ClinicalTrials.gov directly.
- Genetic counseling: NCIT:C15240 (Genetic Counseling).

## 13. Prevention

- Primary prevention is not applicable.
- Reproductive options are cascade testing in families and prenatal or preimplantation testing for a known familial variant. This is general practice; no FVH1-specific guideline was found.
- Recurrence counseling has to allow for parental postzygotic mosaicism (PMID 33024313).
- Tertiary prevention is monitoring for cataract (PMID 7065945).
- No vaccines, prophylaxis or population screening apply.

## 14. Other species and natural disease

- No naturally occurring animal FVH1 was found; OMIA was not searched successfully.
- Among mammals, a fovea is essentially a primate feature (NCBITaxon:9544 (Macaca mulatta)). This is background knowledge and not retrieved this session, so comparative foveal biology in mice is limited.

## 15. Model organisms

- **Mouse, NCBITaxon:10090 (Mus musculus).** Pax6 Small eye (Sey) heterozygotes model aniridia, not FVH1.
  - A 50% reduction in dose causes microphthalmia, and overexpression also causes eye defects ([PMC124365](https://pmc.ncbi.nlm.nih.gov/articles/PMC124365)).
  - Lens development needs a higher Pax6 dose than retina ([Sci Rep 2017](https://link.springer.com/10.1038/s41598-017-00088-w)).
  - Genetic background changes the Sey phenotype ([PMC6335240](https://pmc.ncbi.nlm.nih.gov/articles/PMC6335240)).
  - **Limitation:** mice have no fovea, so the core FVH1 phenotype cannot be reproduced. The pages above came from web search summaries; I did not retrieve their PMIDs or verbatim abstracts.
- **In vitro:** PC3 luciferase-reporter and DNA pull-down assays (Matsushita 2023, PMID 37510387).
- **Not found:** zebrafish (NCBITaxon:7955 (Danio rerio)) or organoid models specific to FVH1 hypomorphic alleles, and human retinal organoids carrying FVH1 variants.

---

### Gaps to close before curation
1. Read the full OMIM #136520 text, allelic variants and the exact Azuma 1996 residue. All OMIM content here is summary-level only.
2. ORPHA code, ICD-10/11 and MeSH for FVH1.
3. ClinVar, gnomAD and ClinGen data for PAX6 FVH1 variants.
4. Original Thomas 2011 OCT grading paper.
5. Verbatim Results from Matsushita 2023 for the per-variant functional data.

### Sources
- [OMIM #136520 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/136520) · [MedGen C3805604](https://ncbi.nlm.nih.gov/medgen/C3805604) · [Arizona HOD](https://disorders.eyes.arizona.edu/print/1255) · [EyeWiki](https://eyewiki.aao.org/Foveal_Hypoplasia) · [NORD](https://rarediseases.org/?p=270522) · [PhenoDis ORPHA 2253](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2372) · [Expasy VAR_017541](https://web.expasy.org/variant_pages/VAR_017541.html)
- [Azuma 1996, Nat Genet](https://www.nature.com/articles/ng0696-141) · [Lima Cunha 2021, PMC7868363](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7868363/) · [Matsushita 2023, PMC10379490](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10379490/) · [Azuma 1999, PubMed 10441571](https://pubmed.ncbi.nlm.nih.gov/10441571/) · [Kuht 2022, PubMed 35157951](https://pubmed.ncbi.nlm.nih.gov/35157951/) · [BMC Ophthalmol 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10408164/)
- Europe PMC REST API records for PMIDs 8640214, 9931324, 10441571, 15629294, 35157951, 7065945, 3427001, 37510387, 33024313, 34942114, 31937464, 40923693, 42477408, 38662268
- [PMC124365](https://pmc.ncbi.nlm.nih.gov/articles/PMC124365) · [PMC6335240](https://pmc.ncbi.nlm.nih.gov/articles/PMC6335240) · [Sci Rep 2017](https://link.springer.com/10.1038/s41598-017-00088-w)
- EBI OLS4 API, for all ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37510387`: "approximately 680 different mutations in the PAX6 gene are known to cause aniridia, while only 12 different mutations … are associated with isolated foveal hypoplasia"
  - closest text in source: "At present, approximately 680 different mutations in the PAX6 gene are known to cause aniridia, while only 12 different mutations of the PAX6 gene are associated with isolated foveal hypoplasia (Human Gene Mutation Database, Professional version 2023.1, https://portal.biobase-international.com/hgmd/pro/star/php, accessed on 1 June 2023)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0019172` (2 mentions) - the report calls it "aniridia", "PAX6 aniridia"; MONDO calls it **aniridia**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0019172` - called "aniridia", "PAX6 aniridia"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:2253` (1 mention)

37 of 38 terms resolved to a current term; the rest could not be looked up either way.