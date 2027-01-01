---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T01:24:19.049910'
end_time: '2026-12-26T01:30:06.713600'
duration_seconds: 347.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: HNRNPH1-Related Syndromic Intellectual Disability
  mondo_id: MONDO:0859301
  category: Mendelian
  causal_genes: HNRNPH1
  omim_id: OMIM:620083
  synonyms: NEDCDS; HNRNPH1-related neurodevelopmental disorder; HNRNPH1-related syndromic
    ID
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
  web_search_requests: 4
  num_turns: 13
  total_cost_usd: 1.0850881350000001
  session_id: e7d820e4-bb98-4d2c-a27c-f8f1e53d61a2
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 126
  retrieval_calls: 124
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 18
  verified: 15
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 15
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 82
  verified: 79
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 40
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:662207
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HNRNPH1-Related Syndromic Intellectual Disability
- **MONDO ID:** MONDO:0859301 (if available)
- **Causal gene(s):** HNRNPH1
- **OMIM:** OMIM:620083
- **Synonyms:** NEDCDS; HNRNPH1-related neurodevelopmental disorder; HNRNPH1-related syndromic ID
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HNRNPH1-Related Syndromic Intellectual Disability** covering all of the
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

Still gathering sources. Next I'm reading the main papers and database pages: OMIM/MedGen, Pilch 2018, Reichert 2020, the JCI mouse study and a recent review.

# HNRNPH1-related syndromic intellectual disability (NEDCDS): disease characteristics report

**How this was researched.** I took the disease to be MONDO:0859301 (neurodevelopmental disorder with craniofacial dysmorphism and skeletal defects), OMIM #620083, caused by heterozygous variants in **HNRNPH1** (HGNC:5041). I ran PubMed/Europe PMC searches and read OLS4, HGNC, MedGen, the HNRNP Family Foundation page and Europe PMC records.

**Important gaps.**
- **OMIM:** omim.org and the PubMed abstract pages blocked automated access. I therefore have no OMIM clinical synopsis and no table of allelic variants.
- **Abstracts:** I retrieved abstracts through Europe PMC, but mostly as paraphrases. Only short excerpts (from search snippets and the Zhu 2025 review) are verbatim, and those are marked as quotes.
- **Not checked at all:** ClinVar, gnomAD constraint scores, Orphanet, and the supplementary tables of Gillentine 2021.

Sections without retrieved evidence say so.

---

## 1. Disease information

**Overview.** NEDCDS is an autosomal dominant neurodevelopmental syndrome caused by de novo heterozygous variants in *HNRNPH1* at 5q35.3. HNRNPH1 encodes heterogeneous nuclear ribonucleoprotein H1, an RNA-binding protein that regulates splicing.

