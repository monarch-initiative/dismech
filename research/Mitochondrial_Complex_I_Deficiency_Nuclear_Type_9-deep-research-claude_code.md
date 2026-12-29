---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:20.775056'
end_time: '2026-12-23T22:36:08.372202'
duration_seconds: 467.6
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex I Deficiency, Nuclear Type 9
  mondo_id: MONDO:0032615
  category: Mendelian
  causal_genes: NDUFS6
  omim_id: OMIM:618232
  synonyms: MC1DN9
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
  web_search_requests: 5
  num_turns: 22
  total_cost_usd: 1.8363672000000002
  session_id: ab3fdc79-3400-48a0-a307-ff8459c0e562
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 76
  retrieval_calls: 72
  assistant_text_blocks: 9
citation_count: 8
reference_validation:
  total_references: 25
  verified: 22
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.12
  relevance_assessed: 22
  on_topic: 14
  unresolved_references:
  - DOI:10.1172/JCI20683
  - DOI:10.1038/ejhg.2009.24
  - DOI:10.1007/s00018-026-06169-2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 28
  not_configured: 2
  not_configured_terms:
  - OMIM:618232
  - ORPHA:2609
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex I Deficiency, Nuclear Type 9
- **MONDO ID:** MONDO:0032615 (if available)
- **Causal gene(s):** NDUFS6
- **OMIM:** OMIM:618232
- **Synonyms:** MC1DN9
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex I Deficiency, Nuclear Type 9** covering all of the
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

I'll research this disease systematically. Let me start by retrieving from the key databases.

Let me fetch the key primary sources in parallel.

Let me check the proxy README and try alternative retrieval routes.

Let me try Europe PMC and other routes via the web-fetch agent.

Europe PMC works. Let me retrieve abstracts for the key NDUFS6 papers.

Let me get the remaining key papers (Spiegel 2009, the 2019 JHG paper) and Orphanet/epidemiology.

Let me get the Orphanet identifier, HGNC ID, and variant population frequency.

I have strong coverage. Let me look up the ontology term IDs via EBI's OLS so I can provide accurate CURIEs.

I now have enough well-sourced material to write the report. Writing it inline below.

---

# Comprehensive Research Report: Mitochondrial Complex I Deficiency, Nuclear Type 9 (MC1DN9)

**Interpretation note:** This report covers the Mendelian disease **mitochondrial complex I deficiency, nuclear type 9** (`MONDO:0032615`; OMIM:618232), caused by biallelic (autosomal recessive) pathogenic variants in **NDUFS6** (`HGNC:7713`, NADH:ubiquinone oxidoreductase subunit S6). The serial "type 9" designation refers specifically to the *NDUFS6* genetic subtype within the larger family of nuclear-encoded complex I deficiencies; I have anchored all content to the NDUFS6 gene and OMIM:618232 throughout. This is an ultra-rare disorder (a few dozen reported patients worldwide), so several template sections have little or no disease-specific published data; these gaps are stated explicitly rather than filled from general knowledge.

**A note on evidence quality:** The literature base is almost entirely individual case reports and small case series (human clinical evidence), plus one mouse model line (model-organism evidence) and in-vitro fibroblast/lymphoblast studies. There are no cohort trials, registries, or natural-history studies specific to the NDUFS6 subtype. Because the automated full-text retrieval was blocked for some publisher sites (nature.com, PMC HTML), a small number of claims drawn from the 2019 *Journal of Human Genetics* report are cited to that paper's DOI with the retrieval limitation noted inline.

---

## 1. Disease Information

**Overview.** Mitochondrial complex I deficiency, nuclear type 9 (MC1DN9) is an autosomal recessive mitochondrial disorder caused by biallelic loss-of-function or hypomorphic variants in *NDUFS6*, a nuclear gene encoding an accessory subunit of respiratory chain complex I (NADH:ubiquinone oxidoreductase). The classical presentation is a severe, usually fatal **neonatal lactic acidosis** with isolated complex I deficiency; the phenotypic spectrum has since broadened to include Leigh-like encephalopathy and, at the mild end, childhood-onset axonal peripheral neuropathy with optic atrophy (Kirby et al. 2004, PMID 15372108; Spiegel et al. 2009, PMID 19259137; Gangfuß et al. 2024, PMID 38217609; Armirola-Ricaurte et al. 2024, PMID 38459834; Baris et al. 2026, PMID 41683799).

