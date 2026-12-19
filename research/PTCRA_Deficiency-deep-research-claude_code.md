---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:03:31.625830'
end_time: '2026-12-16T18:10:16.193676'
duration_seconds: 404.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PTCRA Deficiency
  mondo_id: MONDO:0975761
  category: Mendelian
  causal_genes: PTCRA
  omim_id: OMIM:620931
  synonyms: pre-TCR alpha deficiency; pre-TCRalpha deficiency; pre-T cell receptor
    alpha immunodeficiency; IMD126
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
  web_search_requests: 13
  num_turns: 1
  total_cost_usd: 1.2227377750000001
  session_id: 9436dfa3-f94a-4421-9a10-d4f80b5aba0d
  stop_reason: end_turn
  tool_calls: 92
  retrieval_calls: 92
  assistant_text_blocks: 12
citation_count: 20
reference_validation:
  total_references: 8
  verified: 7
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.125
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:38422122
  - PMC:PMC10958617
  relevance_assessed: 7
  on_topic: 3
  unresolved_references:
  - DOI:10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 41
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0042101
    reported_labels:
    - T cell receptor complex
    - Subcellular site:** the plasma membrane pre-TCR complex
    ontology_label: T cell receptor complex
  labels_variant: 9
  not_configured: 2
  not_configured_terms:
  - MGI:104857
  - OMIM:620931
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PTCRA Deficiency
- **MONDO ID:** MONDO:0975761 (if available)
- **Causal gene(s):** PTCRA
- **OMIM:** OMIM:620931
- **Synonyms:** pre-TCR alpha deficiency; pre-TCRalpha deficiency; pre-T cell receptor alpha immunodeficiency; IMD126
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PTCRA Deficiency** covering all of the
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

Still gathering sources: PMC blocked the fetch, so I'm trying Europe PMC and other mirrors for the main 2024 Science paper.

I got the article text from Europe PMC, since the PMC page is blocked by a reCAPTCHA. Most of the body was read verbatim. Quotes are limited to 125 characters, so the abstract and some passages are paraphrased. Gaps are listed at the end.

## Citation
- **Title:** "The immunopathological landscape of human pre-TCRα deficiency: From rare to common variants." (Europe PMC)
- **Journal:** Science (New York, N.Y.), 2024 Mar 1, vol. 383, issue 6686, eadh4059. First author Marie Materna.
- **PMID:** 38422122. **PMCID:** PMC10958617.
- **DOI:** 10.1126/science.adh4059. Dryad data: 10.5061/dryad.9zw3r22m8.

## Abstract
The full abstract is not quoted here because it exceeds the quoting limit. Paraphrase:
- Rare biallelic loss-of-function PTCRA variants impair pre-TCRα expression. "We describe humans with rare biallelic loss-of-function PTCRA variants impairing pre-TCRα expression."
- Naive αβ T cell counts were low at birth and stayed low, with normal memory αβ and high γδ counts.
- The TCRα repertoire was biased, which suggests noncanonical thymic pathways can rescue αβ T cell development.
- Only a minority were sick. "Only a minority of these individuals were sick, with infection, lymphoproliferation, and/or autoimmunity."
- About 1 in 4000 people in the Middle East and South Asia are homozygous for a common hypomorphic variant. "1 in 4000 individuals from the Middle East and South Asia are homozygous for a common hypomorphic PTCRA variant."
- Homozygotes had normal naive αβ counts and high γδ counts. Residual expression drove more αβ differentiation, but autoimmunity was more frequent than in the general population.

## Cohort
- **Patients:** 10 patients from 7 unrelated families (verbatim: "These 10 patients came from seven unrelated families and were of four different ethnicities").
- **Ancestry inconsistency:** the Results say four ethnicities, and the Discussion says "three distant ancestries." Countries are not stated for the families in the text I read.
- **Consanguinity:** not stated in the text I read. Many alleles are homozygous, and two founder haplotypes were found.
- **Identification:** the in-house database held more than 25,000 patients. Four patients were found by newborn screening (P1, P2, P9, P10). P1, P9, and P10 had exome sequencing after a presumptive positive neonatal SCID screen. P2 is P1's sibling and was screened the same way. P3, P4, P5, and P7 had commercial genome sequencing, and P6 and P8 were found by Sanger segregation testing.

## PTCRA variants (pLOF, 7 alleles)
- **Zygosity:** the seven alleles were homozygous in 5 kindreds and compound heterozygous in 2 kindreds (P7 and P8). P7 and P8 were confirmed to have the two variants on separate alleles by TA cloning.
- **Types (verbatim summary):** two splice-site variants, two small frameshift deletions, two premature stop codons, one large deletion, and one missense variant.
- **c.58G>C (p.Gly20Arg):** a missense change "considered to be pLOF because it was predicted to impair splicing between exons 1 and 2."
- **Other named alleles:** c.58+5G>A (splice), and p.Leu99Hisfs*68 (frameshift, in P4 and P5). The other cDNA names are not in the text I read.
- **Public databases:** five variants were private to these kindreds. Two were in public databases, only heterozygous, with MAF below 10^-4.

## Individual patients: ages and phenotypes
- **Asymptomatic:** 6 of 10 at their latest evaluation, aged 2, 2, 4, 7, 8, and 65 years. This includes all four newborn-screened patients. The Discussion says "six of our 10 patients, aged 2 to 65 years, have remained healthy."
- **Mild:** P5 is described as having a mild clinical presentation.
- **Symptomatic:** 4 patients, aged 13, 24, 31, and 66 years. Onset was at 13, 13, 15, and 25 years. They had infection, lymphoproliferation, and/or autoimmunity.
- **Death:** one symptomatic patient died of SARS-CoV-2 pneumonia at age 24. The text I read does not name the patient number.
- **P3 (age 31):** severe enteropathy, treated with rituximab (Fig. 3 legend). Diagnosed with CVID and progressive pancytopenia.
- **P7 (age 66):** recurrent herpes infections, anti-type I IFN autoantibodies, and lymphoma treated with chemotherapy (Fig. 3 legend). Progressive pancytopenia.
- **P4:** clinical autoimmunity with CVID diagnosis and progressive cytopenia. The text lists P3, P4, and P7 together for this.
- **Autoantibodies:** 3 of the 9 patients tested produced autoantibodies, several linked to clinical findings.
- **Thyroid:** anti-thyroid autoantibodies and/or overt thyroiditis in 3 of 9 tested patients.
- **Thymus on MRI:** P9 (age 2) had a small thymus. P5 (13) and P6 (8) had an empty thymic lodge.
- **Not stated:** which pathogens beyond herpes and SARS-CoV-2, and any lymphoproliferation details by patient.

## Laboratory findings
- **Early lymphopenia:** P1, P2, and P9 had T cell lymphopenia early in life. Counts reached the low end of normal by age 3.
- **Total CD3:** normal or near-normal in all patients except P3 and P7 at last follow-up.
- **TRECs:** sjTREC levels were low in all patients under 30. No numeric values are given in the text.
- **Naive γδ T cells:** median 32.3% (range 3.7–62.3) vs 0.6% (0.1–2.2) in controls.
- **Memory γδ T cells:** above the control range only in P4, P5, and P10.
- **γδ subsets:** δ1 and δ2 proportions among naive γδ cells were normal.
- **Naive CD4-CD8- αβ T cells:** median 4.2% (2.5–8.9) vs 0.6% (0.2–1.5) in controls, about eightfold higher. These cells did not express high HLA-DR or CD38.
- **Naive CD4 and CD8 counts:** low. Effector memory proportions were higher.
- **Memory αβ counts:** normal from childhood on.
- **Tregs:** within the control range for all patients.
- **Th cytokines:** IFN-γ, IL-13, and IL-17A production was not different from controls.
- **MAIT cells:** low. iNKT frequency was normal.
- **B and NK:** the text says other leukocyte subsets were normal or near-normal in asymptomatic patients. Specific B and NK numbers are in the supplementary data.
- **Antibody responses and mitogen proliferation:** normal.
- **TCR repertoire:**
  - Productive TRD rearrangements made up about 70% of TRD rearrangements in patients vs about 20% in controls (P<0.0001).
  - TRDV01:TRDJ01 (TCRδ1) was the most common productive pairing.
  - Proximal TRAV24–TRAV41 was depleted and distal TRAV01–TRAV23 was enriched in naive αβ T cells.
  - TRBV middle genes with any TRBJ, and TRBV02-1 with TRBJ02, were enriched.

