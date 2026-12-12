---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:54:06.664100'
end_time: '2026-12-03T16:01:34.096052'
duration_seconds: 447.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Periventricular Nodular Heterotopia 6
  mondo_id: MONDO:0014240
  category: Mendelian
  causal_genes: ERMARD
  omim_id: OMIM:615544
  synonyms: ERMARD periventricular nodular heterotopia; periventricular nodular heterotopia
    caused by mutation in ERMARD; periventricular nodular heterotopia type 6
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 9
  num_turns: 17
  total_cost_usd: 2.29331147
  session_id: da9d5b44-af93-445b-9737-1113eeb64b9d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 55
  retrieval_calls: 53
  assistant_text_blocks: 2
citation_count: 19
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC6738255
  - PMC:PMC4243269
  relevance_assessed: 12
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 12
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 3
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0061269
    reported_labels:
    - Disease Ontology
    ontology_label: periventricular nodular heterotopia 6
  labels_variant: 1
  unresolvable_prefixes:
  - MIM
  - OMIM
  - ORPHA
  service_unreachable: 12
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Periventricular Nodular Heterotopia 6
- **MONDO ID:** MONDO:0014240 (if available)
- **Causal gene(s):** ERMARD
- **OMIM:** OMIM:615544
- **Synonyms:** ERMARD periventricular nodular heterotopia; periventricular nodular heterotopia caused by mutation in ERMARD; periventricular nodular heterotopia type 6
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Periventricular Nodular Heterotopia 6** covering all of the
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

Still gathering sources: next I'm pulling the abstracts through Europe PMC, plus the OMIM mirror text.

# Periventricular Nodular Heterotopia 6 (PVNH6; MONDO:0014240; OMIM 615544): Disease Characteristics Report

**How I read the request:** This report covers PVNH6 as OMIM and MONDO define it: a disorder of neuronal migration attributed to a heterozygous variant in **ERMARD** (endoplasmic reticulum membrane-associated RNA degradation protein; formerly *C6orf70*) at chromosome 6q27. The disorder rests on a single published patient with a de novo missense variant (Conti et al., *Brain* 2013, PMID 24056535). The same paper also described a larger group of patients with **6q27 terminal deletions**. Those deletions remove several genes at once (a contiguous-gene syndrome) and are not the same entity. I report the deletion findings separately and mark them as such. Most sections of the template (treatment trials, epidemiology, models, omics) have no PVNH6-specific data, and I say so where that applies.

**Source limitations:** OMIM pages (403), ClinVar (CAPTCHA), gnomAD (JavaScript-only page) and the Watrin et al. review PDF (unreadable stream) could not be retrieved. Variant details that would normally come from those sources are taken from secondary summaries and flagged.

---

## 1. Disease Information

