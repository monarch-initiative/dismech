---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-09T18:49:45.731394'
end_time: '2026-12-09T18:58:55.007912'
duration_seconds: 549.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Breasts and Nipples Aplasia or Hypoplasia 1
  mondo_id: MONDO:0100490
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:113700
  synonyms: BNAH1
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
  web_search_requests: 3
  num_turns: 16
  total_cost_usd: 2.7762277949999996
  session_id: 94ddbfac-7913-40c7-9f1e-ed781e9d6490
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 100
  retrieval_calls: 97
  assistant_text_blocks: 4
citation_count: 14
reference_validation:
  total_references: 53
  verified: 53
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 53
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 16
  verified: 12
  not_found: 1
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.077
  labels_checked: 9
  labels_matching: 8
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0100490
    reported_labels:
    - MONDO
    ontology_label: breasts and/or nipples, aplasia or hypoplasia of, 1
  unresolved_terms:
  - HP:0006652
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Breasts and Nipples Aplasia or Hypoplasia 1
- **MONDO ID:** MONDO:0100490 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:113700
- **Synonyms:** BNAH1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Breasts and Nipples Aplasia or Hypoplasia 1** covering all of the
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

Still gathering sources: OMIM itself blocks automated access, so I'm pulling the primary case reports and mechanism papers from PubMed directly.

## PubMed search results

**Searches (esearch, retmax=60, sorted by relevance):**
- A: `amastia[Title] OR athelia[Title] OR amazia[Title]` returned 91 hits. Only the top 60 were retrieved.
- B: the absent/absence/aplasia AND nipples/breasts/breast/mammary AND congenital/familial/inherited/dominant query returned 75 hits. Only the top 60 were retrieved.
- C: `"amastia"[Supplementary Concept]` returned 27 hits, all retrieved.

The fetched esummary responses were truncated at about 39k characters. Records after that point were reported by a model-extracted summary rather than verbatim text. Those rows are marked ‡. Entries that efetch later confirmed are not marked.

**Excluded as Athelia fungus (21 PMIDs):** 37105719, 35588039, 38687071, 36691274, 38844272, 37615849, 29454944, 36890892, 34689583, 37531626, 35306840, 37234650, 30724941, 37836249, 40186813, 12658512, 30427392, 36094427, 37692128, 40136403, 40011284.

**Hits (111 non-fungal PMIDs).** Format: PMID | first author | year | journal | title. Tags show which search returned each hit. Animal cases are marked.

