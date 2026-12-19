---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T04:38:48.318375'
end_time: '2026-12-04T04:40:56.467402'
duration_seconds: 128.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ADCY5-Related Movement Disorder
  mondo_id: MONDO:0031115
  category: Mendelian
  causal_genes: ADCY5
  omim_id: not recorded
  synonyms: ADCY5-Related Dyskinesia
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
  web_search_requests: 14
  num_turns: 16
  total_cost_usd: 0.8064715
  session_id: aefff804-203e-40eb-9155-fe3bfb67544b
  stop_reason: end_turn
  tool_calls: 15
  retrieval_calls: 15
  assistant_text_blocks: 1
citation_count: 28
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 21
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 22
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 9
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: UBERON:0002435
    reported_labels:
    - "Primary:** the nervous system \u2014 the striatum"
    ontology_label: striatum
  - term_id: GO:0045211
    reported_labels:
    - Subcellular:** plasma membrane, specifically the postsynaptic membrane
    ontology_label: postsynaptic membrane
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ADCY5-Related Movement Disorder
- **MONDO ID:** MONDO:0031115 (if available)
- **Causal gene(s):** ADCY5
- **OMIM:** not recorded
- **Synonyms:** ADCY5-Related Dyskinesia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ADCY5-Related Movement Disorder** covering all of the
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

I have enough sources now and am writing the report.

# ADCY5-Related Movement Disorder (ADCY5-Related Dyskinesia): Research Report

