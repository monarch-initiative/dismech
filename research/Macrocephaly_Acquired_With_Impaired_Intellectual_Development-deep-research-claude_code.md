---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:44:40.003350'
end_time: '2026-12-24T16:53:09.584016'
duration_seconds: 509.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Macrocephaly, Acquired, With Impaired Intellectual Development
  mondo_id: MONDO:0032658
  category: Mendelian
  causal_genes: NFIB
  omim_id: OMIM:618286
  synonyms: MACID; NFIB-related developmental disorder; NFIB haploinsufficiency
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
  web_search_requests: 19
  num_turns: 29
  total_cost_usd: 2.038219485
  session_id: 0876e104-f5b2-4303-9ed0-b768d703a329
  stop_reason: end_turn
  tool_calls: 48
  retrieval_calls: 48
  assistant_text_blocks: 13
citation_count: 20
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 1
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMC:PMC10091694
  - PMID:31730271
  relevance_assessed: 7
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 14
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 11
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032658
    reported_labels:
    - macrocephaly, acquired, with impaired intellectual development
    - Disease
    ontology_label: macrocephaly, acquired, with impaired intellectual development
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Macrocephaly, Acquired, With Impaired Intellectual Development
- **MONDO ID:** MONDO:0032658 (if available)
- **Causal gene(s):** NFIB
- **OMIM:** OMIM:618286
- **Synonyms:** MACID; NFIB-related developmental disorder; NFIB haploinsufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Macrocephaly, Acquired, With Impaired Intellectual Development** covering all of the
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

I'll research this disease. Let me first load the search tools I need.

Let me fetch the primary paper and key database entries in parallel.

The PMC article is gated. Let me try Europe PMC full text and other sources.

Good progress. Let me get the humandiseasegenes.nl NFIB summary (excellent frequency data) and the NFI-family function review, plus try the primary paper via another route.

Let me get the PubMed abstracts and NCBI Gene record (ncbi.nlm.nih.gov worked before).

The web search engine is extracting from the gated sources. Let me run targeted searches to pull specific details.

Let me fetch the ClinGen dosage page and OMIM NCBI mirror.

Let me nail down the mouse model, ClinGen score, and OMIM clinical synopsis details.

Let me get the specific phenotype-frequency table details and facial features.

Let me try to fetch the 2023 follow-up paper (open repository PDF).

I have strong clinical detail now. Let me verify a batch of ontology term IDs so I can cite accurate CURIEs.

Let me verify one more cluster of ontology IDs, then write the report.

I now have enough verified material to write the report. Noting that OMIM, PMC (main paper), ClinGen, SFARI, and several other primary pages were blocked by the proxy or captcha in this session; where that limited me I relied on search-engine extractions of those sources and the one follow-up paper (Marinella 2023) I could fetch, and I flag the resulting gaps.

---

# Research Report: Macrocephaly, Acquired, with Impaired Intellectual Development (MACID)

**Interpretation note:** This report covers the NFIB-related disorder indexed as `MONDO:0032658`, OMIM #618286 (MACID), caused by haploinsufficiency of **NFIB** (Nuclear Factor I B; `HGNC:7785`, NCBI Gene 4781, Ensembl ENSG00000147862, UniProt O00712, gene OMIM *600728). The causal gene is **NFIB**, a nuclear factor I–family transcription factor on chromosome 9p; it is distinct from the clinically overlapping disorders caused by its paralogs *NFIA* and *NFIX*. The disease name's word "acquired" refers to the **postnatal** evolution of macrocephaly (normal head size at birth that enlarges after birth), not to a non-genetic acquisition.

**Evidence base / source type:** The disease is defined almost entirely from **human clinical genetics** — a single founding cohort (Schanze et al., 2018, PMID 30388402) plus small follow-up case reports (Barrus et al., 2020; Marinella et al., 2023, PMID via DOI 10.1002/ajmg.a.63018) and a review of the NFI gene family (Zenker et al., 2019, PMID 31730271). Mechanistic data are from **mouse models** and **developmental-neuroscience** studies of NFIB; the human mechanism is inferred from these.

---

## 1. Disease Information

