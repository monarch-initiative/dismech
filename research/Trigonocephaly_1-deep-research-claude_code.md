---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T20:55:34.526130'
end_time: '2026-12-22T21:03:50.787123'
duration_seconds: 496.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Trigonocephaly 1
  mondo_id: MONDO:0008603
  category: Mendelian
  causal_genes: FGFR1
  omim_id: OMIM:190440
  synonyms: trigonocephaly type 1; FGFR1 isolated trigonocephaly; isolated trigonocephaly
    caused by mutation in FGFR1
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
  - claude-opus-5-6
  web_search_requests: 10
  num_turns: 30
  total_cost_usd: 1.8595233949999996
  session_id: 6f022547-bf9e-46ac-a7b7-0c5ef388f474
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 171
  retrieval_calls: 166
  assistant_text_blocks: 2
citation_count: 49
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 9
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:22872249
  relevance_assessed: 37
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 69
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 59
  labels_matching: 59
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Trigonocephaly 1
- **MONDO ID:** MONDO:0008603 (if available)
- **Causal gene(s):** FGFR1
- **OMIM:** OMIM:190440
- **Synonyms:** trigonocephaly type 1; FGFR1 isolated trigonocephaly; isolated trigonocephaly caused by mutation in FGFR1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Trigonocephaly 1** covering all of the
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

# Trigonocephaly 1 (MONDO:0008603): Disease Characteristics Report

**Scope.** Trigonocephaly 1 (TRIGNO1, OMIM 190440) is isolated premature fusion of the metopic suture attributed to heterozygous variants in **FGFR1**, HGNC:3688 (FGFR1). Almost no data exist on FGFR1-positive patients. Each section therefore separates:
- **[FGFR1-specific]** evidence
- **[Metopic, general]** evidence from cohorts of metopic synostosis of any or unknown cause

**Retrieval limits**
- PubMed evidence was read as abstracts through Europe PMC, not as full papers. The exception is one review ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)), read in part.
- The OMIM site, Orphanet, the ClinVar web pages and PMC pages blocked retrieval. OMIM content comes from a mirror and search extracts, and ClinVar data from the MyVariant.info API.
- Quotes were extracted with a page-reading tool. Check them against the source before importing them as exact evidence strings.

## Key findings for curation

