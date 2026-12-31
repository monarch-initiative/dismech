---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-31T19:17:42.502168'
end_time: '2026-12-31T19:25:54.018707'
duration_seconds: 491.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Lymphatic Malformation 11
  mondo_id: MONDO:0030316
  category: Mendelian
  causal_genes: TIE1
  omim_id: OMIM:619401
  synonyms: LMPHM11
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
  - claude-opus-5-6
  web_search_requests: 7
  num_turns: 29
  total_cost_usd: 1.8705294849999994
  session_id: 5d82b4aa-3633-4b82-9666-c815953fd46a
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 212
  retrieval_calls: 208
  assistant_text_blocks: 2
citation_count: 42
reference_validation:
  total_references: 32
  verified: 26
  not_found: 6
  unverifiable: 0
  confabulation_rate: 0.188
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:38820174
  relevance_assessed: 26
  on_topic: 9
  unresolved_references:
  - PMID:24764452
  - DOI:10.1172/jci155478
  - DOI:10.1161/atvbaha.113.302923
  - DOI:10.1161/atvbaha.121.316692
  - DOI:10.1172/jci.insight.123775
  - DOI:10.1161/atvbaha.109.196618
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 46
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 41
  not_configured: 1
  not_configured_terms:
  - MGI:99906
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lymphatic Malformation 11
- **MONDO ID:** MONDO:0030316 (if available)
- **Causal gene(s):** TIE1
- **OMIM:** OMIM:619401
- **Synonyms:** LMPHM11
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lymphatic Malformation 11** covering all of the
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

Shell network access isn't permitted here, so I'll read pages through the fetch tool instead.

# Lymphatic Malformation 11 (LMPHM11; MONDO:0030316; OMIM 619401): research report

**Scope.** This report covers the autosomal dominant primary lymphedema caused by heterozygous variants in **TIE1** (HGNC:11809 (TIE1)), an endothelial receptor tyrosine kinase gene at 1p34.2. The TIE1 assignment is confirmed by [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5543614) and [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0030316).

**Bottom line**
- The human evidence is thin: six index patients in two cohorts, plus one unresolved report of biallelic variants.
- Three variants have functional support (PMID:38820174). The three that founded the OMIM entry (PMID:32947856) have only in silico support. One of those, p.Arg1109His, looks too common for a highly penetrant allele.
- Mouse data strongly support TIE1's role in lymphatic development, but the published lymphatic phenotypes are in homozygous or conditional-null animals, not heterozygotes.
- No TIE1-specific therapy, surveillance guideline or natural-history study was found.

**How sources were read**
- PubMed pages, OMIM and PanelApp Australia blocked automated access.
- Abstracts came from Europe PMC. Full text of the two key human papers came from Europe PMC XML, read through a fetch tool. Table 1 and the supplement of PMID:38820174 were not readable.
- Quotes are short extracts. **String-match them against the source before using them as `snippet` values.**
- "Search extract" marks a source seen only as a search-result summary, not opened.

---

## 1. Disease information