**Overview.** MACID is a rare autosomal dominant neurodevelopmental disorder characterized by postnatal (acquired) macrocephaly together with borderline-to-mild impaired intellectual development, with variable motor and speech delay, hypotonia, behavioral abnormalities (ADHD, autism spectrum features), facial dysmorphism, and variable structural brain anomalies — most often of the corpus callosum. It is caused by haploinsufficiency of NFIB. ([MalaCards](https://www.malacards.org/card/macrocephaly_acquired_with_impaired_intellectual_development); [KEGG H02652](https://www.kegg.jp/entry/H02652); [MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))

**Key identifiers:**
- **OMIM:** 618286 (phenotype); *600728 (NFIB gene)
- **MONDO:** `MONDO:0032658 (macrocephaly, acquired, with impaired intellectual development)` (confirmed via MedGen cross-reference and Monarch Initiative) ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))
- **MedGen UID:** 1648471; **UMLS:** C4748993
- **KEGG DISEASE:** H02652
- **ICD-10 / ICD-11:** No MACID-specific code was retrievable; it would fall under generic codes for macrocephaly/intellectual disability. *(Not confirmed in this session.)*
- **Orphanet:** No dedicated Orphanet entry was found in the MedGen cross-references ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471)). *(Not confirmed.)*
- **MeSH:** No MACID-specific MeSH descriptor identified. *(Not confirmed.)*

**Synonyms / alternative names:** MACID; "Macrocephaly, acquired, with mental retardation" (older OMIM-style synonym); NFIB haploinsufficiency / NFIB-related (developmental) disorder. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))

**Data derivation:** Disease-level, aggregated from published clinical genetics cohorts and curated resources (OMIM/MedGen/MONDO/KEGG) — not from individual EHR data.

---

## 2. Etiology

**Primary cause (genetic).** MACID is a **monogenic, autosomal dominant** disorder caused by **loss of one functional copy of NFIB** (haploinsufficiency). Schanze et al. concluded "haploinsufficiency of NFIB causes ID with macrocephaly" ([Schanze 2018, PMID 30388402](https://pubmed.ncbi.nlm.nih.gov/30388402/); [cohort summaries](https://www.malacards.org/card/macrocephaly_acquired_with_impaired_intellectual_development)). The genetic lesion is either (a) a **heterozygous microdeletion** of 9p23-p22.2 encompassing NFIB, or (b) an **intragenic loss-of-function or dysfunctional variant** (nonsense, frameshift, splice, or transcription-reducing missense) (see §4).

**Risk factors.**
- *Genetic:* The only established causal factor is the NFIB variant itself. No susceptibility loci or validated modifier genes have been reported for MACID specifically. NFIB is a **strongly loss-of-function-constrained gene** in population data (observed/expected LoF ≈ 0.07 per GeneBe's rendering of gnomAD constraint), consistent with haploinsufficiency intolerance ([GeneBe NFIB](https://genebe.net/gene/hg38/NFIB)).
- *Environmental:* None identified. There is no known environmental, infectious, or lifestyle risk factor — this is a constitutional genetic disorder.

**Protective factors.** None described (genetic or environmental). Not applicable to a dominant haploinsufficiency disorder.

**Gene–environment interactions.** None reported. Variable expressivity and apparently reduced penetrance have been described (Marinella et al. noted features in a transmitting parent and invoked "variable expressivity" and "low penetrance"), but no environmental modifier is implicated ([Marinella 2023, PMC10091694](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/)).

---

## 3. Phenotypes

The phenotype spectrum is drawn from the founding cohort (18 individuals; Schanze 2018), the NFI-family review (Zenker 2019), and follow-up reports. Note: a full per-feature frequency table from Schanze Table 2 could **not** be retrieved in this session; frequencies below are given where search extraction or the accessible follow-up provided them, and otherwise marked qualitative.

**Neurodevelopmental / nervous system**
- **Impaired intellectual development** — core feature; severity **borderline to mild**. OMIM-derived summary: borderline (2) or mild (6) among the point-variant subset, with speech delay in all. Suggested term: `HP:0001249 (Intellectual disability)` (and in young children `HP:0001263 (Global developmental delay)`). ([cohort/OMIM extraction](https://www.omim.org/entry/618286); HPO IDs confirmed via [HPO](https://iegext02.helmholtz-munich.de/phenodis/))
- **Speech/language delay** — very frequent (reported in all point-variant patients in the OMIM summary); delayed articulatory and language development. Suggested: HP delayed speech and language development *(label; HP ID not verified this session)*.
- **Motor delay** — frequent. (Marinella proband: head control 9 mo, sitting 18 mo, independent walking 26 mo.) ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Hypotonia / decreased muscle tone** — recurrent. Suggested: `HP:0001252 (Hypotonia)`. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))
- **Behavioral abnormalities** — ADHD/attention deficit, autism spectrum disorder, aggression, anxiety, impulsivity. ClinGen summary: "variable neurodevelopmental phenotypes, including muscular hypotonia, motor and speech delay, attention deficit disorder, autism spectrum disorder, and behavioural abnormalities." Suggested: `HP:0000729 (Autistic behavior)`, HP attention deficit hyperactivity disorder *(label; ID not verified)*. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))
- **Seizures** — reported in some individuals (listed among HPO features for the disease). Suggested: HP seizure *(label)*. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))

