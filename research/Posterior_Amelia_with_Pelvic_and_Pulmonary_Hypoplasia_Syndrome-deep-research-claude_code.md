---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:48:08.424618'
end_time: '2026-12-03T15:52:37.551569'
duration_seconds: 269.13
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Posterior Amelia with Pelvic and Pulmonary Hypoplasia Syndrome
  mondo_id: MONDO:0011054
  category: Mendelian
  causal_genes: TBX4
  omim_id: OMIM:601360
  synonyms: Amelia, posterior, with pelvic and pulmonary hypoplasia syndrome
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 14
  num_turns: 22
  total_cost_usd: 0.998009825
  session_id: b8f89a3d-ce6d-40c4-9297-0895ef6cb7b5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 25
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011054
    reported_labels:
    - MONDO
    ontology_label: autosomal recessive amelia
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Posterior Amelia with Pelvic and Pulmonary Hypoplasia Syndrome
- **MONDO ID:** MONDO:0011054 (if available)
- **Causal gene(s):** TBX4
- **OMIM:** OMIM:601360
- **Synonyms:** Amelia, posterior, with pelvic and pulmonary hypoplasia syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Posterior Amelia with Pelvic and Pulmonary Hypoplasia Syndrome** covering all of the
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

Pulled the key 2019 paper and the MedGen record. Next I'm checking for later case reports, older descriptions, and the mouse-model papers.

**Disease:** Posterior amelia with pelvic and pulmonary hypoplasia syndrome (PAPPAS), MONDO:0011054 · OMIM:601360 · causal gene **TBX4** (T-box transcription factor 4; HGNC:11603; 17q23.2)

# TBX4-related posterior amelia with pelvic and pulmonary hypoplasia syndrome (PAPPAS): research report

**How to read this report**
- **Scope.** The report covers the disease defined by the identifiers above: autosomal recessive posterior amelia with pelvic and pulmonary hypoplasia, caused by biallelic loss of TBX4. When I say "monoallelic TBX4 disease" I mean the related dominant conditions, small patella syndrome and TBX4-related lung disease. They are covered only for context, for mechanism, and because heterozygous parents of affected fetuses have them.
- **How much evidence there is.** One primary human paper defines the TBX4 syndrome: Kariminejad et al., 2019 (PMID 31761294). I searched for later case reports and found none. All human phenotype data therefore come from one autopsied fetus and its relatives.
- **Ontology IDs.** I only include IDs that I actually retrieved. Otherwise I give the term label and mark it "(ID to verify)".
- **Access limits.** PubMed's E-utilities and some pages (PubMed record 2012129, KEGG, NCBI's genetic test registry GTR) were blocked or behind a captcha. Sections that depend on them say so.

---

## 1. Disease information

**Overview.** PAPPAS is an autosomal recessive, prenatally lethal or terminated malformation syndrome caused by homozygous TBX4 inactivating variants. MedGen, using OMIM's text, describes it as follows: absent lower limbs, severely hypoplastic or absent pelvic bones, sacral hypoplasia, and hypoplastic lungs with a pulmonary segmentation defect. Ambiguous genitalia have also been seen ([MedGen C1832432](https://www.ncbi.nlm.nih.gov/medgen/C1832432)).

