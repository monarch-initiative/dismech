---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T16:15:17.488921'
end_time: '2026-12-30T16:22:04.237365'
duration_seconds: 406.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: HOXA1-Related Syndrome
  mondo_id: MONDO:0011099
  category: Mendelian
  causal_genes: HOXA1
  omim_id: OMIM:601536
  synonyms: ABSD; Athabascan brainstem dysgenesis syndrome; Athabaskan brainstem dysgenesis
    syndrome; Navajo brainstem syndrome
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
  web_search_requests: 3
  num_turns: 15
  total_cost_usd: 1.1313099250000003
  session_id: 9552c369-3e27-4593-ad1b-15d894b91641
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 122
  retrieval_calls: 120
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 28
  verified: 28
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:8287791
  - PMID:7903632
  relevance_assessed: 28
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 36
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 18
  not_configured: 1
  not_configured_terms:
  - GARD:0008333
  service_unreachable: 35
  obsolescence_unchecked: 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HOXA1-Related Syndrome
- **MONDO ID:** MONDO:0011099 (if available)
- **Causal gene(s):** HOXA1
- **OMIM:** OMIM:601536
- **Synonyms:** ABSD; Athabascan brainstem dysgenesis syndrome; Athabaskan brainstem dysgenesis syndrome; Navajo brainstem syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HOXA1-Related Syndrome** covering all of the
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

Fetching abstracts through Europe PMC next, because PubMed and GeneReviews blocked automated access.

# HOXA1-Related Syndrome (MONDO:0011099): research report

**Scope and limitations.** This report covers MONDO:0011099 (HOXA1-related syndrome). The disease is caused by **biallelic loss-of-function variants in *HOXA1*** (HGNC:5099, homeobox A1). It includes two named presentations, Athabaskan brainstem dysgenesis syndrome (ABDS) and Bosley-Salih-Alorainy syndrome (BSAS). Several sources could not be fully read:
- NCBI GeneReviews and PubMed article pages blocked automated access (reCAPTCHA or cookie walls). Abstracts were read through the Europe PMC REST API instead.
- Quotes from abstracts are limited to short excerpts, and anything else is a paraphrase.
- The full GeneReviews chapter was not read, only its abstract. So per-feature frequency tables, the full variant table and the full differential list are missing.
- OMIM content came from a third-party mirror of entry *142955, part of which was only machine-summarized. It is marked as such below.
- Orphanet, ICD-10/11 and MeSH identifiers, gnomAD allele frequencies and ClinVar classifications were **not retrieved** and are reported as gaps.

---

## 1. Disease Information

**Overview.** HOXA1-related syndrome is an autosomal recessive congenital disorder of hindbrain (brainstem), inner ear, cerebrovascular, cardiac outflow-tract and cognitive development. It is caused by homozygous truncating variants in *HOXA1*.
- Tischfield et al. (2005) "identified homozygous truncating mutations in HOXA1 in three genetically isolated human populations" (PMID 16155570).
- The phenotype includes horizontal gaze abnormalities, deafness, facial weakness, hypoventilation, carotid and cardiac outflow vascular malformations, intellectual disability and autism spectrum disorder (PMID 16155570, paraphrased).
- GeneReviews (Jacob, Bhat & Patil, first posted 2024-11-14; PMID 39541495): "HOXA1-related disorders are characterized by ocular motility disorder". Its abstract lists the following:
  - horizontal gaze palsy with or without Duane syndrome
  - bilateral sensorineural deafness
  - cerebrovascular malformations, mostly carotid
  - motor delay
  - central hypoventilation
  - intellectual disability
  - common additional features: congenital heart disease, facial paresis, vocal cord paresis, swallowing dysfunction, and sometimes seizures

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0011099 (HOXA1-related syndrome) | Definition: "Any syndromic disease in which the cause of the disease is a variation in the HOXA1 gene." The only xref is GARD:0008333 (OLS4). |
| MONDO child terms | MONDO:7770750 (Athabaskan brainstem dysgenesis syndrome); MONDO:0019075 (Bosley-Salih-Alorainy syndrome) | From OLS4 |
| OMIM phenotype | 601536 | The OMIM *142955 mirror lists both ABDS and BSAS under 601536, autosomal recessive, mapping key 3 (machine-summarized part) |
| OMIM gene | *142955 (HOXA1) | 7p15.2; GRCh38 chr7:27,092,993-27,096,000 (mirror) |
| GeneReviews | NBK609107; PMID 39541495 | |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved | |

