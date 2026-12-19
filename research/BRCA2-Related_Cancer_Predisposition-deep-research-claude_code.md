---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T04:18:12.242055'
end_time: '2026-12-10T04:21:58.541472'
duration_seconds: 226.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: BRCA2-Related Cancer Predisposition
  mondo_id: MONDO:0700269
  category: Mendelian
  causal_genes: BRCA2
  omim_id: not recorded
  synonyms: not recorded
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
  web_search_requests: 35
  num_turns: 41
  total_cost_usd: 1.651570835
  session_id: 3292e777-aaa1-4a18-beb1-90e133872993
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 85
  assistant_text_blocks: 4
citation_count: 36
reference_validation:
  total_references: 45
  verified: 44
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.022
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:35077220
  relevance_assessed: 44
  on_topic: 35
  unresolved_references:
  - PMC:PMC4550790
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 37
  labels_variant: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** BRCA2-Related Cancer Predisposition
- **MONDO ID:** MONDO:0700269 (if available)
- **Causal gene(s):** BRCA2
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **BRCA2-Related Cancer Predisposition** covering all of the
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

Status: core risk data and MONDO/GenCC records are in hand. Next I'm gathering mechanism, treatment, pediatric, model-organism and ontology-ID sources.

I've started a background lookup of ontology IDs in OLS. Meanwhile, I'm collecting the remaining mechanism, prevention and model-organism sources.

All 52 queries returned HTTP 200 JSON from `https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=false&rows=5&fieldList=obo_id,label`, with the query URL-encoded. Each row is the top-ranked hit as returned, which is not always an exact label match. Where the top hit is not an exact match, the label is flagged.

ONT | query | obo_id | label
---|---|---|---
hp | breast carcinoma | HP:0003002 | Breast carcinoma
hp | male breast carcinoma | not found | (numFound 0)
hp | ovarian carcinoma | HP:0025318 | Ovarian carcinoma
hp | prostate cancer | HP:0012125 | Prostate cancer
hp | pancreatic adenocarcinoma | HP:0006725 | Pancreatic adenocarcinoma
hp | melanoma | HP:0002861 | Melanoma
hp | stomach cancer | HP:0012126 | Stomach cancer
hp | autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance
hp | fallopian tube carcinoma | HP:0030394 | Fallopian tube carcinoma
hp | bilateral breast carcinoma | HP:0006625 | Multifocal breast carcinoma (not an exact match; only hit)
hp | medulloblastoma | HP:0002885 | Medulloblastoma
go | double-strand break repair via homologous recombination | GO:0000724 | double-strand break repair via homologous recombination
go | DNA repair | GO:0006281 | DNA repair
go | nucleus | GO:0005634 | nucleus
go | replication fork protection | GO:0031298 | replication fork protection complex (not exact)
go | BRCA2-MAGE-D1 complex | GO:0033593 | BRCA2-MAGE-D1 complex
go | interstrand cross-link repair | GO:0036297 | interstrand cross-link repair
cl | mammary gland epithelial cell | CL:0002327 | mammary gland epithelial cell
cl | luminal epithelial cell of mammary gland | CL:0002326 | luminal epithelial cell of mammary gland
cl | epithelial cell of fallopian tube | CL:4030006 | fallopian tube secretory epithelial cell (not exact; CL:4052018 "fallopian tube epithelial cell" is also returned)
cl | pancreatic ductal cell | CL:0002079 | pancreatic ductal cell
cl | luminal progenitor cell | CL:4033057 | luminal adaptive secretory precursor cell of mammary gland (not exact; CL:0009116 "progenitor cell of mammary luminal epithelium" is 2nd)
uberon | breast | UBERON:0000310 | breast
uberon | ovary | UBERON:0000992 | ovary
uberon | fallopian tube | UBERON:0003889 | fallopian tube
uberon | prostate gland | UBERON:0002367 | prostate gland
uberon | pancreas | UBERON:0001264 | pancreas
uberon | skin of body | UBERON:0002097 | skin of body
ncit | olaparib | NCIT:C71721 | Olaparib
ncit | talazoparib | NCIT:C95733 | Talazoparib
ncit | niraparib | NCIT:C80059 | Niraparib
ncit | rucaparib | NCIT:C137800 | Rucaparib
ncit | prophylactic mastectomy | NCIT:C94445 | Prophylactic Mastectomy (I queried only this variant, not "risk-reducing mastectomy")
ncit | salpingo-oophorectomy | NCIT:C15323 | Salpingo-Oophorectomy
ncit | platinum compound or carboplatin | NCIT:C119702 | Carbon C14-labeled Carboplatin (not a match for the query; Carboplatin is NCIT:C1282, 3rd hit)
ncit | breast MRI | NCIT:C150137 | Abbreviated Breast MRI Protocol (not exact; no exact "breast MRI" term returned)
chebi | olaparib | CHEBI:83766 | olaparib
chebi | talazoparib | CHEBI:231344 | talazoparib
chebi | carboplatin | CHEBI:31355 | carboplatin
chebi | tamoxifen | CHEBI:41774 | tamoxifen
mondo | Fanconi anemia complementation group D1 | MONDO:0011584 | Fanconi anemia complementation group D1
mondo | hereditary breast ovarian cancer syndrome | MONDO:0003582 | hereditary breast ovarian cancer syndrome
mondo | breast-ovarian cancer, familial, 2 | MONDO:0012933 | breast-ovarian cancer, familial, susceptibility to, 2
ncbitaxon | Homo sapiens | NCBITaxon:9606 | Homo sapiens
ncbitaxon | Mus musculus | NCBITaxon:10090 | Mus musculus
ncbitaxon | Canis lupus familiaris | NCBITaxon:9615 | Canis lupus familiaris
ncbitaxon | Danio rerio | NCBITaxon:7955 | Danio rerio
hgnc | BRCA2 | hgnc:1101 | BRCA2 (the API returns the lowercase "hgnc:" prefix; the HGNC ontology was available)

