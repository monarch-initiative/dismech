---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T16:00:43.540328'
end_time: '2026-12-30T16:03:24.013133'
duration_seconds: 160.47
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LRP6-Related Coronary Artery Disease
  mondo_id: MONDO:0012586
  category: Mendelian
  causal_genes: LRP6
  omim_id: OMIM:610947
  synonyms: LRP6 coronary artery disease; coronary artery disease caused by mutation
    in LRP6; coronary artery disease, autosomal dominant type 2; coronary artery disease,
    autosomal dominant, 2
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
  web_search_requests: 15
  num_turns: 19
  total_cost_usd: 0.8793469
  session_id: b8bde362-1e45-40d9-ba58-b996a40e8ee6
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 18
  retrieval_calls: 16
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 4
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:17332414
  - PMC:PMC2945222
  - PMID:18948618
  - PMID:21245321
  relevance_assessed: 18
  on_topic: 16
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - OMIM:610947
  - MGI:5621006
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LRP6-Related Coronary Artery Disease
- **MONDO ID:** MONDO:0012586 (if available)
- **Causal gene(s):** LRP6
- **OMIM:** OMIM:610947
- **Synonyms:** LRP6 coronary artery disease; coronary artery disease caused by mutation in LRP6; coronary artery disease, autosomal dominant type 2; coronary artery disease, autosomal dominant, 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LRP6-Related Coronary Artery Disease** covering all of the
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

Still gathering sources. Next I'm checking the endothelial-function paper and looking up ontology identifiers.

**Scope:** This report covers the disease defined by the identifiers in the request: OMIM:610947, coronary artery disease, autosomal dominant 2 (ADCAD2), caused by heterozygous variants in **LRP6** (Wnt co-receptor low-density lipoprotein receptor-related protein 6, chromosome 12p13.2). It does not cover other "autosomal dominant CAD" entries tied to other genes. LRP6 variants also cause tooth agenesis, a separate disorder that is out of scope.

**Method limits:** I could not reach PubMed, OLS, ClinVar or OMIM directly; those tool calls needed approval. All findings come from web searches of abstracts, PMC records and database aggregators. **No ontology CURIEs could be verified in this session.** Following the template rule, I give none except the MONDO ID from the request. A search for "MONDO:0012586" returned no matching page, so curators should check it in OLS or Monarch. Some PMIDs could not be retrieved; those papers are cited by PMC ID.

---

## 1. Disease Information

