---
provider: claude_code
cached: false
start_time: '2026-12-05T05:12:30.816020'
end_time: '2026-12-05T05:18:59.356160'
duration_seconds: 388.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Anomalies of Kidney and Urinary Tract 3
  mondo_id: MONDO:0032646
  category: Mendelian
  causal_genes: NRIP1
  omim_id: OMIM:618270
  synonyms: CAKUT3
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
  web_search_requests: 9
  num_turns: 20
  total_cost_usd: 2.3450367000000005
  session_id: f714b01c-24e8-49b8-802a-56e97b8027fc
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 59
  retrieval_calls: 57
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 12
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:28381549
  - PMID:21521737
  - PMC:PMC9489570
  relevance_assessed: 22
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 7
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 3
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Anomalies of Kidney and Urinary Tract 3
- **MONDO ID:** MONDO:0032646 (if available)
- **Causal gene(s):** NRIP1
- **OMIM:** OMIM:618270
- **Synonyms:** CAKUT3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Anomalies of Kidney and Urinary Tract 3** covering all of the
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

Research is nearly complete — one last check on a newly listed 2026 NRIP1 publication and treatment-trial citations, then I'll write the report.

# Congenital Anomalies of Kidney and Urinary Tract 3 (CAKUT3; NRIP1): Research Report

**Scope.** This report covers MONDO:0032646 / OMIM:618270, the autosomal dominant CAKUT caused by heterozygous loss-of-function variants in **NRIP1** (HGNC:8001; RIP140).

**Retrieval limits.**
- OMIM and ClinVar web pages blocked automated access. OMIM content is therefore taken indirectly from MedGen, Monarch (which relays OMIM-sourced HPO annotations) and the NCBI ClinVar API.
- PubMed abstracts and one full text were read through a tool that only allowed short quotations, so quotes below are fragments, not full sentences.
- I did not retrieve GO, CL, UBERON, CHEBI or NCIT identifiers in this session. Those terms are suggested by label only and need ID lookup before loading. The HPO IDs given were retrieved.

**Evidence base.** The disease rests on two families (nine affected individuals) from one research group, plus mouse, Xenopus and cell data. Most sections on natural history, treatment and prevention are extrapolated from CAKUT in general and are marked as such.

---

## 1. Disease Information

**Overview.** CAKUT3 is a non-syndromic, autosomal dominant malformation disorder of the kidney and urinary tract caused by heterozygous truncating variants in NRIP1, a ligand-dependent nuclear receptor co-regulator. The defining report describes a kindred with "an autosomal dominant form of CAKUT" carrying a "heterozygous truncating mutation (c.279delG, p.Trp93fs*)" (PMID 28381549, [PMC5533226](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533226)). The phenotype is "characterized predominantly by lower urinary tract involvement, renal hypodysplasia, and/or ectopia" (same source).