Notes:
- The query for "breast-ovarian cancer, familial, 2" is the same term as the HBOC search's 5th hit, MONDO:0012933.
- The ncit query for "prophylactic mastectomy (or risk-reducing mastectomy)" used only the first variant.
- The cl query "luminal progenitor cell (any mammary-specific)" was run as "luminal progenitor cell" and has no exact mammary match.
- The API returns no exact match for "bilateral breast carcinoma", "replication fork protection", "epithelial cell of fallopian tube", "luminal progenitor cell", "breast MRI", or the NCIt platinum query.

**Scope:** This report covers MONDO:0700269 (BRCA2-related cancer predisposition): the autosomal dominant cancer predisposition caused by heterozygous germline pathogenic variants in **BRCA2** (HGNC:1101; the GenCC submission URL lists `HGNC_1101`). Biallelic BRCA2 disease, Fanconi anemia complementation group D1 (MONDO:0011584), is a separate germline syndrome. It is cited here only to show where the two split. Somatic BRCA2-mutant tumors are a third category.

**How the sources were checked:** Every source was found through a web-search tool. That tool returns condensed excerpts, not full abstracts, and I couldn't query PubMed, OLS or ClinVar directly from the shell (the commands needed approval and weren't run). As a result:
- Text in quotation marks is wording from those search excerpts. Check it against the PubMed abstract before using it as a YAML `snippet`.
- Where I found no PMID, I give the DOI or PMC ID instead.
- Ontology CURIEs come from a separate OLS4 API lookup done in this session (one run through a web-fetch helper). None were recalled from memory.

---

## 1. Disease information

