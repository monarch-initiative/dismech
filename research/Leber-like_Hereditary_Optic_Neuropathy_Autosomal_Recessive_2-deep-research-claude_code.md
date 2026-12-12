---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T21:50:52.348740'
end_time: '2026-12-03T21:56:18.893867'
duration_seconds: 326.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Leber-like Hereditary Optic Neuropathy, Autosomal Recessive 2
  mondo_id: MONDO:0958197
  category: Mendelian
  causal_genes: NDUFS2
  omim_id: OMIM:620569
  synonyms: LHONAR2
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
  web_search_requests: 2
  num_turns: 11
  total_cost_usd: 0.90838522
  session_id: 117f730b-5878-466a-af33-a202068ec8a0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 31
  retrieval_calls: 29
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 9
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0958197
    reported_labels:
    - MONDO
    ontology_label: Leber-like hereditary optic neuropathy, autosomal recessive 2
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Leber-like Hereditary Optic Neuropathy, Autosomal Recessive 2
- **MONDO ID:** MONDO:0958197 (if available)
- **Causal gene(s):** NDUFS2
- **OMIM:** OMIM:620569
- **Synonyms:** LHONAR2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Leber-like Hereditary Optic Neuropathy, Autosomal Recessive 2** covering all of the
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

Next I'll pull the original 2017 Gerber et al. abstract and related NDUFS2 papers from Europe PMC.

I found only one family with this disease (three siblings), so most of the template has no disease-specific data. The report below says so section by section.

# Research Report: Leber-like Hereditary Optic Neuropathy, Autosomal Recessive 2 (LHONAR2), caused by NDUFS2

**How I handled the request.** I researched the disease linked to **MONDO:0958197 / OMIM:620569**, whose causal gene is **NDUFS2**. NDUFS2 encodes the 49-kDa core subunit of mitochondrial complex I and sits at 1q23.3 (NCBI Gene 4720; UniProt O75306). This is a different disease from LHONAR1 (OMIM 619382, caused by DNAJC30), and from classic maternally inherited LHON, which is caused by mtDNA variants.

**Limits of this report.**
- PubMed and Europe PMC pages could only be read in part. Verbatim quotes are therefore short, and some come from abstract snippets.
- I did not retrieve ontology identifiers (HPO, GO, CL, UBERON, NCIT, CHEBI) in this session. I give **term labels only**; their IDs need to be looked up before use in a knowledge base.
- Only **one family (3 affected siblings)** has been described. Most epidemiological, prognostic and treatment fields have no data specific to this disease.

---

## 1. Disease Information

