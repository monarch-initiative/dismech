---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T04:18:12.283398'
end_time: '2026-12-28T04:25:23.092717'
duration_seconds: 430.82
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Short Stature Due to GHSR Deficiency
  mondo_id: MONDO:0014403
  category: Mendelian
  causal_genes: GHSR
  omim_id: OMIM:615925
  synonyms: ghrelin receptor deficiency; short stature due to growth hormone secretagogue
    receptor deficiency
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
  web_search_requests: 5
  num_turns: 14
  total_cost_usd: 1.0778154199999999
  session_id: 55fe4571-97b3-4026-b0ab-f79a22369bff
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 107
  retrieval_calls: 105
  assistant_text_blocks: 3
citation_count: 12
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 7
  relevance_assessed: 17
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 2
  not_configured_terms:
  - OMIM:615925
  - ORPHA:314811
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Short Stature Due to GHSR Deficiency
- **MONDO ID:** MONDO:0014403 (if available)
- **Causal gene(s):** GHSR
- **OMIM:** OMIM:615925
- **Synonyms:** ghrelin receptor deficiency; short stature due to growth hormone secretagogue receptor deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Short Stature Due to GHSR Deficiency** covering all of the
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

Status: I have the main PMIDs for GHSR short stature. Next I'm pulling the full abstracts and the mouse-model data.

**Abstract quotes (each 125 characters or fewer, verbatim from the abstractText fields)**

**PMID 16511605** (Pantel 2006)
- "We report the identification of a GHSR missense mutation that segregates with short stature within 2 unrelated families."
- "selectively impairs the constitutive activity of the GHSR, while preserving its ability to respond to ghrelin."
- "discloses an unusual pathogenic mechanism of growth failure in humans."

**PMID 19789204** (Pantel 2009)
- "whereas both its ability to respond to ghrelin and its cell surface expression are preserved."
- "These data, which describe the first case of recessive partial isolated GH deficiency due to GHSR mutations"

**PMID 21084395** (Inoue 2011)
- "Four novel heterozygous GHSR1A mutations were identified (ΔQ36, P108L, C173R, and D246A)."
- "The cumulative frequency of these putative functional mutations was significantly higher in the patient group"
- "Our results suggest that GHSR1A mutations contribute to the genetic etiology of SS in the Japanese population."

**PMID 21646290** (Pugliese-Pires 2011)
- "Functional studies revealed that two of these variations (p.Ser84Ile and p.Val182Ala) result in a decrease in basal activity"
- "This is the first report of GHSR mutations in patients with CDGP."
- "abnormalities in ghrelin receptor function may influence the phenotype of individuals with CDGP."

**PMID 39785833** (Punt 2025)
- "Ten different variants were identified, of which 6 were novel."
- "Nine patients received GH treatment, showing a height gain of 0.9 ± 0.4 SDS after 1 year"
- "a uniquely large group of children with short stature carrying GHSR variants"

**PMID 32339772** (Torz 2020)
- "Although the A203E mutation does not block ghrelin-evoked signaling as assessed using in vitro and ex vivo models,"
- "During a 7-d 60% caloric restriction regimen, GHSR-A203E mice lacked the usual marked rise in plasma GH"
- "The GHSR-A203E mutation also blunts GH release, and in aged mice leads to reduced body length and femur length"

**PMID 15070777** (Sun 2004)
- "acute treatment of Ghsr-null mice with ghrelin stimulated neither GH release nor food intake"
- "Ghsr-null mice are not dwarfs; their appetite and body composition are comparable to that of wild-type littermates."
- "Our results suggest that chronic treatment with ghrelin antagonists will have little effect on growth or appetite."

**PMID 16511600** (Holst 2006, commentary on 16511605)
- "a selective loss of constitutive activity without affecting ghrelin affinity, potency, or efficacy"
- "a syndrome characterized not only by short stature, but also by obesity that apparently develops during puberty."

**Punt 2025 full text (PMC12012706)**

Source note: the fetch returned verbatim text for roughly the first 79,800 of 158,520 characters, which covers Methods, Results, Tables 1 to 3, and most of the Discussion. The rest was returned only as a model-extracted summary. I have not used that summary. Its quoted "Leu90Pro" line does not appear in the verbatim text, and its claim that the Results section was missing is wrong.

*GHSR variants (Table 2, verbatim cDNA and protein pairs)*