**A only or A and C (39):**
- 31512674 | Chatterjee R | 2019 | Neurol India | Poland Syndrome with Amastia-athelia.
- 26246710 | Rao KS | 2015 | Indian J Surg | Unilateral Amazia.
- 23255076 | Patil LG | 2013 | Indian J Pediatr | Congenital amastia. [A,C]
- 13240262 | Salasc J | 1955 | Bull Fed Soc Gynecol Obstet Lang Fr | [Unilateral amastia].
- 24781087 | Borck G | 2014 | Hum Genet | Homozygous truncating PTPRF mutation causes athelia. [A,C]
- 11963406 | Jakobovits A | 2002 | Orv Hetil | [Amastia--pregnancy--delivery].
- 17576506 | Ozsoy Z | 2007 | Aesthetic Plast Surg | Amazia with midface anomaly: case report.
- 37419397 | McCue PM | 2023 | J Equine Vet Sci | Congenital, Inherited Bilateral Amastia in a Quarter Horse Mare. [A,C] (animal)
- 34790789 | Chen X | 2021 | Ann Transl Med | The phenotypic characteristics of patients with athelia and tooth agenesis.
- 23095527 | Nso-Roca AP | 2012 | J Pediatr Adolesc Gynecol | Isolated unilateral amazia: an exceptional breast anomaly. [A,C] ‡
- 19710934 | Klinger M | 2009 | Case Rep Med | Ectodermal dysplasia with amastia: a case of one-step reconstruction. ‡
- 34754686 | Galandarova A | 2021 | Cureus | A Three-Step Reconstruction of the Breast in a Patient With Congenital Unilateral Amastia. ‡
- 34773723 | Yang XR | 2022 | Birth Defects Res | Parietal bone agenesis and athelia in retinoic acid embryopathy: An expansion of the phenotype. [A,C]
- 19533792 | Papadimitriou A | 2009 | Am J Med Genet A | Congenital bilateral amazia associated with bilateral choanal atresia.
- 23896162 | Dreifuss SE | 2014 | J Plast Reconstr Aesthet Surg | Bilateral congenital amazia: a case report and systematic review of the literature. [A,C]
- 5577873 | Imbach P | 1971 | Helv Paediatr Acta | [Athelia and amastia with a dysplastic shoulder girdle. Case report]. ‡
- 13706498 | Goldenring H | 1961 | Yale J Biol Med | Mother and daughter with bilateral congenital amastia. [A,C]
- 35535008 | Jacinto JGP | 2022 | Anim Genet | Is a heterozygous missense variant in SGSH the cause of a syndromic form of congenital amastia in an Original Braunvieh calf? [A,C] (animal) ‡
- 42694113 | Xiao Y | 2026 | Front Oncol | Congenital unilateral athelia associated with mammary Paget's disease, high-grade ductal carcinoma in situ and microinvasive breast cancer: a case report. ‡
- 33830564 | Ito R | 2021 | Congenit Anom (Kyoto) | Breast reconstruction via fat grafting for a patient with bilateral congenital amastia (Finlay-Marks syndrome). [A,C]
- 21453473 | Ausavarat S | 2011 | BMC Med Genet | PTPRF is disrupted in a patient with syndromic amastia.
- 24689965 | Al Marzouqi F | 2014 | Br J Dermatol | Bilateral amastia in a female with X-linked hypohidrotic ectodermal dysplasia. [A,C]
- 15950955 | Ishida LH | 2005 | Br J Plast Surg | Athelia: case report and review of the literature.
- 15138786 | Kumar V | 2004 | Pediatr Surg Int | Tracheoesophageal fistula and amastia with other anomalies: an unusual association. ‡
- 20186805 | Bianca S | 2010 | Am J Med Genet A | Isolated congenital amastia: a subclavian artery supply disruption sequence?
- 10591312 | Perlyn C | 1999 | Arch Pediatr Adolesc Med | Picture of the month. Unilateral amastia (Poland syndrome). ‡
- 31444053 | Laloze J | 2019 | J Plast Reconstr Aesthet Surg | A case series of breast reconstruction for amastia in a family with ectodermic dysplasia. [A,C]
- 1488989 | Breslau-Siderius EJ | 1992 | Am J Med Genet | Ectodermal dysplasia, lipoatrophy, diabetes mellitus, and amastia: a second case of the AREDYLD syndrome.
- 37316189 | Mohajeri A | 2023 | J Med Genet | Dominant negative variants in IKZF2 cause ICHAD syndrome, a new disorder characterised by immunodysregulation, craniofacial anomalies, hearing impairment, athelia and developmental delay. [A,C]
- 18775284 | Alcón Saez JJ | 2008 | An Pediatr (Barc) | [Amastia and athelia as an exceptional presentation of hypohydrotic ectodermal dysplasia in an adolescent female]. ‡
- 3671567 | Hosokawa K | 1987 | Plast Reconstr Surg | Unilateral athelia with a subcutaneous dermoid cyst. ‡
- 22051444 | Hatano A | 2012 | J Plast Reconstr Aesthet Surg | A case of congenital unilateral amastia. ‡
- 692521 | Alikutty KM | 1978 | Mod Vet Pract | Amastia of rear quarters in a cow. ‡ (animal)
- 7471507 | Burck U | 1981 | Clin Genet | Athelia in a female infant - heterozygous for anhidrotic ectodermal dysplasia.
- 10450870 | Amesse L | 1999 | Clin Genet | Vaginal uterine agenesis associated with amastia in a phenotypic female with a de novo 46,XX,t(8;13)(q22.1;q32.1) translocation.
- 543624 | Taylor GA | 1979 | Ann Plast Surg | Reconstruction of congenital amastia with complication. ‡
- 18870143 | Simard R | 1948 | Laval Med | [On a case of amastia]. ‡
- 13232497 | Luque | 1954 | Gynecol Prat | [A case of unilateral amastia]. [A,C] ‡
- 6920344 | Heckmann U | 1982 | Geburtshilfe Frauenheilkd | [Congenital bilateral amastia in a mother and a daughter (author's transl)].

**C only (12):**
- 32083401 | Baldridge D | 2020 | Am J Med Genet A | Phenotypic expansion of KMT2D-related disorder: Beyond Kabuki syndrome.
- 35971836 | Ramspacher J | 2022 | Acta Derm Venereol | Becker's Naevus Syndrome with Breast Aplasia Due to Postzygotic Mutation of ACTB.
- 30877446 | Liu C | 2019 | Aesthetic Plast Surg | Breast Reconstruction in Poland Syndrome Patients with Latissimus Dorsi Myo Flap and Implant: An Efficient Endoscopic Approach Using Single Transverse Axillary Incision.
- 29859071 | Cornelissen AJM | 2018 | BMC Womens Health | What does a breast feel like? A qualitative study among healthy women.
- 14888552 | Osbourn RA | 1952 | J Am Med Assoc | Congenital ectodermal defect with amastia.
- 13218315 | Luque y Bletran F | 1954 | An R Acad Nac Med (Madr) | [A case of partial amastia]. ‡
- 26440664 | Wohlfart S | 2016 | Am J Med Genet A | A novel missense mutation in the gene EDARADD associated with an unusual phenotype of hypohidrotic ectodermal dysplasia.
- 23210707 | Haghighi A | 2013 | Br J Dermatol | Whole-exome sequencing identifies a novel missense mutation in EDAR causing autosomal recessive hypohidrotic ectodermal dysplasia with bilateral amastia and palmoplantar hyperkeratosis.
- 24101164 | Dutta D | 2014 | Indian J Pediatr | Lack of thelarche as the presenting feature of bilateral congenital amastia. ‡
- 13308456 | Osbourn RA | 1956 | Med Ann Dist Columbia | Congenital ectodermal defect with amastia. ‡
- 13711738 | Harris HI | 1961 | J Int Coll Surg | Research in plastic implants. Their use in augmentation for amastia or hypomastia. ‡
- 13361489 | Malagon V | 1956 | AMA Arch Derm | Congenital anhidrotic ectodermal and mesodermal dysplasia; report of two cases with atrichia and amastia.

**B only (60).** The first 17 are verbatim. Items from 11091655 onward come from the ‡ summary, except those confirmed by efetch.
- 32309101 | Muto M | 2020 | Plast Reconstr Surg Glob Open | Absent Internal Mammary Recipient Vein in Autologous Breast Reconstruction.
- 1587536 | Lidereau R | 1992 | Hum Genet | Absence of p53 germ-line mutations in bilateral breast cancer patients.
- 1096194 | Pierre ML | 1975 | Plast Reconstr Surg | Treatment of unilateral congenital hypoplasia or absence of the breast.
- 10962578 | Rahman N | 2000 | Oncogene | Absence of evidence for a familial breast cancer susceptibility gene at chromosome 8p12-p22.
- 33883917 | Su S | 2021 | Clin Cosmet Investig Dermatol | Three Cases of Bilateral Breast Absence Associated with Familial Congenital Ectodermal Defects.
- 1799422 | Le Merrer M | 1991 | Genet Couns | Scalp defect, nipples absence and ears abnormalities: an other case of Finlay syndrome.
- 20581046 | Koike S | 2010 | J Mol Diagn | Absence of the caveolin-1 P132L mutation in cancers of the breast and other organs.
- 35847954 | Coillard L | 2022 | Front Oncol | The NFAT3/RERG Complex in Luminal Breast Cancers Is Required to Inhibit Cell Invasion and May Be Correlated With an Absence of Axillary Lymph Nodes Colonization.
- 33151558 | Gernaat SAM | 2021 | Eur J Cancer Care (Engl) | Sickness absence and disability pension among swedish women prior to breast cancer relapse with a special focus on the roles of treatment and comorbidity.
- 7436272 | Fodor PB | 1980 | Ann Plast Surg | Latissimus dorsi muscle flap in reconstruction of congenitally absent breast and pectoralis muscle.
- 20896687 | Hutchinson J | 1886 | Med Chir Trans | Congenital Absence of Hair and Mammary Glands with Atrophic Condition of the Skin and its Appendages, in a Boy whose Mother had been almost wholly Bald from Alopecia Areata from the age of Six.
- 8365732 | Wooster R | 1993 | Hum Genet | Absence of linkage to the ataxia telangiectasia locus in familial breast cancer.
- 1481852 | Franceschini P | 1992 | Am J Med Genet | Possible relationship between ulnar-mammary syndrome and split hand with aplasia of the ulna syndrome.
- 16080966 | Bellosillo B | 2005 | Cancer Genet Cytogenet | Absence of CHEK2 mutations in Spanish families with hereditary breast cancer.
- 18841336 | Okumura T | 1998 | Breast Cancer | Japanese late-onset breast cancer families: Their clinicopathological characteristics and absence of BRCA1 and BRCA2 germline mutations.
- 1650463 | Halper S | 1991 | Pediatr Dermatol | Aplasia cutis congenita associated with syndactyly and supernumerary nipples: report of a second family with similar clinical findings.
- 3837197 | Furukawa M | 1985 | Osaka City Med J | Reconstruction of congenitally absent breast and pectoralis major muscle with latissimus dorsi muscle flap.
- 11091655 | Okumura T | 1998 | Breast Cancer | Japanese Late-Onset Breast Cancer Families: Their Clinicopathological Characteristics and Absence of BRCA1 and BRCA2 Germline Mutations. ‡
- 10883619 | Lin KY | 2000 | Plast Reconstr Surg | Complete breast absence revisited.
- 19980793 | Cockayne EA | 1919 | Proc R Soc Med | Congenital Absence of the Lower Portion of the Left Pectoralis Major Muscle and Left Mammary Gland. ‡
- 26625823 | Chakraborty A | 2015 | Asian Pac J Cancer Prev | Absence of 185delAG and 6174delT Mutations among Breast Cancer Patients of Eastern India. ‡
- 9413938 | Appleby JM | 1997 | Br J Cancer | Absence of mutations in the ATM gene in breast cancer patients with severe responses to radiotherapy. ‡
- 42004767 | Lima W | 2026 | Plast Reconstr Surg Glob Open | Absence of Latissimus Dorsi Muscle in Delayed Breast Reconstruction: Conversion to a Thoracodorsal Artery Perforator Flap. ‡
- 20875877 | Iniesta MD | 2010 | Cancer Genet Cytogenet | Absence of CHEK2*1100delC mutation in families with hereditary breast cancer in North America. ‡
- 9383029 | Plessis G | 1997 | Clin Genet | Scalp defect, absence of nipples, ear anomalies, renal hypoplasia: another case of Finlay-Marks syndrome.
- 7284970 | Adami HO | 1981 | Cancer | Characteristics of familial breast cancer in Sweden: absence of relation to age and unilateral versus bilateral disease. ‡
- 18567944 | Tapia T | 2008 | Epigenetics | Promoter hypermethylation of BRCA1 correlates with absence of expression in hereditary breast cancer tumors. ‡
- 19340624 | Czeczuga-Semeniuk E | 2009 | Gynecol Endocrinol | The vitamin A family can significantly decrease the expression of ERbeta of ERs positive breast cancer cells in the presence or absence of ER ligands and paclitaxel. ‡
- 15920544 | Bhargava R | 2005 | Mod Pathol | EGFR gene amplification in breast cancer: correlation with epidermal growth factor receptor mRNA and protein expression and HER-2 status and absence of EGFR-activating mutations. ‡
- 14139675 | Leopardi G | 1964 | Minerva Med | [Association of dorsal curvature and congenital aplasia of the pectoral muscle and mammary gland]. ‡
- 14432862 | Pierre M | 1960 | Ann Chir Plast | [Apropos of 2 cases of congenital absence of a mammary gland]. ‡
- 8692154 | Brower ST | 1995 | Mt Sinai J Med | Breast cancer and family history: levels of lipid-associated sialic acid in plasma and absent family history of breast cancer in women who have breast tumors. ‡
- 23167364 | Roy AG | 2012 | Asian Pac J Cancer Prev | Absence of p53 gene mutations in exons 5 - 7 among breast cancer patients of Bengalee Hindu caste females, West Bengal, India. ‡
- 22617030 | Eastman BM | 2012 | Cell Signal | A transformation in the mechanism by which the urokinase receptor signals provides a selection advantage for estrogen receptor-expressing breast cancer cells in the absence of estrogen. ‡
- 1156684 | Verma IC | 1975 | Birth Defects Orig Artic Ser | Familial male pseudohermaphroditism with female external genitalia, presence of labial testes, male habitus and voice, and complete absence of Müllerian structures and lack of breast development. ‡
- 17385192 | Geirdal AØ | 2008 | Psychooncology | The relationship between coping strategies and anxiety in women from families with familial breast-ovarian cancer in the absence of demonstrated mutations. ‡
- 19333752 | Torres D | 2009 | Breast Cancer Res Treat | Absence of the BRCA1 del (exons 9-12) mutation in breast/ovarian cancer families outside of Mexican Hispanics. ‡
- 13442684 | Marie J | 1957 | Sem Hop | [Congenital adrenal hyperplasia in the absence of urogenital sinus & accompanied by premature development of breasts]. ‡
- 13327449 | Marie J | 1955 | Ann Endocrinol (Paris) | [Case report on congenital adrenal hyperplasia with premature development of the breast and absence of urogenital sinus]. ‡
- 12641565 | Agarwal D | 2003 | Differentiation | Expression of matrix metalloproteinase 8 (MMP-8) and tyrosinase-related protein-1 (TYRP-1) correlates with the absence of metastasis in an isogenic human breast cancer model. ‡
- 27313475 | Isfoss BL | 2016 | Breast Cancer (Dove Med Press) | The absence of aldehyde dehydrogenase 1 A1-positive cells in benign mammary stroma is associated with risk factors for breast cancer. ‡
- 12456807 | Miyoshi K | 2002 | Mol Endocrinol | Mammary epithelial cells are not able to undergo pregnancy-dependent differentiation in the absence of the helix-loop-helix inhibitor Id2. ‡
- 12676924 | Monteiro AN | 2003 | J Med Genet | Absence of constitutional H2AX gene mutations in 101 hereditary breast cancer families. ‡
- 8398277 | Preudhomme C | 1993 | Eur J Cancer | Absence of germline mutations of exons 5 to 8 of the P53 gene in 26 breast cancer families from the north of France. ‡
- 7726142 | Lespagnard L | 1995 | Am J Clin Pathol | Absence of Epstein-Barr virus in medullary carcinoma of the breast as demonstrated by immunophenotyping, in situ hybridization and polymerase chain reaction. ‡
- 19199269 | Abreu AP | 2008 | Int J Biol Markers | Expression of heterochromatin protein 1 in the primary tumor of breast cancer patients in the presence or absence of occult metastatic cells in the bone marrow. ‡
- 11477142 | Vaziri SA | 2001 | Mol Pathol | Absence of CCND1 gene amplification in breast tumours of BRCA1 mutation carriers. ‡
- 15951962 | Geirdal AØ | 2005 | Fam Cancer | Psychological distress in women at risk of hereditary breast/ovarian or HNPCC cancers in the absence of demonstrated mutations. ‡
- 11297619 | Wysolmerski JJ | 2001 | J Clin Endocrinol Metab | Absence of functional type 1 parathyroid hormone (PTH)/PTH-related protein receptors in humans is associated with abnormal breast development and tooth impaction.
- 6721193 | Booth DH | 1984 | Anat Anz | Congenital absence of the breast. ‡
- 10471049 | Bebb DG | 1999 | Br J Cancer | Absence of mutations in the ATM gene in forty-seven cases of sporadic breast cancer. ‡
- 14157150 | Pierer H | 1964 | Klin Med Osterr Z Wiss Prakt Med | [Hypertrophy, aplasia and precancerosis of the breast]. ‡
- 15295398 | Martínez-Chéquer JC | 2004 | Am J Obstet Gynecol | Congenital absence of the breasts: a case report. ‡
- 5681165 | Tawil HM | 1968 | J Pediatr | Congenital absence of the breasts.
- 23476876 | Yazawa M | 2013 | Case Rep Surg | Treatment of congenital absence of the mammary gland. ‡
- 3000680 | Halkar RK | 1985 | Clin Nucl Med | Congenital absence of the mammary gland. ‡
- 5713886 | Brands T | 1968 | Med Welt | [Congenital unilateral aplasia of the left breast]. ‡
- 5465320 | Miyake I | 1970 | Keisei Geka | [Absence or hypoplasia of breasts and their reconstruction]. ‡
- 5358855 | Szyjkowski A | 1969 | Wiad Lek | [A case of congenital mammary aplasia]. ‡
- 21573431 | Tokino T | 1993 | Int J Oncol | Absence of germline prohibitin mutations in early-onset breast-cancer. ‡

## Abstracts: familial, inherited, isolated or syndromic breast/nipple absence, and reviews

Quotes are verbatim from the efetch text. Line breaks in the source were joined. Each quote is under 125 characters. Anything not in quotation marks is my paraphrase. "Inheritance" means what the abstract states, and I say so when it is inferred.

**1. Borck G, et al. Hum Genet 2014;133(8):1041-7. PMID 24781087.** Abstract: yes.
- Three affected children (a girl and two boys) from two branches of one consanguineous family. Nipple anomalies range from unilateral hypothelia to bilateral athelia. No other consistent anomaly except an eyebrow shape.
- Gene: homozygous frameshift in PTPRF. Inheritance is implied recessive by consanguinity; the abstract does not name it.
- Quotes: "three children from two branches of an extended consanguineous Israeli Arab family"; "we identified a homozygous frameshift mutation in PTPRF as the likely cause of nipple anomalies in this family"; "but no other consistently associated anomalies except a characteristic eyebrow shape"

**2. Ausavarat S, et al. BMC Med Genet 2011;12:46. PMID 21453473.** Abstract: yes.
- One woman with bilateral amastia, ectodermal dysplasia and unilateral renal agenesis. Balanced translocation t(1;20)(p34.1;q13.13) interrupts PTPRF. The patient's PTPRF RNA and protein were lower than in unaffected relatives.
- Mother and sisters carry the translocation. No definite pathogenic mutation was found on the paternal allele.
- Quotes: "identified a woman with bilateral amastia, ectodermal dysplasia and unilateral renal agenesis"; "the patient's mother and sisters also harbored the translocated chromosome"; "her unaffected family members"

**3. Mohajeri A, et al. J Med Genet 2023;60(11):1092-1104. PMID 37316189.** Abstract: yes.
- Two unrelated probands with immune dysregulation, craniofacial anomalies, hearing loss, athelia and developmental delay.
- De novo heterozygous dominant-negative IKZF2 variants. Not familial; athelia is one feature of a new syndrome.
- Quotes: "Genome sequencing revealed de novo heterozygous variants that alter the critical DNA-binding zinc fingers"; "two unrelated individuals with a phenotype of immune dysregulation combined with syndromic features"

**4. Su S, et al. Clin Cosmet Investig Dermatol 2021;14:377-383. PMID 33883917.** Abstract: yes.
- Three people in two generations: a brother and sister, and their father. All have absent breasts, nipples and areolae, with facial and finger deformities.
- Heterozygous KCTD1 c.2020A>T (p.i674f), inherited from the father. The abstract does not name a syndrome. Dominant inheritance is not stated.
- Case 2 is female; case 1's sex is not stated.
- Quotes: "Three patients (case 1 and case 2 are a brother-sister relationship; case 3 is their father)"; "A heterozygous mutation of the KCTD1 gene c.2020A>T (p.i674f), a mutation inherited from case 3"

**5. Le Merrer M, et al. Genet Couns 1991;2(4):233-6. PMID 1799422.** Abstract: yes.
- Second family with scalp defect, abnormal ears and absent nipples. Finlay described this as autosomal dominant. Number of affected people not given.
- Quotes: "Bilateral absence of nipples is an exceptional defect"; "described by Finlay as an autosomal dominant trait"

**6. Plessis G, et al. Clin Genet 1997;52(4):231-4. PMID 9383029.** Abstract: yes.
- One new case: a 23-year-old woman with scalp defect, unusual ears and absent nipples. Renal insufficiency and cataract are mentioned.
- Finlay and Marks described the association as autosomal dominant.
- Quotes: "described by Finlay & Marks as an autosomal dominant trait"; "We report a new case in a 23-year-old woman"

**7. Goldenring H, Crelin ES. Yale J Biol Med 1961;33(6):466-7. PMID 13706498.** Abstract: no (PubMed has none). Title only: mother and daughter with bilateral congenital amastia. The full text is at PMC2604193, which I did not fetch.

**8. Heckmann U. Geburtshilfe Frauenheilkd 1982;42(4):318-20. PMID 6920344.** Abstract: uncertain. PubMed flags none, but the record has an English paragraph after the German article label. I treat it as text from the record, not a confirmed abstract.
- Mother (23 years, bilateral amastia) and newborn daughter (bilateral amastia). Both have a mild hook finger of the fifth finger. Mother had 19 permanent teeth.
- Author suggests a sex-linked recessive gene, with anhydrotic ectodermal dysplasia as the context.
- Quotes: "This type of manifestation of a congenital anhydrotic ectodermal dysplasia is probably due to a sex-linked recessive gene"; "The mature newborn female also showed congenital bilateral amastia"

**9. Papadimitriou A, et al. Am J Med Genet A 2009;149A(7):1529-31. PMID 19533792.** Abstract: yes.
- One 13.5-year-old girl with bilateral amazia (absent breast tissue, hypoplastic areolae, nipples present) and bilateral complete choanal atresia. No family history stated.
- Authors suggest the two anomalies may be etiologically related.
- Quotes: "Congenital absence of breast development is a very rare abnormality"; "whereas both nipples were formed"; "The coexistence of congenital bilateral amazia and bilateral complete choanal atresia suggests"

**10. Tawil HM, Najjar SS. J Pediatr 1968;73(5):751-3. PMID 5681165.** Abstract: no. Title only: congenital absence of the breasts.

**11. Burck U, Held KR. Clin Genet 1981;19(2):117-21. PMID 7471507.** Abstract: yes.
- Female infant with athelia. Mother, maternal aunt and grandmother have hypodontia, sparse hair, and small breasts with mammillary hypoplasia.
- Authors suggest heterozygous anhidrotic ectodermal dysplasia.
- Quotes: "Her mother, maternal aunt and grandmother show hypodontia, sparse hair and small breasts"; "suggest a heterozygous state of anhidrotic ectodermal dysplasia as the most likely explanation"

**12. Breslau-Siderius EJ, et al. Am J Med Genet 1992;44(3):374-7. PMID 1488989.** Abstract: yes.
- One 19-year-old woman with ectodermal dysplasia, lipoatrophy, diabetes mellitus and amastia. A second case of AREDYLD syndrome. No family data in the abstract.
- Quote: "A 19-year-old female with ectodermal dysplasia, lipoatrophy, diabetes mellitus, and amastia is described"

**13. Al Marzouqi F, et al. Br J Dermatol 2014;171(3):671-3. PMID 24689965.** Abstract: no (letter). Title only: bilateral amastia in a female with X-linked hypohidrotic ectodermal dysplasia.

**14. Haghighi A, et al. Br J Dermatol 2013;168(6):1353-6. PMID 23210707.** Abstract: no. Title only: autosomal recessive hypohidrotic ectodermal dysplasia with bilateral amastia, caused by a novel EDAR missense variant.

**15. Laloze J, et al. J Plast Reconstr Aesthet Surg 2019;72(10):1700-1738. PMID 31444053.** Abstract: no. Title only: a case series of breast reconstruction for amastia in a family with ectodermal dysplasia. Family size and genetics are not available from the record.

**16. Wohlfart S, et al. Am J Med Genet A 2016;170A(1):249-53. PMID 26440664.** Abstract: yes.
- Family with hypohidrotic ectodermal dysplasia. Gene: EDARADD c.367G>A (p.Asp123Asn). Inheritance is not stated in the abstract.
- Female family members have unilateral or bilateral amazia. An affected girl had bilateral ovarian teratomas.
- Quotes: "Female members of the affected family showed either unilateral or bilateral amazia"; "an affected girl developed bilateral ovarian teratomas"

**17. Franceschini P, et al. Am J Med Genet 1992;44(6):807-12. PMID 1481852.** Abstract: yes. PubMed tags this as a review, but the abstract describes one family.
- Three-generation family with ulnar-mammary syndrome features, including nipple and apocrine gland hypoplasia. The index patient had a split hand.
- Inheritance is not stated in the abstract.
- Quotes: "We describe a 3-generation family in which mother, maternal grandfather, and 2 (male and female) children"; "hypoplasia of nipples and apocrine glands"

**18. Wysolmerski JJ, et al. J Clin Endocrinol Metab 2001;86(4):1788-94. PMID 11297619.** Abstract: yes.
- Two fetuses with Blomstrand chondrodysplasia, caused by PTHR1 loss-of-function, lack nipples and breasts. Not a familial report.
- Quotes: "These fetuses lack nipples and breasts"; "loss-of-function mutations in the PTHR1 gene result in a rare, lethal form of dwarfism"

**19. Lin KY, et al. Plast Reconstr Surg 2000;106(1):98-101. PMID 10883619.** Abstract: yes.
- Mother and daughter with congenital complete breast absence. Mother had bilateral TRAM flap reconstruction.
- Authors note heterogeneity in presentation and inheritance.
- Quotes: "The literature shows that there is much heterogeneity in its presentation as well as its inheritance"; "We described a mother and daughter with the condition"

**20. Ishida LH, et al. Br J Plast Surg 2005;58(6):833-7. PMID 15950955.** Abstract: yes. This is a case report with a literature review.
- One patient with bilateral athelia and no other anomalies. Authors propose loss of PTHrP in the epithelium as a mechanism.
- Quotes: "This paper described a case of bilateral athelia without other alterations"; "The absence of nipple-areola complex is a rare entity and is always associated with other anomalies"

**21. Dreifuss SE, et al. J Plast Reconstr Aesthet Surg 2014;67(1):27-33. PMID 23896162.** Abstract: yes. Review of amazia, plus one case.
- Systematic review: 13 articles, 54 reconstructed patients. Also one bilateral amazia case.
- Familial data are not reported in the abstract.
- Quotes: "13 ultimately met the inclusion criteria and 54 individual patient reconstructions were identified"; "Amazia, a very rare condition characterised by a complete lack of breast tissue"

**22. Jakobovits A. Orv Hetil 2002;143(10):511-2. PMID 11963406.** Abstract: a one-sentence English abstract in a Hungarian article.
- One young woman with bilateral amastia who had two pregnancies.
- Quote: "The author describe bilateral amastia in a young woman."

**Abstract not available (title only):**
- Osbourn RA. J Am Med Assoc 1952;148(8):644-5. PMID 14888552. Congenital ectodermal defect with amastia.
- Malagon V, Taveras JE. AMA Arch Derm 1956;74(3):253-8. PMID 13361489. Two cases with atrichia and amastia.
- Hutchinson J. Med Chir Trans 1886;69:473-7. PMID 20896687. A boy with absent hair and mammary glands; his mother had alopecia areata.
- Amesse L, et al. Clin Genet 1999;55(6):493-5. PMID 10450870. De novo translocation with amastia; not familial.

**Not in the retrieved hits:** Fraser, Trier, Wilson, Nelson & Cooper, Rich, and Kowlessar did not appear in the retrieved PMIDs. A and B were capped at 60 of 91 and 75 hits, so they may be in the unretrieved tail. I did not search further.

**Excluded as non-human:** 35535008 (calf), 37419397 (mare), 692521 (cow).

**Relevant hits not fetched:** 35971836 (somatic postzygotic ACTB, Becker naevus with breast aplasia), 1650463 (aplasia cutis with supernumerary nipples, second family), 10591312 (Poland syndrome, unilateral amastia).

**URLs read:**
- esearch: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=60&sort=relevance&term=` with terms A, B and C as given.
- esummary: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=...` in three batches (A, B, C hits).
- efetch: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=...` in six batches, covering the 28 PMIDs in section "Abstracts" above.

Mechanism and syndromic-differential sources are in hand; I'm waiting on the search for the original familial case reports and checking a couple of the key ones directly.

# Breasts and/or Nipples, Aplasia or Hypoplasia of, 1 (BNAH1; MONDO:0100490; OMIM:113700): Research Report

**Scope and interpretation.** BNAH1 has **no known causal gene**; it is a "molecular basis unknown" phenotype entry. Autosomal recessive BNAH2 (OMIM:616001, MONDO:0014450) is the *PTPRF* entity and is kept separate here. PTPRF and mouse data are used only as mechanistic leads, not as BNAH1 evidence.

**Retrieval caveats.**
- **OMIM was not read directly.** omim.org returned HTTP 403. OMIM-derived content comes from MedGen, CISMeF, Monarch/HPOA and MONDO (structured-database mirrors).
- **Quotes need re-verification.** PubMed abstracts were retrieved through an intermediary fetch tool. Quotes are short excerpts reported as exact, but I did not view the raw records myself; check each against PubMed before using it as a YAML `snippet`.
- **Several key papers have no PubMed abstract.** Trier 1965, Wilson 1972, Kowlessar 1968, Goldenring 1961 and Tawil 1968 are title-only. Full texts of Goldenring 1961 and Borck 2014 were not accessible.
- **GO, CL and UBERON IDs were not retrieved.** I give labels only; IDs need an OLS lookup.

---

## 1. Disease Information

**Overview.** BNAH1 is the OMIM entry for isolated, apparently autosomal dominant congenital absence or hypoplasia of the breasts and/or nipples.
- MedGen's OMIM-derived definition distinguishes amastia (absent breast and nipple), athelia (absent nipple) and amazia (absent mammary gland). It notes bilateral absence may be isolated or syndromic, citing anhidrotic ectodermal dysplasia (305100) and Poland syndrome (173800) ([MedGen 1899070](https://www.ncbi.nlm.nih.gov/medgen/?term=113700)).
- MedGen also states the genetic heterogeneity: AR BNAH2 (616001) is caused by *PTPRF* mutation on 1p34.
- CISMeF's OMIM mirror lists the entry type as "Phenotype or locus, molecular basis unknown" and inheritance as "Autosomal dominant" ([CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_113700)).

**Identifiers.**

| Resource | Identifier | Source / note |
|---|---|---|
| MONDO | MONDO:0100490 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0100490); no definition, no gene axiom |
| MONDO parent | MONDO:0015855 "isolated congenital breast hypoplasia/aplasia" | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0100490) |
| OMIM | 113700 | MONDO equivalentTo |
| GARD | 0015045 | MONDO xref |
| MedGen | UID 1899070; C6071834 | MedGen |
| UMLS | C0432357 | CISMeF only; conflicts with the MedGen concept ID, so probably a broader concept |
| Orphanet (parent grouping) | ORPHA:180188 "Isolated congenital breast hypoplasia/aplasia" | CISMeF and web search; not BNAH1-specific; number not checked on orpha.net |
| ICD-10 | Q83.0 | Orphanet-derived mirror; broader concept |
| ICD-11 | LB6Y | [KEGG H02811](https://www.kegg.jp/entry/H02811); residual category |
| MeSH | "athelia" C535565 | MONDO related synonym |
| NCIt | "Amastia" C118459 | CISMeF mapping |
| KEGG | H02811 | lumps 113700 and 616001; lists PTPRF |

**Synonyms.** BNAH1; AMASTIA; ATHELIA; AMAZIA (OMIM alternative titles via CISMeF/MedGen).

**Lump/split flags.**
- MONDO also has MONDO:0007238 "amastia" with "BNAH1" as a narrow synonym, a potential duplicate of MONDO:0100490.
- KEGG H02811 merges BNAH1 and BNAH2 under PTPRF. Do not import its gene annotation into BNAH1.

**Data provenance.** All information is aggregated disease-level resources plus single-family case reports. No registry, cohort or EHR-derived data were found.

---

## 2. Etiology

**Causal factors.** Presumed monogenic, autosomal dominant, gene unknown. The evidence is a handful of pedigrees, all primary literature (case reports):

| Report | PMID | Finding | Abstract? |
|---|---|---|---|
| Nelson & Cooper 1982, S Afr Med J | 7064019 | Father and 2 of 3 daughters; "hypoplasia or absence of the nipples with varying degrees of breast hypoplasia"; "The mode of inheritance of this combination of defects is autosomal dominant." | Yes |
| Wilson, Hall & Ebbin 1972, Humangenetik | 5082094 | Title: "Dominant inheritance of absence of the breast." | No |
| Goldenring & Crelin 1961, Yale J Biol Med | 13706498 | Title: "Mother and daughter with bilateral congenital amastia." | No |
| Lin et al. 2000, Plast Reconstr Surg | 10883619 | "We described a mother and daughter with the condition"; "much heterogeneity in its presentation as well as its inheritance" | Yes |
| Patil et al. 2013, Indian J Pediatr | 23255076 | Neonate with bilateral amastia and maternal family history (per search summary) | Not checked |
| Trier 1965, Plast Reconstr Surg | 5319112 | "Complete breast absence. Case report and review of the literature." | No |
| Fraser 1956 | none | "Dominant inheritance of absent nipples and breasts"; seen only as a reference-list entry in Borck 2014 | Not retrievable |

Nelson & Cooper is the best-documented BNAH1-like pedigree; its male-to-male… correction, male-to-female transmission (father to daughters) and an affected male argue against sex-limited expression.

**Reports that may not be BNAH1.**
- Kowlessar & Orti 1968 (PMID 5635066, "Complete breast absence in siblings") and Tawil & Najjar 1968 (PMID 5681165) are sibling/recessive-pattern leads, more consistent with BNAH2-like inheritance. Both are title-only.
- Heckmann 1982 (PMID 6920344): mother and daughter with bilateral amastia, but with fifth-finger anomaly and 19 permanent teeth in the mother; the author attributed it to anhidrotic ectodermal dysplasia. Likely syndromic.
- Rich et al. 1987 (PMID 3795344): "autosomal dominant" amastia with ureteral triplication and multiple dysmorphic features. Syndromic.

**Genetic risk factors, modifiers, protective factors, gene–environment interactions.** None retrieved for BNAH1.

**Environmental phenocopy.** Yang et al. 2022 (PMID 34773723) report athelia in retinoic acid embryopathy (title only; single case report). This is a differential, not a BNAH1 risk factor.

---

## 3. Phenotypes

HPO annotations for OMIM:113700 (HPOA via [Monarch](https://api.monarchinitiative.org/v3/api/association?subject=MONDO:0100490&category=biolink:DiseaseToPhenotypicFeatureAssociation&limit=100); structured database, no publications attached):

| Phenotype | HPO | Frequency (HPOA) | Onset / course | Comment |
|---|---|---|---|---|
| Absent nipple | HP:0002561 | not given | Congenital, stable | Core feature |
| Aplasia/hypoplasia of the nipples | HP:0006709 | not given | Congenital, stable | Hypoplasia-to-absence range within one family (PMID 7064019) |
| Aplasia/hypoplasia of the breasts | HP:0010311 | not given | Congenital; evident in females at puberty | Core feature |
| Hypoplastic areola | HP:0100853 | Very rare (HP:0040284) | Congenital | |
| Choanal atresia | HP:0000453 | Occasional (HP:0040283) | Congenital | See note below |

CISMeF additionally lists Breast and nipple hypoplasia/aplasia (HP:0006652).

**Choanal atresia.** The only retrieved primary support is a single sporadic case: Papadimitriou et al. 2009 (PMID 19533792), a 13.5-year-old girl with bilateral amazia and bilateral choanal atresia, "whereas both nipples were formed". I would not carry this annotation as an established BNAH1 feature without reading the OMIM text.

**Presentation pattern (inference from case titles and abstracts).**
- Athelia is detectable at birth in both sexes.
- Amazia with nipples present typically presents as absent thelarche; Dutta et al. 2014 (PMID 24101164) is titled "Lack of thelarche as the presenting feature of bilateral congenital amastia."
- Pubertal hormone status is expected to be normal, but I retrieved no source documenting this for BNAH1.

**Associated anomalies overall.** A literature review (Chen et al. 2021, PMID 34790789; [PMC8576720](https://pmc.ncbi.nlm.nih.gov/articles/PMC8576720)) describes these defects as predominantly isolated, with "approximately 15% are associated with other anomalies". Ishida et al. 2005 (PMID 15950955) contradicts this for athelia specifically: "is always associated with other anomalies". The conflict is unresolved.

**Quality of life.** No EQ-5D/SF-36 or other QoL data retrieved. Functional and psychosocial impacts (inability to breastfeed, body image) are inference.

---

## 4. Genetic/Molecular Information

- **Causal gene:** none. No ClinVar, ClinGen, HGMD, gnomAD or GTR content can exist for a gene-less entry; I did not query those databases.
- **Pathogenic variants, variant classes, allele frequencies, functional consequence:** not available.
- **Origin:** germline assumed from vertical transmission. A somatic phenocopy exists: Becker naevus syndrome with breast aplasia due to postzygotic *ACTB* mutation (Ramspacher et al. 2022, PMID 35971836; title only).
- **Modifiers, epigenetics:** nothing retrieved.
- **Chromosomal:** no recurrent abnormality. A de novo t(8;13)(q22.1;q32.1) with amastia and Müllerian agenesis (Amesse et al. 1999, PMID 10450870) is syndromic.

**Candidate genes for unsolved dominant families (model inference from the differential, not BNAH1 evidence).**
- *PTPRF*: biallelic loss causes BNAH2 (Borck et al. 2014, PMID 24781087). In Ausavarat et al. 2011 (PMID 21453473) a translocation disrupting one allele was also carried by the unaffected mother and sisters, and no second hit was found, so heterozygous loss alone does not appear sufficient.
- *KCTD1*: scalp-ear-nipple syndrome (Marneros et al. 2013, PMID 23541344).
- *TBX3*: ulnar-mammary syndrome (Bamshad et al. 1997, PMID 9207801).
- *TP63*: limb-mammary syndrome (van Bokhoven et al. 2001, PMID 11462173).
- *EDA/EDAR/EDARADD*: ectodermal dysplasias with amastia (PMIDs 18816645, 26440664, 23210707).
- *IKZF2*: ICHAD syndrome with athelia (Mohajeri et al. 2023, PMID 37316189).

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributor to BNAH1 was retrieved. The retinoic acid embryopathy report (PMID 34773723) is the only teratogenic association found, and only as a differential.

---

## 6. Mechanism / Pathophysiology

No mechanism has been demonstrated for BNAH1. The chain below is **inferred** from related human disorders and mouse models.

1. An unknown heterozygous germline variant (inferred from dominant pedigrees, PMIDs 7064019 and 5082094) is presumed to perturb a gene acting in embryonic mammary development.
2. This leads to failed or incomplete specification or maintenance of the mammary placode along the ventral ectoderm (inferred). Mouse data define the pathways required:
   - Wnt/LEF1: Lef1-null mice "lack teeth, mammary glands, whiskers, and hair" (van Genderen et al. 1994, PMID 7958926).
   - TBX3: "Tbx3 is essential for induction of the mammary placodes in mice", with haploinsufficiency affecting placode maintenance (Jerome-Majewska et al. 2005, PMID 16222716).
   - FGF10/FGFR2b: required for "placodes 1, 2, 3 and 5" (Mailleux et al. 2002, PMID 11782400).
   - NRG3: "acts during specification of the mammary placode" (Howard 2008 review, PMID 18418701).
3. **Branch A (placode failure)** results in absence of both gland and nipple (amastia), because the epithelial bud that induces the nipple never forms (inferred).
4. **Branch B (epithelial–mesenchymal signalling failure after bud formation)** results in absent ducts and/or absent nipple:
   - Mouse: rescued PTHrP-knockout mice "are devoid of mammary epithelial ducts" (Wysolmerski et al. 1998, PMID 9477327); PTHrP sensitises mesenchyme to BMP4 (Hens et al. 2007, PMID 17301089).
   - Human: fetuses with *PTHR1* loss (Blomstrand chondrodysplasia) "lack nipples and breasts" (Wysolmerski et al. 2001, PMID 11297619).
   - Ishida et al. 2005 (PMID 15950955) proposed epithelial PTHrP loss as the mechanism for isolated athelia; this is a hypothesis.
5. **Branch C (nipple–areola-specific defect)** results in athelia or hypothelia with preserved gland. Human support comes from BNAH2: "a key role for PTPRF in the development of the nipple-areola region" (PMID 24781087). KEGG H02811 describes PTPRF as an adherens-junction phosphatase that may influence Wnt signalling; that is a database statement I did not verify in primary literature.
6. The congenital structural deficit leads to absent thelarche and breast development at puberty despite presumed normal hormonal drive, and to absent or impaired lactation (inferred).

**Evidence that a vascular rather than genetic mechanism has been proposed.** Bianca et al. 2010 (PMID 20186805) is titled "Isolated congenital amastia: a subclavian artery supply disruption sequence?" (title only; hypothesis, more relevant to sporadic or unilateral cases).

**Checklist categories.**
- Molecular pathways: Wnt/β-catenin–LEF1, FGF10–FGFR2b, NRG3–ERBB4, PTHrP–PTHR1–BMP4, EDA–EDAR (all from related conditions or mouse).
- Cellular processes: placode specification, epithelial–mesenchymal induction.
- Protein dysfunction, metabolic, immune, tissue damage, biochemical, epigenetic: not applicable or no data.
- Omics, single-cell, spatial, functional screens: nothing retrieved for BNAH1.

**Suggested ontology labels (IDs not retrieved; verify in OLS).**
- GO biological process: mammary gland development; mammary placode formation; nipple development; epithelial–mesenchymal signalling.
- CL: mammary gland epithelial cell; mesenchymal cell.

---

## 7. Anatomical Structures Affected

- **Organs:** breast (mammary gland), nipple, areola. No secondary organ involvement in the isolated form.
- **Body system:** integument / ectodermal appendages.
- **Tissue and cell:** mammary epithelium and underlying mammary mesenchyme (inferred from mouse models in section 6).
- **Subcellular:** unknown.
- **Laterality:** OMIM-derived text and familial reports emphasise bilateral involvement (PMIDs 13706498, 6920344). Unilateral amazia or amastia is usually sporadic or Poland-associated in the retrieved titles (PMIDs 23095527, 10591312). In the PTPRF family, severity ranged from unilateral hypothelia to bilateral athelia (PMID 24781087).
- **UBERON labels (IDs not retrieved):** breast; mammary gland; nipple; areola.

---

## 8. Temporal Development

- **Onset:** congenital.
- **Recognition:** athelia at birth; amazia at puberty (PMID 24101164, title).
- **Course:** static structural defect, lifelong. No remission, no staging.
- **Critical period:** embryonic mammary placode and bud formation (inferred from mouse data).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant per OMIM mirrors and PMID 7064019. CISMeF's HPO list also carries "X-linked inheritance" (HP:0001417); I could not determine which reference this derives from. Heckmann 1982 invoked a sex-linked gene for an ectodermal-dysplasia-like family.
- **Penetrance:** not quantified. Vertical transmission through an affected father (PMID 7064019) shows males can be affected and transmit.
- **Expressivity:** variable within a family (PMID 7064019).
- **Anticipation, germline mosaicism, founder effects, carrier frequency:** no data.
- **Consanguinity:** relevant to BNAH2 and sibling-only reports, not to BNAH1.
- **Prevalence and incidence:** no figure. An Orphanet-derived mirror lists "Prevalence: No data available" for ORPHA:180188. Dreifuss et al. 2014 (PMID 23896162) call amazia "a very rare condition". A web-search summary cited about 62 amastia patients reported by 2011; I could not trace that to a primary source.
- **Sex ratio:** unknown. Ascertainment bias toward females is likely (inference), since amazia is only clinically apparent in females.
- **Geographic or ethnic clustering:** none evident.

---

## 10. Diagnostics

**Clinical diagnosis.** Physical examination. No standardised diagnostic criteria exist. Chest ultrasound or MRI to confirm absent glandular tissue and assess pectoral muscles is reasonable practice (inference; no guideline retrieved).

**Work-up to establish "isolated" status (inference from the differential).** Examine scalp, ears, teeth, hair, nails, sweating, limbs (ulnar ray), pectoral muscles; consider renal ultrasound.

**Differential diagnosis.**

| Condition | Gene | Distinguishing features | Source |
|---|---|---|---|
| BNAH2 | *PTPRF* (biallelic) | Consanguinity, sibling recurrence, eyebrow shape | PMID 24781087 |
| Scalp-ear-nipple syndrome | *KCTD1* | Scalp aplasia cutis, ear anomalies; AD; "Ten affected members of a family over five generations" | PMIDs 708615, 23541344 |
| Ulnar-mammary syndrome | *TBX3* | Ulnar ray, apocrine and genital anomalies | PMIDs 9207801, 10330342 |
| Limb-mammary and other TP63 disorders | *TP63* | Split hand/foot, ectodermal findings | PMIDs 11462173, 12070241 |
| Hypohidrotic ectodermal dysplasia | *EDA*, *EDAR*, *EDARADD* | Hypodontia, hypohidrosis, sparse hair; carriers may have flat nipples or amazia | PMIDs 28553001, 18816645, 26440664, 7471507 |
| Poland syndrome | none established | Unilateral; pectoralis defect | PMIDs 32758259, 19632568 |
| AREDYLD syndrome | unknown | Lipoatrophy, diabetes, ectodermal dysplasia | PMID 1488989 |
| ICHAD syndrome | *IKZF2* (de novo) | Immune dysregulation, hearing loss, developmental delay | PMID 37316189 |
| Blomstrand chondrodysplasia | *PTHR1* | Lethal skeletal dysplasia | PMID 11297619 |
| Retinoic acid embryopathy | exposure | Exposure history, craniofacial findings | PMID 34773723 |

**Genetic testing.**
- No BNAH1-specific test exists.
- Exome or genome sequencing with attention to the genes above is the rational approach, to exclude a mildly expressed syndromic diagnosis or BNAH2 (inference; no guideline).
- Chromosomal microarray or karyotype can be considered given translocation-associated cases (PMIDs 21453473, 10450870).
- Mitochondrial, repeat-expansion and omics-based diagnostics: not applicable.

**Screening.** None beyond clinical examination of first-degree relatives.

---

## 11. Outcome/Prognosis

- **Survival and life expectancy:** no data; no reason from retrieved sources to expect reduced survival in the isolated form.
- **Morbidity:** cosmetic and psychosocial; inability to breastfeed on affected sides (inference). Pregnancy and delivery are possible; Jakobovits 2002 (PMID 11963406) describes a woman with bilateral amastia and two pregnancies.
- **Cancer:** a single 2026 case report describes Paget disease and DCIS with congenital unilateral athelia (Xiao et al., PMID 42694113; title only). This does not establish a risk association.
- **Prognostic factors or biomarkers:** none.

---

## 12. Treatment

- **Pharmacotherapy, gene, cell, RNA, targeted and immunotherapies; pharmacogenomics; clinical trials:** none retrieved. I did not query ClinicalTrials.gov.
- **Surgical reconstruction** is the only treatment, with evidence limited to case reports and one systematic review:
  - Dreifuss et al. 2014 (PMID 23896162): "13 ultimately met the inclusion criteria and 54 individual patient reconstructions were identified".
  - Bilateral TRAM flap in an affected mother (Lin et al. 2000, PMID 10883619).
  - Fat grafting (Ito et al. 2021, PMID 33830564; in Finlay-Marks syndrome).
  - Staged or one-step expander/implant reconstruction (PMIDs 34754686, 19710934; titles only).
  - Nipple-areolar reconstruction: StatPearls (PMID 32644407) notes "Similar techniques may be utilized in the surgical treatment of athelia and burn-related disfiguration."
- **Treatment algorithm:** no guideline exists. Timing after completion of puberty is usual practice (inference).
- **Supportive care:** psychological support and lactation counselling with formula or donor milk (inference).
- **NCIt labels (IDs not retrieved):** Breast Reconstruction; Nipple Reconstruction; Mammaplasty; Genetic Counseling.

---

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counselling:** 50% recurrence risk for offspring of an affected person if truly autosomal dominant (derived from the stated inheritance). Counselling should cover both sexes and variable expressivity (PMID 7064019).
- **Prenatal or preimplantation testing:** not possible without a known variant.
- **Screening programmes, immunisation, prophylaxis, public health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **Horse:** McCue et al. 2023 (PMID 37419397), "Congenital, Inherited Bilateral Amastia in a Quarter Horse Mare" (title only).
- **Cattle:** Jacinto et al. 2022 (PMID 35535008), a candidate heterozygous *SGSH* missense variant in syndromic amastia in an Original Braunvieh calf (title only; the title itself is phrased as a question). Also Alikutty 1978 (PMID 692521), amastia of rear quarters in a cow.
- **Comparative biology:** Oftedal & Dhouailly 2013 (PMID 23681303) review early mammary development across mammals and speculate that "modifications in signal use (such as PTHrP and BMP4) may contribute to taxonomic differences".
- **Taxon, breed (VBO), OMIA and orthologue gene IDs:** not retrieved.
- **Zoonosis and transmission:** not applicable.

---

## 15. Model Organisms

There is no BNAH1 model because the gene is unknown. Relevant mouse models of mammary or nipple agenesis:

| Model | Phenotype | Recapitulation | PMID |
|---|---|---|---|
| *Lef1*-/- | No teeth, mammary glands, whiskers, hair; postnatal lethal | Syndromic, not isolated | 7958926 |
| *Tbx3*-/- and +/- | No placode induction; haploinsufficient placode maintenance | Models ulnar-mammary syndrome | 16222716 |
| *Fgf10* / *Fgfr2b* mutants | Loss of placodes 1, 2, 3, 5 | Partial | 11782400 |
| *Pthlh*-/- (chondrocyte-rescued) | No mammary ducts | Models Blomstrand-type defect | 9477327 |
| *Nrg3* transgenic | Supernumerary nipples and glands (gain of function) | Inverse phenotype | 17880691 |
| *Ptprf* (LAR)-/- | Normal development; lactation failure from impaired alveolar differentiation | Does **not** reproduce human athelia | 9245518 |
| Tabby (*Eda*) | Nipple and gland dysplasia; improved by prenatal Fc-EDA | Models XLHED breast phenotype | 29855766 |

**Limitations.** All these models are recessive or syndromic. None reproduces a dominant, isolated breast and nipple defect. The LAR knockout's normal gland development contrasts with the human PTPRF phenotype, indicating species differences.

**Resources (MGI, IMPC):** not queried.

---

## Key gaps

1. OMIM 113700 text and its reference list remain unverified, including the sources of the choanal atresia and X-linked annotations.
2. Fraser 1956 has no PMID; Trier 1965, Wilson 1972 and Goldenring 1961 lack abstracts, so full-text retrieval is needed for exact snippets.
3. No molecular evidence exists for BNAH1, so every mechanistic statement is extrapolated.
4. Whether MONDO:0100490 and MONDO:0007238 should be merged, and whether older "dominant" families are actually mild scalp-ear-nipple, TP63 or EDA-pathway disease, is unresolved.

## Sources

- [MedGen 1899070](https://www.ncbi.nlm.nih.gov/medgen/?term=113700)
- [CISMeF OMIM 113700 mirror](https://www.cismef.org/page/detail/en/MIM_PH_113700)
- [NORD MONDO page](https://rarediseases.org/mondo-disease/breasts-and-or-nipples-aplasia-or-hypoplasia-of-1/)
- [OLS MONDO:0100490](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0100490)
- [Monarch MONDO:0100490](https://api.monarchinitiative.org/v3/api/entity/MONDO:0100490)
- [KEGG H02811](https://www.kegg.jp/entry/H02811)
- [Chen et al. 2021, PMC8576720](https://pmc.ncbi.nlm.nih.gov/articles/PMC8576720)
- [Borck et al. 2014, Hum Genet](https://link.springer.com/doi/10.1007/s00439-014-1445-1) (abstract and reference list only)
- [Orphanet-derived record for ORPHA:180188 (Phenodis)](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1478)
- PubMed records via NCBI E-utilities for all PMIDs cited above (https://pubmed.ncbi.nlm.nih.gov/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 53 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 53 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 16 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 9 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0100490` (14 mentions) - the report calls it "MONDO"; MONDO calls it **breasts and/or nipples, aplasia or hypoplasia of, 1**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0006652` (1 mention) - HP does not contain this term

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.