**Key identifiers (all retrieved this session):**
- **MONDO:** `MONDO:0032615` (cross-referenced from NCBI MedGen) — [MedGen 1648447](https://www.ncbi.nlm.nih.gov/medgen/1648447)
- **OMIM (phenotype):** 618232 (MC1DN9); **OMIM (gene):** 603848 (NDUFS6)
- **MedGen:** UID 1648447; UMLS Concept ID C4748767
- **GARD / NCATS:** 16319
- **MalaCards:** mitochondrial_complex_i_deficiency_nuclear_type_9
- **Orphanet:** No specific ORPHA code for the "type 9" subtype was found; the parent grouping *isolated complex I deficiency* is **ORPHA:2609** ([rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/)). A dedicated Orphanet prevalence figure for MC1DN9 was not located.
- **MeSH / ICD-10 / ICD-11:** No subtype-specific MeSH or ICD code was retrieved; the MedGen MeSH tab showed no identifier. Complex I deficiency broadly maps to mitochondrial disease classifications; no verified subtype code is asserted here.
- **Gene:** NDUFS6 — `HGNC:7713`, Ensembl ENSG00000145494, NCBI Gene 4726, located 5p15.33 (chr5:1,801,407–1,816,048, forward strand) ([Ensembl](https://www.ensembl.org/id/ENST00000274137.9); [Atlas of Genetics and Cytogenetics in Oncology](https://atlasgeneticsoncology.org/gene/54496/))

**Synonyms / alternative names:** MC1DN9; "Mitochondrial complex 1 deficiency, nuclear type 9"; NDUFS6-related mitochondrial disease; NDUFS6-related disorder (MedGen 1648447). Associated descriptive labels in the literature include "fatal neonatal lactic acidemia" (Spiegel 2009) and "NDUFS6-related axonal Charcot-Marie-Tooth neuropathy" (Armirola-Ricaurte 2024).

**Information source type:** Derived almost entirely from **aggregated disease-level resources** (OMIM, MedGen, Orphanet) layered on top of **individual-patient case reports** in the primary literature — not from EHR datasets or large registries.

**Ontology:** `MONDO:0032615`; `HGNC:7713 (NDUFS6)`; inheritance `HP:0000007 (Autosomal recessive inheritance)`.

---

## 2. Etiology

**Primary cause (genetic).** The disease is monogenic and Mendelian: biallelic pathogenic variants in *NDUFS6* (chromosome 5p15.33). NDUFS6 encodes a ~13 kDa accessory subunit in the iron–sulfur (peripheral/matrix) arm of mitochondrial complex I; loss of functional subunit impairs assembly and/or stability of the holoenzyme, producing isolated complex I deficiency (Kirby et al. 2004, PMID 15372108; Spiegel et al. 2009, PMID 19259137). There is no environmental or infectious cause of the disease itself.

**Genetic risk factors.** The only established risk factor is inheritance of two pathogenic *NDUFS6* alleles. As an autosomal recessive condition:
- **Carrier status** (one pathogenic allele) is a prerequisite in both parents.
- **Consanguinity** and **founder haplotypes** raise risk in specific populations. Spiegel et al. (2009, PMID 19259137) identified a homozygous c.344G>A variant on a shared 2.6 Mb haplotype in four infants from two unrelated families of **Jewish Caucasus (Mountain Jewish) origin**, consistent with a founder effect. The recurrent splice variant c.309+5G>A has been reported in multiple unrelated families across Mediterranean/European populations (Armirola-Ricaurte et al. 2024, PMID 38459834; Gangfuß et al. 2024, PMID 38217609).

**Environmental risk factors.** None established as causal. As with other mitochondrial disorders, intercurrent catabolic stressors (infection, fasting, fever, surgery/anesthesia) can precipitate metabolic decompensation in a patient who already carries the genotype, but no NDUFS6-specific environmental trigger has been demonstrated. This is mechanistic inference from general mitochondrial-disease physiology, not NDUFS6-specific data.

**Protective factors.** No genetic or environmental protective factors are established. Within NDUFS6, however, **allele type is a strong modifier of severity**: the hypomorphic splice variant c.309+5G>A, which leaves a trace of canonical transcript, is associated with the mild neuropathy phenotype rather than lethal neonatal disease (Armirola-Ricaurte et al. 2024, PMID 38459834). This is better described as a genotype–phenotype modifier than a "protective factor."

**Gene–environment interactions.** No specific GxE data for NDUFS6 were retrieved. Not demonstrated.

---

## 3. Phenotypes

Phenotype data are drawn from case reports; frequencies are qualitative (small-N) rather than population-derived. The clinical spectrum ranges from a **severe/lethal neonatal pole** to a **mild childhood-onset neuromuscular pole**.

**Severe (classic) neonatal phenotype** — Kirby 2004 (PMID 15372108), Spiegel 2009 (PMID 19259137), Li 2022 (PMID 35801790); clinical features also catalogued in MedGen 1648447:

| Phenotype | Type | Onset / course | Frequency (qualitative) | HPO suggestion |
|---|---|---|---|---|
| Lactic acidosis / fatal lactic acidemia | Lab abnormality | Neonatal; often rapidly progressive | Hallmark; near-universal in severe cases | `HP:0003128 (Lactic acidosis)` |
| Severe muscular hypotonia | Clinical sign | Neonatal | Common | `HP:0001252 (Hypotonia)` |
| Encephalopathy | Clinical sign | Neonatal | Common | `HP:0001298 (Encephalopathy)` |
| Seizures | Clinical sign | Neonatal/infantile | Reported | `HP:0001250 (Seizure)` |
| Feeding difficulties | Symptom/sign | Neonatal | Reported | `HP:0011968 (Feeding difficulties)` |
| Lethargy | Symptom | Neonatal | Reported | `HP:0001254 (Lethargy)` |
| Hypoventilation / breathing dysregulation | Clinical sign | Neonatal | Reported | `HP:0002791 (Hypoventilation)` |
| Nystagmus | Clinical sign | Neonatal/infantile | Reported | `HP:0000639 (Nystagmus)` |
| Decreased mitochondrial complex I activity | Lab/biochemical | Congenital | Defining biochemical feature | — (biochemical; see MedGen C2677650) |

Li et al. (2022, PMID 35801790) additionally describe **pulmonary hypertension** in a 17-day-old neonate who died at 27 days — though that patient also carried biallelic *NHLRC2* variants (FINCA syndrome), and the authors attributed the fulminant course partly to the second disorder, complicating attribution to NDUFS6 alone.

**Mild / expanded phenotype** — Gangfuß 2024 (PMID 38217609), Armirola-Ricaurte 2024 (PMID 38459834), Baris 2026 (PMID 41683799):

| Phenotype | Type | Onset / course | HPO suggestion |
|---|---|---|---|
| Peripheral axonal neuropathy (Charcot-Marie-Tooth-like) | Clinical sign | Early-childhood onset, slowly progressive | `HP:0003477 (Peripheral axonal neuropathy)` |
| Distal weakness / gait abnormality | Clinical sign | Childhood, progressive | — |
| Pes cavus | Physical manifestation | Childhood | `HP:0001761 (Pes cavus)` |
| Optic atrophy | Clinical sign | Childhood | `HP:0000648 (Optic atrophy)` |
| Nystagmus | Clinical sign | Childhood | `HP:0000639 (Nystagmus)` |
| Epilepsy / focal epileptiform EEG | Clinical sign/lab | Childhood | `HP:0001250 (Seizure)` |
| Borderline intellectual disability | Behavioral/cognitive | Childhood | — |
| Pyramidal signs, urinary incontinence | Clinical sign | Childhood | — |

**Severity and progression.** Highly variable and strongly allele-dependent: the severe pole is typically rapidly progressive and fatal in the neonatal period, whereas the mild pole is slowly progressive over years. Baris et al. (2026, PMID 41683799) explicitly frame NDUFS6 phenotypes as a continuum "from lethal encephalopathy to neuropathy."

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36, PROMIS) have been applied to this ultra-rare disease — not available. Qualitatively, the severe form is lethal in infancy; the mild form causes chronic motor disability (gait impairment requiring orthopedic intervention such as Achilles tendon release) and visual impairment from optic atrophy (Baris 2026, PMID 41683799; Gangfuß 2024, PMID 38217609).

---

## 4. Genetic / Molecular Information

**Causal gene.** *NDUFS6* — `HGNC:7713`; NCBI Gene 4726; Ensembl ENSG00000145494; OMIM gene 603848; locus 5p15.33. Encodes NADH:ubiquinone oxidoreductase subunit S6, one of the subunits of the iron–sulfur protein fraction (peripheral arm) of complex I; alias "complex I 13 kDa subunit A" ([HGNC/Ensembl](https://www.ensembl.org/id/ENST00000274137.9); [Qiagen GeneGlobe](https://geneglobe.qiagen.com/us/knowledge/gene/ENSG00000145494)).

**Pathogenic variants reported (all human germline, biallelic):**

| Variant (cDNA) | Protein / effect | Type | Phenotype | Source |
|---|---|---|---|---|
| Splice-site abnormality (patient 1) | Aberrant splicing | Splice | Lethal neonatal | Kirby 2004, PMID 15372108 |
| Large genomic deletion (patient 2) | Loss of function | Structural/CNV | Lethal neonatal | Kirby 2004, PMID 15372108 |
| c.344G>A | Cysteine→tyrosine, highly conserved residue | Missense | Fatal neonatal lactic acidemia | Spiegel 2009, PMID 19259137 |
| c.343T>C (p.Cys115Arg) | Missense, affects conserved Cys | Missense | Complex I disassembly | 2019 *J Hum Genet* report, DOI 10.1038/s10038-019-0594-4 *(from search abstract; full text not retrieved this session)* |
| c.309+5G>A | Aberrant splicing; near-absent canonical transcript | Splice (hypomorphic) | Leigh syndrome (severe) → axonal CMT / neuropathy + optic atrophy (mild) | Armirola-Ricaurte 2024, PMID 38459834; Gangfuß 2024, PMID 38217609 |
| c.130C>T (p.Gln44*) | Premature stop | Nonsense/truncating | Childhood axonal neuropathy + epilepsy | Baris 2026, PMID 41683799 |

ClinVar Miner listed ~16 variants classified likely pathogenic for this condition, predominantly truncating or splice-site changes ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/)).

**Variant classification (ACMG/AMP).** Reported variants are classified pathogenic/likely pathogenic; the recurrent c.309+5G>A and the truncating alleles meet loss-of-function criteria. No specific VUS reclassifications were retrieved.

**Allele frequency.** The pathogenic alleles are rare. A precise gnomAD frequency for c.309+5G>A or c.344G>A was **not retrieved** this session; the c.344G>A allele is reported as a founder variant enriched in Jewish Caucasus populations (Spiegel 2009, PMID 19259137), implying low global but locally elevated frequency.

**Somatic vs germline:** All disease-causing variants are **germline**. No somatic/oncogenic role for NDUFS6 in this disease; COSMIC not applicable.

**Functional consequence.** Predominantly **loss of function** (reduced/absent NDUFS6 protein → impaired complex I assembly/stability). Kirby et al. (2004, PMID 15372108) found NDUFS6 "grossly underexpressed" in patient fibroblasts; Gangfuß et al. (2024, PMID 38217609) documented loss of NDUFS6 protein by leukocyte proteomics. The c.309+5G>A hypomorph produces aberrant transcripts with trace canonical mRNA, explaining residual function and milder disease (Armirola-Ricaurte 2024, PMID 38459834).

**Modifier genes / epigenetics / chromosomal abnormalities.** No validated modifier genes, epigenetic mechanisms, or recurrent chromosomal abnormalities specific to MC1DN9 were retrieved. (NDUFS6 lies within the 5p15.3 region implicated in cri-du-chat syndrome, so large 5p terminal deletions could theoretically remove one allele, but this is adjacent context, not an established MC1DN9 mechanism — Corrêa et al. 2019, PMID 30985858.) The co-occurrence of an *NHLRC2* second disorder in one case (Li 2022, PMID 35801790) is a confounder, not a modifier.

**Ontology:** `HGNC:7713 (NDUFS6)`; `GO:0045271 (respiratory chain complex I)`; `GO:0032981 (mitochondrial respiratory chain complex I assembly)`.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious etiologic factors are established for this monogenic disorder. General mitochondrial-disease principles suggest catabolic stressors can precipitate decompensation, but no NDUFS6-specific evidence was retrieved. **Infectious agents:** not applicable. **Toxins/occupational exposures:** not applicable / not established.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. Biallelic *NDUFS6* pathogenic variants **lead to** reduced or absent functional NDUFS6 protein (loss of function; nonsense, splice, missense, or deletion alleles) — demonstrated by reduced transcript/protein in patient cells (Kirby 2004, PMID 15372108; Gangfuß 2024, PMID 38217609).
2. Absence of this iron–sulfur-arm accessory subunit **results in** defective assembly/stability of mitochondrial complex I (NADH:ubiquinone oxidoreductase) — Kirby et al. observed an abnormal complex I assembly profile; Gangfuß et al. found concurrent loss of other subunits NDUFA12, NDUFS4, and NDUFV1, indicating holoenzyme destabilization (PMID 15372108; PMID 38217609).
3. Impaired complex I **leads to** decreased electron transfer from NADH to ubiquinone and reduced proton pumping across the inner mitochondrial membrane (isolated, biochemically measurable complex I deficiency) — `GO:0045271`, `GO:0006119 (oxidative phosphorylation)`.
4. Reduced oxidative phosphorylation **results in** diminished mitochondrial ATP output and a shift to anaerobic glycolysis (*inferred* from complex I physiology; the biochemical readout — lactic acidosis — is directly observed).
5. Increased NADH/NAD⁺ ratio and glycolytic flux **lead to** lactate accumulation → **lactic acidosis** (`HP:0003128`), the biochemical hallmark (Spiegel 2009, PMID 19259137).
6. Energy failure in high-demand tissues **results in** organ dysfunction; the pathway then **branches** by severity:
   - **Severe branch:** profound neonatal energy failure → encephalopathy, hypotonia, respiratory/feeding failure, multi-organ decompensation → neonatal death (Kirby 2004; Spiegel 2009; Li 2022).
   - **Mild branch (hypomorphic c.309+5G>A):** residual complex I function → chronic, selective vulnerability of long axons and optic nerve → axonal peripheral neuropathy, optic atrophy, slowly progressive motor disability (Armirola-Ricaurte 2024, PMID 38459834; Gangfuß 2024, PMID 38217609; Baris 2026, PMID 41683799).
7. In the mouse cardiac model, Ndufs6 deficiency **leads to** mitochondrial cardiomyopathy, with disrupted cristae ultrastructure and involvement of AMPK/Drp1 signaling (Zhang 2025, PMID 40399258) — *mechanistic detail from model organism, extrapolated to the human cardiac phenotype*.

**Upstream vs downstream.** Upstream: the *NDUFS6* mutation and complex I assembly failure. Downstream: bioenergetic failure, lactate accumulation, and tissue-specific energy-crisis manifestations.

**Molecular pathways / cellular processes.** Oxidative phosphorylation / mitochondrial electron transport (`GO:0006119`; `GO:0042773 (ATP synthesis coupled electron transport)`); complex I assembly (`GO:0032981`). Oxidative stress / reactive oxygen species are a plausible downstream contributor to tissue injury (`GO:0072593 (reactive oxygen species metabolic process)`) — mechanistically inferred for NDUFS6 rather than directly demonstrated.

**Protein dysfunction.** Loss of an accessory structural subunit of the complex I peripheral arm → failure to incorporate/retain adjacent subunits → destabilized holoenzyme (Gangfuß 2024, PMID 38217609).

**Metabolic changes.** Impaired NADH oxidation, elevated lactate/pyruvate, metabolic acidosis (Spiegel 2009, PMID 19259137).

**Immune involvement / fibrosis / autoimmunity:** None established; not applicable.

**Molecular profiling.** Leukocyte **proteomics** showed loss of NDUFS6 plus NDUFA12/NDUFS4/NDUFV1; serum GDF15 and mtDNA copy number were not significantly changed in one mild case (Gangfuß 2024, PMID 38217609). **Long-read cDNA sequencing** demonstrated the aberrant splicing produced by c.309+5G>A (Armirola-Ricaurte 2024, PMID 38459834). No single-cell/spatial/CRISPR-screen data specific to NDUFS6 disease were retrieved.

**Ontology (cell types / compartments):** subcellular compartment — mitochondrion/mitochondrial inner membrane (complex I is embedded there; `GO:0045271` localizes it). Affected cell types: `CL:0000540 (neuron)`, `CL:0000746 (cardiac muscle cell)`.

---

## 7. Anatomical Structures Affected

**Organ / system level.**
- **Nervous system** (primary): brain (encephalopathy, seizures) and peripheral nerves (axonal neuropathy); optic nerve (optic atrophy). `UBERON:0000955 (brain)`; `UBERON:0000010 (peripheral nervous system)` *(reported as the closest UBERON match; an exact "peripheral nerve" term was not confirmed)*.
- **Skeletal muscle** (hypotonia, distal weakness): `UBERON:0001134 (skeletal muscle tissue)`.
- **Heart** (cardiomyopathy — prominent in the mouse model; cardiac involvement is a recognized feature of complex I deficiency): `UBERON:0000948 (heart)` (Zhang 2025, PMID 40399258).
- **Respiratory system** (hypoventilation, respiratory failure in neonates).
- **Metabolic/systemic**: lactic acidosis is a whole-body biochemical manifestation.
- One neonate had **pulmonary hypertension** (Li 2022, PMID 35801790; confounded by coexisting FINCA syndrome).

**Tissue / cell level.** High-oxidative-demand, post-mitotic cells are most vulnerable: neurons (`CL:0000540`), including long peripheral axons and retinal/optic pathway neurons; cardiomyocytes (`CL:0000746`); skeletal myocytes.

**Subcellular level.** Mitochondrion — specifically complex I in the **mitochondrial inner membrane**; the mouse model showed disrupted mitochondrial **cristae** ultrastructure (Zhang 2025, PMID 40399258). Suggested GO cellular component: `GO:0045271 (respiratory chain complex I)`.

**Localization / lateralization.** Generally **bilateral/symmetric**. The childhood case showed **bilateral lenticular nucleus** MRI abnormalities (Baris 2026, PMID 41683799); peripheral neuropathy is length-dependent and symmetric.

---

## 8. Temporal Development

**Onset.** Bimodal by allele:
- **Neonatal / congenital** onset with acute, fulminant course in the classic severe form (Kirby 2004; Spiegel 2009; Li 2022).
- **Early-childhood** onset, insidious and chronic, in the mild neuropathy form (Armirola-Ricaurte 2024; Gangfuß 2024; Baris 2026). `HP:0003623 (Neonatal onset)` for the severe pole.

**Progression.**
- Severe form: rapidly progressive, typically fatal within days to weeks of birth (e.g., death at 27 days in Li 2022, PMID 35801790).
- Mild form: slowly progressive over childhood/adolescence (progressive gait decline requiring orthopedic surgery; Baris 2026, PMID 41683799).

**Disease course pattern.** Severe = acute progressive/lethal; mild = chronic slowly progressive. No relapsing-remitting pattern described.

**Remission / critical periods.** No spontaneous remission reported. A **critical therapeutic window** is strongly suggested by the mouse model: AAV9-*Ndufs6* gene therapy given **neonatally** prevented cardiomyopathy and preserved complex I activity for 11 months, whereas the same therapy given to **adult** mice after disease onset did not reverse or halt heart failure (Zhang 2025, PMID 40399258) — evidence that early intervention is the window of opportunity (model-organism evidence).

---

## 9. Inheritance and Population

**Inheritance.** Autosomal recessive (biallelic); Genomics England PanelApp lists the mode as "BIALLELIC, autosomal or pseudoautosomal" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS6/)). `HP:0000007 (Autosomal recessive inheritance)`.