The defining paper says: *"PAPPAS syndrome is caused by homozygous TBX4 inactivating mutations during embryogenesis in humans"* and *"SPS and PAPPAS are allelic diseases of TBX4 deficiency"* (Kariminejad et al., Am J Hum Genet 2019;105:1294–1301, PMID 31761294, [PMC6904794](https://pmc.ncbi.nlm.nih.gov/articles/PMC6904794)).

**Identifiers** (from [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1832432) and the [GARD record](https://rarediseases.info.nih.gov/assets/singles/16554.json))

| Resource | ID |
|---|---|
| MONDO | MONDO:0011054 |
| OMIM | 601360 (phenotype); TBX4 gene entry 601719 |
| Orphanet | ORPHA:1027, "Autosomal recessive amelia" — see the caveat below |
| UMLS / MedGen | C1832432 / 321955 |
| MeSH (supplementary concept) | C563338 |
| SNOMED CT | 726735000 |
| GARD | 0016554 |
| ICD-10 / ICD-11 | No disease-specific code listed. The ICD-10 Q72 (lower-limb reduction defects) chapter is the likely fallback; inferred, not retrieved |

**Synonyms:** PAPPAS; PAPPA syndrome; Amelia, posterior, with pelvic and pulmonary hypoplasia syndrome; Autosomal recessive amelia; Amelia, autosomal recessive.

**Caveat on the legacy Orphanet/GARD text.** The ORPHA:1027 description retrieved through GARD and NORD describes *"absence of the upper limbs and severe underdevelopment of the lower limbs"*, with minor facial anomalies, in *"three foetuses born to non consanguineous parents"* ([GARD](https://rarediseases.info.nih.gov/assets/singles/16554.json); [NORD](https://rarediseases.org/mondo-disease/autosomal-recessive-amelia/)).
- This is the opposite limb pattern to the TBX4 posterior amelia phenotype.
- It most likely reflects the older, pre-2019 content of OMIM 601360 ("amelia, autosomal recessive"). I could not retrieve the original citation, so this is inferred.
- Curators should not merge these legacy upper-limb phenotypes into the TBX4 entity without checking.

**Data source type.** All data are disease-level, aggregated from published case descriptions: OMIM, Orphanet and a single family study. There are no EHR or registry data.

---

## 2. Etiology

**Primary cause.** The cause is genetic: germline biallelic TBX4 loss of function (PMID 31761294).

**Genetic risk factors**
- Both parents are carriers. Heterozygous carriers are not silent: in both families the carrier parents had small patella syndrome (SPS) on X-ray (PMID 31761294).
- Both families were Iranian and consanguineous. One was "related," the other first cousins. Consanguinity is therefore the main population-level risk factor (PMID 31761294).
- **Modifiers.** None are known for PAPPAS. In monoallelic TBX4 lung disease, Karolak et al. showed that coding TBX4 variants combined with hypomorphic non-coding variants in a lung-specific enhancer on the other allele produce lethal lung developmental disorders, a "complex compound inheritance" model ("Complex Compound Inheritance of Lethal Lung Developmental Disorders Due to Disruption of the TBX-FGF Pathway", Am J Hum Genet 2019, PMID 30639323, [PMC6369446](https://pmc.ncbi.nlm.nih.gov/articles/PMC6369446)). This shows how dosage-sensitive TBX4 is. Its relevance to PAPPAS is inferred.

**Environmental risk, protective factors and gene–environment interactions.** None are reported. There are no data on protective variants or environmental modifiers.

---

## 3. Phenotypes

All features are congenital, present prenatally, severe and non-progressive. The frequencies are case counts from the 2019 paper (PMID 31761294). The only fully characterized case is fetus F1-IV:5 (homozygous p.Tyr113*, autopsied at 16 weeks). Family 1 had four affected pregnancies; Family 2 had one, whose genotype was not confirmed.

| Phenotype | Evidence (PMID 31761294) | Frequency | HPO suggestion |
|---|---|---|---|
| Complete absence of lower limbs | Seen in all affected pregnancies, by ultrasound, examination or autopsy; Family 2 fetus had bilateral absence of femur, tibia and fibula | 5/5 pregnancies | Amelia **HP:0009827** (retrieved, [GARD](https://rarediseases.info.nih.gov/assets/singles/16554.json)); "Aplasia of the lower limbs" / "Lower limb amelia" (ID to verify) |
| Absent or severely hypoplastic pelvic bones | X-ray: absent pelvic bones in F1-IV:5; "severe pelvic hypoplasia" on ultrasound | 1/1 imaged (2 by ultrasound) | "Aplasia of the pelvis" / "Hypoplastic pelvis" (ID to verify) |
| Sacral hypoplasia | X-ray in F1-IV:5 | 1/1 | "Sacral hypoplasia" (ID to verify) |
| Pulmonary hypoplasia with segmentation defect | Autopsy: severe hypoplasia with no apparent differentiation on microscopy | 1/1 | "Pulmonary hypoplasia"; "Abnormal lung lobation" (IDs to verify) |
| Ambiguous genitalia | F1-IV:5 and the term stillborn sibling | 2/2 examined | "Ambiguous genitalia" (ID to verify) |
| Anal atresia with rectoperineal fistula | Autopsy, F1-IV:5 | 1/1 | "Anal atresia"; "Rectoperineal fistula" (IDs to verify) |
| Atresia of external auditory canals | Autopsy, F1-IV:5 | 1/1 | "Atresia of the external auditory canal" (ID to verify) |
| Upper-limb muscular hypoplasia | Autopsy, F1-IV:5 | 1/1 | "Upper limb muscle hypoplasia" (ID to verify) |
| Mild pyelocaliceal dilatation | Microscopy, F1-IV:5 | 1/1 | "Pelvicalyceal dilatation"/"Hydronephrosis" (ID to verify) |
| Stillbirth / pregnancy loss | First Family 1 pregnancy stillborn at term | — | "Stillbirth" (ID to verify) |

**Normal findings in F1-IV:5:** forelimb skeleton, heart, liver and gastrointestinal tract.

**Growth at 16 weeks:** crown–rump length 120 mm (−0.09 SD), head circumference −1.08 SD, weight 77 g (−1.08 SD).

**Behavioral or laboratory phenotypes:** not applicable.

**Quality of life:** not assessable. No affected pregnancy produced a surviving liveborn. Pulmonary hypoplasia of this severity would be expected to be lethal; this is inferred.

---

## 4. Genetic and molecular information

**Gene**
- TBX4, T-box transcription factor 4: HGNC:11603; NCBI Gene 9496; Ensembl ENSG00000121075; UniProt P57082; 17q23.2.
- Protein of 545 amino acids, with the T-box DNA-binding domain at about residues 66–255 (CDD cd00182).
- UniProt function: *"Transcriptional regulator that has an essential role in the organogenesis of lungs, pelvis, and hindlimbs"* ([NCBI Gene 9496](https://www.ncbi.nlm.nih.gov/gene/9496); [GeneCards](https://genecards.org/card/TBX4)).

**Pathogenic variants** (PMID 31761294; transcript NM_001321120.1, exon 4)

| Variant | Type | Zygosity in fetus | Evidence | Population frequency |
|---|---|---|---|---|
| c.339T>A, p.(Tyr113*) | Nonsense | Homozygous (F1-IV:5); both parents heterozygous with SPS; unaffected sons non-carriers | No TBX4 transcript detected by RT-PCR, interpreted as nonsense-mediated decay: *"may therefore constitute the first protein-null or knockout TBX4 allele in humans"* | "Private": absent from dbSNP, EVS, ExAC and Iranome |
| c.379T>A, p.(Tyr127Asn) | Missense in the T-box domain | Fetus **not genotyped**; both parents heterozygous with SPS | CADD 29.8; SIFT and MutationTaster predict damaging; **no functional assay** | Absent from ExAC and from an in-house set of 10,000 exomes |

- **ACMG/ClinVar classification:** not retrieved. Treat p.Tyr113* as likely pathogenic or pathogenic, and p.Tyr127Asn as at most likely pathogenic or a VUS, given that the affected fetus was not genotyped. This is my assessment, not a ClinVar entry.
- **Origin:** germline.
- **Functional consequence:** loss of function, or null in the case of p.Tyr113*.
- **Allelic disorders (dosage spectrum):**
  - Heterozygous TBX4 loss of function causes SPS, also called ischiocoxopodopatellar syndrome, OMIM 147891 (Bongers et al., Am J Hum Genet 2004, PMID 15106123, [PubMed](https://pubmed.ncbi.nlm.nih.gov/15106123/)).
  - Heterozygous TBX4 variants or 17q23 deletions cause neonatal and childhood pulmonary hypertension and developmental lung disease. Galambos et al. 2019 (PMID 31151956) studied 19 children with six 17q23 deletions and 12 likely damaging mutations, and concluded that these *"underlie a new form of developmental lung disease manifesting with severe, often biphasic pulmonary hypertension"* ([ERS](https://publications.ersnet.org/highwire_display/entity_view/node/559294/full)).
  - The 2019 authors call this *"a spectrum of severity driven by either monoallelic or biallelic TBX4 deficiency."*
- **Modifier genes:** none established for PAPPAS. The non-coding lung enhancer alleles above are a candidate class (PMID 30639323).
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** 17q23.1q23.2 deletions spanning TBX4 cause the monoallelic phenotype (PMID 31151956). A deletion on one allele combined with a loss-of-function variant on the other would in theory cause PAPPAS, but no such case has been reported; this is inferred.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. The disease is entirely genetic. Thalidomide-type limb reduction is part of the differential diagnosis only (section 10).

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic germline TBX4 null or loss-of-function variants (p.Tyr113*, p.Tyr127Asn) **lead to** loss of TBX4 mRNA through nonsense-mediated decay (shown for p.Tyr113* by absent transcript; NMD itself is inferred), and so **result in** no functional TBX4 transcription factor in the lateral plate mesoderm derivatives that normally express it (PMID 31761294).
2. Loss of TBX4 in the hindlimb-field mesenchyme **leads to** failure to maintain the hindlimb outgrowth program.
   - TBX4 and TBX5 are *"upstream regulators of FGF10 and RSPO2, which drive the outgrowth of all four limb buds"* (PMID 31761294).
   - Dominant-negative Tbx4/Tbx5 in chick causes *"a limbless phenotype... with repression of both Wnt and Fgf genes"* (Takeuchi et al., Development 2003;130:2729, doi:10.1242/dev.00474).
   - In mice, *"hindlimb bud induction occurs normally without Tbx4, but outgrowth fails"*, and conditional deletion after limb-bud onset *"alters neither limb outgrowth nor expression of Fgf10"* (Naiche & Papaioannou 2003, PMID 12736212; Development 2007;134:93, doi:10.1242/dev.02712). This defines an early critical window.
3. → **Branch A (limb/pelvis):** without FGF10-driven outgrowth of the bud and girdle mesenchyme, no femur, tibia or fibula forms and the pelvic girdle is absent or hypoplastic. The result is **posterior amelia plus pelvic and sacral hypoplasia.** The forelimb is spared because it depends on TBX5 (PMID 31761294; Xenopus crispants had hindlimb defects only).
4. → **Branch B (lung):** loss of mesenchymal TBX4 lowers Fgf10 in lung mesenchyme, which reduces epithelial FGF targets (Bmp4, Spry2, Etv5) and impairs branching morphogenesis.
   - In mice, *"Tbx4 and Tbx5 interact with each other and act upstream of the Fgf10 signaling pathway"*, and Tbx4/Tbx5-deficient lungs show *"severely reduced lung branching"* (Arora, Metzger & Papaioannou, PLoS Genet 2012, PMID 22876201, [PMC3410851](https://pmc.ncbi.nlm.nih.gov/articles/PMC3410851)).
   - The outcome is **pulmonary hypoplasia with abnormal lobation/segmentation**. The human link is inferred from the mouse work and from the autopsy.
5. → **Branch C (other posterior derivatives):** Tbx4-lineage cells give rise to allantois, hindlimb and external genitalia from a single mesenchymal domain (Naiche et al. 2011, per search summary; PMID not retrieved). This plausibly explains the **ambiguous genitalia and anorectal malformation**; the link is inferred. In mice, loss of Tbx4 also prevents chorio-allantoic fusion and causes death around E10.5 (PMID 12736212). The equivalent in humans is unknown, since human fetuses can reach term.
6. → Severe pulmonary hypoplasia **results in** non-viability. This is inferred, because all pregnancies were terminated or stillborn.

**Checklist**

| Area | Findings |
|---|---|
| Pathways | FGF10–FGFR2b signaling; Wnt/Fgf limb-initiation loop; RSPO2; SHOX2 (TBX4 activates Shox2 in mouse hindlimb, per PMID 31761294) |
| Protein dysfunction | Loss of a T-box DNA-binding transcription factor (null allele; missense in the DNA-binding domain) |
| Metabolic, immune, tissue-damage changes | Not applicable. This is a disorder of developmental patterning and growth |
| Omics, single-cell, CRISPR screens | No human data |
| Suggested GO terms (IDs to verify) | hindlimb morphogenesis; embryonic hindlimb morphogenesis; lung development; lung morphogenesis; branching involved in lung morphogenesis; pelvic girdle development; fibroblast growth factor receptor signaling pathway; DNA-binding transcription factor activity, RNA polymerase II-specific |
| Suggested CL terms (IDs to verify) | lateral plate mesoderm cell / limb mesenchymal cell; lung mesenchymal (fibroblast) cell; lung epithelial progenitor (indirectly affected) |

---

## 7. Anatomical structures affected

- **Primary organs.** UBERON labels, IDs to verify:
  - hindlimb / lower limb (femur, tibia, fibula, foot)
  - pelvic girdle (ilium, ischium, pubis)
  - sacrum
  - lung
- **Secondary or associated:** external genitalia, anus and rectum, external acoustic meatus, upper-limb musculature, renal pelvis.
- **Body systems:** musculoskeletal, respiratory, genitourinary and digestive (anorectal).
- **Tissue and cell level:** lateral plate mesoderm–derived limb and girdle mesenchyme; lung splanchnic mesenchyme, with the epithelium affected secondarily.
- **Subcellular level:** nucleus. GO cellular component "nucleus" and "transcription regulator complex", IDs to verify. Zebrafish *pelvic finless* alleles lie in the TBX4 nuclear localization signal, which supports nuclear function (Don et al., Biol Open 2016, PMID 26892237, [PMC4810746](https://pmc.ncbi.nlm.nih.gov/articles/PMC4810746)).
- **Laterality:** bilateral and symmetric lower-limb absence. Xenopus F0 crispants were unilateral only because of the unilateral injection.

---

## 8. Temporal development

- **Onset:** congenital, determined in the embryonic period. In humans the hindlimb bud appears around the 5th week, a standard embryology fact not taken from a retrieved source. Ultrasound detected the defect by 15–16 weeks (PMID 31761294).
- **Course:** stable malformation. There is no progression, staging or remission.
- **Critical period:** TBX4 is needed before or at hindlimb-field specification. Later loss is tolerated for limb outgrowth (mouse, doi:10.1242/dev.02712).
- **Duration:** prenatal or perinatal lethal, based on observed cases.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive ([GARD](https://rarediseases.info.nih.gov/assets/singles/16554.json); PMID 31761294). Heterozygotes are themselves affected by SPS, so the inheritance is better described as **semi-dominant / dosage-dependent**.
- **Penetrance and expressivity:**
  - Biallelic: penetrance complete in the reported cases (n is very small).
  - Heterozygous: SPS was present in all 4 carrier parents, but SPS expressivity is variable.
- **Anticipation, germline mosaicism:** not reported.
- **Consanguinity:** present in both families.
- **Founder effects:** both families are Iranian, with private variants. No founder allele has been shown.
- **Epidemiology:**
  - Prevalence is unknown: 2 families, 5 affected pregnancies, 1 molecularly confirmed fetus.
  - GARD lists generic placeholder estimates (US 1,000; world "1 to 8,000"). These do not appear to be evidence-based and should not be used.
- **Sex ratio and carrier frequency:** no data. The carrier frequency of TBX4 loss-of-function alleles is not established. SPS, the heterozygous state, is rare.

---

## 10. Diagnostics

- **Prenatal imaging:**
  - Second-trimester ultrasound showing bilateral absence of the femur, tibia and fibula with a hypoplastic pelvis, at 15–16 weeks (PMID 31761294).
  - Post-mortem X-ray for the pelvis and sacrum.
  - Autopsy with lung histology.
- **Genetic testing:**
  - Exome sequencing identified both variants (PMID 31761294). Exome or genome sequencing, or a limb-malformation or skeletal panel including TBX4, is appropriate.
  - MedGen lists 6 GTR tests for this condition: 5 sequence analysis, 3 deletion/duplication, 1 targeted variant ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C1832432)). I could not read the individual GTR entries.
  - Chromosomal microarray can detect 17q23 deletions.
  - RT-PCR on fetal tissue supported the null effect of p.Tyr113*.
- **Parental evaluation:** pelvic and knee X-rays of the parents are an inexpensive clue. Look for small or absent patellae, ischiopubic ossification defects, an "axe-cut" infra-acetabular notch, sandal gap, and short 4th and 5th rays (PMID 31761294; SPS, PMID 15106123).
- **Biomarkers, omics, criteria:** none exist. There are no formal diagnostic criteria.
- **Differential diagnosis:**
  - Tetra-amelia syndrome (WNT3; RSPO2, which also causes pulmonary hypoplasia). All four limbs are affected.
  - Caudal regression / sirenomelia. These show sacral agenesis and fused lower limbs rather than absent ones, and are associated with maternal diabetes.
  - Femoral hypoplasia–unusual facies syndrome.
  - Amniotic band sequence.
  - Thalidomide or other teratogenic limb reduction.
  - The legacy ORPHA:1027 phenotype of upper-limb amelia (section 1).
  - Distinguishing features in this list are standard clinical knowledge, not specifically retrieved.

---

## 11. Outcome and prognosis

- **Survival:**
  - No liveborn survivor has been reported.
  - Outcomes in the reported pregnancies: one stillbirth at term; terminations at 16 weeks (two in Family 1, one in Family 2); one miscarriage in Family 2, whose phenotype was not reported (PMID 31761294).
  - The authors note that "knockout fetuses can reach full term."
- **Main cause of non-viability:** severe pulmonary hypoplasia (inferred).
- **Morbidity, quality of life, prognostic biomarkers:** not applicable or no data.

---

## 12. Treatment

No disease-specific therapy exists. There are no clinical trials, gene or cell therapies, or pharmacogenomic data. In ClinicalTrials.gov terms, none were found in the retrieved sources.

Management is reproductive and perinatal:
- genetic counseling;
- prenatal diagnosis with the option of pregnancy termination;
- perinatal palliative or comfort care if the pregnancy continues.

Hypothetical survivors would need respiratory support, prosthetics and orthopedic care, and anorectal and genital surgery. This is inferred; no cases exist.

Suggested NCIT intervention concepts (IDs to verify): Genetic Counseling; Prenatal Diagnosis; Termination of Pregnancy; Palliative Care.

---

## 13. Prevention

- **Primary prevention:**
  - Carrier testing of relatives once a familial variant is known.
  - Preimplantation genetic testing (PGT-M) or prenatal diagnosis by chorionic villus sampling or amniocentesis for carrier couples. Recurrence risk is 25% per pregnancy for an autosomal recessive condition (standard genetics).
- **Secondary prevention:** early (first or second trimester) anomaly ultrasound.
- **Counseling points specific to this gene:**
  - Carrier parents are themselves mildly affected with SPS.
  - Heterozygous TBX4 carriers may have a risk of pulmonary arterial hypertension (PMID 31151956), so counseling should consider cardiopulmonary assessment of carrier relatives. This is an inference from the monoallelic literature.
  - When a fetus has unexplained posterior amelia, checking both parents for SPS can quickly suggest TBX4.
- **Vaccination, prophylaxis, public-health measures:** not applicable.

---

## 14. Other species and natural disease

- **Zebrafish (*Danio rerio*, NCBITaxon:7955):** the naturally occurring *pelvic finless* strain carries tbx4 mutations in the nuclear localization signal. A TALEN tbx4 knockout reproduced pelvic fin loss, so this is a natural model of hindlimb loss (Don et al. 2016, PMID 26892237, [ZFIN ZDB-PUB-160220-10](https://www.zfin.org/ZDB-PUB-160220-10)). The 2019 paper describes the mutant as viable and fertile.
- **Seahorse (*Hippocampus comes*):** has lost Tbx4, which is consistent with its lack of pelvic fins (cited in PMID 31761294).
- **Orthologs:** Tbx4 in mouse, *X. tropicalis*, chick and zebrafish. Ortholog Gene IDs were not retrieved.
- **Domestic animals:** OMIA was not searched successfully, and no domestic-animal disease was identified.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Genotype | Phenotype | How well it matches human PAPPAS | Source |
|---|---|---|---|---|
| Mouse, *Tbx4* null | Germline knockout | Hindlimb bud induced but fails to grow out; allantois fails to grow and fuse with the chorion; death around E10.5; lung buds still form; heterozygotes have a transient allantois defect | Hindlimb: yes. Lung and pelvis cannot be assessed because of early lethality | Naiche & Papaioannou, Development 2003;130:2681, PMID 12736212 |
| Mouse, conditional *Tbx4* | Timed Cre deletion | Early deletion blocks outgrowth; later deletion does not; no role in hindlimb identity | Defines the critical window | Naiche & Papaioannou, Development 2007;134:93, doi:10.1242/dev.02712 |
| Mouse, *Tbx4*/*Tbx5* lung conditionals | Compound conditional knockouts | Reduced branching, lower Fgf10/Bmp4/Spry2/Etv5, tracheal cartilage defects | Models the pulmonary hypoplasia | PMID 22876201 |
| Chick | Dominant-negative Tbx4 (retroviral) | Limbless phenotype with Wnt/Fgf repression. Per PMID 31761294, legless chicks with a deformed pelvis and absent pubis | Hindlimb and pelvis | doi:10.1242/dev.00474 |
| *Xenopus tropicalis* | F0 CRISPR/Cas9 tbx4 | Unilateral hindlimb hypoplasia in 6.7–10% of crispants, with fewer toes, a shorter femur and dislocated hip and knee; forelimbs normal. Near-complete editing caused death before limb formation, "potentially due to lung defects" | Supports human variant causality; mosaic, incomplete | PMID 31761294 |
| Zebrafish *

The report was cut off at the end of Section 15. Here is the remainder.

| Model | Genotype | Phenotype | Match to human PAPPAS | Source |
|---|---|---|---|---|
| Zebrafish | *pelvic finless* natural alleles (TBX4 nuclear localization signal) and TALEN *tbx4* knockout | Homozygotes lose pelvic fins; heterozygotes develop them normally; mutants viable and fertile | Posterior appendage loss only; no pelvis/lung counterpart, and no lethality | Don et al., Biol Open 2016;5:359, PMID 26892237, [PMC4810746](https://pmc.ncbi.nlm.nih.gov/articles/PMC4810746), [ZFIN ZDB-PUB-160220-10](https://www.zfin.org/ZDB-PUB-160220-10) |

**Cross-model summary**
- No single model reproduces the full human syndrome. The mouse null dies at E10.5 from the allantois/placental defect, before the pelvis and lung phenotypes can develop — a species difference, since human homozygotes can reach term (PMID 31761294, PMID 12736212).
- Hindlimb/pelvic loss with spared forelimbs is reproduced across mouse, chick, *Xenopus* and zebrafish — strong evidence for evolutionary conservation of the TBX4 posterior-appendage requirement.
- The pulmonary component is modeled only in *Tbx4;Tbx5* compound conditional mice (PMID 22876201); the *Xenopus* lethality before limb formation was attributed to lung defects, but this was not demonstrated.
- Not reported for this disease: iPSC lines, organoids, patient-derived cell lines, rat models, or invertebrate models.

**Model resources:** MGI (mouse), ZFIN (zebrafish — record retrieved above), Xenbase (*X. tropicalis*), Alliance of Genome Resources. I did not retrieve specific allele IDs from MGI or IMSR in this session, so no stock numbers are given.

---

## Summary of evidence gaps

Flagging these for the knowledge-base entry, since most of them cannot be filled from current literature:

1. **One molecularly confirmed patient.** Only fetus F1-IV:5 (homozygous p.Tyr113*) has both a genotype and an autopsy. The Family 2 fetus was never genotyped, so p.Tyr127Asn is supported only by parental segregation with SPS and in silico scores — no functional assay.
2. **No published cases since 2019.** My searches returned no PAPPAS case reports from 2020–2026.
3. **The legacy ORPHA:1027 / GARD description contradicts the TBX4 phenotype** (upper-limb amelia, non-consanguineous parents, three fetuses). Its primary citation could not be retrieved, and it should not be merged into the TBX4 entity without verification.
4. **Identifiers not retrieved:** ClinVar classifications for either variant, gnomAD frequencies (the paper predates gnomAD-based reporting and cites ExAC/Iranome), ICD-10/ICD-11 codes, and most HPO/UBERON/GO/CL/NCIT numeric IDs. Only HP:0009827 (Amelia) and the identifier table in Section 1 were directly retrieved.
5. **Tooling limits this session:** NCBI E-utilities was not permitted, and PubMed record pages, GTR condition pages, and KEGG H03079 returned captcha or 403 responses. Phenotype frequencies therefore come from the full text of PMID 31761294 rather than from a curated HPO annotation file.
6. **Absent by nature of the disease:** epidemiology, survival statistics, quality-of-life data, treatment outcomes, biomarkers, omics profiling, and any environmental or protective factors.

**Sources:**
- [Kariminejad et al. 2019, Am J Hum Genet (PMID 31761294, PMC6904794)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6904794) · [PubMed record](https://www.pubmed.gov/31761294/)
- [MedGen C1832432 / UID 321955](https://www.ncbi.nlm.nih.gov/medgen/C1832432)
- [GARD 0016554 (JSON)](https://rarediseases.info.nih.gov/assets/singles/16554.json) · [NORD: autosomal recessive amelia](https://rarediseases.org/mondo-disease/autosomal-recessive-amelia/)
- [NCBI Gene 9496 (TBX4)](https://www.ncbi.nlm.nih.gov/gene/9496) · [GeneCards TBX4](https://genecards.org/card/TBX4)
- [Bongers et al. 2004, small patella syndrome (PMID 15106123)](https://pubmed.ncbi.nlm.nih.gov/15106123/)
- [Galambos et al. 2019, Eur Respir J (PMID 31151956)](https://publications.ersnet.org/highwire_display/entity_view/node/559294/full)
- [Karolak et al. 2019, TBX-FGF pathway (PMID 30639323, PMC6369446)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6369446)
- [Arora, Metzger & Papaioannou 2012, PLoS Genet (PMID 22876201, PMC3410851)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3410851)
- [Naiche & Papaioannou 2003, Development 130:2681 (PMID 12736212)](https://cob.silverchair.com/dev/article-split/130/12/2681/52063/Loss-of-Tbx4-blocks-hindlimb-development-and)
- [Naiche & Papaioannou 2007, Development 134:93](https://cob.silverchair.com/dev/article/134/1/93/52737/Tbx4-is-not-required-for-hindlimb-identity-or-post)
- [Takeuchi et al. 2003, Development 130:2729](https://scilit.com/publications/656db939c0b3406a4f9f1fa85e2b7388)
- [Don et al. 2016, Biol Open (PMID 26892237, PMC4810746)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4810746) · [ZFIN](https://www.zfin.org/ZDB-PUB-160220-10)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011054` (2 mentions) - the report calls it "MONDO"; MONDO calls it **autosomal recessive amelia**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.