**Synonyms.** ABDS; Athabascan/Athabaskan brainstem dysgenesis syndrome; Navajo brainstem syndrome; Bosley-Salih-Alorainy syndrome (BSAS); human HOXA1 syndromes; HOXA1-related disorder (MONDO, NORD: https://rarediseases.org/rare-diseases/human-hoxa1-syndromes). Epstein's *Inborn Errors of Development* proposes "HOXA1 Deficiency Syndrome (HDS)" as one unifying name (https://academic.oup.com/book/25284/chapter/189918873).

**Data source type.** All information comes from aggregated case series and case reports of a few dozen individuals, plus disease-level resources (OMIM, GeneReviews, NORD). No EHR-based data were found.

---

## 2. Etiology

- **Causal factor (genetic):** biallelic (in practice homozygous) truncating *HOXA1* variants, presumed to cause loss of function. NORD says all identified mutations "cause premature stop codons".
- **Genetic risk factors:**
  - consanguinity: the Saudi BSAS families were consanguineous (PMID 17875913)
  - membership in founder populations: Southwestern Athabaskans (Navajo, Apache), Saudi, Turkish, and later Indian (PMID 32864817)
  - no susceptibility loci or GWAS signals have been reported
- **Environmental risk factors:** none established.
  - Bosley et al. (2007) noted a link between the BSAS phenotype and **thalidomide embryopathy** (PMID 17875913, paraphrased). This is a phenocopy, not a risk factor.
  - In mice, maternal retinoic acid status changes the phenotype (see §5).
- **Protective factors:** none reported in humans.
  - In mice, "a single low maternal dose" of retinoic acid rescued inner-ear defects in *Hoxa1*-null fetuses (Pasqualetti et al. 2001, PMID 11528388; OMIM summary).
  - This is experimental only. Retinoic acid is also a teratogen, so it is not a human prevention strategy.
- **Gene–environment interaction:** HOXA1 is a direct, early retinoic acid-responsive gene. Hong et al. (1995) found that retinoic acid induced HOXA1 earlier than other HOXA-cluster genes (OMIM summary).
  - The mouse rescue suggests that the RA dosage at the time of patterning modifies how severe the phenotype is.
  - This has not been shown in humans.

---

## 3. Phenotypes

All features are congenital and the condition is non-progressive (it is a developmental malformation). Expressivity is variable and features are often asymmetric (PMID 20075099).

### Frequencies

The frequencies below come from three cohorts:
- **BSAS cohort:** 9 Saudi patients (PMID 17875913)
- **ABDS cohort:** 10 Athabascan children (PMID 12833395)
- **Mixed series:** 9 patients from 6 families (PMID 18412118)

| Phenotype | Type | Frequency / notes | Suggested HPO |
|---|---|---|---|
| Bilateral Duane retraction anomaly (type 3) | Clinical sign | BSAS: **9/9** ("All nine individuals had bilateral Duane retraction syndrome (DRS) type 3", PMID 17875913) | HP:0009921 (Duane anomaly) |
| Horizontal gaze palsy or restriction | Clinical sign | A "consistent feature" of ABDS (10/10, PMID 12833395); "Limited horizontal gaze and sensorineural deafness are the most common features" (PMID 20227628) | HP:0007817 (Horizontal supranuclear gaze palsy). This is the closest HPO term; the lesion is nuclear (abducens), not supranuclear. HP:0000602 (Ophthalmoplegia) is an alternative. |
| Sensorineural deafness, usually bilateral and profound | Clinical sign | BSAS **8/9** with common-cavity inner ear; consistent in ABDS (PMID 17875913, 12833395) | HP:0008619 (Bilateral sensorineural hearing impairment); HP:0000407 (Sensorineural hearing impairment) |
| Inner-ear malformation (common cavity, cochlear aplasia or hypoplasia, complete labyrinthine aplasia) | Imaging | "common cavity deformity of the inner ear" (PMID 17875913); bilateral complete labyrinthine aplasia (PMID 20075099) | HP:0000359 (Abnormality of the inner ear); HP:0011375 (Cochlear aplasia); HP:0008586 (Hypoplasia of the cochlea) |
| Cerebrovascular malformations (ICA hypoplasia or aplasia, absent vertebral artery) | Imaging | BSAS: "All six appropriately studied patients had cerebrovascular malformations" (6/6, PMID 17875913); bilateral ICA absence (PMID 20075099) | HP:0005290 (Internal carotid artery hypoplasia); HP:0009145 (Abnormal cerebral artery morphology); HP:0030321 (Abnormal vertebral artery morphology) |
| Conotruncal / outflow-tract congenital heart disease | Clinical sign | "Congenital heart disease was present in four BSAS patients", 2 of whom had neither deafness nor gaze restriction (PMID 18412118); cardiac outflow anomalies in ABDS (PMID 12833395); 2 of 3 R26X ABDS patients (OMIM .0003) | HP:0001710 (Conotruncal defect); also HP:0001636 (Tetralogy of Fallot), HP:0011611 (Interrupted aortic arch), HP:0001629 (Ventricular septal defect), HP:0001643 (Patent ductus arteriosus). The specific lesions are inferred from mouse data and the general literature and were not verified per patient. |
| Central hypoventilation, especially during sleep | Clinical sign | A consistent ABDS feature (PMID 12833395); NORD says it occurs mainly in Amerindian patients | HP:0007110 (Central hypoventilation) |
| Developmental delay / motor delay | Behavioral / clinical | A consistent ABDS feature (PMID 12833395); motor delay listed in GeneReviews | HP:0001263 (Global developmental delay); HP:0001270 (Motor delay) |
| Intellectual disability | Behavioral | Variable. Mild in 2 ABDS probands in PMID 18412118 (paraphrased); some BSAS patients have normal cognition (OMIM .0004) | HP:0001249 (Intellectual disability) |
| Autism spectrum disorder | Behavioral | BSAS **2/9** met DSM-IV criteria (PMID 17875913) | HP:0000717 (Autism) |
| Facial weakness | Clinical sign | ABDS (PMID 12833395); NORD says mainly in Amerindian patients | HP:0010628 (Facial palsy) |
| Vocal cord paralysis | Clinical sign | ABDS (PMID 12833395) | HP:0001605 (Vocal cord paralysis) |
| Swallowing dysfunction | Clinical sign | ABDS (PMID 12833395) | HP:0002015 (Dysphagia) |
| Seizures | Clinical sign | Occasional (PMID 12833395, GeneReviews abstract) | HP:0001250 (Seizure) |
| Mild external-ear malformation, facial asymmetry | Physical | Sometimes present (NORD) | HP:0000356 (Abnormality of the outer ear) |
| Speech/language delay, secondary to deafness | Behavioral | Inferred | HP:0000750 (Delayed speech and language development) |

**Quality of life.** No EQ-5D, SF-36 or PROMIS data exist. The impact is inferred from the features:
- profound deafness affects communication
- gaze palsy and strabismus affect vision and head posture
- hypoventilation and dysphagia are potentially life-threatening
- cognitive and autistic features need educational support

---

## 4. Genetic/Molecular Information

**Gene.** *HOXA1*:
- HGNC:5099; OMIM *142955
- located at 7p15.2, at the 3′ end of the HOXA cluster
- encodes a homeodomain transcription factor of 335 amino acids (Hong 1995, via OMIM)
- the gene has 2 exons; the homeodomain is encoded in exon 2

**Reported pathogenic variants.** The table uses legacy OMIM nomenclature. HGVS p. notation for the frameshifts was not retrieved.

| OMIM allele | Variant | dbSNP | Population | Phenotype | Source |
|---|---|---|---|---|---|
| .0001 | c.175_176insG (1-bp insertion, frameshift, premature stop) | rs769152039 | 3 consanguineous Saudi families, plus a Saudi boy with Duane anomaly and hypoplastic left carotid | BSAS | Tischfield 2005 (PMID 16155570); Bosley 2008 (PMID 18412118). The OMIM entry itself was only machine-summarized. |
| .0002 | c.84C>G, p.Tyr28Ter (Y28X) | rs104894017 | Turkish family | BSAS | PMID 16155570 (summarized) |
| .0003 | c.76C>T, p.Arg26Ter (R26X) | rs104894018 | Navajo/Apache, founder allele; "absent from 344 control chromosomes"; 3 more Native American families in 2008 | ABDS | PMID 16155570, 18412118; ClinVar RCV000016029, RCV002466406 |
| .0004 | c.185delG (frameshift) | rs1562700083 | Saudi consanguineous family | BSAS, with normal cognition | PMID 18412118; ClinVar RCV000016030 |
| — | "novel homozygous exon 2 HOXA1" variant (HGVS not in abstract) | — | Indian siblings | BSAS | Patil 2020 (PMID 32864817) |

- **Variant class:** all are nonsense or frameshift variants upstream of the homeodomain. They are germline and homozygous. ACMG/ClinVar classifications were not retrieved.
- **Functional consequence:** presumed loss of function, with no functional studies on the patient alleles (OMIM).
  - In mouse F9 stem cells, a natural truncated non-homeodomain Hoxa1 isoform (Hoxa1-399) "reduces Hoxa1-993/Pbx1 binding to the Hoxb1 SOct-R3 region" (PMID 19115252).
  - This raises the possibility that truncated products interfere with normal function. That is speculative for the human alleles.
- **Allele frequency:** gnomAD data were not retrieved. Heterozygous carriers are phenotypically normal (NORD).
- **Other HOXA1 variation:**
  - **Bicuspid aortic valve:** rare in-frame indels in the HOXA1 poly-histidine tract were found in patients with BAV. "Disruption of this motif leads to a significant reduction in protein half-life", and the variants acted as dominant negatives in zebrafish (Odelin 2023, PMID 36941270).
  - **Autism:** an earlier autism-susceptibility study reported the codon 218 His>Arg variant (Ingram 2000, via OMIM).
- **Not a common cause of related conditions:**
  - isolated Duane anomaly (PMID 16528738)
  - sporadic Möbius syndrome (PMID 20227628)
  - non-syndromic deafness, where none of 48 Middle Eastern families had variants (PMID 24878468)
- **Modifier genes:** none established in humans. In mice, *Hoxb1* is partly redundant and synergizes with *Hoxa1* (PMID 9463359, title only; PMID 26447130).
- **Epigenetics:** no disease-specific data.
- **Chromosomal phenocopy:** a small 7q duplication containing only *PTPRN2* produced a HOXA1-like phenotype (bilateral DRS, deafness, absent vertebral artery) with normal *HOXA1* sequence (PMID 22950449).

---

## 5. Environmental Information

- No toxic, lifestyle or infectious causes are known. The disease is purely genetic.
- **Retinoic acid (RA)** is relevant to the mechanism. RA induces HOXA1, and maternal RA rescued the inner-ear defects in *Hoxa1*-null mice (PMID 11528388). The CHEBI term was not looked up.
- **Thalidomide embryopathy** has an overlapping phenotype (PMID 17875913).
- **Altitude:** GeneReviews advises avoiding high altitude in ABDS, because of central hypoventilation (PMID 39541495).

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. A homozygous truncating *HOXA1* variant (R26X, Y28X, 175_176insG, 185delG) **results in** a premature stop before the homeodomain. This **leads to** no functional HOXA1 DNA-binding transcription factor. Loss of function is inferred and has not been tested on the patient alleles.
2. Without HOXA1 during early somite stages, the RA-induced anterior–posterior patterning program of the posterior hindbrain (rhombomeres 3–5) fails. In mice this **results in** loss or reduction of r4 and r5 and a reorganized hindbrain. The mouse evidence: mutants have "5 rhombomeric structures instead of 7" (Mark 1993, PMID 8287791; PMID 7903632, 8102800, 1680563).
3. The failure of rhombomere identity **leads to** abnormal specification of r4/r5-derived branchiomotor and somatic motor neurons.
   - **Branch 3a:** abducens (CN VI) nucleus or nerve hypoplasia **leads to** horizontal gaze palsy, or to Duane anomaly through aberrant innervation of the lateral rectus. This is inferred from the mouse lineage data in Makki 2010 (PMID 20171203) and from the human phenotype.
   - **Branch 3b:** facial nucleus and nerve defects **lead to** facial palsy. Lower brainstem motor neurons **lead to** vocal cord paralysis and dysphagia.
   - **Branch 3c:** loss of hindbrain respiratory neuron populations **leads to** central hypoventilation. Makki 2011 found *Lhx5*, a target expressed in respiration-regulating hindbrain neurons, downregulated in nulls (PMID 21784065). The causal link in humans is inferred.
4. HOXA1 directly regulates genes needed for otic development (*Pax8*, *Fgfr3*; PMID 21784065), and its lineage lies in otic epithelium (PMID 20171203). Its loss, together with failed r4/r5 signaling to the otic vesicle, **results in** a common-cavity or aplastic inner ear and sensorineural deafness. In mice this is rescued by maternal RA (PMID 11528388).
5. *Hoxa1* acts upstream of cardiac neural crest specification genes (*Zic1*, *Hnf1b*, *Foxd3*; PMID 21784065). Its loss **leads to** defective migration of cardiac neural crest cells from the posterior hindbrain. That **results in** outflow-tract and great-artery malformations: interrupted aortic arch, aberrant subclavian artery, tetralogy of Fallot (PMID 21940751) and bicuspid aortic valve (PMID 36941270). Hoxa1-lineage cells in the atria and outflow tract suggest a further direct role (PMID 20171203).
6. Pharyngeal arch artery and neural crest patterning defects **lead to** internal carotid and vertebral artery hypoplasia or aplasia in patients. The pathway is inferred from shared pharyngeal-arch-artery biology and has not been shown directly.
7. Diffuse brainstem and possibly cortical circuit effects **lead to** intellectual disability and autism spectrum features. The mechanism is unknown.

### Checklist categories

- **Pathways:**
  - RA → HOXA1 → HOX–PBX (TALE cofactor) transcriptional complexes, for example autoregulation of *Hoxb1* through the SOct-R3 element (PMID 19115252)
  - hindbrain cross-regulation of Krox20/Egr2 (PMID 8102800)
  - a 2026 report links NONO–HOXA1–Wnt to cardiomyocyte differentiation (PMID 41580430, title only)
- **Protein dysfunction:** loss of the homeodomain, so no DNA binding.
- **Metabolic, immune and tissue-damage mechanisms:** none. This is a malformation disorder.
- **Transcriptomics:** about 300 differentially expressed genes in microdissected r3–r5 tissue of *Hoxa1*-null mouse embryos (PMID 21784065). A pig embryo RNA-seq found 337 differentially expressed genes (PMID 26035869).
- **Single-cell, spatial and CRISPR-screen data:** none specific to the disease was found.

### Suggested GO and CL terms

- **GO:**
  - GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
  - GO:0009952 (anterior/posterior pattern specification)
  - GO:0030902 (hindbrain development)
  - GO:0021546 (rhombomere development)
  - GO:0021742 (abducens nucleus development)
  - GO:0021754 (facial nucleus development)
  - GO:0021545 (cranial nerve development)
  - GO:0048839 (inner ear development)
  - GO:0061309 (cardiac neural crest cell development involved in outflow tract morphogenesis)
- **CL:**
  - CL:0005023 (branchiomotor neuron)
  - CL:0000100 (motor neuron)
  - CL:0011012 (neural crest cell)
  - CL:2000073 (migratory cardiac neural crest cell)

---

## 7. Anatomical Structures Affected

- **Primary structures:**
  - UBERON:0002298 (brainstem), UBERON:0002028 (hindbrain), UBERON:0000988 (pons) and UBERON:0005511 (rhombomere 4)
  - UBERON:0002682 (abducens nucleus), UBERON:0001646 (abducens nerve) and UBERON:0000127 (facial nucleus)
  - UBERON:0001846 (internal ear), UBERON:0001844 (cochlea) and UBERON:0001648 (vestibulocochlear nerve)
  - UBERON:0001532 (internal carotid artery)
  - UBERON:0000948 (heart), with outflow-tract and great-artery lesions; UBERON:0001508 (arch of aorta) is used for the aortic arch
- **Body systems:** nervous, special senses (hearing, ocular motility), cardiovascular and respiratory control.
- **Cells:** branchiomotor and somatic motor neurons; neural crest cells, including cardiac neural crest cells.
- **Subcellular level:** GO:0005634 (nucleus), where the transcription factor acts.
- **Laterality:** bilateral but often **asymmetric**. Earlier cases showed "variable, often asymmetric" inner-ear and carotid hypoplasia (PMID 20075099, paraphrased), and one patient had a hypoplastic *left* carotid (OMIM .0001). Duane anomaly is bilateral in BSAS (PMID 17875913).

---

## 8. Temporal Development

- **Onset:** congenital. The defects arise in early embryonic hindbrain segmentation (about E8 in mouse, the early-somite stage; PMID 21784065).
- **Course:** static. The malformations are non-progressive. Morbidity over time comes from hypoventilation, dysphagia, heart disease and possible stroke risk from cerebrovascular anomalies (GeneReviews advises avoiding stroke risk factors).
- **Remission:** none.
- **Critical periods:**
  - early embryogenesis, when the RA-HOX patterning window is open (mouse evidence, PMID 11528388)
  - postnatally, the early window for hearing intervention (cochlear implantation where anatomy allows) and for cardiac surgery

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM; GeneReviews; PMID 17875913).
- **Penetrance and expressivity:** expressivity is highly variable, even for the same allele and within families.
  - Some BSAS patients had heart disease without deafness or gaze restriction (PMID 18412118).
  - Cognition ranges from normal (OMIM .0004) to intellectual disability.
