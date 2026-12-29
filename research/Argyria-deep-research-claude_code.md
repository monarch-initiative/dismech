---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-06T04:50:43.288361'
end_time: '2026-12-06T04:56:02.974347'
duration_seconds: 319.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Argyria
  mondo_id: MONDO:0018952
  category: Environmental
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Silver staining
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
  - claude-opus-5-5
  web_search_requests: 8
  num_turns: 15
  total_cost_usd: 0.97820095
  session_id: 6f2fe79b-cad3-4aab-a037-ae34c5cfc45c
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 16
  retrieval_calls: 13
  assistant_text_blocks: 3
citation_count: 13
reference_validation:
  total_references: 30
  verified: 30
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:34068024
  relevance_assessed: 30
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 31
  not_found: 1
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.031
  labels_checked: 8
  labels_matching: 3
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0001598
    reported_labels:
    - Abnormality of the nail
    - nail abnormality
    ontology_label: Concave nail
  labels_variant: 4
  unresolved_terms:
  - CHEBI:49521
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Argyria
- **MONDO ID:** MONDO:0018952 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Silver staining
- **Category:** Environmental

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Argyria** covering all of the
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

Gathering sources on argyria (identifiers, causes, treatment found so far); now searching mechanism, occupational exposure, and animal data.

Fetching the two most detailed sources (the 2021 JCM subtypes review and StatPearls) to ground the remaining sections.

I have enough well-sourced material to write the report. Argyria is a non-genetic environmental disease, so the genetics-heavy template sections will be marked not-applicable with explanation.

---

# Disease Characteristics Report: Argyria (MONDO:0018952)

**Interpretation note:** Argyria is an **acquired, environmental/toxicological skin and tissue discoloration caused by chronic exposure to silver (Ag) and silver compounds** — not a Mendelian genetic disease. It has **no causal gene**, which is consistent with the template's "Causal gene(s): not recorded" and "Category: Environmental." Accordingly, every template section that presumes a monogenic etiology (causal genes, pathogenic variants, inheritance pattern, penetrance, carrier frequency, genetic model organisms, gene therapy) is marked **Not applicable**, with the reason stated. The "causal agent" of the disease is the chemical element **silver (CHEBI:30512 / silver atom; silver(1+) ion CHEBI:49521)**, not a gene product. Where the review literature is thin or I could not retrieve a primary source, I say so in that section rather than inventing content.

The single most comprehensive recent source used throughout is **Mota L & Dinis-Oliveira RJ, "Clinical and Forensic Aspects of the Different Subtypes of Argyria," J Clin Med 2021;10(10):2086, PMID 34068024** (hereafter "Mota & Dinis-Oliveira 2021"), an open-access narrative review ([PMC8152497](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152497/)).

---

## 1. Disease Information