**Overview.** MedGen, drawing on OMIM, defines LHONAR2 as an autosomal recessive optic neuropathy with "subacute bilateral or asymmetrical visual loss", "optic nerve pseudoedema and peripapillary telangiectasia" early in the disease, and "eventual partial recovery in some patients" (MedGen 1845294, https://ncbi.nlm.nih.gov/medgen/1845294). It is non-syndromic: in the reported family it involves the optic nerve only. It belongs to the group of nuclear-gene, autosomal recessive LHON-like disorders, together with DNAJC30, MCAT, NDUFA12 and MECR (Lenaers et al., Brain 2023, PMID 37071596; Stenton/MECR, J Med Genet 2023, PMID 37734847).

**Identifiers retrieved.**

| Resource | ID |
|---|---|
| MONDO | MONDO:0958197 |
| OMIM (phenotype) | 620569 |
| OMIM (gene NDUFS2) | 602985 (Genomics England PanelApp, https://panelapp.genomicsengland.co.uk/panels/186/gene/NDUFS2/) |
| MedGen / UMLS | 1845294 / C5882713 |
| NCBI Gene | 4720 |
| UniProt | O75306 (NDUS2_HUMAN) |
| Orphanet | None listed on MedGen. The parent group is "autosomal recessive LHON". |
| ICD-10 / ICD-11 / MeSH | No disease-specific code. Parent concepts are "hereditary optic atrophy" and the MeSH heading "Optic Atrophy, Hereditary, Leber". I did not retrieve the codes. |

**Synonyms.** LHONAR2; "Leber hereditary optic neuropathy, autosomal recessive 2" (MedGen).

**Source of the information.** Everything comes from a single published family (Gerber et al., J Med Genet 2017, PMID 28031252), aggregated in OMIM, MedGen, UniProt, and a review (Lenaers 2023, PMID 37071596). No EHR or registry data exist.

## 2. Etiology

- **Cause.** The disease is caused by biallelic (compound heterozygous) germline NDUFS2 missense variants, p.Tyr53Cys and p.Tyr308Cys. These were found "in siblings born to non-consanguineous parents of French origin" (Gerber 2017, PMID 28031252). The authors' conclusion is that compound heterozygosity for a *severe* and a *hypomorphic* NDUFS2 allele causes non-syndromic hereditary optic neuropathy (HON).
- **Genetic risk factors.** Severity appears to depend on how damaging each allele is. Gerber et al. note that "Biallelism for NDUFS2 mutations causing severe complex I deficiency has been previously reported to cause Leigh syndrome with optic neuropathy" (PMID 28031252).
  - Other NDUFS2 alleles cause mitochondrial complex I deficiency, nuclear type 6 (MC1DN6, OMIM 618228): R228Q, P229Q and S413P with cardiomyopathy/encephalomyopathy (Loeffen 2001, Ann Neurol, PMID 11220739), and homozygous D446N with Leigh syndrome (Ngu 2012, BBA, PMID 22036843: "All 5 patients presented with Leigh syndrome").
- **Modifier genes.** None reported for LHONAR2.
- **Environmental risk factors.** None documented for LHONAR2. In mtDNA LHON and DNAJC30 arLHON, tobacco and alcohol are widely discussed triggers, but I did not retrieve primary data for them in this session. Any such link to LHONAR2 would be an extrapolation.
- **Protective factors.** None known.
- **Sex as a modifier.** In arLHON overall, males predominate: "sex ratio male/female > 8.5/1", based on DNAJC30 data (Lenaers 2023, PMID 37071596). The NDUFS2 family had 2 affected males and 1 affected female (same review, Table 1). Three patients are too few to infer a sex effect.
- **Gene–environment interactions.** No data.

## 3. Phenotypes

**Data from the 3 NDUFS2 patients** (Lenaers 2023, Tables 1–3, summarising Gerber 2017):
- n = 3 (2 male, 1 female); all symptomatic.
- Mean age at onset: males about 7 years, female 22 years.
- Best visual acuity: 16/20 to 1/20.
- Visual field: caeco-central (centrocecal) scotoma.
- Red-green dyschromatopsia.
- Visual improvement without treatment: 66%.

| Phenotype (suggested HPO label) | Type | Onset | Severity / course | Frequency | Source |
|---|---|---|---|---|---|
| Subacute bilateral or asymmetric central visual loss ("Reduced visual acuity"; "Progressive visual loss") | Symptom | Childhood (male mean ~7 y) to young adulthood (female 22 y) | Moderate to severe (VA down to 1/20); subacute | 3/3 | MedGen; PMID 37071596 |
| Centrocecal scotoma | Sign | With onset | Persistent | 3/3 (field described as caeco-central) | MedGen; PMID 37071596 |
| Red-green dyschromatopsia | Sign | With onset | Persistent | Reported | MedGen; PMID 37071596 |
| Optic disc pseudoedema ("Pseudopapilledema") | Sign | Early phase | Transient | Reported in OMIM definition | MedGen/OMIM |
| Peripapillary telangiectatic microangiopathy | Sign | Early phase | Transient | Reported | MedGen/OMIM |
| Optic atrophy | Sign | Later phase | Chronic | Reported (HPO annotation on MedGen) | MedGen |
| Partial visual recovery | Course | Months to years | Variable | ~66% (2/3) | PMID 37071596 |

- **No extraocular features** were reported in this family; the disease is non-syndromic (PMID 28031252).
- **Quality of life.** No disease-specific data exist. The functional effect is that of central vision loss: reading, driving and face recognition are affected.

## 4. Genetic / Molecular Information

**Gene.** *NDUFS2* (HGNC symbol NDUFS2; I did not retrieve the HGNC ID), at 1q23.3. It encodes the "NADH dehydrogenase [ubiquinone] iron-sulfur protein 2, mitochondrial" (complex I 49 kDa subunit), according to UniProt O75306 (https://rest.uniprot.org/uniprotkb/O75306.txt):
- 463 aa, with transit peptide 1–33.
- A core catalytic subunit that is essential for complex I activity and assembly.
- Binds one [4Fe-4S] cluster (Cys326/332/347).
- Located in the mitochondrial inner membrane, on the matrix side.

**Variants.**

| Variant | ClinVar | Classification | Type | UniProt |
|---|---|---|---|---|
| NM_001377299.1:c.158A>G, p.Tyr53Cys | VCV000214799 | Conflicting classifications. Conditions include MC1DN1 and MC1DN6 (last evaluated 2025-03-04). | Missense | VAR_089158, "in LHONAR2; likely pathogenic" |
| NM_001377299.1:c.923A>G, p.Tyr308Cys | VCV002627943 | Pathogenic (no assertion criteria), for LHONAR2 (OMIM 620569); evaluated 2024-01-09 | Missense | VAR_089159, "in LHONAR2; likely pathogenic" |

- ClinVar records the protein change for the Tyr308Cys entry as "Y282C". This reflects a transcript or isoform numbering difference; check which reference sequence applies before reusing the number.
- **Origin.** Germline, with biallelic (compound heterozygous) inheritance. No somatic relevance.
- **Allele frequencies.** I did not retrieve gnomAD data in this session.
- **Functional consequence: partial loss of function (hypomorph plus severe allele).**
  - *Patient fibroblasts:* "mildly decreased NDUFS2 and complex I abundance but apparently normal respiratory chain activity" (PMID 28031252).
  - *Yeast (Yarrowia lipolytica, ortholog NUCM):* the mutations caused "absence of complex I and moderate reduction in nicotinamide adenine dinucleotide-ubiquinone oxidoreductase activity" (PMID 28031252).
  - Lenaers 2023 attributes the severe effect (no complex I) to Tyr308Cys and the mild effect to the Tyr53Cys mimic, which in yeast is p.His57Cys.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported; not applicable.

## 5. Environmental Information

- I found no documented environmental, lifestyle or infectious factors for LHONAR2.
- Not applicable for infectious agents.

## 6. Mechanism / Pathophysiology

**Causal chain** (steps 1–3 are demonstrated; steps 4–6 are inferred from LHON biology):
1. Biallelic NDUFS2 variants, one severe (p.Tyr308Cys) and one hypomorphic (p.Tyr53Cys), **lead to** a partial loss of NDUFS2 function (demonstrated in yeast; PMID 28031252).
2. **That results in** reduced NDUFS2 protein and mild destabilisation of complex I (CI) (demonstrated in fibroblasts: "Reduced protein abundance and mild CI destabilization", with normal CI activity; PMID 37071596 Table 2).
3. **That leads to** a reduced NADH:ubiquinone oxidoreductase capacity, which is clear in the yeast model but subclinical in fibroblasts (demonstrated, PMID 28031252).
4. **Inferred:** the high energy demand of retinal ganglion cells (RGCs), especially the unmyelinated intraocular axons of the papillomacular bundle, unmasks the CI deficit. This produces a bioenergetic shortfall and possibly more reactive oxygen species (ROS), as is held for mtDNA LHON.
5. **Inferred:** RGC dysfunction and loss **results in** early disc pseudoedema and microangiopathy, followed by optic atrophy.
6. Loss of the papillomacular bundle **leads to** central or centrocecal scotoma, reduced visual acuity and dyschromatopsia (clinical; MedGen).
   - **Branch:** when both alleles are severe, systemic CI deficiency **leads to** Leigh syndrome or cardiomyopathy instead (MC1DN6; PMIDs 11220739, 22036843, 28031252).

**Detail.**
- *Pathway:* oxidative phosphorylation and the respiratory chain (complex I).
- *Suggested GO terms (labels):* mitochondrial respiratory chain complex I assembly; mitochondrial electron transport, NADH to ubiquinone; NADH dehydrogenase (ubiquinone) activity; 4 iron, 4 sulfur cluster binding.
- *Cell type (CL label):* retinal ganglion cell.
- *Immune involvement:* none known.
- *Omics, single-cell or CRISPR data:* none specific to this disease.

## 7. Anatomical Structures Affected

- **Primary:** optic nerve and optic disc; retinal ganglion cell layer and the papillomacular bundle (suggested UBERON labels: optic nerve, optic disc, retinal ganglion cell layer).
- **Secondary:** none in LHONAR2. Other NDUFS2 genotypes affect the brain (basal ganglia) and heart.
- **Subcellular:** mitochondrial inner membrane, respiratory chain complex I (GO CC labels).
- **Laterality:** bilateral, sometimes asymmetric (MedGen).

## 8. Temporal Development

- **Onset:** subacute, in childhood to young adulthood (males ~7 y, female 22 y; PMID 37071596). For arLHON in general, vision loss develops "within weeks or months (1 week to 11 months)" (PMID 37071596).
- **Course:**
  - Acute/subacute phase with pseudoedema and telangiectasia.
  - Chronic atrophic phase.
  - Partial recovery in some patients (66% of NDUFS2 cases; PMID 37071596).
  - Lifelong.
- **Critical period:** the early subacute phase is presumably the treatment window, by analogy with LHON and idebenone; this is not established for NDUFS2.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive ("BIALLELIC, autosomal or pseudoautosomal", PanelApp).
- **Prevalence:** unknown; ultra-rare. NDUFS2 was "identified in a single family" (PMID 37071596). For comparison, DNAJC30 accounts for most arLHON, with about 88 families and the founder variant p.Tyr51Cys in 82 of them (PMID 37071596).
- **Penetrance and expressivity:** expressivity varies by genotype, ranging from isolated optic neuropathy to Leigh syndrome (PMID 28031252). Penetrance is unknown.
- **Anticipation and mosaicism:** none reported.
- **Consanguinity:** the family was non-consanguineous.
- **Population and founder effects:** the only family is French; no founder effect is known.
- **Sex ratio:** 2 males : 1 female in this family.

## 10. Diagnostics

**Clinical assessment.** I did not retrieve sources for these modalities for this disease; they are listed from the clinical features.
- Visual acuity.
- Visual fields, which show a centrocecal scotoma.
- Colour vision testing.
- Fundoscopy, which shows pseudoedema and telangiectasia early and pallor later.
- OCT of the retinal nerve fibre layer and ganglion cell layer.
- Visual evoked potentials.
- Brain and orbit MRI, to exclude other causes.

**Biochemistry.**
- Fibroblast complex I activity may be **normal**; only reduced NDUFS2 and CI abundance was seen (PMID 28031252).
- Normal respiratory chain enzymology therefore does not exclude the diagnosis.
- Lactate is not informative from the available data.

**Genetic testing.**
1. First, mtDNA LHON testing (m.11778G>A, m.3460G>A, m.14484T>C) or whole mtDNA sequencing.
2. If negative, test the nuclear arLHON genes (DNAJC30, NDUFS2, MCAT, NDUFA12, MECR) through an optic atrophy or optic neuropathy panel. NDUFS2 is on the Genomics England "Optic neuropathy" panel and the PanelApp Australia "Optic Atrophy" panel, rated high evidence.
3. Alternatively, exome or genome sequencing. Lenaers et al. recommend testing these genes in genetically unresolved LHON-like cases (PMID 37071596). Exome sequencing gave a 31.5% (149/473) diagnostic yield in non-syndromic hereditary optic neuropathy (Zheng 2025, Brain, PMID 39423307).
- CMA, karyotype, FISH and repeat-expansion testing are not relevant.

**Differential diagnosis.**
- mtDNA LHON (maternal inheritance).
- DNAJC30 arLHON.
- MCAT, NDUFA12 and MECR optic neuropathies.
- OPA1 dominant optic atrophy (insidious onset, childhood).
- WFS1 and other nuclear optic atrophies.
- Optic neuritis.
- Compressive, toxic or nutritional optic neuropathies.
- NDUFS2-related Leigh syndrome (systemic features).

**Screening.** No newborn screening. Carrier or cascade testing of siblings is possible once both familial variants are known.

## 11. Outcome / Prognosis

- **Survival:** no reported effect on lifespan for the non-syndromic form. Severe biallelic NDUFS2 genotypes (Leigh syndrome, cardiomyopathy) carry high early mortality (PMIDs 11220739, 22036843).
- **Visual outcome:**
  - In the 3 cases, best acuity ranged from 16/20 to 1/20, and 66% improved without idebenone (PMID 37071596).
  - Across arLHON, "More than 60% of affected individuals experienced significant recovery" (PMID 37071596).
- **Prognostic factors:** unknown for NDUFS2. In arLHON and LHON in general, younger age at onset is associated with better recovery; I did not retrieve primary data on this.
- **Quality-of-life data:** none.

## 12. Treatment

- **No disease-specific approved therapy.**
- **Idebenone** (a short-chain benzoquinone that bypasses complex I; suggested NCIT label "Idebenone"):
  - No data in NDUFS2 patients (PMID 37071596, Table 3).
  - In DNAJC30 arLHON, idebenone "significantly improved vision recovery", with up to 81% improvement versus 50% untreated (PMID 37071596).
  - Use in LHONAR2 would be off-label and extrapolated.
- **Corticosteroids:**
  - Reported as "Negative/positive" in the NDUFS2 family.
  - The review reports visual gain in "two of three siblings carrying NDUFS2 mutations", but its Table 3 reports partial recovery in 1 of 3. The source is internally inconsistent.
  - Recovery may have been spontaneous; there is no evidence of efficacy.
- **Gene therapy:** none for NDUFS2. LHON gene therapy such as lenadogene nolparvovec targets *MT-ND4* only and is not applicable.
- **Supportive care:** low-vision rehabilitation and visual aids. Avoiding mitochondrial stressors (tobacco, excess alcohol) is commonly advised by analogy with LHON; there are no NDUFS2-specific data.
- **Clinical trials:** I found no LHONAR2-specific NCT entries.

## 13. Prevention

- **Primary:** none.
- **Genetic counselling:** 25% recurrence risk for siblings of an affected person. Carrier testing, prenatal diagnosis and PGD are possible once both variants are known.
- **Secondary:** monitor at-risk siblings so that any visual loss is caught early.
- **Tertiary:** low-vision support.
- **Vaccination and public health:** not applicable.

## 14. Other Species / Natural Disease

- I found no naturally occurring animal disease; I did not query OMIA in this session.
- NDUFS2 is highly conserved. The *Yarrowia lipolytica* ortholog is NUCM (PMID 28031252), and mouse and rat have *Ndufs2*.
- No zoonotic relevance.

## 15. Model Organisms

| Model | Findings | Relevance |
|---|---|---|
| *Yarrowia lipolytica* NUCM mutants mimicking p.Tyr53Cys (as His57Cys) and p.Tyr308Cys | Absence of complex I with one variant; moderate reduction in NADH:ubiquinone oxidoreductase activity (PMID 28031252) | Shows the variants are pathogenic and differ in severity |
| Patient fibroblasts | Mildly reduced NDUFS2 and CI; normal respiratory chain activity (PMID 28031252) | In vitro human model; does not reproduce the RGC phenotype |
| Conditional *Ndufs2* knockout mouse | "Ndufs2-null mice lose the hyperventilatory response to hypoxia"; carotid body cells have normal ATP content (Fernández-Agüera 2015, Cell Metab, PMID 26437605) | Oxygen-sensing model, not an optic neuropathy model |
| siRNA *Ndufs2* knockdown (rat/mouse) | "Ndufs2 is essential for oxygen-sensing and HPV" (Dunham-Snary 2019, Circ Res, PMID 30922174) | Pulmonary vascular role; not ocular |

- **No retina- or RGC-specific Ndufs2 model** and no patient iPSC-derived RGC model has been reported in what I retrieved.

---

### Sources (Markdown links)
- [Gerber et al. 2017, J Med Genet, PMID 28031252](https://pubmed.ncbi.nlm.nih.gov/28031252/)
- [Lenaers et al. 2023, Brain, PMID 37071596 / PMC10393396](https://pmc.ncbi.nlm.nih.gov/articles/PMC10393396/)
- [MedGen 1845294](https://ncbi.nlm.nih.gov/medgen/1845294)
- [UniProt O75306](https://rest.uniprot.org/uniprotkb/O75306.txt)
- [Genomics England PanelApp: NDUFS2](https://panelapp.genomicsengland.co.uk/panels/186/gene/NDUFS2/)
- [PanelApp Australia: NDUFS2](https://panelapp-aus.org/panels/149/gene/NDUFS2/)
- [ClinVar summaries for VCV214799 and VCV2627943](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=2627943,214799)
- [Loeffen et al. 2001, Ann Neurol, PMID 11220739](https://pubmed.ncbi.nlm.nih.gov/11220739/)
- [Ngu et al. 2012, BBA, PMID 22036843](https://pubmed.ncbi.nlm.nih.gov/22036843/)
- [Fernández-Agüera et al. 2015, Cell Metab, PMID 26437605](https://pubmed.ncbi.nlm.nih.gov/26437605/)
- [Dunham-Snary et al. 2019, Circ Res, PMID 30922174](https://pubmed.ncbi.nlm.nih.gov/30922174/)
- [Zheng et al. 2025, Brain, PMID 39423307](https://pubmed.ncbi.nlm.nih.gov/39423307/)
- [MECR LHON-like optic neuropathy, J Med Genet 2023, PMID 37734847](https://pubmed.ncbi.nlm.nih.gov/37734847/)
- [Institut Imagine summary of Gerber 2017](https://www.institutimagine.org/en/compound-heterozygosity-severe-and-hypomorphic-ndufs2-mutations-cause-non-syndromic-lhon-optic-1606)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0958197` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Leber-like hereditary optic neuropathy, autosomal recessive 2**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.