- **Anticipation:** none. Germline mosaicism has not been reported.
- **Founder effects:**
  - R26X in Southwestern Athabaskans (Navajo and Apache). NORD says this mutation is thought to date to about 4,000 years ago, based on linguistic evidence.
  - Erickson (2021) attributes shared Athabaskan recessive disorders to "potential bottlenecks" (PMID 33880741).
  - Saudi (175_176insG, 185delG), Turkish (Y28X) and Indian (exon 2) families have their own distinct alleles.
- **Consanguinity:** central to the Saudi cases (PMID 17875913).
- **Prevalence and incidence:** not established. The disease is ultra-rare, with fewer than about 40 published molecularly or clinically defined individuals in the retrieved literature. Carrier frequency in Navajo or Apache populations was not retrieved.
- **Sex ratio:** expected to be 1:1 for an autosomal recessive disorder. No data.

---

## 10. Diagnostics

- **Genetic testing:** diagnosis is "established in a proband with suggestive findings and biallelic pathogenic variants in HOXA1" (GeneReviews, PMID 39541495). Possible approaches:
  - targeted testing of the founder allele (R26X) in Athabaskan patients
  - single-gene *HOXA1* sequencing (the gene is small, 2 exons)
  - a congenital cranial dysinnervation, deafness or CHD gene panel
  - exome sequencing; Patil 2020 identified the Indian family this way (PMID 32864817)