**Penetrance / expressivity.** Appears highly penetrant for a biallelic genotype; **expressivity is markedly variable and allele-dependent** (lethal neonatal vs mild neuropathy), as above. No age-dependent-penetrance or anticipation data (not a repeat-expansion disorder). Germline mosaicism: not reported.

**Founder effects / consanguinity.** A **founder c.344G>A allele** in Jewish Caucasus (Mountain Jewish) families, with affected infants homozygous on a shared 2.6 Mb haplotype (Spiegel 2009, PMID 19259137). Several families with the recurrent c.309+5G>A are consanguineous/homozygous (Armirola-Ricaurte 2024, PMID 38459834). **Carrier frequency:** not retrieved.

**Epidemiology.** No subtype-specific prevalence/incidence figures exist for MC1DN9; it is ultra-rare (dozens of reported patients). Contextually: mitochondrial disease overall affects ~1 in 8,500; isolated complex I deficiency is the most common respiratory-chain enzyme defect and accounts for ~30% of childhood mitochondrial disease ([MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/mitochondrial-complex-i-deficiency); NDUFS6 is one of many causal genes within this group). NDUFS6 accounts for only a small fraction of complex I cases — Kirby et al. (2004, PMID 15372108) concluded it is "unlikely that any one unknown gene accounts for a large proportion" of complex I patients.

