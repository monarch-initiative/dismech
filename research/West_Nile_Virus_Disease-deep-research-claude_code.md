---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T16:30:03.866536'
end_time: '2026-12-30T16:33:14.145697'
duration_seconds: 190.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: West Nile Virus Disease
  mondo_id: MONDO:0002282
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: West Nile virus caused disease or disorder; West Nile virus disease or
    disorder; West Nile virus infectious disease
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
  web_search_requests: 26
  num_turns: 33
  total_cost_usd: 1.2140025
  session_id: ad0e67fd-22bf-4992-9983-83ffe9eb8a3f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 32
  retrieval_calls: 30
  assistant_text_blocks: 2
citation_count: 44
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 25
  on_topic: 21
  validator_version: 0.8.0
term_validation:
  total_terms: 8
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 3
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - DOID:2365
  service_unreachable: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** West Nile Virus Disease
- **MONDO ID:** MONDO:0002282 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** West Nile virus caused disease or disorder; West Nile virus disease or disorder; West Nile virus infectious disease
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **West Nile Virus Disease** covering all of the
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

I'm partway through: I've covered genetics, clinical features, epidemiology, diagnosis and treatment trials. Next I'm looking at transmission, animal hosts, vaccines, models and ontology IDs.

**Scope note:** This report covers MONDO:0002282, human disease caused by infection with West Nile virus (WNV). The MONDO ID comes from the template; I could not confirm it in any retrieved source. **There is no causal human gene.** The cause is a virus, NCBITaxon:11082 (West Nile virus), of the species *Orthoflavivirus nilense*. Inheritance, penetrance, carrier and variant-classification fields do not apply. Host genes that change susceptibility are listed as risk modifiers only.

**Method limits:** I only had web search. Direct PubMed and ontology look-ups (E-utilities, OLS) were not available, and several searches about the virus's molecular biology were blocked. PMIDs are given only where a retrieved page showed them. Ontology IDs are given only where a search confirmed them; most GO, UBERON, CHEBI, NCIT and HGNC IDs could not be checked and are left out.

---

## 1. Disease information