**Craniofacial / growth**
- **Macrocephaly, postnatal/acquired** — the defining, most frequent presenting feature ("individuals most frequently presented with macrocephaly"). Head circumference is typically normal at birth; of 3 patients with prenatal head-circumference data, only 1 had borderline macrocephaly — supporting a **postnatal** onset. Suggested: `HP:0000256 (Macrocephaly)`. ([cohort/OMIM extraction](https://www.omim.org/entry/618286); [ClinGen/MalaCards summaries](https://www.malacards.org/card/macrocephaly_acquired_with_impaired_intellectual_development))
- **Facial dysmorphism** — high forehead / broad forehead, frontal bossing, high anterior hairline, sparse and fine eyebrows, blepharophimosis, downslanting palpebral fissures, narrow nasal bridge, anteverted nares, long philtrum (long, smooth), thin upper-lip vermilion, long face, micro-retrognathia. Marinella et al. named the "most distinct" features as broad forehead, high anterior hairline, sparse eyebrows, anteverted nares, long smooth philtrum, and thin upper vermilion, "highly similar" to Schanze 2018. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471); [Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))

**Brain structure (variable)**
- **Corpus callosum anomalies** — dysgenesis, hypoplasia/thinning, or complete agenesis; Probst bundles. In the cohort, corpus callosum anomalies appeared in ~5/11 with MRI data, with 2 showing complete agenesis. Suggested: `HP:0001274 (Agenesis of corpus callosum)` and HP thin corpus callosum *(label)*. ([cohort extraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218805); HP:0001274 confirmed via [MedGen/Monarch](https://ncbi.nlm.nih.gov/medgen/C0175754))
- **Ventriculomegaly** — reported. Suggested: HP ventriculomegaly *(label)*. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))
- **Periventricular nodular heterotopia (PNH)** — reported in the Marinella proband; the authors suggested NFIB haploinsufficiency "should be considered in the differential diagnosis of individuals with PNH." ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- Other individually reported findings: arachnoid cyst, small posterior fossa, dysmorphic corpus callosum; spinal findings (thoracic syringomyelia, stretched filum terminale, tethered cord) in one proband. ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))

**Genitourinary / other**
- **Unilateral cryptorchidism** — reported in at least one patient. ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471); [KEGG H02652](https://www.kegg.jp/entry/H02652))
- Individual reports: preauricular tag/pit, small ventricular septal defect, inguinal hernia, recurrent UTIs/bladder dysfunction (not established as recurrent syndrome features). ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))

**Onset / severity / progression (per-phenotype):** Onset is **congenital-to-early-childhood** for the neurodevelopmental features; macrocephaly is **postnatal and then stable/non-progressive**. Overall severity is **mild**, and the course is non-progressive (static encephalopathy pattern). Structural brain anomalies are congenital and static.

**Quality-of-life impact:** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) were found. Expected impact is from mild ID, learning/behavioral needs, and in a minority, seizures or motor issues — generally compatible with semi-independent functioning. *(No formal QoL study located.)*

---

## 4. Genetic / Molecular Information