## Common hypomorphic variant: p.Asp51Ala (c.152A>C)
- **Frequency:** MAF about 0.01 in South Asia and the Middle East, vs about 0.002 globally (gnomAD v2.1.1). The text calls it "common" (MAF >1%).
- **Homozygotes:** 1/1000 to 1/10,000 in these populations. The abstract says 1 in 4000.
- **Founder age:** the common ancestor lived about 8000 years ago (95% CI 2511–29,430). This was estimated from two Iranian kindreds (P11 and P13).
- **Functional effect:** TCRβ and CD3 expression was very low in Jurkat cells, and it did not induce CD69.
- **UK Biobank (South Asian ancestry):**
  - Autoimmunity codes in about 20% of heterozygotes and controls. Hypothyroidism codes in about 10%.
  - 3 of 4 homozygotes (75%) had autoimmunity codes. One had a hypothyroidism code.
  - Homozygote 1 had hypothyroidism and lichen planus (ages 48, 52). Homozygote 2 had thrombocytopenia and Henoch–Schönlein purpura (age 50). Homozygote 3 had rheumatoid arthritis (age 50). Homozygote 4 had no autoimmunity, but had COVID-19 pneumonia at 61.
  - No lymphoproliferation in any of the four.
- **Other cohorts:**
  - Qatar Biobank: 2 homozygotes. One asymptomatic at 46. One with hypothyroidism and anti-TPO antibodies at 31.
  - Saudi: 2 identified. One healthy man with vitiligo at 38. His 40-year-old sister was asymptomatic.
  - Iran: P11, P12, and P13. None had unusual infections. Two of the three children had hypothyroidism. P11 (age 9) had abnormal thymic tissue on MRI.
- **Overall:** 7 of 11 homozygotes with clinical data (64%) had evidence of autoimmunity.
- **Centogene cohort (51 homozygotes):** OR 5.02 vs heterozygotes and wild-type. "95% CI=1.750054 to 11.816898, adjusted P=0.009965."
- **FinnGen:** no FinnGen analysis appears in the text I read.
- **Lab findings in homozygotes:** normal blood αβ subsets, high naive γδ counts, low sjTREC levels, normal naive CD4-CD8- proportion. The authors describe the phenotype as partial and "milder than that of individuals with complete pre-TCRα deficiency."

## Other variant: p.Tyr76Cys (c.227A>G)
- MAF about 0.0037 in sub-Saharan Africans vs 0.0003 globally.
- Homozygote frequency is given as about 1/73,000 in the Results and about 1/76,000 in the Discussion.
- Combined with p.Asp51Ala, about 1/180,000 people worldwide may have partial deficiency.

## Functional assays
- **HEK293T cDNA:** all homozygous public-database missense variants expressed normally. Pathogenic cDNAs gave truncated or no protein, except p.Gly20Arg, which gave normal protein in this system but undergoes mRNA decay in the artificial gene system.
- **Jurkat JR3.11 (TCRα-deficient):**
  - WT isoform A restored TCRβ and CD3 at the surface.
  - No patient variant restored them, except p.Gly20Arg.
  - 13 of 15 public biallelic missense variants restored them.
  - p.Asp51Ala and p.Tyr76Cys gave very low levels.
  - All constructs that restored TCRβ and CD3 also induced weak CD69. Patient variants and p.Asp51Ala/p.Tyr76Cys did not.
  - Isoform B gave similar results.
- **Dimerization:** the Discussion says the authors "show that this amino acid plays a crucial role in pre-TCRα dimerization with TCRβ" (about Asp51).
- **TCRδ1 and TCRγ:** "neither pre-TCRα, TCRβ, nor TCRγ alone could stabilize CD3 expression at detectable levels." TCRδ1 and TCRα alone gave low CD3. TCRδ1 and TCRγ did not substitute for pre-TCRα in combination with any tested TCRβ.
- **Artificial thymic organoids (ATO):** CD34+ cells from 3 LOF patients (P1, P5, P6) and 3 p.Asp51Ala homozygotes were compared with 5 controls. Viability was 7–39% in patients (about 74% in controls). DP cells were about 2% in patients vs about 52% in controls. αβ SP cells were about 0.5% vs about 23%. γδ cells were about 3.5% vs about 1.8%. The γδ:αβ ratio was about 5 in patients vs about 0.1 in controls. The p.Asp51Ala ATOs were intermediate.

## Mouse Ptcra knockout comparison (verbatim)
- Introduction: "In four-week-old mice, pre-TCRα loss is associated with a >95% decrease in DP thymocyte counts." Earlier reports said LN αβ T cells were 5% of normal.
- Longitudinal study (1, 4, 12, 24 weeks): the authors found LN CD4+ and CD8+ αβ counts at 23% and 14% of normal at 4 weeks. The text says this is "Contrasting with the previous report of 5% normal T cells."
- LN CD4+ at 12 and 24 weeks: 39% and 26%. LN CD8+ at 12 and 24 weeks: 14% and 45%.
- Circulating CD4+ at 4, 12, and 24 weeks: 2%, 11%, 15%. Circulating CD8+: 1%, 5%, 15%.
- Splenic CD4+: 17%, 18%, 40%. Splenic CD8+: 3%, 5%, 19%.
- γδ counts were higher than WT at all timepoints, and rose 10–20-fold in spleen from weeks 4 to 24.
- Circulating DN αβ cells were higher in knockouts. Splenic and LN DN counts did not differ.
- Memory cells drove the increase in CD4+ and CD8+ counts, except blood CD8+ cells, which stayed mostly naive.

## Discussion (verbatim or close)
- Expected life-threatening infections did not occur. "To our surprise, this was not the case."
- The mild phenotype is "likely due to an age-dependent accumulation of normal numbers of diverse, functional memory αβ T cells."
- Human pre-TCRα is "largely redundant for αβ T cell development." Complete or partial deficiency can cause "late-onset clinical manifestations (including autoimmunity in particular) with incomplete penetrance."
- "Homozygosity for hypomorphic mutations of PTCRA should be considered in patients with isolated autoimmunity."

## Treatments and outcomes
- **Rituximab:** P3 (Fig. 3 legend).
- **Chemotherapy:** P7 for lymphoma (Fig. 3 legend).
- **Death:** one 24-year-old, SARS-CoV-2 pneumonia.
- **HSCT and IVIG:** not mentioned in the text I read.

## What I could not read
- **Methods, roughly chars 119,739–139,913:** cell-culture and flow methods. Not read.
- **Supplementary material** (Data S1, Figs. S1–S8, Tables S1–S9): not accessible in the text. Per-patient data and most B/NK immunophenotyping are there.
- **Figures:** pedigrees (Fig. 1D), MRI (Fig. 1E), and flow data appear only as images.