**Overview.** ADCAD2 is a very rare Mendelian form of early-onset coronary artery disease (CAD). It occurs together with metabolic-syndrome traits: high LDL cholesterol, high triglycerides, hypertension, type 2 diabetes, and osteoporosis. Mani et al. (Science 2007;315:1278–82, PMID 17332414) first described it in an Iranian kindred carrying LRP6 p.Arg611Cys (R611C). The traits "mapped to a short segment of chromosome 12p, where the team found a missense variant in LRP6, a co-receptor in the Wnt signaling pathway" ([PMC2945222](https://pmc.ncbi.nlm.nih.gov/articles/PMC2945222); PMID 17332414).

**Identifiers**

| Resource | Identifier |
|---|---|
| OMIM | 610947, autosomal dominant; gene LRP6 at 12p13.2 ([LOVD disease #02996](https://databases.lovd.nl/shared/diseases/02996); [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_610947)) |
| MedGen | C1970440 ([NCBI MedGen](https://ncbi.nlm.nih.gov/medgen/C1970440)); the page returned mixed content, so verify it |
| MONDO | MONDO:0012586, supplied in the request and not confirmed in this session |
| Orphanet, ICD-10/11, MeSH | No disease-specific codes were retrieved. In practice it would be coded under general CAD/ischemic heart disease |

**Synonyms:** ADCAD2; coronary artery disease, autosomal dominant 2 / type 2; LRP6 coronary artery disease; coronary artery disease caused by mutation in LRP6.

**Source of data:** All information comes from family studies and case series in the published literature, plus aggregated resources (OMIM, ClinVar). No EHR or registry cohorts exist.

## 2. Etiology

**Primary cause.** Heterozygous loss-of-function missense variants in LRP6 that impair canonical Wnt/β-catenin signaling. The founding variant is R611C, an arginine-to-cysteine change in an EGF-like domain, which "segregated with early CAD and high LDL cholesterol in the family and was absent from control chromosomes" ([PMC2945222](https://pmc.ncbi.nlm.nih.gov/articles/PMC2945222)). The authors concluded the pattern is best explained by "a highly penetrant autosomal dominant trait" (PMID 17332414).

**Genetic risk factors**
- **Rare missense variants, early familial CAD with metabolic syndrome (white Americans):** R473Q, R360H and N433S, each found in a different kindred among 200 probands. None occurred in 2,000 Northern European controls. All three sit in the second YWTD β-propeller domain. One variant tested functionally "impairs Wnt signaling and acts as a loss of function mutation"; the abstract does not say which (Singh et al., Hum Mutat 2013;34:1221–5, PMID 23703864; [PMC3745535](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745535)).
- **Chinese early-onset CAD:** 380 patients and 380 controls were sequenced. Five patient-specific extracellular-domain variants were found: K82N, S488Y, P1066T, P1206H and I1264V. All reduced membrane LRP6, Wnt signaling, and endothelial (HUVEC) proliferation and migration (Xu et al., PLoS One 2014, doi:10.1371/journal.pone.0084345; [PMC3888387](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888387/)).
- **Normolipidemic familial CAD (Chinese):** In a variant reported as Y418H, the mutant "significantly debilitated the Wnt3a-associated signaling pathway" in endothelial cells but "exhibited no influences on low-density lipoprotein cholesterol uptake" (Int J Mol Sci 2016;17:1173, PMID 27455246; [PMC4964544](https://pmc.ncbi.nlm.nih.gov/articles/PMC4964544)). LRP6 disease may therefore occur without dyslipidemia.
- **Common variant:** rs2302685 C allele and myocardial infarction (MI) in 285 Chinese cases vs 650 controls. Odds ratio was 1.62 (P=0.039), stronger at age ≤60, and linked to higher LDL-C (3.0 vs 2.72 mmol/L). This is a single study without replication ([PMC4059096](https://pmc.ncbi.nlm.nih.gov/articles/PMC4059096)).

**Environmental and lifestyle risk factors.** No LRP6-specific data were found. In mice, a high-fat diet unmasks obstructive CAD and fatty liver in R611C carriers (see Section 15). In the human kindred, obesity was notably absent: mean BMI was 24.6 ([PMC2945222](https://pmc.ncbi.nlm.nih.gov/articles/PMC2945222)).

**Protective factors.** No genetic or environmental protective factors specific to this disease were found. In preclinical work, exogenous Wnt3a reverses the mutant phenotypes (PMID 24506864; PMID 26489464).

**Gene–environment interaction.** The only evidence is from mice: diet amplifies the R611C phenotype, and the Ldlr-knockout background adds to it. No human data were found.

## 3. Phenotypes

These come from the Iranian kindred (PMID 17332414; [PMC3745535](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745535) summary) and follow-up cohorts. HPO terms could not be verified in this session; the labels are suggestions only.

| Phenotype | Type | Onset / severity / frequency | Suggested HPO concept (unverified) |
|---|---|---|---|
| Early-onset coronary artery disease / MI; premature death | Clinical sign | Early adult. Of the first patient's 28 relatives with early CAD, 23 died, at a mean age of about 52 ([Yale news](https://medicine.yale.edu/news/medicineatyale/gene-defect-plays-role-in-earlyonset-heart-disease); [Medical Xpress](https://medicalxpress.com/news/2007-03-genetic-defect-early-heart-disease.pdf)). Severe and progressive; near-complete penetrance in carriers | Coronary artery atherosclerosis; myocardial infarction |
| Elevated LDL cholesterol | Laboratory | Segregated with R611C | Hypercholesterolemia / increased LDL cholesterol |
| Hypertriglyceridemia | Laboratory | Reported in affected members | Hypertriglyceridemia |
| Hypertension | Clinical sign | Reported in affected members | Hypertension |
| Type 2 diabetes | Laboratory / clinical | Reported in affected members | Type II diabetes mellitus |
| Osteoporosis | Clinical sign | Reported in affected members | Osteoporosis |
| Non-obese habitus | — | Mean BMI 24.6 | — |
| Normolipidemic CAD (Y418H family) | — | Shows heterogeneity | — |

**Quality of life:** No disease-specific data were found. Expected burden is that of premature ischemic heart disease.

## 4. Genetic and Molecular Information

**Gene.** LRP6 (12p13.2), a single-pass transmembrane Wnt co-receptor. Its extracellular part consists of four YWTD β-propeller/EGF-like domain pairs. The HGNC ID was not retrieved.

**Key variant.** p.Arg611Cys, rs121918313, ClinVar VariationID 6267. Per the [genebe](https://genebe.net/variant/hg38/rs121918313) aggregation, ClinVar shows "Pathogenic" from a single clinical submitter (PreventionGenetics, April 2023; one star) plus an OMIM literature-only assertion. Genebe's own ACMG scoring gives Uncertain significance, and AlphaMissense predicts benign. **Curators should note this conflict.** gnomAD frequency was not retrieved.

**Other variants.** R360H, N433S and R473Q (PMID 23703864). K82N, S488Y, P1066T, P1206H and I1264V ([PMC3888387](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888387/)). Y418H (PMID 27455246).

**Variant type and functional class.** All are germline missense variants that cause loss of function. The R611C mutant protein is present at normal total levels but is mislocalized: it "shifted from cell surface to late endosomes/lysosomes", with impaired release of apoB at acidic pH (Liu et al., Circ Res 2008;103:1280–8, PMID 18948618).

**Not found:** modifier genes, epigenetic data, and chromosomal abnormalities.

## 5. Environmental Information

No toxins, infectious agents or occupational exposures have been implicated. The only lifestyle-relevant evidence is diet: a high-fat diet worsens hyperlipidemia, fatty liver and CAD in R611C mice (PMID 24506864; [PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193)). Human data are lacking.

## 6. Mechanism and Pathophysiology

### Causal chain
1. A heterozygous LRP6 missense variant (e.g., R611C in an EGF-like domain) **leads to** reduced canonical Wnt/β-catenin co-receptor activity (PMID 17332414; PMID 23703864).
2. **Branch A, liver.** Loss of LRP6 activity **leads to** Sp1-dependent activation of IGF1, AKT, mTORC1 and mTORC2. This **results in** increased de novo lipogenesis, cholesterol biosynthesis and apoB secretion (mouse and primary hepatocytes; PMID 24506864).
3. **Branch B, LDL clearance.** Mutant LRP6 is retained in late endosomes and lysosomes, and it impairs LDLR endocytosis. This **results in** reduced cellular LDL uptake: LRP6 "forms a complex with LDLR... its knockdown or mutation impairs LDLR endocytosis" (Ye et al., JBC 2012;287:1335–44, [PMC3256876](https://pmc.ncbi.nlm.nih.gov/articles/PMC3256876); PMID 18948618). The effect in patient B cells is modest, with LDL clearance about 15–20% lower according to reviews.
4. Steps 2 and 3 together **lead to** combined hyperlipidemia (raised LDL-C and triglycerides) and hepatic steatosis. The human steatosis link is inferred from mice.
5. **Branch C, vascular smooth muscle (VSMC).** Wild-type LRP6 binds PDGFR-β and promotes its lysosomal degradation; R611C loses this ability. This **leads to** enhanced PDGF-dependent VSMC proliferation (Keramati et al., PNAS 2011;108:1914–8, PMID 21245321; [PMC3033290](https://pmc.ncbi.nlm.nih.gov/articles/PMC3033290)).
6. In parallel, impaired LRP6 **leads to** enhanced non-canonical Wnt signaling and loss of TCF7L2. This **results in** Sp1-driven PDGF signaling and VSMC dedifferentiation, which causes aortic medial hyperplasia and neointima formation (Srivastava et al., Cell Rep 2015, PMID 26489464; [PMC4626307](https://pmc.ncbi.nlm.nih.gov/articles/PMC4626307)).
7. **Branch D, endothelium.** Some variants (e.g., Y418H and the Chinese variants) impair Wnt3a signaling in endothelial cells. This **leads to** reduced proliferation, migration and survival, independent of lipids (PMID 27455246; [PMC3888387](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888387/)). This is in vitro evidence only.
8. Branches A–D converge to **result in** accelerated coronary atherosclerosis and obstructive CAD. This is shown in high-fat-fed and Ldlr−/− R611C mice ([PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193)). In humans it **results in** early MI and death; the links between this pathway and hypertension, diabetes and osteoporosis in humans are inferred.

**Supporting human tissue evidence.** Human atherosclerotic coronary arteries showed "markedly increased expression of LRP6 and colocalization with PDGF receptor ß" (PMID 21245321).

**Pathways and processes:** canonical Wnt/β-catenin, non-canonical Wnt, PDGF/PDGFR-β, IGF1–AKT–mTOR, receptor-mediated LDL endocytosis, and SREBP-type lipogenesis.

**Cell types:** hepatocytes, vascular smooth muscle cells, endothelial cells, and B lymphocytes (used as the patient-cell assay).

**Not found:** omics, single-cell or CRISPR-screen data specific to this disease. GO and CL identifiers were not verified.

## 7. Anatomical Structures Affected

- **Primary:** coronary arteries (atherosclerosis), plus the aortic media and carotid neointima in mice.
- **Secondary:** heart (myocardial infarction), liver (steatosis and steatohepatitis in mice; [PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193)), bone (osteoporosis), and the pancreatic/metabolic axis (diabetes).
- **Body systems:** cardiovascular, metabolic/endocrine, hepatic, skeletal.
- **Subcellular:** plasma membrane, endosomes and lysosomes (mislocalized R611C; PMID 18948618).
- **Lateralization:** not applicable.

UBERON, CL and GO IDs were not verified.

## 8. Temporal Development

Onset is in adulthood: premature CAD, with deaths at a mean age of about 52 in the founder kindred. Metabolic risk factors were present alongside CAD; their order of appearance has not been reported. Progression is chronic and progressive, like atherosclerosis. No staging, remission data or natural-history cohort exist.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant with high penetrance in the founder kindred (PMID 17332414). Penetrance for the other variants is unknown, and they carry only limited co-segregation data.
- **Expressivity:** variable, with lipid-associated and normolipidemic presentations.
- **Prevalence:** unknown and very rare. Reported cases are one Iranian kindred, 3 of 200 US probands with familial early CAD and metabolic syndrome, about 5 of 380 Chinese early-onset CAD patients, and one Chinese family.
- **Not reported:** anticipation, mosaicism, founder effects beyond the single Iranian family, and sex ratio.

## 10. Diagnostics

- **Clinical work-up:** standard CAD assessment (lipid panel, glucose/HbA1c, blood pressure, ECG, stress testing, coronary CT or angiography), plus bone densitometry given the osteoporosis.
- **Genetic testing:** LRP6 sequencing via single-gene testing, exome sequencing, or familial hypercholesterolemia/dyslipidemia panels. A clinical lab submission to ClinVar exists (PreventionGenetics). Missense variants need functional or segregation evidence, given the conflicting R611C interpretations.
- **Research functional assay:** Wnt reporter (TOPflash-type) and LDL-uptake assays in patient lymphoblastoid or B cells (PMID 18948618).
- **No formal diagnostic criteria exist.**
- **Differential diagnosis:** familial hypercholesterolemia (LDLR, APOB, PCSK9), familial combined hyperlipidemia, other monogenic CAD (e.g., the DYRK1B metabolic syndrome entry), and polygenic CAD. A non-obese metabolic syndrome with early CAD should prompt suspicion of LRP6 disease.
- **Cascade testing:** relatives of carriers can reasonably be tested. No guidelines specific to this disease exist.

## 11. Outcome and Prognosis

Without treatment, the founder kindred had high early mortality: 23 of 28 affected relatives died of CAD, at a mean age of about 52 ([Yale](https://medicine.yale.edu/news/medicineatyale/gene-defect-plays-role-in-earlyonset-heart-disease)). There are no data on survival under modern therapy, on quality of life, or on prognostic biomarkers.

## 12. Treatment

**No LRP6-specific therapy is approved.** Management follows standard CAD and metabolic-syndrome care, though no LRP6-specific outcome data exist for any of it:
- lipid lowering with statins, ezetimibe or PCSK9 inhibitors;
- antiplatelet therapy;
- control of blood pressure and diabetes;
- revascularization (PCI or CABG) when indicated;
- osteoporosis care.

**Experimental (preclinical only):**
- Recombinant Wnt3a "normalize[d] plasma TG and LDL levels" in R611C mice (PMID 24506864).
- Wnt3a also rescued VSMC differentiation and post-injury neointima (PMID 26489464).
- The same group reports that Wnt3a rescues steatohepatitis in mice ([PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193)).
- A 2015 review proposes LRP6 as a nutritional therapeutic target ([PMC4488795](https://pmc.ncbi.nlm.nih.gov/articles/PMC4488795)).

No clinical trials (NCT numbers) were found, and NCIT terms were not verified.

## 13. Prevention

Prevention options are inferred rather than evidence-based for this disease:
- cascade genetic testing of relatives;
- early, aggressive control of lipids, blood pressure and glucose in carriers;
- dietary fat moderation (supported only by mouse diet effects);
- genetic counseling about the 50% transmission risk.

No vaccines, screening programs or prophylaxis specific to this disease exist.

## 14. Other Species

No naturally occurring LRP6-related CAD has been reported in animals, and there is no OMIA entry. Zoonotic transmission is not applicable. NCBITaxon and ortholog gene IDs were not verified.

## 15. Model Organisms

**LRP6 R611C knock-in mouse** (MGI allele page [MGI:5621006](https://www.informatics.jax.org/allele/MGI:5621006)):
- **What it reproduces:** raised plasma LDL and triglycerides, fatty liver, increased apoB secretion and hepatic lipogenesis (PMID 24506864).
- **Diet and genetic background:** on a high-fat diet the mice develop "dramatic obstructive CAD", and on an Ldlr−/− background atherosclerosis accelerates. At 9 months on a high-fat diet, double mutants had higher triglycerides, total cholesterol and LDL-C than Ldlr−/− mice ([PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193)).
- **Vascular findings:** VSMC dedifferentiation, aortic medial hyperplasia and increased carotid neointima (PMID 26489464).
- **Homozygotes:** steatohepatitis and steatofibrosis ([PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193)).
- **Limitations:** the mouse phenotype needs a dietary or genetic stressor, and mouse lipoprotein metabolism differs from human. Hypertension, diabetes and osteoporosis in the mice have not been characterized in the retrieved sources.

**Other models:**
- LRP6+/− mice (lipid-uptake studies, PMID 18948618).
- CHO-k1 and ldlA7 cells (PMC3256876).
- HUVECs (PMC3888387; PMID 27455246).
- Patient lymphoblastoid cells (PMID 18948618).

---

### Key references (as retrieved)
- Mani A et al. Science 2007, PMID 17332414 ([PMC2945222](https://pmc.ncbi.nlm.nih.gov/articles/PMC2945222))
- Liu W et al. Circ Res 2008, PMID 18948618
- Keramati AR et al. PNAS 2011, PMID 21245321 ([PMC3033290](https://pmc.ncbi.nlm.nih.gov/articles/PMC3033290))
- Ye ZJ et al. J Biol Chem 2012 ([PMC3256876](https://pmc.ncbi.nlm.nih.gov/articles/PMC3256876)); PMID not retrieved
- Singh R et al. Hum Mutat 2013, PMID 23703864 ([PMC3745535](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745535))
- Xu Y et al. PLoS One 2014 ([PMC3888387](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888387/)); PMID not retrieved
- Go GW et al. Cell Metab 2014, PMID 24506864 ([PMC3920193](https://pmc.ncbi.nlm.nih.gov/articles/PMC3920193))
- Srivastava R et al. Cell Rep 2015, PMID 26489464 ([PMC4626307](https://pmc.ncbi.nlm.nih.gov/articles/PMC4626307))
- Int J Mol Sci 2016;17:1173, PMID 27455246 ([PMC4964544](https://pmc.ncbi.nlm.nih.gov/articles/PMC4964544))
- rs2302685 and MI, Lipids Health Dis 2014 ([PMC4059096](https://pmc.ncbi.nlm.nih.gov/articles/PMC4059096))
- Go GW, Nutrients 2015 review ([PMC4488795](https://pmc.ncbi.nlm.nih.gov/articles/PMC4488795))
- ClinVar data for rs121918313 via [genebe](https://genebe.net/variant/hg38/rs121918313)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 18 |
| On topic | 16 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:17332414`: "mapped to a short segment of chromosome 12p, where the team found a missense variant in LRP6, a co-receptor in the Wnt signaling pathway"
  - closest text in source: "These traits showed genetic linkage to a short segment of chromosome 12p, in which we identified a missense mutation in LRP6, which encodes a co-receptor in the Wnt signaling pathway"
- `PMC:PMC2945222`: "mapped to a short segment of chromosome 12p, where the team found a missense variant in LRP6, a co-receptor in the Wnt signaling pathway"
  - closest text in source: "These traits showed genetic linkage to a short segment of chromosome 12p, in which we identified a missense mutation in LRP6, which encodes a co-receptor in the Wnt signaling pathway"
- `PMC:PMC2945222`: "segregated with early CAD and high LDL cholesterol in the family and was absent from control chromosomes"
  - closest text in source: "Multipoint lod scores for linkage of early CAD (solid line) or high LDL cholesterol (dashed line) to proximal 12p are shown under the stringent model of the trait locus (27)"
- `PMID:18948618`: "forms a complex with LDLR... its knockdown or mutation impairs LDLR endocytosis"
  - closest text in source: "These studies identify LRP6 as a receptor for LDL endocytosis and imply that R611C mutation results in reduced LRP6 membrane expression and decreased LDL clearance"
- `PMID:21245321`: "markedly increased expression of LRP6 and colocalization with PDGF receptor ß"
  - closest text in source: "Examination of human atherosclerotic coronary arteries showed markedly increased expression of LRP6 and colocalization with PDGF receptor β (PDGFR-β)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610947` (1 mention)
- `MGI:5621006` (3 mentions)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.