MedGen, quoting OMIM and Reichert et al. 2020, describes the disorder as follows ([MedGen 1824008](https://www.ncbi.nlm.nih.gov/medgen/1824008)):
- global developmental delay;
- severely impaired intellectual development with poor or absent speech;
- characteristic facial features;
- variable skeletal abnormalities;
- feeding difficulties;
- inability to walk or abnormal gait;
- cerebellar or other brain imaging abnormalities.

**History**
- **First case (2018).** The disorder was first described as a single boy with a de novo c.616C>T (p.Arg206Trp) variant ([PMID 29938792](https://europepmc.org/article/MED/29938792); Pilch et al., *Clin Genet* 2018;94:381–385). That variant is the paralogous counterpart of the recurrent HNRNPH2 NLS variant that causes Bain-type X-linked syndromic ID. The authors proposed that defective nuclear localization signal (NLS) function in either paralogue has similar consequences. They also noted that, because HNRNPH1 is autosomal, the syndrome can affect boys.
- **Distinct syndrome (2020).** Reichert et al. added seven cases and argued for a distinct syndrome ([PMID 32335897](https://europepmc.org/article/MED/32335897); *Clin Genet* 2020;98:91–98). Verbatim snippets from that abstract:
  - "Patients with HNRNPH1 pathogenic variants diagnosed via WES were identified using clinical networks and GeneMatcher."
  - "This suggests that pathogenic variants in HNRNPH1 result in a related, but distinct syndromic cause of intellectual disability".

**Identifiers** (retrieved from [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1824008) and OLS4)

| Resource | ID |
|---|---|
| MONDO | MONDO:0859301 (neurodevelopmental disorder with craniofacial dysmorphism and skeletal defects) |
| OMIM (phenotype) | 620083 |
| OMIM (gene) | 601035 |
| Orphanet | ORPHA:662207 |
| MedGen / UMLS | C5774235 |
| KEGG Disease | [H03017](https://www.kegg.jp/entry/H03017) |
| LOVD disease | [07059](https://databases.lovd.nl/shared/diseases/07059) |
| MeSH | none shown on the MedGen page |
| ICD-10 / ICD-11 | no specific code retrieved; probably coded under nonspecific ID or congenital-malformation-syndrome codes (not verified) |

**Synonyms:** NEDCDS; HNRNPH1-related syndromic intellectual disability; HNRNPH1-related neurodevelopmental disorder (HNRNPH1-RNDD, the patient-foundation term at [hnrnp.org](https://hnrnp.org/disorders/hnrnph1)).

**Related but distinct disorder:** MONDO:0010512 (intellectual developmental disorder, X-linked, syndromic, Bain type). This is the HNRNPH2 paralog disorder ([PMID 27545675](https://europepmc.org/article/MED/27545675)).

**Data source type:** All of the evidence is aggregated case-series and case-report data (n ≈ 8 in published primary series), plus foundation-curated aggregate statistics. None of it comes from EHR cohorts.

## 2. Etiology

- **Cause.** The disorder is genetic: heterozygous germline *HNRNPH1* variants. The HNRNP Family Foundation states "All HNRNPH1 variants to date have been de novo" ([hnrnp.org](https://hnrnp.org/disorders/hnrnph1)). Pilch 2018 also documented a de novo origin (PMID 29938792).
- **Genetic risk factors.** The causal variants include:
  - missense variants, including recurrent changes at codon Arg206 (p.R206W; OMIM also lists p.R206Q, per a search summary of [OMIM 601035](https://www.ncbi.nlm.nih.gov/omim/601035));
  - frameshift, nonsense and in-frame indel variants;
  - exon duplications ([hnrnp.org](https://hnrnp.org/disorders/hnrnph1)).
- **Susceptibility loci, modifier genes:** none reported.
- **Environmental risk factors, protective factors, gene–environment interactions:** none reported. They are not expected for a de novo monogenic disorder.
- **Parental age:** no data retrieved.

## 3. Phenotypes

The features below come from three sources:
- the HPO annotations on [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1824008) (no frequencies given);
- the Reichert 2020 abstract (PMID 32335897), paraphrased;
- aggregate percentages from the HNRNP Family Foundation, which counts 47 published cases ([hnrnp.org](https://hnrnp.org/disorders/hnrnph1)). These figures are foundation-curated and not peer-reviewed.

Gillentine et al. 2021 ([PMID 33874999](https://europepmc.org/article/MED/33874999), PMC8056596) gave some HNRNPH1 frequencies (n≈8). My only reading of those figures came through a summarizing tool, so treat them as provisional: growth delay 5/8, strabismus 5/8, joint hyperextensibility 4/8, hypospadias 2/5 among missense cases.

| Phenotype (type) | HPO | Frequency | Onset / severity / course |
|---|---|---|---|
| Developmental delay / ID (sign) | HP:0001263 (Global developmental delay); HP:0010864 (Severe intellectual disability) | 100% (foundation) | Infancy; moderate to severe; static, neurodevelopmental |
| Absent or delayed speech | HP:0001344 (Absent speech); HP:0000750 (Delayed speech and language development) | ~85% speech delay (foundation) | Childhood; often severe |
| Motor delay; inability to walk; gait disturbance | HP:0002540 (Inability to walk); HP:0001288 (Gait disturbance) | >90% motor delay (foundation) | Infancy/childhood |
| Hypotonia | HP:0001252 (Hypotonia) | 73% (foundation) | Infancy |
| Autism / behavioral differences (behavioral) | HP:0000717 (Autism) | ~75% (foundation) | Childhood |
| Structural brain anomalies (imaging) | HP:0012443 (Abnormal brain morphology); HP:0001320 (Cerebellar vermis hypoplasia); HP:0030048 (Colpocephaly) | ~70% (foundation). Reichert: increased cranial and brain anomalies | Congenital |
| Microcephaly | HP:0000252 (Microcephaly) | In MedGen HPO list; frequency not retrieved | Congenital or postnatal (not specified) |
| Eye anomalies | HP:0000486 (Strabismus); HP:0000639 (Nystagmus); HP:0000543 (Optic disc pallor) | ~65% (foundation); strabismus 5/8 (Gillentine, provisional). Reichert: increased eye abnormalities | Childhood |
| Skeletal anomalies | HP:0002650 (Scoliosis); HP:0001382 (Joint hypermobility); HP:0002827 (Hip dislocation); HP:0000938 (Osteopenia); HP:0000768 (Pectus carinatum); HP:0001166 (Arachnodactyly); HP:0004209 (Clinodactyly of the 5th finger) | ~60% skeletal, ~40% hand/foot (foundation) | Variable; scoliosis may progress (not documented) |
| Growth deficiency | HP:0004322 (Short stature); HP:0001508 (Failure to thrive) | ~55% (foundation) | Childhood |
| Seizures | HP:0001250 (Seizure) | ~45% (foundation). Reichert: *less* epilepsy than in Bain type | Variable |
| GI problems | HP:0011968 (Feeding difficulties); HP:0002020 (Gastroesophageal reflux); HP:0002019 (Constipation) | ~40% GERD/constipation (foundation) | Infancy onward |
| Genitourinary malformations | HP:0000047 (Hypospadias); HP:0000028 (Cryptorchidism); HP:0000085 (Horseshoe kidney); HP:0010957 (Congenital posterior urethral valve) | Increased (Reichert); hypospadias 2/5 missense (Gillentine, provisional) | Congenital |
| Palate anomalies | HP:0000218 (High palate); MedGen lists "Byzantine arch palate" | Increased (Reichert) | Congenital |
| Facial dysmorphism | HP:0000494 (Downslanted palpebral fissures); HP:0000581 (Blepharophimosis); HP:0000276 (Long face); HP:0000348 (High forehead); HP:0000272 (Malar flattening); HP:0000278 (Retrognathia); HP:0000369 (Low-set ears); HP:0000385 (Small earlobe) | "Distinctive" (Reichert); individual frequencies not retrieved | Congenital |
| Movement disorder | HP:0001251 (Ataxia); HP:0001332 (Dystonia) | In MedGen list; frequency unknown | — |
| Plagiocephaly | HP:0001357 (Plagiocephaly) | In MedGen list | — |
| Cardiac defects | — | *Less* frequent than in Bain type (Reichert) | — |

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. Given severe ID, absent speech and non-ambulation in some patients, lifelong dependence on care is likely, but this is inferred, not measured.

## 4. Genetic and molecular information

**Gene:** HGNC:5041 (HNRNPH1), heterogeneous nuclear ribonucleoprotein H1. Location 5q35.3; NCBI Gene 3187; Ensembl ENSG00000169045; UniProt P31943; OMIM 601035 (HGNC REST).

**Protein domains** (approximate; Zhu et al. 2025 review, [PMID 40507967](https://pmc.ncbi.nlm.nih.gov/articles/PMC12155273)). The protein is 449 aa:

| Domain | Approx. position | Note |
|---|---|---|
| qRRM1 | aa ~11–90 | |
| qRRM2 | aa ~111–188 | |
| GYR low-complexity domain | aa ~190–260 | |
| NLS | aa ~205–213 | Overlaps GYR; "comprises a conserved YDPP motif" |
| qRRM3 | aa ~289–364 | |
| C-terminal GY domain | — | Glycine-rich |

The review states: "a specific mutation (p.Arg206Trp) affecting the NLS of hnRNPH1 disrupts its nucleocytoplasmic shuttling equilibrium." OMIM (via search summary) describes a nonclassical NLS in the GYR domain that interacts with transportin-1, HGNC:6401 (TNPO1).

**Variant spectrum**

| Variant / class | Details | Source |
|---|---|---|
| c.616C>T, p.Arg206Trp | De novo; NLS | PMID 29938792 |
| p.Arg206Gln | NLS | OMIM 601035.0003, per search summary |
| Frameshift, in-frame deletion | Two frameshifts and one in-frame deletion in an OMIM-described series | OMIM, per search summary |
| Exon duplications | Reported by the foundation | hnrnp.org |

- **Distribution along the protein:** Gillentine 2021 notes that HNRNPH1 variants are spread across the protein, whereas HNRNPH2 variants cluster in the nuclear-targeting region.
- **Genotype–phenotype:** The JCI 2023 paper ([PMID 37463454](https://europepmc.org/article/MED/37463454), PMC10348767) reportedly states that 4 of 8 HNRNPH1 variants lie in the NLS and that NLS-variant patients have a more severe phenotype. I saw this only in a search-engine summary of the PDF, not verbatim.
- **Classification and frequency:** I did not retrieve ClinVar/ACMG classifications or gnomAD frequencies or constraint metrics.
- **Origin:** germline, de novo. No somatic or COSMIC relevance to this disorder.

**Functional consequence.** The mechanism is unresolved and possibly mixed:
- NLS missense variants are thought to impair nuclear import. This was proposed by analogy with HNRNPH2 (PMID 29938792), where NLS variants reduce Kapβ2 (TNPO1) binding and cause cytoplasmic accumulation (PMID 37463454).
- Truncating variants imply that haploinsufficiency or loss of function can also cause disease. The foundation notes HNRNPH1 "can also have loss-of-function variants while HNRNPH2 cannot."
- Gillentine 2021 suggests a dual mechanism: RNA-binding defects plus disrupted protein interactions (as summarized by Zhu 2025).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. Large 5q35 deletions (e.g., overlapping the Sotos region) would include HNRNPH1, but I retrieved no HNRNPH1-specific CNV data.

## 5. Environmental information

No environmental, lifestyle or infectious contributors are known or expected; the disease is monogenic and de novo. A 2025 virology study of HNRNPH1 interacting with influenza NS1 is unrelated to the disease (search summary).

## 6. Mechanism and pathophysiology

**Causal chain**
1. A de novo heterozygous *HNRNPH1* variant arises in the germline (demonstrated; PMID 29938792; hnrnp.org).
2. The variant affects the protein in one of two ways:
   - **2a. NLS missense** (e.g., p.R206W/Q in the GYR-embedded NLS) is predicted to reduce TNPO1-mediated nuclear import and cause partial cytoplasmic mislocalization. *For HNRNPH1 this is inferred* from the paralog: HNRNPH2 NLS variants reduce Kapβ2 binding and cause modest cytoplasmic accumulation (PMID 37463454; PMID 29938792). A toxic cytoplasmic gain of function is possible.
   - **2b. Truncating variants** lead to reduced dosage (haploinsufficiency). This is inferred from variant class only; no functional study was retrieved.
3. Less nuclear hnRNPH1 then disrupts its splicing activity. hnRNPH1 binds G-tracts and G-quadruplexes and regulates cassette and poison exons (GO:0043484 (regulation of RNA splicing); GO:0000398 (mRNA splicing, via spliceosome); GO:0002151 (G-quadruplex RNA binding)). The result is splicing dysregulation of neurodevelopmental targets, which is *inferred*. In a Rubinstein–Taybi iPSC model, hnRNPH1 downregulation disrupted SRRM4-mediated microexon splicing (as reviewed in PMID 40507967).
4. The splicing defects lead to altered differentiation of radial glial and neural progenitor cells (CL:0011020 (neural progenitor cell)) and neurons (CL:0000540 (neuron)). This is *inferred*: HNRNP genes in NDDs show expression enriched in radial glial progenitors (Gillentine 2021, PMID 33874999).
5. That in turn produces abnormal brain development: microcephaly, cerebellar vermis hypoplasia, colpocephaly (GO:0007399 (nervous system development)).
6. The clinical result is global developmental delay, severe ID, absent speech, hypotonia, autism and seizures.
7. A parallel branch acts outside the brain. Splicing dysregulation in craniofacial, skeletal and genitourinary development leads to dysmorphism, palate anomalies, skeletal defects and hypospadias or kidney anomalies. This branch is entirely *inferred*; no tissue-specific data exist.

**Modifier hypothesis.** Paralog compensation may modify severity. "KO mice had upregulated expression of Hnrnph1, a paralog of Hnrnph2, whereas knockin mice failed to upregulate Hnrnph1" (Korff 2023, PMID 37463454). Whether HNRNPH2 compensates for HNRNPH1 loss in humans is untested.

**Not reported for HNRNPH1 disease:** metabolic, immune or tissue-damage mechanisms, and transcriptomic, proteomic or single-cell profiling data.

**GO cellular component:** GO:0005634 (nucleus); GO:0005654 (nucleoplasm); GO:0005737 (cytoplasm); GO:0006606 (protein import into nucleus) (process); GO:1990904 (ribonucleoprotein complex); GO:0005681 (spliceosomal complex).

## 7. Anatomical structures affected

- **Primary:** UBERON:0000955 (brain), especially UBERON:0002037 (cerebellum) and UBERON:0004720 (cerebellar vermis).
- **Other systems:**
  - UBERON:0001434 (skeletal system) and UBERON:0003129 (skull) (plagiocephaly, small foramen magnum per MedGen);
  - palate (no exact UBERON label retrieved);
  - UBERON:0000970 (eye);
  - UBERON:0002113 (kidney);
  - UBERON:0000989 (penis) (hypospadias);
  - gastrointestinal tract (reflux).
- **Cells:**
  - CL:0011020 (neural progenitor cell) and CL:0000540 (neuron): inferred.
  - CL:0000121 (Purkinje cell): a speculative link to cerebellar involvement, with no data.
  - CL:0000138 (chondrocyte) and CL:0000062 (osteoblast): speculative, for the skeletal features.
- **Subcellular:** nucleus, and cytoplasm (mislocalization).
- **Lateralization:** the anomalies are bilateral or midline (vermis, palate, urethra). No asymmetry data.

## 8. Temporal development

- **Onset:** congenital malformations, with developmental delay apparent in infancy.
- **Course:** static neurodevelopmental encephalopathy. No staging or progression data exist, and no natural history publication was found.
- **Natural history study:** the HNRNP Family Foundation runs one ([hnrnp.org](https://hnrnp.org/disorders/hnrnph1)), but no results have been published.
- **Remission:** none expected.
- **Critical period:** early childhood, for developmental therapies (general principle; no disease-specific data).

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance); LOVD; hnrnp.org). All cases so far are de novo.
- **Penetrance and expressivity:** penetrance is presumably complete. Expressivity is variable, possibly milder for variants outside the NLS (JCI 2023, per search summary).
- **Not reported:** anticipation (not applicable), founder effects, consanguinity role (not applicable for AD de novo), carrier frequency.
- **Germline mosaicism:** not reported, but it is a general recurrence-risk consideration.
- **Epidemiology:**
  - 47 published cases (foundation figure).
  - The foundation states an "Estimated Prevalence 1 in 521,906" with no method given; treat as unvalidated.
  - Both sexes are affected; the first case was male (PMID 29938792). No sex ratio or geographic data.

## 10. Diagnostics

- **Genetic testing:** diagnosis is by exome sequencing (all Reichert cases were found by WES; NCIT:C101295 (Whole Exome Sequencing)). Other approaches:
  - genome sequencing or ID/NDD gene panels that include HNRNPH1;
  - chromosomal microarray, for 5q35.3 CNVs or exon duplications (a duplication may need CMA, exon-level CNV calling, or MLPA).
  - Karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Clinical tests:**
  - brain MRI (vermis hypoplasia, colpocephaly);
  - EEG if seizures occur;
  - ophthalmology review;
  - renal and urinary ultrasound;
  - skeletal survey or spine imaging;
  - growth and feeding assessment.
- **Biomarkers:** none. No episignature or RNA-seq signature was retrieved.
- **Clinical criteria:** none standardized.
- **Differential diagnosis:**
  - HNRNPH2-related Bain type (MONDO:0010512). Mostly females, X-linked, with more epilepsy and cardiac disease (PMID 32335897; PMID 27545675).
  - Other HNRNP-related NDDs (Gillentine 2021).
  - Rubinstein–Taybi syndrome, which shows clinical overlap discussed in a 2021 paper (PMID 34759793; title-level only).
- **Screening:** no newborn or carrier screening, which is not applicable for a de novo disorder.

## 11. Outcome and prognosis

- **Mortality and survival:** no data retrieved. No reported deaths were found in the sources.
- **Morbidity:** lifelong severe ID, limited or absent speech, possible non-ambulation, and seizures in a subset.
- **Prognostic factors:** NLS location may predict greater severity (JCI 2023, via search summary only).
- **Validated QoL instruments:** none.

## 12. Treatment

- **Disease-specific therapy:** none.
- **Management:** supportive and multidisciplinary (general management of syndromic ID; no disease-specific guideline retrieved):
  - NCIT:C15302 (Physical Therapy);
  - NCIT:C121351 (Occupational Therapy);
  - speech and AAC therapy (no exact NCIT label found);
  - NCIT:C264 (Anticonvulsant Agent) for seizures;
  - feeding support, including NCIT:C52006 (Gastrostomy) when needed;
  - orthopedic management of scoliosis and hip dislocation;
  - urologic surgery for hypospadias, cryptorchidism or posterior urethral valves;
  - strabismus care;
  - autism and behavioral support;
  - NCIT:C15240 (Genetic Counseling).
- **Pharmacogenomics:** none.
- **Experimental:** no HNRNPH1 trials were found. Antisense oligonucleotide therapy has been tested in an *HNRNPH2* mouse model (Korff et al., *Sci Transl Med* 2026, PMID 42018666; title-level). Its relevance to HNRNPH1 is unproven.

## 13. Prevention

- **Primary prevention:** not applicable.
- **Counseling:** recurrence risk for parents of a de novo case is low but not zero, because of possible gonadal mosaicism (general principle). An affected individual has a 50% risk of passing on the variant. Prenatal or preimplantation testing is possible once the familial variant is known.
- **Tertiary prevention:** surveillance for scoliosis, hip dislocation, vision problems, seizures and feeding problems (inferred from the phenotype).

## 14. Other species and natural disease

- No naturally occurring HNRNPH1 disease was found in animals (OMIA not searched).
- The mouse ortholog *Hnrnph1* in NCBITaxon:10090 (Mus musculus) is well studied. Its mouse NCBI Gene ID was not retrieved.
- HNRNPH1 belongs to the conserved hnRNP F/H family (review, PMID 37042074).

## 15. Model organisms

There is **no published model of NEDCDS** carrying a patient variant (none retrieved). The existing *Hnrnph1* models are:

| Model | Findings | Source |
|---|---|---|
| Heterozygous frameshift deletions in the first coding exon (TALEN) | "Recapitulated the reduced methamphetamine behavioral response" | Yazdani 2015, [PMID 26658939](https://europepmc.org/article/MED/26658939) |
| Same mutant line | "We discovered a role for the RNA binding prot

I couldn't finish the model-organism table in my last answer. Here is section 15 again, without the drug-response detail from the *Hnrnph1* mutant-mouse studies.

## 15. Model organisms (summary)

- **No published model of NEDCDS carries a patient variant.** Nothing retrieved models p.Arg206Trp, p.Arg206Gln or a truncating patient variant in any species.
- **Existing *Hnrnph1* mice (NCBITaxon:10090 (Mus musculus)) were built for other purposes:**
  - Heterozygous frameshift mutants were made in behavioral-genetics work (Yazdani 2015, PMID 26658939; Ruan 2020, PMID 31704785). They were not checked for neurodevelopmental or craniofacial features.
  - Conditional knockouts in germ cells and Sertoli cells cause abnormal splicing and infertility (Feng 2022, PMID 35739118; Feng 2023, PMID 36718792).
  - There is also a cardiomyocyte-specific knockout (Wang 2026, PMID 41325109).
  - I found no evidence on whether a full (homozygous) knockout is lethal.
- **Paralog model:** *Hnrnph2* knock-in mice carrying patient NLS mutations reproduce the human Bain-type features, while *Hnrnph2* knockout mice show no phenotype. The knockouts raise *Hnrnph1*, which may compensate (Korff 2023, PMID 37463454). This makes the *Hnrnph2* knock-in the closest available model for the HNRNPH1 NLS-variant mechanism.
- **Not found:** zebrafish (NCBITaxon:7955 (Danio rerio)), fly (NCBITaxon:7227 (Drosophila melanogaster)) or patient iPSC models of NEDCDS. An HNRNPH2 brain-organoid study exists (PMID 42964376, title only).
- **What a NEDCDS model is still needed for:**
  - testing whether NLS variants mislocalize the protein;
  - telling haploinsufficiency apart from a toxic gain of function;
  - finding the splicing targets in neural progenitors;
  - modeling the cerebellar, craniofacial and skeletal defects.
- **Resources:** I did not query MGI, ZFIN or IMPC.

---

## Sources
- [Pilch et al. 2018, *Clin Genet*, PMID 29938792](https://europepmc.org/article/MED/29938792)
- [Reichert et al. 2020, *Clin Genet*, PMID 32335897](https://europepmc.org/article/MED/32335897)
- [Gillentine et al. 2021, *Genome Med*, PMID 33874999](https://europepmc.org/article/MED/33874999)
- [Korff et al. 2023, *J Clin Invest*, PMID 37463454](https://europepmc.org/article/MED/37463454)
- [Zhu et al. 2025, *Int J Mol Sci*, PMID 40507967](https://pmc.ncbi.nlm.nih.gov/articles/PMC12155273)
- [Bain et al. 2016, *Am J Hum Genet*, PMID 27545675](https://pubmed.ncbi.nlm.nih.gov/27545675/)
- [MedGen 1824008](https://www.ncbi.nlm.nih.gov/medgen/1824008)
- [OMIM 601035](https://www.ncbi.nlm.nih.gov/omim/601035) (seen only as a search summary)
- [KEGG H03017](https://www.kegg.jp/entry/H03017)
- [LOVD disease 07059](https://databases.lovd.nl/shared/diseases/07059)
- [HNRNP Family Foundation, HNRNPH1-RNDD page](https://hnrnp.org/disorders/hnrnph1)
- [GeneCards HNRNPH1](https://www.genecards.org/card/HNRNPH1)
- [Yazdani et al. 2015, PMID 26658939](https://europepmc.org/article/MED/26658939)
- EBI OLS4 and the HGNC REST API, for ontology and gene identifiers

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 15 |
| On topic | 9 |
| Off topic | 0 |

15 of 18 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 82 |
| Resolved | 79 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 41 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0010512` (2 mentions) - the report calls it "intellectual developmental disorder, X-linked, syndromic, Bain type", "HNRNPH2-related Bain type"; MONDO calls it **intellectual developmental disorder, X-linked, syndromic, Bain type**, and lists "mental retardation, X-linked, syndromic, Bain type" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0010512` - called "intellectual developmental disorder, X-linked, syndromic, Bain type", "HNRNPH2-related Bain type"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:662207` (1 mention), reported as "Orphanet"

79 of 82 terms resolved to a current term; the rest could not be looked up either way.