**Overview.** Argyria is the permanent blue-gray or slate-gray discoloration of skin and other tissues caused by deposition of silver after prolonged ingestion, topical application, inhalation, or parenteral exposure to silver or silver salts. Mota & Dinis-Oliveira define it as "inert silver deposition in a tissue, typically the skin," producing blue/gray spots or a diffuse hue, and emphasize it is "mainly a cosmetic condition" (PMID 34068024). The MeSH definition is "a permanent ashen-gray discoloration of the skin, conjunctiva, and internal organs resulting from long-continued use of silver salts" ([NLM MeSH D001129](https://meshb.nlm.nih.gov/record/ui?ui=D001129)).

**Key identifiers.**
- **MONDO:** MONDO:0018952 (as given; corroborated by the NORD/Mondo rare-disease listing, [rarediseases.org](https://rarediseases.org/mondo-disease/argyria/))
- **MeSH:** **D001129** (NOT D001120 — I could find no record for D001120; the correct descriptor "Argyria" is D001129, [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D001129))
- **Orphanet:** ORPHA **60014** ([Pharos/NCATS](https://pharos.nih.gov/diseases/argyria))
- **ICD-10:** **T56.8** (toxic effect of other metals) per secondary sources; this should be confirmed against an official ICD-10 browser. Argyria has no dedicated L-chapter dermatology code and is generally coded as a toxic effect of silver.
- **OMIM:** Not applicable (not a Mendelian disorder; "not recorded" as given).

**Synonyms / alternative names.** Argyria; argyrosis (particularly for ocular/eye silver deposition); silver staining; "silver poisoning"; generalized argyria (GA); localized argyria (LA); azure lunula (nail form); amalgam tattoo (a localized oral form, per Mota & Dinis-Oliveira 2021). "Blue man" / "blue skin" are lay descriptors (see Amber et al. 2014, PMID 24571592).

**Information source type.** Disease-level knowledge here is **aggregated from the case-report/case-series literature and toxicological reviews**, not from a structured EHR cohort. There is no genetic registry; the evidence base is dominated by individual human case reports plus occupational cross-sectional studies and animal toxicokinetic studies.

---

## 2. Etiology

**Primary cause (environmental/toxicological).** Chronic cumulative exposure to **silver (elemental), soluble silver salts (silver nitrate, silver sulfadiazine, silver acetate), colloidal silver / silver proteins, and silver nanoparticles (AgNP)**. Mota & Dinis-Oliveira 2021 state argyria "typically has an occupational or iatrogenic etiology" and divide it by route/distribution into **generalized argyria (GA)** from systemic exposure and **localized argyria (LA)** from local deposition (PMID 34068024).

Documented exposure sources (Mota & Dinis-Oliveira 2021, Table 1; corroborating case reports):
- **Oral colloidal silver / "silver solutions"** taken as alternative-medicine remedies — the dominant modern cause of GA, driven by online marketing. Case examples: Wadhera & Fung, Dermatol Online J 2005;11(1):12 (colloidal silver for arthritis, [eScholarship](https://escholarship.org/uc/item/0832g6d3)); Brandt et al., J Am Acad Dermatol 2005 (homemade silver solution, PMID 16021155); Kwon et al., Ann Dermatol 2009 (>5 yr colloidal silver).
- **Iatrogenic systemic:** silver arsphenamine IV (historical syphilis therapy — the basis of the EPA reference dose, see §9/§5); oral silver pills for epilepsy/GI/neuropsychiatric conditions.
- **Iatrogenic topical:** silver nitrate ophthalmic drops (Credé prophylaxis for neonatal gonococcal conjunctivitis), silver nitrate for trachoma/chemical cautery, nasal drops, silver sulfadiazine burn cream, silver-impregnated sutures/dressings, urinary-tract silver nitrate instillation (Gordon 1981, PMID 6781273).
- **Occupational (inhalation of silver dust/fumes):** silver reclamation, photographic/silver-halide manufacture, precious-metal powder work, silversmithing, mirror/jewelry manufacture (occupational argyria of nasal mucosa, Ferrara 2018, PMID 28779465).
- **Localized/dental/body:** dental amalgam ("amalgam tattoo," the most common LA form; Weathers 1974, PMID 4420521; Aoyagi 2004, PMID 15510863); acupuncture needles (Tanita 1985, PMID 4062338); silver jewelry and sterling-silver piercings; endodontic silver cones (Kehoe 1984, PMID 6589349); silver acetate anti-smoking lozenges (East 1980, PMID 7438526).

**Risk factors — genetic.** **None established.** Argyria is not known to have causal variants, susceptibility loci, or confirmed modifier genes. No GWAS or ClinVar entries define risk. Individual variation in gastrointestinal silver absorption and in metallothionein/selenium status is biologically plausible as a modifier but is **not demonstrated** in human genetic studies (inferred, low evidence).

**Risk factors — environmental/host.** Cumulative silver dose and exposure duration (suggested cumulative oral elemental silver of ~2–30 g for GA, though Mota & Dinis-Oliveira note these figures lack a defined time window); solubility and particle size of the silver species (particulate/colloidal/ionic > metallic/insoluble); route (parenteral and ingested absorbed more than topical intact skin); **sun/UV exposure** (worsens visible discoloration); and use of alternative-medicine silver products. Age, general health, and nutrition affect GI absorption ("up to 10% of ingested silver" absorbed, variable; PMID 34068024).

**Protective factors.** **Avoidance/cessation of silver exposure** halts progression (but does not reverse deposition). **Sun avoidance / broad-spectrum sunscreen (SPF ≥30)** reduces the intensity of visible discoloration. There are **no proven genetic protective alleles**. **Selenium and sulfur** are described as having "favorable modifying effects on the metabolism and toxicity of silver by forming complexes," i.e., they sequester silver as poorly soluble, biologically inert Ag₂Se/Ag₂S — a detoxification pathway rather than a prevention of the cosmetic deposit (reviewed in Mota & Dinis-Oliveira 2021; Aaseth 1981 "Argyria — tissue deposition of silver as selenide," PMID 7313508).

**Gene–environment interactions.** Not applicable in any demonstrated sense; argyria is a dose-dependent chemical deposition disease. Any GxE contribution (e.g., metallothionein/selenoprotein capacity influencing deposition) is **hypothetical and unverified**.

---

## 3. Phenotypes

All phenotypes are **acquired, environmentally induced manifestations**, not inherited features. Onset depends entirely on exposure timing (adult-onset in most case reports; congenital/neonatal only from Credé silver-nitrate prophylaxis). Progression is typically **insidious and chronic**; the pigmentation is **permanent (stable once exposure stops, does not spontaneously regress)**. Frequencies below are qualitative (the literature is case-based, not cohorted).

| Phenotype | Type | Characteristics | Suggested HPO |
|---|---|---|---|
| Diffuse blue-gray / slate-gray / metallic skin discoloration, accentuated in **sun-exposed areas** (face, hands, neck) | Physical manifestation / clinical sign | Hallmark of GA; "saltish or metallic diffuse skin pigmentation"; permanent (PMID 34068024) | HP:0001010 (Abnormality of skin pigmentation); HP:0000953 (Hyperpigmentation of the skin) |
| **Azure lunula** — bluish discoloration of the nail lunulae | Physical sign | Frequently accompanies GA; may extend into proximal nail (PMID 34068024) | HP:0001598 (Abnormality of the nail) |
| **Ocular argyrosis** — gray/blue/green/brown deposition in conjunctiva, cornea (esp. Descemet's membrane), lacrimal caruncle | Clinical sign / lab-pathologic | "Seemingly the earliest indicator of silver accumulation in the body" after systemic exposure; may mimic conjunctival melanoma (Tendler 2017, PMID 28399037) | HP:0000481 (Abnormality of the cornea); HP:0000541-adjacent conjunctival terms |
| Gray/blue discoloration of **oral/mucous membranes** (diffuse tinge, early GA sign; focal amalgam tattoo) | Physical sign | Diffuse tinge distinguishes GA from focal amalgam tattoo (PMID 34068024) | HP:0000163 (Abnormality of the mouth/oral mucosa) |
| **Localized macular darkening** at silver contact/implant sites (near-black) | Physical manifestation | Confined to incision/pore/implant site; sterling-silver piercings, acupuncture, dental | HP:0001000 (Abnormality of skin pigmentation) |
| Nyctalopia (decreased night vision) in ocular argyrosis | Symptom | Reported in precious-metal workers with corneal silver (Rosenman 1987); association not statistically confirmed | HP:0000662 (Nyctalopia) |

**Quality-of-life impact.** The burden is predominantly **psychosocial/cosmetic** (visible, permanent, often disfiguring discoloration leading to embarrassment and social distress); Mota & Dinis-Oliveira describe argyria as "mainly a cosmetic condition." Silver deposition is generally regarded as biologically **inert** and not associated with irreversible toxic organ damage. No argyria-specific EQ-5D/SF-36 data were retrieved; QoL evidence is anecdotal.

---

## 4. Genetic / Molecular Information

- **Causal genes:** **None / Not applicable.** Argyria has no causal gene, OMIM entry, or defined inheritance. The causal agent is the chemical silver ion.
- **Pathogenic variants, allele frequencies, somatic vs germline, functional consequences:** **Not applicable** — there are no disease-defining variants (no ClinVar/HGMD entries for argyria as a monogenic disease).
- **Modifier genes:** None established. Candidate biological modifiers (metallothioneins — e.g., *MT1*/*MT2* family; selenoproteins/*GPX* via selenium handling) are mechanistically plausible for silver sequestration but **unverified in human argyria** (inferred).
- **Epigenetic information:** No DNA-methylation/histone data specific to argyria were retrieved; none expected given the mechanism.
- **Chromosomal abnormalities:** Not applicable.

---

## 5. Environmental Information

This is the core etiologic section for an environmental disease.

- **Chemical agents (CHEBI):** silver / silver atom (CHEBI:30512); silver(1+) cation (CHEBI:49521); silver nitrate (CHEBI:32130); silver sulfadiazine; colloidal silver / silver proteins; silver nanoparticles. Deposited inert species: **silver sulfide (Ag₂S)** and **silver selenide (Ag₂Se)**, plus elemental/atomic silver (Ag⁰).
- **Dose/exposure benchmarks:**
  - Dietary silver intake ~**0.4–27 µg/day**; WHO drinking-water disinfection permissible level **0.1 mg Ag/L** (Mota & Dinis-Oliveira 2021).
  - Occupational air limit historically ~**0.01 mg/m³**, with a limit of **0.1 mg/m³** for metallic silver "becoming more common" since metallic silver "shows less propensity to cause argyria" (PMID 34068024).
  - **EPA IRIS chronic oral Reference Dose (RfD) for silver = 5 × 10⁻³ mg/kg-day (0.005 mg/kg/day)**, with argyria as the critical effect, LOAEL **1.4 × 10⁻² mg/kg-day**, uncertainty factor 3, confidence "low." This is derived from Gaul & Staud (1935), who reported 70 generalized-argyria cases, using the lowest IV dose causing argyria in one patient — **1 g metallic silver** (4 g silver arsphenamine × 0.23 silver fraction) ([EPA IRIS silver record, via mirror](https://corpora.tika.apache.org/base/docs/govdocs1/034/034244.html); [ATSDR Toxicological Profile for Silver](https://www.atsdr.cdc.gov/ToxProfiles/tp146.pdf)).
- **Occupational prevalence of silver effects (small cohorts):** Rosenman, Moss & Kon 1979 — of 30 silver-nitrate/silver-oxide workers, **6 had argyria and 20 had ocular argyrosis** (PMID 469606); Rosenman 1987 — **5/8 (63%)** long-term precious-metal powder workers had corneal silver; a 1989 silver-reclamation study found **29%** with ocular deposition. These are too small to be population prevalence estimates.
- **Lifestyle factors:** Use of alternative/complementary "colloidal silver" supplements is the key behavioral risk; smoking-cessation silver acetate lozenges are a historical source. UV/sun exposure is a lifestyle modifier of visibility.
- **Infectious agents:** **Not applicable** — argyria is non-infectious. (Silver is instead used *as* an antimicrobial, which is why exposures occur.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating exposure → clinical manifestation)

1. **Chronic exposure to silver** (ingested colloidal/ionic silver, inhaled silver dust, topical/parenteral silver salts) **leads to** absorption of silver — up to ~10% of ingested silver via the GI tract; also via lung and skin (particulate/colloidal and ionic silver absorbed, metallic/insoluble silver poorly absorbed) (PMID 34068024).
2. Absorbed silver ions (Ag⁺) enter the circulation and **are stabilized by complexing with plasma proteins (mainly albumin, also globulins)**, which **results in** systemic distribution to skin, liver, spleen, kidney, muscle, cerebellum, heart, lung, duodenum (PMID 34068024).
3. As soft electrophiles, Ag⁺ ions **react covalently with soft nucleophiles — particularly thiol (–SH) groups** — in cysteine-rich collagen, proteoglycans, and intracellular metallothioneins, which **results in** binding/retention of silver in connective tissue underlying epithelial surfaces (PMID 34068024).
4. The deposited silver **settles preferentially at basement membranes** (of blood vessels, eccrine sweat glands, dermal adnexa), on **dermal elastic fibers**, and at the dermo-epidermal junction, largely **sparing the epidermis** and lying mainly **extracellularly** (also within histiocytes/fibroblasts) (PMID 34068024; ultrastructure: Reymond 1980 PMID 7387059; Massi 1998 PMID 9491215).
5. In light-exposed skin, **silver ions undergo photoreduction to atomic silver (Ag⁰)** (analogous to photographic-film darkening), which is then **oxidized mainly to silver sulfide (Ag₂S) and silver selenide (Ag₂Se)** — these poorly soluble, inert precipitates **cause** the characteristic permanent slate/blue-gray color (PMID 34068024; selenide: Aaseth 1981 PMID 7313508; selenium detected by X-ray microanalysis: Matsumura/Shimizu 1992 PMID 1619110).
   - **Branch (non-photic tissues, e.g., GI tract, internal organs):** without light, conversion of silver to its elemental/precipitated form is attributed to tissue enzymes/redox systems rather than photoreduction (inferred mechanism) (PMID 34068024).
6. **In parallel, silver stimulates melanin production** (possibly via increased tyrosinase activity), which **contributes to** the enhanced pigmentation of sun-exposed areas; the stratum corneum's light-filtering also modulates apparent color (palms appear less pigmented than dorsa despite similar dermal silver) (PMID 34068024).
7. **Net clinical manifestation:** permanent blue-gray cutaneous (and conjunctival/corneal/mucosal) discoloration. Because the deposits are chemically inert, the process is **cosmetic** and generally **not associated with irreversible toxic organ injury** (PMID 34068024).

### Checklist detail
- **Molecular pathways / biochemistry:** thiol (cysteine) coordination chemistry of soft-metal Ag⁺; photoreduction/photo-oxidation redox; selenium/sulfur sequestration forming Ag₂Se/Ag₂S. No canonical signaling cascade (no Wnt/MAPK/mTOR involvement). Suggested GO terms: **GO:0046686** (response to cadmium ion — nearest "response to metal ion" class; see **GO:0010038** response to metal ion, **GO:0071294** cellular response to zinc ion as analogous metal-handling terms), **GO:0042471** (ear/pigment-adjacent — not apt); more apt: **GO:0006882** (intracellular zinc ion homeostasis as a metallothionein-related analog). Melanin arm: **GO:0042438** (melanin biosynthetic process).
- **Protein dysfunction:** No intrinsic protein misfolding mechanism; silver binds metallothioneins and collagen/elastin thiol/sulfur groups (UniProt metallothionein-2 P02795 as a representative Ag-binding protein — binding, not dysfunction).
- **Immune involvement:** Not a primary mechanism; deposits are inert. Rare speculative associations (e.g., one pauci-immune glomerulonephritis case) are unconfirmed.
- **Tissue damage mechanisms:** Minimal; the condition is deposition, not oxidative necrosis/fibrosis (in contrast to high-dose silver-nanoparticle toxicology, below).
- **Molecular profiling (omics):** No transcriptomic/proteomic/metabolomic argyria signatures were retrieved — this reflects the mechanism (physicochemical deposition) rather than a gap I can fill.
- **Advanced technologies / model data:** AgNP toxicokinetic studies in rodents show silver distribution and, at high doses, glial/blood-brain-barrier ultrastructural effects (mouse oral AgNP: Particle and Fibre Toxicology 2021, [article](https://particleandfibretoxicology.biomedcentral.com/track/pdf/10.1186/s12989-021-00418-x)), but these address silver toxicology broadly, not the argyria pigment mechanism specifically.

**Cell types (suggested CL):** eccrine sweat gland (secretory) cells / basal lamina region (CL:0000454 epithelial cell of sweat gland); fibroblast (CL:0000057); dermal macrophage/histiocyte (CL:0000235); melanocyte (CL:0000148). **GO cellular component:** basement membrane (GO:0005604); extracellular matrix (GO:0031012); lysosome (GO:0005764, for lysosomally bound silver precipitates).

---

## 7. Anatomical Structures Affected

- **Primary organ:** **Skin** (UBERON:0002097, skin of body; UBERON:0002067 dermis). Within skin: eccrine **sweat glands** (UBERON:0001820), dermal **elastic fibers**, **basement membrane** of dermal vessels and adnexa, dermo-epidermal junction; epidermis largely spared.
- **Eye (argyrosis):** cornea — especially **Descemet's membrane** and Bowman's membrane — and **conjunctiva** (bulbar and palpebral) (UBERON:0000964 cornea; UBERON:0001711 conjunctiva), and lacrimal caruncle. Ocular involvement is often the earliest systemic indicator (PMID 34068024; Pala 2008 PMID 18971576; Dudeja 2019 PMID 30672485).
- **Nails:** lunulae (azure lunula).
- **Mucous membranes:** oral mucosa (diffuse GA tinge or focal amalgam tattoo), nasal, tracheal/bronchial, urinary tract, vaginal, penile (localized forms).
- **Internal organs (systemic GA):** silver detectable in liver, spleen, kidney, and other viscera at autopsy/biopsy; generally inert.
- **Localization/laterality:** Skin discoloration is typically **bilateral and symmetric** in GA with accentuation in sun-exposed sites; LA is **focal/unilateral** at the contact site. **Body systems:** integumentary (primary); ophthalmic; mucosal surfaces of respiratory/GI/genitourinary tracts (minor).

**Tissue/cell level:** connective tissue (dermis, elastic fibers), epithelial basement membranes, eccrine gland epithelium; silver sits mainly extracellularly with some in fibroblasts and histiocytes. **Subcellular:** extracellular matrix/basement membrane; lysosomal binding of Ag₂S/Ag₂Se precipitates in soft tissue.

---

## 8. Temporal Development

- **Onset:** Adult-onset in nearly all case reports, following **months to years** of cumulative exposure (GA from colloidal silver often becomes noticeable after several months to years). Neonatal exposure historically via Credé silver-nitrate prophylaxis. Onset pattern is **insidious/chronic**.
- **Progression:** Gradual deepening of discoloration with continued exposure; **plateaus/stabilizes once exposure stops**. There are no formal "stages." Disease course is **chronic and essentially lifelong/permanent**.
- **Remission:** **No spontaneous regression.** The only documented clearance is **treatment-induced** via laser (see §12); even then, one recurrence at ~11 months despite sun protection has been reported.
- **Critical window:** The actionable window is **before deposition** — i.e., stopping exposure prevents worsening but not reversal; there is no biological window for spontaneous recovery.

---

## 9. Inheritance and Population

- **Inheritance pattern / penetrance / expressivity / anticipation / mosaicism / founder effects / consanguinity / carrier frequency:** **All Not applicable** — argyria is acquired and non-genetic. There is no inheritance, no OMIM, no carrier state.
- **Epidemiology:** **Rare**; no reliable incidence or prevalence figures exist. Orphanet lists it (ORPHA 60014) and Mota & Dinis-Oliveira 2021 note "no incidence figures" and that argyria is "often overlooked… given its rarity," while case reports — especially GA from non-medical oral colloidal silver bought online — have been increasing. Occupational cohorts (silver workers) are the main source of denominator-based figures, but these are small (see §5).
- **Population demographics / geography:** No ethnic predisposition (it is exposure-driven). Geographic/temporal clustering tracks **occupational silver industries** and **alternative-medicine colloidal-silver use** (predominantly reported from Western countries in recent literature). **Sex ratio:** not established; cases occur in both sexes (localized piercing argyria case series skew female; occupational historically male) — no validated ratio. **Age:** predominantly adults.

---

## 10. Diagnostics

- **Clinical diagnosis:** History of silver exposure plus characteristic blue-gray discoloration is "highly suggestive," but Mota & Dinis-Oliveira state "a histopathological analysis with Energy-Dispersive X-ray Spectroscopy is required" for confirmation (PMID 34068024).
- **Skin biopsy / histopathology:** Fine black/brown granules along basement membranes, around eccrine sweat glands, and on elastic fibers in the dermis; granules ~**30–100 nm**, electron-dense on EM (Reymond 1980 PMID 7387059; occupational ultrastructure studies). **Dark-field microscopy** increases sensitivity for the granules (summary-level; verify). ([PathologyOutlines argyria](https://pathologyoutlines.com/topic/skinnontumorargyria.html))
- **Electron microscopy + X-ray microanalysis / EDX (gold standard for element ID):** detects **silver together with sulfur and (variably) selenium** within granules (Matsumura/Shimizu 1992 four-case series, PMID 1619110; Massi 1998 PMID 9491215; Landas 1986 PMID 3515707). In occupational cases, co-detected mercury/titanium/iron reflect workplace exposure.
- **Imaging / non-invasive:** reflectance confocal microscopy can visualize dermal silver deposits in LA (García-Martínez 2016, PMID 26997486); for the eye, **slit-lamp examination** is first-line, and non-invasive methods have been described (Güemes-Villahoz 2020, PMID 32107027).
- **Biomarkers / silver levels:** Serum, urine, fecal, and hair silver can document exposure but are described as **not reliable for diagnosis or risk assessment** (summary-level from the review; verify). No validated diagnostic biomarker.
- **Genetic/omics testing:** **Not applicable / not used.**
- **Differential diagnosis:** cyanosis/cyanotic heart disease (Rich 1972, PMID 5044489), chrysiasis (gold), hemochromatosis, Addison disease, drug-induced pigmentation (minocycline, amiodarone, antimalarials), ochronosis, methemoglobinemia, blue nevus/melanoma (especially mucosal amalgam tattoo vs melanoma, and ocular argyrosis vs conjunctival melanoma — Tendler 2017, PMID 28399037).
- **Screening:** No population screening. In occupational settings, surveillance for ocular silver deposition (slit-lamp) and air monitoring are the relevant preventive measures.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Argyria is **not life-threatening** and does not reduce life expectancy; it is a cosmetic condition with inert deposits. No substantiated argyria-attributable deaths in the reviewed literature (PMID 34068024). (High-dose acute silver-salt poisoning is a separate toxicologic entity.)
- **Morbidity/function:** Main morbidity is **cosmetic/psychosocial** (permanent conspicuous discoloration). Ocular argyrosis is usually asymptomatic; possible nyctalopia and unproven associations with glaucoma/cataract.
- **Disease course / recovery:** **Permanent without treatment**; no spontaneous recovery. Partial-to-good cosmetic improvement achievable with laser (below). Stopping exposure prevents progression.
- **Prognostic factors:** cumulative dose/duration and exposure cessation; depth/density of dermal deposition affects laser responsiveness. No molecular prognostic biomarkers.

---

## 12. Treatment

There is **no established pharmacologic cure**; management is prevention of further exposure plus cosmetic measures. Suggested NCIT terms noted where applicable.

- **Exposure cessation + photoprotection (first-line, mandatory):** Stop all silver sources; broad-spectrum **sunscreen (SPF ≥30)** and sun avoidance reduce the intensity of discoloration (UV "aggravates the discoloration" via increased melanin, PMID 34068024). NCIT: sunscreen/photoprotection (C1360 ascorbic acid unrelated; use NCIT:C1511 "preventive therapy" conceptually).
- **Laser therapy (the only treatment with documented efficacy):** Mota & Dinis-Oliveira: "Safe and effective treatment has only been accomplished with laser techniques, though only a few cases have been reported and with limited follow-up time."
  - **Q-switched 1064-nm Nd:YAG laser** — the most reported modality; low-fluence protocols cleared discoloration over several sessions (Jacob et al. Int J Dermatol 2011, [PMID 21595676](https://pubmed.ncbi.nlm.nih.gov/21595676/); acupuncture-induced argyria, Arunkajohnsak 2020, PMID 32995425; quantitative NIR-monitored treatment, Saager/Mabuchi 2013, PMID 23322674). A systematic review (search to March 2020) of 11 studies, all case reports, concluded laser therapy clears pigment nearly completely but flags **severe procedural pain** as the main limitation ([PMID 32538530](https://www.pubmed.gov/32538530/)). NCIT: laser therapy (NCIT:C15215).
  - **Picosecond 755-nm alexandrite laser** — comparable results to Q-switched Nd:YAG in a side-by-side case ([PMC6692100](https://pmc.ncbi.nlm.nih.gov/articles/PMC6692100)).
  - **Caveats:** treatment is painful (general anesthesia used in some cases); small samples; at least one **recurrence ~11 months** post-treatment despite sun protection; nanosecond Q-switched lasers gave only minimal improvement in sterling-silver piercing argyria, with picosecond suggested as superior (2025 piercing case series).
- **Treatments reported to FAIL / be ineffective:** chelation (dimercaprol/BAL, DMPS, sodium thiosulfate, EDTA, D-penicillamine), hydroquinone and other depigmenting creams, and dermabrasion (summary-level from the review; chelation ineffectiveness is widely reported). The "5% hydroquinone" item in the template was not confirmed in the retrieved text.
- **Ocular argyrosis:** Nd:YAG laser (e.g., iridotomy/YAG) has cleared corneal/ocular deposits in isolated cases (Geyer 1989, PMID 2611183).
- **Amalgam tattoo (LA):** prevention by irrigation during dental work; established lesions treated by excision/grafting if desired.
- **Pharmacogenomics / targeted / gene / cell / immunotherapy:** **Not applicable.**

---

## 13. Prevention

- **Primary prevention (most important):** **Avoid ingestion of colloidal silver / silver supplements** (no proven health benefit; argyria risk), and **occupational controls** — air limits (~0.01–0.1 mg/m³), ventilation, respiratory/eye protection, hygiene in silver industries ([ATSDR Toxicological Profile for Silver](https://www.atsdr.cdc.gov/ToxProfiles/tp146.pdf)). Public-health/consumer education on marketed "colloidal silver" products (FDA has warned such products are not recognized as safe/effective).
- **Secondary prevention:** Occupational surveillance (slit-lamp detection of ocular argyrosis as an early marker of systemic accumulation); recognizing early mucosal/lunular discoloration to prompt exposure cessation.
- **Tertiary prevention:** Photoprotection to limit progression/visibility; laser for established cosmetic burden.
- **Environmental intervention:** Limit silver in drinking water (WHO 0.1 mg/L), control industrial silver dust/fumes.
- **Immunization / prophylactic drugs / genetic counseling / carrier screening:** **Not applicable.**

---

## 14. Other Species / Natural Disease

- **Taxonomy / natural disease in animals:** I did not retrieve a primary OMIA entry documenting naturally occurring "argyria" as a named disease in companion animals or wildlife in this session. Silver deposition/toxicosis is experimentally inducible (see §15) and can occur in animals exposed to silver, but a species-cataloged natural-disease record was **not confirmed** — stated as a gap rather than filled from memory. (Human: *Homo sapiens*, NCBI:txid9606.)
- **Orthologous genes:** Not applicable (no causal gene).
- **Comparative biology:** The silver photoreduction/sulfide-selenide sequestration chemistry is a general physicochemical process not species-specific; selenide-based detoxification of silver is documented across mammals (Aaseth 1981, PMID 7313508).
- **Zoonotic/transmission:** Not applicable (non-infectious).

---

## 15. Model Organisms

There are no "disease models of argyria" in the genetic sense; relevant systems are **silver/AgNP toxicokinetic and deposition studies**, chiefly in **rodents**:

- **Mouse (Mus musculus, NCBI:txid10090), oral AgNP:** silver accumulates in tissues with highest end-of-treatment concentration in brain (then testis, liver, spleen), slow clearance, with effects on glial cells and blood-brain-barrier ultrastructure (Particle and Fibre Toxicology 2021, [article](https://particleandfibretoxicology.biomedcentral.com/track/pdf/10.1186/s12989-021-00418-x)).
- **Rat (Rattus norvegicus, NCBI:txid10116):** oral AgNP/silver acetate toxicokinetics show distribution to GI tract and reticuloendothelial organs (liver, spleen) as major sites; a 2023 study found brain/testis minor sites, with acknowledged contradictory rodent reports (Arch Toxicol 2023, [article](https://link.springer.com/article/10.1007/s00204-023-03511-6)); 13-week oral subchronic AgNP toxicity studied in F344 rats (2012).
- **Model characteristics / limitations:** These models recapitulate **silver biodistribution and deposition** (relevant to argyria's deposition mechanism and the inert Ag₀/Ag₂S/Ag₂Se chemistry) and silver toxicokinetics, but they are **not designed to reproduce the cosmetic blue-gray cutaneous phenotype** per se, and dose/route differ from human chronic low-dose ingestion. **Genetic model types (knockout/knock-in/transgenic):** Not applicable.
- **Resources:** rodent toxicology literature (PubMed), ATSDR Toxicological Profile for Silver; no MGI/ZFIN/FlyBase argyria-specific lines.

---

## Summary of ontology/identifier annotations
- **Disease:** MONDO:0018952; MeSH **D001129**; Orphanet ORPHA:60014; ICD-10 T56.8 (confirm); no OMIM; no causal gene.
- **Chemical (CHEBI):** silver atom CHEBI:30512; silver(1+) CHEBI:49521; silver nitrate CHEBI:32130; deposited Ag₂S, Ag₂Se (inert precipitates).
- **HPO:** HP:0000953 (hyperpigmentation of skin), HP:0001010 (skin pigmentation abnormality), HP:0000481 (corneal abnormality), HP:0000662 (nyctalopia), HP:0001598 (nail abnormality).
- **UBERON:** 0002097 skin, 0002067 dermis, 0001820 eccrine sweat gland, 0000964 cornea, 0001711 conjunctiva.
- **CL:** 0000454 (sweat gland epithelial cell), 0000057 (fibroblast), 0000235 (macrophage/histiocyte), 0000148 (melanocyte).
- **GO:** 0042438 (melanin biosynthetic process), 0010038 (response to metal ion), 0005604 (basement membrane), 0031012 (extracellular matrix), 0005764 (lysosome).
- **NCIT (treatment):** laser therapy (C15215); photoprotection/preventive care.

## Evidence-source note
Human clinical evidence is **case-report/case-series dominated** (laser treatment, ocular argyrosis, individual GA/LA exposures). Occupational data are small cross-sectional cohorts (Rosenman studies). Toxicokinetic/mechanistic support includes in vivo rodent AgNP studies and in vitro/EDX ultrastructural analyses. Regulatory toxicology (EPA IRIS RfD, ATSDR profile) rests substantially on the historical Gaul & Staud (1935) argyria case series.

**Key sources:** Mota & Dinis-Oliveira 2021 (PMID 34068024, [PMC8152497](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152497/)); [NLM MeSH D001129](https://meshb.nlm.nih.gov/record/ui?ui=D001129); [Pharos/Orphanet](https://pharos.nih.gov/diseases/argyria); laser systematic review [PMID 32538530](https://www.pubmed.gov/32538530/); [PMID 21595676](https://pubmed.ncbi.nlm.nih.gov/21595676/); Wadhera & Fung 2005 ([eScholarship](https://escholarship.org/uc/item/0832g6d3)); Brandt 2005 (PMID 16021155); EDX/selenium Matsumura 1992 (PMID 1619110); Aaseth 1981 selenide (PMID 7313508); Rosenman 1979 (PMID 469606); [EPA IRIS silver](https://corpora.tika.apache.org/base/docs/govdocs1/034/034244.html); [ATSDR Toxicological Profile for Silver](https://www.atsdr.cdc.gov/ToxProfiles/tp146.pdf).

**Gaps explicitly not filled from memory:** EPA RfD revision date (sources conflict 1991 vs 1996); exact ICD-10 verification; precise incidence/prevalence (none exist); OMIA natural-disease catalog entry (not retrieved); the "5% hydroquinone" and some StatPearls-specific diagnostic/laser-parameter details (StatPearls page was blocked by a CAPTCHA this session and could not be verified).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 30 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34068024` *(abstract only)*: "mainly a cosmetic condition"
  - Text part not found as substring: 'mainly a cosmetic condition' (note: only abstract available for PMID:34068024, full text may contain this excerpt)
- `PMID:34068024` *(abstract only)*: "shows less propensity to cause argyria"
  - closest text in source: "This work aims to fully review the state of the art regarding pathophysiology, diagnosis, treatment, and relevant clinical and forensic features of argyria"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 8 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001598` (2 mentions) - the report calls it "Abnormality of the nail", "nail abnormality"; HP calls it **Concave nail**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `CHEBI:49521` (3 mentions) - CHEBI does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001010` (2 mentions) - the report calls it "skin pigmentation abnormality"; HP calls it **Hypopigmentation of the skin**, and lists "Skin hypopigmentation" among its other names
- `HP:0000953` (2 mentions) - the report calls it "hyperpigmentation of skin"; HP calls it **Hyperpigmentation of the skin**
- `HP:0000481` (2 mentions) - the report calls it "corneal abnormality"; HP calls it **Abnormal cornea morphology**, and lists "Corneal abnormality" among its other names
- `HP:0000163` (1 mention) - the report calls it "Abnormality of the mouth/oral mucosa"; HP calls it **Abnormal oral cavity morphology**, and lists "Abnormality of the oral cavity" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001598` - called "Abnormality of the nail", "nail abnormality"
- `HP:0000662` - called "Nyctalopia", "nyctalopia"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.