**Overview.** PVNH6 is an autosomal dominant malformation of cortical development. Some neurons fail to migrate away from the ventricular lining and form nodules of grey matter along the walls of the lateral ventricles. The one reported patient was a girl assessed at 7 years. She had delayed psychomotor development, delayed speech, strabismus, and seizures with hypsarrhythmia beginning at 3 months. MRI showed bilateral periventricular nodules in the frontal horns. She carried a de novo heterozygous ERMARD missense variant, I250N (OMIM-derived summaries: [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12155), [Pharos](https://pharos.nih.gov/idg/diseases/MIM:615544)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0014240 "periventricular nodular heterotopia 6" | OLS4 lookup |
| OMIM (phenotype) | 615544 | [MGI](https://www.informatics.jax.org/disease/OMIM:615544) |
| OMIM (gene) | 615532 (ERMARD) | [OMIM](https://www.omim.org/entry/615532) |
| Disease Ontology | DOID:0061269 | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:615544) |
| MedGen | C3809872 | [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C3809872/index.html?cmd=HTOn) |
| Orphanet | No PVNH6-specific code found. ORPHA:98892 is the broader PNH grouping (mapped to MONDO:0020341) | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/12724.json) |
| ICD-10 / ICD-11 / MeSH | Not retrieved | — |

**Synonyms:** PVNH6; ERMARD periventricular nodular heterotopia; periventricular nodular heterotopia caused by mutation in ERMARD; periventricular nodular heterotopia type 6.

**Type of information:** All data come from one published individual patient plus aggregated database records (OMIM, MONDO, ClinGen). There is no EHR or registry data.

---

## 2. Etiology

**Causal factor (genetic).** A heterozygous variant in ERMARD. In Conti et al. 2013 (PMID 24056535), whole-exome sequencing of 14 patients with isolated PNH found one patient (PNH, developmental delay, epilepsy) with "a de novo missense mutation in the chromosome 6 open reading frame 70 (C6orf70) gene", inside the minimal deleted region of 6q27 ([ORA record](https://ora.ox.ac.uk/objects/uuid:55b14380-17ae-4243-b639-f6df23d5e54a); [Brain abstract](https://academic.oup.com/brain/article-abstract/136/11/3378/323251)).

**How strong the gene–disease link is.** ClinGen's Brain Malformations expert panel rated ERMARD–periventricular nodular heterotopia (MONDO:0020341, AD) as **Limited** (evaluated 04/24/2024, reported 07/02/2024). ClinGen's dosage score for haploinsufficiency is **1, "Little Evidence for Haploinsufficiency"** (2013). GenCC lists 6 "Limited" and 1 "Supportive" assertions ([ClinGen HGNC:21056](https://search.clinicalgenome.org/kb/genes/HGNC:21056)).

**Evidence that conflicts or competes**
- **PNH with ERMARD intact.** Hanna et al. 2019 (PMID 31602192) reported a girl with an 18-kb 6q27 deletion that did not include ERMARD and narrowed the critical region to 325 kb (DLL1, PSMB1, TBP, PDCD2). They wrote: "We hypothesize that DLL1 is responsible for brain malformations and possibly interacts with other adjacent genes." They also wrote: "In our patient, ERMARD was not deleted, yet PNH was observed, possibly due to DLL1 impairment" ([PMC6738255](https://pmc.ncbi.nlm.nih.gov/articles/PMC6738255)).
- **ERMARD loss without PNH.** In Zhou et al. 2014 (PMID 25426168), a fetus with a 6q27 deletion removing one copy of C6orf70 had "no evidence of PNH ... suggesting that haploinsufficiency of C6orf70 for PNH has variable phenotypic expression" ([PMC4243269](https://pmc.ncbi.nlm.nih.gov/articles/PMC4243269)).
- **DLL1 as a separate cause.** Fischer-Zirnsak et al. 2019 (PMID 31353024) showed that heterozygous DLL1 loss causes a neurodevelopmental disorder in 15 individuals from 12 families. Features included intellectual disability, autism, seizures and variable brain malformations: "heterozygous DLL1 pathogenic variants cause a variable neurodevelopmental phenotype and multi-systemic features" ([PMC6731356](https://pmc.ncbi.nlm.nih.gov/articles/PMC6731356)).

**Risk factors**
- Genetic: a de novo ERMARD variant, or a 6q27 terminal or interstitial deletion that includes ERMARD.
- No environmental, sex, age or lifestyle risk factors have been reported.

**Protective factors and gene–environment interactions:** None reported. CTD and GWAS sources hold no PVNH6-specific data (not retrieved).

---

## 3. Phenotypes

Frequencies are given as counts in the single reported carrier of a point variant (n = 1). These are not population percentages.

| Phenotype | HPO | Type | Onset | Frequency (PVNH6) |
|---|---|---|---|---|
| Periventricular nodular heterotopia (bilateral, frontal horns) | HP:0032388 | Imaging sign | Congenital (present from fetal development) | 1/1 |
| Seizures | HP:0001250 | Sign/symptom | Infancy (3 months) | 1/1 |
| Hypsarrhythmia | HP:0002521 | EEG finding | Infancy (3 months) | 1/1 |
| Global developmental delay (delayed psychomotor development) | HP:0001263 | Developmental | Infancy/childhood | 1/1 |
| Delayed speech and language development | HP:0000750 | Developmental | Childhood | 1/1 |
| Strabismus | HP:0000486 | Physical sign | Childhood | 1/1 |

Source for the table: OMIM-derived summary of Conti et al. 2013 ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12155); [Pharos](https://pharos.nih.gov/idg/diseases/MIM:615544)).

Hypsarrhythmia with onset at 3 months suggests infantile spasms (HP:0012469, Infantile spasms; HP:0011097, Epileptic spasm). The retrieved summaries do not explicitly use the word "spasms", so this term is an inference.

**Findings from the 6q27 deletion cohort (contiguous-gene syndrome, not PVNH6 itself).** Conti et al. described 12 deletion carriers with a variable mix of PNH, corpus callosum dysgenesis, colpocephaly, cerebellar hypoplasia and polymicrogyria. "These anatomic features were mainly associated with epilepsy, ataxia and cognitive impairment" (PMID 24056535). Peddibhotla et al. 2015 (PMID 24736736) reported 7 further patients: "All patients had structural brain abnormalities."

**Severity, course and quality of life.** Severity cannot be estimated from n = 1. Infantile-onset epilepsy with hypsarrhythmia and developmental delay suggests a significant neurodevelopmental burden. No quality-of-life instruments (EQ-5D, SF-36) have been applied to PVNH6.

---

## 4. Genetic / Molecular Information

**Gene:** ERMARD. Identifiers: HGNC:21056; NCBI Gene 55780; Ensembl ENSG00000130023; UniProt Q5T6L9 (canonical isoform 631 aa); chromosome 6q27. Aliases: C6orf70, dJ266L20.3, PVNH6 ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/55780); [Human Protein Atlas](https://v24.proteinatlas.org/ENSG00000130023-ERMARD/summary/gene); [SWISS-MODEL Q5T6L9](https://swissmodel.expasy.org/repository/uniprot/Q5T6L9)).

**Protein:**
- NCBI's summary says it contains two transmembrane domains near the C-terminus and is located in the endoplasmic reticulum ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/55780)).
- UniProt's function line is tentative: "May play a role in neuronal migration during embryonic development."
- The "RNA degradation" in the gene name is not supported by any experiment I found.

**Pathogenic variants**

| Variant | Type | Origin | Classification | Source |
|---|---|---|---|---|
| p.Ile250Asn (I250N); OMIM allelic variant 615532.0001 | Missense | De novo, germline, heterozygous | OMIM allelic variant. ClinVar classification and c. nomenclature **not retrieved** (ClinVar blocked) | OMIM-derived summaries |
| 6q27 deletions including ERMARD (about 1.2–1.7 Mb minimal regions) | Structural (CNV) | Germline, often de novo | Associated with a contiguous-gene syndrome | PMID 24056535, 24736736 |

**Functional effect.** In human cell lines, wild-type C6orf70 "shows primarily a cytoplasmic vesicular puncta-like distribution", and the mutation changed the protein's stability and its distribution within the cell (Conti 2013, [ORA](https://ora.ox.ac.uk/objects/uuid:55b14380-17ae-4243-b639-f6df23d5e54a)). The proposed mechanism is loss of function or haploinsufficiency. This is inferred from the rat knockdown with rescue; it has not been demonstrated in humans.

**Population constraint.** gnomAD v4.0, as shown on ClinGen: pLI 0 and LOEUF ≈1 (ENST00000366773) ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:21056)). This means the gene **does not appear intolerant of loss-of-function variants in the general population**, which weakens a simple haploinsufficiency model. Missense Z and the allele frequency of I250N were not retrieved.

**Modifier genes.** The deletion literature proposes that neighbouring 6q27 genes (DLL1, PHF10, THBS2, TBP) shape the phenotype. Conti et al. concluded the complex phenotype "likely results from the combined haploinsufficiency of contiguous genes." Peddibhotla et al.: "The smallest region of overlap spans 1.7 Mb and contains DLL1, THBS2, PHF10, and C6orf70 (ERMARD)" (PMID 24736736).

**Epigenetics:** No data.

**Chromosomal abnormalities:**
- 6q27 terminal deletions (6q terminal deletion syndrome), including one derived from dic(6;18)(q27;p10) (PMID 25426168).
- Schumann et al. 2016 (PMID 27087860) implicated the 6q27/ERMARD region in fetal ventriculomegaly using array karyotyping.
- Cellini et al. 2019 (PMID 30683929) found CNVs in 15 of 42 PNH patients, showing extreme genetic heterogeneity, and recommended array-CGH as a first-line test.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been reported for PVNH6. Not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous ERMARD missense variant (p.Ile250Asn) **or** a 6q27 deletion removing one ERMARD copy *(demonstrated in humans: PMID 24056535)*
2. → **leads to** reduced stability and abnormal distribution of the ERMARD protein within the cell *(demonstrated in human cell lines for the missense variant: PMID 24056535)*
3. → **leads to** loss of ERMARD function in neural progenitors and migrating neurons of the developing cortex *(inferred: dosage loss modelled by RNAi; not directly measured in patients)*
4. → **results in** failure of radially migrating neurons to leave the ventricular zone *(demonstrated in rat: "Silencing of C6orf70 in the developing rat neocortex produced periventricular nodular heterotopia", rescued by wild-type human C6orf70; PMID 24056535)*
5. → **results in** nodules of grey matter along the lateral ventricles (PNH) *(demonstrated: patient MRI and rat model)*
6. → **leads to** misplaced, hyperexcitable neural networks, causing infantile-onset seizures with hypsarrhythmia, and to abnormal cortical development causing developmental and speech delay *(inferred: a general PNH mechanism, not shown for ERMARD specifically)*

**Branch (deletion carriers only):** losing neighbouring genes at the same time (DLL1, a Notch ligand; PHF10; THBS2; TBP) adds corpus callosum dysgenesis, cerebellar hypoplasia, polymicrogyria, ataxia and intellectual disability. "Silencing of the contiguous Phf10 or Dll1 genes only produced slightly delayed migration but not periventricular nodular heterotopia" (PMID 24056535). DLL1 haploinsufficiency on its own causes a neurodevelopmental disorder (PMID 31353024).

**Detail**
- **Pathways:** Vesicle-mediated or membrane trafficking is the proposed category. Conti et al. describe vesicular puncta, and Cellini 2019 found PNH-associated CNV genes enriched for vesicle-mediated transport (PMID 30683929). No KEGG or Reactome pathway membership specific to ERMARD was found. Notch signalling is relevant only through DLL1 in deletion carriers.
- **Where the protein sits:** Two descriptions exist. One says ER (NCBI Gene; UniProt GO:0005783 and GO:0005789). The other says cytoplasmic vesicular puncta (Conti 2013 cell lines).
- **Metabolic, immune, tissue-damage and epigenetic involvement:** None reported.
- **Omics:** No transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen studies specific to PVNH6. Human Protein Atlas has single-cell expression data for ERMARD ([HPA](https://v24.proteinatlas.org/ENSG00000130023-ERMARD/single+cell)), but I did not extract its values.

**Suggested ontology terms**
- GO biological process:
  - GO:0001764 neuron migration
  - GO:0021799 cerebral cortex radially oriented cell migration
- GO cellular component:
  - GO:0005789 endoplasmic reticulum membrane
  - GO:0031410 cytoplasmic vesicle
- CL cell types:
  - CL:0000540 neuron (migrating cortical neurons)
  - CL:0000681 radial glial cell (the scaffold and progenitors for migration; inferred involvement)

---

## 7. Anatomical Structures Affected

- **Organ and system:** brain (central nervous system). In the one point-variant patient, the eye is involved only through strabismus.
- **Sites:**
  - Periventricular white matter lining the lateral ventricles, frontal horns in the patient. A plain "lateral ventricle" UBERON ID was not returned by the lookup; nearby terms seen were UBERON:0002307 (choroid plexus of lateral ventricle) and UBERON:0004672 (posterior horn of lateral ventricle).
  - Cerebral cortex (UBERON:0000956), which receives the misrouted neurons.
- **Tissue and cells:** nervous tissue; cortical neurons (CL:0000540); radial glia (CL:0000681).
- **Subcellular:** ER membrane (GO:0005789); cytoplasmic vesicle (GO:0031410).
- **Side:** bilateral in the reported patient.

---

## 8. Temporal Development

- **Onset:** The malformation is prenatal (neuronal migration happens in mid-gestation). Seizures began at 3 months.
- **Course:** The structural lesion is static. The course of epilepsy and development in the long term is unreported, and no natural history studies exist.
- **Critical period:** Cortical neuronal migration during fetal development. The rat in utero electroporation model targets this window (PMID 24056535; JoVE protocol PMID 29286390).
- **Remission:** No data.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (OMIM, ClinGen). The one point variant arose de novo.
- **Penetrance and expressivity:**
  - Probably incomplete or variable in deletion carriers. Zhou 2014 found C6orf70 haploinsufficiency without PNH; Hanna 2019 found intellectual disability without brain malformation in a mother carrying the deletion.
  - No penetrance data exist for point variants.
- **Not reported:** anticipation, founder effects, a role for consanguinity, germline mosaicism, carrier frequency.
- **Prevalence and incidence:** unknown, ultra-rare (one point-variant case). For PNH in general, MedlinePlus states "Its incidence is unknown" ([MedlinePlus](https://medlineplus.gov/genetics/condition/periventricular-heterotopia)).
- **Sex ratio and geography:** Not determinable. The only patient is female. Note that the female excess often described for PNH applies to X-linked FLNA disease, not to PVNH6.

---

## 10. Diagnostics

- **Imaging:** Brain MRI showing subependymal grey-matter nodules along the lateral ventricles. This is the defining finding.
- **EEG:** hypsarrhythmia or epileptiform activity in infants with seizures.
- **Genetic testing:**
  - Chromosomal microarray / array-CGH to detect 6q27 deletions. Cellini 2019 recommends array-CGH as a first-line test in PNH (PMID 30683929).
  - Exome or genome sequencing, or a malformation-of-cortical-development panel, to detect ERMARD point variants. The disease gene was found by exome sequencing.
  - GTR lists tests for ERMARD ([GTR gene 55780](https://ncbi.nlm.nih.gov/gtr/genes/55780)); I did not extract specific panels.
  - Because the ClinGen rating is Limited, an ERMARD variant should be interpreted cautiously.
- **Laboratory, biomarker and omics diagnostics:** None.
- **Differential diagnosis:**
  - FLNA-related PNH (X-linked dominant; mostly females)
  - ARFGEF2-related PNH (autosomal recessive)
  - NEDD4L-related PVNH7
  - DLL1-related neurodevelopmental disorder
  - Other CNV-associated PNH (PMID 30683929)
  - Other causes of infantile spasms
- **Screening:** No newborn or carrier screening applies.

---

## 11. Outcome / Prognosis

There are no data on survival, mortality, life expectancy or quality of life for PVNH6. Expected morbidity is epilepsy and neurodevelopmental impairment (n = 1). In deletion carriers, outcome depends on which neighbouring genes are lost (ataxia, cognitive impairment; PMID 24056535). No prognostic biomarkers exist.

---

## 12. Treatment

No treatment specific to PVNH6 and no clinical trials were found. Care is symptomatic:
- **Antiseizure medication** (NCIT:C264, Anticonvulsant Agent). The choice follows the seizure type; for infantile spasms, standard spasm protocols apply. Response data for PVNH6 are not available.
- **Developmental, speech and physical therapy** for delays; ophthalmology follow-up for strabismus.
- **Epilepsy surgery** may be considered in drug-resistant PNH in general. No PVNH6 data exist.
- **Not applicable / none reported:** pharmacogenomics, gene therapy, ASOs, cell therapy.

---

## 13. Prevention

- **Primary prevention:** none possible for a de novo variant.
- **Genetic counselling** (NCIT:C15240):
  - Recurrence risk for parents of a child with a de novo variant is low but not zero, because of possible germline mosaicism (not quantified).
  - An affected person has a 50% chance of passing on the variant (autosomal dominant), with uncertain penetrance.
- **Prenatal testing:** prenatal or preimplantation testing is possible once the familial variant or deletion is known. 6q27 deletions have been detected prenatally (PMID 25426168, 27087860).
- **Tertiary prevention:** seizure control and developmental support.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none reported in animals (OMIA not searched successfully; no reports found).
- **Mouse ortholog:** *Ermard*, MGI:1917317. MGI states there is no experimental evidence supporting Molecular Function or Biological Process annotation for it ([MGI](https://www.informatics.jax.org/marker/MGI:1917317)).
- **Not retrieved:** NCBI Gene IDs for other orthologs.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Details and how well it matches the human disease | Source |
|---|---|---|---|
| Rat (*Rattus norvegicus*), in utero shRNA knockdown of C6orf70 | Acute knockdown in embryonic neocortex | Reproduces PNH. Rescued by wild-type human C6orf70, which shows specificity. Knockdown of Phf10 or Dll1 gave only delayed migration. | PMID 24056535; method PMID 29286390 |
| Human iPSCs (two isogenic clones) | Patient-derived cells | ~240 kb heterozygous 6q27 deletion covering 6 genes including ERMARD. The patient had epilepsy, "psychosocial retardation" and a metabolic disorder. **Models the deletion, not the point variant.** | Bianchini et al. 2024, PMID 39106599 |
| Mouse | — | **No models**: MGI lists "Models (0)" for OMIM:615544 | [MGI](https://www.informatics.jax.org/disease/OMIM:615544) |

**Limitations:** There is no germline knockout or knock-in model. Knockdown with RNAi can overstate a dosage effect compared with a heterozygous germline variant. Behaviour and seizures were not studied in the models.

---

## Key evidence (PMIDs with abstract quotes)

- **PMID 24056535** (Conti et al., *Brain* 2013): "Silencing of C6orf70 in the developing rat neocortex produced periventricular nodular heterotopia…"; "C6orf70 plays a major role in the control of neuronal migration."
- **PMID 24736736** (Peddibhotla et al., *Eur J Hum Genet* 2015): "All patients had structural brain abnormalities."
- **PMID 31602192** (Hanna et al., *Mol Syndromol* 2019): "We hypothesize that DLL1 is responsible for brain malformations and possibly interacts with other adjacent genes."
- **PMID 25426168** (Zhou et al., *Mol Cytogenet* 2014): "Deletion of 6q27 was associated with the structural brain malformations, whereas trisomy of 18p had minor clinical effects."
- **PMID 31353024** (Fischer-Zirnsak et al., *AJHG* 2019): "We did not identify an obvious genotype-phenotype correlation."
- **PMID 30683929** (Cellini et al., *Eur J Hum Genet* 2019): CNVs in 15 of 42 PNH patients.
- **PMID 39106599** (Bianchini et al., *Stem Cell Res* 2024): "The heterozygous deletion encompasses approximately 240 kilobases, affecting 6 genes…"

**Bottom line:** PVNH6 rests on one de novo ERMARD missense variant plus a rat knockdown that was rescued by the human gene. Three things argue for caution: ClinGen rates the gene–disease link as Limited, ERMARD shows no constraint against loss-of-function variants, and PNH has been reported in 6q27 deletion carriers whose ERMARD is intact.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 12 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC6738255` *(abstract only)*: "In our patient, ERMARD was not deleted, yet PNH was observed, possibly due to DLL1 impairment"
  - closest text in source: "We refined the smallest region of overlap possibly associated with the phenotype of brain malformations and intellectual disability to a segment of 325 kb, comprising the DLL1, PSMB1, TBP, and PDCD2 genes since these genes were structurally and/or functionally lost in the smaller deletions described to date"
- `PMC:PMC4243269` *(abstract only)*: "no evidence of PNH ... suggesting that haploinsufficiency of C6orf70 for PNH has variable phenotypic expression"
  - closest text in source: "Haploinsufficiency of 6q27 to 6qter (1.3 Mb) and trisomy of the entire short arm of chromosome 18 (15.2 Mb) were found using a single nucleotide polymorphism based array"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 5 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0061269` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **periventricular nodular heterotopia 6**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0032388` (1 mention) - the report calls it "Periventricular nodular heterotopia (bilateral, frontal horns)"; HP calls it **Periventricular nodular heterotopia**

### Terms the ontology service could not be reached for

12 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000750` (1 mention)
- `GO:0005789` (3 mentions)
- `GO:0021799` (1 mention)
- `GO:0031410` (2 mentions)
- `CL:0000540` (2 mentions)
- `CL:0000681` (2 mentions)
- `UBERON:0002307` (1 mention)
- `UBERON:0004672` (1 mention)
- `UBERON:0000956` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C15240` (1 mention)
- `MGI:1917317` (3 mentions)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001263` (1 mention)
- `GO:0005783` (1 mention)
- `GO:0001764` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MIM`, `OMIM`, `ORPHA`.