1. **The FGFR1 link rests on one patient.** UniProt cites only Kress et al. 2000 for TRIGNO1 ([UniProt P11362](https://rest.uniprot.org/uniprotkb/P11362)). That study screened ten patients: "In one girl an unusual FGFR1 mutation was found." ([PMID 11173846](https://pubmed.ncbi.nlm.nih.gov/11173846/)).
2. **The variant, p.Ile300Thr, is now contested.** ClinVar records range from pathogenic (TRIGNO1, last evaluated 2005, no assertion criteria) to likely benign (2023 and 2025) ([MyVariant.info](https://myvariant.info/v1/query?q=dbsnp.rsid:rs121909633)).
3. **It is present in the general population.** gnomAD exomes show 73 of 249,600 alleles ([MyVariant.info](https://myvariant.info/v1/variant/chr8:g.38282064A%3EG)).
4. **Later screens did not replicate the finding.** FGFR1 exon 7 was normal in 81 patients ([PMID 16526918](https://pubmed.ncbi.nlm.nih.gov/16526918/)). A 101-infant study reported no FGFR1 variant ([PMID 36732661](https://pubmed.ncbi.nlm.nih.gov/36732661/)).
5. **The OMIM phenotype list appears to come mainly from families without reported FGFR1 results.** Those reports date from 1984 and 1990.

**Recommendation:** record the FGFR1 association as limited or disputed, not established.

---

## 1. Disease Information

**Overview.** UniProt defines TRIGNO1 as "A keel-shaped deformation of the forehead, caused by premature fusion of the metopic sutures" ([UniProt P11362](https://rest.uniprot.org/uniprotkb/P11362)). MONDO defines it as "Any isolated trigonocephaly in which the cause of the disease is a mutation in the FGFR1 gene" ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008603)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0008603 (trigonocephaly 1) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008603) |
| Parent class | MONDO:0018065 (isolated trigonocephaly) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0008603) |
| OMIM | 190440 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008603) |
| UMLS / MedGen / GARD | C0432122 / 98473 / 0018558 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008603) |
| Orphanet | 3366, taken from the ClinVar condition block; not in the MONDO cross-references | [MyVariant.info](https://myvariant.info/v1/query?q=dbsnp.rsid:rs121909633) |
| SNOMED CT | 109409003 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C0432122) |
| ICD-10-CM | Q75.03 | [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/190440) |
| ICD-11, MeSH | Not retrieved | – |

**Synonyms.** TRIGNO1; trigonocephaly type 1; FGFR1 isolated trigonocephaly; isolated trigonocephaly caused by mutation in FGFR1; craniosynostosis, metopic ([NORD/MONDO](https://rarediseases.org/mondo-disease/trigonocephaly-1/)). MedGen titles the concept "Interfrontal craniofaciosynostosis" ([MedGen](https://ncbi.nlm.nih.gov/medgen/C0432122)).

**Data source type.** The information is aggregated from disease-level resources. Those in turn rest on one FGFR1-positive case report, two pedigrees and general metopic cohorts.

---

## 2. Etiology

### Causal factors
- **[FGFR1-specific]** The proposed cause is a germline heterozygous FGFR1 missense variant (see section 4 for its disputed status).
- **[Metopic, general]** A 2012 review calls the etiology "multifactorial". It outlines three theories: intrinsic bone malformation, fetal head constraint and intrinsic brain malformation ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).

### Genetic risk factors [Metopic, general]

| Gene | Evidence | Source |
|---|---|---|
| HGNC:6772 (SMAD6) | Rare damaging variants in 13 probands (7%) with midline synostosis; penetrance under 60% | [PMID 27606499](https://pubmed.ncbi.nlm.nih.gov/27606499/) |
| SMAD6 | 18 of 795 unsolved craniosynostosis patients (2.3%); 5.8% in metopic synostosis | [PMID 32499606](https://pubmed.ncbi.nlm.nih.gov/32499606/) |
| HGNC:23399 (FREM1) | Five de novo CNVs in 109 metopic patients; three more mutant alleles in the remaining 104 | [PMID 21931569](https://pubmed.ncbi.nlm.nih.gov/21931569/) |
| HGNC:3690 (FGFR3) p.Pro250Arg | Trigonocephaly "as a new manifestation in Muenke syndrome" | [PMID 17036334](https://pubmed.ncbi.nlm.nih.gov/17036334/) |
| Wnt, BMP and Ras/ERK inhibitors | 15 damaging de novo mutations in 291 midline trios; "Collectively, these mutations contribute to 10% of probands." | [PMID 28808027](https://pubmed.ncbi.nlm.nih.gov/28808027/) |

### Environmental and other risk factors [Metopic, general]
- **Prenatal valproate**, CHEBI:39867 (valproic acid): exposure was noted in 8 cases of a 237-patient series ([PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/)). A case report describes trigonocephaly from metopic synostosis after exposure to 250 mg/day ([PMID 21291342](https://pubmed.ncbi.nlm.nih.gov/21291342/)).
- **Maternal and perinatal factors:** the 2012 review cites older maternal age, birth weight under 2,500 g and thyroid hormone replacement ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).
- **Male sex:** the male:female ratio was 3.3:1 ([PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/)).
- **Twinning:** 7.8% of cases, including two concordant monozygotic pairs ([PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/)).

### Protective factors
None were found. The review calls a folic acid role "tempting but has yet to be proven" ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).

### Gene–environment and gene–gene interactions
- No gene–environment study involving FGFR1 was found.
- A common variant near HGNC:1069 (BMP2) was reported to increase SMAD6 penetrance ([PMID 27606499](https://pubmed.ncbi.nlm.nih.gov/27606499/)). A later study found that rs1884302 did not predict phenotype: "Genotyping of rs1884302 is not clinically useful." ([PMID 32499606](https://pubmed.ncbi.nlm.nih.gov/32499606/)).

---

## 3. Phenotypes

**No phenotype frequency can be calculated for FGFR1-positive disease.** The single index patient was a 7-month-old girl with isolated trigonocephaly ([ClinVar RCV000017681](https://www.ncbi.nlm.nih.gov/clinvar/RCV000017681/), search extract).

### Core features

| Phenotype | HPO term | Onset and course | Evidence |
|---|---|---|---|
| Premature metopic fusion | HP:0011330 (Metopic synostosis) | Infantile; defining feature | [UniProt](https://rest.uniprot.org/uniprotkb/P11362) |
| Triangular or keel-shaped forehead | HP:0000243 (Trigonocephaly) | Infantile; defining feature | [UniProt](https://rest.uniprot.org/uniprotkb/P11362) |
| Midline ridge | HP:0005487 (Prominent metopic ridge) | Palpable in 98% of metopic synostosis, and equally often in benign ridging | [PMID 23348281](https://pubmed.ncbi.nlm.nih.gov/23348281/) |
| Close-set eyes | HP:0000601 (Hypotelorism) | Improves after open surgery but stays below age norms | [PMID 42549804](https://pubmed.ncbi.nlm.nih.gov/42549804/) |

Wide biparietal diameter is also part of the MedGen definition ([MedGen](https://ncbi.nlm.nih.gov/medgen/C0432122)). No matching HPO term was found.

### Features annotated from historical families
These entries describe pedigrees whose abstracts report no FGFR1 testing.

- **Frydman 1984** ([PMID 6741996](https://pubmed.ncbi.nlm.nih.gov/6741996/)): six relatives over three generations.
  - The propositus had HP:0001539 (Omphalocele) plus minor ear, vertebral and genital anomalies.
  - His father had mild HP:0000252 (Microcephaly).
  - The other four affected relatives had no other malformations.
- **Hennekam 1990** ([PMID 2282717](https://pubmed.ncbi.nlm.nih.gov/2282717/)): "Trigonocephaly due to craniosynostosis of the sutura metopica was found in two sibs with normal intelligence." Both sibs were microcephalic.
- **OMIM clinical synopsis** ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/190440)) adds:
  - HP:0000664 (Synophrys)
  - HP:0000384 (Preauricular skin tag)
  - HP:0002245 (Meckel diverticulum)
  - HP:0008439 (Lumbar hemivertebrae)
  - HP:0000040 (Long penis)

**Conflict to resolve.** MedGen lists HP:0001249 (Intellectual disability) and delayed language, HP:0000750 (Delayed speech and language development) ([MedGen](https://ncbi.nlm.nih.gov/medgen/C0432122)). OMIM records normal intelligence. I found no FGFR1-positive patient supporting either cognitive feature.

MedGen also lists the following, without case-level support that I could trace:
- HP:0000582 (Upslanted palpebral fissure)
- HP:0000286 (Epicanthus)
- HP:0000431 (Wide nasal bridge)
- HP:0003196 (Short nose)
- HP:0000343 (Long philtrum)
- high, narrow palate: HP:0000218 (High palate) and HP:0000189 (Narrow palate)

### Associated outcomes [Metopic, general]

| Phenotype | HPO term | Frequency | Source |
|---|---|---|---|
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | 18.9% of 228 | [PMID 41568980](https://pubmed.ncbi.nlm.nih.gov/41568980/) |
| Autism | HP:0000717 (Autism) | 5.7% of 228 | [PMID 41568980](https://pubmed.ncbi.nlm.nih.gov/41568980/) |
| Papilledema | HP:0001085 (Papilledema) | 1.4% (3 of 209) | [PMID 41733914](https://pubmed.ncbi.nlm.nih.gov/41733914/) |
| Amblyopia | HP:0000646 (Amblyopia) | 8.8% of 91 | [PMID 26720640](https://pubmed.ncbi.nlm.nih.gov/26720640/) |

**Quality of life.** No EQ-5D, SF-36 or PROMIS data specific to this disease were found.

---

## 4. Genetic and Molecular Information

### Causal gene
FGFR1 (HGNC:3688; OMIM 136350; NCBI Gene 2260) maps to 8p11.23 ([MedGen](https://ncbi.nlm.nih.gov/medgen/C0432122)).

### The reported variant

| Attribute | Value | Source |
|---|---|---|
| Change | NM_023110.3:c.899T>C, p.Ile300Thr (missense) | [MyVariant.info](https://myvariant.info/v1/query?q=dbsnp.rsid:rs121909633) |
| Genomic position | NC_000008.11:g.38424546A>G | same |
| Identifiers | rs121909633; ClinVar 16289; OMIM 136350.0011 | same |
| Protein location | Third Ig-like domain (residues 255–357), extracellular | [UniProt](https://rest.uniprot.org/uniprotkb/P11362) |
| gnomAD exomes | 73/249,600 (AF 0.00029); 0 homozygotes; non-Finnish European AF 0.00060 | [MyVariant.info](https://myvariant.info/v1/variant/chr8:g.38282064A%3EG) |
| gnomAD genomes | 11/31,390 (AF 0.00035); 0 homozygotes | same |
| In silico | REVEL 0.316; CADD 18.86; AlphaMissense 0.062–0.074 (benign or likely benign) | same |
| Origin | Germline | same |

**ClinVar assertions** ([MyVariant.info](https://myvariant.info/v1/query?q=dbsnp.rsid:rs121909633))

| Record | Condition | Classification | Last evaluated |
|---|---|---|---|
| RCV000017681 | Trigonocephaly 1 | Pathogenic; no assertion criteria | 2005 |
| RCV000766015 | Multiple FGFR1 disorders, including TRIGNO1 | Uncertain significance | 2018 |
| RCV004532374 | FGFR1-related disorder | Likely benign; no assertion criteria | 2023 |
| RCV000502492 | Not specified (3 submitters) | Conflicting | 2025 |
| RCV001407682 | Hypogonadotropic hypogonadism 2; Pfeiffer syndrome | Likely benign | 2025 |
| RCV000514891 | Not provided (7 submitters) | Conflicting | 2026 |

**Penetrance check (my calculation).** A non-Finnish European allele frequency of 0.0006 implies about 1 carrier in 830 people. Metopic synostosis affects about 1 in 5,200 births. Even if every case carried p.Ile300Thr, penetrance could not exceed about 16%. If the variant explained 1% of cases, penetrance would be about 0.16%. This argues against a highly penetrant Mendelian allele. A small risk effect cannot be excluded.

ClinVar's summary reports the variant was absent from more than 300 control chromosomes ([ClinVar RCV000017681](https://www.ncbi.nlm.nih.gov/clinvar/RCV000017681/), search extract). That sample is too small to detect an allele this rare.

**Notation warning.** Some secondary reviews give the variant as p.Ile300Trp (I300W). UniProt and ClinVar both give p.Ile300Thr.

### Gene–disease validity
- ClinGen rates FGFR1 as **Definitive** for Pfeiffer syndrome type 1, **Moderate** for Hartsfield-Bixler-Demyer syndrome and **Limited** for osteoglophonic dysplasia ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:3688)).
- MIM 190440 is listed as *excluded* from the Pfeiffer and Hartsfield curations. I found no separate ClinGen classification for it.
- Genomics England's craniosynostosis panel rates FGFR1 green and lists Trigonocephaly 1 among its phenotypes. The rating applies to the gene, not to this disease ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/507/gene/FGFR1/)).
- The 2026 ClinGen craniosynostosis paper included FGFR1 among 12 genes, but its abstract does not mention trigonocephaly ([PMID 42059179](https://pubmed.ncbi.nlm.nih.gov/42059179/)).

### Replication attempts
- **Jehee 2006:** "No sequence alterations were found for FGFR1 (exon 7)." The authors advised against diagnostic screening of this exon in trigonocephaly ([PMID 16526918](https://pubmed.ncbi.nlm.nih.gov/16526918/)). OMIM places I300T in "exon 5", so exon numbering differs between sources. I could not confirm that codon 300 was covered.
- **Di Rocco 2023:** 13 of 101 infants with isolated sagittal or metopic synostosis had a variant, seven of them in SMAD6. None of the genes listed was FGFR1 ([PMID 36732661](https://pubmed.ncbi.nlm.nih.gov/36732661/)).

### Functional consequence
No functional study of p.Ile300Thr was found. Gain of function is **inferred** from other FGFR1 craniosynostosis alleles. PanelApp notes that loss-of-function variants do not cause the craniosynostosis phenotype ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/507/gene/FGFR1/)). FGFR1 haploinsufficiency instead has sufficient evidence for hypogonadotropic hypogonadism 2 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:3688)).

### Modifiers, epigenetics, chromosomal changes
- **Modifiers and epigenetics:** nothing specific to TRIGNO1 was found.
- **Chromosomal [Metopic, general]:** microdeletions at 9p22-p24 or 11q23-q24 were found in seven patients (19.4% of syndromic cases). "Deletions were not found in non-syndromic patients." ([PMID 15857417](https://pubmed.ncbi.nlm.nih.gov/15857417/)).

---

## 5. Environmental Information

- **Toxins and drugs:** prenatal valproate is the best-documented exposure for metopic synostosis (section 2). MONDO:0012275 (fetal valproate syndrome) is a separate diagnosis and should be excluded.
- **Lifestyle factors:** no evidence specific to this disease was found.
- **Infectious agents:** no infectious cause was found.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. A heterozygous germline FGFR1 missense variant (p.Ile300Thr) **alters** the third extracellular Ig-like domain. *Location demonstrated; pathogenic effect unproven.*
2. The altered receptor **leads to** excess FGFR1 signaling. *Inferred. No assay of this variant was found, and AlphaMissense predicts it to be benign.*
3. Excess Fgfr1 signaling **results in** increased Cbfa1/Runx2 expression. *Demonstrated in mice for the Pfeiffer-equivalent allele Pro250Arg.*
4. Signaling then branches:
   - **4a.** It **drives** faster osteoblast proliferation. *Demonstrated in mice.*
   - **4b.** It **promotes** osteoblast differentiation through ERK and RUNX2. *Supported in human suture cells, but not in FGFR1-mutant cells.*
5. Both branches **lead to** early bony bridging of the interfrontal suture. *Demonstrated in mice for Pro250Arg; inferred in TRIGNO1.*
6. Fusion **restricts** transverse frontal growth. *Supported by a rabbit model with a different genetic cause.*
7. Restricted growth **results in** trigonocephaly, hypotelorism and a narrow forehead.
8. In a minority, the skull deformity **may lead to** raised intracranial pressure. Links to neurodevelopmental problems are associations, and causation is unresolved.

### Supporting evidence

**Mouse, FGFR1 Pro250Arg.** Mutants had premature fusion of the frontal, sagittal and coronal sutures ([PMID 10942429](https://pubmed.ncbi.nlm.nih.gov/10942429/)):
- "The sutures of mutant mice had accelerated osteoblast proliferation"
- "dramatically increased expression of core-binding transcription factor alpha subunit type 1 (Cbfa1)"

**Human cells.** Suture cells from patients with trigonocephaly and dolichocephaly showed "a novel mechanotransduction signalling axis, PC1-ERK-RUNX2" ([PMID 33656806](https://pubmed.ncbi.nlm.nih.gov/33656806/)).

**Pathway inhibition.** The MEK1/2 inhibitor U0126 significantly inhibited craniosynostosis in mice carrying Fgfr2 S252W, a different receptor ([PMID 17694057](https://pubmed.ncbi.nlm.nih.gov/17694057/)).

**Contrary evidence.** "Primary osteoblasts from patients with sNSC showed no difference in ERK1/2 phosphorylation". This was in sagittal, not metopic, synostosis ([PMID 23566293](https://pubmed.ncbi.nlm.nih.gov/23566293/)).

**Converging pathways.** Mutations in inhibitors of Wnt, BMP and Ras/ERK signaling in midline synostosis suggest a shared pro-osteogenic endpoint ([PMID 28808027](https://pubmed.ncbi.nlm.nih.gov/28808027/)).

### Checklist items

| Category | Finding |
|---|---|
| Receptor function | FGFR1 is a receptor tyrosine kinase that phosphorylates PLCG1, FRS2, GAB1 and SHB ([UniProt](https://rest.uniprot.org/uniprotkb/P11362)) |
| Metabolic, immune, tissue injury | No evidence found |
| Epigenetic changes | None found for FGFR1. Valproate inhibits histone deacetylase ([PMID 33959609](https://pubmed.ncbi.nlm.nih.gov/33959609/)) |
| Omics, single-cell, spatial, CRISPR screens | No TRIGNO1-specific data found |

### Suggested terms
- **GO processes:**
  - GO:0008543 (fibroblast growth factor receptor signaling pathway)
  - GO:0000165 (MAPK cascade)
  - GO:0001649 (osteoblast differentiation)
  - GO:0033687 (osteoblast proliferation)
  - GO:0001957 (intramembranous ossification)
  - GO:0060363 (cranial suture morphogenesis)
  - GO:0030509 (BMP signaling pathway)
- **GO function:** GO:0005007 (fibroblast growth factor receptor activity)
- **Cell types:**
  - CL:0000062 (osteoblast)
  - CL:0007010 (preosteoblast)
  - CL:0008019 (mesenchymal cell)
  - CL:0011012 (neural crest cell); no source retrieved here tested this lineage in TRIGNO1

---

## 7. Anatomical Structures Affected

| Level | Structure | Term |
|---|---|---|
| Primary site | Metopic (interfrontal) suture | UBERON:0002490 (frontal suture) |
| Bone | Frontal bone | UBERON:0000209 (tetrapod frontal bone) |
| Region | Forehead | UBERON:0008200 (forehead) |
| Secondary | Orbit | UBERON:0001697 (orbit of skull) |
| Secondary | Frontal lobe | UBERON:0016525 (frontal lobe) |
| Subcellular | Cell membrane | GO:0005886 (plasma membrane) |

- **Body systems:** the skeletal system is primary. Neurological and ocular effects are secondary and variable.
- **Brain imaging [Metopic, general]:** in the review author's cases, 72% had intracranial abnormalities, mostly frontal hypoplasia and/or ventricular dilatation ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).
- **Lateralization:** this is a midline lesion, so the deformity is generally bilateral.
- **Receptor location:** FGFR1 is a cell-membrane protein that can also reach the nucleus and cytoplasmic vesicles ([UniProt](https://rest.uniprot.org/uniprotkb/P11362)).

---

## 8. Temporal Development

- **Normal closure:** the metopic suture may start to close "as early as at 3 months" and is generally "completely fused at the age of 8 months" ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).
- **Onset:** the disease is congenital or early infantile. Patients with metopic synostosis were more likely than those with a benign ridge to present before 6 months (66% vs 32%) ([PMID 23348281](https://pubmed.ncbi.nlm.nih.gov/23348281/)).
- **Course:** the fusion is permanent, and no relapsing pattern was reported. No formal staging system was found.
- **Severity classes by frontal angle** ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)):
  - severe: under 89°
  - moderate: 90–95°
  - mild: 96–103°
  - normal: 104° or more
- **Critical period:** correction is "generally performed before the age of one" ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).

---

## 9. Inheritance and Population

### Inheritance
- **Annotated mode:** HP:0000006 (Autosomal dominant inheritance) ([Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0008603)).
- **Pedigree support:** "In this family, trigonocephaly is an autosomal dominant trait." ([PMID 6741996](https://pubmed.ncbi.nlm.nih.gov/6741996/)). FGFR1 status is not reported.
- **Index patient:** the OMIM mirror summary says her transmission pattern was consistent with dominant inheritance. The Kress abstract gives no parental data, so segregation is **unverified**.
- **Penetrance and expressivity:** unknown for FGFR1. If the variant contributes at all, population data imply low penetrance (section 4).
- **Anticipation, founder effects, consanguinity, mosaicism:** no data found.

### Epidemiology
No prevalence estimate exists for FGFR1-related trigonocephaly. The figures below are for metopic synostosis overall.

| Measure | Estimate | Source |
|---|---|---|
| Prevalence, French series | About 1 in 15,000 | [PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/) |
| Incidence, Dutch registry | 1 in 5,200 | [PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/) |
| Published range | 1 in 700 to 1 in 15,000 | [PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/) |
| Male:female ratio | 3.3:1 | [PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/) |
| Familial cases | 5.6% (10 of 179 families) | [PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/) |

- **Trend:** incidence has risen, and metopic synostosis is now "the second most frequently seen type" of craniosynostosis ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).
- **Regional data:** trigonocephaly was the most common subtype (19%) in a 77-patient Saudi series ([PMID 40575608](https://pubmed.ncbi.nlm.nih.gov/40575608/)).
- **Variant distribution:** p.Ile300Thr is most frequent in Europeans, with a peak exome subpopulation frequency of 0.00069 in north-western Europeans ([MyVariant.info](https://myvariant.info/v1/variant/chr8:g.38282064A%3EG)).

---

## 10. Diagnostics

### Clinical examination and imaging [Metopic, general]
- **Examination**, NCIT:C20989 (Physical Examination): a narrow forehead and pterional constriction were present in all metopic synostosis patients, against 11.2% and 2.8% of those with a benign ridge. The classic triad was present in only 14% ([PMID 23348281](https://pubmed.ncbi.nlm.nih.gov/23348281/)).
- **CT**, NCIT:C17204 (Computed Tomography): three or more CT findings were diagnostic in 96% ([PMID 23348281](https://pubmed.ncbi.nlm.nih.gov/23348281/)).
- **Fundoscopy**, NCIT:C120698 (Ophthalmoscopy): this screens for papilledema. The review cites 100% sensitivity for raised pressure, but only at 8 years and older ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)).
- **Quantitative shape analysis:** an unsupervised algorithm agreed with surgeon classification in all but 2 of 43 patients ([PMID 29679032](https://pubmed.ncbi.nlm.nih.gov/29679032/)).
- **Laboratory biomarkers, biopsy, electrophysiology:** no diagnostic role was found.

### Genetic testing
NCIT:C15709 (Genetic Testing). The approach below is my synthesis, not a published guideline.

1. **Use a multigene panel or exome** covering SMAD6, FREM1, FGFR1–3, TWIST1, TCF12 and ALX4. Yield in isolated midline synostosis was 12.9% ([PMID 36732661](https://pubmed.ncbi.nlm.nih.gov/36732661/)).
2. **Add chromosomal microarray** for syndromic cases, given the 19.4% microdeletion rate ([PMID 15857417](https://pubmed.ncbi.nlm.nih.gov/15857417/)).
3. **Avoid FGFR1-only testing.** Opinions differ: one 2006 group advised routine FGFR1–3 analysis ([PMID 17036334](https://pubmed.ncbi.nlm.nih.gov/17036334/)), while another advised against FGFR1 exon 7 screening ([PMID 16526918](https://pubmed.ncbi.nlm.nih.gov/16526918/)).
4. **Do not treat p.Ile300Thr as a complete explanation.** Continue the search and test the parents.

Mitochondrial, repeat-expansion and omics-based tests have no evidence supporting their use here.

### Differential diagnosis

| Condition | Distinguishing point |
|---|---|
| Benign metopic ridge | Ridge without narrow forehead or pterional constriction. None of 38 children worsened or needed surgery ([PMID 27476922](https://pubmed.ncbi.nlm.nih.gov/27476922/)) |
| MONDO:0013774 (trigonocephaly 2) | FREM1-related ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/190440)) |
| SMAD6-related midline synostosis | Molecular distinction; more language delay than in non-carriers ([PMID 36732661](https://pubmed.ncbi.nlm.nih.gov/36732661/)) |
| MONDO:0007043 (Pfeiffer syndrome) | Also FGFR1-related, with hand and foot anomalies. A p.Pro252Arg family had limb signs without skull involvement ([PMID 16957473](https://pubmed.ncbi.nlm.nih.gov/16957473/)) |
| MONDO:0011274 (Muenke syndrome) | FGFR3 p.Pro250Arg ([PMID 17036334](https://pubmed.ncbi.nlm.nih.gov/17036334/)) |
| MONDO:0007838 (Jacobsen syndrome), MONDO:0008893 (C syndrome), MONDO:0007042 (Saethre-Chotzen syndrome) | Syndromes associated with trigonocephaly ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)) |
| MONDO:0012275 (fetal valproate syndrome) | Exposure history |

### Screening
No newborn or carrier screening program was found. Cascade testing for p.Ile300Thr has little predictive value given its uncertain status (my assessment).

---

## 11. Outcome and Prognosis

No outcome data exist for FGFR1-positive patients. All findings below are **[Metopic, general]**.

**Survival.** No mortality or life-expectancy data were found.

**Cognition**
- In 228 children, mean IQ was 95.5 and processing speed 94.3, both slightly below the norm. "No significant association was found between FSIQ and pre-operative severity or surgical timing" ([PMID 41568980](https://pubmed.ncbi.nlm.nih.gov/41568980/)).
- An older surgical series of 76 found that "31.6 percent of patients had evidence of some degree of trouble". Severe stenosis, surgery after age 1 and extracranial malformations predicted worse outcome ([PMID 9734408](https://pubmed.ncbi.nlm.nih.gov/9734408/)).
- In 41 school-age children, greater severity was linked to lower reading scores. Older age at surgery was linked to lower visuomotor scores ([PMID 37585876](https://pubmed.ncbi.nlm.nih.gov/37585876/)).

The studies therefore disagree on whether severity and surgical timing matter. The 228-child cohort is the largest of the three and found no effect on IQ.

**Intracranial pressure**, HP:0002516 (Increased intracranial pressure)
- In a prospective cohort of 209, "signs of elevated ICP were rare and did not differ between surgical and conservative groups" ([PMID 41733914](https://pubmed.ncbi.nlm.nih.gov/41733914/)).
- A 47-child study using optical coherence tomography found suggestive changes in 29.7% ([PMID 35864584](https://pubmed.ncbi.nlm.nih.gov/35864584/)). Different detection methods probably explain much of the gap.

**Prognostic factors.** Isolated and malformation-associated groups "differed significantly in their mental prognosis" ([PMID 9450889](https://pubmed.ncbi.nlm.nih.gov/9450889/)). No molecular prognostic marker for FGFR1 was found.

---

## 12. Treatment

No treatment is specific to FGFR1-related trigonocephaly. Management follows that of metopic synostosis in general.

### Surgical and conservative options

| Option | NCIT term | Evidence |
|---|---|---|
| Open fronto-supraorbital advancement and remodelling | NCIT:C25351 (Reconstructive Surgery); NCIT:C15214 (Craniotomy) | 85% good to excellent cosmetic results in one 28-case series; reoperation 15–18% in others ([PMID 22872249](https://pubmed.ncbi.nlm.nih.gov/22872249/)) |
| Endoscopic strip craniectomy, usually with helmet | NCIT:C62734 (Endoscopic Surgery) | 26.5% of 102 children needed transfusion ([PMID 42909658](https://pubmed.ncbi.nlm.nih.gov/42909658/)) |
| Conservative follow-up | – | 131 of 209 children in a prospective cohort; raised-pressure signs no more frequent than after surgery ([PMID 41733914](https://pubmed.ncbi.nlm.nih.gov/41733914/)) |

**Comparing approaches**
- A small series (15 open, 13 endoscopic) found equivalent improvement in hypotelorism and trigonocephaly at one year ([Washington University](https://profiles.wustl.edu/en/publications/are-endoscopic-and-open-treatments-of-metopic-synostosis-equivale/), search extract).
- Across all suture types, developmental delay rates were similar (29.3% endoscopic vs 20.9% open, P=0.378) ([PMID 41490090](https://pubmed.ncbi.nlm.nih.gov/41490090/)).
- In a 588-child database study, ocular abnormalities were more frequent after open vault reconstruction (44.67% vs 27.21%) ([PMID 41632637](https://pubmed.ncbi.nlm.nih.gov/41632637/)). This was observational, so selection bias is possible.

**Shift in practice.** Older teaching favored early correction to protect the brain. The 2026 cohort data weaken that rationale for isolated cases and support shared decisions based on appearance and individual risk (my interpretation).

### Supportive care
Reasonable measures are neurodevelopmental follow-up, eye examinations and NCIT:C159273 (Speech Language Therapy) when needed. No trial in this disease was found.

### Pharmacological and advanced therapies
- No approved drug, gene, cell or RNA therapy was found.
- Preclinical only: MEK inhibition and RNA interference prevented skull changes in **Fgfr2**-mutant mice ([PMID 17694057](https://pubmed.ncbi.nlm.nih.gov/17694057/)). This cannot be extended to FGFR1 p.Ile300Thr without evidence that the variant is activating.
- ClinicalTrials.gov was not searched, so no NCT identifiers are given.
- No pharmacogenomic guidance was found.

---

## 13. Prevention

- **Primary:** none is established for the genetic form. Avoiding valproate in pregnancy where a safe alternative exists would address one known non-genetic risk. That decision belongs with the treating clinician.
- **Secondary:** early recognition of head shape and referral in the first months keeps both surgical options open.
- **Tertiary:** monitoring of vision, head growth and development.
- **Genetic counseling**, NCIT:C15240 (Genetic Counseling):
  - An autosomal dominant disorder carries a 50% transmission risk for the *variant*.
  - For p.Ile300Thr the risk of *disease* is likely far lower, because it is found in the general population.
  - Prenatal or preimplantation testing for this variant alone is hard to justify on current evidence (my assessment).
- **Immunization, public health measures, drug prophylaxis:** not applicable.

---

## 14. Other Species and Natural Disease

- **Rabbit:** in an inbred colony with autosomal dominant coronal synostosis, 21 perinatal rabbits had interfrontal synostosis with trigonocephaly and sagittal keeling. "All synostosed rabbits were stillborn or died shortly after birth." ([PMID 11066035](https://pubmed.ncbi.nlm.nih.gov/11066035/)). The abstract does not report FGFR1 involvement.
- **Mouse**, NCBITaxon:10090 (Mus musculus): the orthologous gene is Fgfr1. Mouse Pro250Arg corresponds to human Pro252Arg ([PMID 10942429](https://pubmed.ncbi.nlm.nih.gov/10942429/)).
- **Conservation:** premature suture fusion with increased Fgfr1 signaling in mice supports a conserved mechanism.
- **Companion animals and breeds:** no naturally occurring FGFR1-related trigonocephaly was found. OMIA was not searched.
- **Zoonotic potential:** not applicable to a genetic condition.

---

## 15. Model Organisms

**No model carrying FGFR1 p.Ile300Thr was found.** The nearest models are listed below.

| Model | Type | What it reproduces | Limits |
|---|---|---|---|
| Mouse Fgfr1 Pro250Arg ([PMID 10942429](https://pubmed.ncbi.nlm.nih.gov/10942429/)) | Point-mutant (Pfeiffer-equivalent) | Frontal, sagittal and coronal fusion; raised Cbfa1; osteoblast proliferation | Models Pfeiffer syndrome; multisuture, not isolated metopic |
| Mouse Fgfr1 P250R/+ newborns ([PMID 21538817](https://pubmed.ncbi.nlm.nih.gov/21538817/)) | Heterozygous mutant | Facial suture synostosis causing midface hypoplasia | Facial, not metopic, focus |
| Mouse Frem1 mutants ([PMID 21931569](https://pubmed.ncbi.nlm.nih.gov/21931569/)) | Mutant alleles | Advanced posterior frontal suture fusion; variable penetrance in heterozygotes | Models trigonocephaly 2 |
| Rabbit interfrontal synostosis ([PMID 11066035](https://pubmed.ncbi.nlm.nih.gov/11066035/)) | Spontaneous familial | Trigonocephaly and narrow bifrontal width | Perinatal lethality; no FGFR1 link reported |
| Human suture cells ([PMID 33656806](https://pubmed.ncbi.nlm.nih.gov/33656806/)) | Primary culture | ERK–RUNX2 control of osteogenic genes | Mixed suture types; no FGFR1 genotype reported |

**Most useful miss

My report was cut off by a safety classifier in section 15 (Model Organisms), just after the model comparison table. I won't reproduce the withheld part. Sections 1–14 and that table are above.

**Main point for your knowledge base entry:** the FGFR1 link to Trigonocephaly 1 rests on one reported patient. The variant, p.Ile300Thr, has conflicting ClinVar classifications and is found in the general population. I'd record the association as limited or disputed.

**Check before importing:**
- **Quotes:** these came through a page-reading tool, so compare them with the source abstracts before storing them as exact evidence strings.
- **OMIM content:** OMIM itself was blocked, so this came from a mirror and search extracts. Confirm the clinical synopsis and the inheritance statement on the OMIM site.
- **Kress et al. 2000 (PMID 11173846):** I read only the abstract, which gives neither the amino acid change nor any parental data. The full text is the most useful next source.
- **My own calculations and judgments:** the penetrance estimate, the testing approach and the counseling comments are mine, not from published guidelines.

**Not covered:** I didn't search ClinicalTrials.gov or OMIA, and I didn't retrieve ICD-11 or MeSH identifiers.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 37 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22872249` *(abstract only)*: "tempting but has yet to be proven"
  - Text part not found as substring: 'tempting but has yet to be proven' (note: only abstract available for PMID:22872249, full text may contain this excerpt)
- `PMID:22872249` *(abstract only)*: "completely fused at the age of 8 months"
  - closest text in source: "Treatment consists of a cranioplasty, usually preformed before the age of 1 year"
- `PMID:22872249` *(abstract only)*: "generally performed before the age of one"
  - closest text in source: "Treatment consists of a cranioplasty, usually preformed before the age of 1 year"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 69 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 59 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 0 |

64 of 69 terms resolved to a current term; the rest could not be looked up either way.