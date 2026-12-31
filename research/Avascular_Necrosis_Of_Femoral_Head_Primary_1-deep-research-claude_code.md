---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T05:05:25.761334'
end_time: '2026-12-04T05:10:51.559873'
duration_seconds: 325.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Avascular Necrosis of Femoral Head, Primary, 1
  mondo_id: MONDO:0054550
  category: Mendelian
  causal_genes: COL2A1
  omim_id: OMIM:608805
  synonyms: avascular necrosis of the femoral head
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
  web_search_requests: 16
  num_turns: 25
  total_cost_usd: 1.2514172099999996
  session_id: 77a8f628-74e2-4fd1-b1d8-9db9959fffee
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 42
  retrieval_calls: 40
  assistant_text_blocks: 2
citation_count: 26
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC8178877
  relevance_assessed: 24
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 2
  labels_variant: 4
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Avascular Necrosis of Femoral Head, Primary, 1
- **MONDO ID:** MONDO:0054550 (if available)
- **Causal gene(s):** COL2A1
- **OMIM:** OMIM:608805
- **Synonyms:** avascular necrosis of the femoral head
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Avascular Necrosis of Femoral Head, Primary, 1** covering all of the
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


## Output

Getting abstracts via Europe PMC, since PubMed and the OMIM mirror blocked fetches.

I have enough material and am writing the report now.

# Avascular Necrosis of Femoral Head, Primary, 1 (ANFH1; OMIM #608805; COL2A1): Research Report

**Scope and caveats.** This report covers the Mendelian, autosomal dominant form of femoral head avascular necrosis caused by heterozygous variants in **COL2A1** (type II procollagen α1 chain, chromosome 12q13; OMIM gene 120140). It does not cover ANFH2, which is caused by **TRPV4**. It also does not cover common sporadic osteonecrosis of the femoral head (ONFH), which is linked to steroids or alcohol, except where that is needed for context. Context is labelled as such.

Three access problems limit the evidence:
- PubMed, PMC and the OMIM mirror pages blocked automated retrieval.
- Most evidence comes from Europe PMC metadata and search-result snippets. Several abstracts were available only as paraphrase, so verbatim quotes are kept short and appear only where they were retrieved.
- I could not confirm the identifier **MONDO:0054550** in any retrieved source. It is reported here as given in the request.

---

## 1. Disease Information

**Overview.** ANFH1 is a rare, familial, autosomal dominant hip disorder. Affected people develop osteonecrosis or collapse of the femoral head, usually in adolescence to mid-adulthood.