**Causal gene:** **NFIB** — Nuclear Factor I B; `HGNC:7785`; NCBI Gene 4781; Ensembl ENSG00000147862; UniProt O00712; gene OMIM *600728; cytogenetic location **9p23-22.3** (microdeletions mapped to 9p23-p22.2). ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471); [GeneBe](https://genebe.net/gene/hg38/NFIB); [ClinGen dosage HGNC:7785](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:7785))

**Pathogenic variants (from Schanze 2018 and follow-ups):**
- **Copy-number / deletions:** 10 individuals with **overlapping microdeletions of 9p23-p22.2, ranging 225 kb to 4.3 Mb** (NFIB ± neighboring genes). A ~232 kb deletion (hg19 chr9:14,107,008–14,339,185) in the Marinella family and a 92 kb intragenic deletion (Barrus) also reported. ([cohort extraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218805); [Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Intragenic/point variants** (OMIM tally: 8 patients from 7 families — 3 nonsense, 1 frameshift, 3 missense; search-extracted ClinGen/SFARI list adds a splice variant):
  - Nonsense: **c.109C>T (p.Arg37\*)** de novo; **c.265C>T (p.Arg89\*)** (recurrent — also reported de novo by Barrus 2020)
  - Frameshift: **c.1063_1076del (p.Ile355SerfsTer48)** de novo; **c.758_759insTG (p.Met253IlefsTer26)** maternally inherited
  - Splice: **c.806+1G>A** de novo (originally from the Iossifov autism dataset)
  - Missense (×3): shown to **significantly reduce NFIB transcriptional activity** in luciferase assays (functionally loss-of-function). ([ClinGen/SFARI/OMIM extractions](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:7785); [SFARI NFIB](https://gene.sfari.org/database/human-gene/NFIB))
- **ACMG/AMP classification:** Truncating variants and whole-gene deletions in a constrained gene are generally pathogenic/likely pathogenic; verify specific calls in ClinVar. *(Per-variant ClinVar classifications not directly retrieved this session.)*
- **Allele frequency:** NFIB LoF variants are essentially absent/depleted in population databases (strong gnomAD constraint, o/e ≈ 0.07) ([GeneBe](https://genebe.net/gene/hg38/NFIB)).
- **Origin:** **Germline**; predominantly **de novo**, with occasional inheritance (variable expressivity/reduced penetrance). No somatic-disease role in MACID.
- **Functional consequence:** **Loss of function / haploinsufficiency** (not gain-of-function or dominant-negative — unlike certain NFIX variants that cause dominant-negative Marshall-Smith syndrome). ([GeneBe](https://genebe.net/gene/hg38/NFIB); [Zenker 2019, PMID 31730271](https://pubmed.ncbi.nlm.nih.gov/31730271/))

**Modifier genes:** In contiguous 9p deletions, co-deleted neighboring genes may modify the phenotype, but no specific modifier is established.

**Epigenetic information / methylation episignature:** None established for NFIB/MACID in retrieved sources. *(Not available.)*

**Chromosomal abnormalities:** The 9p23-p22.2 interstitial microdeletions are the principal large-scale lesion; detectable by chromosomal microarray/array-CGH and confirmable by FISH. ([cohort extraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218805); [Marinella 2023 FISH BAC RP11-1147E20](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))

---

## 5. Environmental Information

**Not applicable.** MACID is a constitutional single-gene disorder with no established environmental, lifestyle, toxic, or infectious contributing factors. No CTD/TOXNET/NHANES-type associations are relevant.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain** (mouse-demonstrated steps marked; human steps are inferred):

1. A heterozygous NFIB lesion (9p microdeletion, nonsense/frameshift/splice, or activity-reducing missense) **reduces functional NFIB to ~50%** → **NFIB haploinsufficiency**. *(Human; luciferase assays confirm missense LoF — Schanze 2018.)*
2. Reduced NFIB **leads to** prolonged self-renewal of cortical progenitors (radial glia) and a **delayed cell-cycle exit** → the normal switch from proliferation toward differentiation is postponed. *(Demonstrated in conditional-knockout mouse cortex.)*
3. Prolonged progenitor expansion / delayed neurogenesis and gliogenesis **results in** an **enlarged cerebral cortex** (increased cortical length and width; ~10% increase in brain volume) with otherwise preserved architecture and interhemispheric connectivity. *(Mouse — MRI/histology.)*
4. Cortical/brain enlargement **leads to** the clinical **postnatal macrocephaly**. *(Inferred link human↔mouse; the authors "frame the cortical enlargement as a direct link between NFIB haploinsufficiency and macrocephaly.")*
5. **Branch:** Reduced NFIB **impairs** midline/callosal glial development and NFIB-dependent gliogenesis **→** variable **corpus callosum dysgenesis/agenesis, Probst bundles**, and other structural anomalies (PNH in one case). *(Mouse Nfib-null shows callosal agenesis; human variable.)*
6. **Branch:** Altered cortical neurogenesis/differentiation **→** **impaired intellectual development, developmental delay, and behavioral phenotype** (ASD/ADHD features). *(Inferred.)*

([Schanze 2018 extraction](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30358-6); [Betancourt et al. 2014, PMID 23749646](https://pubmed.ncbi.nlm.nih.gov/23749646/))

**Molecular pathways / protein function.** NFIB is a **site-specific DNA-binding transcription factor** of the NFI/CTF family (NFIA, NFIB, NFIC, NFIX) that binds the palindromic consensus TTGGC(N₅)GCCAA and acts as transcriptional **activator or repressor**, typically as homo- or heterodimers; UniProt describes it as a **transcriptional activator of GFAP, essential for proper brain development**. Suggested GO: `GO:0003700 (DNA-binding transcription factor activity)`. ([Protein Atlas NFIB](https://www.proteinatlas.org/ENSG00000147862-NFIB/summary/gene); [GeneCards NFIB](https://www.genecards.org/card/NFIB))

**Cellular processes.** NFIB governs the **neurogenesis-to-gliogenesis transition**, neural stem cell / radial glia differentiation, neuronal migration, and glial fate specification; strongly expressed in radial glia and corticofugal neurons through cortical development. Suggested GO: `GO:0042063 (gliogenesis)`, `GO:0021987 (cerebral cortex development)`, `GO:0014009 (glial cell proliferation)`, `GO:0021780 (glial cell fate specification)`. Suggested cell type: `CL:0000681 (radial glial cell)`. ([Betancourt 2014, PMID 23749646](https://pubmed.ncbi.nlm.nih.gov/23749646/); GO/CL IDs confirmed via [ZFIN/GO](https://zfin.org/GO:0042063), [Protein Atlas](https://www.proteinatlas.org/ENSG00000147862-NFIB/summary/gene))

**Downstream targets.** GFAP (glial marker) is a known NFIB transcriptional target; NFIB is required in a gene-dosage-sensitive manner for late fetal lung maturation, forebrain/corpus-callosum formation, precerebellar pontine development, and gliogenesis. ([UniProt O00712 / GeneCards](https://www.genecards.org/card/NFIB))

**Metabolic / immune / biochemical:** No metabolic, immune, or enzymatic defect is implicated — the mechanism is developmental-transcriptional, not metabolic. **Not applicable** for those categories.

**Molecular profiling / advanced technologies:** The key functional-genomics evidence is the **cortex-specific conditional knockout mouse** (see §15). No human single-cell, spatial, proteomic, or metabolomic MACID datasets were located.

**Upstream vs downstream:** NFIB loss is the **upstream** initiator; prolonged progenitor proliferation and impaired gliogenesis are **intermediate**; macrocephaly, callosal anomalies, ID, and behavioral features are **downstream** clinical readouts.

---

## 7. Anatomical Structures Affected

- **Organ/system level — primary:** Central nervous system, principally the **cerebral cortex** (enlargement) and **corpus callosum** (dysgenesis/agenesis); lateral **ventricles** (ventriculomegaly). Cranium (macrocephaly). Body system: **nervous system**. ([cohort extraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218805); [MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))
- **Secondary / occasional:** Spinal cord (syringomyelia, tethered cord — individual case), genitourinary (cryptorchidism), cardiac (VSD — individual case). ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Tissue/cell level:** Neuroectoderm-derived **neural progenitors / radial glia** and **glial cells** (gliogenesis), and cortical **neurons**. Suggested: `CL:0000681 (radial glial cell)`. ([Betancourt 2014, PMID 23749646](https://pubmed.ncbi.nlm.nih.gov/23749646/))
- **Subcellular level:** NFIB is a **nuclear** transcription factor; the relevant compartment is the nucleus/chromatin. Suggested GO cellular component: nucleus *(label; specific GO:nucleus ID not verified this session)*.
- **Localization / lateralization:** Brain involvement is **bilateral**; macrocephaly is symmetric. Individual anomalies (e.g., arachnoid cyst) may be unilateral. UBERON term for cerebral cortex not verified in-session, so no CURIE given.

---

## 8. Temporal Development

- **Onset:** Neurodevelopmental features are **congenital/infantile** (early developmental and motor/speech delay). **Macrocephaly is postnatal** ("acquired"): normal head size at birth with later enlargement — of 3 with prenatal head-circumference data, only 1 borderline. Onset pattern is **insidious/chronic** (static developmental disorder, not acute). ([cohort/OMIM extraction](https://www.omim.org/entry/618286))
- **Progression:** **Non-progressive / static.** Brain structural anomalies are congenital; macrocephaly stabilizes along a high centile. No neurodegenerative course reported.
- **Duration:** Lifelong (chronic constitutional disorder).
- **Remission / critical periods:** No remission concept applies. The biologically critical window is **fetal/perinatal cortical neurogenesis-gliogenesis** (mechanistically), with early childhood the window for developmental/behavioral intervention.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant.** ([MalaCards](https://www.malacards.org/card/macrocephaly_acquired_with_impaired_intellectual_development))
- **Origin of variants:** Predominantly **de novo**; occasional **inherited** cases (e.g., maternally transmitted frameshift; the Marinella family deletion present in an affected mother). ([ClinGen/SFARI extraction](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:7785); [Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Penetrance / expressivity:** **Variable expressivity** and apparently **reduced/low penetrance** have been invoked for inherited cases; e.g., the transmitting mother in Marinella had milder/variable features, and one proband notably lacked macrocephaly ("contrary to what previously observed"). ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** No data reported; not relevant (dominant, mostly de novo). Carrier screening is not applicable.
- **Epidemiology:** **Ultra-rare.** No prevalence or incidence figures exist; fewer than ~20 individuals were in the founding cohort, with scattered later case reports. No sex predilection established (both sexes affected); no geographic clustering (Barrus 2020 noted the first Latino cases, i.e., broad ancestry distribution). ([cohort summaries](https://www.malacards.org/card/macrocephaly_acquired_with_impaired_intellectual_development); Barrus 2020)

---

## 10. Diagnostics

- **Genetic testing (definitive):**
  - **Chromosomal microarray (CMA) / array-CGH** — detects the 9p23-p22.2 microdeletions (first-tier for the deletion subset). ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
  - **FISH** — confirmation of deletions (e.g., BAC RP11-1147E20). ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
  - **Exome/genome sequencing (WES/WGS) or NGS gene panels** — detect intragenic nonsense/frameshift/splice/missense variants; most MACID discoveries came from ID/neurodevelopmental sequencing cohorts. ([Schanze 2018](https://pubmed.ncbi.nlm.nih.gov/30388402/))
  - **Single-gene sequencing + deletion/duplication analysis** — two GTR tests are registered for this condition ("Deletion/duplication analysis" and "Sequence analysis of the entire coding region"). ([MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471))
  - Karyotyping, mtDNA testing, and repeat-expansion testing are **not** indicated.
- **Imaging:** **Brain MRI** is key — assesses corpus callosum (dysgenesis/agenesis/Probst bundles), ventricular size, heterotopia, posterior fossa; spinal MRI where indicated. ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/)). Serial **head-circumference** measurement documents postnatal macrocephaly.
- **Functional/electrophysiology/biopsy:** EEG if seizures (often normal); no diagnostic biopsy, biomarker, or metabolic assay exists.
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential includes the paralogous **NFIA-related disorder** (macrocephaly, CNS malformation, urinary-tract anomalies) and **NFIX-related disorders** (Malan/Sotos-like overgrowth; Marshall-Smith syndrome), plus other macrocephaly-ID/overgrowth syndromes (e.g., PTEN-related). NFI-gene variants should be considered in individuals with ID and brain overgrowth/macrocephaly. ([Zenker 2019, PMID 31730271](https://pubmed.ncbi.nlm.nih.gov/31730271/))
- **Screening:** No newborn/carrier screening program exists (ultra-rare dominant disorder).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No increased mortality or reduced life expectancy has been reported; macrocephaly is non-progressive and there is no organ-failure course. *(No formal survival data — inferred from case series without reported deaths.)*
- **Morbidity/function:** Driven by **mild intellectual disability**, learning/behavioral needs (ADHD/ASD features), and, in a subset, seizures or motor issues. Overall functional outlook is relatively favorable (borderline-to-mild cognitive impairment). ([cohort/OMIM extraction](https://www.omim.org/entry/618286))
- **Complications:** Behavioral/psychiatric (anxiety, panic attacks reported in an adult), seizures in some; individual cases with spinal cord pathology requiring surgery. ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Prognostic factors / biomarkers:** None validated. Genotype–phenotype correlation is still undefined — authors repeatedly state "further data are needed to determine genotype-phenotype relationships." ([Zenker 2019](https://pubmed.ncbi.nlm.nih.gov/31730271/); [Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- No standardized QoL outcome data located.

---

## 12. Treatment

**No disease-specific or molecularly targeted therapy exists.** Management is **supportive and symptom-directed**:
- **Developmental/rehabilitative:** early intervention, physical therapy, occupational therapy, speech-language therapy, special education. Suggested NCIT: NCIT physical therapy / occupational therapy / speech therapy *(labels; NCIT IDs not verified this session)*.
- **Behavioral/psychiatric:** management of ADHD, autism-spectrum features, aggression/anxiety (behavioral therapy ± standard pharmacotherapy as clinically indicated).
- **Neurological:** anti-seizure medication where seizures occur; neurosurgical management of specific structural complications (e.g., cord de-tethering in one reported proband). ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Surveillance:** developmental monitoring, head-circumference tracking, brain (± spinal) MRI as indicated.
- **Genetic counseling** (autosomal dominant; mostly de novo but inherited cases documented).

**Pharmacogenomics, gene/cell/RNA therapy, immunotherapy, targeted therapy, experimental trials (NCT):** None identified for MACID. No registered disease-specific clinical trials were found.

---

## 13. Prevention

- **Primary prevention:** None possible (constitutional de novo genetic disorder).
- **Secondary/tertiary prevention:** Early developmental intervention and surveillance (behavioral, seizure, structural complications) to optimize function and detect complications.
- **Genetic screening/counseling:** For families with an identified variant, **cascade testing** and options such as **prenatal diagnosis / preimplantation genetic testing** are theoretically available; recurrence risk is up to 50% for an affected/transmitting parent but low (gonadal-mosaicism level) for de novo cases. Counseling must account for **variable expressivity and reduced penetrance**. ([Marinella 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/))
- **Immunization / public-health / environmental interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs:** NFIB is highly conserved; a mouse ortholog (*Nfib*) is well characterized (see §15). *(Exact NCBI Gene IDs for non-human orthologs not verified this session.)*
- **Natural/spontaneous disease in other species:** No naturally occurring animal disease equivalent to MACID was located (no OMIA entry retrieved). **Not applicable / not available.**
- **Comparative biology:** NFI-family function in cortical neurogenesis-to-gliogenesis is evolutionarily conserved across vertebrates (studied in mouse, zebrafish, chick). ([Betancourt 2014, PMID 23749646](https://pubmed.ncbi.nlm.nih.gov/23749646/); [GO wiki CHICK:NFIB](https://gowiki.tamu.edu/wiki/index.php/CHICK:NFIB))
- **Zoonotic/transmission:** Not applicable (genetic, non-communicable).

---

## 15. Model Organisms

- **Mouse (*Mus musculus*) — the principal model** *(NCBITaxon ID not verified this session)*:
  - **Global *Nfib* knockout:** **perinatally lethal**, largely due to defective lung maturation, and shows **callosal agenesis** and forebrain/midline glial defects — establishing NFIB's dosage-sensitive role in brain and lung development. ([Betancourt 2014, PMID 23749646](https://pubmed.ncbi.nlm.nih.gov/23749646/); [Zenker 2019](https://pubmed.ncbi.nlm.nih.gov/31730271/))
  - **Dorsal-telencephalon conditional knockout** (Nfib-flox; **Emx1-iCre**; tdTomato reporter), generated by Schanze et al. to bypass lethality: homozygous conditional KO mice are **viable postnatally** and show a **significantly enlarged cerebral cortex** (increased cortical length and width at P10, P15, P25, P110; ~10% increase in brain volume) with **preserved overall brain structure and interhemispheric connectivity**; cortical progenitors **self-renew longer**, with **delayed neurogenesis and gliogenesis**. This directly models the human macrocephaly. ([Schanze 2018 extraction](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30358-6))
- **Model type:** Mammalian, genetic (knockout / conditional knockout). Evidence class: **in vivo model organism**.
- **Phenotype recapitulation:** Strong for **macrocephaly/cortical enlargement**; the conditional model specifically recapitulates the brain-overgrowth mechanism. **Limitations:** global KO lethality prevents studying the postnatal brain; the mouse model focuses on cortical size and does not fully capture the human behavioral/cognitive spectrum or variable callosal/facial features.
- **Other NFI-family models:** *Nfia*, *Nfib*, *Nfix* conditional and compound mutants (Emx1-Cre) show **additive, dosage-dependent** cortical phenotypes; triple knockouts are neonatally lethal, so compound double-knockouts are studied — underscoring overlapping NFI function. ([NFI compound-mutant work](https://www.biorxiv.org/content/10.64898/2025.12.27.696675v1.full); [Zenker 2019](https://pubmed.ncbi.nlm.nih.gov/31730271/))
- **Resources:** MGI would be the reference database for *Nfib* alleles. *(Specific MGI allele IDs not retrieved this session.)*

---

## Summary of Key Ontology Term Suggestions (verified this session)

| Concept | CURIE | Label |
|---|---|---|
| Disease | `MONDO:0032658` | macrocephaly, acquired, with impaired intellectual development |
| Causal gene | `HGNC:7785` | NFIB |
| Macrocephaly | `HP:0000256` | Macrocephaly |
| Intellectual disability | `HP:0001249` | Intellectual disability |
| Global developmental delay | `HP:0001263` | Global developmental delay |
| Hypotonia | `HP:0001252` | Hypotonia |
| Agenesis of corpus callosum | `HP:0001274` | Agenesis of corpus callosum |
| Autistic behavior | `HP:0000729` | Autistic behavior |
| TF activity | `GO:0003700` | DNA-binding transcription factor activity |
| Gliogenesis | `GO:0042063` | gliogenesis |
| Cerebral cortex development | `GO:0021987` | cerebral cortex development |
| Glial cell proliferation | `GO:0014009` | glial cell proliferation |
| Glial cell fate specification | `GO:0021780` | glial cell fate specification |
| Radial glial cell | `CL:0000681` | radial glial cell |

*(HP IDs for speech delay, ADHD, ventriculomegaly, thin corpus callosum, and seizure, plus UBERON cerebral-cortex and NCBITaxon mouse IDs, were not verified in-session and are left as labels only to avoid guessing.)*

---

## Principal Sources

- Schanze I, et al. **NFIB Haploinsufficiency Is Associated with Intellectual Disability and Macrocephaly.** *Am J Hum Genet.* 2018;103(5):752–768. PMID 30388402; DOI 10.1016/j.ajhg.2018.10.006. [[cell.com]](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30358-6) [[PubMed]](https://pubmed.ncbi.nlm.nih.gov/30388402/)
- Marinella G, et al. **Further characterization of NFIB-associated phenotypes: Report of two new individuals.** *Am J Med Genet A.* 2023. DOI 10.1002/ajmg.a.63018. [[PMC10091694]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10091694/)
- Zenker M, et al. **Variants in nuclear factor I genes influence growth and development.** *Am J Med Genet C.* 2019;181(4):611–626. PMID 31730271. [[PubMed]](https://pubmed.ncbi.nlm.nih.gov/31730271/)
- Betancourt J, et al. **Nuclear Factor One B regulates neural stem cell differentiation and axonal projection of corticofugal neurons.** *J Comp Neurol.* 2014. PMID 23749646. [[PubMed]](https://pubmed.ncbi.nlm.nih.gov/23749646/)
- [MedGen 1648471](https://www.ncbi.nlm.nih.gov/medgen/1648471) · [KEGG H02652](https://www.kegg.jp/entry/H02652) · [MalaCards MACID](https://www.malacards.org/card/macrocephaly_acquired_with_impaired_intellectual_development) · [OMIM 618286](https://www.omim.org/entry/618286) · [ClinGen dosage HGNC:7785](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:7785) · [SFARI NFIB](https://gene.sfari.org/database/human-gene/NFIB) · [GeneBe NFIB](https://genebe.net/gene/hg38/NFIB) · [Protein Atlas NFIB](https://www.proteinatlas.org/ENSG00000147862-NFIB/summary/gene) · [GeneCards NFIB](https://www.genecards.org/card/NFIB)

**Retrieval limitations (this session):** OMIM (618286/600728), the PMC/Cell full text of Schanze 2018, PubMed abstract pages, NCBI Gene, ClinGen, SFARI, and humandiseasegenes.nl were blocked by the agent proxy or by captcha/login; content attributed to them above was obtained via search-engine text extraction rather than direct page reads. The one primary paper I could fetch directly was Marinella 2023 (PMC10091694). A precise per-feature frequency table from Schanze 2018 (Table 2) and the exact ClinGen haploinsufficiency score (likely "sufficient evidence," score 3, given the curation) could not be confirmed directly and should be verified against the primary sources.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC10091694` *(abstract only)*: "should be considered in the differential diagnosis of individuals with PNH."
  - closest text in source: "Here we report on two new individuals carrying a microdeletion in the chromosomal region 9p23-p22.3 containing NFIB"
- `PMID:31730271` *(abstract only)*: "further data are needed to determine genotype-phenotype relationships."
  - closest text in source: "NFIX duplications are associated with a phenotype opposite to that of haploinsufficiency, characterized by short stature, small head circumference, and delayed bone age"
- `PMC:PMC10091694` *(abstract only)*: "further data are needed to determine genotype-phenotype relationships."
  - Text part not found as substring: 'further data are needed to determine genotype-phenotype relationships.' (note: only abstract available for PMID:36321570, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 13 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032658` (3 mentions) - the report calls it "macrocephaly, acquired, with impaired intellectual development", "Disease"; MONDO calls it **macrocephaly, acquired, with impaired intellectual development**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0003700` (2 mentions) - the report calls it "DNA-binding transcription factor activity", "TF activity"; GO calls it **DNA-binding transcription factor activity**, and lists "transcription factor activity" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0032658` - called "macrocephaly, acquired, with impaired intellectual development", "Disease"
- `GO:0003700` - called "DNA-binding transcription factor activity", "TF activity"
- `GO:0042063` - called "gliogenesis", "Gliogenesis"
- `GO:0021987` - called "cerebral cortex development", "Cerebral cortex development"
- `GO:0014009` - called "glial cell proliferation", "Glial cell proliferation"
- `GO:0021780` - called "glial cell fate specification", "Glial cell fate specification"
- `CL:0000681` - called "radial glial cell", "Radial glial cell"