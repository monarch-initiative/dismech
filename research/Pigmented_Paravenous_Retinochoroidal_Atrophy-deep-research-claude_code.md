---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T14:53:29.958219'
end_time: '2026-12-02T15:04:21.181184'
duration_seconds: 651.22
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pigmented Paravenous Retinochoroidal Atrophy
  mondo_id: MONDO:0008246
  category: Complex
  causal_genes: CRB1
  omim_id: OMIM:172870
  synonyms: PPRCA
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
  web_search_requests: 5
  num_turns: 16
  total_cost_usd: 2.062213355
  session_id: 540486de-53f6-4fc0-819e-0af6ba5bbcaf
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 105
  retrieval_calls: 103
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 16
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:16564825
  relevance_assessed: 27
  on_topic: 19
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 16
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0111541
    reported_labels:
    - DOID
    ontology_label: pigmented paravenous chorioretinal atrophy
  labels_variant: 13
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  service_unreachable: 1
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pigmented Paravenous Retinochoroidal Atrophy
- **MONDO ID:** MONDO:0008246 (if available)
- **Causal gene(s):** CRB1
- **OMIM:** OMIM:172870
- **Synonyms:** PPRCA
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pigmented Paravenous Retinochoroidal Atrophy** covering all of the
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

Mr. Caufield. I have the core sources. I am now retrieving the primary abstracts for the genetics and cohort papers.

# Pigmented Paravenous Retinochoroidal Atrophy (PPRCA / PPCRA): Disease Characteristics Report

**Scope and interpretation.** This report covers MONDO:0008246 / OMIM:172870, *pigmented paravenous retinochoroidal atrophy*. The causal gene listed for this entry is **CRB1** (crumbs cell polarity complex component 1; HGNC:2343; NCBI Gene 23418; UniProt P82279). The literature supports CRB1 as causal only in a narrow sense. A single dominant missense variant, **CRB1 p.Val162Met**, segregated with disease in one family (McKay et al. 2005, PMID 15623792). Most PPRCA is sporadic. The largest clinical cohort concluded the disorder is probably acquired (Shona et al. 2019, PMID 29300249). Single cases or families with variants in **HK1**, **CRX** and **RPGRIP1** have also been reported. The knowledge-base entry should therefore treat CRB1 as the OMIM-defined gene for the familial dominant form, not as the cause of most cases.

**Evidence handling.**
- **Quotation marks:** text in quotation marks was retrieved verbatim from an abstract or a database page. Everything else is a close paraphrase of a retrieved source.
- **Searched but not retrieved:** Orphanet's prevalence and HPO frequency annotations, ICD-10, ClinVar's classification of the variant, gnomAD frequencies, clinical trials, and HGNC (the host refused the connection). Each is flagged where it applies.
- **Ontology IDs:** all were retrieved from EBI OLS4 or UniProt in this session.

---

## 1. Disease Information