- **Overview:** WNV is carried by mosquitoes. About 80% of infections cause no symptoms. A minority cause West Nile fever. Less than 1% cause neuroinvasive disease (WNND): meningitis, encephalitis or acute flaccid myelitis. About 10% of WNND patients die, and the rate is higher in older or immunocompromised patients ([CDC clinical signs](https://www.cdc.gov/west-nile-virus/hcp/clinical-signs/index.html)). An older CDC-derived figure says about 1 in 150 infections cause severe neurological disease ([MSDH](https://msdh.ms.gov/page/14,887,93,154.html)).
- **Identifiers:**
  - MONDO:0002282 (as provided, not confirmed).
  - ICD-10-CM A92.3 (West Nile virus infection). Subcodes: A92.30 unspecified, A92.31 with encephalitis, A92.32 with other neurologic manifestation, A92.39 with other complications ([AAPC A92.3](https://www.aapc.com/codes/icd-10-codes/A92.3); [AAPC A92.31](https://www.aapc.com/codes/icd-10-codes/A92.31)).
  - MeSH D014901 and DOID:2365 map to West Nile *encephalitis*, which is narrower than this disease ([MGI DOID:2365](https://www.informatics.jax.org/disease/DOID:2365)).
  - OMIM and Orphanet: none found (not applicable).
- **Synonyms:** West Nile fever; West Nile virus infection; West Nile encephalitis/encephalomyelitis (ICD inclusion terms); West Nile neuroinvasive disease.
- **Data source type:** Aggregated, disease-level resources: CDC ArboNET, ECDC/EFSA surveillance, cohort studies.

## 2. Etiology

- **Cause:** Infection with WNV, a flavivirus, from the bite of an infected *Culex* mosquito. Rare routes are blood transfusion, organ transplant, in utero, intrapartum and breastfeeding ([CDC transmission](https://cdc.gov/west-nile-virus/php/transmission/index.html); [Hayes et al., EID 2005](https://wwwnc.cdc.gov/eid/article/11/8/pdfs/05-0289a.pdf)).
- **Host genetic risk factors (human, association studies):**
  - **CCR5Δ32 homozygosity** (*CCR5*, loss of function), Glass et al., J Exp Med 2006, PMID 16418398 ([JEM](https://rupress.org/jem/article/203/1/35/52233/CCR5-deficiency-increases-risk-of-symptomatic-West)):
    - Among Caucasians with symptomatic WNV, homozygotes were 4.2% of the Arizona cohort (OR 4.4) and 8.3% of the Colorado cohort (OR 9.1). About 1.0% of US blood donors are homozygous.
    - Homozygosity was linked to death in Arizona: OR 13.2 (95% CI 1.9–89.9).
    - Authors' conclusion: "CCR5 mediates resistance to symptomatic WNV infection."
  - **OAS1 rs10774671 'A' allele** (alters splicing, lowers OAS activity), Lim et al., PLoS Pathog 2009, PMID 19247438 (taken from a URL, should be checked) ([PMC2642680](https://pmc.ncbi.nlm.nih.gov/articles/PMC2642680)):
    - Linked to seroconversion, meaning initial infection: n=501, OR 1.6 (1.2–2.0), P=0.0002 under a recessive model.
    - Virus build-up ex vivo was highest in AA homozygotes.
  - A separate cohort found a different OAS1 SNP linked to encephalitis/paralysis, OR 9.79 (PMID 21935451) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/21935451/)).
- **Clinical and environmental risk factors:**
  - **Age:** About 2% of people aged ≥65 develop WNND, versus <0.5% of those under 65 ([CDC](https://www.cdc.gov/west-nile-virus/hcp/clinical-signs/index.html)). WNND incidence was highest at ≥70 years, 1.22 per 100,000 in 2009–2018 ([MMWR SS 2021](https://www.cdc.gov/mmwr/volumes/70/ss/ss7001a1.htm)).
  - **Houston case-control study** (PMID 19175570): hypertension OR 4.0 and immunosuppression OR 5.6 for encephalitis ([PubMed](https://pubmed.ncbi.nlm.nih.gov/19175570/)). Chronic renal disease and immunosuppression were risk factors for death ([Epidemiol Infect](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8FCBDBDCABC1BC841AE3E8482290FC54/S0950268806006339a.pdf/risk-factors-for-encephalitis-and-death-from-west-nile-virus-infection.pdf)).
  - **California** (880 cases): diabetes gave about 4× the odds of WNND and hypertension about 2× ([EID 2007](https://wwwnc.cdc.gov/eid/article/13/12/06-1265)).
  - **US 2013–2024 study** (n=3,064, JAMA Netw Open 2025, PMID 41370077):
    - Chronic kidney disease and cerebrovascular disease were linked to both WNND and death.
    - Hypertension and immunosuppressant use were linked to WNND.
    - Source: [PMC12696598](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12696598/).
  - Findings for comorbidities have been inconsistent across studies. Transplant recipients infected through a donor organ are at high risk ([PMC3391046](https://pmc.ncbi.nlm.nih.gov/articles/PMC3391046)).
- **Protective factors:**
  - Genetic: functional CCR5 and full-activity OAS1 alleles, by inference from the risk studies above.
  - Environmental: avoiding mosquito bites and NAT screening of donated blood (see §13).
- **Gene–environment interaction:** Genotype effects only show up after viral exposure. CCR5 appears to act at the symptomatic/severe-disease stage; OAS1 (2009 study) at the initial-infection stage (PMID 21935451 review). No GxE database entries were found.

## 3. Phenotypes

| Phenotype | Type | Frequency / notes | HPO |
|---|---|---|---|
| Asymptomatic infection | — | ~80% of infections | — |
| Fever (West Nile fever) | Symptom | Most symptomatic cases | (not verified) |
| Meningitis | Sign | Part of WNND | HP:0001287 (Meningitis) |
| Encephalitis | Sign | Part of WNND; worst long-term neurologic outcomes | HP:0002383 (Encephalitis) |
| Acute flaccid paralysis / poliomyelitis-like syndrome | Sign | Most common mechanism of WNV paralysis; respiratory failure can occur | (not verified) |
| Tremor, myoclonus, opsoclonus–myoclonus, parkinsonism, ataxia, chorea | Sign | Usually resolve within weeks to months; tremor and parkinsonism may persist | (not verified) |
| Multifocal chorioretinitis | Sign | ~80% of ocular manifestations; often older diabetic patients with encephalitis | (not verified) |
| Fatigue, weakness, depression, memory loss, gait imbalance | Long-term symptoms | 40% still reported sequelae at 8 years (Houston cohort) | (not verified) |

Sources:
- CDC clinical signs: [CDC](https://www.cdc.gov/west-nile-virus/hcp/clinical-signs/index.html).
- Paralysis: [Sejvar EID 2006, PMID 16704798](https://pmc.ncbi.nlm.nih.gov/articles/PMC3291435).
- Movement disorders: [PMC6900655](https://pmc.ncbi.nlm.nih.gov/articles/PMC6900655).
- Eye findings: [AAO EyeWiki](https://eyewiki.aao.org/West_Nile_Retinopathy).
- Long-term sequelae: [Houston cohort, PMC4108377](https://pmc.ncbi.nlm.nih.gov/articles/PMC4108377).

**Onset and quality of life:** Onset is acute in adults and is most severe in older people. Persistent fatigue, depression and walking problems reduce quality of life. No EQ-5D or SF-36 data were retrieved.

## 4. Genetic / molecular information

- **Causal genes:** None. This is an infectious disease.
- **Host modifier genes:** *CCR5* (Δ32 deletion, a germline loss-of-function variant) and *OAS1* (rs10774671, a splice-altering variant) (§2). ACMG classification does not apply. I did not retrieve gnomAD allele frequencies; the 1% Δ32 homozygosity in US donors is from Glass 2006.
- **Epigenetic findings, chromosomal abnormalities:** Not applicable / none found.
- **Viral genome detail:** Not retrieved because of search restrictions.

## 5. Environmental information

- **Infectious agent:** NCBITaxon:11082 (West Nile virus) ([KEGG](https://www.kegg.jp/entry/gn:11082)).
- **Transmission cycle:** The virus circulates between birds (the reservoir) and *Culex* mosquitoes. Humans and horses are dead-end hosts ([CDC](https://cdc.gov/west-nile-virus/php/transmission/index.html); [WHO](https://www.who.int/vietnam/news/fact-sheets/detail/west-nile-virus)).
- **Lineage 2:** All 25 sequences from locally acquired cases in Austria in 2024 were lineage 2 ([PMC12862289](https://pmc.ncbi.nlm.nih.gov/articles/PMC12862289)).
- **Lifestyle:** Outdoor exposure in summer and early autumn. No CTD toxicant data apply.

## 6. Mechanism / pathophysiology

**Causal chain** (mostly from mouse studies unless stated):
1. An infected *Culex* bite puts WNV into the skin, which **leads to** infection of macrophages and dendritic cells. These, together with cortical neurons, are the main target cells in vivo (Diamond & Gale 2012, PMID 22726607).
2. Viral RNA is sensed by RIG-I and MDA5, which signal through MAVS (IPS-1), and by TLR3 and TLR7. This **results in** type I interferon (IFN) production. Without MAVS, these cells lose type I IFN responses (PMID 22726607; Lazear & Diamond 2015, PMID 25554924).
3. Type I and type III IFNs limit spread and **help keep** the blood–brain barrier (BBB) intact (Luo & Wang 2018, PMID 29623197).
4. **Branch A (host control works):** IFN responses plus antibody and T-cell responses **lead to** clearance, giving asymptomatic infection or fever. In humans, CCR5 is thought to direct leukocytes to sites of infection; the Δ32 association suggests this protects against symptomatic disease (PMID 16418398; the mechanism in humans is inferred).
5. **Branch B (neuroinvasion):** Viremia **leads to** virus crossing the BBB, thought to be mainly via the bloodstream; how it crosses is disputed (Fredericksen 2013, PMID 23843081).
   - In one mouse study, TLR3 signalling and TNF receptor 1 **led to** BBB breakdown and brain entry (Wang et al., *Nat Med* 2004, doi:10.1038/nm1140).
   - A later study found TLR3 *protective*, with TLR3 loss increasing brain viral load (Daffis 2008, PMID 18715906). The two results conflict.
6. Infection of neurons, especially in the brainstem, thalamus, basal ganglia, cerebellum and spinal anterior horn, **leads to** neuronal injury and inflammation. This **results in** encephalitis, movement disorders and flaccid paralysis.
7. In mice, Oas1b (the Flv locus) limits flavivirus replication. Most lab strains carry a truncating mutation, which **results in** severe encephalitis (Perelygin et al., *PNAS* 2002, doi:10.1073/pnas.142287799).

**Cell types:** CL:0000235 (macrophage), CL:0000451 (dendritic cell), CL:0000129 (microglial cell; CNS immune response, inferred from reviews), and neurons (CL ID not verified).

GO terms and omics profiling data were not retrieved.

## 7. Anatomical structures

- **Primary site:** The central nervous system, including meninges, brain parenchyma and spinal cord.
- **MRI pattern:**
  - Commonly affected areas: basal ganglia, thalami, mesial temporal lobes, brainstem and cerebellum ([Petropoulou AJNR 2005](https://www.ajnr.org/content/26/2/289)).
  - Diffusion restriction appears early, then T2/FLAIR hyperintensity. Limb weakness corresponds to spinal cord or cauda equina changes.
- **Other sites:**
  - Eye: chorioretinitis.
  - Kidney: chronic kidney outcomes are reported in an EID article ([CDC stacks](https://stacks.cdc.gov/view/cdc/76802/cdc_76802_DS1.pdf)), but this was not confirmed further.
- **Laterality:** Paralysis is often asymmetric (clinical literature, not quantified here).
- UBERON IDs not verified.

## 8. Temporal development

- **Onset:** Acute.
- **Course:** Most cases resolve on their own. WNND can be fatal or leave long-term deficits.
- **Paralysis:** In a 2003 Colorado cohort of 32 patients, 3 of 27 survivors died within one year, all with respiratory involvement. All other survivors improved to some degree, and orthopnea persisted after respiratory failure (PMID 16704798).
- **Long-term:** At 8 years, 40% of the Houston cohort still reported sequelae ([PMC4108377](https://pmc.ncbi.nlm.nih.gov/articles/PMC4108377)). Long-term neurological abnormalities were most common after encephalitis (PMID 25802426) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/25802426/)).

## 9. Epidemiology

- **US (MMWR):**
  - 2009–2018: 21,869 cases, 59% neuroinvasive ([MMWR SS 7001](https://www.cdc.gov/mmwr/volumes/70/ss/ss7001a1.htm)).
  - 2024: 1,808 WNV cases, 92% of all arboviral cases, below the 10-year median of 2,162. 591 counties (19%) reported cases. 173 deaths (9.6%), with a case fatality rate of 13% in WNND ([MMWR 75(29)](https://www.cdc.gov/mmwr/volumes/75/wr/mm7529a1.htm)).
  - On average there are about 2,000 cases, about 1,200 neuroinvasive cases and about 120 deaths per year (from the 2023 report summary).
- **Europe:**
  - 2024: 1,436 locally acquired cases in 19 countries and 125 deaths, the most cases since 2018 ([ECDC](https://www.ecdc.europa.eu/en/news-events/west-nile-virus-season-full-swing-europe)). It was the widest geographic spread on record ([EFSA](https://www.efsa.europa.eu/en/efsajournal/pub/10304)).
  - 2026: 245 cases by 5 August.
- **Age:** Incidence and case fatality rise with age. I did not retrieve sex-ratio data.

## 10. Diagnostics

- **Serology:**
  - First-line test: WNV IgM in serum and/or CSF (MAC-ELISA). A negative serum result within 8 days of onset does not rule out infection.
  - IgM and IgG cross-react with other flaviviruses (St. Louis encephalitis, dengue, yellow fever, Powassan). The plaque reduction neutralization test (PRNT) confirms ([CDC testing](https://www.cdc.gov/west-nile-virus/hcp/diagnosis-testing/)).
- **RT-PCR:** Limited use because viremia is low. Consider it in immunocompromised patients. Ct values are lower in urine than CSF (PMID 39722752) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/39722752)).
- **Imaging:** MRI, as in §7.
- **EMG/nerve conduction:** Findings suggest a motor axonopathy or anterior horn cell process ([Sejvar 2005](https://wwwnc.cdc.gov/eid/article/11/7/04-0991)).
- **Genetic testing:** Not applicable.
- **Differential diagnosis:** Other flaviviral encephalitides (St. Louis encephalitis, Powassan), eastern equine encephalitis, and Guillain–Barré syndrome in patients with paralysis (from the cross-reactivity and EMG sources above).

## 11. Prognosis

- **Mortality:** About 10–13% case fatality in WNND, higher with age and immunosuppression (CDC; MMWR 2024).
- **Morbidity:** Prolonged fatigue, depression, weakness and cognitive problems. A five-year follow-up reported 42% not fully recovered ([CBS summary](https://www.cbsnews.com/news/west-nile-may-be-darker-diagnosis)).
- **Prognostic factors:** Age, encephalitis rather than meningitis, chronic kidney disease, cerebrovascular disease, immunosuppression, and respiratory paralysis.

## 12. Treatment

- **No approved or recommended specific therapy.** Management is supportive ([CDC therapeutics review](https://www.cdc.gov/west-nile-virus/hcp/treatment-prevention/therapeutics-review.html)).
- **IVIG / Omr-IgG-am trial** (NCT00068055):
  - 62 hospitalized patients were randomized to Omr-IgG-am, standard IVIG or saline in a 3:1:1 ratio.
  - "No significant differences were found" between groups for safety or efficacy (PMID 31625835) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/31625835/); [EID](https://wwwnc.cdc.gov/eid/article/25/11/19-0537_article)).
- **Interferon alfa-2b:** In a small unblinded trial, 15 treated patients improved more than 8 controls. It is not standard of care.
- **Ribavirin, corticosteroids:** Unproven.
- **MGAWN1** (humanized anti-E-protein monoclonal antibody): NCT00927953; no efficacy shown (CDC review).
- **Supportive care:** Ventilation for respiratory paralysis and rehabilitation.
- No pharmacogenomic, gene or cell therapies exist. NCIT IDs not verified.

## 13. Prevention

- **Vaccines:** No human vaccine is licensed. Several equine vaccines are licensed ([PMC6640644](https://pmc.ncbi.nlm.nih.gov/articles/PMC6640644)).
- **Human vaccine candidates:**
  - Six candidates have reached clinical trials, none beyond phase II.
  - Examples: ChimeriVax-WN02 (NCT00442169, phase 2, n=208) and HydroVax-001 (an inactivated vaccine; NCT02337868, modestly immunogenic in phase 1).
- **Blood safety:** NAT screening of donations began in 2003. It removed ≥818 viremic donations, but 6 transfusion-transmitted cases still occurred ([MMWR 53(13)](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5313a1.htm)). People should defer donation for 120 days after infection.
- **Public health:** Mosquito control, personal protection, and surveillance of dead birds (crows act as sentinels) ([USGS](https://www.usgs.gov/publications/crow-deaths-a-sentinel-surveillance-system-west-nile-virus-northeastern-united-states)).
- Genetic counseling does not apply.

## 14. Other species

- **Birds:** Birds are the reservoir. In 1999 in New York, 262 of 295 confirmed dead birds (89%) were American crows (*Corvus brachyrhynchos*). All experimentally infected crows died ([EID 2001](https://wwwnc.cdc.gov/eid/article/7/4/01-7427)). The virus is more lethal to birds in the Americas than in the Old World (WHO).
- **Horses:** In 1999, 20 to 25 horses were confirmed infected, with neurologic signs such as ataxia; about 36% died or were euthanized. Vaccines against EEE, WEE and VEE do not protect against WNV ([Oregon vet info](https://www.oregon.gov/oha/PH/DISEASESCONDITIONS/DISEASESAZ/WESTNILEVIRUS/Documents/vetinfo.pdf)).
- **Zoonotic transmission:** Spread is through mosquitoes. Mammals are dead-end hosts.
- **Mouse ortholog:** Oas1b is the mouse flavivirus-resistance gene. NCBI Gene IDs not retrieved.

## 15. Model organisms

- **Lab mice:** Most lab strains are Oas1b-deficient and susceptible to severe encephalitis. Knocking in the resistant allele gives resistance (Perelygin 2002, doi:10.1073/pnas.142287799).
- **Knockout mice:** Tlr3, MAVS and IFN-pathway knockouts were used to work out innate sensing (§6).
- **Collaborative Cross mice:**
  - Graham et al., *mBio* 2015 ([PMC4436067](https://pmc.ncbi.nlm.nih.gov/articles/PMC4436067)): these genetically diverse mice show human-like diversity in outcomes. Variation exists beyond Oas1b status.
  - Graham et al., *PLoS Pathog* 2016: the CC(032x013) cross models chronic disease, with virus persisting in the brain ([OHSU](https://ohsu.elsevierpure.com/en/publications/a-mouse-model-of-chronic-west-nile-virus-disease)).
  - Data are in the Mouse Phenome Database ([JAX Graham1](https://phenome.jax.org/projects/Graham1)).
- **Limitations:** Lab mice lack functional Oas1b, unlike humans. Hamster model and other details were not retrieved.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 25 |
| On topic | 21 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 8 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 4 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002383` (1 mention) - the report calls it "Encephalitis"; HP calls it **Infectious encephalitis**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:2365` (4 mentions)

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0002282` (2 mentions)
- `HP:0001287` (1 mention)
- `CL:0000129` (1 mention)

4 of 8 terms resolved to a current term; the rest could not be looked up either way.