## Sources read
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10958617/ (blocked by reCAPTCHA; no content)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10958617/fullTextXML (read in four segments; the second segment was returned as summary text)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC10958617&resultType=core&format=json (citation and abstract metadata)

I've started two background lookups: one for a 2025 follow-up paper on PTCRA truncation variants, and one to check ontology IDs. Meanwhile I'm searching for supporting literature.

I'll run the OLS4 searches in batches, starting with MONDO and the first HP terms.

**Source:** https://rupress.org/jhi/article/2/1/e20250155/278478/Genotypes-truncating-the-intracellular-tail-of (HTML, read up to about 39,900 of 51,471 characters; the rest came only as a model-extracted summary, which I did not rely on). The fetch result is marked as a non-preapproved source, so quotes are kept short.

**Bibliographic**
- **Title:** Genotypes truncating the intracellular tail of human pre-TCRα: From amorphic to isomorphic
- **Article type:** Research Letter, Journal of Human Immunity, vol. 2, issue 1, e20250155
- **Authors (8):** Marie Materna (first) … Vivien Béziat (last). Full list: Materna, Beetz, Ganoza, Deswarte, Pereira Estrela, Parvaneh, Casanova, Béziat.
- **Year:** Online 19 November 2025; issue dated 5 January 2026 (copyright 2025; citation says 2026).
- **DOI:** 10.70962/jhi.20250155
- **PMID:** Not listed on the page. I did not check Europe PMC.

**Abstract (verbatim, split for the quote limit)**
- "Using large genomic datasets, we identified six individuals homozygous for intracellular tail truncating PTCRA variants."
- "Functional assays revealed two hypomorphic and one neutral alleles, demonstrating that most intracellular truncations retain pre-TCRα activity, establishing the tail as largely dispensable for pre-TCR assembly."

**Variants** (transcript NM_138296.3, isoform A2)
- P1: c.583C>T, p.Arg195\*. Heterozygous in gnomAD v4.1 at 1,088 (AF 0.0006995), most frequent in Europeans.
- P2, P3, P4, P5: c.613C>T, p.Arg205\*. gnomAD v4.1 heterozygotes: 33 (AF 0.00002122), highest in the Middle East.
- P6: c.745_746dup, p.Gln249Hisfs\*47. gnomAD v4.1: 3 heterozygotes (AF 0.000001859). Sister and both parents heterozygous.

**Patients:** 6 homozygous individuals (5 kindreds, per the Figure 1 legend), identified by reverse genetics across about 30,000 in-house and about 185,000 Centogene WES/WGS.

**Ancestry and consanguinity**
- P1: Saudi, 18-year-old woman.
- P2–P5: Saudi. P2 and P3 unrelated to each other. P4 and P5 are sisters.
- P6: Iranian, 19-year-old woman.
- "All patients were born to consanguineous parents."

**Clinical phenotypes**
- **P1:** Unaffected mother of an infant with a severe neurodevelopmental phenotype. Her own health status was unknown. The conclusion says she was "reported healthy at 18 years," possibly reflecting incomplete penetrance.
- **P2 and P3:** Diagnosed with Leber congenital amaurosis 6 from homozygous RPGRIP1 c.1107del (p.Glu370Asnfs\*5). "no unusual immunological features" at ages 5 and 35.
- **P4 and P5** (6 months and 3 years): Failure to thrive, skin hyperextensibility, skin and joint hypermobility, no immunological abnormalities. Suspected 3M syndrome from a CUL7 variant (c.3807-18G>A, SpliceAI acceptor-gain score 0.53).
- **P6:** Received BCG and oral polio vaccines. BCG-itis requiring surgical drainage in infancy; recurrent respiratory infections in childhood; chronic epidermodysplasia verruciformis-like lesions; CMV colitis at 5 years; Henoch–Schönlein purpura at 7 and 9 years; noninfectious right knee arthritis at 11 years; fatal plasmablastic lymphoma at 19 years. Also carried a biallelic STK4 variant (c.871C>T, p.Arg291\*).

**Laboratory findings**
- P1–P5: "No biological data were available for P1–P5."
- P6: Consistent B-cell, CD4+ and CD8+ T-cell lymphopenia with normal immunoglobulin levels.

**Functional assays**
- HEK293T western blot (pre-TCRα, N-terminal antibody): truncating variants lost the ~70 kDa band and gave a truncated lower band. A high-MW band was kept only in constructs retaining aa 205–249.
- TCRα-deficient Jurkat cells, CD3ε surface flow cytometry:
  - WT: intermediate CD3 stabilization.
  - Hypomorphic, similar to p.Asp51Ala: p.Arg195\* and p.Gln249Hisfs\*47.
  - Neutral (normal CD3): p.Pro175\*, p.Thr185\*, p.Thr200\*, p.Arg205\*, p.Arg195del, p.Arg195_Arg205del.
  - Loss-of-function: p.Trp149\* (no transmembrane domain) and the tailless p.Thr168\*.
- Authors' mechanistic explanation for the partial loss of the distal truncations is unresolved.

**Conclusions (from the verbatim text)**
- The ICT is "largely dispensable" for human pre-TCR assembly.
- Two variants were hypomorphic (p.Arg195\*, p.Gln249Hisfs\*47). p.Arg205\*, found in four patients, was neutral.
- P6's pre-TCRα contribution is uncertain because of concomitant STK4 deficiency.
- The lack of biological material prevented deep immunophenotyping and TCR repertoire analysis; the authors call this a limitation.
- The authors say definitive functional classification requires in vitro validation.

**Caveats**
- The verbatim text stops mid-sentence at "Homozygous _PTCRA_", so the last part of the conclusion was not read directly. The fetch summary's claims about that section (for example, "potential interest to clinicians and diagnostic laboratories") are unverified.
- The fetch summary said the abstract was missing. That is wrong: the abstract appears verbatim above.

The 2025 follow-up paper is in. I'm waiting on the ontology lookup before writing the report.

The MONDO and first HP batch is back. Several HP labels returned nothing with exact=true, so I'll retry those without exact after the GO, CL, UBERON, NCIT and taxonomy searches.

Waiting for the ontology agent to finish.

The coordinator asked for the HGNC ID and the mouse Ptcra NCBI Gene ID. The HGNC ID is already in the PTCRA record I fetched. I'll also run non-exact retries for the terms that returned nothing, so the final report is complete.

Still waiting on the ontology lookup. The report will be written once it returns.

Most terms resolved. Two HP terms and one NCIT term returned nothing, and the mouse Ptcra NCBI Gene ID could not be obtained from the sources I was given.

**HGNC / PTCRA (rest.genenames.org/fetch/symbol/PTCRA)**
- HGNC ID: HGNC:21290
- Symbol and name: PTCRA, "pre T cell antigen receptor alpha"
- Location: 6p21.1
- NCBI Gene (Entrez) ID: 171558
- Ensembl: ENSG00000171611
- Mouse cross-reference in the HGNC record: MGI:104857
- Mouse Ptcra NCBI Gene ID: not obtained. The HGNC record gives only the MGI ID, and I did not fetch a mouse gene page. A direct link to the mouse gene record would be needed to get it.

**Term -> ID -> exact label returned by OLS4**

Labels marked "(syn)" matched an exact synonym, not the primary label. "Not found" means no result.

