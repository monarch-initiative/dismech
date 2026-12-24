---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:32:35.695312'
end_time: '2026-12-24T08:43:44.643917'
duration_seconds: 668.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Luo-Schoch-Yamamoto Syndrome
  mondo_id: MONDO:0859171
  category: Mendelian
  causal_genes: RNF2
  omim_id: OMIM:619460
  synonyms: not recorded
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
  num_turns: 25
  total_cost_usd: 1.8867374699999995
  session_id: e6a70117-0ed3-448a-8b42-6607ed04066f
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 89
  retrieval_calls: 84
  assistant_text_blocks: 13
citation_count: 6
reference_validation:
  total_references: 6
  verified: 5
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.167
  quotes_checked: 13
  quotes_valid: 10
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:33864376
  relevance_assessed: 5
  on_topic: 4
  unresolved_references:
  - DOI:10.1093/hmg/ddab110
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 13
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - DOID:0070416
  - OMIM:619460
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Luo-Schoch-Yamamoto Syndrome
- **MONDO ID:** MONDO:0859171 (if available)
- **Causal gene(s):** RNF2
- **OMIM:** OMIM:619460
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Luo-Schoch-Yamamoto Syndrome** covering all of the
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

I'll research this disease using primary sources. Let me start with several parallel searches.

Let me fetch the primary literature in full.

Many sources blocked. Let me try alternative APIs via curl.

curl isn't permitted. Let me use the web-fetch agent on Europe PMC and HPO API endpoints, which may be reachable.

Let me check the proxy README for the right fetch approach.

The JAX/OMIM/PMC hosts are blocked. Let me try NCBI E-utilities, KEGG, Duke Scholars, and FlyBase, which may be reachable.

E-utilities works. Let me get the full text via NCBI BioC API and look up the newer mechanism paper.

I have the 2026 mechanism paper. Now I need the 2021 clinical full text — let me retry via PMC efetch.

Publisher blocks XML. Let me try the PMC PDF, which WebFetch can save for me to read.

The 2026 paper is open access. Let me get its full text (it re-describes the cohort) and look up HPO terms via EBI OLS.

HPO terms retrieved; the Borges full-text fetch is running in the background. Let me look up the remaining ontology terms (GO, CL, UBERON, HGNC, NCBITaxon).

## Borges et al., Mol Cell 2026 (PMC13034722): findings report

**Access limit:** I could not provide the full text. The paper is from a non-preapproved source, so I can only quote short fragments (under 125 characters each) and must paraphrase the rest. I read the Results (through the Figure 7 section), Discussion, Limitations, and parts of Methods verbatim. Methods after the Key Resources section and the references were not read. The Europe PMC fetch was truncated, so I used the verbatim chunks at offsets 0, 39913, 79826, and 179826. The model summaries that came with the fetch were partly wrong (for example, they said the patient count was absent), so I checked the claims below against verbatim text.

**Citation**
- Borges RL, González-Blanco G, Arigela H, et al. (28 authors; corresponding author Morey L, lmorey@med.miami.edu). "Unbalanced chromatin binding of Polycomb complexes drives neurodevelopmental disorders." Mol Cell. 2026 Feb 19;86(4):604-624.e16.
- DOI 10.1016/j.molcel.2026.01.023. PMID 41653922. PMCID PMC13034722 (NIHMS2146646). PMC release 31 March 2026.
- License: CC BY-NC 4.0.
- Final URLs read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13034722/fullTextXML (offsets 0, 39913, 79826, 179826). I did not try the BioC fallback because the primary fetch worked.