- **CMA:** useful when *HOXA1* is normal, to detect phenocopies such as the *PTPRN2*-containing 7q duplication (PMID 22950449).
- **Not relevant:** karyotype, FISH, mtDNA and repeat-expansion testing.
- **Imaging:**
  - MRI of brainstem, orbits and inner ear (CT of the temporal bones for common cavity or labyrinthine aplasia)
  - MRA or CTA of the head and neck for carotid and vertebral anomalies (NORD; PMID 20075099)
  - in BSAS, the MRI of brainstem and extraocular muscles may look normal
- **Other tests:**
  - echocardiography and ECG
  - audiology (ABR)
  - polysomnography for central hypoventilation
  - orthoptic and ophthalmologic assessment
  - developmental and autism assessment
- **Biomarkers and omics diagnostics:** none.
- **Differential diagnosis:**

| Condition | Distinguishing feature |
|---|---|
| Moebius syndrome | Bilateral facial and abducens palsy; HOXA1 variants are rare in Moebius (PMID 20227628) |
| Isolated Duane retraction syndrome, MONDO:0007473 (Duane retraction syndrome) | Typically no deafness or cardiac findings (PMID 16528738) |
| *MAFB*-related Duane syndrome with inner-ear defects | Different gene (PMID 27181683, title only) |
| *PTPRN2* duplication phenocopy | HOXA1 sequence normal (PMID 22950449) |
| Thalidomide embryopathy | Exposure history (PMID 17875913) |
| Other syndromes with inner-ear malformation or CHD | Not detailed here, because the full GeneReviews differential was not retrieved |