- OMIM states that it is "caused by heterozygous mutation in the COL2A1 gene (120140) on chromosome 12q13" ([OMIM 608805 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/608805); [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_608805)).
- MedGen, summarising OMIM, says the disease usually leads to "destruction of the hip joint in the third to fifth decade of life" and that "nearly one-half of patients require hip replacement before 40 years of age" ([MedGen](https://ncbi.nlm.nih.gov/medgen/1639295)).
- Familial ANFH is classed as a **type II collagenopathy** at "the mild end of spectrum." The hot-spot variant p.Gly1170Ser leads only to "milder phenotypes confined to the hip joint, without involvement of spinal or ocular abnormalities" ([PMC8178877](https://pmc.ncbi.nlm.nih.gov/articles/PMC8178877); [Spandidos MMR 2014](https://www.spandidos-publications.com/10.3892/mmr.2014.2410/download)).

**Identifiers**

| System | ID |
|---|---|
| OMIM | #608805 (ANFH1); related: #617383 ANFH2 (TRPV4); Legg-Calvé-Perthes disease (LCPD) is a COL2A1 allelic disorder |
| Orphanet | ORPHA:86820, "Familial avascular necrosis of the femoral head" ([MedGen](https://ncbi.nlm.nih.gov/medgen/909851)) |
| MONDO | MONDO:0054550 (as supplied; not verified here) |
| LOVD | Disease #00696 ([LOVD](https://databases.lovd.nl/shared/diseases/00696)) |
| ICD-10 | Not specific. The nearest codes are M87.0 (idiopathic aseptic necrosis of bone) and M87.05 (pelvis/femur); these mappings were not retrieved and should be checked |
| ICD-11 | Not specific. The nearest is FB81.x (osteonecrosis); not verified |
| MeSH | Femur Head Necrosis (D005271); descriptor not retrieved in this session |

**Synonyms:** ANFH1; familial avascular necrosis of the femoral head; inherited osteonecrosis of the femoral head; femoral head avascular necrosis; osteonecrosis of the femoral head (NORD/MedGen).

**Evidence base.** All evidence comes from case reports and pedigree studies of individual families, plus aggregated disease-level resources (OMIM, Orphanet, MedGen). No EHR or registry cohorts exist for this genetic subtype.

---

## 2. Etiology

**Primary cause.** Germline heterozygous missense variants in COL2A1. Most are glycine-to-serine substitutions in the Gly-X-Y triple-helical domain.

- **Linkage.** Chen et al. (2004) studied two Taiwanese pedigrees ([PMID 15179599](https://ouci.dntb.gov.ua/works/4OYPWDW9)).
  - They excluded three thrombophilia/hypofibrinolysis genes (protein C, protein S, PAI).
  - They mapped the disease to a ~15-cM interval on 12q13 between D12S1663 and D12S1632.
  - Search-result text reported LOD scores of 2.47 and 2.81 at D12S368 in the two pedigrees, and a best two-point LOD of 3.45 at D12S85. The abstract is reported to give a combined multipoint LOD of 6.43 under an age-dependent penetrance model; this comes from a secondhand summary only.
- **Gene identification.** Liu et al., NEJM 2005 ([PMID 15930420](https://scholars.duke.edu/publication/765035)) found COL2A1 transitions in three families, and none in the COL2A1 coding region of sporadic ANFH cases. Search-result text from the abstract states that "all the patients with familial ANFH whom we studied carried COL2A1 mutations."

**Genetic risk factors**
- Causal COL2A1 variants are listed in §4.
- **Locus heterogeneity:** TRPV4 causes ANFH2 (OMIM 617383). It was reported in a Canadian family of Greek origin with four affected siblings, carrying c.2480_2483delCCCG plus c.2486T>A, a gain-of-function change with prolonged channel opening ([OMIM 617383](https://view.ncbi.nlm.nih.gov/omim/617383); [Mah et al., J Med Genet 2016, PMC5035228](https://pmc.ncbi.nlm.nih.gov/articles/PMC5035228)).
- **COL2A1 is not a major cause of sporadic or idiopathic ONFH.** In 1,451 Japanese patients, "The c.3508G>A mutation was not found in any of the 1,451 patients," and the authors concluded "COL2A1 is unlikely to cause idiopathic ONFH" (Sakamoto et al. 2017, PMID 27183340).
- **Common-variant associations (sporadic ONFH, Chinese cohort):** SNPs in COL2A1, PPARG, RUNX2, SP7 (Osterix) and IGFBP3 were tested in 200 cases and 177 controls (PMID 28476574, Bone 2017). This is distinct from ANFH1.

**Environmental risk factors (context; not established for ANFH1).** In sporadic ONFH, the main risks are corticosteroids and alcohol, among others. Familial ANFH1 cases are described as occurring without these exposures. The TRPV4 family, for example, had "no other risk factors" ([OMIM 617383](https://view.ncbi.nlm.nih.gov/omim/617383)). Whether hip loading or activity modifies onset in COL2A1 carriers has not been studied.

**Protective factors.** None reported, genetic or environmental.

**Gene–environment interactions.** No data. Su et al. (2008) proposed that the phenotype depends on developmental timing: the same variant causes LCPD, ANFH or early osteoarthritis depending on the age at onset relative to closure of the femoral head growth plate (PMID 18512791).

---

## 3. Phenotypes

| Phenotype | Suggested HPO | Type | Onset | Frequency / notes | Source |
|---|---|---|---|---|---|
| Avascular necrosis of the femoral head | HP:0010885 (avascular necrosis of femoral head) | Radiographic sign | ~15–18 yr in the Gly1170Ser family; adult in others; a proband at 27 yr | Core feature (6/16 in the Su family) | PMID 18512791; PMID 25124518 |
| Femoral head collapse / flattening | HP:0003370 (flat capital femoral epiphysis) or HP:0003311 (coxa plana) | Radiographic | Adolescence–adulthood | ANFH cases showed partial collapse without coxa plana | PMID 24949742 |
| Legg-Calvé-Perthes-like disease | HP:0005743 (Perthes-like changes) | Radiographic/clinical | ~6–14 yr | 5/16 in the Su family; also in the Japanese (Miyamoto) and Gly630Ser families | PMID 18512791; PMID 17394019; PMID 24949742 |
| Early-onset hip osteoarthritis | HP:0008843 (hip osteoarthritis); HP:0003040 (arthropathy) | Clinical/radiographic | ~21–34 yr | 5/16 in the Su family | PMID 18512791 |
| Hip pain | HP:0030838 (hip pain) | Symptom | Variable | Typical presenting symptom (inferred from ONFH presentation; not quantified) | — |
| Limp / gait disturbance | HP:0002522; HP:0001288 | Sign | Childhood (LCP) or adult | Not quantified | — |
| Limited hip motion | HP:0008800 (limited hip movement) | Sign | Variable | Not quantified | — |
| Bilateral hip involvement | Use a laterality modifier | — | — | Frequent: "bilateral hip joint lesions affected more than three generations" | PMID 25124518 |
| Capital femoral epiphysis abnormality; acetabular roof flattening with cysts | HP:0003367 (abnormal femoral head morphology); HP:0003273 (hip dysplasia) | Radiographic | Childhood | In LCPD-presenting members of the Gly630Ser family | PMID 24949742 |

**Negative findings.** The Gly1170Ser phenotype is confined to the hip, with no spinal or ocular involvement ([Spandidos MMR 2014](https://www.spandidos-publications.com/10.3892/mmr.2014.2410/download)). This contrasts with Stickler syndrome and spondyloepiphyseal dysplasia (SED). Kannu et al. reported Perthes-like bilateral hip disease in children with novel COL2A1 variants and warned that "children who present with bilateral Perthes-like disease of the hip might have an underlying mutation in the gene encoding type II collagen" (PMID 21442341).

**Severity and progression.** The disease is progressive and ends in joint destruction. Expressivity varies within families: Miyamoto et al. described "considerable intra-familial phenotypic variation" (PMID 17394019).

**Quality of life.** No ANFH1-specific QoL data (EQ-5D, SF-36) exist. Early hip replacement (before 40 in roughly half of patients, per MedGen) implies substantial pain and mobility burden during working age.

---

## 4. Genetic / Molecular Information

**Causal gene:** COL2A1, HGNC:2200; NCBI Gene 1280; OMIM 120140; cytoband 12q13.11. Reference transcript NM_001844.5 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/)). The protein is the collagen α1(II) chain (UniProt P02458), which forms homotrimeric type II collagen in cartilage and vitreous.

**Reported variants (all germline, heterozygous, missense)**

| Variant | Exon/domain | Families / population | Phenotypes | PMID |
|---|---|---|---|---|
| c.3508G>A, p.Gly1170Ser (rs121912891; also called G1170S, and c.3665G>A in older numbering) | Exon 50, triple helix | 2 Taiwanese families (Liu 2005); Chinese 5-generation family (Su 2008); Japanese family (Miyamoto 2007); Chinese 3-generation family of 31 members (Liu 2018); Chinese 4-generation family with 10/27 affected (2020 preprint) | ANFH, LCPD, premature hip OA | 15930420; 18512791; 17394019; 29750297 |
| p.Gly717Ser (c.2149G>A by standard numbering; reported in reviews as c.2306G>A, exon 30 in older numbering) | Triple helix | Third family in Liu 2005 | ANFH | 15930420 (secondhand summary) |
| c.1888G>A, p.Gly630Ser | Exon 29, Gly-X-Y | Chinese 4-generation family, 45 members studied | LCPD and ANFH | 24949742 |
| c.1744G>A (likely p.Gly582Ser) | Triple helix | Japanese family, >3 generations | Bilateral AVN | 25124518 |
| C-propeptide missense (novel) | C-propeptide | Kannu et al. 2011 | ANFH | 21671384 (no abstract retrieved; details unverified) |
| c.3517G>A, p.Gly1173Ser | Exon 50, Gly-X-Y | Large Chinese family | ANFH | 34088323 |

- A 2021 review notes that five of the six familial ANFH variants are Gly→Ser substitutions in the triple helix, and that "Gly1170Ser is the hot spot" (found in four ANFH families) ([PMC8178877](https://pmc.ncbi.nlm.nih.gov/articles/PMC8178877)).
- Liu 2005 found Gly1170Ser on **different haplotypes** in the two Taiwanese families. This points to recurrent mutation rather than a founder effect (secondhand summary of the abstract).

**ACMG classification.** The ClinVar record for c.3508G>A was not retrieved. ClinVar Miner lists it under the COL2A1 multi-condition entry including "Avascular necrosis of femoral head, primary, 1." Repeated cosegregation and functional data support a Pathogenic classification, but this should be checked in ClinVar.

**Allele frequency.** c.3508G>A appears in gnomAD at about 0.00001 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/)).

**Functional consequence.** The likely mechanism is **dominant-negative** or structural.
- Glycine substitution in the triple helix disrupts the Gly-X-Y repeat. Molecular modelling suggested the substitution loosens the helical structure (PMID 18512791).
- In iPSC-derived cartilage, "Gly1170Ser procollagen-II is notably slow to fold and secrete," and it accumulates in the ER, but "this accumulation is not recognized by the unfolded protein response" (Yammine et al. 2024, PMID 38981683).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental Information

- No toxic, occupational, lifestyle or infectious causes are known for ANFH1.
- In sporadic ONFH the main exposures are glucocorticoids (CHEBI:24261) and ethanol (CHEBI:16236). These are useful for differential diagnosis, not as ANFH1 risk factors.
- Infectious agents: not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (inferred steps are marked)

1. A heterozygous COL2A1 Gly→Ser substitution (e.g., p.Gly1170Ser) in the triple-helical domain **leads to** delayed folding of procollagen II trimers. Mutant and normal chains mix in the same trimers, which is a dominant-negative effect. *Demonstrated in iPSC-derived cartilage (PMID 38981683) and supported by modelling (PMID 18512791).*
2. Slow folding **results in** procollagen II being retained in the ER of chondrocytes. This is an ER storage defect without a coupled UPR in human iPSC chondrocytes (PMID 38981683).
   - **Branch, homozygous mouse:** ER stress triggers the UPR, then chondrocyte apoptosis before hypertrophy, causing chondrodysplasia (Liang et al. 2014, PMID 24475193). Heterozygous mice are normal, with only mild ER stress.
3. Less, and abnormal, type II collagen is secreted into the matrix, which **leads to** mechanically weaker articular and epiphyseal cartilage in the femoral head. *Inferred; not directly measured in patients.*
4. A weaker epiphyseal and subchondral framework under the high load on the hip **leads to** subchondral microfracture, impaired endochondral ossification or remodelling, and compromised epiphyseal blood flow. *Inferred. The vascular step has not been shown for ANFH1; Chen 2004 excluded thrombophilia genes.*
5. The developmental stage at disease onset **determines** the phenotype (PMID 18512791):
   - **Branch A**, open growth plate (~6–14 yr): LCPD.
   - **Branch B**, around growth plate closure (~15–18 yr): ANFH.
   - **Branch C**, after closure (~21–34 yr): precocious hip OA.
6. Osteonecrosis or epiphyseal collapse **leads to** femoral head flattening, joint incongruity, secondary osteoarthritis, and finally joint destruction requiring arthroplasty (MedGen/OMIM).

**Checklist**

| Category | Findings |
|---|---|
| Pathways | Collagen biosynthesis and modification (Reactome R-HSA-1650814); ER protein quality control; UPR in the mouse model; BMP–SMAD1 signalling linked to faster chondrocyte hypertrophy when Col2a1 is lost (2019 follow-up in the same mouse, per search summary) |
| Cellular processes | Proteostasis failure, ER retention, chondrocyte apoptosis (mouse), abnormal endochondral ossification |
| Protein dysfunction | Triple-helix destabilisation, dominant-negative effect |
| Tissue damage | Osteonecrosis, subchondral collapse, cartilage degeneration |
| Immune system | No primary role reported |
| Omics | No transcriptomic, proteomic or metabolomic data specific to ANFH1 |

**Suggested GO terms:** collagen fibril organization (GO:0030199); endochondral ossification (GO:0001958); cartilage development (GO:0051216); response to endoplasmic reticulum stress (GO:0034976); protein folding in endoplasmic reticulum (GO:0034975); chondrocyte differentiation (GO:0002062); apoptotic process (GO:0006915).

**Suggested CL terms:** chondrocyte (CL:0000138); hypertrophic chondrocyte (CL:0000743); osteocyte (CL:0000137); osteoblast (CL:0000062); osteoclast (CL:0000092).

---

## 7. Anatomical Structures Affected

- **Organ level:** Hip joint and femoral head, part of the musculoskeletal system. No organ outside the skeleton is involved in the Gly1170Ser phenotype.
- **Tissues:** Hyaline articular cartilage, epiphyseal growth-plate cartilage, and subchondral trabecular bone.
- **Cells:** Chondrocytes (CL:0000138); osteocytes, whose necrosis defines the lesion (CL:0000137).
- **Subcellular (GO Cellular Component):** Endoplasmic reticulum lumen (GO:0005788); collagen type II trimer (GO:0005585); extracellular matrix (GO:0031012).
- **Suggested UBERON terms:** head of femur (UBERON:0002503); hip joint (UBERON:0001485); femoral head epiphysis/capital femoral epiphysis (verify ID); articular cartilage of joint (UBERON:0010996); growth plate cartilage (UBERON:0003072).
- **Laterality:** Often bilateral (PMID 25124518; Kannu, PMID 21442341).

---

## 8. Temporal Development

- **Onset:** Childhood to early adulthood, depending on phenotype: LCPD ~6–14 yr, ANFH ~15–18 yr, OA ~21–34 yr (PMID 18512791). The TRPV4 ANFH2 proband was diagnosed at age 21 (OMIM 617383). Onset is insidious and chronic.
- **Stages:** ARCO 2019 staging, developed by a 29-member Delphi panel (Yoon et al., [PMID 31866252](https://pubmed.ncbi.nlm.nih.gov/31866252/)):

| ARCO 2019 stage | Findings |
|---|---|
| I | Normal X-ray; abnormal MRI or bone scan |
| II | Abnormal X-ray; no collapse |
| IIIA | Subchondral fracture; depression ≤2 mm |
| IIIB | Depression >2 mm |
| IV | Osteoarthritis |

- **Course:** Progressive and lifelong. Joint destruction occurs in the 3rd–5th decade (MedGen). Spontaneous remission is not reported.
- **Critical period:** Closure of the femoral head growth plate appears to set the phenotype (PMID 18512791). Before collapse (ARCO I–II) is the window for joint-preserving treatment.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant (OMIM; Orphanet).
- **Penetrance:** Chen 2004 used an age-dependent penetrance model. Penetrance appears high by adulthood, but no published figure was retrieved.
- **Expressivity:** Variable (LCPD, ANFH or OA) within the same family (PMID 17394019; PMID 18512791).
- **Not reported:** anticipation, germline mosaicism, a role for consanguinity.
- **Founder effects:** None. Gly1170Ser recurs on different haplotypes and in different populations (PMID 15930420).
- **Epidemiology:**
  - Rare. Orphanet/MedGen once said "only three families identified." About six or seven COL2A1 families have been reported since, mostly Chinese, Taiwanese and Japanese.
  - No prevalence figure exists for ANFH1.
  - **Context, sporadic ONFH:** Japan's annual incidence is about 2.51 per 100,000 (1999–2008) ([Kyoto Univ. repository](https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/276576/1/os.12979.pdf)). Reviews estimate 20,000–30,000 new US cases a year, about 10% of US total hip arthroplasties ([PMC4573503](https://pmc.ncbi.nlm.nih.gov/articles/PMC4573503)).
- **Geography:** Reports are concentrated in East Asia, probably reflecting where studies were done.
- **Sex ratio:** Not reported.

---

## 10. Diagnostics

- **Imaging:**
  - MRI is the most sensitive test for early disease (ARCO stage I).
  - Plain AP and frog-leg radiographs are used for staging (PMID 31866252).
  - Radiographs in COL2A1 families show capital epiphyseal abnormalities, acetabular flattening with cysts and coxa plana in LCPD, and partial head collapse in ANFH (PMID 24949742).
- **Laboratory:** No specific biomarker. Thrombophilia studies help exclude other causes (genes excluded in PMID 15179599).
- **Genetic testing:**
  - Sequence COL2A1 (single gene, or a skeletal dysplasia panel), or use exome sequencing (as in Zhang 2021 and the 2020 preprint).
  - Consider TRPV4 if COL2A1 is negative.
  - Testing is indicated for familial, early-onset, bilateral or steroid- and alcohol-free cases.
  - CMA, karyotype, FISH, mtDNA and repeat testing are not indicated.
  - Liu 2005 suggested haplotype and sequence analysis could identify carriers before symptoms appear.
- **Pathology:** Empty osteocyte lacunae and trabecular necrosis typical of osteonecrosis. No ANFH1-specific histology was retrieved.
- **Differential diagnosis:**
  - Sporadic steroid- or alcohol-associated ONFH
  - ANFH2 (TRPV4)
  - Other type II collagenopathies with hip involvement: SED congenita, Stickler syndrome (eye and hearing findings), Namaqualand hip dysplasia, Beighton-type multiple epiphyseal dysplasia
  - Multiple epiphyseal dysplasia (COMP, MATN3)
  - Idiopathic LCPD
  - Sickle cell disease and Gaucher disease
  - Sakamoto notes that COL2A1 epiphyseal dysplasia can mimic idiopathic ONFH on radiographs (PMID 27183340).
- **Screening:** Cascade testing of relatives, with MRI surveillance of carriers, is reasonable (expert inference; no guideline). There is no newborn screening.

---

## 11. Outcome / Prognosis

- **Mortality:** No effect on life expectancy reported.
- **Morbidity:** Joint destruction in the 3rd–5th decade; about half of patients need hip replacement before age 40 (OMIM via MedGen).
- **Treatment outcomes:** Hip replacement results in ONFH are "excellent," similar to those in osteoarthritis (review, [PMC4573503](https://pmc.ncbi.nlm.nih.gov/articles/PMC4573503)). Young age means revision surgery is likely later in life.
- **Prognostic factors (general ONFH):** Collapse >2 mm (ARCO IIIB) and secondary degeneration predict failure of joint-preserving procedures. No molecular prognostic markers exist.

---

## 12. Treatment

No genotype-specific therapy exists. Management follows general ONFH principles.

| Option | Evidence / notes | Suggested NCIT term |
|---|---|---|
| Core decompression, with or without multiple small-diameter drilling or bone grafting (pre-collapse) | Grade A in a guideline table; outcomes described as "controversial" | Core Decompression (verify ID) |
| Cell-based therapy (autologous bone marrow concentrate with core decompression) | Grade B; meta-analysis of 7 studies ([PMC4940596](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4940596/)); "no clear guide on stem cell therapy" | Bone Marrow Cell Therapy |
| Osteotomy (common in Japan) | [PMC8126904](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8126904/) | Osteotomy |
| Bisphosphonates | Weak evidence (Grade I); may reduce collapse | Bisphosphonate (C1688) — verify |
| Total hip arthroplasty (post-collapse) | Grade A; first choice in advanced disease ([PMC10073660](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10073660/)) | Total Hip Arthroplasty (C51603 — verify) |
| Supportive care: analgesia, protected weight-bearing, physiotherapy | Standard practice | Physical Therapy |

- **Not available:** gene, RNA or targeted therapy for COL2A1. ER-proteostasis modulation is suggested by iPSC work but has not reached trials (PMID 38981683).
- **Clinical trial:** NCT00260897, "Molecular Genetic Study of Avascular Necrosis of the Femoral Head," is a genetic study, not a treatment trial ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT00260897)).
- **Pharmacogenomics:** None relevant.

---

## 13. Prevention

- **Primary prevention:** None for the genetic cause. Carriers are commonly advised to avoid additional ONFH risks (corticosteroids, heavy alcohol); this is expert inference, not evidence-based.
- **Secondary prevention:** Genetic counselling and early intervention are recommended for carriers (PMID 29750297, which advises they "should receive genetic counseling and early intervention for ANFH"). MRI surveillance helps catch pre-collapse disease.
- **Tertiary prevention:** Joint-preserving surgery before collapse, then arthroplasty.
- **Counselling:** 50% recurrence risk for offspring of a heterozygous parent. Prenatal or preimplantation testing is technically possible. There are no vaccines or public-health measures relevant to ANFH1.

---

## 14. Other Species / Natural Disease

- **Dogs** (*Canis lupus familiaris*, NCBITaxon:9615) get Legg-Calvé-Perthes disease, an avascular necrosis of the femoral head in toy and miniature breeds: Toy and Miniature Poodles, Miniature Pinschers, Chihuahuas, Pomeranians, Yorkshire and other terriers, Pugs ([Cornell](https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-topics/avascular-necrosis-femoral-head-legg-calve-perthes-disease-dogs); [OFA](https://ofa.org/diseases/other-phenotypic-evaluations/legg-calve-perthes/)).
  - Inheritance is unresolved. An early autosomal recessive hypothesis was proposed for toy poodles (PMID 723237).
  - **COL2A1 was tested and not associated with canine LCPD**, so the canine disease is not a natural COL2A1 model.
  - OFA runs an LCP registry.
  - I did not retrieve an OMIA entry ID.
- **Orthologs:** mouse *Col2a1* (MGI:88452; NCBI Gene 12824); dog *COL2A1*. These IDs were not retrieved in this session.
- Not zoonotic.

---

## 15. Model Organisms

| Model | Type | Recapitulation | PMID |
|---|---|---|---|
| *Col2a1* p.Gly1170Ser knock-in mouse | Knock-in, incomplete dominant | Homozygotes: chondrodysplasia via ER stress, UPR and apoptosis, with loss of the hypertrophic zone. Heterozygotes: normal, with mild ER stress. No femoral head osteonecrosis reported | 24475193 (Liang 2014, PLoS ONE) |
| Same mouse, 2019 follow-up | Knock-in | Mutant Col2a1 retained and degraded in the ER; reduced Col2a1 linked to BMP–SMAD1-driven hypertrophy | Bone Res 2019 (doi 10.1038/s41413-019-0046-y; PMID not retrieved) |
| iPSC-derived cartilage carrying Gly1170Ser (heterozygous and homozygous) | Human in vitro | ER procollagen storage without UPR | 38981683 |
| Col2-Cre β-catenin conditional KO | Genetic (not COL2A1 variant) | Reproduces glucocorticoid-associated ONFH phenotype | eLife 92469 (Xia et al. 2024) |
| Steroid-induced ONFH (rabbit, rodent) | Induced | Models sporadic ONFH, not ANFH1 | — |

**Limitations:** No model recapitulates femoral-head-limited necrosis in heterozygotes. Mouse hip biomechanics and lifespan differ from humans.

**Resources:** MGI, IMSR, MMRRC; iPSC line MCRIi019-A-6 (COL2A1 p.R719C, related precocious OA; PMID 36682125).

---

## Key Gaps

- Penetrance estimates, prevalence, sex ratio, and QoL data are lacking.
- The ClinVar classification of the variants was not retrieved.
- The exact Liu 2005 variant nomenclature and the Kannu 2011 C-propeptide variant need checking against the full texts.
- The MONDO ID could not be verified.

## Sources

**Primary studies (PMIDs)**
- 15179599 — Chen 2004, linkage to 12q13: https://ouci.dntb.gov.ua/works/4OYPWDW9
- 15930420 — Liu 2005, NEJM: https://scholars.duke.edu/publication/765035
- 17394019 — Miyamoto 2007: https://pubmed.ncbi.nlm.nih.gov/17394019/
- 18512791 — Su 2008: https://pesquisa.bvsalud.org/ses/resource/pt/mdl-18512791
- 21442341 — Kannu 2011, Perthes-like presentation
- 21671384 — Kannu 2011, C-propeptide variant
- 24949742 — Li 2014, p.Gly630Ser
- 25124518 — Kishiya 2014, c.1744G>A
- 24475193 — Liang 2014, knock-in mouse: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3903611/
- 27183340 — Sakamoto 2017, screening in idiopathic ONFH
- 28476574 — 2017 Bone, common-variant association study
- 29750297 — Liu 2018, c.3508G>A Chinese family
- 34088323 — Zhang 2021, p.Gly1173Ser: https://pmc.ncbi.nlm.nih.gov/articles/PMC8178877
- 38981683 — Yammine 2024, iPSC cartilage model
- 31866252 — Yoon, ARCO 2019 staging: https://pubmed.ncbi.nlm.nih.gov/31866252/
- 723237 — toy poodle Perthes genetics: https://pubmed.ncbi.nlm.nih.gov/723237/

**Databases and reviews**
- OMIM 608805 (mirror): https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/608805
- OMIM 617383 (ANFH2): https://view.ncbi.nlm.nih.gov/omim/617383
- MedGen: https://ncbi.nlm.nih.gov/medgen/1639295 and https://ncbi.nlm.nih.gov/medgen/909851
- LOVD disease #00696: https://databases.lovd.nl/shared/diseases/00696
- CISMeF: https://www.cismef.org/page/detail/en/MIM_PH_608805
- ClinVar Miner: https://clinvarminer.genetics.utah.edu/
- Mah et al. 2016, TRPV4: https://pmc.ncbi.nlm.nih.gov/articles/PMC5035228
- Gly1170Ser collagenopathy review: https://pmc.ncbi.nlm.nih.gov/articles/PMC2989094
- Spandidos MMR 2014: https://www.spandidos-publications.com/10.3892/mmr.2014.2410/download
- Japan ONFH incidence: https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/276576/1/os.12979.pdf
- ONFH treatment reviews: https://pmc.ncbi.nlm.nih.gov/articles/PMC4573503, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4940596/, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8126904/, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10073660/
- Canine LCPD: https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-topics/avascular-necrosis-femoral-head-legg-calve-perthes-disease-dogs and https://ofa.org/diseases/other-phenotypic-evaluations/legg-calve-perthes/
- NCT00260897: https://clinicaltrials.gov/study/NCT00260897

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 24 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMC:PMC8178877`: "milder phenotypes confined to the hip joint, without involvement of spinal or ocular abnormalities"
  - closest text in source: "The pre-operation radiographs of both patients (IV3 and IV7) showed severe collapse and deformity of the femoral heads with hip joint space narrowing and osteoarthritis"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 6 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 4 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0010885` (1 mention) - the report calls it "avascular necrosis of femoral head"; HP calls it **Avascular necrosis**
- `HP:0005743` (1 mention) - the report calls it "Perthes-like changes"; HP calls it **Avascular necrosis of the capital femoral epiphysis**, and lists "Perthes-like femoral head changes" among its other names
- `CL:0000138` (2 mentions) - the report calls it "Cells:** Chondrocytes"; CL calls it **chondrocyte**
- `UBERON:0002503` (1 mention) - the report calls it "Suggested UBERON terms:** head of femur"; UBERON calls it **greater trochanter**, and lists "greater trochanter of femur" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.

35 of 38 terms resolved to a current term; the rest could not be looked up either way.