| Query term | ID | Label returned |
|---|---|---|
| MONDO:0975761 | MONDO:0975761 | immunodeficiency 126, susceptibility to |
| PTCRA (mondo) | none | No MONDO term. The only hit was an HGNC cross-reference with obo_id "21290" |
| immunodeficiency 126 (exact) | not found | Exact query gives 0; the MONDO label is "immunodeficiency 126, susceptibility to" |
| T lymphocytopenia | HP:0005403 | Decreased total T cell count (syn) |
| Decreased proportion of naive T cells | HP:0031397 | Decreased naive T cell proportion (syn) |
| Increased gamma-delta T cell count | not found | Not found with or without exact. I did not search "Increased proportion of gamma-delta T cells" |
| Autoimmunity | HP:0002960 | Autoimmunity |
| Hypothyroidism | HP:0000821 | Hypothyroidism |
| Autoimmune thyroiditis | not found | No exact match. Non-exact search returned HP:0000872 "Hashimoto thyroiditis" (a related term, not a match) |
| Pancytopenia | HP:0001876 | Pancytopenia |
| Lymphoma | HP:0002665 | Lymphoma |
| Recurrent herpes | HP:0005353 | Recurrent herpes |
| Enteropathy | HP:0002242 | Abnormal intestine morphology (syn "Enteropathy") |
| Lymphoproliferative disorder | HP:0005523 | Lymphoproliferative disorder |
| Lymphadenopathy | HP:0002716 | Lymphadenopathy |
| Decreased T cell receptor excision circle | HP:0031545 | Abnormally low T cell receptor excision circle level |
| Thymic hypoplasia | HP:0000778 | Hypoplasia of the thymus (syn "Thymic hypoplasia") |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| Incomplete penetrance | HP:0003829 | Typified by incomplete penetrance (syn "Incomplete penetrance") |
| Recurrent infections | HP:0002719 | Recurrent infections |
| Decreased mucosal-associated invariant T cell count | HP:4000039 | Decreased mucosal-associated invariant T cell proportion |
| Thrombocytopenia | HP:0001873 | Thrombocytopenia |
| Vitiligo | HP:0001045 | Vitiligo |
| Rheumatoid arthritis | HP:0001370 | Rheumatoid arthritis |
| Common variable immunodeficiency (HP) | not found | No HP term. See MONDO below |
| Anti-thyroid peroxidase antibody positivity | HP:0025379 | Anti-thyroid peroxidase antibody positivity |
| Common variable immunodeficiency (MONDO) | MONDO:0015517 | common variable immunodeficiency |
| T cell differentiation in thymus | GO:0033077 | T cell differentiation in thymus |
| alpha-beta T cell differentiation | GO:0046632 | alpha-beta T cell differentiation |
| gamma-delta T cell differentiation | GO:0042492 | gamma-delta T cell differentiation |
| positive regulation of T cell receptor signaling pathway | GO:0050862 | positive regulation of T cell receptor signaling pathway |
| T cell receptor complex | GO:0042101 | T cell receptor complex |
| plasma membrane | GO:0005886 | plasma membrane |
| beta selection | GO:0043366 | beta selection |
| double negative thymocyte (GO search) | none in GO | Returned CL:0002489 with ontology tag "go". Use the CL ID |
| alpha-beta T cell | CL:0000789 | alpha-beta T cell |
| gamma-delta T cell | CL:0000798 | gamma-delta T cell |
| naive thymus-derived CD4-positive, alpha-beta T cell | CL:0000895 | naive thymus-derived CD4-positive, alpha-beta T cell |
| naive thymus-derived CD8-positive, alpha-beta T cell | CL:0000900 | naive thymus-derived CD8-positive, alpha-beta T cell |
| double negative thymocyte | CL:0002489 | double negative thymocyte |
| double-positive, alpha-beta thymocyte | CL:0000809 | double-positive, alpha-beta thymocyte |
| mucosal invariant T cell | CL:0000940 | mucosal-associated invariant T cell (syn "mucosal invariant T cell") |
| memory T cell | CL:0000813 | memory T cell |
| hematopoietic stem cell | CL:0000037 | hematopoietic stem cell |
| thymus | UBERON:0002370 | thymus |
| blood | UBERON:0000178 | blood |
| lymph node | UBERON:0000029 | lymph node |
| thyroid gland | UBERON:0002046 | thyroid gland |
| bone marrow | UBERON:0002371 | bone marrow |
| Hematopoietic Stem Cell Transplantation | NCIT:C15431 | Hematopoietic Cell Transplantation (syn "Hematopoietic Stem Cell Transplantation") |
| Rituximab | NCIT:C1702 | Rituximab |
| Intravenous Immunoglobulin | NCIT:C121331 | Intravenous Immunoglobulin Therapy (syn "Intravenous Immunoglobulin") |
| Chemotherapy | NCIT:C15632 | Chemotherapy |
| Levothyroxine | NCIT:C62080 | Levothyroxine |
| Genetic counseling | NCIT:C15240 | Genetic Counseling |
| Antimicrobial prophylaxis | not found | Not found with or without exact |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |

**Notes**
- Of the 22 HP terms requested, 3 had no matching label: "Increased gamma-delta T cell count", "Autoimmune thyroiditis" (only the related "Hashimoto thyroiditis", HP:0000872, came back), and "Common variable immunodeficiency" (it is a MONDO term, MONDO:0015517).
- "Decreased T cell receptor excision circle" and "Decreased mucosal-associated invariant T cell count" were not found with exact=true. Their non-exact searches returned HP:0031545 and HP:4000039, which I list above.
- The CL term "hematopoietic stem cell" description mentions CD34-positive markers. The label itself is not CD34-specific.

**Sources read**
- https://www.ebi.ac.uk/ols4/api/search (all OLS4 queries above; exact=true unless noted)
- https://rest.genenames.org/fetch/symbol/PTCRA

# PTCRA Deficiency (Immunodeficiency 126) — Research Report

**How this report was scoped:** The disease was identified by MONDO:0975761 and OMIM:620931. Both refer to biallelic variants in **PTCRA**, the gene for the pre-T-cell receptor α chain (HGNC:21290 (PTCRA)). Nearly all clinical data come from one primary study: Materna et al., *Science* 2024 (PMID 38422122). There is also one 2025 research letter on truncating variants in the intracellular tail of the protein (DOI 10.70962/jhi.20250155; I did not retrieve a PMID). PubMed and PMC pages were blocked by a bot check, so the full text of PMID 38422122 was read through the Europe PMC REST mirror. Ontology identifiers come from EBI OLS4 and the HGNC REST service, looked up in this session. Wherever no data could be found, the report says so.

---

## 1. Disease Information

**Overview.** PTCRA deficiency is an autosomal recessive inborn error of T-cell development. Biallelic loss-of-function (LOF) or hypomorphic variants in *PTCRA* reduce or abolish pre-TCRα. Pre-TCRα is the invariant chain that pairs with a newly rearranged TCRβ chain during "β-selection" in the thymus. Unlike mice that lack the gene, affected people have relatively mild disease:

- Naive αβ T cells are low from birth.
- Memory αβ T cells are normal, and γδ T cells are high.
- Only a minority of patients are ill. When they are, it is with infection, lymphoproliferation and/or autoimmunity, often starting in adolescence or adulthood.