**Scope.** This report covers the disease caused by pathogenic variants in **ADCY5**, the gene for adenylyl cyclase 5 (AC5), on chromosome 3q21.1. The MONDO ID given was MONDO:0031115. However, NCBI MedGen links this condition to **MONDO:0800028** ([MedGen 1790407](https://https.ncbi.nlm.nih.gov/medgen/1790407)). Curators should check which MONDO term is correct.

**Evidence limits.** Every claim below comes from a source retrieved in this session. Searches returned abstracts, summaries and database records, not full papers. Where a PMID or detail could not be confirmed, the text says so. HPO, GO, CL, UBERON, NCIT and CHEBI terms are suggestions from my own knowledge of those ontologies. I did not look them up in this session, so check the IDs before loading them.

---

## 1. Disease Information

**Overview.** This is a hyperkinetic movement disorder. Movements usually start between infancy and late adolescence. They include sudden (paroxysmal) jerks, twitches, tremor, dystonia and chorea, affecting the limbs, neck and face. Stress or anxiety makes them worse ([MedlinePlus](https://medlineplus.gov/genetics/condition/adcy5-related-dyskinesia); [GeneReviews NBK263441](https://www.ncbi.nlm.nih.gov/books/NBK263441/)). Most people have normal intelligence and a normal life expectancy (GeneReviews; [NORD](https://rarediseases.org/rare-diseases/adcy5-related-dyskinesia)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | **606703**, "Dyskinesia with orofacial involvement, autosomal dominant" (DSKOD) | [OMIM 606703](https://ncbi.nlm.nih.gov/omim/606703) |
| OMIM (gene) | 600293, ADCY5 | [OMIM 600293 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/600293) |
| Orphanet | ORPHA:324588 (as listed by MedGen; not checked on Orphanet itself) | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/1790407) |
| MONDO | MONDO:0800028 (MedGen); MONDO:0031115 (as supplied) | MedGen |
| GeneReviews | NBK263441, "ADCY5 Dyskinesia" (Hisama, Friedman, Raskind et al.; first published 2014, updated 2020) | [GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK263441/) |
| ICD-10/ICD-11, MeSH | No disease-specific code or heading was found. G24.x (dystonia/dyskinesia) would be a generic fallback, but this was not verified. | — |

**Synonyms.** ADCY5 dyskinesia; ADCY5-related dyskinesia; familial dyskinesia with facial myokymia (FDFM); dyskinesia with orofacial involvement, autosomal dominant (DSKOD) ([MedlinePlus PDF](https://medlineplus.gov/download/genetics/condition/adcy5-related-dyskinesia.pdf); OMIM 606703).

OMIM notes that the facial movements in the original family were later judged to be myoclonus and chorea, not true myokymia, so the FDFM name is historical.

**Where the data come from.** Almost everything is aggregated from case reports and case series: the original German family from 2001, cohorts, and GeneReviews. There are no registry or EHR-based data.

## 2. Etiology

**Cause.** The disease is monogenic.

- **Most cases:** heterozygous gain-of-function missense variants in ADCY5. Many arise de novo.
  - *"ADCY5 was the only gene in which the variant (c.2176G>A) was co-transmitted perfectly with disease status and was not present in 3510 control white exomes"* (Chen YZ et al., Arch Neurol 2012, **PMID 22782511**).
  - The 2014 follow-up found the de novo variant c.1252C>T (p.R418W). Both mutants tested produced a *"statistically significant increase in β-receptor agonist-stimulated intracellular cAMP"* compared with wild type, which the authors read as a gain of function (Chen YZ et al., Ann Neurol 2014, **PMID 24700542**).
- **Rare cases:** biallelic loss-of-function variants (autosomal recessive). Of more than 70 ADCY5 disease reports, *"only three have been associated with an autosomal recessive (AR) inheritance"* ([PMC8485619](https://pmc.ncbi.nlm.nih.gov/articles/PMC8485619)). The 2020 GeneReviews update lists 8 individuals from 5 families.

**Genetic risk and modifier factors.**
- Somatic mosaicism lowers severity. Chen et al. (Neurology 2015, **PMID 26537056**) report that somatic mosaicism is usually associated with a milder phenotype.
- Which variant a person carries changes the severity (see section 4).
- No GWAS susceptibility loci or modifier genes have been reported for this disease.

**Environmental factors and triggers.** These make episodes worse but do not cause the disease:
- stress and anxiety (MedlinePlus);
- the sleep–wake transition, especially early-morning waking;
- drowsiness and arousal from sleep ([PMC6622513](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622513); [PMC10354615](https://pmc.ncbi.nlm.nih.gov/articles/PMC10354615)).

**Protective factors.** No genetic protective factors are known. Caffeine, an adenosine receptor antagonist, works as a modifying factor that reduces symptoms (PMID 35384065; see section 12).

**Gene–environment interaction.** Stress and sleep–wake triggers probably act on cAMP signalling that the mutation has already raised. In the 2019 sleep study, the authors suggest *"an imbalance between the dopamine and adenosine pathways"* ([PMC6622513](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622513)). This is a hypothesis.

## 3. Phenotypes

| Phenotype | Suggested HPO term | Onset / course | Frequency / notes | Source |
|---|---|---|---|---|
| Chorea, generalized and non-paroxysmal | Chorea (HP:0002072) | Childhood; may progress | Core feature | Mencacci 2015 (PMID 26085604); Carecchio 2017 ([PMC5549507](https://pmc.ncbi.nlm.nih.gov/articles/PMC5549507)) |
| Paroxysmal dyskinesia (episodic flares) | Paroxysmal dyskinesia (HP:0007166) | Episodic | Common and distinctive | GeneReviews; Carecchio 2017 |
| Nocturnal and waking flares | Episodic, sleep-related exacerbations (no exact HPO term) | Appear during night-time awakenings and on waking | Characteristic | [PMC6622513](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622513) |
| Dystonia | Dystonia (HP:0001332) | Variable | More common in severe cases | PMID 26085604 |
| Myoclonus | Myoclonus (HP:0001336) | Variable | Prominent in R418W/R418Q carriers and in biallelic cases | PMID 26537056; PMC8485619 |
| Facial and perioral twitching ("myokymia") | Facial myokymia (HP:0002395); Orofacial dyskinesia (HP:0002310) | — | Characteristic of the original FDFM family; absent in some cases | OMIM 606703; PMID 26085604 |
| Axial hypotonia | Axial hypotonia (HP:0008936) | Infancy | Often present in severe variants | PMID 26537056 |
| Developmental (motor) delay | Motor delay (HP:0001270) | Infancy | Often occurs together with chorea-dystonia and flares | Carecchio 2017 |
| Dysarthria | Dysarthria (HP:0001260) | — | Reported in GeneReviews | GeneReviews |
| Tremor | Tremor (HP:0001337) | — | Reported | MedlinePlus |
| Sleep disruption | Sleep disturbance (HP:0002360) | — | The authors consider it secondary to the dyskinesia, not a primary sleep disorder | PMC6622513 |
| Misdiagnosis as dyskinetic cerebral palsy | — | — | Recurrent clinical pitfall | PMID 36610259 |
| Normal intelligence | — | — | In most patients | GeneReviews |

- **Severity** ranges widely: from mild cases that look like benign hereditary chorea, to severe infantile hypotonia, to life-threatening "dyskinetic storms" ([Eisenberg 2020, MDCP](https://opus.bibliothek.uni-augsburg.de/opus4/files/110016/Movement+Disord+Clin+Pract+-+2020+-+Eisenberg+-+ADCY5%E2%80%90Induced+Dyskinetic+Storm+Rescued+with+Pallidal+Deep+Brain+Stimulation.pdf)).
- **Course:** some patients stay stable. Others worsen and then improve in middle age ([GHR](https://ghr.nlm.nih.gov/condition/adcy5-related-dyskinesia)).
- **Quality of life:** in the caffeine study, patients reported consistent quality-of-life improvement on treatment (PMID 35384065). Night-time episodes disrupt sleep. No EQ-5D or SF-36 data were found.

## 4. Genetic / Molecular Information

**Gene.** ADCY5 (adenylate cyclase 5), OMIM *600293, at 3q21.1. The HGNC ID is HGNC:236 according to my own knowledge; this was not retrieved, so verify it.

**Protein structure.** The protein has two transmembrane domains (M1, M2) and two cytoplasmic domains (C1, C2). The catalytic site sits at the C1a/C2a interface ([PMC6749814](https://pmc.ncbi.nlm.nih.gov/articles/PMC6749814); [GeneCards](https://genecards.org/card/ADCY5)).

**Key variants**

| Variant | Type | Notes | Source |
|---|---|---|---|
| c.1252C>T, p.Arg418Trp (NM_183357.3) | Missense; often de novo | Most frequent variant. ClinVar variation 162090. Moderate to severe phenotype. | PMID 24700542; [ClinVar 162090](https://www.ncbi.nlm.nih.gov/clinvar/variation/162090/) |
| p.Arg418Gln | Missense | Moderate to severe | PMID 26537056 |
| c.2176G>A, p.Ala726Thr | Missense; familial | Original FDFM family. Milder phenotype. | PMID 22782511; PMC6749814 |
| p.Met1029Lys | Missense | Shows enhanced AC activity in vitro | [Affinage summary of Doyle 2019](https://affinage.wi.mit.edu/api/gene/ADCY5) |
| Biallelic loss-of-function, e.g. a 20-bp deletion with a premature stop codon | Recessive | Severe; myoclonus-dystonia picture | [PMC5612768](https://pmc.ncbi.nlm.nih.gov/articles/PMC5612768); PMC8485619 |

- **Functional effect.** Dominant variants are gain of function: cells make more cAMP when stimulated (PMID 24700542; Doyle 2019, PMID not retrieved). The dyskinesia-associated mutations sit at the AC5–Gβγ interface and show *"reduced conditional activation by Gβγ"* ([PMC10187219](https://pmc.ncbi.nlm.nih.gov/articles/PMC10187219)). Haploinsufficiency has also been proposed, so the mechanism is not fully settled ([PMC10354615](https://pmc.ncbi.nlm.nih.gov/articles/PMC10354615)).
- **Classification.** p.R418W is listed in ClinVar. Its exact classification and gnomAD allele frequency were not retrieved. The p.A726T variant was absent from 3,510 control exomes (PMID 22782511).
- **Germline vs somatic.** Variants are germline. Parental somatic mosaicism is common: in one study, 6 of 13 sporadic cases and the founders of two multigenerational families were mosaic ([PMC6749814](https://pmc.ncbi.nlm.nih.gov/articles/PMC6749814)).
- **Modifiers, epigenetics, chromosomal changes:** none reported.

## 5. Environmental Information

- **Toxins and infections:** none are implicated.
- **Triggers:** emotional stress, sleep–wake transitions and drowsiness (section 2).
- **Lifestyle:** caffeine intake (coffee) improves symptoms. This first appeared in a single-child report (Méneret et al., Ann Intern Med 2019; PMID 31181574 is quoted from a ClinicalTrials.gov reference list and was not confirmed on PubMed) and was then supported by a cohort of 30 patients (PMID 35384065).

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous ADCY5 missense variant (e.g. p.R418W) in the C1/C2 cytoplasmic domains alters AC5 regulation, including reduced Gβγ conditional regulation (PMC10187219). This **results in** higher catalytic output when the enzyme is stimulated. *Shown in vitro: PMID 24700542; Doyle 2019.*
2. Higher AC5 activity **leads to** more cAMP in the cells that express AC5 most, the striatal medium spiny neurons (spiny projection neurons). AC5 provides most of the adenylyl cyclase activity in striatum: knockout mice show a *"marked loss of adenylyl cyclase activity in a striatum-specific manner"* ([MGI Adcy5tm1Yish](https://www.informatics.jax.org/allele/allgenoviews/MGI:2662295)).
   In the Adcy5^R419W knock-in mouse, *"mutation increases cAMP signaling in striatal projection neurons"* (iScience 2025, **PMID 41660259**). *Shown in mice.*
3. Excess cAMP–PKA signalling **leads to** an imbalance between the direct pathway (D1 receptor / Gαolf) and the indirect pathway (D2 receptor / adenosine A2A receptor). This imbalance is especially marked in indirect-pathway neurons, where A2A receptor signalling drives AC5. *Shown in mice:* A2A blockade selectively corrects the cAMP excess in indirect-pathway neurons (PMID 41660259).
4. The basal ganglia imbalance **results in** hyperkinetic output: chorea, dystonia and myoclonus. *Inferred from the mouse motor phenotype and human features.*
5. **Branch, episodic flares:** stress and the sleep–wake transition probably raise adenosine and catecholamine drive onto AC5. This **leads to** paroxysmal exacerbations. *Inferred:* PMC6622513 proposes a dopamine–adenosine imbalance.
6. **Branch, recessive loss of function:** loss of AC5 activity also disrupts striatal signalling and causes dystonia/myoclonus. *The mechanism is not well defined* (PMC8485619).
7. **Branch, peripheral expression:** AC5 is also expressed in heart and other tissues. Heart failure was reported in the original FDFM family according to my own background knowledge; this was not retrieved here, so treat it as unverified.

**Mechanism categories**
- **Pathway:** dopamine and adenosine G-protein-coupled receptor → Gαs/olf → AC5 → cAMP → PKA (KEGG "cAMP signaling pathway", hsa04024).
- **Protein dysfunction:** dysregulated catalytic activity (gain of function).
- **Immune involvement, tissue damage:** no evidence; imaging and pathology are unremarkable.
- **Omics and single-cell studies:** none found.
- **Suggested GO terms** (not looked up): adenylate cyclase-activating dopamine receptor signaling pathway (GO:0007191); cAMP biosynthetic process (GO:0006171); adenylate cyclase activity (GO:0004016); locomotory behavior (GO:0007626).
- **Suggested CL terms** (not looked up): medium spiny neuron (CL:1001474); D1-type and D2-type medium spiny neurons.

## 7. Anatomical Structures Affected

- **Primary:** the nervous system — the striatum (UBERON:0002435), i.e. caudate and putamen, and the wider basal ganglia (UBERON:0002420). This is inferred from where AC5 is expressed and from the mouse data. UBERON IDs are suggestions.
- **Body regions involved:** face, perioral region, limbs, neck and trunk. Movements are generalized and typically bilateral.
- **Subcellular:** plasma membrane, specifically the postsynaptic membrane (GO:0045211), where AC5 is an integral membrane protein (inferred from its transmembrane domains).
- **Structural imaging:** MRI is typically normal (GeneReviews).

## 8. Temporal Development

- **Onset:** infancy to late adolescence; occasionally in early adulthood (MedlinePlus; GeneReviews).
- **Course:** chronic and lifelong. Baseline movements are present with episodic flares on top. The course can be stable, progressive, or improve in middle age (GHR). Unlike NKX2-1-related benign hereditary chorea, it can progress (PMID 26085604).
- **No formal staging system exists.**
- **Critical period:** infancy. Early hypotonia and delay can lead to misdiagnosis as cerebral palsy (PMID 36610259).

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant; often de novo. Autosomal recessive inheritance occurs rarely.
- **Penetrance:** appears high for dominant variants. Mosaic carriers may show mild or no symptoms ([PMC5820596](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820596)).
- **Expressivity:** highly variable.
- **Anticipation:** none. "Pseudo-anticipation" can come from a mosaic parent having an affected, fully heterozygous child.
- **Founder effects:** none reported. R418 is a recurrent mutational hotspot.
- **Prevalence:** unknown. At least 400 people have been diagnosed, and the condition is probably underdiagnosed (GHR).
- **Frequency in a chorea cohort:** 11% (5 of 44) of a paediatric cohort with hyperkinetic movement disorders had ADCY5 variants (Carecchio 2017, PMC5549507). Mencacci 2015 found 2 of 18 people with NKX2-1-negative benign hereditary chorea carried ADCY5 variants.
- **Sex ratio and ethnicity:** both sexes are affected, and cases are reported worldwide. No quantitative data.

## 10. Diagnostics

- **Diagnostic criteria:** *no consensus diagnostic guidelines have been published* (GeneReviews).
- **Genetic testing:**
  - Multigene movement-disorder panels include ADCY5, for example PanelApp Australia's "Paroxysmal Dyskinesia" panel ([PanelApp Aus](https://panelapp-aus.org/panels/259/gene/ADCY5/)).
  - Exome sequencing works, but its read depth may miss low-level mosaicism (PMC6749814).
  - To detect mosaicism, use targeted deep sequencing or allele-specific PCR (PMID 26537056).
  - Testing parents is important for recurrence counselling.
- **Other tests:** routine labs and MRI are usually normal (GeneReviews). Video-EEG and polysomnography help separate nocturnal episodes from epilepsy (PMC6622513).
- **Differential diagnosis:**
  - NKX2-1 benign hereditary chorea;
  - GNAO1, PDE10A, PDE2A, GNB1 hyperkinetic disorders;
  - PRRT2 paroxysmal kinesigenic dyskinesia;
  - dyskinetic cerebral palsy;
  - myoclonus-dystonia (SGCE);
  - nocturnal frontal lobe epilepsy.

  Several of these are reviewed in [PMC5662693](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662693).
- **Screening:** no newborn or population screening.

## 11. Outcome / Prognosis

- **Survival:** life expectancy is usually normal (GeneReviews).
- **Complications:** physical disability, sleep disruption, and rarely a life-threatening dyskinetic storm (Eisenberg 2020).
- **Prognostic factors:**
  - Genotype: R418W/R418Q cause more severe disease; A726T and mosaicism cause milder disease. Variants in the C1b domain and mosaic cases lack axial symptoms (PMID 26537056; PMC6749814).
  - Biallelic loss of function sits at the severe end of the spectrum.
- **Formal quality-of-life measures:** none published.

## 12. Treatment

| Intervention | Suggested NCIT concept | Evidence |
|---|---|---|
| **Caffeine** (non-selective adenosine A1/A2A antagonist; CHEBI:27732) | Caffeine | Retrospective worldwide study of 30 patients: *"87% of patients reported a clear improvement"*, and it was *"overall well tolerated, even in children."* It reduced the frequency and duration of paroxysms and improved baseline movements and quality of life. Three patients got worse. The authors suggest caffeine as a first-line option (Méneret et al., Mov Disord 2022;37:1294–1298, **PMID 35384065**). A prospective crossover trial in two patients plus the mouse work showed movements worsen when caffeine is withdrawn and that the benefit in mice comes from A2A blockade (**PMID 41660259**). |
| Deep brain stimulation of the globus pallidus internus (GPi-DBS) | Deep brain stimulation | Charité series of 3 patients: patients reported 40–60% overall improvement and 80–90% fewer nocturnal episodes, but objective scales showed only mild gains. Benefit lasted up to 13 years ([J Neurol 2020, PMC7674568](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674568)). Another series of 3 had variable, incomplete but positive responses (J Child Neurol 2016, PMID 27052971). Children first diagnosed with dyskinetic cerebral palsy gained function (PMID 36610259). One adult's dyskinetic storm was rescued (Eisenberg 2020). |
| Other drugs, e.g. clonazepam, acetazolamide, tetrabenazine | — | Mentioned in GeneReviews; no outcome data were retrieved here. |
| Experimental: P-site AC inhibitor SQ22536 | — | Cell work only: preferentially inhibits the overactive AC5 mutants (Doyle 2019 via [Affinage](https://affinage.wi.mit.edu/api/gene/ADCY5)). |
| Physical, occupational and speech therapy | — | Supportive; no formal studies found. |

**Clinical trials**
- **NCT04351360:** pilot study of caffeine efficiency ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04351360)).
- **NCT04469283:** caffeine efficacy in ADCY5-related dyskinesia ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04469283)).

**Gene, RNA and cell therapies:** none reported.

**Pharmacogenomics:** no data. The treatment is genotype-guided in a general sense: caffeine is chosen because it counteracts the overactive AC5 pathway.

## 13. Prevention

- **Primary prevention:** none possible.
- **Genetic counselling:**
  - Dominant inheritance gives a 50% risk to each child of an affected person.
  - Parents of an apparently sporadic case should be tested for low-level mosaicism, because a mosaic parent raises the recurrence risk.
  - In recessive families, sibs have a 25% risk, and heterozygous carriers are unaffected (GeneReviews).
  - Prenatal or preimplantation testing is possible once the family variant is known.
- **Tertiary prevention:** avoid triggers such as stress and sleep disruption where feasible, and use caffeine to reduce flares.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found; OMIA was not searched.
- The mouse orthologue is *Adcy5* (MGI). Other orthologue IDs were not retrieved.

## 15. Model Organisms

- **Adcy5^R419W knock-in mouse** (the mouse equivalent of human p.R418W):
  - Shows a motor phenotype and increased cAMP in striatal projection neurons.
  - Caffeine improves motor symptoms through A2A blockade, which corrects the cAMP excess in indirect-pathway neurons.
  - iScience 2025;29(2):114457, **PMID 41660259** ([PMC12876317](https://pmc.ncbi.nlm.nih.gov/articles/PMC12876317)).
  - This is currently the most faithful model available.
- **Adcy5 knockout (Adcy5^tm1Yish):**
  - Shows striatum-specific loss of AC activity ([MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:2662295)).
  - Models the loss-of-function / recessive situation, not the dominant gain-of-function disease.
  - In a Parkinson's model, knocking down AC5 in dorsal striatum reduced L-DOPA-induced dyskinesia ([PMC6470011](https://pmc.ncbi.nlm.nih.gov/articles/PMC6470011)). This supports AC5 as a therapeutic target.
- **Cell model:** HEK293 cells with the main AC isoforms deleted by CRISPR-Cas9, used to test variant activity (Doyle 2019).
- **Limitations:** no iPSC-derived neuron or zebrafish models were found. Mouse movement phenotypes only partly reproduce the human episodic, sleep-related flares.

---

### Key references
- Chen YZ et al. 2012, Arch Neurol — PMID 22782511
- Chen YZ et al. 2014, Ann Neurol — PMID 24700542
- Chen DH et al. 2015, Neurology — PMID 26537056
- Mencacci NE et al. 2015, Neurology — PMID 26085604
- Carecchio M et al. 2017, Parkinsonism Relat Disord — PMC5549507 (PMID not retrieved)
- Méneret A et al. 2022, Mov Disord — PMID 35384065
- iScience 2025 knock-in mouse study — PMID 41660259
- DBS: PMC7674568; PMID 27052971; PMID 36610259
- GeneReviews NBK263441
- OMIM 606703

**Not retrieved:** PMIDs for Doyle 2019 and Carecchio 2017; gnomAD allele frequencies; ClinVar classification details; Orphanet prevalence.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 21 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 11 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0002435` (1 mention) - the report calls it "Primary:** the nervous system — the striatum"; UBERON calls it **striatum**
- `GO:0045211` (1 mention) - the report calls it "Subcellular:** plasma membrane, specifically the postsynaptic membrane"; GO calls it **postsynaptic membrane**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.