| Patients | cDNA | Protein | Table 2 class | Function (Discussion) |
|---|---|---|---|---|
| 26 | c.174C>G | p.(Ile58Met) | VUS | Equivocal; excluded from clinical analysis |
| 1 | c.319del | p.(Arg107Glyfs*31) | LP (frameshift) | Complete LoF |
| 2 | c.351A>T | p.(Lys117Asn) | VUS | Partial LoF |
| 3-8 | c.422G>C | p.(Arg141Pro) | VUS | Complete LoF |
| 9 | c.578G>A | p.(Trp193*) | LP (nonsense) | Complete LoF |
| 10-21 | c.611C>A | p.(Ala204Glu) | VUS | Partial LoF |
| 22 | c.709A>T | p.(Arg237Trp) | VUS | Partial LoF |
| 23 | c.811G>C | p.(Ala271Pro) | VUS | Partial LoF |
| 24 | c.837C>A | p.(Phe279Leu) | VUS | Partial LoF |
| 25 | c.1049C>G | p.(Thr350Ser) | VUS | Partial LoF |

The Discussion states that all VUS are reclassified as likely pathogenic and the two LP variants as pathogenic. Two other-gene VUS were found: ACAN in patient 1 and COMP in patient 20.

*Inheritance and segregation*
- Both parents were genetically evaluated in 17 of 23 families.
- In 7 families the variant segregated with short stature. The affected parent's height was −1.5 to −2.0 SDS (n = 3) or below −2.0 SDS (n = 4).
- In 10 families, short stature was absent in parents with or without the variant. Parent heights were −1.4 to 1.1 SDS (with variant) and −1.5 to 1.0 SDS (without variant).
- In 2 families, several siblings were short and carried p.(Ala204Glu). In one of them neither parent was short. In the other, parents were not genetically evaluated.
- Possible constitutional delay of growth and puberty was reported anecdotally in the fathers of patients 3, 5 and 7, all carrying p.(Arg141Pro). The father of patient 3 had height −3.7 SDS at age 16.
- The Discussion says segregation or prior GH use occurred in "5 of 17 families." This conflicts with the 7 families in the Results.
- The authors describe incomplete penetrance, and the reason is unknown.

*Clinical features (Table 1, n = 25 analysed; one excluded)*
- Sex: 18 boys and 7 girls. Age 8.0 ± 3.2 years (range 4.0-15.1).
- Preterm birth: 14% (21 with data; patients 6, 13 and 20). Five were born SGA.
- Birth weight SDS: −0.6 ± 1.2 (n = 22). Birth length SDS: −1.3 ± 1.4 (n = 16). The text says birth length was generally normal.
- Height SDS at evaluation: −2.8 ± 0.5 (n = 25), range −4.1 to −1.9.
- IGF-I SDS: −1.6 ± 0.7 (n = 25), range −2.7 to 0.3. IGFBP-3 SDS: −1.0 ± 0.8 (n = 15).
- GH peak (maximum on arginine or clonidine test): 18.7 ± 6.5 µg/L (n = 15). Individual peaks 10.8 to 32.7 µg/L. All showed a sufficient or exaggerated response.
- BMI SDS: −0.6 ± 1.0 (n = 25), range −2.6 to 2.1. BMI SDS at age 2 (n = 12): −1.1 ± 1.4.
- Appetite: failure to thrive with low appetite in 4 patients (1, 4, 6, 7), about 16% (n = 25). Patients 6 and 7 received short-term nasogastric feeding.
- Puberty: 12 started puberty at a normal age (7 boys at 10.0-13.5 years; 5 girls at 11.0-12.4 years). 11 were still prepubertal at last evaluation. No patient is described as having delayed puberty, apart from the fathers noted above.
- Developmental delay: 8% (2 patients, IQ 55 and 57). Mild dysmorphic features: 20%.

*GH treatment (Table 3 and Results; n = 9)*
- Seven were prepubertal at start. Mean starting dose 0.034 ± 0.006 mg/kg/day.
- After 1 year: height gain 0.9 ± 0.4 SDS. The text gives a range of 0.5-1.6, but Table 3 lists 0.4 for patient 2. PAH gain 1.0 ± 0.7 SDS. Height velocity +4.6 cm/yr (range +3.5 to +6.6).
- After 2 years: height gain 1.5 ± 0.4 SDS. The text says n = 6, but Table 3 lists only five values (1.1, 1.4, 2.1, 1.6, 1.2). The abstract says n = 5.
- Adult height (patients 4 and 11): final height SDS −0.6 and −1.7. That is 1.9 and 1.7 SDS above height at start.