- **Screening:** no newborn screening. Asymptomatic at-risk siblings should have their genetic status clarified (GeneReviews; NORD). Carrier testing for the R26X founder allele is possible in Athabaskan communities, but no formal program was found.

---

## 11. Outcome/Prognosis

- No survival or life-expectancy data exist.
- The main risks to life are central hypoventilation, aspiration from dysphagia or vocal cord paralysis, complex congenital heart disease, and possibly cerebrovascular events (inferred from the GeneReviews management recommendations).
- **Morbidity:**
  - lifelong profound deafness
  - restricted horizontal gaze
  - developmental or intellectual disability in a subset
  - autism in a subset (2 of 9 in BSAS)
- **Prognostic factors:** proposed but unvalidated: cardiac lesion severity, the presence of hypoventilation (ABDS), and cognitive status. No prognostic biomarkers exist.
- **QoL instruments:** none applied.

---

## 12. Treatment

No disease-modifying therapy exists, and no clinical trials were found. Management is symptomatic and multidisciplinary (GeneReviews abstract, PMID 39541495; NORD).

| Problem | Intervention | Suggested NCIT term |
|---|---|---|
| Duane syndrome or horizontal gaze palsy | Orthoptic exercises, botulinum toxin, strabismus surgery | No exact NCIT match was found for strabismus surgery |
| Deafness | Hearing aids; cochlear implants, depending on inner-ear and cochlear-nerve anatomy | NCIT:C183182 (Hearing Aid); NCIT:C157820 (Cochlear Implant) |
| Central hypoventilation | Ventilatory support; aminophylline (GeneReviews) | NCIT:C70909 (Mechanical Ventilation) |
| Vocal cord paresis or swallowing dysfunction | Tracheostomy; gastrostomy | NCIT:C15341 (Tracheotomy) |
| Congenital heart disease | Standard cardiology and cardiac surgery | — |
| Cerebrovascular anomalies | Vascular surveillance; avoid stroke risk factors | — |
| Developmental delay, ID, autism | Early intervention, speech and sign-language therapy, educational support | — |
| Family | Genetic counseling | NCIT:C15240 (Genetic Counseling) |