**Overview.** PPRCA is a rare fundus disorder. Its hallmark is chorioretinal atrophy and pigment clumps along the retinal veins. It is usually bilateral and often symmetric, and it is usually found by chance with little effect on vision.
- Antropoli et al. 2024 review (PMID 37670517): PPRCA is "an uncommon form of chorioretinal atrophy characterized by perivenous aggregations of pigment clumps associated with peripapillary and radial zones" of RPE atrophy.
- EyeWiki (AAO): "a rare disorder of unknown etiology. The disease is characterized by pigment accumulation along the distribution of retinal veins" (https://eyewiki.aao.org/Pigmented_Paravenous_Retinochoroidal_Atrophy).
- Kitahara et al. (PMID 35920455): "a rare, commonly asymptomatic, bilateral, symmetrical, and non-or slowly-progressive retinal degeneration."
- **First description:** Brown TH, 1937, "Retino-choroiditis radiata," Br J Ophthalmol (PMID 18169492).

**Identifiers.** Retrieved from the MONDO cross-references via OLS4, unless noted.

| Resource | ID |
|---|---|
| MONDO | MONDO:0008246 (label: "pigmented paravenous retinochoroidal atrophy") |
| OMIM | 172870 |
| Orphanet | ORPHA:251295 |
| MeSH | C566801 (supplementary concept) |
| UMLS / MedGen | C1868310 / 401413 |
| DOID | DOID:0111541 |
| GARD | 17208 |
| SNOMED CT | 723450004 |
| ICD-11 | foundation 1278139412; KEGG maps it to 9B7Y "Other specified disorders of the retina" (https://www.kegg.jp/entry/H01088) |
| KEGG Disease | H01088 |
| ICD-10 | Not retrieved |

**Synonyms:** pigmented paravenous chorioretinal atrophy; PPCRA; PPRCA; retinochoroiditis radiata (the historical term, PMID 18169492). The MONDO synonym list was retrieved from OLS4.

**Data provenance.** Knowledge of PPRCA comes almost entirely from published case reports and small single-centre case series, aggregated in reviews (PMIDs 24926324, 37670517). No registry or EHR-derived cohort was found. Huang and Zhang 2014 noted that ">100 cases have been reported worldwide" (PMID 24926324).

---

## 2. Etiology

**Causal factors.** The cause is unknown in most patients. Several mechanisms are proposed, and the cases are heterogeneous.

1. **Genetic, familial dominant form (CRB1).**
   - McKay et al. 2005 found "a novel dominant Val162Met mutation within the fourth EGF-like domain of CRB1" that "cosegregates" with PPCRA in one family (PMID 15623792; UniProt VAR_022942).
   - Other familial pedigrees predate gene identification: Traboulsi & Maumenee 1986 (PMID 3778279); Noble 1989 (PMID 2801856); Traversi 2000, in which a mother had unilateral RP and her children had PPCRA (PMID 11027012).
2. **Other genes, from single reports.**
   - **HK1** c.2551G>A: Shah et al. 2022 (PMID 33165303). Two Japanese families "had the same HK1 pathogenic mutation, with a phenotype of PPRCA" (Sato S 2024, PMID 38179148).
   - **CRX** c.119G>A p.(Arg40Gln), heterozygous in two brothers: Oh et al. 2022 (PMID 32927963).
   - **RPGRIP1:** a "likely pathogenic c.631del, p.Ser211Valfs*64 variant" (Bianco 2023, PMID 36755384). Two variants in a 2-year-old boy, described as "the first study reporting pathogenic variants within RPGRIP1 as causal for PPRCA" (Liu 2023, PMID 36713053).
   - **CRB1** in a unilateral PPRCA patient with RP in the other eye: Tang 2025 (PMID 40623937).
3. **Inflammatory or infectious, often called "secondary" or "pseudo-PPRCA."** Reported associations include tuberculosis, congenital syphilis, Behçet disease, measles/rubeola, uveitis and sarcoidosis (PMIDs 24926324, 37670517). Specific reports:
   - Inflammatory PPRCA: Batioglu 2002 (PMID 11913895).
   - Presumed ocular tuberculosis: Fernandez-Sanz 2017 (PMID 28419401).
   - Chronic granulomatous disease: Smirnov 2019, which described "concurrent presentation of inflammatory and hereditary origin of PPCRA" (PMID 31631731).
   - A PPRCA-like picture after COVID-19: Sato T 2024 (PMID 39204003).
   - Huang & Zhang say inflammation-associated cases "should be considered as a pseudo PPRCA" (PMID 24926324).
4. **Acquired, non-familial.** In a cohort of 23 patients with no family history, slow or absent progression and frequent asymmetry were judged "suggestive of an acquired rather than inherited retinal disorder" (Shona 2019, PMID 29300249).

**Risk factors.**
- **Genetic:** CRB1 p.Val162Met (rs137853138 per UniProt) in the McKay family. HK1, CRX and RPGRIP1 variants in isolated families. No GWAS or susceptibility loci were found.
- **Environmental or other:** prior ocular inflammation or infection, as above. Evidence is limited to case reports.
- **Sex:** in familial disease, males are more often severe and females may stay nearly asymptomatic (PMID 15623792). Sex predilection overall is unclear (see Section 9).

**Protective factors.** None identified, genetic or environmental.

**Gene–environment interactions.** None documented. Smirnov 2019 raises the possibility that inflammation and genetic predisposition can coexist in one patient (PMID 31631731). This remains a hypothesis.

---

## 3. Phenotypes

The HPO IDs below were all retrieved from OLS4. Frequencies come from the two largest series:
- **Shona 2019 (PMID 29300249):** n = 23. The abstract prints counts as "n = 1.4%"; these were read as n = 1 (4%), and so on, which matches the 23-patient denominator.
- **Lee 2021 (PMID 33340506):** 25 patients, 50 eyes.

| Phenotype (type) | HPO | Frequency / characteristics | Source |
|---|---|---|---|
| Paravenous chorioretinal atrophy (sign) | HP:0007903 | Defining feature, ~100%. Paravenous pattern in 58% of eyes, focal in 16%, confluent in 26% | 33340506 |
| Chorioretinal atrophy | HP:0000533 | Defining | 37670517 |
| Spicular ("bone spicule") pigmentation along veins | HP:0007737 | Very frequent. Bone-spicule and coarse clumps along the veins | EyeWiki; 35920455 |
| Pigmentary retinopathy | HP:0000580 | Frequent | 24926324 |
| Peripapillary chorioretinal atrophy | HP:0007950 | 20/23 (87%) | 29300249 |
| Abnormal fundus autofluorescence imaging | HP:0030602 | Paravenous hypoautofluorescence with a hyperautofluorescent border is characteristic. FAF was the most sensitive way to judge lesion extent | 29300249; 33340506 |
| Asymptomatic presentation | none | 13/23 (57%); 9/25 (36%); 36–57% across studies | 29300249; 33340506; 37670517 |
| Nyctalopia (symptom) | HP:0000662 | 2/23 (~9%); 9/25 (36%) | 29300249; 33340506 |
| Blurred vision (symptom) | HP:0000622 | 4/23 (17%) | 29300249 |
| Photopsia (symptom) | HP:0030786 | 1/23 (4%) | 29300249 |
| Visual field defect / peripheral field loss | HP:0001123 / HP:0001133 | Subjective peripheral loss in 3/23 (13%). Progressive field loss in 16 eyes (44.4%) over follow-up | 29300249; 33340506 |
| Ring scotoma | HP:0030529 | Reported in case reports | 35920455 |
| Abnormal electroretinogram | HP:0000512 | Variable, from normal to extinguished. Generalised rod and cone dysfunction in most of Shona's cases. Interocular ERG asymmetry in 45.8% (Lee) | 29300249; 33340506; 37670517 |
| Reduced dark-adapted b-wave amplitude | HP:0007984 | "B-wave amplitude reduction is the most common observation" | 24926324 |
| Abnormal electrooculogram | HP:0030454 | EOG may be normal, subnormal or reduced, and does not track severity | 24926324; 37670517 |
| Cystoid macular edema | HP:0011505 | Rare | 11913895; EyeWiki |
| Macular involvement (vision-threatening) | none | 13/50 eyes (26%). Some had severe vision loss | 33340506 |
| Abnormal retinal pigmentation / RPE abnormality | HP:0007703 | Universal, by definition | 37670517 |

**Phenotype characteristics.**
- **Onset:** mean age at presentation 35 years, range 10–67 (Shona, PMID 29300249). Mean age 51.6 ± 14.6 years in Lee (PMID 33340506). Reported in a 2-year-old (PMID 36713053) and a 4-year-old (PMID 31631731). Onset is insidious, and the disease is usually found incidentally.
- **Severity:** mild in most cases. 91% kept 6/12 or better in the better eye (PMID 29300249). 72% of eyes ended at 20/50 or better (PMID 33340506). Macular involvement is the main cause of severe loss.
- **Progression:** stable or slowly progressive (see Section 8).
- **Quality of life:** no EQ-5D, SF-36 or disease-specific QoL data were found. Impact is likely small in the majority who are asymptomatic. Nyctalopia, field loss and macular involvement plausibly affect night driving and mobility, but this is inferred and was not measured.

---

## 4. Genetic / Molecular Information

**Causal gene (OMIM-defined): CRB1.**
- **Identifiers:** HGNC:2343, NCBI Gene 23418, Ensembl ENSG00000134376. These came from UniProt cross-references; the HGNC REST fetch failed.
- **Protein:** "Protein crumbs homolog 1," 1406 aa.
- **UniProt function:** "Plays a role in photoreceptor morphogenesis in the retina (By similarity). May maintain cell polarization and adhesion (By similarity)."
- **Domains:** multiple EGF-like domains (SMART SM00181, 18 hits) and 3 laminin-G domains (PF02210).
- **Localization:** apical membrane, single-pass type I. "Preferential expression in retina."
- Source: https://rest.uniprot.org/uniprotkb/P82279.txt

**Pathogenic variant.**

| Field | Value |
|---|---|
| Variant | CRB1 p.Val162Met (V162M); UniProt VAR_022942; dbSNP rs137853138 |
| cDNA | Antropoli 2024 (PMID 37670517) writes "c.619G→A". Standard codon numbering would place codon 162 at c.484–486, which suggests c.484G>A. This is our inference from codon arithmetic, not a retrieved fact; check against ClinVar and NM_201253 before use |
| Type | Missense, in the fourth EGF-like domain |
| Inheritance | Heterozygous, autosomal dominant, variable expressivity |
| Classification | UniProt annotates it as disease-associated (PPCRA). The ClinVar/ACMG classification was not retrieved |
| Population frequency | gnomAD not retrieved |
| Origin | Germline |
| Functional consequence | In silico modelling only: disruption of hydrogen bonding at codon 162, which the authors say probably weakens EGF-domain stability (PMID 15623792). Loss of function versus dominant-negative action has **not** been tested |
| Affected count | Conflicts between sources: OMIM summary 6 affected; LOVD 5; the abstract says 7 family members were examined |

**ClinVar note.** ClinVar Miner lists many CRB1 variants under MONDO:0008246 (https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/8246). These are almost certainly panel-level submissions that attach all CRB1 phenotypes to each variant. They should not be read as PPRCA-causing variants.

**Other genes reported (single cases or families):** HK1 (PMIDs 33165303, 38179148), CRX (32927963), RPGRIP1 (36755384, 36713053). Antropoli states: "To this date, mutations in only four genes have been associated with PPCRA" (PMID 37670517).

**Modifier genes.** No human modifiers are known. In mice, Arhgef12 and Prkci modify Crb1^rd8 retinal dysplasia, and this required homozygous Crb1^rd8 (Weatherly 2022, PMID 35675330). The authors note "limited correlation between disease phenotypes and CRB1 alleles" in humans. Relevance to PPRCA is speculative.

**Epigenetics; chromosomal abnormalities.** None reported.

---

## 5. Environmental Information

- **Environmental or toxic factors:** none established.
- **Lifestyle factors:** none reported.
- **Infectious agents.** All associations come from case reports, and causation is unproven.
  - *Mycobacterium tuberculosis*: first case in 1937 with tubercular spondylitis (PMID 24926324); presumed ocular TB (PMID 28419401).
  - *Treponema pallidum*: congenital syphilis (PMID 24926324).
  - Measles virus / rubeola (PMIDs 24926324, 37670517).
  - SARS-CoV-2: a PPRCA-like picture after infection (PMID 39204003).
- **Non-infectious inflammatory associations:** Behçet disease, uveitis, sarcoidosis, VKH, and chronic granulomatous disease (PMIDs 37670517, 31631731).
- Several authors classify these inflammation-associated cases as "pseudo-PPRCA" (PMIDs 24926324, 37670517).

---

## 6. Mechanism / Pathophysiology

### Causal chain

Mechanism is largely **inferred**. No human PPRCA eye has been examined histologically: EyeWiki states "No known histopathological examinations have been completed on a human eye."

**Branch A: genetic (CRB1-associated familial form)**
1. Heterozygous CRB1 p.Val162Met in the fourth EGF-like domain **is predicted to destabilize** the extracellular EGF fold. This is in silico only (PMID 15623792).
2. A destabilized CRB1 **is inferred to impair** the CRB complex at the subapical region and outer limiting membrane, where it maintains Müller glia–photoreceptor adhesion and apical-basal polarity. This is inferred from CRB1 biology: in the Crb1^rd8 mouse, loss of the transmembrane/cytoplasmic domains leads to fragmented adherens-junction staining at the outer limiting membrane, shortened inner and outer segments by 2 weeks, retinal folds and pseudorosettes, and degeneration in the inferior-nasal retina (Mehalow 2003, PMID 12915475).
3. Junctional and polarity failure **is inferred to lead to** focal photoreceptor dysfunction and loss. Generalised rod and cone ERG dysfunction is observed in patients (PMID 29300249).
4. Photoreceptor loss **leads to** secondary RPE atrophy and choriocapillaris atrophy. Histology-based reasoning holds that PPRCA "primarily involves RPE, with secondary atrophy of the underlying choroidal vasculature" (PMID 24926324). OCT shows choroidal, RPE and outer-retinal thinning (PMID 29300249).
5. RPE cells disrupted and migrating along the retinal veins **result in** paravenous pigment clumps and bone-spicule pigment. Why the disease favours the veins is unexplained.
6. Clinical result: paravenous atrophy and pigment, field defects matching the lesions, variable ERG loss, and usually preserved acuity. The family showed variable expressivity, with males more severely affected (PMID 15623792).

**Branch B: inflammatory or infectious ("pseudo-PPRCA")**
1. Systemic or ocular inflammation or infection (TB, syphilis, measles, Behçet, uveitis) **is hypothesized to cause** perivenous inflammation of the retina, RPE and choriocapillaris (PMIDs 11913895, 37114189).
2. This **leads to** RPE and choriocapillaris atrophy that is focal and sometimes unilateral, then to pigment migration along the veins, giving the same fundus phenotype. This is inferred from case associations.

**Branch C: sporadic, unknown cause (most cases).** The mechanism is unknown. Shona 2019 suggests an acquired process (PMID 29300249).

**Other genes (HK1, CRX, RPGRIP1).** These would act through photoreceptor metabolic, transcriptional or ciliary pathways that cause rod-cone degeneration with a paravenous expression. The pathway link to paravenous localisation is undemonstrated.

### Checklist detail
- **Pathways:** KEGG links CRB1 to Hippo signalling (hsa04390) via H01088. The Crumbs complex in apical polarity is the inferred pathway.
- **Cellular processes (GO):**
  - establishment or maintenance of cell polarity GO:0007163
  - establishment or maintenance of epithelial cell apical/basal polarity GO:0045197
  - cell-cell junction organization GO:0045216
  - heterophilic cell-cell adhesion GO:0007157
  - photoreceptor cell maintenance GO:0045494
  - retina homeostasis GO:0001895
  - detection of light stimulus involved in visual perception GO:0050908
- **Cell types (CL):**
  - photoreceptor cell CL:0000210
  - retinal rod cell CL:0000604
  - retinal cone cell CL:0000573
  - Mueller cell CL:0000636
  - retinal pigment epithelial cell CL:0002586
- **Protein dysfunction:** predicted destabilization of an EGF-like domain (in silico). Calcium-binding EGF domains: GO:0005509 calcium ion binding.
- **Immune involvement:** only in the secondary, inflammatory branch. Hyalocytes in the posterior vitreous cortex were visualized in asymmetric PPCRA, which the authors raise in the context of an inflammatory association (PMID 37114189).
- **Tissue damage:** atrophy of RPE, outer retina and choriocapillaris. OCTA shows choriocapillaris impairment in advanced stages (PMID 35030147).
- **Not available:** metabolic, epigenetic, transcriptomic, proteomic, metabolomic, single-cell and spatial data. No PPRCA-specific datasets exist.

---

## 7. Anatomical Structures Affected

- **Organ:** eye (UBERON:0000970), specifically the retina (UBERON:0000966). No systemic involvement is intrinsic to the disease. Systemic findings, when present, reflect associated disorders such as TB or Behçet disease.
- **Tissues:**
  - retinal pigment epithelium, "pigmented layer of retina" (UBERON:0001782)
  - choroid, "optic choroid" (UBERON:0001776)
  - choriocapillaris, "capillary layer of choroid" (UBERON:0005336)
  - outer limiting layer of retina (UBERON:0001788), the inferred site of CRB1 action
- **Sites:**
  - perivenous retina along the retinal veins. The closest OLS match retrieved was UBERON:0001673 "central retinal vein"; a branch-vein term was not retrieved.
  - peripapillary region / optic disc (UBERON:0001783): the disc is usually normal, with peripapillary atrophy in 87%
  - macula lutea (UBERON:0000053): spared in most, involved in 26% of eyes in Lee 2021
- **Cells:** see the CL terms in Section 6.
- **Subcellular (GO CC, from UniProt):**
  - apical plasma membrane GO:0016324
  - adherens junction GO:0005912
  - apical junction complex GO:0043296
  - subapical complex GO:0035003
  - photoreceptor inner segment GO:0001917
  - photoreceptor outer segment GO:0001750
- **Laterality:** usually bilateral. Marked interocular asymmetry occurred in 40% of patients in Lee (PMID 33340506) and was common in Shona (PMID 29300249). Unilateral cases are reported (PMIDs 28419401, 40623937).
- **Early topography:** in the CRB1 family, the earliest sign was "subtle, symmetrical inferior-quadrant chorioretinal atrophy." Pigment began in the far periphery and spread centrally (PMID 15623792, paraphrased).

---

## 8. Temporal Development

- **Onset:** childhood to adulthood. Presentation ranged from 10 to 67 years (PMID 29300249), with paediatric cases from age 2 (PMID 36713053). Onset is insidious, and the disease is often found incidentally.
- **Stages:** severity is graded mild, intermediate and marked/severe (PMIDs 24926324, 37670517). Fundus patterns are paravenous, focal and confluent (PMID 33340506). FAF subtypes 1a, 1b, 2 and 3 were proposed by Shona (cited in PMID 37670517).
- **Rate.** "Slowly progressive with respect to loss of peripheral vision" (Choi 2006, PMID 16564825; paraphrased). 15 patients followed for a mean 13 years had these mean annual changes:

  | Measure | Mean annual change |
  |---|---|
  | Visual acuity | −2.0% |
  | Visual field area | +0.3% |
  | ERG 0.5 Hz amplitude | −3.4% |
  | ERG 30 Hz amplitude | −6.7% |

- **Fundus progression:** visible fundus change in 16% of eyes over a mean 8.8 years. Progressive field loss in 44.4% of eyes (PMID 33340506).
- **Course:** chronic and lifelong. Stable or slowly progressive.
- **Remission:** none reported.
- **Critical periods:** none defined. Monitoring for macular involvement is the clinically relevant window (PMIDs 33340506, 37670517).

---

## 9. Inheritance and Population

- **Prevalence and incidence:** not retrieved. Orphanet's prevalence class was not reachable, and no population-based estimate was found. Over 100 cases had been published by 2014 (PMID 24926324).
- **Inheritance:**
  - Mostly **sporadic** (HP:0003745).
  - **Autosomal dominant** (HP:0000006) with **variable expressivity** (HP:0003828) in the CRB1 family (PMID 15623792). OMIM and Orphanet list AD.
  - Other modes have been proposed: X-linked (Traboulsi 1986, PMID 3778279), recessive (RPGRIP1, PMID 36713053), and a father-to-son "Y-linked" hypothesis (PMID 37670517).
  - Huang: "there is no convincing evidence for any one of these transmission modes" (PMID 24926324).
  - Antropoli: "there is currently no compelling evidence to support the notion that PPCRA is a genetic disorder or to determine its mode of transmission" (PMID 37670517).
- **Penetrance:** apparently incomplete or sex-influenced expressivity. Females in the CRB1 family "may remain virtually asymptomatic" (paraphrase of PMID 15623792).
- **Not reported:** anticipation, germline mosaicism, founder effects. HK1 was found in two Japanese families (PMID 38179148), but no founder analysis was done. Carrier frequency was not retrieved.
- **Consanguinity:** no role reported.
- **Sex ratio:** sources conflict.
  - Shona: 13 M / 10 F (PMID 29300249).
  - Huang: "Gender predilection is not distinct" (PMID 24926324).
  - EyeWiki: more common in males.
  - Familial cases are more severe in males (PMIDs 15623792, 37670517).
- **Geography:** reported worldwide, including the UK, USA, Korea, Japan, China, Brazil, Italy and India. No endemic distribution is known.

---

## 10. Diagnostics

- **Diagnosis is clinical,** based on the typical fundus appearance confirmed by multimodal imaging. No standardized consensus criteria exist.
- **Imaging:**
  - Colour and ultra-widefield fundus photography.
  - **FAF** (NCIT:C162465): Antropoli calls it "an extremely useful tool for diagnosing PPCRA" (PMID 37670517). It shows paravenous hypoautofluorescence with a hyperautofluorescent border (PMIDs 29300249, 18852430, 25433750).
  - **OCT** (NCIT:C20828): thinning of the outer retina, RPE and choroid (PMIDs 29300249, 25433750).
  - **OCTA:** choriocapillaris impairment in advanced disease (PMID 35030147).
  - **Fluorescein angiography** (NCIT:C190541): window defects without leakage (PMID 35920455). FA and ICG help separate PPRCA from retinal vasculitis (PMID 37670517).
- **Function tests:**
  - Full-field ERG: ranges from normal to extinguished, with b-wave reduction most common. An NCIT term for electroretinography was not found.
  - EOG.
  - Perimetry: an exact NCIT term was not found; the closest was NCIT:C174334 "Static Perimetry."
  - Microperimetry (Fleckenstein, cited in PMID 37670517).
  - Colour vision is usually normal: normal in 14/14 tested (PMID 29300249).
- **Laboratory work-up** to exclude secondary or pseudo-PPRCA: tuberculin skin test, VDRL/RPR, measles and rubella serology, toxoplasma serology (PMIDs 24926324, 37670517; EyeWiki).
- **Genetic testing:**
  - No PPRCA-specific guideline exists.
  - It is reasonable for familial, early-onset or atypical cases to have an inherited-retinal-disease panel or exome that includes CRB1, HK1, CRX and RPGRIP1. This is our recommendation, based on the genes reported (PMIDs 15623792, 33165303, 32927963, 36755384).
  - Trio exome identified RPGRIP1 variants in one case (PMID 36713053).
  - Not applicable: CMA, karyotype, FISH, mtDNA and repeat-expansion testing.
- **Omics diagnostics:** none.
- **Differential diagnosis:**
  - Retinitis pigmentosa, including sector and pericentral forms. RP is distinguished by night blindness, non-recordable ERG and characteristic field loss (PMID 37670517).
  - Helicoid peripapillary chorioretinal degeneration; serpiginous choroidopathy; gyrate atrophy; choroideremia; angioid streaks; cone dystrophy.
  - Autoimmune retinopathy; hydroxychloroquine retinopathy.
  - Sarcoidosis; syphilis; tuberculous choroiditis; toxoplasmosis.
  - Frosted branch angiitis and acute retinal necrosis (PMIDs 24926324, 37670517).
- **Screening:** no population, newborn or carrier screening exists. Examining relatives is reasonable when a family history or variant is present, but this is not guideline-based.

---

## 11. Outcome / Prognosis

- **Survival:** no effect on survival or mortality was reported. The disease is limited to the eye.
- **Vision:** generally good.
  - 91% kept 6/12 or better in the better eye; acuity declined in only 2 of 23 patients (PMID 29300249).
  - 72% of eyes ended at 20/50 or better (PMID 33340506).
  - Kitahara: "no visual changes, with no progression of the lesion to the posterior pole" in two cases followed every 6 months (PMID 35920455).
- **Complications:**
  - Cystoid macular edema (PMID 11913895)
  - Macular atrophy and involvement, with severe loss in some eyes (PMID 33340506)
  - Lamellar or full-thickness macular hole (EyeWiki; PMID 37670517)
  - Epiretinal membrane
  - Coats-like exudative response (PMID 24212310)
  - Angle-closure glaucoma, amblyopia and strabismus in isolated reports (PMID 24926324)
  - Choroidal neovascularization was not reported in the sources retrieved.
- **Recovery:** atrophy is irreversible.
- **Prognostic factors:** macular involvement is the main adverse factor (PMIDs 33340506, 37670517). In the CRB1 family, male sex was associated with greater severity (PMID 15623792).
- **Biomarkers:** none. FAF extent is the most sensitive marker for follow-up (PMID 33340506).
- **Quality-of-life measures:** no data.

---

## 12. Treatment

- **No disease-specific therapy exists.**
  - Huang: "There is no specific treatment for RPE or choriocapillaris atrophy" (PMID 24926324).
  - EyeWiki: "There is no specific treatment for PPRCA."
- **Pharmacotherapy:**
  - For secondary cases, treat the associated condition, for example anti-tuberculous therapy in presumed ocular TB (PMID 28419401). The specific regimens were not retrieved.
  - Treatment of CME has not been systematically reported in the sources retrieved.
- **Pharmacogenomics:** not applicable.
- **Gene, cell and RNA therapy:** none for PPRCA. No CRB1 gene-therapy trial was retrieved for this condition; registries were not searched successfully.
- **Surgery:** only for complications, such as macular hole. No case series of outcomes was retrieved.
- **Supportive care:** periodic monitoring with FAF, OCT and visual fields; low-vision rehabilitation if the macula is involved. NCIT terms for low-vision aids were not found.
- **Genetic counseling:** NCIT:C15240.
- **Clinical trials:** none identified. ClinicalTrials.gov was not successfully queried, so this is unconfirmed.

---

## 13. Prevention

- **Primary prevention:** none for sporadic or genetic disease.
- **Secondary-form risk reduction:** preventing or treating infections linked to pseudo-PPRCA (TB, syphilis, measles) is plausible in principle. This is inferred; no study shows it prevents PPRCA.
- **Secondary prevention:** regular imaging to detect macular involvement or CME early. This is inferred from the prognosis data (PMID 33340506).
- **Genetic counseling (NCIT:C15240):**
  - For a confirmed CRB1 p.Val162Met family: autosomal dominant counseling, with 50% transmission risk and variable expressivity, which may be milder in females (PMID 15623792).
  - For sporadic cases with no variant: the recurrence risk is likely low but unquantified.
- **Vaccination, prophylaxis, public health measures:** none specific.

---

## 14. Other Species / Natural Disease

- **Dog** (*Canis lupus familiaris*, NCBITaxon:9615): Linek et al. 2012 described "Five cases of pigmented paravenous retinochoroidal atrophy in dogs." They wrote: "As in humans, it appears to be an incidental funduscopic finding that is not associated with obvious vision impairment" (PMID 22432693).
  - These cases had histology, according to EyeWiki.
  - No genotype was reported, and no OMIA entry or breed (VBO) association was retrieved.
- **Orthologs:** mouse *Crb1* (*Mus musculus*, NCBITaxon:10090). An NCBI Gene ID for the mouse ortholog was not retrieved. The domain architecture is conserved, and *Crb1* function at the outer limiting membrane is shown in the mouse (PMID 12915475).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

- **No model of PPRCA itself exists.** In particular, there is no CRB1 V162M knock-in.
- **Related model, Crb1^rd8 mouse** (MGI:2676366, a spontaneous single-base deletion causing a frameshift):
  - Recessive disease, not dominant.
  - Shows fragmented outer limiting membrane, shortened photoreceptor segments by 2 weeks, retinal folds and pseudorosettes, and inferior-nasal "spotting." Severity depends on genetic background (PMID 12915475).
  - Present in C57BL/6N sub-strains (per search result summary).
  - **Recapitulation:** it models CRB1-related polarity and adhesion failure and focal, quadrant-biased degeneration. It does **not** reproduce the paravenous pigment pattern or dominant inheritance.
- **Modifier models:** sensitized ENU screen strains Tvrm266 (*Arhgef12*) and Tvrm323 (*Prkci*) on Crb1^rd8. These are useful for studying the variable expressivity of CRB1 disease (PMID 35675330).
- **Natural model:** dog PPRCA (PMID 22432693), phenotypic only.
- **Gaps:** no zebrafish, fly, iPSC or organoid model specific to PPRCA was retrieved.
- **Resources:** MGI (Crb1^rd8 allele MGI:2676366), JAX.

---

## Key references (PMIDs verified via Europe PMC in this session)

| PMID | Citation |
|---|---|
| 15623792 | McKay GJ et al. Invest Ophthalmol Vis Sci 2005: CRB1 V162M in a PPCRA family |
| 29300249 | Shona OA et al. Retina 2019: cohort of 23 patients |
| 33340506 | Lee EK et al. Am J Ophthalmol 2021: 25 patients, multimodal imaging |
| 16564825 | Choi JY, Sandberg MA, Berson EL. Am J Ophthalmol 2006: natural course |
| 24926324 | Huang HB, Zhang YX. Exp Ther Med 2014: review |
| 37670517 | Antropoli A et al. Eur J Ophthalmol 2024: review |
| 11116690 | Murray AT, Kirkby GR. Eye 2000: review |
| 33165303 | Shah 2022: HK1 |
| 38179148 | Sato S 2024: HK1 |
| 32927963 | Oh 2022: CRX |
| 36755384 | Bianco 2023: RPGRIP1 |
| 36713053 | Liu 2023: RPGRIP1 |
| 40623937 | Tang 2025: CRB1, unilateral |
| 11913895 | Batioglu 2002: inflammatory PPRCA |
| 28419401 | Fernandez-Sanz 2017: presumed tuberculosis |
| 31631731 | Smirnov 2019: chronic granulomatous disease |
| 39204003 | Sato T 2024: after COVID-19 |
| 37114189 | Fallon 2023: hyalocytes |
| 35030147 | Battaglia Parodi 2022: OCTA |
| 25433750 | Barteselli 2014: FAF and OCT |
| 18852430 | Fleckenstein 2008: FAF and OCT |
| 24212310 | Tandon 2013: Coats-like response |
| 3778279 | Traboulsi 1986: hereditary pedigree |
| 2801856 | Noble 1989: hereditary pedigree |
| 6614113 | Noble 1983 |
| 11027012 | Traversi 2000: familial cases |
| 35920455 | Kitahara RB et al. Arq Bras Oftalmol 85(4). PMC shows a 2025 publication date beside a 2022 issue |
| 18169492 | Brown 1937: first description |
| 12915475 | Mehalow 2003: Crb1^rd8 mouse |
| 35675330 | Weatherly 2022: modifier screen |
| 22432693 | Linek 2012: dogs |

Databases: [KEGG H01088](https://www.kegg.jp/entry/H01088) · [UniProt P82279](https://rest.uniprot.org/uniprotkb/P82279.txt) · [EyeWiki](https://eyewiki.aao.org/Pigmented_Paravenous_Retinochoroidal_Atrophy) · [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/node/1991) · [ClinVar Miner MONDO:0008246](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/8246) · [Orphanet/PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2881) (could not be reached) · EBI OLS4 (all ontology IDs).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 27 |
| On topic | 19 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:16564825` *(abstract only)*: "Slowly progressive with respect to loss of peripheral vision"
  - closest text in source: "CONCLUSION: Patients with PPRCA have a slowly progressive disease with respect to the loss of peripheral vision."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 30 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 13 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0111541` (1 mention) - the report calls it "DOID"; DOID calls it **pigmented paravenous chorioretinal atrophy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0008246` (4 mentions) - the report calls it "label: "pigmented paravenous retinochoroidal atrophy"; MONDO calls it **pigmented paravenous retinochoroidal atrophy**
- `HP:0007903` (1 mention) - the report calls it "Paravenous chorioretinal atrophy (sign)"; HP calls it **Paravenous chorioretinal atrophy**
- `HP:0007737` (1 mention) - the report calls it "Spicular ("bone spicule") pigmentation along veins"; HP calls it **Spicular pigmentation of the retina**, and lists "Bone spicule pigmentation of the retina" among its other names
- `HP:0000622` (1 mention) - the report calls it "Blurred vision (symptom)"; HP calls it **Blurred vision**
- `HP:0030786` (1 mention) - the report calls it "Photopsia (symptom)"; HP calls it **Photopsia**
- `HP:0007984` (1 mention) - the report calls it "Reduced dark-adapted b-wave amplitude"; HP calls it **ERG: Reduced dark-adapted b-wave amplitude**
- `HP:0007703` (1 mention) - the report calls it "Abnormal retinal pigmentation / RPE abnormality"; HP calls it **Abnormal retinal pigmentation**
- `UBERON:0000970` (1 mention) - the report calls it "Organ:** eye"; UBERON calls it **eye**
- `UBERON:0001782` (1 mention) - the report calls it "pigmented layer of retina", "retinal pigment epithelium, "pigmented layer of retina"; UBERON calls it **pigmented layer of retina**, and lists "pigment epithelium of retina" among its other names
- `UBERON:0005336` (1 mention) - the report calls it "capillary layer of choroid", "choriocapillaris, "capillary layer of choroid"; UBERON calls it **capillary layer of choroid**
- `UBERON:0001783` (1 mention) - the report calls it "peripapillary region / optic disc"; UBERON calls it **optic disc**
- `HP:0003745` (1 mention) - the report calls it "sporadic", "Mostly **sporadic"; HP calls it **Sporadic**
- `HP:0000006` (1 mention) - the report calls it "Autosomal dominant"; HP calls it **Autosomal dominant inheritance**, and lists "Autosomal dominant" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0001782` - called "pigmented layer of retina", "retinal pigment epithelium, "pigmented layer of retina"
- `UBERON:0001776` - called "optic choroid", "choroid, "optic choroid"
- `UBERON:0005336` - called "capillary layer of choroid", "choriocapillaris, "capillary layer of choroid"
- `HP:0003745` - called "sporadic", "Mostly **sporadic"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MGI:2676366` (2 mentions)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000662` (1 mention)
- `GO:0001750` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.