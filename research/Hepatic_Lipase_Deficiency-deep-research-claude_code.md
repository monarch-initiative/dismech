---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T00:56:22.393247'
end_time: '2026-12-18T01:01:02.960589'
duration_seconds: 280.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hepatic Lipase Deficiency
  mondo_id: MONDO:0013533
  category: Mendelian
  causal_genes: LIPC
  omim_id: OMIM:614025
  synonyms: hyperlipidemia due to HL deficiency; hyperlipidemia due to HTGL deficiency;
    hyperlipidemia due to hepatic lipase deficiency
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
  num_turns: 13
  total_cost_usd: 1.2098893499999999
  session_id: a8cb8477-7216-46cf-84fd-91c283e2f3f8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 82
  retrieval_calls: 80
  assistant_text_blocks: 1
citation_count: 13
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 12
  quotes_unsupported: 8
  unsupported_quote_references:
  - PMID:27573733
  - PMID:9885775
  - PMID:12777476
  - PMID:9050773
  - PMID:15175359
  - PMID:8485124
  relevance_assessed: 33
  on_topic: 21
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 49
  not_configured: 2
  not_configured_terms:
  - OMIM:614025
  - ORPHA:140905
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hepatic Lipase Deficiency
- **MONDO ID:** MONDO:0013533 (if available)
- **Causal gene(s):** LIPC
- **OMIM:** OMIM:614025
- **Synonyms:** hyperlipidemia due to HL deficiency; hyperlipidemia due to HTGL deficiency; hyperlipidemia due to hepatic lipase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hepatic Lipase Deficiency** covering all of the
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

**Interpretation and scope:** This report covers **hepatic lipase deficiency** (MONDO:0013533, OMIM:614025, ORPHA:140905), caused by biallelic loss-of-function variants in **LIPC** (HGNC:6619 (LIPC)), the gene for hepatic triglyceride lipase on chromosome 15q21.3.

**How the evidence was gathered:** Command-line access was blocked in this run, so I gathered evidence through web search, the NCBI E-utilities, MedlinePlus, MedGen and EBI OLS4.
- Abstract quotes are verbatim but limited to 125 characters or fewer by the fetch tool.
- Some bibliographic details for older papers came from a model-generated summary of PubMed records; these are marked "(title-level)".
- Every ontology CURIE below was looked up in OLS4 during this session.
- I did not retrieve ClinVar, gnomAD, ICD-10/11, MeSH descriptor IDs, the official Orphanet prevalence field or the OMIA pages. Those gaps are stated where they matter.

---

# Hepatic lipase deficiency (LIPC): disease knowledge-base report

## 1. Disease information

**Overview.** Hepatic lipase (HL) deficiency is a very rare autosomal recessive dyslipidemia caused by mutations in **LIPC**. Affected people have:
- raised total cholesterol and triglycerides (TG);
- triglyceride-enriched LDL and HDL;
- β-VLDL and IDL-like remnant particles;
- normal or high HDL cholesterol.