- **Surveillance** (GeneReviews):
  - ophthalmology every 6–12 months
  - annual audiology, cardiology (ECG and echocardiogram), respiratory and developmental review
  - brain MRI as indicated
- **Things to avoid:** high altitude (ABDS) and stroke risk factors.
- **Pharmacogenomics, gene, cell and RNA therapy:** none reported.

---

## 13. Prevention

- **Primary prevention:** genetic counseling. Each sibling has a 25% chance of being affected, a 50% chance of being a carrier, and a 25% chance of being neither (GeneReviews). Carrier testing of relatives and prenatal or preimplantation testing are possible once the familial variants are known (standard practice for autosomal recessive disease; not specifically sourced).
- **Secondary prevention:** early genetic testing of at-risk siblings, because some features (CHD, vascular anomalies) can be clinically silent (NORD; PMID 18412118).
- **Tertiary prevention:** the surveillance schedule above, avoiding altitude, and controlling stroke risk factors.
- **Not applicable:** vaccines, prophylactic drugs and environmental interventions.

---

## 14. Other Species / Natural Disease

- **Pig (NCBITaxon:9823, *Sus scrofa*):** a naturally occurring truncating *HOXA1* mutation causes monogenic **microtia** in pigs (Qiao 2015, PMID 26035869: "a truncating mutation in HOXA1 causes a monogenic disorder of microtia in pigs"). This parallels the mild external-ear malformations seen in humans.
- **Hamster:** BAV with a cardiac, mandibular and thymic association has been linked to cranial neural crest (PMID 28953926, title only). This is not shown to involve HOXA1.
- **Orthologs:** mouse *Hoxa1*, zebrafish *hoxa1a*, and Drosophila *labial* (Hox paralog group 1). NCBI Gene IDs were not retrieved.
- **Conservation:** Hox1-group control of anterior hindbrain segmentation is conserved across vertebrates.
- **Zoonotic potential:** none.
- **OMIA entry:** not checked.