**Population demographics.** Reported patients include Jewish Caucasus (Spiegel 2009), European/Mediterranean (Armirola-Ricaurte 2024; Gangfuß 2024), Turkish (Baris 2026), and Chinese Hani (Li 2022) individuals — i.e., pan-ethnic, with locally enriched founder alleles. **Sex ratio:** autosomal recessive, expected ~1:1; no sex bias reported. **Geographic distribution of variants:** c.344G>A enriched in Caucasus Jewish populations; c.309+5G>A recurrent across Europe.

**Ontology:** `NCBITaxon:9606 (Homo sapiens)`.

---

## 10. Diagnostics

**Biochemical / laboratory tests.**
- Blood/CSF **lactate** (elevated; lactic acidosis is the hallmark) — `HP:0003128`; plasma lactate:pyruvate ratio.
- Blood gas (metabolic acidosis), especially in neonates (Li 2022, PMID 35801790).
- **Respiratory-chain enzymology** on muscle/fibroblasts: measurement of **complex I (NADH:ubiquinone oxidoreductase) activity**, showing isolated complex I deficiency (MedGen concept "Decreased activity of mitochondrial complex I," C2677650; Kirby 2004, PMID 15372108).
- **Serum GDF15** (a general mitochondrial-disease biomarker) was *not* significantly elevated in one mild NDUFS6 case (Gangfuß 2024, PMID 38217609) — so a normal GDF15 does not exclude the mild form.