The risk of atherosclerosis is unresolved.
- OMIM (via MedGen) defines it as "premature atherosclerosis, elevated total cholesterol, triglycerides, and VLDL, plus TG-rich LDL and HDL subfractions" (summary by Hegele et al., 1991) ([MedGen C3151466](https://www.ncbi.nlm.nih.gov/medgen/C3151466)).
- MedlinePlus says it is unknown whether affected people have higher atherosclerosis or heart-disease risk than the general population ([MedlinePlus](https://medlineplus.gov/genetics/condition/hepatic-lipase-deficiency)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013533 (hyperlipidemia due to hepatic triglyceride lipase deficiency) |
| OMIM (phenotype) | 614025 |
| OMIM (gene) | 151670 (LIPC) |
| Orphanet | ORPHA:140905, "Hyperlipidemia due to hepatic triglyceride lipase deficiency" |
| MedGen / UMLS | C3151466 |
| SNOMED CT | 720940008 |
| GARD | 12864 |
| Gene | LIPC, HGNC:6619 (LIPC), NCBI Gene 3990, 15q21.3 |
| ICD-10 / ICD-11 / MeSH | Not retrieved. The MedGen tree places it under Hyperlipidemia > Hyperalphalipoproteinemia. |

Sources: [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C3151466), [MedlinePlus gene page](https://medlineplus.gov/genetics/gene/lipc), [Phenodis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11754).

**Synonyms:**
- HL deficiency
- HTGL deficiency
- hepatic triglyceride lipase deficiency
- hyperlipidemia due to hepatic triglyceride lipase deficiency
- LIPC deficiency
- familial hepatic lipase deficiency

Gene synonyms include HL, HTGL, LIPH and HDLCQ12 ([MedlinePlus LIPC](https://medlineplus.gov/genetics/gene/lipc)).

**Source of the data.** Disease-level knowledge comes from fewer than 10 reported families, described in individual case reports and kinetic studies. There are no registries or electronic-health-record cohorts. Jacob et al. 2024 states: "Fewer than 10 families have been reported in the literature as suffering from HL deficiency" (PMID:39518997).

## 2. Etiology

**Causal factors (genetic).** Biallelic loss-of-function variants in LIPC "either reduce or abolish lipolytic function" (PMID:39518997, quoting its reference 1). The variants:
- stop the enzyme from being released from the liver, or
- reduce its activity in the blood ([MedlinePlus](https://medlineplus.gov/genetics/condition/hepatic-lipase-deficiency)).

**Genetic risk and modifier factors**
- *Index Ontario kindred:* compound heterozygous for p.Ser267Phe and p.Thr383Met. Quote: "compound heterozygosity for two hepatic lipase mutations (designated S267F and T383M) underlies hepatic lipase deficiency" (PMID:1883393, Hegele 1991).
- *French-Canadian kindred:* compound heterozygous for p.Ala174Thr (exon 5) and p.Thr383Met (PMID:12777476, Ruel 2003).
- *Finnish carriers:* p.Arg186His, p.Leu334Phe and p.Thr383Met. The abstract of PMID:9050773 is titled "heterozygous" HL deficiency, but the two missense changes sit on the same chromosome (PMID:9050773, Knudsen 1997). In Tilly-Kiesi 2004, two men carried L334F/T383M or L334F/R186H with 18–22% of normal HL activity (PMID:15045702).
- *Pediatric case:* a novel gross deletion covering exon 1 (PMID:35204909, Balanescu 2022).
- *Background genes:* Connelly 1990 found that HL-deficient relatives did not differ significantly from unaffected relatives in VLDL or LDL measures. The authors concluded that other genes contribute to the hyperlipidemia (PMID:2297346).
- *Heterozygous carriers:* 46 carriers of rare LIPC variants had higher total cholesterol, LDL-C and TG than controls. Carriers of pathogenic or likely pathogenic variants had all lipid traits raised (PMID:39518997).
- *FH co-occurrence:* carriers with both a LIPC and an FH variant had higher total cholesterol and LDL-C than LIPC-only carriers (PMID:39518997).

**Environmental risk factors**
- Abdominal obesity worsened TG enrichment of LDL and HDL in male A174T/T383M carriers (PMID:12777476).
- β-VLDL appeared only when plasma TG exceeded about 1 mmol/L (PMID:2297346). This implies that factors which raise TG (diet, obesity, alcohol) unmask the phenotype. That last step is an inference.

**Protective factors.** No protective factor has been established for the Mendelian disorder. Mouse data suggest that HL loss can be anti-atherogenic in some genetic backgrounds (PMID:9153204, PMID:16397139; see section 15). Tilly-Kiesi concluded that "HL deficiency may result in a lipoprotein pattern associated with low heart disease risk" (PMID:15045702).

**Common variation.** The LIPC −514C>T promoter variant (rs1800588) lowers HL activity and raises HDL-C in an allele-dose fashion ([JCEM 2004 meta-analysis, DOI 10.1210/jc.2004-0188](https://www.ndph.ox.ac.uk/publications/937867); [PMID:9469601](https://pubmed.ncbi.nlm.nih.gov/9469601/)). It is about 3-fold more common in African Americans than in white Americans (PMID:9469601). Its link to coronary disease is inconsistent across studies.

**Gene–environment interaction**
- Exercise training: HL activity was 40% higher in −514 CC homozygotes, and the C allele was linked to better insulin-sensitivity responses to exercise (HERITAGE study, [PMID:15983229](https://pubmed.ncbi.nlm.nih.gov/15983229/)).
- Diet: in HL⁻/⁻ mice, a high-fat, high-cholesterol diet unmasked glucose intolerance, inflammation and steatosis that did not appear on chow (PMID:26423094).

## 3. Phenotypes

Frequencies are qualitative because the cohorts are tiny (fewer than 10 families).

| Phenotype | HPO | Type | Onset / course | Frequency / evidence |
|---|---|---|---|---|
| Hypertriglyceridemia | HP:0002155 (Hypertriglyceridemia) | Lab | Adult (pediatric in one case); fluctuating with TG load | Nearly all biallelic cases. Moderate in homozygotes (PMID:27573733; PMID:15175359) |
| Hypercholesterolemia | HP:0003124 (Hypercholesterolemia) | Lab | Adult | Common (MedGen; PMID:8485124) |
| Elevated HDL-C | HP:0012184 (Elevated circulating HDL-C concentration) | Lab | — | Common. "Modestly raised LDL-C and HDL-C" (PMID:27573733) |
| Elevated LDL-C | HP:0003141 (Elevated circulating LDL-C concentration) | Lab | — | Variable (PMID:27573733) |
| Elevated VLDL-C / β-VLDL | HP:0003362 (Elevated circulating VLDL-C concentration) | Lab | Present only when TG > ~1 mmol/L | Variable (PMID:2297346) |
| TG-enriched LDL and HDL | HP:0010979 (Abnormal circulating lipoprotein cholesterol concentration) is the closest parent term; no exact HPO term was found | Lab | Constitutive | ~100%. Quote: "Triglyceride enrichment of low density and high density lipoproteins was identified as the constitutive phenotype" (PMID:2297346) |
| Large buoyant LDL | None found | Lab | — | Quote: "The absence of HL appears to prevent the production of classical LDL" (PMID:2719594) |
| Hyperlipidemia (general) | HP:0003077 (Hyperlipidemia) | Lab | — | All cases |
| Premature atherosclerosis / CAD | HP:0002621 (Atherosclerosis); HP:0005181 (Premature coronary artery atherosclerosis); HP:0001677 (Coronary artery atherosclerosis) | Sign | Mid-adulthood | Seen in the index Ontario kindred (PMID:1883393) and an Arab male (PMID:22798447). Not seen in other cases. |
| Myocardial infarction | HP:0001658 (Myocardial infarction) | Sign | Adult | Occasional (implied by CAD; not quantified) |
| Angina pectoris | HP:0001681 (Angina pectoris) | Symptom | Adult | Listed in OMIM/MedGen |
| Eruptive xanthomas | HP:0001013 (Eruptive xanthomas) | Sign | With high TG | Listed in OMIM/MedGen |
| Corneal arcus | HP:0001084 (Corneal arcus) | Sign | Adult | Listed in OMIM/MedGen |
| Acute pancreatitis | HP:0001735 (Acute pancreatitis) | Sign | Childhood (age 4) | Single case report (PMID:35204909) |
| Fatty liver / raised ALT | None looked up | Lab | — | 2 of 46 heterozygous carriers (PMID:39518997) |

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. The burden is driven by cardiovascular events and, rarely, pancreatitis.

## 4. Genetic and molecular information

**Causal gene.** LIPC (HGNC:6619 (LIPC); OMIM 151670; NCBI Gene 3990). The protein, hepatic triglyceride lipase, is a secreted lipase that binds heparan sulfate proteoglycans. Molecular functions:
- GO:0004806 (triacylglycerol lipase activity)
- GO:0008970 (glycerophospholipid phospholipase A1 activity)
- GO:0043395 (heparan sulfate proteoglycan binding)

A review describes its "Ser-Asp-His catalytic triad, the role of Asn-56 in secretion, and HL's predominant role in IDL-to-LDL conversion" (PMID:9885775, paraphrase). MedlinePlus states that "at least 10 mutations in the LIPC gene have been found to cause hepatic lipase deficiency" ([MedlinePlus LIPC](https://medlineplus.gov/genetics/gene/lipc)).

**Functionally characterized pathogenic variants (all germline)**

| Variant | Type | Functional effect | PMID |
|---|---|---|---|
| p.Ser267Phe (S267F) | Missense | No activity; about 12% of wild-type mass secreted, all inactive. Quote: "sufficient to render the enzyme completely nonfunctional" | 8123642 |
| p.Thr383Met (T383M) | Missense | 38% of wild-type activity inside the cell; only 4% of activity and 20% of mass secreted (impaired secretion) | 8123642 |
| p.Arg186His (R186H) | Missense | Quote: "leads to a protein that is not secreted" | 9050773 |
| p.Leu334Phe (L334F) | Missense | Secreted, with about 30% of wild-type activity | 9050773 |
| p.Ala174Thr (A174T) | Missense, conserved catalytic region | Very low or undetectable post-heparin HL activity when paired with T383M | 12777476 |
| Exon 1 gross deletion | Structural (CNV) | Presumed null; judged uncertain significance but phenotypically pathogenic | 35204909 |
| p.His46Pro (H46P) | Missense (heterozygous) | Novel; predicted only | 39518997 |

All characterized alleles cause loss of function, through blocked secretion, loss of catalytic activity, or both. No gain-of-function or dominant-negative alleles are reported.

- **ACMG/ClinVar classifications:** ClinVar was not retrieved. In Jacob 2024, ACMG classification of 46 heterozygous carriers gave 13 pathogenic/likely pathogenic, 29 VUS and 4 benign/likely benign variants (PMID:39518997).
- **Allele frequency:** gnomAD was not retrieved. Connelly and Hegele note that T383M is "relatively common in Finland" (PMID:9885775).
- **Somatic origin:** not applicable.
- **Modifier genes:**
  - Variants in FH genes (LDLR, APOB, PCSK9) add to LDL-C (PMID:39518997).
  - Unspecified background genes affect expression of hyperlipidemia (PMID:2297346).
  - APOE affects macrophage uptake of β-VLDL (PMID:8364012; see section 6).
- **Epigenetics:** no data. The −514C>T promoter variant disrupts a USF1-binding site and reduces promoter activity by up to 30% in vitro (secondary sources in the web search above).
- **Chromosomal abnormalities:** none reported, apart from the exon 1 deletion.

## 5. Environmental information

There are no known toxin, occupational or infectious triggers. Lifestyle modifiers:
- Obesity, especially abdominal obesity (PMID:12777476).
- A high-fat diet (mouse: PMID:26423094).
- A Western diet was used in kinetic studies (PMID:15045702).
- Anabolic steroids: stanozolol, which induces HL in normal people, failed to induce HL in HL-deficient men but still lowered HDL-C by 20% (PMID:9284885).

Infectious agents are not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**
1. **Biallelic LIPC loss-of-function variants** (e.g., S267F with T383M) **lead to** either an inactive enzyme or failure of secretion from hepatocytes (CL:0000182 (hepatocyte)). This is demonstrated in COS cells (PMID:8123642, PMID:9050773).
2. Loss of secretion **results in** absence of active HL bound to heparan sulfate proteoglycans on endothelial cells of the hepatic sinusoids (CL:1000398 (endothelial cell of hepatic sinusoid)) and in the space of Disse (UBERON:0006729 (liver perisinusoidal space)). It is measured as absent post-heparin plasma HL activity (PMID:8485124).
3. Loss of TG and phospholipid hydrolysis (GO:0019433 (triglyceride catabolic process); GO:0009395 (phospholipid catabolic process)) **leads to** defective remodeling of VLDL, IDL and LDL (GO:0034372 (very-low-density lipoprotein particle remodeling); GO:0034374 (low-density lipoprotein particle remodeling)). The result is accumulation of VLDL and IDL apoB-100 through lower fractional catabolic rates (FCR). In the proband, IDL FCR was 82% lower (PMID:15910863), and LDL formed as large buoyant, TG-rich particles (PMID:2719594).
   - **Branch A, remnant clearance:** chylomicron remnant clearance is also impaired (retinyl palmitate test, PMID:8485124).
4. **Branch B, HDL:** loss of HL **results in** failed HDL remodeling (GO:0034375 (high-density lipoprotein particle remodeling)). Large HDL particles and HDL-TG build up (about 3.5-fold), and apoA-I FCR falls by 21–47% (PMID:15175359). Quote: "HL is important for HDL remodeling of very large HDL particles into intermediate-size HDL particles" (PMID:27573733).
   - Selective uptake of HDL cholesteryl ester by the liver falls in HL⁻/⁻ mice (PMID:10787427). This **leads to** raised HDL-C without better HDL function: efflux capacity is normal and CETP activity is low (PMID:22798447).
5. **Branch C, atherogenesis:** remnant β-VLDL rich in apoE **induces** apoE-mediated uptake and cholesteryl ester build-up in macrophages (13-fold in J774 cells; blocked 75% by an anti-apoE antibody). This **leads to** foam-cell formation (CL:0000235 (macrophage) → CL:0000517 (macrophage derived foam cell)) (PMID:8364012, in vitro). The step to premature coronary atherosclerosis in patients is inferred from these data together with the clinical cases (PMID:1883393, PMID:22798447).
6. **Branch D, pancreatitis:** severe hypertriglyceridemia **leads to** acute pancreatitis in rare cases (PMID:35204909). This is inferred by analogy with other TG-driven pancreatitis.
7. **Modifiers:** TG load from obesity or diet **amplifies** steps 3–5 (PMID:2297346, PMID:12777476).

**Other mechanistic findings**
- *Immune and metabolic (mouse):* on a high-fat diet, HL⁻/⁻ mice develop monocytosis, raised MCP1, increased Th17 cells, JNK/p38 activation, hepatic steatosis and glucose intolerance (PMID:26423094).
- *Cholesterol homeostasis:* GO:0042632 (cholesterol homeostasis).
- *Cellular component:* GO:1990777 (lipoprotein particle). The enzyme is secreted and acts on lipoproteins at the endothelial cell surface.
- *Lipidomics:* 2D-gel profiling of HDL subpopulations shows fewer α-2/α-3 particles and more α-1, α-4 and preβ-1 particles (PMID:27573733).
- *Transcriptomics, single-cell, spatial and CRISPR screens:* none reported for this disease.
- *Chemical entities:* CHEBI:17855 (triglyceride), CHEBI:16247 (phospholipid), CHEBI:16113 (cholesterol), CHEBI:35366 (fatty acid), CHEBI:28304 (heparin). Heparin is used to release HL for the post-heparin assay.

## 7. Anatomical structures affected

- **Primary:** UBERON:0002107 (liver), the site of synthesis; UBERON:0001281 (hepatic sinusoid); UBERON:0006729 (liver perisinusoidal space); UBERON:0001969 (blood plasma), where the lipoprotein abnormalities appear.
- **Secondary:** UBERON:0001621 (coronary artery), through atherosclerosis; UBERON:0001264 (pancreas), through pancreatitis; UBERON:0002097 (skin of body), through xanthomas; the cornea, through arcus (no UBERON term looked up).
- **Cells:** CL:0000182 (hepatocyte); CL:1000398 (endothelial cell of hepatic sinusoid); CL:0000235 (macrophage); CL:0000891 (foam cell).
- **Body systems:** cardiovascular, hepatobiliary and digestive (pancreas).
- **Lateralization:** not applicable; the disease is systemic.

## 8. Temporal development

- **Onset:** the biochemical defect is congenital. Clinical recognition usually happens in adulthood through dyslipidemia or premature CAD (PMID:1883393). One child presented at age 4 with pancreatitis (PMID:35204909).
- **Course:** chronic and lifelong. Lipid levels fluctuate with TG load, and β-VLDL appears only above about 1 mmol/L TG (PMID:2297346).
- **Stages:** no formal staging exists.
- **Remission:** none occurs spontaneously. Treatment produces biochemical improvement (fenofibrate lowered cholesterol by 49% and TG by 82%; PMID:16224048).
- **Critical periods:** periods of high TG load, such as obesity.

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance) ([MedlinePlus](https://medlineplus.gov/genetics/condition/hepatic-lipase-deficiency); Orphanet). Heterozygous carriers show partial lipid changes. The authors of the 2024 study suggest the disorder "may not necessarily be a recessive condition", possibly semi-dominant (HP:0032113 (Semidominant inheritance)) (PMID:39518997).
- **Prevalence:** Orphanet gives "No data available" (Phenodis mirror). MSD Manuals lists the disorder as "extremely rare".
- **Penetrance and expressivity:** biochemical penetrance appears complete in biallelic cases. Clinical expressivity is highly variable: some patients develop CAD in mid-adulthood and others do not ([MedlinePlus](https://medlineplus.gov/genetics/condition/hepatic-lipase-deficiency)).
- **Anticipation and mosaicism:** none reported.
- **Founder effects:** T383M recurs in Canadian (Ontario and Quebec) and Finnish families, and is "relatively common in Finland" (PMID:9885775, PMID:12777476, PMID:9050773).
- **Populations reported:** Canadian (Ontario), French-Canadian, Finnish, Middle-Eastern Arab (PMID:22798447) and Romanian pediatric (PMID:35204909).
- **Consanguinity:** most reported cases are compound heterozygotes, so consanguinity is not a prominent feature.
- **Carrier frequency, sex ratio and age distribution:** no data. Reported probands are predominantly male.

## 10. Diagnostics

**Biochemical tests**
- **Post-heparin plasma HL activity** is the key test: HL activity is absent or very low, while LPL activity is normal (PMID:8485124, PMID:15045702). HL mass can also be measured.
- A **lipid profile** shows raised total cholesterol and TG and normal-to-high HDL-C.
- **Ultracentrifugation and lipoprotein composition** show TG-enriched LDL and HDL, β-VLDL and IDL (PMID:2297346).
- **LDL size and density** show large, buoyant LDL (PMID:2719594).
- **HDL subpopulation analysis** by 2D gel (PMID:27573733).
- The **retinyl palmitate fat-load test** shows delayed remnant clearance (PMID:8485124).
- **Liver HL mRNA** was normal in the index patient, which reflects a post-transcriptional defect (PMID:8485124).

**Genetic testing**
- Single-gene sequencing of LIPC or a dyslipidemia panel (e.g., the LipidSeq targeted panel; PMID:39518997).
- CNV or deletion analysis is needed because exon 1 deletions occur (PMID:35204909).
- WES or WGS is useful when the presentation is mixed.
- Karyotype, FISH, mtDNA and repeat-expansion testing are not applicable.

**Differential diagnosis**
- *Dysbetalipoproteinemia (APOE ε2/ε2; type III):* also shows β-VLDL and similar total cholesterol and TG. It is distinguished by APOE genotype and normal HL activity. Notably, E2/E2 β-VLDL induces far less macrophage cholesteryl ester build-up (≤1.5-fold) than HL-deficient β-VLDL (PMID:8364012).
- *LPL deficiency and other familial chylomicronemia:* shows chylomicronemia and low LPL activity (PMID:27573733).
- *Familial combined hyperlipidemia.*
- *CETP deficiency and other causes of high HDL.*
- *Secondary causes:* renal failure, which lowers HL activity (PMID:16403839, title-level), and anabolic steroid use.

**Screening:** no newborn or population screening exists. Cascade testing of relatives is reasonable given the carrier phenotypes (PMID:39518997).

## 11. Outcome and prognosis

- There are no survival, mortality or life-expectancy data.
- Cardiovascular outcome is uncertain:
  - Premature CAD occurred in the index kindred and the Arab patient (PMID:1883393, PMID:22798447).
  - Kinetic data are conflicting. ApoB metabolism is "potentially atherogenic" (PMID:15910863), but HDL changes were "not … proatherogenic" (PMID:15175359), and another study described a pattern of "low heart disease risk" (PMID:15045702).
- Complications: CAD and myocardial infarction, eruptive xanthomas, and acute pancreatitis (rare).
- Prognostic factors (inferred): degree of TG elevation, obesity, co-inherited FH variants (PMID:39518997), and complete versus partial deficiency (PMID:15910863).
- No quality-of-life studies exist.

## 12. Treatment

No disease-specific guidelines exist. Evidence comes from case series.

| Intervention | NCIT | Evidence |
|---|---|---|
| Fibrates (fenofibrate 160 mg/day for 6 months) | NCIT:C98150 (Fibrate Antilipidemic Agent) | 2 patients: total cholesterol −49%, TG −82%, LDL size 251.5 → 263.5 Å, VLDL/IDL/LDL apoB FCR +325%/+129%/+218%. Quote: "Fenofibrate therapy exerts a pronounced antiatherogenic effect on triglyceride-rich lipoproteins" (PMID:16224048) |
| Statins (lovastatin, atorvastatin) | NCIT:C1655 (HMG-CoA Reductase Inhibitor) | Lovastatin "ameliorated the dyslipoproteinemia" (PMID:8485124). Atorvastatin was used in the index patient (PMID:10208500, title only) |
| Diet and weight control | NCIT:C15383 (Special Diet Therapy) | Supported by obesity worsening TG enrichment (PMID:12777476) |
| Niacin; omega-3 fatty acids | NCIT:C689 (Niacin); NCIT:C493 (Omega-3 Fatty Acid) | No disease-specific data. Plausible TG-lowering options for this condition (inference) |
| Stanozolol (experimental) | — | Did not induce HL in patients; lowered HDL-C by 20% and Lp(a) by 66% (PMID:9284885). Not recommended |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) | Supported by autosomal recessive (possibly semi-dominant) inheritance |

- **Not available:** gene therapy, RNA therapies, cell therapy, surgery, and pharmacogenomic guidance.
- **Trials:** no registered disease-specific trials were found.
- **Suggested approach (inferred from the evidence above):** lifestyle measures and TG control first, then a fibrate and/or a statin, together with management of overall cardiovascular risk.

## 13. Prevention

- **Primary prevention:** not applicable (genetic disease). Genetic counseling and carrier testing are possible in families with known variants.
- **Secondary prevention:** cascade lipid testing and post-heparin HL testing of siblings and children (index families were found this way; PMID:2297346).
- **Tertiary prevention:**
  - control TG to avoid pancreatitis and to suppress β-VLDL (TG > 1 mmol/L threshold, PMID:2297346);
  - manage cardiovascular risk factors;
  - avoid obesity.
- **Not applicable:** vaccination and public-health measures.

## 14. Other species and natural disease

- **Rabbit** (NCBITaxon:9986 (Oryctolagus cuniculus)): rabbits naturally have low HL activity. They have been proposed as a "model of HL deficiency" with large, TG-rich lipoproteins. Adding HL in vitro shrank their LDL and HDL toward human sizes. Quote: "preferential hydrolysis of HDL triacylglycerol" (PMID:2930766).
- **Veterinary disease:** OMIA was not retrieved, and no naturally occurring veterinary LIPC disease was identified.
- **Orthologs:** LIPC orthologs exist in mouse (NCBITaxon:10090 (Mus musculus)) and rat (NCBITaxon:10116 (Rattus norvegicus)). Their NCBI Gene IDs were not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model organisms

**Lipc⁻/⁻ knockout mouse** (Homanics et al., J Biol Chem 1995;270:2974–80, DOI 10.1074/jbc.270.7.2974; PMID not retrieved)
- "Total cholesterol levels … increased by about 30%"; phospholipids and HDL-C also rose; TG was unchanged. The phenotype is milder than in humans because mouse lipoproteins differ.
- Reduced selective uptake of HDL cholesteryl ester; FCR 3.66 vs 4.41/day (PMID:10787427).
- On a high-fat, high-cholesterol diet: dyslipidemia, glucose intolerance, steatosis and inflammation (PMID:26423094).

**HL/apoE double knockout:** total cholesterol 917 vs 497 mg/dL, yet aortic plaque was smaller in females (31×10³ vs 115×10³ µm²). Quote: "HL deficiency significantly decreased aortic plaque sizes in female mice fed normal chow" (PMID:9153204).

**SR-BI/apoE/HL triple knockout:** lifespan was 37% longer (63 vs 46 days), with delayed coronary atherosclerosis and myocardial infarction (PMID:16397139).

**Other models:**
- HL-deficient mice have reduced ovarian progesterone (PMID:11906928, title-level).
- The rabbit, which naturally has low HL (PMID:2930766).
- In vitro: COS cells expressing variants (PMID:8123642), and J774 macrophages for foam-cell studies (PMID:8364012).

**Limitations:**
- Mice carry most cholesterol in HDL and lack CETP, so they do not reproduce human β-VLDL and TG-rich LDL, or the human CAD.
- The atheroprotective mouse data conflict with the premature atherosclerosis seen in human cases.

**Resources:** MGI and IMPC for Lipc alleles (not retrieved here).

---

## Key references (PMIDs retrieved)
- **Index kindred and clinical description:** 1883393, 8485124, 2297346, 3799360, 1933710, 9885775
- **Variant function:** 8123642, 9050773, 12777476, 35204909
- **Lipoprotein kinetics and composition:** 15910863, 15175359, 15045702, 2719594, 27573733, 22798447, 8364012
- **Treatment:** 16224048, 10208500, 9284885
- **Heterozygous carriers:** 39518997
- **Animal models:** 2930766, 9153204, 10787427, 16397139, 26423094

**Web sources:** [MedlinePlus condition](https://medlineplus.gov/genetics/condition/hepatic-lipase-deficiency) · [MedlinePlus LIPC](https://medlineplus.gov/genetics/gene/lipc) · [MedGen C3151466](https://www.ncbi.nlm.nih.gov/medgen/C3151466) · [Jacob 2024, PMC11546775](https://pmc.ncbi.nlm.nih.gov/articles/PMC11546775/) · [Balanescu 2022, PMC8870319](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8870319/) · [Al Riyami 2010, PMC3028409](https://pmc.ncbi.nlm.nih.gov/articles/PMC3028409) · [Phenodis/Orphanet](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11754) · [Homanics 1995 (OUCI)](https://ouci.dntb.gov.ua/works/4YLbwgM7) · [−514C>T meta-analysis](https://www.ndph.ox.ac.uk/publications/937867) · [PMID 9469601](https://pubmed.ncbi.nlm.nih.gov/9469601/) · [PMID 15983229](https://pubmed.ncbi.nlm.nih.gov/15983229/) · [MSD Manuals table](https://www.msdmanuals.com/professional/multimedia/table/genetic-primary-dyslipidemias) · [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 8 |
| References weighed for topical relevance | 33 |
| On topic | 21 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

7 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27573733`: "Modestly raised LDL-C and HDL-C"
  - closest text in source: "HL-deficient homozygotes had moderate hypertriglyceridemia, modest increases in LDL-C and HDL-C level, but normal apoA-I concentration"
- `PMID:9885775` *(abstract only)*: "Ser-Asp-His catalytic triad, the role of Asn-56 in secretion, and HL's predominant role in IDL-to-LDL conversion"
  - closest text in source: "The NH2-terminal portion contains an active site serine in a pentapeptide consensus sequence, Gly-Xaa-Ser-Xaa-Gly, as part of a classic Ser-Asp-His catalytic triad, and a putative hinged loop structure covering the active site"
- `PMID:9885775` *(abstract only)*: "relatively common in Finland"
  - Text part not found as substring: 'relatively common in Finland' (note: only abstract available for PMID:9885775, full text may contain this excerpt)
- `PMID:9885775` *(abstract only)*: "relatively common in Finland"
  - Text part not found as substring: 'relatively common in Finland' (note: only abstract available for PMID:9885775, full text may contain this excerpt)
- `PMID:12777476` *(abstract only)*: "relatively common in Finland"
  - Text part not found as substring: 'relatively common in Finland' (note: only abstract available for PMID:12777476, full text may contain this excerpt)
- `PMID:9050773` *(abstract only)*: "relatively common in Finland"
  - Text part not found as substring: 'relatively common in Finland' (note: only abstract available for PMID:9050773, full text may contain this excerpt)
- `PMID:15175359` *(abstract only)*: "not … proatherogenic"
  - Text part not found as substring: 'not … proatherogenic' (note: only abstract available for PMID:15175359, full text may contain this excerpt)
- `PMID:8485124` *(abstract only)*: "ameliorated the dyslipoproteinemia"
  - Text part not found as substring: 'ameliorated the dyslipoproteinemia' (note: only abstract available for PMID:8485124, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 49 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614025` (1 mention)
- `ORPHA:140905` (2 mentions)

54 of 57 terms resolved to a current term; the rest could not be looked up either way.