- **Definition (structured database, via SAIL concept library / GenCC):** MONDO:0700269 is a "hereditary cancer predisposition due to variation(s) in the BRCA2 gene" ([SAIL MONDO node](https://conceptlibrary.saildatabank.com/ontology/MONDO:0700269/)).
- **Gene–disease validity (curation):** The GenCC submission is **Definitive**, evaluated 2024-08-29, with autosomal dominant inheritance, HP:0000006 (Autosomal dominant inheritance). It states that phenotypes were "lumped" into MONDO:0700269. The earlier term MONDO:0012933 (breast-ovarian cancer, familial, susceptibility to, 2) was also curated as Definitive ([GenCC submission](https://search.thegencc.org/submissions/GENCC_000102-HGNC_1101-MONDO_0700269-HP_0000006-GENCC_100001)).
- **Lump/split call to note:** The same GenCC record says Fanconi anemia D1 (MONDO:0011584) was curated separately "due to phenotypic variability and different inheritance." This matches the KB's rule that germline syndromes stay separate (§3a). The parent concept is MONDO:0003582 (hereditary breast ovarian cancer syndrome).
- **Related identifiers:** OMIM 612555 (Breast-ovarian cancer, familial, 2). Its clinical synopsis gives a lifetime breast cancer risk of 60–85% and an ovarian cancer risk of 10–20% ([OMIM 612555](https://ncbi.nlm.nih.gov/omim/612555)). MedGen: [382625](https://ncbi.nlm.nih.gov/medgen/382625). I did not retrieve Orphanet, ICD-10/11 or MeSH identifiers for this specific gene-level entity.
- **Synonyms (from the GeneReviews and OMIM titles):** BRCA2-associated hereditary breast and ovarian cancer; HBOC due to BRCA2; familial breast-ovarian cancer 2. The authoritative clinical review is GeneReviews *BRCA1- and BRCA2-Associated HBOC*, PMID 20301425 (Petrucelli, Daly, Pal; last revised 2025-03-20 per the NCBI page) ([NBK1247](https://www.ncbi.nlm.nih.gov/books/NBK1247/)).
- **Source type:** All of this is aggregated, disease-level evidence (consortium cohorts, registries, curation). None of it comes from individual EHRs.
- **Gene discovery:** Wooster et al., *Nature* 1995, PMID 8524414, reported "six different germline mutations in breast cancer families that are likely to be due to BRCA2" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/8524414/)).

## 2. Etiology

**Cause:** Heterozygous germline loss-of-function variants in BRCA2. GeneReviews (PMID 20301425) describes autosomal dominant inheritance with incomplete penetrance.

**Genetic risk modifiers**
- **Family history (CIMBA prospective cohort; Kuchenbaecker et al., *JAMA* 2017, DOI 10.1001/jama.2017.7112; PMID not retrieved):** Breast cancer risk rose with the number of affected first- and second-degree relatives. Ovarian cancer risk did not vary by family history ([JAMA](https://jamanetwork.com/journals/jama/article-abstract/2632503)).
- **Variant position (Rebbeck et al., *JAMA* 2015, PMC4537700; PMID 25849179 per the [Weill Cornell VIVO record](https://vivo.weill.cornell.edu/display/pubid25849179)):** CIMBA studied 11,900 BRCA2 carriers. They found BRCA2 breast cancer cluster regions, the strongest being BCCR2 at c.7394–c.8904 (ratio of breast-to-ovarian hazard ratios 2.31; 95% CI 1.69–3.16), plus ovarian cancer cluster regions ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4537700)).
- **Polygenic scores (UK Biobank; Prassas et al., *Cancer Med* 2025, PMID 40462315):** The study identified 1,629 carriers among 453,541 participants (0.36%). Cancer-specific polygenic scores were associated with risk in carriers. However, the polygenic effect was weaker in carriers than in non-carriers for female breast and prostate cancer (BRCA2 × polygenic score interaction HR < 0.83) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/40462315/)).
- **Protective genetic factors:** None specific to BRCA2 were retrieved.

**Environmental and lifestyle risk factors:** None specific to BRCA2 carriers were retrieved in this session. This is a gap, not evidence that such factors don't exist.

**Gene–environment interaction:** Not retrieved.

## 3. Phenotypes (adult-onset cancer predisposition)

Absolute risks below are cumulative to age 80. Sources: Kuchenbaecker 2017 (prospective cohort, 3,820 female BRCA2 carriers) and Li et al., *J Clin Oncol* 2022, PMID 35077220 (CIMBA, 2,157 BRCA2 families, 22 cancer types).

| Phenotype | HPO term | Risk / frequency | Source |
|---|---|---|---|
| Female breast cancer | HP:0003002 (Breast carcinoma) | 69% | Kuchenbaecker 2017 |
| Contralateral breast cancer | — (the HPO search returned only HP:0006625 Multifocal breast carcinoma, which is not equivalent, so I am not using it) | 26% within 20 years of a first breast cancer | Kuchenbaecker 2017 |
| Ovarian cancer | HP:0025318 (Ovarian carcinoma) | 17% | Kuchenbaecker 2017 |
| Fallopian tube carcinoma | HP:0030394 (Fallopian tube carcinoma) | Frequency not retrieved | — |
| Male breast cancer | No HPO term found ("male breast carcinoma" returned no hits) | RR 44.0 | Li 2022 |
| Prostate cancer | HP:0012125 (Prostate cancer) | RR 2.22; about 27% absolute risk to age 80 | Li 2022 |
| Pancreatic cancer | HP:0006725 (Pancreatic adenocarcinoma) | RR 3.34; about 2.5% to age 80 | Li 2022 |
| Stomach cancer | HP:0012126 (Stomach cancer) | RR 3.69 | Li 2022 |
| Melanoma | HP:0002861 (Melanoma) | GeneReviews lists it among cancers "mainly with BRCA2"; Li 2022 did not confirm the association | PMID 20301425; PMID 35077220 |

- **Li 2022's conclusion:** BRCA1/2 variants "were not associated with the other previously suggested cancers" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/35077220/)).
- **UK Biobank exception (Prassas 2025):** This study also found raised risks for lung, oral, small intestine, larynx, liver and mesothelioma cancers (HR > 2.37). That conflicts with Li 2022, and the conflict should be shown in the KB rather than resolved here.
- **Tumor phenotype (Mavaddat et al., *CEBP* 2012, PMID 22144499):** BRCA2-associated breast cancers are usually ER-positive (OR 9.4; 95% CI 7.0–12.6). They are more often lobular than BRCA1-associated tumors. The proportion of ER-negative tumors *rises* with age at diagnosis in BRCA2 carriers ([PubMed](https://pubmed.ncbi.nlm.nih.gov/22144499/)).
- **Onset:** Adult. In an excerpt from a review I didn't fully identify, ovarian cancer risk in BRCA2 carriers is "almost null until 30 years" and stays low to 40 ([PMC4199582 search result](https://pmc.ncbi.nlm.nih.gov/articles/PMC4199582)). This is a lead to verify.
- **Quality of life:** Not retrieved, apart from OlympiA's statement that olaparib had limited effect on quality of life (see §12).

**Pediatric framing (heterozygotes)**
- **Meta-analysis (Kratz? — authors not verified; *JNCI* 2022, PMID 35980168):** Across 11 studies of 3,975 children and adolescents with cancer, heterozygous BRCA1/2 pathogenic variants were enriched in cases (26 variants in cases vs 63 among 27,501 controls; OR 2.78). The authors interpret this as a childhood cancer contribution with low penetrance ([PubMed](https://pubmed.ncbi.nlm.nih.gov/35980168/)).
- **Pediatric sequencing cohort (Zhang et al., *NEJM* 2015, PMID 26580448):** 8.5% of 1,120 children with cancer carried germline predisposition variants. The BRCA2 counts come from secondary press reporting only and are not verified here ([PubMed](https://pubmed.ncbi.nlm.nih.gov/26580448/)).
- **Medulloblastoma, HP:0002885 (Medulloblastoma):** The excess risk from a single heterozygous BRCA2 variant "appears low" (exome study of 160 survivors, *Front Oncol* 2024; PMID not retrieved). There is one case report of a heterozygous c.5946delT carrier with disseminated medulloblastoma and no Fanconi anemia ([PMC4550790](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4550790/)). Treat this as case-level evidence only.

**Biallelic BRCA2 (FA-D1, MONDO:0011584) — a separate entity, listed for the split only**
- **Biallelic discovery:** Howlett et al., *Science* 2002;297:606–9 (PMID not retrieved) found biallelic BRCA2 mutations in FA-B and FA-D1 cell lines ([PMC11524104 commentary](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11524104/)).
- **Cancer burden:** The cumulative probability of any malignancy is about 97%, reached by about age 5.2 years ([PMC2597904](https://pmc.ncbi.nlm.nih.gov/articles/PMC2597904)) or by age 7 in Alter's 2014 review ([PMC4254647](https://pmc.ncbi.nlm.nih.gov/articles/PMC4254647)). The tumors are AML, medulloblastoma, Wilms tumor and neuroblastoma.
- **Medulloblastoma cohort:** An international biallelic-BRCA2 medulloblastoma cohort is PMID 38685107.

## 4. Genetic and molecular information

- **Gene:** BRCA2, HGNC:1101, on chromosome 13 (per the review excerpt in PMC4382744). It is the FANCD1 gene.
- **Variant classes:** Mostly truncating variants (frameshift, nonsense, canonical splice), plus large rearrangements and functionally established missense variants.
- **Variant classification standard:** ClinGen ENIGMA BRCA1/BRCA2 VCEP gene-specific ACMG/AMP criteria (Parsons et al., *AJHG* 2024, PMID 39142283). The panel calibrated evidence strengths and judged 13 baseline ACMG codes as not applicable or overlapping ([PubMed](https://pubmed.ncbi.nlm.nih.gov/39142283/)).
- **Founder alleles:**
  - **c.5946delT (6174delT), Ashkenazi Jewish:** Carrier frequency 1.52% in about 3,085 individuals (PMID 8841191, [PubMed](https://pubmed.ncbi.nlm.nih.gov/8841191/)).
  - **c.771_775del (999del5), Iceland:** Population frequency about 0.6%. It accounts for 7.7% of unselected Icelandic female breast cancer, and 24% of cases diagnosed at 40 or younger. These figures come from a PMC review excerpt ([PMC139426](https://pmc.ncbi.nlm.nih.gov/articles/PMC139426)).
  - **Orkney/Shetland:** A BRCA2 founder variant has a carrier frequency of 0.4%, about 130-fold higher than in UK Biobank ([PMC11607322](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11607322/)).
- **Germline vs somatic:** This entry is germline-origin. Somatic BRCA2 alterations in sporadic tumors belong to separate tumor entities.
- **Functional consequence:** Loss of function. Tumors typically lose the remaining wild-type allele; this is shown directly in the mouse model (Jonkers 2001, see §15).
- **Modifiers:** Polygenic scores (PMID 40462315). I did not retrieve individual modifier-gene data.
- **Epigenetics and chromosomal abnormalities:** No BRCA2-specific data retrieved. Constitutional epimutation of BRCA2 is not described in the sources I retrieved.

## 5. Environmental information

Nothing BRCA2-specific was retrieved for toxins, lifestyle factors or infection. No infectious agents are involved.

## 6. Mechanism and pathophysiology

**Causal chain** (evidence type in brackets)

1. A heterozygous germline BRCA2 loss-of-function variant is present in every cell [human genetics; PMID 8524414].
2. → Somatic loss of the wild-type allele in a target epithelial cell **leads to** complete BRCA2 deficiency [mouse: in Jonkers 2001, PMID 11694875, a heterozygous Brca2 allele delayed tumor onset and the wild-type allele was lost in a subset of tumors; in humans this is inferred here and not retrieved].
3. → Losing BRCA2's mediator function, which is to load RAD51 onto single-stranded DNA through the eight BRC repeats and displace RPA, **results in** defective homologous recombination repair of double-strand breaks [biochemical and cellular; review PMID 25833843; mouse PMID: not retrieved, DOI 10.1038/386804a0 (Sharan 1997)]. PALB2 is needed for BRCA2 to localise in the nucleus and at damage sites [in vitro; Xia 2006, DOI 10.1016/j.molcel.2006.05.022].
   - **Branch 3b:** Separately from homologous recombination, BRCA2 stabilises RAD51 filaments at stalled replication forks. Without it, MRE11 degrades nascent DNA strands. The authors conclude BRCA2 "prevents rather than repairs nucleolytic lesions at stalled replication forks" [in vitro; Schlacher 2011, PMC3261725].
4. → Error-prone repair **leads to** genomic instability. Cell-cycle checkpoint and apoptotic responses normally limit this. In the model, p53 loss is required to tolerate it, and the authors say "disruption of the p53 pathway is pivotal" [mouse; PMID 11694875].
5. → Accumulating mutations and copy-number changes in breast, ovarian/tubal, prostate and pancreatic epithelium **result in** carcinoma. Why these tissues are favoured is not explained by the sources retrieved; any explanation would be inference.
6. → **Therapeutic consequence of the same lesion:** homologous-recombination-deficient tumor cells are hypersensitive to PARP inhibition (synthetic lethality) [in vitro; Farmer 2005, DOI 10.1038/nature03445]. The same deficiency underlies platinum sensitivity, which is inferred here from the Edwards and Sakai resistance data.
7. → Secondary mutations that restore the BRCA2 reading frame (for example, intragenic deletion removing c.5946delT) **lead to** resistance to PARP inhibitors and platinum [in vitro plus human tumors; Edwards 2008, DOI 10.1038/nature06548].

**Ontology terms**
- GO: GO:0000724 (double-strand break repair via homologous recombination), GO:0006281 (DNA repair), GO:0036297 (interstrand cross-link repair, most relevant to FA-D1), GO:0005634 (nucleus). The OLS search for "replication fork protection" returned only GO:0031298 (replication fork protection complex), which is a cellular component, so I don't propose it as the process term.
- CL: CL:0002326 (luminal epithelial cell of mammary gland), CL:0002327 (mammary gland epithelial cell), CL:4030006 (fallopian tube secretory epithelial cell), CL:0002079 (pancreatic ductal cell). The cell of origin is inferred from tumor site; it was not established in the sources retrieved.
- **Omics, single-cell, DepMap:** Not retrieved. The medulloblastoma study noted germline BRCA2 and PALB2 variants together with homologous-recombination-deficiency mutational signatures ([PMC5984248 search excerpt](https://pmc.ncbi.nlm.nih.gov/articles/5984248)).

## 7. Anatomical structures affected

- **UBERON:** UBERON:0000310 (breast), UBERON:0000992 (ovary), UBERON:0003889 (fallopian tube), UBERON:0002367 (prostate gland), UBERON:0001264 (pancreas), UBERON:0002097 (skin of body, for melanoma).
- **Subcellular:** GO:0005634 (nucleus). GO:0033593 (BRCA2-MAGE-D1 complex) also exists, but I retrieved no disease relevance for it.
- **Laterality:** Breast cancer can be bilateral (contralateral risk 26% at 20 years; Kuchenbaecker 2017).

## 8. Temporal development

- **Onset:** Adult. Breast surveillance starts at 25 years (see §13), and ovarian risk is low before 40.
- **Course:** Lifelong risk that rises with age. Progression depends on each individual cancer.
- **Pediatric relevance of the heterozygous state:** Childhood cancer risk is small (OR 2.78; PMID 35980168). This contrasts with FA-D1, where cancer typically appears before about 5–7 years.
- **Critical windows:** Timing of risk-reducing salpingo-oophorectomy (40–45 per NCCN-derived summaries) and the age at which predictive testing is offered (see §10).

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Penetrance is incomplete and age-dependent (PMID 20301425).
- **Carrier frequency:**
  - UK Biobank: 0.36% (PMID 40462315).
  - US health-system exome screening of 50,726 adults (Manickam et al., PMID 30646163): 0.5% carried a BRCA1/2 variant, and 64.4% of those were BRCA2. That gives about 0.34% for BRCA2 — my own arithmetic, not a figure stated in the paper ([PubMed](https://pubmed.ncbi.nlm.nih.gov/30646163/)). The same study is the source of the finding, reported in the search excerpt, that many carriers lacked prior clinical ascertainment; I did not verify that point.
- **Founder effects:** Ashkenazi Jewish, Icelandic and Orkney/Shetland populations (§4).
- **Sex:** Both sexes carry the variant. Male risks are mainly prostate cancer, male breast cancer and pancreatic cancer.
- **Not retrieved:** Anticipation (not expected for this disease; no source found), de novo or mosaic rates, and consanguinity, beyond the FA-D1 context.

## 10. Diagnostics

- **Testing criteria (GeneReviews):** Breast cancer at or before 50, ovarian cancer, multiple primary breast cancers, male breast cancer and similar histories (PMID 20301425).
- **Method:** Germline multigene panel or single-gene sequencing with deletion/duplication analysis. Classify variants with the ENIGMA VCEP specifications (PMID 39142283). Targeted founder-variant testing is used in Ashkenazi Jewish individuals ([PMC search excerpt](https://pmc.ncbi.nlm.nih.gov/articles/PMC1712434)).
- **Tumor-first detection:** Somatic tumor sequencing can find BRCA2 variants; confirming germline status needs germline testing. The PROfound and POLO trial enrolment criteria reflect this (§12).
- **Testing minors:** Virtually all professional societies recommend against predictive BRCA1/2 testing under 18 ([PMC4199582 excerpt](https://pmc.ncbi.nlm.nih.gov/articles/PMC4199582); [NSGC position statement](https://www.nsgc.org/Advocacy/Position-Statements/Product-Details/genetic-testing-of-minors-for-adult-onset-conditions)).
  - **Pediatric caveat:** This does not apply to a child with suspected FA, or to a child with a cancer and a biallelic presentation. In those cases BRCA2 testing is diagnostic, not predictive.
- **Differential diagnosis:** BRCA1-related predisposition and other HBOC genes (PALB2 and others). I retrieved no source for a formal differential list.

## 11. Outcome and prognosis

- **Ovarian cancer survival (Bolton et al., *JAMA* 2012, PMID 22274685):** Pooled data from 26 studies give 5-year overall survival of 52% for BRCA2 carriers, 44% for BRCA1 carriers and 36% for non-carriers. The adjusted HR for BRCA2 was 0.49 after accounting for stage, grade, histology and age ([PubMed](https://pubmed.ncbi.nlm.nih.gov/22274685/)).
- **Prostate cancer (Castro et al., *JCO* 2013, PMID 23569316):** BRCA mutations "confer a more aggressive PCa phenotype with a higher probability of nodal involvement and distant metastasis" and poorer survival. Carriers more often had Gleason ≥ 8 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/23569316/)). Germline DNA-repair variants are also enriched in metastatic prostate cancer (Pritchard, *NEJM* 2016, PMID 27433846 — title only retrieved).
- **Contralateral breast cancer:** 26% at 20 years (Kuchenbaecker 2017).

## 12. Treatment

**PARP inhibitors** — NCIT:C71721 (Olaparib); CHEBI:83766 (olaparib). Also NCIT:C95733 (Talazoparib), CHEBI:231344 (talazoparib), NCIT:C80059 (Niraparib), NCIT:C137800 (Rucaparib).

| Setting | Trial | Key result | Citation |
|---|---|---|---|
| Ovarian, first-line maintenance | SOLO1 (NCT01844986) | About 70% lower risk of progression or death; PFS HR 0.30 (95% CI 0.23–0.41) | Moore 2018, PMID 30345884; HR from PMID 32749942 |
| Early breast cancer, adjuvant (high risk, HER2−) | OlympiA (n = 1,836) | Longer invasive and distant disease-free survival; overall survival benefit reported in Geyer 2022 | Tutt 2021, PMID 34081848 (from a bibliographic record, not PubMed directly) |
| Metastatic pancreatic cancer, maintenance after platinum | POLO (NCT02184195) | Median PFS 7.4 vs 3.8 months; germline BRCA prevalence 7.5% among those screened; FDA approval 2019-12-27 | Golan 2019, DOI 10.1056/NEJMoa1903387 (PMID not retrieved); final OS PMID 35834777 |
| Metastatic castration-resistant prostate cancer | PROfound | Longer PFS in the BRCA1/BRCA2/ATM cohort | de Bono 2020, PMID 32343890 |

- **Platinum:** NCIT:C1282 (Carboplatin); CHEBI:31355 (carboplatin). Platinum sensitivity is mechanistically linked to homologous recombination deficiency, and reversion mutations cause resistance (Edwards 2008). I didn't retrieve BRCA2-specific response-rate trials.
- **Resistance:** BRCA2 reversion mutations (DOI 10.1038/nature06548).
- **Gene, cell and RNA therapy:** None applicable or retrieved.
- **Pharmacogenomics (CPIC):** Not applicable; nothing retrieved.

## 13. Prevention

**Risk-reducing surgery (Domchek et al., *JAMA* 2010, PMID 20810374)** — NCIT:C94445 (Prophylactic Mastectomy), NCIT:C15323 (Salpingo-Oophorectomy)
- No breast cancers occurred in 247 women after mastectomy, compared with 98 in 1,372 women who did not have it.
- Salpingo-oophorectomy was associated with lower ovarian cancer risk and lower all-cause mortality ([PubMed](https://pubmed.ncbi.nlm.nih.gov/20810374/)).

**Surveillance (NCCN-derived; I did not retrieve the guideline itself)**
- Annual breast MRI from 25 to 75 years ([FORCE](https://facingourrisk.org/info/hereditary-cancer-and-genetic-testing/hereditary-cancer-genes-and-risk/genes-by-name/brca2/risk-management); [BC Cancer](https://www.bccancer.bc.ca/coping-and-support-site/Documents/Hereditary%20Cancer%20Program/BRCA2.pdf)).
- Salpingo-oophorectomy at 40–45 years, or earlier depending on family history.
- Check these against the current NCCN Genetic/Familial High-Risk Assessment guideline before entering them.

**Chemoprevention:** Tamoxifen is CHEBI:41774 (tamoxifen), but I retrieved no BRCA2-specific efficacy data.

**Counseling and cascade testing**
- Cascade testing of adult relatives.
- Testing minors is deferred (§10).
- I retrieved no data on preimplantation genetic testing.

## 14. Other species

- **Dog, *Canis lupus familiaris*, NCBITaxon:9615:** Association rests on canine BRCA2 SNP and missense data in mammary tumors (e.g., T1425P and K1435R in BRC3). The breed-specific link is in the English Springer Spaniel. No definitively deleterious germline variant has been established ([Thumser-Henner 2020, PMC6995156](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6995156/); [PMC3470543](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3470543/)). I did not retrieve OMIA or VBO identifiers. Orthologue NCBI Gene IDs were not retrieved.

## 15. Model organisms

- **Mouse, *Mus musculus*, NCBITaxon:10090:**
  - Germline Brca2-null embryos die. Brca2 interacts with Rad51 and its loss causes radiation hypersensitivity (Sharan 1997, DOI 10.1038/386804a0). Some hypomorphic homozygotes survive (Connor 1997).
  - Conditional Brca2 + Trp53 deletion in epithelium (Jonkers 2001, PMID 11694875): Brca2 loss alone produced no tumors. Combined loss produced frequent mammary and skin tumors. This recapitulates the second-hit requirement; it does not model ovarian, prostate or pancreatic cancer.
- **Zebrafish, *Danio rerio*, NCBITaxon:7955:**
  - brca2 Q658X homozygotes fail to develop ovaries, become infertile males and develop testicular neoplasia; tp53 loss rescues ovarian development (Shive 2010, PNAS, [PMC2984219](https://pmc.ncbi.nlm.nih.gov/articles/PMC2984219); ZFIN ZDB-PUB-101027-46).
  - An insertional allele behaves similarly (Rodríguez-Marí 2011, PMID 21483806).
  - Limitation: these models reflect gametogenesis and the biallelic state, not heterozygous adult carcinoma risk.
- **Cell models:** BRCA2-deficient VC-8 cells and BRCA2 siRNA in MCF-7 and MDA-MB-231 cells (Farmer 2005). Capan-1 cells are commonly cited in the PARP-resistance literature, but I did not retrieve that here.

---

### Gaps and weaker evidence

- **PMIDs not found** (cite by DOI): Kuchenbaecker 2017, Howlett 2002, Sharan 1997, Farmer 2005, Golan 2019, Xia 2006, Edwards 2008.
- **Not retrieved at all:** Orphanet, ICD and MeSH codes; environmental modifiers; quality-of-life instruments; omics and DepMap data; the NCCN guideline text.
- **Unresolved conflict:** Li 2022 and Prassas 2025 disagree on non-core cancers. Keep both.
- **Weak pediatric evidence:** Heterozygous-carrier medulloblastoma evidence is case-level only.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 44 |
| On topic | 35 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC4550790` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35077220` *(abstract only)*: "were not associated with the other previously suggested cancers"
  - closest text in source: "CONCLUSION: In addition to female breast and ovarian cancers, BRCA1 and BRCA2 PVs are associated with increased risks of male breast, pancreatic, stomach, and prostate (only BRCA2 PVs) cancers, but not with the risks of other previously suggested cancers"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 39 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0036297` (2 mentions) - the report calls it "interstrand cross-link repair, most relevant to FA-D1"; GO calls it **interstrand cross-link repair**
- `UBERON:0002097` (2 mentions) - the report calls it "skin of body, for melanoma"; UBERON calls it **skin of body**

50 of 51 terms resolved to a current term; the rest could not be looked up either way.