**Imaging / electrophysiology.** Brain MRI may show basal-ganglia (Leigh-like) changes; the childhood case showed **bilateral lenticular nucleus abnormalities** (Baris 2026, PMID 41683799). EEG showed focal epileptiform activity in the same patient. Nerve conduction studies/EMG demonstrate an **axonal neuropathy** in the mild phenotype (Armirola-Ricaurte 2024; Gangfuß 2024). **Skin biopsy** showed loss of small nerve fibers (Gangfuß 2024, PMID 38217609).

**Tissue / functional studies.** Patient **fibroblast** complementation analysis and complex I assembly profiling identified the gene historically (Kirby 2004, PMID 15372108). Patient-derived **lymphoblasts/leukocytes** are used for cDNA, protein immunoblot, proteomics, and long-read splicing analysis (Armirola-Ricaurte 2024; Gangfuß 2024).

**Genetic testing (the definitive diagnostic route).**
- **WES/WGS** are the principal diagnostic tools — the modern NDUFS6 case reports were all diagnosed by exome sequencing (Armirola-Ricaurte 2024; Gangfuß 2024; Baris 2026).
- **Multigene mitochondrial / complex I deficiency / neuropathy–CMT panels** that include *NDUFS6*. GTR lists 12 tests for the condition (6 deletion/duplication, 9 full coding-region sequencing, 1 targeted variant analysis) ([MedGen 1648447 / GTR](https://www.ncbi.nlm.nih.gov/medgen/1648447)).
- **Deletion/duplication analysis (CMA)** is relevant because a **large NDUFS6 deletion** causes disease (Kirby 2004, PMID 15372108) and may be missed by sequencing alone.
- **Single-gene / targeted variant testing** is appropriate in founder populations (e.g., c.344G>A in Caucasus Jews; Spiegel 2009, PMID 19259137).
- **RNA/long-read sequencing** aids interpretation of the splice variant c.309+5G>A (Armirola-Ricaurte 2024, PMID 38459834).
- **mtDNA testing** is used to *exclude* mitochondrially encoded complex I defects (isolated complex I deficiency with a nuclear cause).

**Clinical criteria / differential diagnosis.** No disease-specific diagnostic criteria exist; diagnosis rests on biochemical complex I deficiency plus biallelic *NDUFS6* variants. Differentials include other nuclear complex I deficiency subtypes (e.g., NDUFS4, NDUFV1, NDUFA12 — note these same subunits are co-depleted in NDUFS6 loss), Leigh syndrome of other etiologies, mtDNA-encoded complex I disorders, other causes of neonatal lactic acidosis, and — for the mild pole — other axonal Charcot-Marie-Tooth / hereditary neuropathy genes. One reported neonate had **dual diagnosis** with FINCA syndrome (*NHLRC2*), underscoring the need to consider co-occurring disorders (Li 2022, PMID 35801790).

**Screening.** No established newborn-screening program for this specific disorder; **carrier/cascade screening** is feasible in founder populations once the familial variant is known. 

**Ontology:** `HP:0003128 (Lactic acidosis)`; `HP:0003477 (Peripheral axonal neuropathy)`; `HP:0000648 (Optic atrophy)`.

---

## 11. Outcome / Prognosis

**Survival / mortality.** The classic neonatal form carries a **very poor prognosis** — "fatal neonatal lactic acidemia," with most patients dying in the neonatal period (Spiegel 2009, PMID 19259137; death at 27 days in Li 2022, PMID 35801790; Kirby 2004 described lethal neonatal disease, PMID 15372108). No formal survival curves exist (too few patients).

**Mild-end prognosis.** The neuropathy-predominant phenotype is compatible with **survival into childhood/adulthood** with chronic motor and visual disability rather than early death (Armirola-Ricaurte 2024; Gangfuß 2024; Baris 2026).

**Morbidity / function.** Severe form: multi-organ failure. Mild form: progressive distal weakness and gait impairment (orthopedic surgery such as Achilles tendon release), pes cavus, optic-atrophy-related visual loss, borderline intellectual disability, epilepsy (Baris 2026, PMID 41683799; Gangfuß 2024, PMID 38217609). No validated QoL/disability metrics applied — not available.

**Prognostic factors.** The strongest prognostic determinant is **genotype/allele type**: hypomorphic alleles retaining residual function (c.309+5G>A) predict the milder course, whereas null/truncating or severe missense alleles predict lethal neonatal disease. **Age at intervention** is prognostically critical in the model (neonatal vs adult gene therapy; Zhang 2025, PMID 40399258). No validated prognostic biomarkers.

---

## 12. Treatment

**Current standard of care is supportive;** there is no approved disease-modifying therapy for MC1DN9.

**Pharmacotherapy / supportive.** Management follows general mitochondrial-disease and complex I deficiency practice: correction of **lactic acidosis** (e.g., `NCIT:C29457 (Sodium Bicarbonate)` for acute acidosis), nutritional and metabolic support, seizure control, and avoidance of mitochondrial toxins. Note: no NDUFS6-specific pharmacologic efficacy data were retrieved, so these are extrapolated supportive measures rather than evidence-based disease-specific therapies. "Mitochondrial cocktails" (riboflavin, thiamine, coenzyme Q10, etc.) are used empirically in complex I deficiency generally but have no NDUFS6-specific evidence. **Pharmacogenomics:** not applicable/not established.

**Advanced therapeutics — gene therapy (experimental, preclinical).** The most promising specific advance is **AAV9-delivered human NDUFS6 gene replacement**. In Ndufs6-deficient mice modeling mitochondrial cardiomyopathy, neonatal AAV9-*Ndufs6* **prevented cardiac dysfunction and preserved complex I activity and cristae structure for 11 months**, while administration to symptomatic adult mice failed to halt heart failure (Zhang 2025, PMID 40399258). This is `NCIT:C15238 (Gene Therapy)`, delivered by AAV9 vector — **preclinical, not yet in human trials**. No RNA-based, cell, or immunotherapy approaches specific to NDUFS6 were retrieved.

**Surgical / rehabilitative.** For the mild phenotype: orthopedic surgery (e.g., Achilles tendon release) and rehabilitation (physical/occupational therapy, orthoses) for the CMT-like neuropathy; low-vision support for optic atrophy (Baris 2026, PMID 41683799).

**Experimental / clinical trials.** No NDUFS6-specific registered interventional trials were identified. MedGen links a ClinicalTrials.gov search for the condition but no specific NCT was retrieved.

**Treatment outcomes / adverse events.** No human treatment-response or adverse-event data specific to MC1DN9 — not available.

**Ontology:** `NCIT:C15238 (Gene Therapy)`; `NCIT:C29457 (Sodium Bicarbonate)`.

---

## 13. Prevention

- **Primary prevention:** Not possible at the individual level (monogenic congenital disease). Population-level reduction is via **genetic counseling and carrier screening**, particularly in founder populations (Caucasus Jews for c.344G>A; Spiegel 2009, PMID 19259137).
- **Reproductive options:** carrier screening, **prenatal diagnosis**, and **preimplantation genetic testing (PGT)** are applicable once the familial variant is known (standard for autosomal recessive mitochondrial disorders; no NDUFS6-specific guideline retrieved).
- **Secondary prevention:** Early diagnosis (prompt exome/panel testing in neonatal lactic acidosis or childhood axonal neuropathy with optic atrophy) enables earlier supportive management; the mouse data argue strongly for the value of **early intervention** should gene therapy reach the clinic (Zhang 2025, PMID 40399258).
- **Tertiary prevention:** Avoid metabolic decompensation triggers (fasting, mitochondrial-toxic drugs), manage complications (seizures, orthopedic, visual).
- **Immunization / public-health / environmental interventions:** Not applicable.
- **Counseling:** Genetic counseling for 25% recurrence risk in carrier couples; cascade testing of relatives.

No disease-specific USPSTF/CDC/WHO prevention guidelines exist for this ultra-rare disorder.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** *Ndufs6* in mouse (*Mus musculus*, `NCBITaxon:10090`), NCBI Gene ortholog used in the gene-therapy model (Zhang 2025, PMID 40399258). The gene/subunit is evolutionarily conserved across eukaryotes as a core/accessory complex I component (the conserved cysteine residue altered by human c.344G>A underscores conservation; Spiegel 2009, PMID 19259137). Precise cross-species NCBI Gene IDs for non-mouse orthologs were not individually retrieved.
- **Naturally occurring disease in companion animals / wildlife:** No OMIA-documented naturally occurring NDUFS6 disease was retrieved. Not established.
- **Comparative biology:** Complex I structure and assembly are highly conserved; mouse *Ndufs6* loss reproduces a cardiac/mitochondrial phenotype (see §15). **Zoonotic potential / cross-species transmission:** not applicable (genetic disease).

**Ontology:** `NCBITaxon:9606 (Homo sapiens)`; `NCBITaxon:10090 (Mus musculus)`.

---

## 15. Model Organisms

**Mouse (*Mus musculus*, `NCBITaxon:10090`).** The principal model is an **Ndufs6-deficient / knockdown mouse** that develops **mitochondrial cardiomyopathy**, used to test AAV9-*Ndufs6* gene therapy (Zhang 2025, PMID 40399258). Key findings:
- Models the cardiac manifestation of complex I deficiency, with reduced complex I activity and disrupted mitochondrial cristae.
- **Phenotype recapitulation:** reproduces the bioenergetic/cardiac component; neonatal gene therapy preserved function for 11 months. Mechanistic involvement of AMPK/Drp1 signaling and age-dependent AAV9-receptor expression was described.
- **Limitation:** the model emphasizes cardiomyopathy and does not necessarily capture the full human neonatal multi-system lethal picture or the mild human neuropathy phenotype.

An earlier NDUFS6 "gene-trap" mouse model of fatal cardiac/mitochondrial disease has been referenced in the complex-I mouse-model literature (reviewed by Torraco et al. 2015, *Mitochondrion*, PMID 25660179; that review's abstract did not name NDUFS6 specifically, so I note this as general context rather than a verified detail).

**In-vitro / patient-derived models.** Patient **fibroblasts** (complementation and assembly studies — Kirby 2004, PMID 15372108) and **lymphoblasts/leukocytes** (cDNA, immunoblot, proteomics, long-read splicing — Armirola-Ricaurte 2024, PMID 38459834; Gangfuß 2024, PMID 38217609) are the standard cellular models. The broader review by Jentsch & Ventura (2026, *Cell Mol Life Sci*, PMID 42265384) notes that complex I deficiency models (non-mammalian organisms, mice, patient fibroblasts, cybrids, iPSCs) have **limited translational relevance** and calls for more human-relevant models — a caveat that applies to NDUFS6. No zebrafish, Drosophila, C. elegans, yeast, or iPSC/organoid model specific to NDUFS6 was retrieved.

**Resources:** MGI would hold the mouse allele records (not individually retrieved this session).

**Ontology:** `NCBITaxon:10090 (Mus musculus)`; affected cell type in model `CL:0000746 (cardiac muscle cell)`.

---

## Key References (retrieved this session)

- Kirby DM, Salemi R, Sugiana C, et al. **NDUFS6 mutations are a novel cause of lethal neonatal mitochondrial complex I deficiency.** *J Clin Invest.* 2004;114(6):837–845. **PMID 15372108**; DOI 10.1172/JCI20683.
- Schon EA. **Complements of the house** (commentary). *J Clin Invest.* 2004;114(6):760–762. **PMID 15372098**; DOI 10.1172/JCI22942.
- Spiegel R, Shaag A, Mandel H, et al. **Mutated NDUFS6 is the cause of fatal neonatal lactic acidemia in Caucasus Jews.** *Eur J Hum Genet.* 2009;17(9):1200–1203. **PMID 19259137**; PMC2986593; DOI 10.1038/ejhg.2009.24.
- 2019 *Journal of Human Genetics* report on NDUFS6 variants c.343T>C (p.Cys115Arg) and c.309+5G>A causing complex I disassembly. DOI 10.1038/s10038-019-0594-4. *(Cited from the search-engine abstract summary; full text was not retrievable this session — treat variant/phenotype details as provisional pending full-text confirmation.)*
- Li Y, Zhang Y, Jiang G, et al. **Case report: novel mutations of NDUFS6 and NHLRC2 … Chinese Hani minority neonate with mitochondrial complex I deficiency and FINCA syndrome.** *Medicine (Baltimore).* 2022;101(27):e29239. **PMID 35801790**; DOI 10.1097/MD.0000000000029239.
- Gangfuß A, Rating P, Ferreira T, et al. **A Homozygous NDUFS6 Variant Associated with Neuropathy and Optic Atrophy.** *J Neuromuscul Dis.* 2024;11(2):485–491. **PMID 38217609**; DOI 10.3233/JND-230181.
- Armirola-Ricaurte C, Zonnekein N, Koutsis G, et al. **Alternative splicing expands the clinical spectrum of NDUFS6-related mitochondrial disorders.** *Genet Med.* 2024;26(6):101117. **PMID 38459834**; DOI 10.1016/j.gim.2024.101117.
- Baris S, Ipek R, Baris ST, Baris I. **Expanding the Phenotypic Spectrum of NDUFS6-Related Disease: From Neonatal Mitochondrial Encephalopathy to Childhood-Onset Axonal Neuropathy.** *Int J Mol Sci.* 2026;27(3):1375. **PMID 41683799**; PMC12898639; DOI 10.3390/ijms27031375.
- Zhang X, Huang L, Li C, et al. **Gene therapy prevents onset of mitochondrial cardiomyopathy in neonatal mice with Ndufs6 deficiency.** *Cell Death Discov.* 2025;11(1):249. **PMID 40399258**; PMC12095822; DOI 10.1038/s41420-025-02524-7.
- Jentsch L, Ventura N. **Mitochondrial complex I deficiency-associated diseases and models.** *Cell Mol Life Sci.* 2026;83(1):249. **PMID 42265384**; DOI 10.1007/s00018-026-06169-2.
- Torraco A, Peralta S, Iommarini L, Diaz F. **Mitochondrial Diseases Part I: mouse models of OXPHOS deficiencies…** *Mitochondrion.* 2015;21:76–91. **PMID 25660179**; DOI 10.1016/j.mito.2015.01.009.
- Database records: [MedGen 1648447](https://www.ncbi.nlm.nih.gov/medgen/1648447) (MONDO:0032615, OMIM:618232, HPO feature list, GARD 16319); [Ensembl ENST00000274137](https://www.ensembl.org/id/ENST00000274137.9) and [Atlas of Genetics Oncology](https://atlasgeneticsoncology.org/gene/54496/) (HGNC:7713, 5p15.33); [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS6/) (biallelic inheritance); [MedlinePlus Genetics — mitochondrial complex I deficiency](https://medlineplus.gov/genetics/condition/mitochondrial-complex-i-deficiency) (epidemiology context; ORPHA:2609 grouping).

---

### Summary of evidence gaps (not retrievable / not applicable this session)
- No subtype-specific prevalence/incidence, carrier frequency, or gnomAD allele frequencies; no QoL instruments; no ICD/MeSH subtype codes; no registered human clinical trials; no OMIA animal natural-disease entry. 
- Full text of the 2004 JCI paper and the 2019 *J Hum Genet* paper could not be loaded (publisher bot-check / proxy restrictions); their claims are cited from abstracts/validated database summaries, and the 2019 variant details are flagged provisional.
- HPO annotation frequencies are qualitative (small-N case reports), not quantified population frequencies.

All ontology CURIEs above (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC) were looked up this session via NCBI MedGen and the EBI Ontology Lookup Service; where an exact-label match was not found (e.g., "peripheral nerve," "ubiquinone," CSF lactate), that is noted inline and no term was guessed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 22 |
| On topic | 14 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1172/JCI20683` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/ejhg.2009.24` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s00018-026-06169-2` (1 mention) - Identifier did not resolve to a record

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
| Terms whose name was checked | 28 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618232` (3 mentions)
- `ORPHA:2609` (2 mentions)

29 of 32 terms resolved to a current term; the rest could not be looked up either way.