**Overview.** MedGen, quoting OMIM: "Lymphatic malformation-11 (LMPHM11) is characterized by lower extremity edema, with onset in the second or third decade of life." It adds that some affected individuals may have subclinical lymphatic malformations ([MedGen C5543614](https://www.ncbi.nlm.nih.gov/medgen/C5543614)). That definition predates the 2024 cohort, which adds onset at 43 and one patient with upper-limb onset (PMID:[38820174](https://www.jci.org/articles/view/173586)).

| Identifier | Value | Source |
|---|---|---|
| MONDO | MONDO:0030316 (lymphatic malformation 11) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030316) |
| Parent | MONDO:0019313 (lymphatic malformation) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0030316) |
| OMIM phenotype / gene | 619401 / 600222 | [UniProt P35590](https://rest.uniprot.org/uniprot/P35590.txt) |
| UMLS / MedGen UID / GARD | C5543614 / 1784862 / 0025535 | OLS, MedGen |
| Orphanet | None among the MONDO, Monarch or MedGen cross-references | – |
| ICD-10/11, MeSH | No disease-specific code retrieved | – |

**Synonym:** LMPHM11.

**Naming caveat.** The St George's classification divides primary lymphatic anomalies into lymphatic malformations and primary lymphoedema, and splits primary lymphoedema into syndromic, generalised, congenital-onset and late-onset groups (PMID:[32409509](https://doi.org/10.1136/jmedgenet-2019-106084)). LMPHM11 patients fit late-onset primary lymphoedema clinically (my mapping), despite the "malformation" label.

**Evidence base.** Individual patients in two research cohorts, plus aggregated database entries derived from them.

---

## 2. Etiology

**Cause.** Germline heterozygous TIE1 variants. The 2024 authors conclude "TIE1 loss-of-function variants can cause lymphatic dysfunction in patients" (PMID:38820174, human genetic, in vitro and mouse).

**Strength of the gene–disease claim (structured databases)**

| Source | Assertion |
|---|---|
| ClinGen | No published curation: "ClinGen has not yet published curations for TIE1" ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:11809)) |
| GenCC: PanelApp Australia | Strong, AD ([GenCC](https://thegencc.org/genes/HGNC:11809)) |
| GenCC: Ambry Genetics | Limited, AD |
| GenCC: Labcorp (Invitae) | Limited, inheritance unknown |
| Genomics England PanelApp | Green (level 3), monoallelic, "Primary lymphoedema" panel ([API](https://panelapp.genomicsengland.co.uk/api/v1/genes/TIE1/?format=json)) |

The Ambry and Labcorp dates shown by GenCC are all from 2021–2023, so both Limited calls appear to predate the functional paper. An [older PanelApp Australia page](https://panelapp-aus.org/panels/3098/gene/TIE1/) was summarized as amber (search extract), which conflicts with its Strong assertion in GenCC.

**Risk factors**
- *Genetic:* No modifier genes are established. The 2024 authors propose that "other factors may be needed for PL induction in the mutation carriers" (PMID:38820174).
- *Possible triggers (single patients, anecdotal):* Onset followed a long flight in one patient. Another started at puberty and worsens in warm weather (PMID:38820174).
- *Sex:* All six index patients are female (PMID:32947856, 38820174). With six patients this could be ascertainment or chance.
- *General lymphedema risk:* The International Society of Lymphology (ISL) lists higher BMI and insufficient activity as risk factors, mainly from secondary lymphedema data ([ISL 2023](https://www.isl.arizona.edu/sites/default/files/2024-11/THE-DIAGNOSIS-AND-TREATMENT-OF-PERIPHERAL-LYMPHEDEMA-2023-CONSENSUS-DOCUMENT-OF-THE-INTERNATIONAL-SOCIETY-OF-LYMPHOLOGY.pdf)).

**Protective factors and gene–environment interactions.** No TIE1-specific evidence found.

---

## 3. Phenotypes

### Index patients

| Patient | Variant (NM_005424) | Sex | Onset | Findings |
|---|---|---|---|---|
| Italian F1 | p.Arg481Cys | F | 13 | Bilateral lower-limb edema |
| Italian F2 | p.Glu1061Lys | F | 25 | Right lower limb; sporadic |
| Italian F3 | p.Arg1109His | F | 15 | Lower limbs from the knee down; affected mother |
| LE-580 (Portuguese) | p.Gln682* | F | 25 | Whole left leg, then right foot and ankle; ISL stage 2a; intertrigo at 41 |
| LE-528 (French-Italian) | p.Arg983Trp | F | 43 | Left foot only, toes spared; stage 2a |
| LE-21 (Belgian) | p.Met1110Arg | F | 16 | Left arm first, then all four limbs and eyelids; painful, fluctuating |

Sources: rows 1–3, PMID:[32947856](https://doi.org/10.3390/ijms21186780); rows 4–6, PMID:38820174. The Italian paper numbers its variants on NM_001253357.1 as Arg436Cys, Glu1016Lys and Arg1064His, 45 residues lower. The matching rsIDs confirm they are the same variants.

My tally across all six: onset range 13–43, median 20.5 years. Two of six began after age 20 but by 25, three in adolescence, and one in the fifth decade.

### Phenotype terms

| Phenotype | HPO | Frequency (index patients) | Notes |
|---|---|---|---|
| Lymphedema | HP:0001004 (Lymphedema) | 6/6 | Core sign |
| Lower-limb predominance | HP:0003550 (Predominantly lower limb lymphedema) | 5/6 | LE-21 also reached the legs, but not as the main site |
| Foot swelling | HP:0010741 (Pedal edema) | Explicit in 2/6 (LE-580, LE-528) | Annotated by Monarch |
| Upper-limb swelling | HP:0010742 (Edema of the upper limbs) | 1/6 | LE-21 |
| Eyelid swelling | HP:0100540 (Palpebral edema) | 1/6 | LE-21 |
| Limb pain | HP:0009763 (Limb pain) | 1/6 | Reported as painful lymphedema; the limb mapping is mine |
| Abnormal lymphatics on imaging | HP:0100766 (Abnormal lymphatic vessel morphology) | 3/3 imaged in the 2024 cohort | Also a mild deficit in one carrier without overt edema |

**Onset terms:** HP:0003621 (Juvenile onset), HP:0011462 (Young adult onset), HP:0003581 (Adult onset).

**Severity and course.** The two staged patients were ISL 2a. The course was fluctuating in one patient. Two reported no worsening with pregnancy (PMID:38820174).

**Do not annotate to LMPHM11**
- LE-21 also has Crouzon syndrome from an *FGFR2* variant, p.(Cys278Phe).
- LE-528 had a large foramen ovale with an interatrial septal aneurysm and a TIA. No causal link to TIE1 was shown (both PMID:38820174).

**Possible biallelic phenotype (keep separate).** A letter describes "two male siblings born with cutis aplasia, lymphedema and intestinal lymphangiectasia", with biallelic TIE1 variants found in one of the two (PMID:[37096293](https://doi.org/10.1111/cge.14344), abstract only).
- Terms: HP:0001057 (Aplasia cutis congenita), HP:0002593 (Intestinal lymphangiectasia), HP:0003577 (Congenital onset).
- The title says "Possible biallelic inheritance."
- As the abstract is worded, the genotype is reported in only one sibling. The variants, parental status and any consanguinity were not accessible.

**Quality of life.** No TIE1-specific data. For lymphedema generally, ISL 2023 links negative psychosocial factors with non-adherence and reduced quality of life, and cites LYMPQOL as a reliable instrument.

---

## 4. Genetic and molecular information

**Gene.** TIE1, HGNC:11809 (TIE1), OMIM 600222, NCBI Gene 7075, UniProt P35590. The protein has 1,138 residues: extracellular Ig-like, EGF-like and three fibronectin type III domains, one transmembrane helix, and a cytoplasmic kinase domain at 839–1118 ([UniProt](https://rest.uniprot.org/uniprot/P35590.txt)).

### Reported variants

| Variant | Class / region | Population frequency | Functional evidence | Database status |
|---|---|---|---|---|
| c.2044C>T p.(Gln682*) | Nonsense, extracellular | gnomAD v3 count 4 | Allele barely detectable in patient lymphoblast mRNA; no cell-surface protein | Not in the ClinVar LMPHM11 query |
| c.2947C>T p.(Arg983Trp) | Missense, kinase | gnomAD v3 count 2 | Reduced autophosphorylation and AKT activation; knock-in mouse | Same |
| c.3329T>G p.(Met1110Arg) | Missense, kinase | gnomAD v3 count 0 | Reduced autophosphorylation and AKT activation; knock-in mouse | Same |
| c.1441C>T p.(Arg481Cys), rs139244400 | Missense, extracellular | gnomAD exomes 6.4×10⁻⁵ | Modelling only | ClinVar [1174132](https://www.ncbi.nlm.nih.gov/clinvar/variation/1174132/): Pathogenic, no criteria provided. UniProt: uncertain |
| c.3181G>A p.(Glu1061Lys), rs760492428 | Missense, kinase | gnomAD exomes 3.0×10⁻⁵ | Modelling only | UniProt: uncertain |
| c.3326G>A p.(Arg1109His), rs34993202 | Missense, kinase | gnomAD exomes 8.2×10⁻⁴ (Finnish 3.4×10⁻³) | Modelling only | ClinVar [1174133](https://www.ncbi.nlm.nih.gov/clinvar/variation/1174133/): Pathogenic, no criteria provided. UniProt: uncertain |
| c.2728C>T p.(Arg910*) | Nonsense, kinase | Not retrieved | None found | ClinVar [4080544](https://www.ncbi.nlm.nih.gov/clinvar/variation/4080544/): VUS, single submitter |

Sources: first three rows, PMID:38820174; frequencies for rs variants, [Ensembl/gnomAD](https://rest.ensembl.org/variation/human/rs34993202?content-type=application/json;pops=1); modelling, PMID:32947856.

**Curation cautions (my assessment)**
- **p.Arg1109His.** At about 1 in 290 Finnish alleles, it is far too frequent for a penetrant cause of a rare dominant disease. It could still be a low-penetrance risk allele. I would not carry forward the ClinVar "Pathogenic" label without review.
- **Italian variants.** The paper says variants were evaluated under ACMG guidelines but assigns no class to any. The 2024 authors note these variants "have not yet been functionally validated."
- **Constraint.** ClinGen displays pLI 0 and LOEUF 0.82 for TIE1. The population therefore tolerates heterozygous loss of function reasonably well. That fits low penetrance and argues against highly penetrant haploinsufficiency.

**Origin.** Germline. All six index genotypes were heterozygous. No somatic TIE1 disease mechanism was found for this entity.

**Functional consequence.** Loss of function. The authors state that the nonsense allele "resulted in haploinsufficiency" and the substitutions "resulted in loss of TIE1 tyrosine kinase activity." They did not test a dominant-negative effect for the missense alleles.

**Modifiers, epigenetics, chromosomal abnormalities.** None established. The 2024 authors suggest variable nonsense-mediated decay may influence penetrance: the mutant transcript was degraded more completely in the affected mother than in her unaffected son.

---

## 5. Environmental information

No environmental, lifestyle or infectious cause is reported for LMPHM11. ISL 2023 advises that weight loss is likely to reduce lymphatic load, while noting that evidence for improvement of lymphedema itself is very limited.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **A heterozygous TIE1 variant** leads to reduced functional TIE1. *Demonstrated in vitro.*
   - **Branch 1a, nonsense (p.Gln682\*):** premature stop results in transcript decay and no surface receptor, causing haploinsufficiency.
   - **Branch 1b, kinase missense (p.Arg983Trp, p.Met1110Arg):** receptor still reaches the surface, but the change results in loss of autophosphorylation (PMID:38820174).
2. **Reduced TIE1 kinase activity** leads to weaker response to ligand. Wild-type TIE1 was phosphorylated at Tyr1007 after COMP-ANGPT1; neither mutant was. TIE2 phosphorylation was unaffected. *Demonstrated in lymphatic endothelial cells (LECs).*
3. **Weaker TIE1 signaling** results in lower AKT Ser473 phosphorylation, without a change in ERK. *Demonstrated in TIE2-expressing endothelial cells* (PMID:38820174).
4. **Lower PI3K–AKT signaling** is expected to leave FOXO1 in the nucleus and active. *Inferred for patient variants.* Support: *Foxo1* loss largely rescued the *Tie1* knockout phenotype and restored FOXC2 (PMID:[40539480](https://doi.org/10.1242/dev.204469), mouse).
   - **Parallel branch:** loss of Tie/ANG2 signaling leads to less VEGFR3 on the LEC surface and inhibits lymphangiogenesis (PMID:[35763346](https://doi.org/10.1172/jci155478), mouse). Homozygous Arg979Trp mice also had reduced VEGFR3 (PMID:38820174).
5. **Disturbed LEC programs** lead to defective remodeling into collecting vessels and failed valve formation. *Demonstrated in homozygous or conditional mice.*
6. **Hypoplastic, poorly valved lymphatics** result in reduced lymph transport. *Demonstrated by lymphoscintigraphy in patients; the vessel histology is inferred from mice.*
7. **Reduced transport reserve** leads to lymphedema once load exceeds capacity, often after years. *Inferred;* it would explain late onset and unaffected carriers.
8. **Chronic lymph stasis** leads to fat and matrix deposition and raises infection risk. *General lymphedema pathophysiology* (ISL 2023), not shown specifically for TIE1.

### Supporting detail

**Ligands and co-receptors**
- SVEP1/Polydom: "Polydom is a physiological ligand for Tie1". It drives LEC migration through PI3K/AKT, and Foxo1 nuclear exclusion is impaired in Polydom-deficient mice (PMID:[37338522](https://doi.org/10.1083/jcb.202208047)).
- SVEP1 plus ANG2: combined stimulation of human dermal LECs phosphorylates TIE1 and enhances AKT phosphorylation and FOXO1 nuclear exclusion beyond either ligand alone (PMID:[42960837](https://doi.org/10.7554/elife.106338), 2026, in vitro).
- TIE2: structural data are compatible with TIE2/TIE1 heterodimers (PMID:[28396439](https://doi.org/10.1073/pnas.1616166114)).
- PIEZO1: activation causes ANGPT2 release, ADAM17-mediated TIE1 shedding, increased AKT signaling and FOXO1 nuclear export. This links three lymphedema genes in one pathway (PMID:[38747287](https://doi.org/10.1172/jci176577)).

**Convergent human genetics.** Among 543 people with primary lymphedema, one de novo *ANGPT2* deletion and four heterozygous missense variants were found; three missense variants acted dominant-negatively (PMID:[32908006](https://doi.org/10.1126/scitranslmed.aax8013)).

**Unresolved: how much does this depend on TIE2?**
- Two mouse studies found Tie1 loss, but not Tie2 loss, disrupts lymphatics (PMID:[24764452](https://doi.org/10.1161/atvbaha.113.302923), 40539480).
- Another implicates "the Tie receptors" jointly in VEGFR3 presentation (PMID:35763346).
- PMID:40539480 also reports that only the second TIE1 kinase domain is essential.

**Genes in the pathway:** HGNC:11724 (TEK), HGNC:485 (ANGPT2), HGNC:15985 (SVEP1), HGNC:3767 (FLT4), HGNC:3819 (FOXO1).

**GO terms:** GO:0048014 (Tie signaling pathway); GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction); GO:0004714 (transmembrane receptor protein tyrosine kinase activity); GO:0001946 (lymphangiogenesis); GO:0036303 (lymph vessel morphogenesis); GO:1904977 (lymphatic endothelial cell migration); GO:0003017 (lymph circulation).

**Cell type:** CL:0002138 (endothelial cell of lymphatic vessel).

**Metabolic, immune, omics or single-cell findings.** I found no LMPHM11 patient-tissue data.

---

## 7. Anatomical structures affected

| Level | Structure |
|---|---|
| Primary | UBERON:0001473 (lymphatic vessel); UBERON:0034949 (lymphatic valve) (valves from mouse data) |
| Tissue | UBERON:0002042 (lymphatic vessel endothelium) |
| Sites of swelling | UBERON:0000978 (leg); UBERON:0002387 (pes); UBERON:0002097 (skin of body) |
| Imaging abnormality | UBERON:0000029 (lymph node): sparse or poorly active inguinal nodes |
| Subcellular | GO:0005886 (plasma membrane) |

**Laterality.** Variable: bilateral, asymmetric or unilateral. LE-580 had abnormal tracer kinetics in both legs, with the left more affected. LE-528's clinically normal right leg also appeared normal on lymphoscintigraphy (PMID:38820174).

**Organs outside the lymphatic system.** *Tie1* knockout mice have a hypomorphic Schlemm's canal and raised intraocular pressure, and the authors propose TIE1 as a candidate glaucoma gene (PMID:[35021855](https://doi.org/10.1161/atvbaha.121.316692)). I found no report of glaucoma in LMPHM11 patients.

---

## 8. Temporal development

- **Onset:** Adolescence to the fifth decade, usually insidious. The 2024 cohort mean was 28 years (PMID:38820174). No congenital onset is documented for the heterozygous form.
- **Course:** Chronic. Spread from the initial site occurred in two of three patients in the 2024 cohort.
- **Staging:** ISL stages 0 (latent) through III (lymphostatic elephantiasis). Stage 0 "may exist months or years before overt edema occurs" (ISL 2023). The Italian carrier with an abnormal scan but no edema fits stage 0 (my mapping).
- **Remission:** None reported.
- **Critical periods:** Mouse data show requirements in embryonic and postnatal remodeling (PMID:24764452, [25576926](https://doi.org/10.1016/j.ydbio.2014.12.021)). No human treatment window is known.

---

## 9. Inheritance and population

**Inheritance.** HP:0000006 (Autosomal dominant inheritance), per Monarch and Genomics England.

**Penetrance: incomplete**, HP:0003829 (Typified by incomplete penetrance).

| Carrier relative | Age | Status |
|---|---|---|
| F3 mother | 72 | Lymphedema |
| F1 grandmother | 72 | "episodes of cyclic edema"; listed as healthy in the paper's table |
| F1 mother | 49 | No overt edema; mild deficit on lymphoscintigraphy |
| LE-580 son | 14 | Unaffected |
| LE-528 daughter | 18 | Unaffected |
| LE-21 mother | Not retrieved | Unaffected |

Only one of six carrier relatives had overt lymphedema. This is too few for a penetrance estimate, and two carriers are younger than the typical onset age. **Statistically meaningful segregation has not been shown.**

**Expressivity.** HP:0003828 (Variable expressivity), from subclinical to four-limb disease.

**Contribution to primary lymphedema**
- 3 of 235 Italian patients negative for known genes, about 1.3% (PMID:32947856).
- 3 of 755 in the 2024 cohort (0.4%, my calculation).
- Combined, "6 of 990 PLs (0.6%)" (PMID:38820174). This includes the unvalidated Italian variants. Excluding them would lower the figure.

**Prevalence.** No LMPHM11 estimate exists. For primary lymphedema overall, commonly repeated figures are about 1 in 100,000 people under 20 ([MedlinePlus](https://medlineplus.gov/genetics/condition/meige-disease), search extract) and 1.15 per 100,000 under 20 ([pediatric reference](https://peds.unboundmedicine.com/pedscentral/pview/5-Minute-Pediatric-Consult/617134/all/Lymphedema), search extract).

**Ancestry.** All index patients are European, from predominantly European cohorts. That reflects ascertainment.

**Anticipation, mosaicism, founder effect, consanguinity.** No evidence found for the dominant form.

---

## 10. Diagnostics

**Clinical assessment.** ISL 2023 states that most lymphedema can be diagnosed from history and examination. Obesity, lipedema, venous disease and proximal tumor obstruction should be considered. New unilateral edema in an adult warrants exclusion of malignancy.

**Imaging**
- NCIT:C67262 (Lymphoscintigraphy) is the main functional test. TIE1 findings included delayed transport, absent drainage at 4 hours, sparse inguinal nodes and abnormal routing (PMID:38820174).
- Ultrasound to exclude venous disease; MR lymphography or indocyanine green lymphography at specialist centers (ISL 2023).

**Biomarkers and biopsy.** No TIE1 biomarker. ISL 2023 advises caution before removing enlarged regional nodes, because histology is seldom helpful and excision may worsen swelling.

**Genetic testing**
- ISL 2023 says "patients with suspected primary lymphedema are recommended for genetic testing" and calls a targeted next-generation sequencing panel the most common choice.
- TIE1 should be on the panel. The 2024 authors recommend it be "screened among other PL genes by diagnostic services," particularly for late-onset disease.
- NCIT:C101295 (Whole Exome Sequencing) is a reasonable alternative; both TIE1 index cohorts were found by sequencing many genes.
- Expect VUS. Functional phosphorylation data and segregation, including lymphoscintigraphy of carriers, are the most useful follow-up (my recommendation).
- Yield in a specialist clinic across all genes: "26% of all patients overall and 41% of those tested" (PMID:32409509).
- Copy-number analysis: no TIE1 deletion has been reported, so its yield is unknown.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| *ANGPT2*-related lymphedema | Same pathway; needs molecular separation (PMID:32908006) |
| *FLT4* or *VEGFC* disease (Milroy type) | Typically congenital (PMID:[15689446](https://doi.org/10.1136/jmg.2004.024802), search extract) |
| *FOXC2* disease | Distichiasis (ISL 2023) |
| *GATA2* disease (Emberger) | Must be excluded, since its complications change management (ISL 2023) |
| *CELSR1* disease | Also reduced penetrance: 87% in females, 20% in males (cited in PMID:38820174) |
| Lipedema | Generally normal lymphatic imaging in early stages (ISL 2023) |

**Screening.** No newborn or carrier screening applies. Cascade testing is discussed in section 13.

---

## 11. Outcome and prognosis

- **Survival:** No LMPHM11 mortality data. No disease-related deaths in heterozygotes were reported in the two cohorts.
- **Morbidity:** Chronic swelling, discomfort and dependence on compression.
- **Complications of poorly controlled lymphedema generally:** repeated cellulitis, trophic skin change and, rarely, lymphangiosarcoma (ISL 2023). Cellulitis is not described in the TIE1 patients. Intertrigo was reported in one.
- **Recovery:** ISL calls lymphedema a chronic, "generally incurable condition," though swelling usually improves with non-operative therapy.
- **Prognostic factors:** None established. Genotype–phenotype correlation is not possible with one family per variant.

---

## 12. Treatment

**No treatment has been tested in TIE1 patients as a group.** What follows is general lymphedema care.

| Treatment | NCIT | Evidence |
|---|---|---|
| Compression garments or bandaging | NCIT:C157735 (Compression Therapy) | Mainstay (ISL 2023). Two of three patients in the 2024 cohort used compression |
| Complex decongestive therapy, including manual drainage | NCIT:C15302 (Physical Therapy) is the nearest term found | Two-phase program for children and adults (ISL 2023). LE-21 has weekly drainage |
| Exercise | NCIT:C62739 (Exercise Intervention) | Building to at least 150 min/week moderate activity (ISL 2023; mostly cancer-related data) |
| Prophylactic penicillin | NCIT:C51993 (Antibiotic Prophylaxis) | For repeated limb sepsis despite optimal decongestive therapy (ISL 2023) |
| Lymphovenous bypass | NCIT:C159300 (Lymphovenous Bypass) | Selected patients; special caution in children and some primary forms (ISL 2023) |
| Liposuction | NCIT:C157908 (Liposuction) | Stage 2 or later disease with solid excess (ISL 2023) |
| Ketoprofen, CHEBI:6128 (ketoprofen) | – | Investigational; see below |

**Trial data (not TIE1-specific)**
- *Compression to prevent recurrent leg cellulitis:* recurrence in 6 of 41 (15%) versus 17 of 43 controls (40%); hazard ratio 0.23, 95% CI 0.09–0.59 (PMID:[32786188](https://doi.org/10.1056/nejmoa1917197)).
- *Ketoprofen:* a placebo-controlled pilot (16 versus 18 patients) showed reduced skin thickness and improved histopathology (PMID:[30333315](https://doi.org/10.1172/jci.insight.123775)). ISL 2023 still judges that anti-inflammatory agents lack documented clinical value.

**Avoid.** Long-term diuretics are discouraged (ISL 2023).

**Targeted and gene therapy.** None available. TIE2 activation through VE-PTP inhibition is conceptually attractive, but VE-PTP is reported absent from mouse lymphatic endothelium ([Duke repository record](https://dukespace.lib.duke.edu/items/266b2db0-1ec5-41f5-bd56-3d59b6631072), search extract). In addition, the TIE1 missense alleles impaired AKT signaling even where TIE2 was active (PMID:38820174). Both points make benefit uncertain (my inference).

**Clinical trials.** A [ClinicalTrials.gov query](https://clinicaltrials.gov/api/v2/studies?query.cond=primary+lymphedema&filter.overallStatus=RECRUITING&pageSize=40&fields=NCTId,BriefTitle,OverallStatus,Condition,InterventionName) for recruiting primary lymphedema studies returned three, none a drug or gene trial. NCT05629026 (lymphatic dysfunction, micro-biopsies) is the most relevant.

**Pharmacogenomics.** Nothing applicable found.

---

## 13. Prevention

- **Primary prevention:** None proven.
- **Secondary prevention:** ISL 2023 supports early detection, because treating at an early stage improves success. For known carriers, baseline limb measurement and education on early swelling are reasonable (my suggestion, not a guideline).
- **Tertiary prevention:** Skin care, compression, weight management and prompt treatment of infection (ISL 2023).
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Recurrence risk is 50% for the variant, but the risk of *disease* is lower and cannot be quantified.
- **Testing minors:** I found no TIE1-specific guidance. Low penetrance, late onset and no proven preventive therapy weaken the case for predictive testing of asymptomatic children (my inference).
- **Prenatal:** An exome study of 71 fetal edema cases found pathogenic or likely pathogenic variants in 7% and VUS in 45% (PMID:[36959127](https://doi.org/10.1002/pd.6345)). TIE1 was among the VUS genes (search extract). This does not establish TIE1 as a cause of hydrops.
- **Couples who both carry TIE1 variants:** Homozygous mice show edema and perinatal death, and one human biallelic report exists. A severe recessive phenotype is plausible but unproven.
- **Immunization and public health measures:** Not applicable.

---

## 14. Other species and natural disease

- **Orthologs:** Mouse *Tie1*, NCBI Gene 21846, MGI:99906 ([Alliance](https://www.alliancegenome.org/api/gene/MGI:99906)), in NCBITaxon:10090 (Mus musculus). Zebrafish *tie1* in NCBITaxon:7955 (Danio rerio); Gene ID not retrieved.
- **Natural disease:** [OMIA](https://www.omia.org/results/?search_type=advanced&gene_symbol=TIE1) returned "No phene records found" for TIE1.
- **Conservation:** The TIE1 requirement for lymphatic development holds in zebrafish and mouse. Ligand use may differ: in zebrafish, "only Angpt1 binds to Tie1 as a ligand" among angiopoietins (PMID:[38742432](https://doi.org/10.1242/dev.202269)).
- **Transmission:** Not applicable.

---

## 15. Model organisms

| Model | Key phenotype | Reference |
|---|---|---|
| Knock-in *Tie1* Arg979Trp (human Arg983Trp) | Homozygotes: nuchal edema at E15.5, swollen at E18.5, death soon after birth; hypoplastic lymphatics, no valves | PMID:38820174 |
| Knock-in *Tie1* Met1106Arg (human Met1110Arg) | Homozygotes: about 50% die soon after birth | PMID:38820174 |
| *Tie1* null | Swollen by E12.5 without hemorrhage; abnormal lymph sacs, "suggesting that lymphatic malformations precede the blood vascular defects" | PMID:[19910638](https://doi.org/10.1161/atvbaha.109.196618) |
| *Tie1* null (original) | Edema, then localized hemorrhage; loss of endothelial integrity | PMID:[7596437](https://doi.org/10.1038/376070a0) |
| Hypomorph | Dose-dependent dilated, disorganized lymphatics with impaired drainage; blood vessels normal | PMID:[20223757](https://doi.org/10.1242/dev.043380) |
| Conditional intracellular-domain deletion | Edema by E13.5; collecting-vessel and valve defects | PMID:24764452 |
| *Nfatc1*-Cre deletion | "agenesis of lymphatic valves and a deficiency of collecting lymphatic vessels" | PMID:25576926 |
| LEC-specific deletion and kinase-domain mutants | Defects need Tie1, not Tie2; *Foxo1* loss largely rescues | PMID:40539480 |
| Zebrafish *tie1* and *svep1* mutants | Shared facial lymphatic defects, not seen in *tie2* or *vegfc* mutants | PMID:[37097004](https://doi.org/10.7554/elife.82969) |
| Human LECs and other cell lines | Loss of TIE1 phosphorylation and AKT signaling with patient alleles | PMID:38820174 |

**Recapitulation.** The models reproduce edema, lymphatic hypoplasia and impaired drainage.

**Limitations**
- Patients are heterozygous with late, localized disease; the mouse phenotypes are homozygous, embryonic and often lethal.
- The text I could read describes no lymphatic phenotype in heterozygous knock-ins, so the human genotype has not been modeled successfully.
- No model addresses triggers, sex differences or adult onset.

---

## Curation flags

1. **Lump or split.** I suggest keeping LMPHM11 as the heterozygous, late-onset disorder. Record the biallelic congenital family (PMID:37096293) as a separate, provisional observation until the full letter is reviewed.
2. **Update the onset definition.** The OMIM-derived "second or third decade" text does not cover onset at 43 or upper-limb onset.
3. **Evidence tiers.** Use PMID:38820174 as primary causal support. Treat the three PMID:32947856 variants as uncertain, especially p.Arg1109His.
4. **Source inconsistencies**
   - The Italian paper gives conflicting cohort sizes (246 tested, 235 negative for known genes, with both cited as "enrolled").
   - It lists the F1 grandmother as healthy in a table but describes cyclic edema in the text.
   - The 2024 paper describes Met1106Arg survival differently in Results and Discussion.
5. **Still to obtain.** The OMIM 619401 full text, the full PMID:37096293 letter, and Table 1 plus supplement of PMID:38820174. The 2025 ESHG abstract book (PMID:41188415) matched the TIE1 search but was not checked for additional cases.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 6 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 26 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:24764452` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1172/jci155478` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1161/atvbaha.113.302923` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1161/atvbaha.121.316692` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1172/jci.insight.123775` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1161/atvbaha.109.196618` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38820174` *(abstract only)*: "other factors may be needed for PL induction in the mutation carriers"
  - Text part not found as substring: 'other factors may be needed for PL induction in the mutation carriers' (note: only abstract available for PMID:38820174, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 41 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:99906` (3 mentions)

46 of 53 terms resolved to a current term; the rest could not be looked up either way.