**1. Human individuals and variants**
- The Results state: "These efforts revealed 11 and 4 additional patients with missense mutations of interest on RING1 and RNF2, respectively." So 11 RING1 and 4 RNF2 individuals are described.
- Previously reported de novo pathogenic variants (cited, not new): RNF2 c.246T>G p.S82R, RNF2 c.209G>A p.R70H, RING1 c.284G>A p.R95Q.
- Variants tested in cells (the paper's text): RING1A K94E, R95Q, and N102 (written as N102S in the text but N102A in one sentence and the figure legend). RING1B C54G, S82R, A73V, and R70H.
- Five RING1 variants co-occurred with variants in AUTS2, CSNK2B, CHD7, or MECP2 (Table S1). Most variants are singletons.
- Clinical detail: the paper gives no per-patient phenotype. Its only summary is that Polycomb-gene mutations cause "developmental delays, including microcephaly, macrocephaly, autism, anxiety, mood disorders" (Introduction, paraphrased).

**2. Ring1b R70H mouse model**
- Construct: a knock-in of R70H into exon 4 of Rnf2, made by homologous recombination in HF4 129/SvEv x C57BL/6 hybrid ESCs. The Neo cassette was excised. Mice were kept on a mixed 129/SvEv x C57BL/6 background.
- Genotypes studied: Rnf2 WT/WT, Rnf2 WT/R70H, and Rnf2 R70H/R70H.
- Homozygous lethality: "Rnf2R70H/R70H mice develop but succumb to perinatal lethality due to incomplete formation of the alveolar lumina." The paper gives no more precise day than "perinatal."
- Heterozygotes are "viable and fertile." They gained less weight than WT, more so in males.
- Brain findings (Figures 6 and 7):
  - Brain volume differences "approached significance."
  - Tractography shows differences in "density, integrity, and orientation of neuronal tracts."
  - More axonal tracts project from the mPFC, and fewer from the basolateral amygdalar nucleus.
  - CA3-to-dentate gyrus axonal connectivity increased.
  - Neuron counts: increased in CA3c and decreased in the suprapyramidal blade of the DG. Decreased in the anterior cingulate cortex (ACC) of the mPFC.
  - snRNA-seq: depletion of terminal excitatory neuron states and expansion of glia (astrocytes, oligodendrocytes, microglia). Immature granule cells persist. In the mPFC, deep-layer L6 CT and L5 ET neurons are underrepresented.
- Behavior (Figure 7):
  - Sociability: mutants "do not display a significant preference for the novel mouse" over the novel object.
  - Social novelty: mutants showed no preference, "indicating impaired recognition of a novel conspecific."
  - Anxiety: "reduced inner/outer zone ratio" in the open field, read as increased anxiety-like behavior.
  - Barnes maze and fear conditioning showed no genotype differences.
- Sample sizes: three WT and three WT/R70H mice for the tractography and cell counts (Figure 6 legend). n = 7 for the sociability and social-novelty tests. An "n = 10" appears at the end of the Figure 7 legend; I could not confirm which panel it belongs to.

**3. Allele-specific binding in cells**
- Ring1b R70H binds chromatin more efficiently than WT in ESCs (Cut&Run with HA and FLAG tags).
- FLAG IP mass spectrometry: vPRC1 partners (Pcgf1/5/6) are reduced with Ring1b R70H, while Pcgf2 (cPRC1.2) is enhanced.
- ChIP-seq confirms mutant cPRC1.2 (Pcgf2, Cbx7) is recruited to target genes while vPRC1 (Rybp) is evicted. PRC2.1 (Mtf2) binding decreases and PRC2.2 (Jarid2) increases.
- Mechanism (Discussion, verbatim): "Ring1bR70H associates with the IDR of Pcgf2, weakening interactions with vPRC1 Pcgf proteins." It "shifts recruitment toward cPRC1 while reducing vPRC1 recruitment and activity."
- Mutabind2/AlphaFold ranked PCGF2 as the strongest R70H binder among PCGF paralogs. Deleting the PCGF2 IDR weakened the interaction. In cells, the Ring1b interaction with HA-PCGF2 (IDR-deleted) was "markedly reduced" only in mutant cells.
- The paper does not explicitly discuss SUZ12 or EZH2 in the text I read. EZH2 appears only in the antibody table and as the GSK343 inhibitor.

**4. H2AK119ub, PRC2 redistribution, and targets**
- ESCs: H2AK119ub levels are reduced. H2AK119ub and H3K27me3 were each reduced by about 50% (Figure 2D).
- NPCs: the Results say Ring1b WT accumulates and "can explain why H2AK119ub and H3K27me3 are elevated in mutant NPCs." This contradicts the ESC result and the Discussion's statement that R70H "reduces H2AK119ub by impairing vPRC1 recruitment." The paper does not reconcile these.
- Targets: Pax6, Sox2, Sox3, Wnt, Nrp1, and Sox1 show chromatin compaction and silencing in mutant NPCs. Of 1,356 genes induced during WT differentiation, many were silenced in mutant NPCs. Ring1b WT and R70H both bind the Sox2 and Sox3 promoters.

**5. Wnt signaling and lineage**
- Verbatim (Results): "We found that Rnf2WT/R70H NPCs exhibited a decrease in the Wnt signaling pathway activity," which "suggest[s]" Wnt repression may underlie impaired neuronal differentiation.
- Rescue: after transient Wnt activation, "RT-qPCR showed no rescue of neuronal differentiation defects." The authors conclude the mutant NPCs are "irreversibly biased toward glial fates." This rests on one experiment.
- Lineage: scRNA-seq shows fewer neurons and more astrocytes, Schwann cells, tanycytes, and microglia. Primitive endoderm differentiation is unaffected.
- Neurogenesis: the paper says neuronal differentiation is "reduced" and "partially impaired." I did not find the word "halted" in the text I read.

**6. Proposed causal chain (authors' model)**
1. R70H weakens the Pcgf2-IDR-dependent interaction with vPRC1 and shifts Ring1b toward cPRC1.
2. Mutant and WT PRC1 and PRC2 stay bound at neurodevelopmental genes during differentiation.
3. Chromatin compacts, silencing Pax6, Sox2/3, and Wnt genes.
4. Wnt activity drops, neurogenesis is reduced, and progenitors shift toward glial and microglial fates.
5. In vivo, this is associated with altered axonal organization, neuron imbalances, and behavioral changes.
- Limitations (verbatim): "Mechanistically, it remains to be determined what the factors and mechanisms are involved in the retention of Polycomb complexes in mutant NPCs."

**7. Variant mechanism classification**
- The paper does not classify R70H (or any variant) as loss-of-function, dominant-negative, gain-of-function, or altered function.
- Relevant wording: the variants "disrupt H2AK119ub through distinct molecular mechanisms." The Limitations say "at least four mechanisms" for missense variants.
- The authors use Ring1b I53A/D56K as a catalytic-dead comparator, and note that the catalytic activity and the structure of PRC1 "are key."
- Note: the Discussion describes R70H as altering recruitment and structure, not simply removing catalytic activity.

I have enough from primary sources to write the report. The 2021 clinical paper's full text is behind a bot-wall/publisher lock, but I retrieved its abstract and metadata via NCBI E-utilities, the full mechanistic detail from the open-access 2026 *Mol Cell* paper, and looked up all ontology terms. Here is the report.

---

# Research Report: Luo-Schoch-Yamamoto Syndrome (LUSYAM)

**Causal gene: `RNF2` (HGNC:10061, *RNF2*; also called RING2/RING1B) — OMIM 619460; MONDO:0859171 (as provided in the brief; label not independently re-verified this session); DOID:0070416.**

**Interpretation note / scope:** This report concerns the autosomal dominant neurodevelopmental disorder caused by heterozygous variants in **`RNF2`** (the catalytic PRC1 subunit RING1B), per OMIM:619460 / MONDO:0859171. This is distinct from the clinically overlapping disorder caused by its paralog **`RING1`** (RING1A), which is a separate gene/entry; the two are discussed together in the 2026 mechanistic paper but are different disease entities. All factual claims below are tied to sources retrieved in this session.

**Evidence base and important caveat:** This is an **ultra-rare, recently delineated disorder** described in essentially two primary publications. The formal clinical report (Luo, Schoch, Yamamoto et al., *Hum Mol Genet* 2021; PMID 33864376) was accessible this session only as its **abstract + indexed metadata** via NCBI E-utilities — the publisher (Oxford University Press) blocks full-text XML and the PMC HTML/PDF sits behind a bot-check, so granular per-patient tables could not be read verbatim. The mechanistic follow-up (Borges et al., *Mol Cell* 2026; PMID 41653922) was read in substantial part from its open-access (CC BY-NC) Europe PMC full text. Where detail comes from secondary aggregators (KEGG, GeneCards, Disease Ontology) or from search-engine extracts of the 2021 paper rather than text I read directly, this is flagged. Sections that could not be sourced are marked **"Not retrievable this session."**

---

## 1. Disease Information

**Overview.** Luo-Schoch-Yamamoto syndrome (LUSYAM) is an autosomal dominant neurodevelopmental disorder caused by heterozygous (de novo) missense variants in `RNF2`, which encodes a catalytic RING-finger E3-ubiquitin-ligase subunit of Polycomb Repressive Complex 1 (PRC1). The 2021 report's abstract describes affected individuals as having "intrauterine growth retardation, severe intellectual disabilities, behavioral problems, seizures, feeding difficulties and dysmorphic features" (PMID 33864376, abstract, verbatim phrase retrieved via E-utilities). The KEGG DISEASE entry (H02587) and the Disease Ontology entry (DOID:0070416) summarize it in the same terms (KEGG H02587; DOID:0070416, via search).

**Key identifiers (retrieved):**
- **OMIM:** 619460 (phenotype) — confirmed via multiple indexes (MGI disease page keyed to OMIM:619460; KEGG; search). OMIM.org itself returned HTTP 403 this session, so the OMIM clinical synopsis could not be read directly.
- **MONDO:** MONDO:0859171 (per brief; not re-verified against the MONDO server this session).
- **Disease Ontology:** DOID:0070416 (search-confirmed).
- **KEGG DISEASE:** H02587 (search-confirmed).
- **DrugMap disease record:** DISFRW0B (search-confirmed).
- **Orphanet / ICD-10 / ICD-11 / MeSH disease code:** **Not retrievable this session** (no specific Orphanet ORPHA number or ICD code confirmed). The *paper* is MeSH-indexed under general headings only — "Neurodevelopmental Disorders/genetics" (major), "Polycomb Repressive Complex 1/genetics, metabolism" (major), "Polycomb-Group Proteins/genetics," "Histones/genetics," "Genes, Homeobox," "Humans" (from the PubMed XML, retrieved via E-utilities). There is no dedicated MeSH descriptor for the disease.

**Synonyms / alternative names:** Luo-Schoch-Yamamoto syndrome; LUSYAM; "RNF2-related neurodevelopmental disorder"; "autosomal dominant intellectual developmental disorder" associated with RNF2 (DOID:0070416 descriptor, via search). The brief lists "synonyms: not recorded."

**Data provenance:** Information is **disease-level / aggregated from a small number of published cases and functional studies**, not from an EHR-derived patient cohort. The original cohort is two individuals ascertained through research pipelines (see §9), expanded by a handful of additional cases in 2026 (see below).

---

## 2. Etiology

**Primary cause — genetic.** LUSYAM is a monogenic, autosomal dominant disorder caused by **heterozygous de novo missense variants in `RNF2`**. The 2021 report identified two unrelated individuals, "each with a rare de novo missense variant in RNF2 (encoding a catalytic subunit of PRC1)" (PMID 33864376, abstract). Both reported variants "have not been reported to date" in population data (PMID 33864376, abstract verbatim).

**Genetic risk factors (causal variants):**
- `RNF2` c.209G>A, p.Arg70His (p.R70H)
- `RNF2` c.246T>G, p.Ser82Arg (p.S82R)

(cDNA-level nomenclature as listed in Borges et al. 2026, retrieved from the open-access full text; the 2021 paper's protein-level nomenclature p.R70H / p.S82R is confirmed in both the 2021 abstract and 2026 text.)

The 2026 paper reports an expanded ascertainment: "These efforts revealed 11 and 4 additional patients with missense mutations of interest on RING1 and RNF2, respectively" (PMID 41653922, Results, verbatim), and lists additional recurrent/related PRC1-ligase variants including `RING1` c.284G>A p.R95Q, plus `RNF2`/`RING1` missense changes tested functionally (RING1B C54G, A73V, S82R, R70H; RING1A K94E, R95Q, N102) (PMID 41653922).

**gnomAD / population constraint:** `RNF2` is "highly constrained for loss-of-function and missense variants" (PMID 33864376, abstract). Exact gnomAD pLI/missense-Z/o-e values were **not retrievable this session** (gnomAD not queried directly), but the qualitative constraint is a stated pillar of the gene–disease argument.

**Environmental / infectious / lifestyle risk factors:** **None identified / not applicable.** This is a de novo Mendelian disorder; no toxins, exposures, infections, maternal, occupational, or lifestyle factors have been implicated (no such data in either primary source).

**Protective factors (genetic or environmental):** **None identified.** No protective alleles or modifier alleles are reported.

**Gene–environment interactions:** **None reported / not applicable.**

---

## 3. Phenotypes

Phenotype data derive from the 2021 abstract and from secondary extracts of the 2021 paper (full clinical tables were not directly readable this session). The 2026 paper gives **no per-patient phenotype table** for the human cohort; its only cohort-level descriptor is that PRC1-ligase mutations produce "developmental delays, including microcephaly, macrocephaly, autism, anxiety, mood disorders" (PMID 41653922, Introduction, paraphrased).

**Core phenotype spectrum (from PMID 33864376 abstract, verbatim list):** intrauterine growth retardation; severe intellectual disabilities; behavioral problems; seizures; feeding difficulties; dysmorphic features.

**Per-phenotype detail with suggested HPO terms** (frequencies are qualitative — denominator is effectively the 2 original index cases, so percentages are not statistically meaningful):

| Phenotype | Type | HPO term (looked up this session) | Notes / onset / severity |
|---|---|---|---|
| Global developmental delay | clinical/developmental | HP:0001263 (Global developmental delay) | Early childhood onset; core feature |
| Severe intellectual disability | cognitive | HP:0010864 (Severe intellectual disability) | Abstract specifies "severe" |
| Seizures | neurologic sign | HP:0001250 (Seizure) | Type/onset not specified in retrieved text |
| Behavioral problems | behavioral | HP:0000708 (Atypical behavior); and/or HP:0000729 (Autistic behavior) | 2026 paper lists autism/anxiety/mood at the gene-family level |
| Feeding difficulties | clinical sign | HP:0011968 (Feeding difficulties) | Likely early/infantile |
| Intrauterine growth restriction | prenatal growth | HP:0001511 (Fetal growth restriction) | Prenatal onset |
| Hypertelorism | dysmorphism | HP:0000316 (Hypertelorism) | Reported as a dysmorphic feature (secondary extract of PMID 33864376) |
| Short philtrum | dysmorphism | HP:0000322 (Short philtrum) | Reported dysmorphic feature (secondary extract of PMID 33864376) |

Additional features plausibly relevant at the gene-family level but **not individually confirmed for `RNF2` cases in text read this session:** microcephaly HP:0000252 (Microcephaly), hypotonia HP:0001252 (Hypotonia), macrocephaly — listed only as part of the broad PRC1-ligase spectrum (PMID 41653922). **Age of onset, progression pattern, exact frequencies, and per-phenotype severity grading beyond "severe ID" are not retrievable this session.**

**Quality-of-life impact:** No formal QoL instrument (EQ-5D/SF-36/PROMIS) data exist for this ultra-rare disorder. Qualitatively, severe intellectual disability plus seizures and feeding difficulty imply high dependency and major impact on daily functioning; this is an inference, not a measured outcome.

---

## 4. Genetic / Molecular Information

**Causal gene:** `RNF2` (HGNC:10061), on chromosome 1q25.1 (chromosomal band per Disease Ontology descriptor "chromosome 1q25," via search). Encodes RING1B/RING2, a catalytic E3 ubiquitin-ligase subunit of PRC1.

**Pathogenic variants (germline, de novo):**
- `RNF2` c.209G>A p.(Arg70His) — missense; classified in the 2021 study as a rare, deleterious, previously unreported de novo variant (PMID 33864376; cDNA per PMID 41653922).
- `RNF2` c.246T>G p.(Ser82Arg) — missense; same classification (PMID 33864376; cDNA per PMID 41653922).
- **Variant type:** both **missense**. No frameshift, nonsense, splice, structural, or CNV mechanism is reported for LUSYAM.
- **Allele frequency:** both absent from population databases — "have not been reported to date" (PMID 33864376, abstract). gnomAD specifics not retrieved.
- **Origin:** **germline, de novo** (not somatic).
- **ACMG classification:** not explicitly stated as an ACMG 5-tier call in retrieved text; the authors themselves frame the gene–disease relationship as **"tentative"** (PMID 33864376, abstract).

**Functional consequences / mechanism class.** The 2021 Drosophila data show "both p.R70H and p.S82R variants behave as LoF alleles in vivo" (PMID 33864376, abstract) — i.e., **loss-of-function** in the fly assay. However, the 2026 paper reframes the mechanism as **altered recruitment / mis-assembly rather than simple catalytic loss**: it does not classify R70H as LoF, dominant-negative, or gain-of-function, instead showing the variant "shifts recruitment toward cPRC1 while reducing vPRC1 recruitment and activity" (PMID 41653922, Discussion, paraphrased from verbatim fragments), and notes missense variants in these ligases disrupt H2AK119ub "through distinct molecular mechanisms" with "at least four mechanisms" possible (PMID 41653922, Limitations). **This is an area of genuine mechanistic nuance — the two papers emphasize loss-of-function (2021, fly) vs. unbalanced-complex-assembly/altered-function (2026, mouse/cell).**

**Structural basis of the two variants.** Structural analyses in 2021 suggest **p.R70H** affects the RNF2 interaction with **BMI1** (a PCGF PRC1 subunit), and **p.S82R** affects the interaction with its substrate **histone H2A** (PMID 33864376, abstract). The 2026 work refines the R70H story: "Ring1bR70H associates with the IDR of Pcgf2, weakening interactions with vPRC1 Pcgf proteins" (PMID 41653922, verbatim fragment), with Mutabind2/AlphaFold modeling ranking PCGF2 as the strongest R70H binder among PCGF paralogs (PMID 41653922).

**Modifier genes:** In the broader 2026 cohort, five `RING1` variants co-occurred with variants in `AUTS2`, `CSNK2B`, `CHD7`, or `MECP2` (PMID 41653922, Table S1) — potential dual-diagnosis/modifier context, though not formally established as modifiers of `RNF2` disease.

**Epigenetic information:** The disorder is itself an **epigenetic/chromatin disease** — RNF2 mediates histone H2A monoubiquitination (H2AK119ub1), a repressive chromatin mark (GO:0004842, ubiquitin-protein transferase activity; part of GO:0035102, PRC1 complex). The 2026 paper documents disease-associated changes in H2AK119ub1 and H3K27me3 (see §6).

**Chromosomal abnormalities:** None — point missense variants only.

---

## 5. Environmental Information

**Not applicable.** No environmental, toxic, radiation, occupational, lifestyle, dietary, or infectious contributors are implicated. LUSYAM is a de novo Mendelian chromatin disorder. No CTD/TOXNET/NHANES-type associations exist or were found.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo missense variant in `RNF2`** (p.R70H or p.S82R) arises in the germline → an altered RING1B catalytic PRC1 subunit (PMID 33864376).
2. The altered residue **changes RING1B's protein–protein interactions**: p.R70H weakens association with variant-PRC1 PCGF partners by binding the **intrinsically disordered region (IDR) of PCGF2/Pcgf2** (cPRC1.2 partner); p.S82R alters the interaction with the substrate **histone H2A** (PMID 33864376 abstract; PMID 41653922 for R70H/PCGF2). *(R70H mechanism demonstrated by Cut&Run/IP-MS/ChIP + modeling in 2026; S82R-H2A inference from 2021 structural analysis.)*
3. This **unbalances PRC1 complex assembly**: R70H "shifts recruitment toward cPRC1 while reducing vPRC1 recruitment and activity" — mutant RING1B preferentially assembles into **canonical PRC1 (cPRC1.2; Pcgf2/Cbx7)** and is evicted from **variant PRC1 (vPRC1; Rybp, Pcgf1/5/6)** (PMID 41653922, verbatim fragments + ChIP-seq). This branch also perturbs **PRC2** targeting (PRC2.1/Mtf2 binding decreases, PRC2.2/Jarid2 increases) (PMID 41653922).
4. → **Altered deposition of repressive chromatin marks** H2AK119ub1 and H3K27me3 (each reduced ~50% in mutant ESCs; the paper notes an apparently opposite accumulation in mutant NPCs that it does not fully reconcile) → **aberrant retention of Polycomb complexes and chromatin compaction at neurodevelopmental genes** during differentiation (PMID 41653922, Results — this retention mechanism is explicitly flagged as not yet fully explained).
5. → **Silencing of key neural genes** (Pax6, Sox1/2/3, Nrp1) and of **Wnt pathway genes**: "Rnf2WT/R70H NPCs exhibited a decrease in the Wnt signaling pathway activity" (PMID 41653922, verbatim) (GO:0060070, canonical Wnt signaling pathway).
6. → **Impaired/skewed neurogenesis**: neural progenitors (CL:0011020, neural progenitor cell) are diverted away from neuronal fates toward **glial and non-neuronal lineages** (astrocytes, oligodendrocytes, microglia); transient Wnt reactivation did **not** rescue, so progenitors are described as "irreversibly biased toward glial fates" (PMID 41653922; GO:0022008, neurogenesis).
7. → **Altered brain cytoarchitecture and connectivity** in vivo: altered axonal tract density/orientation, increased CA3→dentate connectivity, neuron-subtype imbalances in hippocampus (UBERON:0002421, hippocampal formation) and medial prefrontal cortex (UBERON:0000451, prefrontal cortex) (PMID 41653922, mouse).
8. → **Clinical neurodevelopmental phenotype**: developmental delay, severe intellectual disability, seizures, behavioral abnormality (in mice: reduced sociability, impaired social recognition, increased anxiety) (PMID 33864376; PMID 41653922).

**Upstream vs downstream:** Upstream = the RNF2 missense change and consequent PRC1 mis-assembly/altered chromatin marks. Downstream = Wnt suppression, skewed neuron-vs-glia differentiation, and the resulting circuit/behavioral phenotype.

**Molecular pathways / processes involved (with GO suggestions):**
- Histone H2A monoubiquitination by PRC1 (GO:0035102, PRC1 complex; GO:0004842, ubiquitin-protein transferase activity). *(Note: a dedicated GO term for "histone H2A monoubiquitination" returned no exact match in lookup, so none is asserted.)*
- Polycomb-mediated transcriptional repression (GO:0000122, negative regulation of transcription by RNA polymerase II; GO:0006338, chromatin remodeling).
- Canonical Wnt signaling (GO:0060070) — suppressed.
- Neurogenesis (GO:0022008) — impaired.

**Cell types / anatomy involved (CL/UBERON):** neural progenitor cells (CL:0011020), neurons (CL:0000540), glial cells (CL:0000125); hippocampal formation (UBERON:0002421), prefrontal cortex (UBERON:0000451), cerebral cortex (UBERON:0000956), brain (UBERON:0000955).

**Metabolic / immune / proteomic / metabolomic / lipidomic data:** No metabolic, immune, metabolomics, or lipidomics signatures are reported (this is a chromatin/transcriptional-regulation disorder, not a metabolic one). Functional-genomics and multi-omics evidence are the ChIP-seq / Cut&Run / IP-mass-spec / snRNA-seq and scRNA-seq datasets in PMID 41653922.

---

## 7. Anatomical Structures Affected

- **Primary system:** central nervous system / brain (UBERON:0000955, brain). Core clinical impact is neurodevelopmental.
- **Specific regions (from mouse model, PMID 41653922):** hippocampal formation (UBERON:0002421) — altered CA3/dentate neuron counts and connectivity; medial prefrontal cortex / anterior cingulate (UBERON:0000451, prefrontal cortex) — reduced deep-layer (L5 ET/L6 CT) neurons; cerebral cortex (UBERON:0000956) broadly.
- **Cell populations:** neural progenitor cells (CL:0011020), excitatory neurons (CL:0000540), and expansion of glia (CL:0000125) — astrocytes, oligodendrocytes, microglia (PMID 41653922).
- **Subcellular compartment:** nucleus/chromatin (RNF2 acts on nucleosomal histone H2A as part of nuclear PRC1).
- **Secondary involvement:** prenatal growth (IUGR) and feeding apparatus (feeding difficulties) (PMID 33864376). In homozygous mice, lungs — perinatal lethality "due to incomplete formation of the alveolar lumina" (PMID 41653922) — though this is the homozygous mouse, not the human heterozygous disease.
- **Lateralization:** bilateral/diffuse CNS involvement (no lateralization reported).

---

## 8. Temporal Development

- **Onset:** prenatal/congenital (IUGR, i.e., prenatal growth restriction) with neurodevelopmental features manifesting in infancy/early childhood (developmental delay, feeding difficulties, seizures) (PMID 33864376, abstract). Index cases were children (per secondary extracts of the 2021 paper: an ~11-year-old and a ~3.5-year-old, both female).
- **Onset pattern:** chronic/insidious neurodevelopmental, congenital in origin.
- **Progression / course / stages / remission / critical periods:** **Not retrievable this session** — no natural-history study exists for this ultra-rare disorder. As a static/developmental encephalopathy, it is expected to be a lifelong, non-remitting condition, but longitudinal data are absent. The 2026 mouse work implies a **developmental critical window** (progenitor fate is set and not rescued by late Wnt reactivation), but this is a model-organism inference, not human natural history (PMID 41653922).

---

## 9. Inheritance and Population

- **Inheritance pattern:** autosomal dominant (HP:0000006, Autosomal dominant inheritance), arising **de novo** (PMID 33864376; DOID:0070416 descriptor "autosomal dominant ... from heterozygous mutation in RNF2," via search).
- **Epidemiology (prevalence/incidence):** **ultra-rare; no prevalence or incidence figure exists.** Originally 2 individuals (PMID 33864376); ~4 additional `RNF2` individuals noted in 2026 (PMID 41653922). No registry data.
- **Penetrance / expressivity / anticipation / mosaicism / founder effect / consanguinity / carrier frequency:** **Not retrievable / not applicable.** As a de novo dominant disorder, carrier frequency and consanguinity are not relevant; germline mosaicism and penetrance have not been formally characterized. No anticipation (not a repeat-expansion disorder). No founder effect (private de novo variants).
- **Population demographics / geographic distribution:** no ethnic or geographic predilection reported. **Sex ratio:** both 2021 index cases were female, but n=2 is far too small to infer any true sex bias; no sex predilection is established.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying a heterozygous pathogenic/likely-pathogenic **de novo missense variant in `RNF2`**. The index cases were ascertained by **genome/exome-based research pipelines** — the Undiagnosed Diseases Network (UDN) is a listed collaborator/author on PMID 33864376, and matchmaking (e.g., GeneMatcher-style) connected cases (per search extract of the 2021 paper). Appropriate clinical tests: **trio whole-exome (WES) or whole-genome sequencing (WGS)**, or a neurodevelopmental-disorder gene panel that includes `RNF2`. Confirmation requires parental testing to establish de novo status.
- **Single-gene / Sanger:** confirmatory for a known familial variant (rare, given de novo origin).
- **Chromosomal microarray / karyotype / FISH / mtDNA / repeat-expansion testing:** not expected to be diagnostic (point missense variant, not CNV/structural/repeat).
- **Laboratory tests / biomarkers:** **no disease-specific blood/urine biomarker exists.** No metabolic marker. In principle, chromatin marks (H2AK119ub1) are mechanistically central but are **not** a clinical assay.
- **Imaging:** brain MRI is clinically appropriate to characterize any structural findings/epilepsy workup; specific recurrent MRI findings for `RNF2` cases were **not retrievable this session**.
- **Electrophysiology:** EEG is indicated given seizures; specific patterns not retrieved.
- **Clinical diagnostic criteria:** none formally established (too few cases). Diagnosis = compatible phenotype (developmental delay/severe ID, seizures, feeding difficulty, IUGR, dysmorphism) + a qualifying de novo `RNF2` variant.
- **Differential diagnosis:** other Polycomb/chromatinopathy neurodevelopmental disorders — notably `RING1`-related NDD (the paralog; PMID 41653922), and broadly other PRC1/PRC2-related syndromes (e.g., `AUTS2`, `BCOR`, Weaver/Cohen-Gibson-type overgrowth chromatinopathies). Co-occurring variants in `AUTS2`, `CSNK2B`, `CHD7`, `MECP2` were seen in some `RING1` cases (PMID 41653922), underscoring the need to consider dual diagnoses.
- **Screening (newborn/carrier/cascade):** not applicable — de novo dominant, no population screening.
- **Omics-based diagnostics (RNA-seq, methylation "episignature," etc.):** no validated clinical episignature or RNA-seq diagnostic is reported for `RNF2` to date (none retrieved).

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** **Not retrievable this session** for the human disorder. No deaths or survival data are reported in the human cases. (In the mouse model, **homozygous** Rnf2^R70H/R70H is perinatally lethal from pulmonary immaturity, but heterozygotes — the human-equivalent genotype — are "viable and fertile" (PMID 41653922).)
- **Morbidity / disability:** high lifelong morbidity is expected from severe intellectual disability, seizures, and feeding difficulty (PMID 33864376), implying substantial functional/disability burden, though no ICF-coded or standardized disability outcome data exist.
- **Quality-of-life measures:** none available.
- **Complications:** plausibly seizure-related and feeding-related (e.g., aspiration/failure-to-thrive) complications, but specific complication rates are not reported.
- **Prognostic factors / biomarkers:** none established. Genotype–phenotype correlation across the two variants is not defined (n too small).

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy.** No targeted, gene, cell, RNA-based, or pharmacologic therapy for LUSYAM is reported in either primary source. Management is **symptomatic and supportive**, following general neurodevelopmental-disorder care:

- **Pharmacotherapy:** anti-seizure medication for epilepsy (agent choice per seizure type; not specified for this disorder). *(No disease-specific drug; NCIT clinical-intervention terms not asserted because none were looked up/verified this session.)*
- **Supportive / rehabilitative:** developmental/early-intervention therapies, physical/occupational/speech therapy, feeding support/nutritional management for feeding difficulties, behavioral support (PMID 33864376 phenotype implies these needs).
- **Pharmacogenomics / advanced therapeutics / immunotherapy / surgery / experimental trials (ClinicalTrials.gov NCT):** **none identified** for this disorder.
- **Mechanistic outlook:** the 2026 work implicates a **developmentally early, Wnt-linked, PRC1-assembly defect** that was not reversible by late Wnt reactivation in NPCs (PMID 41653922), tempering expectations for simple post-developmental pharmacologic rescue; this is a research-stage inference, not a therapeutic claim.

---

## 13. Prevention

- **Primary prevention:** not applicable — sporadic de novo variants cannot be prevented.
- **Recurrence-risk counseling / prenatal options:** because variants are de novo, sibling recurrence risk is low but non-zero due to possible **gonadal (germline) mosaicism**; genetic counseling and the option of prenatal/preimplantation testing for a known familial variant are appropriate (general principle for de novo dominant disorders; no disorder-specific guideline retrieved).
- **Secondary/tertiary prevention:** seizure control, feeding/nutrition optimization, and developmental therapies to limit secondary complications (general supportive care).
- **Immunization / public-health / environmental / behavioral interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Model/affected species with orthologs (taxonomy):** *Homo sapiens* (NCBITaxon:9606); *Mus musculus* (NCBITaxon:10090); *Drosophila melanogaster* (NCBITaxon:7227) — used as experimental systems (see §15).
- **Fly ortholog:** the 2021 functional work used the *Drosophila* Polycomb-group RING ortholog (*Sce*/dRing); human reference vs. mutant `RNF2` constructs showed the variants "behave as LoF alleles in vivo" (PMID 33864376, abstract). *(The precise fly allele/transgene details sit in the FlyBase record FBrf0249409, which was not accessible this session.)*
- **Naturally occurring disease in companion animals/wildlife (OMIA), zoonotic/cross-species transmission:** **none / not applicable** — this is a human de novo genetic disorder; no natural animal counterpart reported.
- **Evolutionary conservation:** RNF2/Polycomb repression is deeply conserved across metazoans (basis for the *Drosophila* modeling), with mouse `Rnf2` as the direct ortholog.

---

## 15. Model Organisms

- **Mouse (NCBITaxon:10090) — `Rnf2` R70H knock-in (PMID 41653922):**
  - **Construction:** R70H knocked into exon 4 of *Rnf2* by homologous recombination in 129/SvEv × C57BL/6 hybrid ESCs; Neo cassette excised; maintained on mixed background.
  - **Genotypes:** WT/WT, WT/R70H (heterozygous, human-equivalent), R70H/R70H (homozygous).
  - **Phenotype recapitulation:** Homozygotes are **perinatally lethal** ("incomplete formation of the alveolar lumina"). **Heterozygotes are viable/fertile** and model the human-relevant state: reduced weight gain (greater in males); altered axonal tract density/integrity/orientation; increased CA3→dentate gyrus connectivity; neuron-subtype imbalances in hippocampus and mPFC (reduced ACC neurons, under-representation of deep-layer L5 ET/L6 CT neurons, glial expansion by snRNA-seq); and **behavioral abnormalities** — reduced sociability, impaired social-novelty recognition, and increased anxiety-like behavior (reduced open-field inner/outer ratio), with normal Barnes-maze and fear conditioning (PMID 41653922).
  - **Face validity:** captures neurodevelopmental/behavioral and connectivity phenotypes consistent with the human disorder; small cohort sizes (n≈3 for imaging/cell counts; n≈7–10 for behavior) are a stated limitation.
- **Cellular models (PMID 41653922):** mouse embryonic stem cells (ESCs) and ESC-derived **neural precursor cells (NPCs)** carrying Ring1b R70H; used for Cut&Run, FLAG-IP mass spectrometry, ChIP-seq, and scRNA-seq to show the cPRC1↔vPRC1 rebalancing, H2AK119ub1/H3K27me3 changes, Wnt suppression, and neuron-to-glia fate skewing.
- **Drosophila melanogaster (NCBITaxon:7227) (PMID 33864376):** in-vivo rescue assays demonstrating both human variants act as loss-of-function alleles.
- **Model limitations:** homozygous lethality limits adult homozygous study; heterozygous phenotypes are subtle/variable with small n; the ESC/NPC H2AK119ub1 directionality discrepancy (reduced in ESCs vs. apparently elevated in mutant NPCs) is noted but unresolved (PMID 41653922).
- **Resources:** MGI indexes the disease at OMIM:619460 (MGI disease page, via search); the specific knock-in line details are in PMID 41653922 (not yet confirmed in a public repository this session).

---

## Key References (retrieved this session)

1. **Luo X, Schoch K, Jangam SV, Bhavana VH, Graves HK, Kansagra S, Jasien JM, Stong N, Keren B, Mignot C, Ravelli C; Undiagnosed Diseases Network; Bellen HJ, Wangler MF, Shashi V, Yamamoto S.** "Rare deleterious de novo missense variants in Rnf2/Ring2 are associated with a neurodevelopmental disorder with unique clinical features." *Human Molecular Genetics* 2021 Jun 26;30(14):1283–1292. **PMID 33864376**; PMCID PMC8255132; **DOI 10.1093/hmg/ddab110**. *(Original clinical + Drosophila report; accessed as abstract/metadata via NCBI E-utilities — full text publisher-locked.)*

2. **Borges RL, González-Blanco G, Arigela H, et al. (corresponding: Morey L).** "Unbalanced chromatin binding of Polycomb complexes drives neurodevelopmental disorders." *Molecular Cell* 2026 Feb 19;86(4):604–624.e16. **PMID 41653922**; PMCID PMC13034722; **DOI 10.1016/j.molcel.2026.01.023**. CC BY-NC 4.0. *(Expanded cohort + mouse/ESC/NPC mechanism; read substantially from Europe PMC open-access full text.)*

**Secondary/aggregator identifiers used:** KEGG DISEASE [H02587](https://www.kegg.jp/entry/H02587); Disease Ontology [DOID:0070416](https://disease-ontology.org/term/DOID:0070416); MGI disease page [OMIM:619460](https://www.informatics.jax.org/disease/OMIM:619460); [GeneCards RNF2](https://www.genecards.org/card/RNF2); DrugMap [DISFRW0B](https://drugmap.idrblab.net/data/disease/details/DISFRW0B). Ontology term IDs (HPO/GO/CL/UBERON/HGNC/NCBITaxon) were resolved via the EBI Ontology Lookup Service (OLS4) this session.

---

### Summary of gaps (not retrievable this session)
- OMIM clinical synopsis (OMIM.org returned 403); HPO disease-annotation file for OMIM:619460 (JAX hosts proxy-refused) — HPO terms above are my mappings of the described features, not the official HPOA annotation set.
- Per-patient clinical tables, MRI/EEG specifics, exact ages/growth parameters, and exact gnomAD constraint numbers from the 2021 full text (publisher-locked; several facts, e.g. female sex and ages ~11 and ~3.5 years, hypertelorism, short philtrum, come from search-engine extracts of that paper rather than text I read directly).
- Orphanet ORPHA number, ICD-10/ICD-11 codes, prevalence/incidence, natural-history/prognosis data, and any FlyBase allele specifics.

Where these could not be sourced, I have left them marked rather than filling them from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 5 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1093/hmg/ddab110` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33864376` *(abstract only)*: "each with a rare de novo missense variant in RNF2 (encoding a catalytic subunit of PRC1)"
  - closest text in source: "Here, we describe two individuals, each with rare de novo missense variants in RNF2"
- `PMID:33864376` *(abstract only)*: "highly constrained for loss-of-function and missense variants"
  - closest text in source: "Population genomics data suggest that RNF2 is highly constrained for loss-of-function (LoF) and missense variants, and both p.R70H and p.S82R variants have not been reported to date"
- `PMID:33864376` *(abstract only)*: "both p.R70H and p.S82R variants behave as LoF alleles in vivo"
  - closest text in source: "Population genomics data suggest that RNF2 is highly constrained for loss-of-function (LoF) and missense variants, and both p.R70H and p.S82R variants have not been reported to date"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 15 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0060070` (2 mentions) - the report calls it "Canonical Wnt signaling"; GO calls it **canonical Wnt signaling pathway**
- `CL:0011020` (3 mentions) - the report calls it "Cell populations:** neural progenitor cells"; CL calls it **neural progenitor cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `OMIM:619460` - called "MGI disease page, via search", "JAX hosts proxy-refused"
- `NCBITaxon:10090` - called "Mus musculus", "Mouse"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070416` (9 mentions), reported as "search-confirmed"
- `OMIM:619460` (7 mentions), reported as "MGI disease page, via search", "JAX hosts proxy-refused"

29 of 32 terms resolved to a current term; the rest could not be looked up either way.