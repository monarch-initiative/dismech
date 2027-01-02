---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-30T19:49:00.746284'
end_time: '2026-12-30T19:53:36.074801'
duration_seconds: 275.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Inflammatory Poikiloderma With Hair Abnormalities And Acral Keratoses
  mondo_id: MONDO:0859355
  category: Mendelian
  causal_genes: LTV1
  omim_id: OMIM:620199
  synonyms: LIPHAK syndrome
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
  web_search_requests: 6
  num_turns: 10
  total_cost_usd: 0.95983102
  session_id: 69b950bc-ade7-459a-8bbb-633cf78b0cb4
  stop_reason: end_turn
  tool_calls: 11
  retrieval_calls: 11
  assistant_text_blocks: 4
citation_count: 17
reference_validation:
  total_references: 5
  verified: 5
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC10369890
  relevance_assessed: 5
  on_topic: 3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 4
  not_configured_terms:
  - OMIM:620199
  - DOID:0070510
  - NC_000006.11:144
  - MGI:2447810
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Inflammatory Poikiloderma With Hair Abnormalities And Acral Keratoses
- **MONDO ID:** MONDO:0859355 (if available)
- **Causal gene(s):** LTV1
- **OMIM:** OMIM:620199
- **Synonyms:** LIPHAK syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Inflammatory Poikiloderma With Hair Abnormalities And Acral Keratoses** covering all of the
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

I'll research this rare disease. Let me load the search tool and begin retrieving sources.

Let me retrieve the primary source (full text) and key database entries in parallel.

I have strong primary-source coverage. Let me gather remaining ontology/identifier details and mechanism references.

I now have enough from primary and database sources to write the report. A note on ontology IDs: I report only CURIEs I actually retrieved this session (MONDO, OMIM, HGNC, DOID, MedGen); for HPO/GO/CL/UBERON/CHEBI/NCIT I give term labels as suggestions but do not fabricate numeric IDs I did not look up.

---

# Research Report: Inflammatory Poikiloderma With Hair Abnormalities And Acral Keratoses (LIPHAK / IPHAK)

**Interpretation note:** This report concerns the autosomal recessive dermatological disorder caused by biallelic variants in **LTV1** (LTV1 ribosome biogenesis factor), corresponding to MONDO:0859355, OMIM:620199, DOID:0070510, and MedGen C5774293 — not any other similarly named poikiloderma syndrome. The causal gene is **LTV1** (HGNC:21173). Essentially the entire clinical and molecular knowledge base for this condition derives from a single primary report: Han et al., *Human Molecular Genetics* 2022 (PMID: 34999892; DOI: 10.1093/hmg/ddab368; PMCID: PMC9239743), which described four affected individuals from two UK families. Readers should treat all epidemiologic, prognostic, and treatment statements as provisional given the extreme rarity (n=4 reported patients).

---

## 1. Disease Information