The 2024 *Science* abstract says: "We describe humans with rare biallelic loss-of-function PTCRA variants impairing pre-TCRα expression … Only a minority of these individuals were sick, with infection, lymphoproliferation, and/or autoimmunity" (PMID 38422122; [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10958617/fullTextXML); [PMC10958617](https://pmc.ncbi.nlm.nih.gov/articles/PMC10958617)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0975761 (immunodeficiency 126, susceptibility to) | OLS4 |
| OMIM (phenotype) | 620931, Immunodeficiency 126 | [PanelApp Australia](https://panelapp-aus.org/panels/238/gene/PTCRA/) |
| OMIM (gene) | 606817 | search summary only; not verified directly |
| HGNC | HGNC:21290 (PTCRA) | rest.genenames.org |
| NCBI Gene | 171558; Ensembl ENSG00000171611 | HGNC |
| UniProt | Q6ISU1 (281 aa, about 29 kDa) | [GeneCards](https://www.genecards.org/card/PTCRA) |
| Orphanet, ICD-10, ICD-11, MeSH | No disease-specific entry found | — |

The MONDO label includes "susceptibility to". This reflects the incomplete penetrance of the clinical disease.

**Synonyms:** pre-TCRα deficiency; pre-TCRalpha deficiency; pre-T-cell receptor alpha immunodeficiency; IMD126; immunodeficiency 126.

**Data provenance:** The evidence is individual patient-level clinical and laboratory data from case series. It is supplemented by population biobank genotype–phenotype data from UK Biobank, Qatar Biobank and the Centogene cohort, which is aggregated EHR/ICD-code level (PMID 38422122; [UK Biobank publication record](https://biobank.ndph.ox.ac.uk/ukb/pub.cgi?id=8626)).

**Gene panel status:** PTCRA is rated Green (high evidence) for "Immunodeficiency 126, MIM# 620931" on PanelApp Australia. On Genomics England PanelApp it is Green, with biallelic inheritance, on the "Primary immunodeficiency or monogenic inflammatory bowel disease" panel. It was promoted from Amber in 2024 on the strength of PMID 38422122 ([Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/PTCRA)).

I could not confirm whether the IUIS 2024 IEI classification lists PTCRA, because the search did not return the relevant table ([IUIS 2024 update, JHI](https://rupress.org/jhi/article/doi/10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the)).

---

## 2. Etiology

**Cause.** The disease is monogenic and germline, caused by biallelic *PTCRA* variants. Two allele classes are described (PMID 38422122):

1. **Rare predicted LOF (pLOF) alleles.** Seven alleles in 10 patients from 7 kindreds. They were homozygous in 5 kindreds and compound heterozygous in 2.
2. **Common hypomorphic alleles:**
   - p.Asp51Ala (c.152A>C), with a minor allele frequency (MAF) of about 0.01 in South Asia and the Middle East.
   - p.Tyr76Cys (c.227A>G), with a MAF of about 0.0037 in sub-Saharan Africans.

**Genetic risk factors**
- Consanguinity. All six homozygous individuals in the 2025 JHI letter "were born to consanguineous parents" ([JHI 2025](https://rupress.org/jhi/article/2/1/e20250155/278478/Genotypes-truncating-the-intracellular-tail-of)).
- Middle Eastern or South Asian ancestry, for the p.Asp51Ala founder allele.
- Sub-Saharan African ancestry, for p.Tyr76Cys.

**Environmental risk factors:** None have been documented. The infections seen (herpes viruses, SARS-CoV-2, CMV and BCG in one confounded case) act as triggers of morbidity, not causes of the disease.

**Protective factors:** Not studied. The authors propose that the main buffer against severe disease is a biological one: memory αβ T cells build up with age to normal numbers and are diverse and functional (PMID 38422122). No protective genetic modifiers are known.

**Gene–environment interaction:** Not studied. It is plausible, but unproven, that antigen exposure drives expansion of the memory compartment and so contributes to the age-dependent normalization of αβ T-cell numbers.

---

## 3. Phenotypes

The data below come from the 10 patients with pLOF variants and 11 homozygotes for p.Asp51Ala who had clinical data (PMID 38422122).

| Phenotype | Type | HPO term | Frequency / notes |
|---|---|---|---|
| Low naive CD4+ and CD8+ αβ T cells from birth | Lab | HP:0031397 (Decreased naive T cell proportion) | All pLOF patients; persists over time |
| Early T lymphopenia | Lab | HP:0005403 (Decreased total T cell count) | P1, P2 and P9 early in life; reached the low end of normal by age 3. Total CD3 was low at last follow-up only in P3 and P7 |
| Low TRECs (signal-joint TRECs, sjTREC); positive newborn SCID screen | Lab | HP:0031545 (Abnormally low T cell receptor excision circle level) | Low sjTREC in all patients under 30; 4 patients were found by newborn screening |
| High naive γδ T cells | Lab | No exact HPO term found | Median 32.3% (range 3.7–62.3) vs 0.6% (0.1–2.2) in controls |
| High naive CD4−CD8− αβ T cells | Lab | — | Median 4.2% vs 0.6% (about 8-fold) |
| Low MAIT cells | Lab | HP:4000039 (Decreased mucosal-associated invariant T cell proportion) | Reported as low; iNKT cells normal |
| Small or absent thymus on MRI | Imaging | HP:0000778 (Hypoplasia of the thymus) | P9 had a small thymus; P5 and P6 had an "empty thymic lodge" |
| Autoimmunity (any) | Clinical | HP:0002960 (Autoimmunity) | 3 of 9 pLOF patients tested had autoantibodies; 7 of 11 p.Asp51Ala homozygotes (64%) had evidence of autoimmunity |
| Thyroid autoimmunity / hypothyroidism | Clinical / lab | HP:0000821 (Hypothyroidism); HP:0025379 (Anti-thyroid peroxidase antibody positivity) | Anti-thyroid antibodies and/or thyroiditis in 3 of 9 pLOF patients; frequent among hypomorph homozygotes |
| Progressive pancytopenia | Lab / clinical | HP:0001876 (Pancytopenia) | P3, P4 and P7 |
| Enteropathy (severe) | Clinical | HP:0002242 (Abnormal intestine morphology) | P3, treated with rituximab |
| Recurrent herpes infections | Clinical | HP:0005353 (Recurrent herpes) | P7 |
| Lymphoproliferation / lymphoma | Clinical | HP:0005523 (Lymphoproliferative disorder); HP:0002665 (Lymphoma) | P7 had lymphoma treated with chemotherapy |
| Severe viral pneumonia | Clinical | — | One patient died of SARS-CoV-2 pneumonia at 24 years; one p.Asp51Ala homozygote had COVID-19 pneumonia at 61 |
| Anti-type I IFN autoantibodies | Lab | — | P7 |
| CVID-like presentation | Clinical | MONDO:0015517 (common variable immunodeficiency), a diagnosis given to patients | P3 and P4 |
| Thrombocytopenia, vitiligo, rheumatoid arthritis, lichen planus, IgA vasculitis (Henoch–Schönlein purpura) | Clinical | HP:0001873 (Thrombocytopenia); HP:0001045 (Vitiligo); HP:0001370 (Rheumatoid arthritis) | Seen in individual p.Asp51Ala homozygotes in UK Biobank and the Saudi cohort |

**Onset, severity, progression and quality of life**
- Laboratory abnormalities are present from birth (congenital).
- Clinical disease starts late. The four symptomatic pLOF patients had onset at 13, 13, 15 and 25 years.
- Severity ranges from asymptomatic (6 of 10 pLOF patients, aged 2–65) to fatal (one death at 24 years).
- Pancytopenia was described as progressive in symptomatic patients.
- No quality-of-life data (EQ-5D, SF-36) exist.
- Normal antibody responses, normal mitogen proliferation and normal Treg numbers were reported, which is consistent with low infection morbidity in most patients.

---

## 4. Genetic and Molecular Information

**Gene:** *PTCRA*, pre T cell antigen receptor alpha (HGNC:21290; NCBI Gene 171558; chromosome 6p21.1, per HGNC). One search snippet gave "6q14.1"; this conflicts with HGNC and is probably wrong. RefSeq lists four transcript isoforms ([GeneCards](https://www.genecards.org/card/PTCRA)). The 2024 study found that isoforms A and B behaved alike in functional assays.

**Pathogenic variants** (PMID 38422122; JHI 2025)

| Variant | Class | Effect | Notes |
|---|---|---|---|
| c.58G>C, p.Gly20Arg | Missense, predicted to disrupt the exon 1–2 splice | LOF (mRNA decay) | "considered to be pLOF because it was predicted to impair splicing" |
| c.58+5G>A | Splice-site | LOF | — |
| p.Leu99Hisfs*68 | Frameshift | LOF | Found in P4 and P5 |
| Other pLOF alleles | Second splice variant, second frameshift, two nonsense, one large deletion | LOF | Full nomenclature is in the paper's supplementary tables, which I did not retrieve |
| c.152A>C, p.Asp51Ala | Missense | Hypomorphic | MAF about 0.01 in South Asia/Middle East, about 0.002 globally (gnomAD v2.1.1); founder age about 8000 years (95% CI 2511–29,430) |
| c.227A>G, p.Tyr76Cys | Missense | Hypomorphic | MAF about 0.0037 in sub-Saharan Africa |
| c.583C>T, p.Arg195* (NM_138296.3) | Nonsense, in the intracellular tail | Hypomorphic | gnomAD v4.1 AF 0.0007 (1,088 heterozygotes), mostly European |
| c.745_746dup, p.Gln249Hisfs*47 | Frameshift, in the intracellular tail | Hypomorphic | AF about 1.9×10⁻⁶ |
| c.613C>T, p.Arg205* | Nonsense, in the intracellular tail | **Neutral (isomorphic)** | 4 homozygotes without immune features; a caution against classifying by variant type alone |

Further allele-frequency and classification details:
- Five of the seven pLOF alleles were private to the families. The other two were seen only as heterozygotes in public databases, with MAF below 10⁻⁴.
- About 1 in 4000 people in the Middle East and South Asia are homozygous for p.Asp51Ala. For p.Tyr76Cys, homozygotes are about 1 in 73,000–76,000.
- I did not retrieve ClinVar or ACMG classifications.
- All variants are germline. No somatic, epigenetic or chromosomal (structural) mechanisms are described, apart from the one large deletion allele.

**Functional consequences.** In TCRα-deficient Jurkat cells (JR3.11), wild-type pre-TCRα restored surface TCRβ/CD3 and weak CD69 induction. Patient variants did not, and p.Asp51Ala and p.Tyr76Cys gave "very low levels." Asp51 "plays a crucial role in pre-TCRα dimerization with TCRβ."

In the 2025 letter, the intracellular tail was found to be "largely dispensable for pre-TCR assembly." Truncations that remove the transmembrane domain (p.Trp149*) or the whole tail (p.Thr168*) were LOF ([JHI 2025](https://rupress.org/jhi/article/2/1/e20250155/278478/Genotypes-truncating-the-intracellular-tail-of)).

**Modifier genes:** None are known. In one JHI 2025 patient (P6), a concurrent biallelic *STK4* p.Arg291* variant confounds the phenotype. That patient had BCG-itis, CMV colitis, epidermodysplasia verruciformis-like lesions and fatal plasmablastic lymphoma at 19.

---

## 5. Environmental Information

No environmental, lifestyle or toxic causes are known. The infectious agents linked to morbidity in patients are:
- herpesviruses (recurrent herpes);
- SARS-CoV-2 (one fatal pneumonia, plus one severe case in a hypomorph homozygote) (PMID 38422122).

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic *PTCRA* LOF or hypomorphic variants **lead to** absent or reduced functional pre-TCRα protein. The mechanisms are mRNA decay, truncation, or a missense change that impairs dimerization with TCRβ, as with Asp51 (demonstrated in HEK293T and Jurkat cells).
2. Loss of pre-TCRα **results in** failure to assemble a surface pre-TCR (pre-TCRα–TCRβ–CD3) in CD4−CD8− (double-negative) thymocytes. As a result, β-selection signalling is lost: no CD3 stabilization and no CD69 induction (demonstrated in Jurkat cells; GO:0043366 (beta selection)).
3. Loss of β-selection **leads to** a sharp drop in the transition from double-negative to double-positive thymocytes. In artificial thymic organoids from patient CD34+ cells, double-positive cells were about 2% vs 52% in controls, and αβ single-positive cells about 0.5% vs 23%. Hypomorph cells were intermediate (demonstrated ex vivo).
4. **Branch A, the γδ lineage:** progenitors that do not pass β-selection are diverted to the γδ lineage. This **results in** a γδ:αβ ratio of about 5 vs 0.1 in organoids, high naive γδ T cells in blood (about 70% productive TRD rearrangements vs about 20%), and dominant TRDV1–TRDJ1 rearrangements (demonstrated).
5. **Branch B, an alternative αβ route:** a noncanonical αβ pathway that bypasses pre-TCR is proposed. In this route, early TCRα rearrangement or a TCRδ1/αβ-type receptor rescues development. It **leads to** a biased TCRα repertoire with proximal TRAV24–41 depleted and distal TRAV1–23 enriched (repertoire bias demonstrated; the rescue pathway is inferred). TCRδ1 or TCRγ could not replace pre-TCRα together with TCRβ in Jurkat cells.
6. Low thymic output **results in** low sjTREC, a small thymus and persistently low naive CD4+ and CD8+ αβ T cells from birth (demonstrated).
7. Homeostatic and antigen-driven expansion of the few αβ T cells that are produced **leads to** normal memory αβ counts by childhood. This prevents SCID-like infection (the mechanism is inferred; the counts are demonstrated).
8. A narrowed or skewed repertoire and altered thymic selection, together with possible defects in MAIT and regulatory circuits, **result in** autoimmunity with incomplete penetrance. This includes thyroiditis, cytopenias, enteropathy and anti-type I IFN autoantibodies. The exact mechanism is inferred. Tregs were numerically normal.
9. Anti-type I IFN autoantibodies and/or T-cell dysregulation **lead to** viral susceptibility (herpes, SARS-CoV-2) and lymphoproliferation or lymphoma in a few patients. This step is inferred; the link between anti-IFN antibodies and severe COVID-19 is established in other cohorts but was not shown here.

**Supporting details**
- **Protein:** pre-TCRα forms a head-to-tail dimerizing pre-TCR with TCRβ. Disrupting the pre-Tα–Vβ dimer interface blocked dimerization and reduced surface expression (Pang et al., Nature 2010, PMID 20944746; PDB 3OF6) ([RCSB](https://rcsb.org/structure/3OF6)).
- **GO terms:**
  - GO:0043366 (beta selection)
  - GO:0033077 (T cell differentiation in thymus)
  - GO:0046632 (alpha-beta T cell differentiation)
  - GO:0042492 (gamma-delta T cell differentiation)
  - GO:0050862 (positive regulation of T cell receptor signaling pathway)
  - GO:0042101 (T cell receptor complex)
  - GO:0005886 (plasma membrane)
- **Cell types:**
  - CL:0002489 (double negative thymocyte) is the upstream defect.
  - CL:0000809 (double-positive, alpha-beta thymocyte) is reduced.
  - CL:0000895 (naive thymus-derived CD4-positive, alpha-beta T cell) and CL:0000900 (naive thymus-derived CD8-positive, alpha-beta T cell) are low.
  - CL:0000798 (gamma-delta T cell) is high.
  - CL:0000813 (memory T cell) is normal.
  - CL:0000940 (mucosal-associated invariant T cell) is low.
  - CL:0000037 (hematopoietic stem cell) provided the CD34+ input for the organoids.
- **Metabolic, epigenetic, transcriptomic, proteomic and single-cell data:** none have been reported, other than TCR repertoire sequencing and flow immunophenotyping.

---

## 7. Anatomical Structures Affected

- **Primary site:** UBERON:0002370 (thymus), where thymocyte development fails and the thymus is small or "empty" on MRI.
- **Secondary sites:**
  - UBERON:0000178 (blood): naive T lymphopenia and cytopenias.
  - UBERON:0000029 (lymph node): lymphoproliferation.
  - UBERON:0002046 (thyroid gland): autoimmune thyroiditis.
  - Intestine: enteropathy.
  - UBERON:0002371 (bone marrow): source of the CD34+ progenitors.
- **Subcellular site:** the plasma membrane pre-TCR complex (GO:0042101).
- **Lateralization:** not applicable.

---

## 8. Temporal Development

- **Onset:** the immunological phenotype is congenital and detectable at newborn TREC screening. Clinical onset is in adolescence or adulthood (13–25 years in pLOF patients; ages 31–61 in hypomorph homozygotes in UK Biobank).
- **Course:**
  - Early T lymphopenia partly normalizes by age 3 as memory cells accumulate.
  - Naive αβ deficiency is lifelong.
  - Some patients develop progressive cytopenias.
  - There are no formal disease stages.
- **Critical period:** the neonatal period, when newborn screening detects the disorder, and adolescence, when autoimmunity begins. There are no remission data.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** HP:0003829 (Typified by incomplete penetrance). Six of 10 pLOF patients were healthy at 2–65 years; 64% of hypomorph homozygotes had autoimmunity.
- **Expressivity:** variable.
- No anticipation or germline mosaicism has been reported.
- **Founder effects:** p.Asp51Ala arose about 8000 years ago in a shared ancestor in the Middle East/South Asia (estimated from Iranian kindreds). Two founder haplotypes were found among the pLOF alleles.
- **Prevalence:**
  - Homozygous pLOF deficiency is very rare (10 patients reported).
  - Homozygosity for p.Asp51Ala is about 1 in 4000 in the Middle East and South Asia (range 1 in 1000 to 1 in 10,000).
  - Combined with p.Tyr76Cys, about 1 in 180,000 people worldwide may have partial deficiency.
  - No Orphanet prevalence figure exists.
- **Ancestry:** the pLOF patients come from 7 families of four ethnicities. Hypomorph homozygotes were found in Iran, Saudi Arabia and Qatar, and among South Asians in UK Biobank.
- **Sex ratio:** no sex bias has been reported.
- **Carrier frequency:** about 2% heterozygosity for p.Asp51Ala in South Asian and Middle Eastern populations is implied by a MAF of about 0.01 (my calculation from the reported MAF).

---

## 10. Diagnostics

- **Newborn screening:** low TRECs flag affected infants as presumptive SCID. Four patients were found this way (PMID 38422122). PTCRA should be considered in non-SCID T-cell lymphopenia after a positive TREC screen; general background on non-SCID T-cell lymphopenia is in [JHI 2025](https://rupress.org/jhi/article/2/2/e20250205/281468/Managing-non-SCID-T-cell-lymphopenia-after-TREC).
- **Flow cytometry signature:**
  - low naive CD45RA+CCR7+ CD4 and CD8 T cells;
  - normal memory T cells;
  - markedly increased naive γδ T cells;
  - increased naive CD4−CD8− αβ T cells;
  - low MAIT cells;
  - normal B, NK and Treg cells;
  - normal antibody responses.
- **TCR repertoire sequencing:** a high fraction of productive TRD rearrangements and a TRAV usage bias are supportive findings.
- **Imaging:** thymic MRI showing hypoplasia.
- **Genetic testing:** exome or genome sequencing, or an IEI gene panel that includes PTCRA (Green on PanelApp). Variant interpretation should be functional where possible, for example by reconstitution in TCRα-deficient Jurkat cells. Truncating variants in the intracellular tail can be neutral, as p.Arg205* is.
- **When to consider it:** the authors state: "Homozygosity for hypomorphic mutations of PTCRA should be considered in patients with isolated autoimmunity."
- **Differential diagnosis:** other causes of low TRECs and non-SCID T lymphopenia, such as 22q11.2 deletion, FOXN1 haploinsufficiency and trisomy 21 ([PMC8179373](https://pmc.ncbi.nlm.nih.gov/articles/PMC8179373)); CD3 subunit deficiencies; and CVID, since P3 and P4 carried CVID diagnoses.
- No standardized diagnostic criteria exist.

---

## 11. Outcome / Prognosis

- Most patients are healthy. Six of 10 were asymptomatic at 2–65 years, including all four found by newborn screening.
- Of the pLOF patients, one died (SARS-CoV-2 pneumonia at 24 years).
- Morbidity includes autoimmunity, progressive pancytopenia, severe enteropathy and lymphoma. One case from the 2025 letter died of plasmablastic lymphoma at 19, but STK4 deficiency confounds that case.
- No survival statistics, quality-of-life measures or validated prognostic biomarkers are available.
- Possible prognostic factors (inferred):
  - Age: symptoms appear from adolescence onward.
  - Autoantibodies, including anti-type I IFN antibodies.
  - Hypomorphic versus null genotype: residual function permits more αβ T cells but still carries a risk of autoimmunity.

---

## 12. Treatment

No disease-specific therapy exists, and there are no trials on ClinicalTrials.gov. Reported management:

| Intervention | NCIT term | Use |
|---|---|---|
| Rituximab | NCIT:C1702 (Rituximab) | P3, severe enteropathy |
| Chemotherapy | NCIT:C15632 (Chemotherapy) | P7, lymphoma |
| Thyroid hormone replacement (inferred standard care for hypothyroidism) | NCIT:C62080 (Levothyroxine) | Not specifically reported |
| Hematopoietic stem cell transplantation | NCIT:C15431 (Hematopoietic Cell Transplantation) | **Not reported** for any patient. The benign course in most patients argues against routine transplant after newborn screening |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Not reported in the retrieved text. Antibody responses were normal |

Other treatment points:
- No gene therapy, RNA therapy or pharmacogenomic data exist.
- Supportive care is managed case by case: treating autoimmunity and infections, and possibly giving COVID-19 vaccination or antivirals given the death from SARS-CoV-2. That last point is my inference, not a published recommendation.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240 (Genetic Counseling)) for consanguineous families and for carriers of p.Asp51Ala in high-frequency populations. Prenatal or preimplantation testing is technically possible, but given the mild phenotype it would rarely be indicated.
- **Secondary prevention:** TREC newborn screening already detects severe cases. Affected people could be monitored for autoimmunity (thyroid function, anti-TPO antibodies, blood counts) and screened for anti-type I IFN autoantibodies. This is suggested by the published data, not a guideline.
- **Tertiary prevention:**
  - Avoid live vaccines until the T-cell phenotype is clarified. This is my inference: BCG-itis occurred only in the STK4-confounded patient.
  - Watch closely for severe viral infection.
- There are no public-health or environmental interventions.

---

## 14. Other Species / Natural Disease

- No naturally occurring PTCRA deficiency has been reported in animals. I did not check OMIA.
- The mouse orthologue is *Ptcra* (MGI:104857; NCBITaxon:10090 (Mus musculus)). I did not retrieve its NCBI Gene ID.
- The pre-TCR's role in β-selection is conserved between mouse and human. However, humans depend on it less than mice do, as shown by the milder human phenotype (PMID 38422122).
- There is no zoonotic relevance.

---

## 15. Model Organisms

**Ptcra knockout mouse** (Fehling et al., Nature 1995, PMID 7596413; [Nature](https://www.nature.com/articles/375795a0)): "αβ, but not γδ, cell development is severely hampered in pre-T-cell-receptor α-gene-deficient mice."

The 2024 paper re-examined these mice over time (PMID 38422122):
- At 4 weeks, double-positive thymocytes were reduced by more than 95%.
- Lymph node CD4+ and CD8+ αβ T cells were 23% and 14% of normal at 4 weeks. This "contrast[s] with the previous report of 5% normal T cells."
- Lymph node CD4+ cells were 39% and 26% of normal at 12 and 24 weeks.
- Circulating CD4+ cells rose from 2% at 4 weeks to 15% at 24 weeks.
- γδ T cells were higher than wild-type at all timepoints, with a 10–20-fold rise in spleen.
- The recovery was driven by memory cells.
- **Recapitulation:** the model reproduces the γδ skewing, naive αβ deficiency and memory-driven recovery. It is more severe than the human disease.

**Human cellular models:**
- Artificial thymic organoids built from patient CD34+ hematopoietic stem cells reproduce the β-selection block.
- TCRα-deficient Jurkat cells (JR3.11) are used to test variant function.

The main limitation of these models is that none captures the late-onset autoimmunity.

---

## Key References

- Materna M, …, Casanova J-L, Béziat V. The immunopathological landscape of human pre-TCRα deficiency: From rare to common variants. *Science* 2024;383:eadh4059. **PMID 38422122**; DOI 10.1126/science.adh4059; [PMC10958617](https://pmc.ncbi.nlm.nih.gov/articles/PMC10958617); [Zenodo](https://zenodo.org/records/10716858).
- Materna M, …, Béziat V. Genotypes truncating the intracellular tail of human pre-TCRα: From amorphic to isomorphic. *J Hum Immun* 2025/2026;2(1):e20250155. DOI 10.70962/jhi.20250155 ([RUPress](https://rupress.org/jhi/article/2/1/e20250155/278478/Genotypes-truncating-the-intracellular-tail-of)); PMID not retrieved.
- Fehling HJ, Krotkova A, Saint-Ruf C, von Boehmer H. *Nature* 1995;375:795–798. **PMID 7596413** ([NGDC record](https://ngdc.cncb.ac.cn/openlb/publication/OLB-PM-07596413)).
- Pang SS, et al. The structural basis for autonomous dimerization of the pre-T-cell antigen receptor. *Nature* 2010;467:844–848. **PMID 20944746** ([Proteopedia](https://proteopedia.org/w/3of6)).
- [PanelApp Australia — PTCRA](https://panelapp-aus.org/panels/238/gene/PTCRA/); [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/PTCRA); [CHOP news release](https://chop.edu/news/international-team-researchers-details-genetic-cause-immune-dysregulatory-disease).

**Gaps:** I did not retrieve the following:
- full cDNA nomenclature for all seven pLOF alleles, which is in the supplementary tables;
- ClinVar or ACMG classifications;
- Orphanet, ICD or MeSH codes;
- the mouse Ptcra NCBI Gene ID;
- HPO terms for "increased γδ T cells" and "autoimmune thyroiditis" (no exact match was found).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 7 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:38422122`: "We describe humans with rare biallelic loss-of-function PTCRA variants impairing pre-TCRα expression … Only a minority of these individuals were sick, with infection, lymphoproliferation, and/or autoimmunity"
  - closest text in source: "We describe humans with rare biallelic loss-of-function PTCRA variants impairing pre-α T cell receptor (pre-TCRα) expression"
- `PMC:PMC10958617`: "We describe humans with rare biallelic loss-of-function PTCRA variants impairing pre-TCRα expression … Only a minority of these individuals were sick, with infection, lymphoproliferation, and/or autoimmunity"
  - closest text in source: "We describe humans with rare biallelic loss-of-function PTCRA variants impairing pre-α T cell receptor (pre-TCRα) expression"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 51 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 9 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0042101` (3 mentions) - the report calls it "T cell receptor complex", "Subcellular site:** the plasma membrane pre-TCR complex"; GO calls it **T cell receptor complex**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0005403` (2 mentions) - the report calls it "T lymphocytopenia", "Decreased total T cell count"; HP calls it **Decreased total T cell count**, and lists "T lymphocytopenia" among its other names
- `HP:0031397` (2 mentions) - the report calls it "Decreased proportion of naive T cells", "Decreased naive T cell proportion"; HP calls it **Decreased naive T cell proportion**, and lists "Decreased proportion of naive T cells" among its other names
- `HP:0002242` (2 mentions) - the report calls it "Enteropathy", "Abnormal intestine morphology"; HP calls it **Abnormal intestine morphology**, and lists "Enteropathy" among its other names
- `HP:0031545` (3 mentions) - the report calls it "Decreased T cell receptor excision circle", "Abnormally low T cell receptor excision circle level"; HP calls it **Abnormally low T cell receptor excision circle level**
- `HP:0000778` (2 mentions) - the report calls it "Thymic hypoplasia", "Hypoplasia of the thymus"; HP calls it **Hypoplasia of the thymus**, and lists "Thymic hypoplasia" among its other names
- `HP:0003829` (2 mentions) - the report calls it "Incomplete penetrance", "Typified by incomplete penetrance"; HP calls it **Typified by incomplete penetrance**, and lists "Incomplete penetrance" among its other names
- `HP:4000039` (3 mentions) - the report calls it "Decreased mucosal-associated invariant T cell count", "Decreased mucosal-associated invariant T cell proportion"; HP calls it **Decreased mucosal-associated invariant T cell proportion**
- `MONDO:0015517` (3 mentions) - the report calls it "Common variable immunodeficiency (MONDO)", "common variable immunodeficiency"; MONDO calls it **common variable immunodeficiency**
- `CL:0000940` (2 mentions) - the report calls it "mucosal invariant T cell", "mucosal-associated invariant T cell"; CL calls it **mucosal-associated invariant T cell**, and lists "mucosal invariant T cell" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0005403` - called "T lymphocytopenia", "Decreased total T cell count"
- `HP:0031397` - called "Decreased proportion of naive T cells", "Decreased naive T cell proportion"
- `HP:0002242` - called "Enteropathy", "Abnormal intestine morphology"
- `HP:0031545` - called "Decreased T cell receptor excision circle", "Abnormally low T cell receptor excision circle level"
- `HP:0000778` - called "Thymic hypoplasia", "Hypoplasia of the thymus"
- `HP:0003829` - called "Incomplete penetrance", "Typified by incomplete penetrance"
- `HP:4000039` - called "Decreased mucosal-associated invariant T cell count", "Decreased mucosal-associated invariant T cell proportion"
- `MONDO:0015517` - called "Common variable immunodeficiency (MONDO)", "common variable immunodeficiency"
- `GO:0042101` - called "T cell receptor complex", "Subcellular site:** the plasma membrane pre-TCR complex"
- `CL:0000940` - called "mucosal invariant T cell", "mucosal-associated invariant T cell"
- `NCIT:C15431` - called "Hematopoietic Stem Cell Transplantation", "Hematopoietic Cell Transplantation"
- `NCIT:C121331` - called "Intravenous Immunoglobulin", "Intravenous Immunoglobulin Therapy"
- `NCIT:C15240` - called "Genetic counseling", "Genetic Counseling"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:104857` (2 mentions)
- `OMIM:620931` (1 mention)