Sources read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12012706/fullTextXML (offset 0 and offset 39913). The abstract for PMID 39785833 is also in the Europe PMC record already read earlier.

# Short stature due to GHSR deficiency (MONDO:0014403): research report

**How I approached it:** I researched the disease linked to MONDO:0014403 / OMIM:615925, whose causal gene is GHSR (HGNC:4267). The search focused on PubMed and Europe PMC records, the EBI OLS ontology lookups, HGNC and NCBI Gene. Some sources were not retrieved: ICD-10/11, MeSH, ClinVar, gnomAD, OMIA and ClinicalTrials.gov. Sections that depend on them say so. Every quote is verbatim from the abstract or full text and is 125 characters or fewer.

---

## 1. Disease information

**What it is.** The gene is **GHSR**, the growth hormone secretagogue receptor, also called the ghrelin receptor (HGNC:4267, chromosome 3q26.31, NCBI Gene 2693, gene OMIM 601898, UniProt Q92847; [HGNC REST](https://rest.genenames.org/fetch/symbol/GHSR)).

MONDO defines the disease as "a rare, genetic, endocrine growth disease, resulting from growth hormone secretagogue receptor (GHSR) deficiency, characterized by postnatal growth delay that results in short stature (less than -2 SD)" ([OLS MONDO:0014403](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014403)). The pituitary usually looks normal, although anterior pituitary hypoplasia has been reported ([NORD/MONDO summary](https://rarediseases.org/mondo-disease/short-stature-due-to-ghsr-deficiency); [MedGen](https://https.ncbi.nlm.nih.gov/medgen/C4707848?cmd=HTOff)).

**Identifiers** (from MONDO cross-references):

| Resource | ID |
|---|---|
| MONDO | MONDO:0014403 (short stature due to GHSR deficiency) |
| OMIM | 615925 |
| Orphanet | ORPHA:314811 |
| UMLS | C5887324 |
| MedGen | 1857733 |
| GARD | 0017436 |
| SNOMED CT | 766817004 |
| ICD-10 / ICD-11 / MeSH | Not retrieved in this session |

The related parent concept is MONDO:0000050 (isolated congenital growth hormone deficiency).

**Synonyms:** ghrelin receptor deficiency; short stature due to growth hormone secretagogue receptor deficiency; "growth hormone deficiency, isolated partial"; GHDP.

**Data source type:** The knowledge comes from aggregated published case reports, family studies and case series of individual patients. There are no registry or EHR-based datasets.

## 2. Etiology

**Causal factors.** The disease is genetic. It is caused by germline loss-of-function variants in GHSR. These variants mainly abolish or reduce the receptor's **ligand-independent (constitutive) activity**, while the response to ghrelin is often kept.

- The founding report (Pantel et al., 2006, PMID 16511605) found the missense variant p.Ala204Glu (c.611C>A). The paper says: "We report the identification of a GHSR missense mutation that segregates with short stature within 2 unrelated families." It also says the variant "selectively impairs the constitutive activity of the GHSR, while preserving its ability to respond to ghrelin."
- The accompanying commentary (Holst & Schwartz, PMID 16511600) describes "a selective loss of constitutive activity without affecting ghrelin affinity, potency, or efficacy."

**Genetic risk factors.**

- *Biallelic variants (recessive):* The paper says: "These data, which describe the first case of recessive partial isolated GH deficiency due to GHSR mutations" (Pantel et al., 2009, PMID 19789204). The patient was compound heterozygous for p.Trp2* and p.Arg237Trp. The missense allele partially reduces constitutive activity "whereas both its ability to respond to ghrelin and its cell surface expression are preserved."
- *Heterozygous variants:*
  - Japanese cohort (Inoue et al., 2011, PMID 21084395): "Four novel heterozygous GHSR1A mutations were identified (ΔQ36, P108L, C173R, and D246A)." The cumulative frequency of functional variants was higher in patients than in controls (4.72% vs 0.53%, as reported in the abstract). The paper says: "Our results suggest that GHSR1A mutations contribute to the genetic etiology of SS in the Japanese population."
  - Dutch case series (Punt et al., 2025, PMID 39785833): 26 children with heterozygous variants. "Ten different variants were identified, of which 6 were novel."
- *Constitutional delay of growth and puberty (CDGP):* Pugliese-Pires et al. (2011, PMID 21646290) found five heterozygous variants, all in CDGP patients. The paper says: "Functional studies revealed that two of these variations (p.Ser84Ile and p.Val182Ala) result in a decrease in basal activity." Separately, GHSR was among "6 likely pathogenic variants (TYMP, DPF2, KMT2C, TP63, MC3R, GHSR)" in self-limited delayed puberty (Rezende et al., 2025, PMID 40193575).
- *Negative or conflicting studies:* No conclusive effect on short normal stature or weight in German cohorts (Wang et al., 2004, PMID 14715843). No protein-altering GHSR changes in 98 Israeli children (Hess et al., 2012, PMID 22876551). Together these suggest GHSR causes only a small fraction of idiopathic short stature.

**Environmental risk factors, protective factors and gene–environment interactions.** No environmental risk factor, protective genetic variant or protective environmental factor has been described for this monogenic disorder. One mouse study on gene–environment interaction exists: during 60% caloric restriction, "GHSR-A203E mice lacked the usual marked rise in plasma GH" (Torz et al., 2020, PMID 32339772). This suggests that receptor deficiency mainly matters under nutritional stress. That is mouse evidence and has not been shown in humans.

## 3. Phenotypes

Frequencies below come from Punt et al. (2025, PMID 39785833; n = 25 analysed; full text PMC12012706) unless noted.

| Phenotype | HPO term | Type | Frequency / detail | Onset / course |
|---|---|---|---|---|
| Short stature (proportionate) | HP:0004322 (Short stature); HP:0003508 (Proportionate short stature) | Physical sign | 25/25 (100%; ascertainment criterion). Height SDS −2.8 ± 0.5 (range −4.1 to −1.9) | Postnatal/childhood; stable relative deficit, can improve with GH |
| Postnatal growth delay | HP:0008897 (Postnatal growth retardation) | Sign | Core MONDO feature. Birth weight SDS −0.6 ± 1.2 and birth length generally normal | Postnatal onset |
| Low IGF-I | HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) | Laboratory | Mean IGF-I SDS −1.6 ± 0.7 (range −2.7 to 0.3); IGFBP-3 SDS −1.0 ± 0.8 (n = 15) | Childhood |
| Normal or exaggerated stimulated GH | — (note: *not* HP:0000824) | Laboratory | Peak 18.7 ± 6.5 µg/L (n = 15), all sufficient | — |
| Partial isolated GH deficiency (recessive case) | HP:0034323 (Reduced circulating growth hormone concentration) | Laboratory | Reported in the compound heterozygous case (PMID 19789204) | Childhood |
| Failure to thrive / low appetite | HP:0001508 (Failure to thrive); HP:0004396 (Poor appetite) | Symptom | 4/25 (~16%). Two needed short-term nasogastric feeding | Infancy/childhood |
| Low-normal BMI | HP:0045082 (Decreased body mass index) | Sign | BMI SDS −0.6 ± 1.0. At age 2, −1.1 ± 1.4 (n = 12) | Early childhood |
| Delayed puberty / CDGP | HP:0000823 (Delayed puberty) | Sign | Present in CDGP cohorts (PMID 21646290) and anecdotally in some carrier fathers (Punt). Puberty timing was normal in the 12 Punt patients who had started puberty | Adolescence |
| Obesity (puberty-onset) | HP:0001513 (Obesity) | Sign | Reported in some A204E families. The commentary describes "obesity that apparently develops during puberty" (PMID 16511600) | Adolescence; variable |
| Anterior pituitary hypoplasia | HP:0010627 (Anterior pituitary hypoplasia) | Imaging | Occasional (MedGen/NORD summaries) | — |
| Developmental delay / mild dysmorphism | — | Sign | 8% and 20% in Punt. Causality is uncertain, and other-gene VUS were found | — |

**Severity:** Mild to moderate, with variable expressivity.

**Quality of life:** No disease-specific QoL data (EQ-5D, SF-36) were found. The impact is presumed to be that of short stature and feeding difficulties.

## 4. Genetic / molecular information

**Causal gene:** GHSR, HGNC:4267. It encodes a class A G protein-coupled receptor; the functional isoform is GHS-R1a. Molecular function is GO:0001616 (growth hormone secretagogue receptor activity).

**Reported pathogenic or likely pathogenic variants** (germline only):

| Variant (protein) | cDNA | Type | Zygosity | Function | Source |
|---|---|---|---|---|---|
| p.Ala204Glu | c.611C>A | Missense (ECL2) | Het (AD families); recurrent in 12 Punt patients | Loss of constitutive activity, reduced surface expression; ghrelin response kept; partial LoF | PMID 16511605; 39785833 |
| p.Trp2* | — | Nonsense | Compound het | Null | PMID 19789204 |
| p.Arg237Trp | c.709A>T | Missense | Compound het / het | Partial loss of constitutive activity | PMID 19789204; 39785833 |
| p.Gln36del, p.Pro108Leu, p.Cys173Arg, p.Asp246Ala | — | In-frame deletion / missense | Het | "varying functional consequences" (LoF) | PMID 21084395 |
| p.Ser84Ile, p.Val182Ala | — | Missense | Het (CDGP) | Reduced basal activity, partly from lower surface expression | PMID 21646290 |
| p.Arg107Glyfs*31 | c.319del | Frameshift | Het | Complete LoF (pathogenic) | PMID 39785833 |
| p.Trp193* | c.578G>A | Nonsense | Het | Complete LoF (pathogenic) | PMID 39785833 |
| p.Arg141Pro | c.422G>C | Missense | Het (6 patients) | Complete LoF | PMID 39785833 |
| p.Lys117Asn, p.Ala271Pro, p.Phe279Leu, p.Thr350Ser | c.351A>T, c.811G>C, c.837C>A, c.1049C>G | Missense | Het | Partial LoF | PMID 39785833 |
| p.Ile58Met | c.174C>G | Missense | Het | Equivocal (VUS) | PMID 39785833 |

**Classification:** Punt et al. initially classed the missense variants as VUS. After functional studies, the Discussion reclassifies them as likely pathogenic, and the two truncating variants as pathogenic (PMC12012706). ClinVar and ClinGen entries were not retrieved.

**Allele frequency:** In Inoue et al., functional variants were found in 0.53% of controls. Specific gnomAD frequencies and constraint metrics were not retrieved.

**Functional consequence:** Loss of function through haploinsufficiency or reduced constitutive signalling. No gain-of-function or dominant-negative mechanism is established.

**Modifier genes:** None established. Punt found co-occurring VUS in ACAN and COMP in two patients, which could act as oligogenic contributors. Reviews: Wang & Tao, 2016 (PMID 27288828) and Mear et al., 2013 (PMID 23754971).

**Epigenetics / chromosomal abnormalities:** None reported. No data were found in DECIPHER-type sources; these were not retrieved.

## 5. Environmental information

There are no known toxic, infectious or lifestyle causes. Nutrition interacts with the ghrelin–GH axis: in the mouse model, the GH rise during caloric restriction was lost (PMID 32339772). A 2025 mouse paper is titled "Meal-feeding promotes skeletal growth by ghrelin-dependent enhancement of growth hormone rhythmicity" (PMID 40168099; abstract not reviewed). There are no infectious agents.

## 6. Mechanism / pathophysiology

**Causal chain**

1. A germline GHSR loss-of-function variant (heterozygous, or biallelic in rare cases) **leads to** a GHS-R1a protein with reduced cell-surface expression and/or loss of ligand-independent constitutive signalling. This is shown *in vitro* (PMID 16511605, 21646290, 21084395, 39785833).
   - **Branch A:** Missense variants such as A204E selectively abolish constitutive activity while the ghrelin response is preserved.
   - **Branch B:** Truncating variants (W2*, R107Gfs*31, W193*) abolish all receptor function.
2. Loss of tonic GHSR signalling in hypothalamic and pituitary cells **results in** reduced pulsatile GH secretion. In mice, "The GHSR-A203E mutation also blunts GH release" (PMID 32339772). In humans this step is inferred from low IGF-I and partial GH deficiency, because stimulated GH peaks are usually normal.
   - The receptor normally couples to Gq/11 and phospholipase C: GO:0007200 (phospholipase C-activating G protein-coupled receptor signaling pathway) and GO:0007186 (G protein-coupled receptor signaling pathway). This coupling was not studied directly in this session.
3. Reduced spontaneous GH secretion **leads to** lower hepatic IGF-I production. This is shown in humans as IGF-I SDS −1.6 (PMID 39785833). Relevant GO terms: GO:0030252 (growth hormone secretion), GO:0060123 (regulation of growth hormone secretion), GO:0048009 (insulin-like growth factor receptor signaling pathway).
4. Low GH/IGF-I action at the growth plate **results in** reduced linear growth and proportionate postnatal short stature (GO:0048589, developmental growth). In mice, aged mutants show "reduced body length and femur length" (PMID 32339772).
5. **Parallel branch (appetite):** Loss of GHSR signalling in hypothalamic feeding circuits **may lead to** poor appetite and failure to thrive in a subset of patients (~16%). Relevant GO terms: GO:0032100 (positive regulation of appetite), GO:0008343 (adult feeding behavior). This is inferred; A203E mice show blunted ghrelin-induced feeding. Some families instead show puberty-onset obesity (PMID 16511600), so the metabolic branch varies.
6. **Parallel branch (puberty):** Through an unknown mechanism (inferred), reduced GHSR activity may contribute to constitutional delay of growth and puberty (PMID 21646290, 40193575).

**Upstream vs downstream:** Receptor dysfunction is upstream. GH and IGF-I deficiency come next, and growth-plate effects are furthest downstream. A key nuance: ghrelin-null and Ghsr-null mice "are not dwarfs" (PMID 15070777). This indicates that constitutive activity, rather than ghrelin-evoked signalling, is what matters for growth in humans.

**Cell types:** CL:0000295 (somatotropin secreting cell); CL:0000540 (neuron), meaning hypothalamic arcuate neurons. No generic CL term for hypothalamic neuron was found.

**Subcellular:** GO:0005886 (plasma membrane). Several variants reduce surface trafficking.

**Molecular profiling:** No transcriptomic, proteomic, metabolomic, single-cell or CRISPR data specific to this disease were found. Structural work exists on GHSR ligand recognition (PMID 40542284), but it was not reviewed for variant effects.

## 7. Anatomical structures affected

- **Primary:** UBERON:0001898 (hypothalamus), UBERON:0001932 (arcuate nucleus of hypothalamus), UBERON:0000007 (pituitary gland) / UBERON:0002196 (adenohypophysis). The endocrine system is the main system involved.
- **Downstream:** UBERON:0002107 (liver), the source of IGF-I. UBERON:0002516 (epiphyseal plate), where linear growth happens. The skeletal system as a whole.
- **Ligand source:** UBERON:0000945 (stomach), which secretes ghrelin (GO:0036321, ghrelin secretion). The stomach itself is not structurally affected.
- **Laterality:** Not applicable. Effects are systemic and symmetric.

## 8. Temporal development

- **Onset:** Postnatal, in childhood; birth size is mostly normal. The age at evaluation in Punt was 4.0–15.1 years. Onset is insidious.
- **Course:** Chronic and lifelong, with a stable height deficit. No staging system exists.
- **Remission:** Partial catch-up happens with GH treatment (see §12). Spontaneous catch-up may occur in carriers with a CDGP-like course; that is inferred from CDGP association.
- **Critical period:** Childhood before epiphyseal fusion is the window for GH therapy.

## 9. Inheritance and population

- **Inheritance:** Both patterns are reported.
  - Autosomal dominant with incomplete penetrance, HP:0000006 (Autosomal dominant inheritance). Evidence: A204E families and most heterozygous cases.
  - Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Evidence: one compound heterozygous case.
  - MedGen lists AR, while PanelApp Australia lists monoallelic and biallelic inheritance ([PanelApp](https://panelapp-aus.org/panels/3631/gene/GHSR/)).
- **Penetrance and expressivity:** Penetrance is incomplete. In Punt, the variant segregated with short stature in 7 families. In 10 families, carrier parents had heights of −1.4 to +1.1 SDS. The authors note the cause is unknown. Expressivity is variable.
- **Anticipation, germline mosaicism, consanguinity:** None reported.
- **Prevalence:** Unknown. Only a few dozen cases have been published. Orphanet prevalence data were not retrieved.
- **Populations:** French/Moroccan families (Pantel 2006), Japanese (Inoue 2011), Brazilian (Pugliese-Pires 2011) and Dutch (Punt 2025). p.Ala204Glu recurs across populations, but no founder-effect study exists.
- **Sex ratio:** Punt had 18 boys and 7 girls. This likely reflects a referral bias toward boys and is not a true difference.

## 10. Diagnostics

- **Laboratory:**
  - IGF-I and IGFBP-3 are low or low-normal.
  - GH stimulation tests (arginine, clonidine) usually give normal or exaggerated peaks (PMID 39785833). The recessive case showed partial GH deficiency.
  - Spontaneous overnight GH profiling has not been retrieved as a validated test for this disease.
  - **Caution (inference):** Macimorelin is an approved oral GHSR agonist (CHEBI:748011 (macimorelin); PMID 40542284 title). A GH stimulation test that uses a GHSR agonist could, in theory, be affected by receptor variants. This has not been studied.
- **Imaging:** Pituitary MRI is usually normal, with occasional anterior pituitary hypoplasia. Bone age may be delayed (HP:0002750, Delayed skeletal maturation; extrapolated from CDGP).
- **Genetic testing:** Short-stature or GH-deficiency multigene panels include GHSR (PanelApp Australia), as does exome sequencing (NCIT:C101295, Whole Exome Sequencing). Single-gene testing, CMA, karyotype, FISH, mtDNA and repeat-expansion tests are not relevant to this diagnosis. Interpreting missense variants needs functional assays of constitutive activity.
- **Clinical criteria:** There are no formal criteria. Suggested profile: height < −2 SDS, low IGF-I, normal stimulated GH, and a heterozygous or biallelic GHSR LoF variant.
- **Differential diagnosis:** idiopathic short stature, familial short stature, CDGP, GH1/GHRHR isolated GH deficiency, GH insensitivity (GHR, STAT5B, IGFALS), and ACAN-related short stature.
- **Screening:** No newborn or population screening. Cascade testing of relatives is possible.

## 11. Outcome / prognosis

- **Survival and life expectancy:** No data. Life expectancy is presumed normal, since there is no reported mortality.
- **Morbidity:** Short stature and feeding difficulty in some patients. Developmental delay was seen in 2 of 25 Punt patients, but causality is uncertain.
- **Adult height:** Two GH-treated Punt patients reached −0.6 and −1.7 SDS. Untreated adult heights in carrier parents ranged widely, down to −3.7 SDS in one carrier father at age 16.
- **Prognostic factors / biomarkers:** None validated. Complete vs partial LoF has not been shown to predict severity.

## 12. Treatment

- **Recombinant GH (somatropin):** NCIT:C837 (Somatropin); CHEBI:37845 (growth hormone).
  - "Nine patients received GH treatment, showing a height gain of 0.9 ± 0.4 SDS after 1 year" (PMID 39785833). After 2 years the gain was 1.5 ± 0.4 SDS (n = 5).
  - Mean starting dose was 0.034 mg/kg/day. Height velocity increased by +4.6 cm/yr.
  - The authors conclude that the good response supports GHSR's role in GH secretion. A 2023 ESPE abstract notes that long-term adult-height data are needed ([ESPE 2023](https://abstracts.eurospe.org/hrp/0097/abstracts/free-communications/growth-and-syndromes-to-include-turner-syndrome/hrp0097fc43/)).
  - GH-specific adverse events in this group were not reported in the material reviewed.
- **Nutritional support:** Short-term nasogastric feeding was used in 2 patients with failure to thrive.
- **Ghrelin agonists:** CHEBI:754417 (anamorelin), CHEBI:748011 (macimorelin). They are theoretically less useful because the defect is in constitutive activity, and agonist response is often kept. No clinical use has been reported for this disease. Specific inverse-agonist or constitutive-activity-restoring therapies do not exist.
- **Gene, cell or RNA therapy, surgery, pharmacogenomics:** None.
- **Clinical trials:** ClinicalTrials.gov was not searched in this session, and no NCT identifiers were retrieved.
- **Counseling:** NCIT:C15240 (Genetic Counseling).

## 13. Prevention

Primary prevention is not applicable. Secondary prevention means finding cases early, through genetic testing of short children with low IGF-I and normal GH peaks, so that GH can start before growth plates fuse. Tertiary prevention means nutritional support for poor appetite. Genetic counseling should explain AD inheritance with incomplete penetrance (50% transmission risk for heterozygotes) and the rare AR form. There are no vaccines, public-health measures or prophylaxis.

## 14. Other species / natural disease

**Orthologs** (NCBI Gene):

| Species | Gene ID |
|---|---|
| NCBITaxon:10090 (Mus musculus), *Ghsr* | 208188 |
| NCBITaxon:10116 (Rattus norvegicus), *Ghsr* | 84022 |
| Chicken, GHSR | 378911 |
| Dog, GHSR | 100101479 |

No zebrafish ortholog came up in the NCBI search.

No naturally occurring GHSR-deficiency disease in animals was found. OMIA was not queried directly. A literature search for livestock GHSR polymorphisms gave no GHSR-specific growth disorder in the first results. There is no zoonotic relevance.

## 15. Model organisms

- ***Ghsr*-null mice** (Sun et al., 2004, PMID 15070777):
  - Ghrelin "stimulated neither GH release nor food intake."
  - "Ghsr-null mice are not dwarfs; their appetite and body composition are comparable to that of wild-type littermates." Mature null mice have modestly reduced IGF-1 and body weight.
  - **Recapitulation is poor** for the short-stature phenotype.
- **GHSR-A203E knock-in mice** (the mouse equivalent of human A204E; Torz et al., 2020, PMID 32339772):
  - "Although the A203E mutation does not block ghrelin-evoked signaling as assessed using in vitro and ex vivo models," the mutation ablates constitutive activity and blunts GH release.
  - It produces reduced body and femur length in aged mice and a loss of the GH rise during caloric restriction.
  - **This is the best model of the human disease.** Its limitation is a late-onset, mild growth phenotype.
- **Rats:** GHSR-hyperresponsive rats exist (PMID 41689292), but they model the opposite direction. No rat deficiency model specific to stature was confirmed.
- **In vitro:** Heterologous HEK293/COS cell assays of basal (constitutive) and ghrelin-stimulated signalling and surface expression are used in all human variant studies. The authors caution that these may not reflect in vivo effects (PMID 21646290).
- **Resources:** MGI/IMSR entries were not retrieved.

---

### Key references (retrieved this session)

- PMID 16511605: Pantel et al., J Clin Invest 2006 (A204E, founding report)
- PMID 16511600: Holst & Schwartz, J Clin Invest 2006 (commentary)
- PMID 19789204: Pantel et al., J Clin Endocrinol Metab 2009 (recessive partial isolated GH deficiency)
- PMID 21084395: Inoue et al., J Clin Endocrinol Metab 2011 (Japanese cohort)
- PMID 21646290: Pugliese-Pires et al., Eur J Endocrinol 2011 (CDGP)
- PMID 39785833: Punt et al., J Clin Endocrinol Metab 2025 (26-patient series, GH response; PMC12012706)
- PMID 32339772: Torz et al., Mol Metab 2020 (A203E mouse)
- PMID 15070777: Sun et al., PNAS 2004 (Ghsr-null mouse)
- PMID 14715843: Wang et al. 2004; PMID 22876551: Hess et al. 2012 (negative cohorts)
- PMID 27288828 and PMID 23754971 (reviews); PMID 40193575 (delayed puberty)

**Web sources:** [JCI article](https://www.jci.org/articles/view/25303/figure/1) · [PubMed 19789204](https://pubmed.ncbi.nlm.nih.gov/19789204/) · [PMC12012706](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12012706/) · [Endocrine Society summary](https://www.endocrine.org/journals/jcem/lof-ghsr-variants) · [NORD/MONDO](https://rarediseases.org/mondo-disease/short-stature-due-to-ghsr-deficiency) · [MedGen](https://https.ncbi.nlm.nih.gov/medgen/C4707848?cmd=HTOff) · [PanelApp Australia](https://panelapp-aus.org/panels/3631/gene/GHSR/) · [ESPE 2023 abstract](https://abstracts.eurospe.org/hrp/0097/abstracts/free-communications/growth-and-syndromes-to-include-turner-syndrome/hrp0097fc43/) · [Brazilian thesis](https://teses.usp.br/teses/disponiveis/5/5135/tde-13012012-092537/en.php) · [OLS MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014403) · [HGNC](https://rest.genenames.org/fetch/symbol/GHSR)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 17 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:615925` (1 mention)
- `ORPHA:314811` (1 mention), reported as "Orphanet"

45 of 48 terms resolved to a current term; the rest could not be looked up either way.