---

## 15. Model Organisms

| Model | Phenotype and how well it matches the human disease | PMID |
|---|---|---|
| *Hoxa1* knockout mouse (NCBITaxon:10090, *Mus musculus*); several independent alleles | Homozygotes die at birth with hindbrain, cranial-nerve, inner-ear and skull defects; heterozygotes are normal | 1680563 (Lufkin 1991); 1346922 (Chisaka 1992) |
| Same mouse: hindbrain | Reduced r4 and near-absent r5; hindbrain reorganized | 8287791; 7903632; 8102800 |
| Same mouse: inner ear | Inner-ear defects rescued by maternal RA | 11528388 |
| Same mouse: cardiovascular | Interrupted aortic arch, aberrant subclavian artery and tetralogy of Fallot, with variable penetrance; these occur through cardiac neural crest | 21940751 |
| Same mouse: bicuspid aortic valve | Nulls develop BAV; a poly-His knock-in gives BAV in 17% | 36941270 |
| *Hoxa1*-IRES-Cre lineage mouse | Lineage traced to r3, otic epithelium, and atria and outflow tract | 20171203 |
| Microarray of r3–r5 tissue in null embryos | About 300 differentially expressed genes, including *Zic1*, *Hnf1b*, *Foxd3*, *Pax8*, *Fgfr3* and *Lhx5* | 21784065 |
| *Hoxa1*/*Hoxb1* compound and swap mice | Paralogs synergize; redundancy between them is incomplete | 9463359 (title only); 26447130 |
| *hoxa1a*-null zebrafish (NCBITaxon:7955, *Danio rerio*), made with CRISPR | Enlarged ventricle, abnormal outflow tract and looping, and "a significant decrease in cardiac output"; posterior body and movement defects that the authors link to motor delay; hox paralogues upregulated | 37508332 |
| Zebrafish *hoxa1a* poly-His variants | Aortic valve defects; the variants act as dominant negatives | 36941270 |
| Pig with a natural truncating *HOXA1* variant | Microtia; embryo RNA-seq found 337 differentially expressed genes | 26035869 |
| Mouse F9 stem cells (in vitro) | Truncated Hoxa1 isoform interacts with Hoxa1 and Pbx1 | 19115252 |

- **Limitations:**
  - Null mice die at birth, so breathing and cognitive outcomes cannot be studied over time.
  - Mice have no clear Duane-like ocular phenotype in the retrieved abstracts.
  - Paralog compensation (*Hoxb1* in mouse, other hox genes in zebrafish) masks some features.
  - No iPSC or organoid models were found.
- **Resources:** MGI, IMSR, ZFIN. Specific allele IDs were not retrieved.

---

## Key references

- PMID 16155570: Tischfield 2005, *Nat Genet*
- PMID 17875913: Bosley 2007, *Neurology*
- PMID 18412118: Bosley 2008, *Am J Med Genet A*
- PMID 12833395: Holve 2003, *Am J Med Genet A*
- PMID 39541495: GeneReviews 2024
- PMID 32864817: Patil 2020
- PMID 20075099, 20227628, 16528738, 24878468, 22950449: case reports and screening studies
- PMID 1680563, 1346922, 8287791, 7903632, 8102800, 11528388, 20171203, 21784065, 21940751, 36941270, 37508332, 26035869, 19115252, 26447130, 33880741: model and mechanism studies

**Web sources:**
- [GeneReviews NBK609107](https://www.ncbi.nlm.nih.gov/books/NBK609107/)
- [NORD: Human HOXA1 Syndromes](https://rarediseases.org/rare-diseases/human-hoxa1-syndromes)
- [OMIM *142955 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/142955)
- [Nature Genetics 2005](https://www.nature.com/articles/ng1636)
- [PubMed 18412118](https://pubmed.ncbi.nlm.nih.gov/18412118/)
- [PubMed 17875913](https://pubmed.ncbi.nlm.nih.gov/17875913/)
- [Epstein's Inborn Errors of Development chapter](https://academic.oup.com/book/25284/chapter/189918873)
- Europe PMC REST API (https://www.ebi.ac.uk/europepmc/webservices/rest/)
- EBI OLS4 (https://www.ebi.ac.uk/ols4/)
- HGNC REST (https://rest.genenames.org/fetch/symbol/HOXA1)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 28 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:8287791` *(abstract only)*: "5 rhombomeric structures instead of 7"
  - closest text in source: "Three-dimensional reconstructions of the Hoxa-1-/- rhombencephalon reveals that it bears only five rhombomeric structures (ie"
- `PMID:7903632` *(abstract only)*: "5 rhombomeric structures instead of 7"
  - Text part not found as substring: '5 rhombomeric structures instead of 7' (note: only abstract available for PMID:7903632, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 36 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 18 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0008333` (1 mention), reported as "OLS4"

### Terms the ontology service could not be reached for

35 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000407` (1 mention)
- `HP:0005290` (1 mention)
- `HP:0009145` (1 mention)
- `HP:0011611` (1 mention)
- `HP:0001629` (1 mention)
- `HP:0001270` (1 mention)
- `HP:0002015` (1 mention)
- `HP:0001250` (1 mention)
- `HP:0000356` (1 mention)
- `GO:0021546` (1 mention)
- `GO:0021754` (1 mention)
- `GO:0021545` (1 mention)
- `GO:0061309` (1 mention)
- `CL:0011012` (1 mention)
- `UBERON:0002028` (1 mention)
- `UBERON:0000988` (1 mention)
- `UBERON:0002682` (1 mention)
- `UBERON:0001646` (1 mention)
- `UBERON:0000127` (1 mention)
- `UBERON:0001846` (1 mention)
- `UBERON:0001844` (1 mention)
- `UBERON:0001648` (1 mention)
- `UBERON:0001532` (1 mention)
- `UBERON:0000948` (1 mention)
- `UBERON:0001508` (1 mention)
- `GO:0005634` (1 mention)
- `MONDO:0007473` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C157820` (1 mention)
- `NCIT:C70909` (1 mention)
- `NCIT:C15341` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:9823` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

7 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000359` (1 mention)
- `HP:0011375` (1 mention)
- `HP:0008586` (1 mention)
- `HP:0001249` (1 mention)
- `GO:0021742` (1 mention)
- `GO:0048839` (1 mention)
- `CL:0000100` (1 mention)

31 of 68 terms resolved to a current term; the rest could not be looked up either way.