**Overview.** Inflammatory Poikiloderma With Hair Abnormalities And Acral Keratoses (abbreviated IPHAK; also "LIPHAK" for LTV1-associated IPHAK) is a very rare, recently delineated autosomal recessive genodermatosis. It is characterized by mottled hyper- and hypopigmentation of the skin (a poikiloderma-like dyschromatosis), sparse scalp hair and eyelashes, sparse or absent eyebrows, and palmoplantar (acral) keratoses. It was first defined molecularly in 2022 when biallelic variants in *LTV1* (a ribosome biogenesis factor gene) were identified via the UK 100,000 Genomes Project ([Han et al. 2022, Hum Mol Genet; PMCID PMC9239743](https://pmc.ncbi.nlm.nih.gov/articles/PMC9239743); [academic.oup.com/hmg](https://academic.oup.com/hmg/article/31/12/1970/6498461)).

**Key identifiers:**
- **MONDO:** MONDO:0859355 (inflammatory poikiloderma with hair abnormalities and acral keratoses), classified under MONDO:0016382 (hereditary poikiloderma) ([PomBase/MONDO](https://www.pombase.org/term/MONDO:0859355))
- **OMIM:** 620199 ([multiple DB corroboration](https://www.malacards.org/card/inflammatory_poikiloderma_with_hair_abnormalities_and_acral_keratoses))
- **Disease Ontology:** DOID:0070510 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0070510); [informatics.jax.org](https://www.informatics.jax.org/disease/DOID:0070510))
- **MedGen:** C5774293 ([NCBI GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C5774293))
- **KEGG DISEASE:** H02713 ([kegg.jp](https://www.kegg.jp/entry/H02713))
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No dedicated Orphanet, ICD, or MeSH identifier was retrieved; the condition appears too new/rare to have been assigned these. **(Not available / not confirmed.)**

**Synonyms:** LIPHAK syndrome; IPHAK; LTV1-associated inflammatory poikiloderma with hair abnormalities and acral keratoses. The original authors note the phenotype "does not entirely fit the term 'poikiloderma'" and proposed the descriptor "reticulate poikilodermatous dyschromatosis" (Han et al. 2022, Discussion).

**Data source type:** Information is derived from aggregated disease-level resources (OMIM, MONDO, DOID, KEGG, MalaCards) that in turn summarize **individual-patient data** from one deep-phenotyped case series of four patients (Han et al. 2022). This is not EHR-aggregated or registry-aggregated data.

---

## 2. Etiology

**Primary cause — genetic.** The disease is caused by **biallelic (homozygous) pathogenic variants in LTV1**. All four reported patients were homozygous for the same variant, NM_032860.5:c.503A>G, p.(Asn168Ser), shared on a common haplotype (a ~652 kb region of homozygosity on chromosome 6 containing *LTV1*, haploidentical across both families, implying a common ancestor) ([Han et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9239743)). No environmental, infectious, or other mechanistic cause is implicated in disease *occurrence*; it is a monogenic Mendelian disorder.

**Genetic risk factors.** The sole established causal genetic factor is biallelic *LTV1* loss-of-function (via aberrant splicing — see §4). No susceptibility loci or modifier genes have been identified (n too small). ClinVar classifies the c.503A>G variant as pathogenic ([Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/565/gene/LTV1/)).

**Environmental / lifestyle risk factors.** None established as causal. **Sun/UV exposure acts as a phenotype aggravator, not a cause:** affected individuals develop erythema within ~2 hours of sun exposure, and sun makes pigmentary changes more obvious; patients therefore avoid sun (Han et al. 2022). Consanguinity is a strong contextual factor — Family 1's parents were first cousins (Pakistani origin), consistent with recessive inheritance.

**Protective factors.** No genetic or environmental protective factors identified. Sun avoidance is protective against phenotype exacerbation (inferred, not formally studied).

**Gene–environment interactions.** The only suggested interaction is between the *LTV1* translational/ribosomal defect and cellular oxidative/UV stress: the authors speculate the skin phenotype may reflect a mild translational defect becoming manifest in cells "under more oxidative stress such as skin cells" (Han et al. 2022, Discussion) — inferred, not demonstrated.

---

## 3. Phenotypes

All phenotype data derive from the four patients in Han et al. 2022 (3 sisters in Family 1, Pakistani origin; 1 individual in Family 2, Indian/Gujarati origin). Suggested HPO term *labels* are given; numeric HP: IDs were not independently retrieved and are therefore not asserted.

| Phenotype | Type | Onset | Course | Frequency (of 4) | Suggested HPO label |
|---|---|---|---|---|---|
| Mottled hyper- and hypopigmentation (reticulate dyschromatosis) | Clinical sign / physical | Childhood (acral onset at 6 mo in Patient 4; noted 2–10 yr in Family 1) | Progresses then **fades in adulthood** | 4/4 | "Reticulate skin pigmentation" / "Hyperpigmentation" / "Hypopigmentation" |
| Poikiloderma-like / livedoid reticulate erythema | Clinical sign | Early childhood | Prominent early, limited telangiectasia/atrophy | ≥2/4 (Patient 1, Patient 4) | "Poikiloderma" |
| Palmoplantar / acral keratoses (punctate plantar keratoses, acral keratoderma) | Physical manifestation | Childhood, persists | Persistent into adulthood | 4/4 | "Palmoplantar keratoderma" / "Punctate palmoplantar keratoderma" |
| Absent or sparse eyebrows (esp. lateral) | Physical | Childhood | Persistent (tattooed cosmetically in Family 1) | 4/4 | "Absent eyebrow" / "Sparse eyebrow" |
| Sparse eyelashes | Physical | Childhood | Persistent | ≥2/4 | "Sparse eyelashes" |
| Sparse scalp hair (normal texture) / patchy thinning | Physical | Childhood | Persistent | Variable (3/4; Patient 2 scalp "normal") | "Sparse scalp hair" |
| Dry skin | Physical | — | Persistent (Patient 4) | ≥1/4 | "Dry skin" |
| Embryonal nuclear cataracts (asymptomatic) | Clinical sign (ophthalmic) | Congenital/childhood | Asymptomatic | 2/4 (Patients 1 & 2; Patient 3 eyes normal) | "Cataract" / "Embryonal cataract" |
| Photosensitivity (erythema within ~2 h sun) | Symptom | Childhood | Persistent | reported in Family 1 | "Cutaneous photosensitivity" |

**Severity:** Overall mild-to-moderate; no systemic compromise. **Progression:** Characteristic feature is that pigmentary changes **fade with age** (most marked persistence in Patient 1), while acral keratoses and eyebrow loss persist. **Notably absent:** no hematologic abnormality, no immunodeficiency, no malignancy, normal growth/development/general health in all four; no reported dental or nail abnormalities in the text (Han et al. 2022).

**Quality-of-life impact:** Not formally measured (no EQ-5D/SF-36/PROMIS data). Impact appears predominantly **cosmetic** (eyebrow loss managed with cosmetic tattoos; pigmentary mottling; sun avoidance behavior). **(Formal QoL data not available.)**

---

## 4. Genetic / Molecular Information

**Causal gene:** **LTV1** — "LTV1 ribosome biogenesis factor" (HGNC:21173; HGNC:21173 label *LTV1 ribosome biogenesis factor*). NCBI Gene ID 84946; Ensembl ENSG00000135521; alias C6orf93. Located at **chromosome 6q24.2**; GRCh38 chr6:143,843,338–143,863,812 (forward strand); GRCh37 NC_000006.11:144,164,475–144,184,949 ([Ensembl ENSG00000135521](https://www.ensembl.org/id/ENSG00000135521); [NCBI Gene 84946](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/gene/84946); [Atlas of Genetics](https://atlasgeneticsoncology.org/gene/68697/)).

**Pathogenic variant (the only one reported):**
- **cDNA:** c.503A>G (transcript NM_032860.5 as cited in Han et al. 2022; note: current RefSeq records surfaced NM_001329953 as a human transcript and did **not** confirm NM_032860, so the accession version should be verified against NCBI Gene 84946 — the paper itself also inconsistently cites NM_032860.3 in one place)
- **Protein (predicted at nucleotide level):** p.(Asn168Ser) — but this is **not the operative consequence**
- **Actual functional consequence:** the A>G change **creates a new (de novo) donor splice site** in exon 5, causing exon 5 to splice prematurely into exon 6, truncating ~37 bp from the 3′ end of exon 5 and producing a frameshift with premature stop: **p.(Asn168ArgfsTer47)** (Han et al. 2022)
- **Variant type/class:** Splice-altering missense-at-DNA-level → effectively a **splice-site/frameshift loss-of-function** variant
- **Classification:** Pathogenic (ClinVar) ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/565/gene/LTV1/))
- **Zygosity / origin:** Germline, homozygous in all 4 patients; heterozygous in all parents. No somatic involvement.
- **Allele frequency:** Extremely rare — present **once, heterozygous, in a European-ancestry individual** among 251,344 gnomAD alleles (of which 30,614 South Asian); reported AF ≈ **3.98 × 10⁻⁶** (Han et al. 2022)
- **Functional consequence class:** **Loss of function** (reduced LTV1, mostly aberrant transcript likely subject to nonsense-mediated decay); the authors note correct splicing is not fully abolished, so patients may retain reduced amounts of functional protein (a hypomorphic LOF).

**Gene–disease validity:** Genomics England rates the *LTV1*–IPHAK link **"Amber" (moderate)** — two unrelated families with the same variant plus supporting functional data ([PanelApp panel 565](https://panelapp.genomicsengland.co.uk/panels/565/gene/LTV1/); also on Pigmentary skin disorders panel 559).

**Modifier genes:** None identified.
**Epigenetic information:** None reported for this disease. **(Not available.)**
**Chromosomal abnormalities:** None — this is a single-nucleotide (point) splice variant, not a structural/cytogenetic abnormality.

---

## 5. Environmental Information

- **Environmental factors:** No environmental toxin, radiation, or occupational exposure is causal. UV/sunlight is an **aggravating** factor for erythema and pigmentary change (Han et al. 2022).
- **Lifestyle factors:** Sun avoidance is practiced by patients; no diet/smoking/alcohol associations (not a multifactorial disease).
- **Infectious agents:** Not applicable — no pathogen is involved.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Homozygous c.503A>G in LTV1 exon 5** creates a new donor splice site → *results in* aberrant splicing (exon 5 fused prematurely to exon 6, 37 bp truncated) (demonstrated by minigene assay + patient-skin RT-PCR; Han et al. 2022).
2. Aberrant transcript → *leads to* a frameshift/premature stop codon (p.Asn168ArgfsTer47) and **reduced levels of functional LTV1 protein** (mostly aberrant mRNA, likely degraded by nonsense-mediated decay; immunofluorescence showed reduced/uneven LTV1 in patient basal keratinocytes) (demonstrated).
3. Reduced LTV1 → *impairs* **assembly and maturation of the small (40S) ribosomal subunit** — LTV1 is a 40S ribosome biogenesis factor that chaperones incorporation of RPS3, RPS10, and ASC1/RACK1 into the subunit head and acts as a nuclear-export adapter for pre-40S particles (established from yeast; [Collins et al. 2018, JCB, PMCID PMC6279377](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279377); [2023 follow-up PMC10369890](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10369890/)) — **inferred** for human disease.
4. Impaired 40S biogenesis → *is proposed to cause* a **mild, cell-type-selective translational defect** ("a previously unrecognized ribosomopathy"), with disproportionate impact on cells under higher oxidative/UV stress such as skin cells (**inferred/speculative**; Han et al. 2022).
5. → *is proposed to manifest as* the cutaneous/adnexal phenotype: dyschromatosis, poikiloderma, palmoplantar keratoses, and hair/eyebrow/eyelash sparsity (**mechanistic link to skin phenotype remains unresolved**; per MIT/Whitehead summary and Han et al.).

**Branch / alternative hypothesis:** The authors also raise **impaired early-endosome recycling** as an alternative LTV1 function that could contribute (inferred; Han et al. 2022).

### Supporting detail
- **Molecular pathway:** Ribosome biogenesis / small (40S) subunit assembly and nuclear export (not a classic signaling cascade like Wnt/MAPK). In *Drosophila*, dMyc directly regulates *LTV1* transcription and requires LTV1 to stimulate ribosome biogenesis ([affinage.wi.mit.edu LTV1](https://affinage.wi.mit.edu/gene/LTV1)). Suggested GO biological-process labels: "ribosomal small subunit biogenesis," "ribosomal small subunit export from nucleus," "maturation of SSU-rRNA" (IDs not independently retrieved).
- **Cellular processes:** rRNA folding/processing, ribosomal protein assembly, translational fidelity and ribosome-mediated RNA quality control (Collins et al. 2018 showed Δltv1 yeast have "substoichiometric amounts of Rps10 and Asc1 and misfolded head rRNA" and "defects in translational fidelity and ribosome-mediated RNA quality control").
- **Protein dysfunction:** Loss-of-function / reduced abundance of LTV1 (a nonribosomal assembly factor); a disease-associated Ltv1 mutant (L216S, in yeast studies) "depletes nearly all ribosomal proteins from the small subunit head," framing Ltv1 as a "master regulator of assembly of the small ribosomal subunit head" ([PMC10369890](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10369890/)).
- **Immune/inflammation:** Skin biopsies showed a **lichenoid/chronic lymphocytic inflammatory infiltrate** with basal keratinocyte vacuolation, melanophages, and pigmentary incontinence — i.e., an interface dermatitis pattern. Direct immunofluorescence was negative (no lupus band). This is the "inflammatory" component of the name (Han et al. 2022).
- **Tissue damage:** Pigmentary incontinence (melanin dropping into dermis, taken up by melanophages); hyperkeratosis/parakeratosis acrally.
- **Subcellular localization:** LTV1 protein is found in cytosol and nucleoplasm; in skin it is diffuse cytoplasmic with perinuclear accentuation in basal keratinocytes (Han et al. 2022). Suggested GO cellular-component labels: "cytosol," "nucleoplasm," "preribosome, small subunit precursor."
- **Molecular profiling (omics):** Patient-skin semi-quantitative RT-PCR showed reduced *LTV1* expression vs control. **No transcriptome-wide RNA-seq, proteomics, metabolomics, lipidomics, single-cell, spatial, multi-omics, or CRISPR/RNAi disease-specific screens have been reported for IPHAK.** (Not available.)

**Cell types involved:** basal keratinocytes (primary); melanocytes/melanophages implicated in pigmentary change. Suggested CL labels: "basal cell of epidermis," "keratinocyte," "melanocyte" (CL IDs not independently retrieved).

---

## 7. Anatomical Structures Affected

- **Organ level:** **Skin** (primary, directly affected) and its appendages — **hair follicles** (scalp, eyebrows, eyelashes). Secondary/associated: **eye/lens** (embryonal nuclear cataracts in 2/4). Body system: **integumentary system**. No cardiovascular, GI, respiratory, neurologic, endocrine, or hematopoietic involvement reported.
- **Tissue/cell level:** Epidermis (stratified squamous epithelium) — especially **basal layer keratinocytes**; dermal involvement via inflammatory infiltrate and melanophages; adnexal (hair follicle) epithelium. Palmoplantar epidermis shows hyperkeratosis. Suggested CL labels: "basal cell of epidermis," "keratinocyte," "melanophage/melanocyte."
- **Subcellular level:** Cytosol and nucleoplasm (LTV1 localization); preribosomal particles. Suggested GO-CC labels: "cytosol," "nucleoplasm."
- **Localization (anatomical sites):** Limbs (prominent), palms and soles (acral keratoses), face/forehead, buttocks, flanks, lower trunk; upper trunk relatively spared. Eyebrows (esp. lateral), eyelashes, scalp. Suggested UBERON labels: "skin of limb," "skin of palm/sole," "eyebrow," "eyelash," "scalp" (UBERON IDs not independently retrieved).
- **Lateralization:** **Bilateral and symmetric / generalized** (reticulate distribution); not a lateralized disorder.

---

## 8. Temporal Development

- **Onset:** **Childhood onset.** Earliest = acral skin changes at **6 months** (Patient 4), progressing proximally; Family 1 members noted between ages 2 and 10 years. Onset pattern is **insidious/chronic**, with the acral-to-proximal spread documented in Patient 4.
- **Progression:** Pigmentary/inflammatory changes are most prominent in childhood/adolescence, then **fade considerably in adulthood** (patients aged 21/26/30 at report; Patient 1 retained the most change). Acral keratoses, eyebrow loss, and (where present) hair sparsity **persist**. Disease course is best described as **chronic/lifelong but non-progressive to stable/improving** for pigmentation. No relapsing-remitting or episodic pattern (aside from UV-triggered transient erythema).
- **Disease stages:** Not formally staged. **Critical period:** childhood is the period of maximal phenotype; no therapeutic window is established.
- **Remission:** Spontaneous partial improvement of pigmentary change with age; no treatment-induced remission data.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic). Confirmed by homozygosity in affected individuals and heterozygosity in both parents of each family ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/565/gene/LTV1/); Han et al. 2022).
- **Penetrance/expressivity:** Among the 4 homozygotes, penetrance appeared complete with a **homogeneous phenotype**; expressivity mild-variable (e.g., cataracts in 2/4, scalp involvement variable). Formal penetrance estimates not possible (n=4).
- **Consanguinity:** Prominent — Family 1 parents were first cousins; a shared ancestral haplotype spans both families, indicating a **founder-type shared variant** (common ancestor inferred).
- **Carrier frequency:** Not established; the variant is near-absent in gnomAD (single heterozygote in ~251k alleles; AF ≈ 3.98 × 10⁻⁶).
- **Genetic anticipation / germline mosaicism:** Not applicable / not reported.
- **Population demographics:** Reported patients are of **South Asian (Pakistani, Indian/Gujarati) ancestry**, ascertained in the UK. **Sex:** All 4 reported patients were female (3 sisters + 1 female in Family 2); however, an autosomal recessive mechanism predicts **no true sex predilection** — the all-female sample is almost certainly a chance artifact of tiny n.
- **Epidemiology:** **Prevalence and incidence are unknown/unestimated** — only four patients in two families have ever been reported worldwide; it is **ultra-rare**. **(No prevalence/incidence figures available.)**

---

## 10. Diagnostics

- **Primary diagnostic approach:** Clinical recognition of the characteristic tetrad (reticulate dyschromatosis + palmoplantar keratoses + sparse/absent eyebrows ± sparse eyelashes/scalp hair) **plus molecular confirmation by sequencing LTV1**. Diagnosis in the index families came from **whole-genome sequencing (WGS)** via the 100,000 Genomes Project after prior targeted tests were negative (Han et al. 2022).
- **Genetic testing:** WGS (used in index cases) and WES would both detect the coding/splice variant; **single-gene LTV1 sequencing** (with splice-site/RNA confirmation) is the targeted approach. Chromosomal microarray, karyotype, FISH, mtDNA, and repeat-expansion testing are **not applicable** (point splice variant). Functional confirmation used a **minigene splicing assay** (HEK293T) and **patient-skin RT-PCR/cDNA sequencing**.
- **Histopathology/biopsy findings:** Skin biopsy shows a lichenoid/interface pattern — mild lichenoid lymphocytic infiltrate, basal keratinocyte vacuolation, melanophages, pigmentary incontinence, and (acrally) hyperkeratosis with focal parakeratosis and superficial chronic inflammation. **Direct immunofluorescence negative** (no Ig/C3/fibrin, no lupus band) — useful to exclude lupus/autoimmune interface dermatoses (Han et al. 2022).
- **Laboratory/biomarkers/imaging/electrophysiology:** No specific blood biomarker, imaging, or electrophysiologic test; hematologic workup is normal (important negative, distinguishing from ribosomopathies with cytopenias). Ophthalmologic exam may reveal asymptomatic embryonal nuclear cataracts.
- **Clinical/standardized criteria:** None formally published (too new).
- **Differential diagnosis** (with distinguishing features; Han et al. 2022):
  - *Rothmund–Thomson syndrome* (OMIM 268400) — tested, negative; RTS has photosensitivity, poikiloderma, skeletal defects, cancer risk.
  - *Kindler syndrome* (OMIM 173650) — tested, negative; features acral blistering, poikiloderma, photosensitivity.
  - *Dyskeratosis congenita* (OMIM 305000) — a telomere/ribosome-related disorder with the classic triad (reticulate pigmentation, nail dystrophy, oral leukoplakia) **plus bone-marrow failure** — absent here (IPHAK has normal hematology).
  - *Poikiloderma with neutropenia* (USB1; OMIM 604173) — distinguished by **neutropenia**, absent in IPHAK.
  - *Familial progressive hyper- and hypopigmentation* (KITLG; OMIM 145250) — autosomal dominant, lacks keratoses/hair features.
  - Also considered via PanelApp virtual panels and excluded: erythropoietic protoporphyria, palmoplantar keratodermas/erythrokeratodermas, hydroa vacciniforme, hereditary hemorrhagic telangiectasia.
- **Screening:** No newborn/population screening exists. **Cascade carrier testing** within affected families and prenatal/preimplantation testing are theoretically applicable once a family's variant is known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **No excess mortality** reported. All four patients were healthy adults (ages 21–30 in Family 1; 18 at last exam in Family 2) with **normal growth, development, and general health** (Han et al. 2022). No life-expectancy reduction documented.
- **Morbidity/function:** Morbidity is **cosmetic/dermatologic** — pigmentary mottling, eyebrow loss (managed with tattoos), acral keratoses, dry skin, photosensitivity requiring sun avoidance. No disability or organ failure reported.
- **Disease course:** Favorable — pigmentary changes **fade over time**; keratoses and eyebrow loss persist. No malignancy observed in the small cohort (an important contrast to several poikiloderma syndromes), though cancer risk cannot be excluded given tiny numbers and short follow-up.
- **Complications:** Asymptomatic embryonal cataracts (2/4). No systemic complications.
- **Prognostic factors / biomarkers:** None established.
- **Quality-of-life measures:** Not formally assessed. **(Not available.)**

---

## 12. Treatment

**No disease-specific or curative therapy exists.** Management reported/implied is entirely **supportive and cosmetic**:
- **Sun protection / photoprotection** and sun avoidance (patients report UV-triggered erythema) — general dermatologic measure (NCIT concept: supportive care / photoprotection; specific NCIT IDs not retrieved).
- **Cosmetic tattooing of eyebrows** (used by Family 1).
- **Emollients** for dry skin and symptomatic care of palmoplantar keratoses would be standard supportive dermatologic practice (general, not IPHAK-specific).
- **Pharmacotherapy / targeted / gene / cell / RNA therapy / immunotherapy / surgery:** **None reported, none in trials.** No ClinicalTrials.gov entries for IPHAK/LTV1 were identified. **(Not available.)**
- **Pharmacogenomics / personalized medicine:** Not applicable.
- **Genetic counseling** (see §13) is the principal actionable intervention for families.

Given the proposed ribosomopathy mechanism, no approved or investigational agents target the pathway for this condition. (NCIT clinical-intervention term IDs not independently retrieved; term labels would be "Supportive Care," "Photoprotection," "Genetic Counseling.")

---

## 13. Prevention

- **Primary prevention:** Not possible (monogenic). **Genetic counseling** for consanguineous families and at-risk relatives is the central preventive tool; recurrence risk is 25% per pregnancy for carrier couples (autosomal recessive).
- **Reproductive options:** **Carrier (cascade) testing**, **prenatal diagnosis**, and **preimplantation genetic testing** are available once the familial *LTV1* variant is known.
- **Secondary prevention / screening:** No population or newborn screening. Early dermatologic diagnosis plus ophthalmologic examination (for cataracts) is reasonable in affected families.
- **Tertiary prevention:** Sun avoidance/photoprotection to limit erythema and pigmentary exacerbation; emollient/keratolytic care for keratoses (supportive).
- **Immunization / public health / environmental / prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** *LTV1* is evolutionarily conserved. Characterized orthologs/paralogs include **yeast *LTV1*** (the organism in which 40S-assembly function was defined; [Collins et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279377)), ***Drosophila* LTV1** (dMyc target; [MIT/Whitehead](https://affinage.wi.mit.edu/gene/LTV1)), and **mouse *Ltv1*** (MGI:2447810; ortholog cluster at [informatics.jax.org](https://www.informatics.jax.org/marker/MGI:2447810)). Suggested NCBITaxon labels: "Homo sapiens," "Mus musculus," "Saccharomyces cerevisiae," "Drosophila melanogaster" (IDs not independently retrieved).
- **Mouse phenotype of note:** **Mice lacking Ltv1 die before weaning** (i.e., the gene is essential in mouse), per Han et al. 2022 — relevant because the human disease arises from a *hypomorphic* (partial LOF) splice variant rather than complete null.
- **Natural disease in companion/wild animals:** No naturally occurring animal homolog of IPHAK has been reported (no OMIA entry retrieved). **(Not available.)**
- **Comparative biology:** The ribosome-biogenesis function of Ltv1 is deeply conserved from yeast to humans, which is why yeast/*Drosophila* studies inform the proposed human mechanism; the *tissue-specific skin phenotype* of the human disease is not recapitulated or explained by these models.
- **Transmission / zoonosis:** Not applicable (non-infectious, genetic).

---

## 15. Model Organisms

- **Existing disease-specific models:** **None for IPHAK.** Han et al. 2022 explicitly call for **animal models and additional cases**; no zebrafish, mouse, or cell model of the *human disease* phenotype has been published. (A fetch of the ZFIN DOID:0070510 page failed, but the DOID entry is an ontology cross-reference; no evidence of an actual zebrafish IPHAK model was found in the primary literature.)
- **Models of LTV1 *gene function* (not the disease):**
  - ***Saccharomyces cerevisiae*** — the principal system: Δ*ltv1* yeast reveal LTV1's role in 40S head assembly, RPS3/RPS10/ASC1 incorporation, rRNA folding, nuclear export, and translational fidelity ([Collins et al. 2018, JCB; PMCID PMC6279377](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279377); follow-up [PMC10369890](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10369890/) showing a disease-associated mutant depletes head ribosomal proteins).
  - ***Drosophila melanogaster*** — dMyc-regulated LTV1 required for ribosome biogenesis ([MIT/Whitehead gene summary](https://affinage.wi.mit.edu/gene/LTV1)).
  - **Mouse (*Ltv1*, MGI:2447810)** — constitutive loss is **pre-weaning lethal** (Han et al. 2022), limiting its use for the adult skin phenotype; a conditional/skin-specific or hypomorphic allele would be needed.
- **Genetic model types available for *Ltv1*:** Mouse resources exist via MGI/IMPC-type pipelines (knockout); for IPHAK specifically, a **hypomorphic/knock-in model mimicking the splice variant** would be required but **has not been reported**.
- **Phenotype recapitulation:** Yeast/*Drosophila* recapitulate the **molecular** ribosome-assembly defect well but **not** the dermatologic disease; mouse null is lethal and thus does not model the viable human hypomorph. **Model limitations:** no current model reproduces the skin dyschromatosis, keratoses, or hair phenotype — the tissue-specificity of the human disease remains unexplained.
- **Resources:** MGI (mouse), SGD (yeast), FlyBase (*Drosophila*), Alliance of Genome Resources (orthology).

---

## Summary of Confirmed Ontology Identifiers (retrieved this session)
- **MONDO:0859355** — inflammatory poikiloderma with hair abnormalities and acral keratoses
- **MONDO:0016382** — hereditary poikiloderma (parent class)
- **OMIM:620199**
- **DOID:0070510**
- **MedGen C5774293**
- **KEGG DISEASE H02713**
- **HGNC:21173** — LTV1 ribosome biogenesis factor (NCBI Gene 84946; Ensembl ENSG00000135521; 6q24.2)

*(HPO, GO, CL, UBERON, CHEBI, and NCIT numeric IDs were not independently looked up this session; only term labels are suggested above, per the instruction not to assert unverified identifiers.)*

## Key Evidence Sources
- **Primary human clinical + functional report:** Han JH, Ryan G, Guy A, et al. "Mutations in the ribosome biogenesis factor gene LTV1 are linked to LIPHAK syndrome, a novel poikiloderma-like disorder." *Hum Mol Genet.* 2022;31(12):1970–1978. **PMID: 34999892; DOI: 10.1093/hmg/ddab368; PMCID PMC9239743.** ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9239743); [OUP](https://academic.oup.com/hmg/article/31/12/1970/6498461))
- **LTV1 molecular function (yeast, in vitro):** Collins JC, et al. "Ribosome biogenesis factor Ltv1 chaperones the assembly of the small subunit head." *J Cell Biol.* 2018;217(12):4141. ([PMCID PMC6279377](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279377))
- **LTV1 as master regulator / disease-associated mutant (in vitro):** [PMC10369890](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10369890/)
- **Gene/identifier databases:** [Ensembl ENSG00000135521](https://www.ensembl.org/id/ENSG00000135521); [NCBI Gene 84946](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/gene/84946); [Atlas of Genetics](https://atlasgeneticsoncology.org/gene/68697/); [MGI MGI:2447810](https://www.informatics.jax.org/marker/MGI:2447810)
- **Disease databases:** [MONDO/PomBase](https://www.pombase.org/term/MONDO:0859355); [Disease Ontology](https://disease-ontology.org/term/DOID:0070510); [KEGG H02713](https://www.kegg.jp/entry/H02713); [MalaCards](https://www.malacards.org/card/inflammatory_poikiloderma_with_hair_abnormalities_and_acral_keratoses); [NCBI GTR C5774293](https://ncbi.nlm.nih.gov/gtr/conditions/C5774293)
- **Gene–disease validity / panels:** [Genomics England PanelApp panel 565](https://panelapp.genomicsengland.co.uk/panels/565/gene/LTV1/); [panel 559](https://panelapp.genomicsengland.co.uk/panels/559/gene/LTV1)

**Principal limitation:** The entire disease-level evidence base is four patients from two consanguineous South Asian families carrying one shared founder splice variant; gene–disease validity is rated "moderate/Amber." Epidemiology, prognosis beyond early adulthood, cancer risk, formal QoL, treatment efficacy, and a faithful animal model all remain **undetermined**.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 5 |
| On topic | 3 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC10369890` *(abstract only)*: "master regulator of assembly of the small ribosomal subunit head"
  - closest text in source: "Using assembly of the small subunit head and a disease-associated mutation in the assembly factor Ltv1 as a model system, we dissect here how the hierarchy in RP binding is constructed"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620199` (2 mentions)
- `DOID:0070510` (9 mentions)
- `NC_000006.11:144` (1 mention)
- `MGI:2447810` (6 mentions)

2 of 7 terms resolved to a current term; the rest could not be looked up either way.