**Identifiers** ([Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0032646), [MedGen 1648427](https://www.ncbi.nlm.nih.gov/medgen/1648427), [HGNC](https://rest.genenames.org/fetch/symbol/NRIP1)):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0032646 (parent: MONDO:0019719, congenital anomaly of kidney and urinary tract) |
| OMIM (phenotype) | 618270 |
| OMIM (gene) | 602490 |
| MedGen / UMLS | 1648427 / C4748921 |
| GARD | 0025711 |
| Gene | NRIP1, HGNC:8001, NCBI Gene 8204, ENSG00000180530, UniProt P48552, 21q11.2-q21.1 |
| Orphanet | No ORDO term returned by an OLS search for "CAKUT3" |
| ICD-10/ICD-11, MeSH | No disease-specific code retrieved; not verified in this session |

**Synonyms.** CAKUT3; "CONGENITAL ANOMALIES OF KIDNEY AND URINARY TRACT 3" (MedGen). Gene alias: RIP140.

**Data provenance.** All information is aggregated from published family reports and curated resources. No EHR-level or registry data exist.

---

## 2. Etiology

**Causal factor.** Germline heterozygous loss-of-function variants in NRIP1. The second family report concludes this confirms "loss-of-function mutations in NRIP1 are a novel monogenic cause of human autosomal dominant CAKUT" (PMID 34525250, [PMC10067133](https://pmc.ncbi.nlm.nih.gov/articles/PMC10067133)).

**Genetic risk factors.**
- Truncating variants are the only class with supporting evidence.
- Rare NRIP1 missense variants were found in three CAKUT cases (p.Gln152His, p.His324Tyr, p.Arg448Gln) but also in nephrotic-syndrome controls. The authors judged "it is unlikely that missense variants of NRIP1 cause CAKUT" (PMID 34525250).
- No modifier genes or susceptibility loci have been reported.

**Environmental risk factors.** None are demonstrated for CAKUT3 specifically. The discovery paper links the gene to the "well documented association between abnormal vitamin A levels and renal malformations" and proposes "gene-environment interactions" as a hypothesis (PMID 28381549). Reviews of CAKUT in general list maternal vitamin A deficiency and maternal diabetes among environmental risk factors ([PMC7269211 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC7269211/table/t3)).

**Protective factors.** None reported, genetic or environmental.

**Gene–environment interaction.** Hypothesised only: NRIP1 dosage may set sensitivity to maternal/fetal retinoid status. This has not been tested in humans or in Nrip1 mice.

---

## 3. Phenotypes

Table 1 of PMID 28381549 lists the seven affected members of family H. PMID 34525250 adds two affected males. The "combined" column is my own tally across both reports.

| Phenotype | HPO | Family 1 (n=7) | Combined (n=9) | Onset | Notes |
|---|---|---|---|---|---|
| Renal hypoplasia/dysplasia | HP:0000089 (Renal hypoplasia); label "Renal dysplasia" (ID not retrieved) | 6/7 | 7/9 | Congenital | Usually unilateral |
| Vesicoureteral reflux | HP:0000076 | 4/7 | 5/9 | Prenatal to childhood | Grade 2 to grade 5; uni- or bilateral |
| Ectopic kidney | HP:0000086 | 2/7 | 2/9 | Congenital | Includes one pelvic kidney |
| Hydronephrosis / hydroureter | HP:0000126 | at least 2/7 | at least 3/9 | Prenatal | Bilateral hydroureteronephrosis in family 2 proband |
| Multicystic dysplastic kidney | HP:0000003 | 1/7 | 1/9 | Neonatal (abdominal mass) | Required nephrectomy |
| Neurogenic bladder | label only | 0/7 | 1/9 | Childhood | Family 2 proband |
| Possible duplex collecting system | label only | 0/7 | 1/9 | — | Ultrasound "suggestive of bilateral duplex systems" |
| Chronic kidney disease | label only | 1/7 with creatinine 1.5 mg/dl at 35 y | 2/9 | Childhood to adulthood | Family 2 proband had "chronic kidney disease stage 3" at 11 y |

- **OMIM-derived HPO frequencies** relayed by Monarch differ slightly: VUR 4/7, renal hypoplasia 2/7, ectopic kidney 2/7, multicystic dysplasia 1/7, hydronephrosis 1/7 ([Monarch associations](https://api.monarchinitiative.org/v3/api/association?subject=MONDO:0032646&category=biolink:DiseaseToPhenotypicFeatureAssociation&limit=100)). The lower hypoplasia count reflects OMIM splitting "hypoplasia" from "dysplasia".
- **Extrarenal features:** absent. "None of the affected individuals had extrarenal malformations or syndromic features" (PMID 28381549); the same was stated for family 2.
- **Severity and course:** highly variable, from an incidental small pelvic kidney found at age 69 to neonatal multicystic kidney with contralateral reflux and dysplasia. The malformations are static; kidney function may decline over time.
- **Not reported:** fertility, body composition or metabolic findings in carriers. This matters because homozygous Nrip1-null mice have those phenotypes (section 15).
- **Quality of life:** no data.

---

## 4. Genetic/Molecular Information

**Causal gene.** NRIP1 (HGNC:8001; OMIM 602490; MANE Select NM_003489.4 / ENST00000318948.7).

**Reported variants.**

| Variant | Source | Classification | Population data |
|---|---|---|---|
| c.279delG, p.Trp93fs* (ClinVar name: NM_003489.4:c.279del, p.Asp92_Trp93insTer) | Family 1, PMID 28381549 | ClinVar VCV000548653: Pathogenic, "no assertion criteria provided", evaluated 2019 | Absent from EVS, 1000 Genomes and about 100,000 ExAC chromosomes; 2 of 236 Yemenite Jewish controls (allele frequency 0.004) |
| c.2028_2031delTAAA, p.Asn676Lysfs*27 | Family 2, PMID 34525250 | No ACMG class stated | "present twice in a heterozygous state in the gnomAD database of 125,000 control individuals"; absent in 324 Middle Eastern controls |
| c.2791A>T, p.Lys931Ter | ClinVar submission only | Likely pathogenic, single submitter (2025) | Not retrieved |
| c.3203T>C, p.Leu1068Pro | ClinVar submission only | Likely pathogenic, no assertion criteria | Not retrieved |
| c.2705T>G, p.Phe902Cys | Child with renal ectopy, PMID 38849481 | VUS; "may be causative" per authors | Not retrieved |

The two ClinVar-only entries came from a partially read API response and were not checked against the ClinVar record pages.

- **Origin:** all germline. No somatic or mosaic cases reported.
- **Functional consequence:** loss of function. The authors state the mutation "acts via haploinsufficiency rather than in a dominant-negative manner" (PMID 28381549). NRIP1 is constrained against loss of function (ExAC pLI 0.99, same source).
- **Chromosomal abnormalities:** none specific. The family 1 proband had no CAKUT-associated copy-number changes (including HNF1B and 22q11).
- **Modifier genes, epigenetics:** no data.
- **Gene-level curation:** Genomics England PanelApp rates NRIP1 amber (moderate evidence) on the Fetal anomalies panel, monoallelic ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/NRIP1/?format=json)). I found no ClinGen curation.

---

## 5. Environmental Information

- **Environmental factors:** none established for CAKUT3. Retinoid status is the mechanistically plausible exposure (section 2).
- **Lifestyle factors:** none known.
- **Infectious agents:** not applicable as a cause. Urinary tract infection is a complication of reflux, not an etiology.

---

## 6. Mechanism / Pathophysiology

**Causal chain.**

1. A heterozygous truncating NRIP1 variant produces a non-functional protein. For p.Trp93fs*, "the altered NRIP1 protein did not translocate to the nucleus" (demonstrated in HEK293 cells; PMID 28381549).
2. This leads to loss of NRIP1 binding to retinoic acid receptor alpha: the mutation "abrogates NRIP1-RARα interaction" (demonstrated, co-immunoprecipitation).
3. This results in failure to repress retinoic acid (RA)-dependent transcription. Wild-type NRIP1 "completely suppressed RA-mediated transcriptional activity"; the mutant did not (demonstrated, reporter assay).
4. Because Nrip1 is itself RA-induced (a "novel RA-responsive gene"), half-dosage leads to a weakened negative feedback loop. The authors "postulate that loss of this feedback inhibition results in an excess of RA" signalling (inferred, not measured in vivo).
5. Dysregulated RA signalling occurs in the tissues that express Nrip1: "the epithelium of the cloaca, the nephric duct, and the ureter from E11.5 to E14.5", and collecting ducts at E14.5 (expression demonstrated in mouse; downstream target changes inferred).
6. The mechanism then branches (both branches inferred from general RA biology, not shown for NRIP1):
   - **Lower tract branch:** disturbed nephric duct/ureter maturation and insertion leads to vesicoureteral reflux, hydroureter and ureterocele. RA normally controls this step through a "Gata3-Raldh2-Ret molecular network" (PMID 21521737).
   - **Kidney branch:** disturbed ureteric bud signalling leads to hypodysplasia, cystic dysplasia and ectopia. RA from stromal cells normally maintains Ret in ureteric bud cells: "renal development depends on paracrine RA signaling between stromal mesenchyme and ureteric bud cells" (PMID 20040494); see also PMID 11138002.
7. Reduced nephron endowment, reflux and obstruction lead to chronic kidney disease in a subset (clinical observation; general CAKUT mechanism).

**Supporting detail.**
- **Mouse:** "mice heterozygous for a null allele of Nrip1 showed a CAKUT-spectrum phenotype". All three E18.5 embryos examined had "dysplastic kidneys with cystic dilations"; one had hydroureter, hydronephrosis and ureterocele (PMID 28381549).
- **Xenopus:** morpholino knockdown reduced pronephros size; wild-type human NRIP1 mRNA partly rescued it and the c.279delG mRNA did not. Markers wt1, lhx1, tfap2b, sall1 and evi1 were reduced.
- **Why haploinsufficiency:** increasing mutant dose did not impair wild-type repression, and mutant and wild-type protein did not colocalise.
- **Open questions:** RET/GDNF expression was not measured in NRIP1-deficient tissue. NRIP1 also co-regulates estrogen and other nuclear receptors; a contribution of these to the kidney phenotype has not been examined.
- **Not available:** transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data for this disease. No immune, metabolic or epigenetic mechanism is described.

**Suggested ontology terms (labels only; IDs not retrieved).**
- GO biological process: retinoic acid receptor signaling pathway; negative regulation of transcription by RNA polymerase II; ureteric bud development; nephric duct morphogenesis; ureter development; kidney development.
- GO molecular function: nuclear receptor binding; transcription corepressor activity.
- CL: ureteric bud/nephric duct epithelial cell; kidney collecting duct epithelial cell; urothelial cell; kidney stromal (interstitial) cell as the RA source.

---

## 7. Anatomical Structures Affected

- **Primary organs:** kidney, ureter, vesicoureteral junction, bladder (one case of neurogenic bladder).
- **Body system:** renal/urinary only. No secondary organ involvement beyond consequences of CKD.
- **Tissue/cell level:** epithelium of the nephric duct, ureter, cloaca and collecting duct (mouse expression data, PMID 28381549).
- **Subcellular:** nucleus (site of normal NRIP1 action); mutant protein is retained in cytoplasm.
- **Laterality:** unilateral, bilateral and asymmetric presentations all occur. Left-sided involvement was more frequent in the nine cases, which is too few to interpret.
- **UBERON suggestions (labels only):** kidney; ureter; urinary bladder; nephric duct; ureteric bud; cloaca; collecting duct of renal tubule.

---

## 8. Temporal Development

- **Onset:** congenital. Detection ranged from prenatal ultrasound to an incidental finding at age 69 (PMID 28381549).
- **Critical period:** inferred from mouse expression, the window is roughly E11.5–E14.5, with expression "abolished at E18.5". This corresponds to nephric duct insertion and early ureteric branching.
- **Progression:** structural anomalies are fixed. Kidney function ranges from normal in adulthood (creatinine 0.64–0.93 mg/dl in three adults) to CKD stage 3 at age 11.
- **Course:** chronic, lifelong. Low-grade reflux can resolve spontaneously in CAKUT generally; no CAKUT3-specific remission data.

---

## 9. Inheritance and Population

- **Prevalence:** unknown; two published families. CAKUT overall occurs in "approximately 3–6 per 1000 live births" (PMID 34525250).
- **Share of CAKUT:** very small. No further NRIP1 family was found among 408 additional CAKUT families (PMID 28381549); one truncating variant was found on review of exomes from 551 CAKUT families (PMID 34525250, as summarised in search results). For context, exome sequencing of 232 CAKUT families found "In 29 families (13%), we detected a causative mutation in a known gene" (PMID 30143558).
- **Inheritance:** autosomal dominant, "with variable expressivity and incomplete penetrance" (PMID 28381549).
- **Penetrance:** incomplete and unquantified. One obligate carrier had only "bilateral small renal cysts", called "an inconclusive phenotype". The ClinVar record also notes a possibly unaffected carrier.
- **Founder effect:** probable for c.279delG in Yemenite Jews (2 of 236 controls). My inference: a carrier rate near 1 in 118 in that population implies penetrance well below 100%, since CAKUT3 is not that common. This is not stated by the authors.
- **Populations:** Yemenite Jewish (family 1); Arabic (family 2, country not stated).
- **Sex ratio:** not determinable. Both affected individuals in family 2 are male; sex was not available for family 1 in the text retrieved.
- **De novo cases, germline mosaicism, anticipation, consanguinity:** none reported.

---

## 10. Diagnostics

- **Imaging (mainstay):** renal/bladder ultrasound (prenatal and postnatal) and voiding cystourethrogram, the modalities used in both families.
- **Laboratory:** serum creatinine/eGFR. No disease-specific biomarker.
- **Biopsy/pathology:** not required and not described in humans. Mouse histology shows dysplasia with (micro)cystic dilations.
- **Genetic testing:**
  - Exome sequencing identified both families; exome/genome or a CAKUT gene panel that includes NRIP1 is the practical route.
  - Reviewers note that "large next-generation sequencing–based multi-gene panels that include all known CAKUT genes are now used" ([PMC9489570](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489570)).
  - Chromosomal microarray is useful to exclude copy-number causes of CAKUT (e.g. HNF1B, 22q11), not to detect CAKUT3.
  - Karyotype, FISH, mitochondrial and repeat-expansion testing are not applicable.
- **Variant interpretation caution:** only truncating variants have support; missense variants should be treated as uncertain.
- **Diagnostic criteria:** none. Diagnosis is a CAKUT phenotype plus a heterozygous NRIP1 loss-of-function variant.
- **Differential:** other monogenic and copy-number CAKUT; syndromic CAKUT should be excluded by examination for extrarenal features. I did not retrieve sources for individual differential genes.
- **Screening:** cascade testing plus renal ultrasound of relatives is reasonable given incomplete penetrance and late-detected cases. This is my recommendation by analogy; no guideline addresses it.
- **Omics diagnostics:** none.

---

## 11. Outcome/Prognosis

- **Survival:** no deaths reported; one affected member was alive at 69 with normal creatinine.
- **Kidney function:** impaired in two of nine (creatinine 1.5 mg/dl at 35 after nephrectomy with contralateral dysplasia; "glomerular filtration rate (GFR) 58.8 ml/min/1.73 m2" at 11). No kidney failure requiring dialysis or transplant is reported.
- **Complications (from CAKUT generally):** urinary infection with reflux, hypertension, proteinuria, progressive CKD.
- **Prognostic factors (inferred):** bilateral disease, solitary functioning kidney, high-grade reflux. No molecular prognostic markers or quality-of-life data.

---

## 12. Treatment

No NRIP1-targeted therapy exists. Management follows general CAKUT practice.

| Intervention | Evidence | Suggested NCIT label (ID not retrieved) |
|---|---|---|
| Conservative surveillance | Used in 5 of 7 members of family 1 | Monitoring / Watchful Waiting |
| Nephrectomy of non-functioning dysplastic kidney | 2 of 7 in family 1 | Nephrectomy |
| Nephrostomy for obstruction | 1 of 7 in family 1 | Nephrostomy |
| Antibiotic prophylaxis for reflux | RIVUR trial in children with reflux: "Prophylaxis reduced the risk of recurrences by 50%" (PMID 24795142). Not CAKUT3-specific | Antibiotic Prophylaxis |
| Blood-pressure control with ACE inhibition in childhood CKD | ESCAPE trial: "29.9% of the patients in the group that received intensified blood-pressure control reached the primary end point" versus 41.7% (PMID 19846849). Not CAKUT3-specific | Antihypertensive Therapy / ACE Inhibitor |
| Dialysis and transplantation | Standard for kidney failure; not yet reported in CAKUT3 | Dialysis; Kidney Transplantation |

- **Gene, cell, RNA, targeted and immune therapies; pharmacogenomics:** none.
- **Clinical trials:** I did not search ClinicalTrials.gov; no CAKUT3-specific trial surfaced in literature searches.
- **Retinoid modulation:** not a therapy. The malformation is established in early gestation, and retinoids are teratogenic.

---

## 13. Prevention

- **Primary:** none proven. Avoiding both vitamin A deficiency and excess in pregnancy is standard advice and mechanistically relevant, but untested in NRIP1 carriers. A mouse study reported more urinary tract malformations in offspring of vitamin A–insufficient dams ([Am J Nephrol 56(2):187](https://karger.com/ajn/article/56/2/187/913603/Vitamin-A-Deficiency-Disturbs-Ret-Expression-and)).
- **Secondary:** prenatal and postnatal renal ultrasound in at-risk pregnancies; cascade testing of relatives.
- **Tertiary:** infection prevention with reflux, blood-pressure and proteinuria control, avoidance of nephrotoxins, CKD surveillance.
- **Genetic counselling:** 50% transmission risk, with incomplete penetrance and unpredictable severity within a family. Prenatal and preimplantation testing are technically possible for a known familial variant.
- **Immunization, population screening, public health measures:** not applicable. General "think genetic" guidance for CKD is in the KDIGO genetics conference report ([PMC9681917](https://pmc.ncbi.nlm.nih.gov/articles/PMC9681917)).

---

## 14. Other Species / Natural Disease

- **Natural disease:** I did not search OMIA; no spontaneous NRIP1-associated animal disease surfaced.
- **Orthologs studied:** mouse Nrip1 and Xenopus laevis nrip1 (NCBI Gene IDs and taxon IDs not retrieved; human NRIP1 is NCBI Gene 8204).
- **Conservation:** the renal role is conserved from frog to mouse to human. Xenopus nrip1 is expressed in the pronephric anlage and tubules, and knockdown shrinks the pronephros (PMID 28381549).
- **Zoonosis/transmission:** not applicable.

---

## 15. Model Organisms

| Model | Type | Findings | Recapitulation |
|---|---|---|---|
| Mouse Nrip1 null allele ("RIPKO", Parker laboratory), heterozygous | Knockout | Dysplastic kidneys with cystic dilations in 3/3 E18.5 embryos; hydroureter, hydronephrosis and ureterocele in 1/3 (PMID 28381549) | Good match for dysplasia and hydroureter. Only three embryos, no statistics, reflux not tested |
| Mouse Nrip1 null, homozygous | Knockout | Viable; "female mice are infertile because of complete failure of mature follicles to release the oocyte" (PMID 11100122). Also "lean, show resistance to high-fat diet-induced obesity" (PMID 15155905) | Kidney phenotype not described in these papers; extrarenal phenotypes not seen in human heterozygotes |
| Mouse E11.5 kidney explants | Ex vivo, drug-induced | RAR antagonist BMS493 "strongly reduced Nrip1 expression"; RA increased it slightly | Establishes Nrip1 as RA-responsive |
| Xenopus laevis morpholino knockdown | Invertebrate-free vertebrate knockdown | Smaller pronephros; rescued by wild-type but not c.279delG mRNA | Supports loss of function |
| HEK293 cells | In vitro | Mislocalisation, loss of RARα binding, loss of repression | Molecular mechanism only |

- **Related RA-pathway models** (context, not NRIP1 models): Rara/Rarb2 double mutants (PMID 11138002), stromal Raldh2 loss (PMID 20040494), Gata3/Raldh2 mutants with nephric duct insertion defects (PMID 21521737).
- **Limitations:** tiny mouse sample; no conditional (ureteric-lineage) knockout; no patient iPSC or kidney organoid model; no in vivo measurement of RA signalling in mutants. An IMPC query returned no phenotype records for Nrip1.
- **Resources:** MGI, IMPC, Xenbase (not individually queried beyond IMPC).

---

## Key gaps

- Only two families; penetrance, prevalence and long-term renal outcome are unquantified.
- The second family's variant has no functional data and is present twice in gnomAD.
- Whether carriers have reproductive or metabolic features, as null mice do, is unreported.
- The "excess RA signalling" step is a hypothesis; downstream targets in NRIP1-deficient tissue are unmeasured.
- PanelApp lists a third publication (PMID 41868040) for NRIP1; its abstract concerns fetal skeletal dysplasia and does not mention NRIP1, so I could not confirm any relevant case.

## Sources

- Vivante A, et al. J Am Soc Nephrol 2017;28(8):2364–2376. PMID 28381549. [PMC5533226](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533226)
- Zheng B, et al. Am J Med Genet A 2022;188(1):310–313. PMID 34525250. [PMC10067133](https://pmc.ncbi.nlm.nih.gov/articles/PMC10067133)
- Yang H, et al. Pediatr Res 2025;97(1):273–279. PMID 38849481. [doi:10.1038/s41390-024-03178-4](https://link.springer.com/10.1038/s41390-024-03178-4) (abstract only)
- Mahmoud AH, et al. Front Med 2024;11:1384676. PMID 39076761. [Link](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2024.1384676/full)
- van der Ven AT, et al. J Am Soc Nephrol 2018;29(9):2348–2361. PMID 30143558
- Batourina E, et al. Nat Genet 2001;27(1):74–78. PMID 11138002. [Link](https://www.nature.com/articles/ng0101_74)
- Rosselot C, et al. Development 2010;137(2):283–292. PMID 20040494. [PMC2799161](https://pmc.ncbi.nlm.nih.gov/articles/PMC2799161)
- Chia I, et al. Development 2011;138(10):2089–2097. PMID 21521737
- White R, et al. Nat Med 2000;6(12):1368–1374. PMID 11100122
- Leonardsson G, et al. Proc Natl Acad Sci U S A 2004;101(22):8437–8442. PMID 15155905
- RIVUR Trial Investigators. N Engl J Med 2014;370(25):2367–2376. PMID 24795142
- ESCAPE Trial Group. N Engl J Med 2009;361(17):1639–1650. PMID 19846849
- [Monarch Initiative MONDO:0032646](https://api.monarchinitiative.org/v3/api/entity/MONDO:0032646); [MedGen 1648427](https://www.ncbi.nlm.nih.gov/medgen/1648427); [ClinVar RCV000735957](https://ncbi.nlm.nih.gov/clinvar/RCV000735957) (via NCBI API); [PanelApp NRIP1](https://panelapp.genomicsengland.co.uk/api/v1/genes/NRIP1/?format=json); [HGNC NRIP1](https://rest.genenames.org/fetch/symbol/NRIP1)
- CAKUT context: [PMC7269211](https://pmc.ncbi.nlm.nih.gov/articles/PMC7269211/table/t3), [PMC9489570](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489570), [PMC9681917](https://pmc.ncbi.nlm.nih.gov/articles/PMC9681917), [PMC10914409](https://pmc.ncbi.nlm.nih.gov/articles/PMC10914409)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 22 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28381549` *(abstract only)*: "None of the affected individuals had extrarenal malformations or syndromic features"
  - closest text in source: "These data indicate that dominant NRIP1 mutations can cause CAKUT by interference with retinoic acid transcriptional signaling, shedding light on the well documented association between abnormal vitamin A levels and renal malformations in humans, and suggest a possible gene-environment pathomechanism in this disease."
- `PMID:28381549` *(abstract only)*: "acts via haploinsufficiency rather than in a dominant-negative manner"
  - closest text in source: "These data indicate that dominant NRIP1 mutations can cause CAKUT by interference with retinoic acid transcriptional signaling, shedding light on the well documented association between abnormal vitamin A levels and renal malformations in humans, and suggest a possible gene-environment pathomechanism in this disease."
- `PMID:21521737` *(abstract only)*: "Gata3-Raldh2-Ret molecular network"
  - Text part not found as substring: 'Gata3-Raldh2-Ret molecular network' (note: only abstract available for PMID:21521737, full text may contain this excerpt)
- `PMID:28381549` *(abstract only)*: "with variable expressivity and incomplete penetrance"
  - Text part not found as substring: 'with variable expressivity and incomplete penetrance' (note: only abstract available for PMID:28381549, full text may contain this excerpt)
- `PMC:PMC9489570` *(abstract only)*: "large next-generation sequencing–based multi-gene panels that include all known CAKUT genes are now used"
  - closest text in source: "Congenital anomalies of the kidney and urinary tract form a spectrum of congenital structural disorders that are generally known under the term CAKUT"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 5 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000126` (1 mention) - the report calls it "Hydronephrosis / hydroureter"; HP calls it **Hydronephrosis**
- `HP:0000003` (1 mention) - the report calls it "Multicystic dysplastic kidney"; HP calls it **Multicystic kidney dysplasia**, and lists "Multicystic dysplastic kidney" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

7 of 9 terms resolved to a current term; the rest could not be looked up either way.