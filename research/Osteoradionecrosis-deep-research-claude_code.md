---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T17:58:27.647878'
end_time: '2026-12-06T18:04:20.282987'
duration_seconds: 352.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Osteoradionecrosis
  mondo_id: MONDO:0043735
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: radiation-induced osteonecrosis; mandibular osteoradionecrosis; ORN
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
  web_search_requests: 7
  num_turns: 21
  total_cost_usd: 1.0905041250000003
  session_id: 37a9ee7b-1601-47ab-a1a1-c36724dfb25a
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - Write
  tool_calls: 65
  retrieval_calls: 57
  assistant_text_blocks: 3
citation_count: 19
reference_validation:
  total_references: 43
  verified: 43
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 14
  quotes_valid: 14
  relevance_assessed: 43
  on_topic: 37
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0043735
    reported_labels:
    - MONDO
    ontology_label: osteoradionecrosis
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Osteoradionecrosis
- **MONDO ID:** MONDO:0043735 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** radiation-induced osteonecrosis; mandibular osteoradionecrosis; ORN
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Osteoradionecrosis** covering all of the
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

Writing in the working dir instead.

Fetching abstracts for the key papers next, then I'll write the report.

# Osteoradionecrosis (MONDO:0043735): research report for a disease knowledge base entry

**How I read the request.** Osteoradionecrosis (ORN) is an acquired complication of radiation treatment. It has **no causal gene**, which matches "causal gene(s): not recorded" in the template. The report focuses on ORN of the jaw (ORNJ) after head and neck radiotherapy, because that is where nearly all of the literature sits. Skull-base, temporal-bone and veterinary ORN are covered briefly.

**Limits on how I gathered sources.** I could not run shell commands, and PubMed article pages returned bot-check screens. I read abstracts through NCBI E-utilities, using a fetch helper. That helper cut quotes to fragments of 125 characters or fewer, so the "direct quotes" below are short verbatim excerpts, not full sentences.

**Ontology IDs.** I list an ontology ID only where I actually retrieved it: MONDO:0043735, MeSH D010025, MedGen 10500, ICD-10-CM M27.2, ICD-11 FB81.5. HPO, GO, CL, UBERON, ChEBI and NCIT terms are given **by label only** and still need mapping to IDs.

---

## 1. Disease information

**What it is.** MONDO defines osteoradionecrosis as "necrosis of bone following radiation injury." It sits under musculoskeletal system disorders (MONDO:0002081), according to a mirror of the MONDO record ([SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0043735/)).

- **Usual site:** the mandible, after radiotherapy for head and neck cancer.
- **Other sites:** the maxilla, skull base and temporal bone ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/24792-osteoradionecrosis); PMID 36705558; PMID 24834883).
- **Consensus definition:** an international modified-Delphi group (ORAL Consortium) published a consensus definition, classification criteria and minimum data elements for ORNJ. It noted that existing classification systems "showed high rates of inability to classify (up to 76%)" and set out "Ten consensus statements and 9 minimum data elements" (Moreno AC et al., *Int J Radiat Oncol Biol Phys* 2025, PMID 39826846).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0043735 | SAIL mirror (above) |
| MeSH | D010025 (Osteoradionecrosis) | cross-reference in the MONDO record |
| MedGen | 10500 | cross-reference in the MONDO record |
| ICD-10-CM | M27.2 (Inflammatory conditions of jaws; "osteoradionecrosis" is an inclusion term). Add a radiation external-cause code. Drug-induced osteonecrosis of the jaw is coded separately (M87.180). | [AAPC](https://www.aapc.com/codes/icd-10-codes/M27.2), [icdlist](https://icdlist.com/icd-10/M272). These are third-party coding sites; check against the official CMS tabular list. |
| ICD-11 | FB81.5 "Osteonecrosis due to ionizing radiation" | [CISMeF](https://www.cismef.org/page/detail/en/ICD11_SC_2043942865) |
| OMIM / Orphanet | None; this is not a genetic or rare-disease entry | — |

**Synonyms.** Radiation necrosis of bone, radiation-induced osteonecrosis, mandibular ORN (mORN), osteoradionecrosis of the jaw (ORNJ), skull-base ORN, and temporal-bone ORN.

**Evidence base.** All of the information comes from aggregated disease-level literature: cohorts, systematic reviews, randomized trials and guidelines. None comes from individual EHR records.

---

## 2. Etiology

### Cause

The cause is **ionizing radiation to bone**. In practice this is head and neck radiotherapy, often followed by a second hit to the bone, such as a dental extraction or other surgery.

Marx's classic model framed ORN as a sequence of "(1) radiation, (2) hypoxic-hypocellular-hypovascular tissue, (3) tissue breakdown, and (4) chronic non-healing wound." In that model, "microorganisms play only a contaminant role" (Marx RE, *J Oral Maxillofac Surg* 1983, PMID 6572704). The newer fibroatrophic model is described in Section 6 (PMID 15542158).

### Risk factors

**Treatment and dose (human cohorts)**

- **Radiation dose and volume:**
  - T1–T2 oropharynx cancer, 402 patients: ORN in "30 patients (7.5%)." The mandibular V50 showed the clearest difference between cases and controls. The authors wrote: "Minimizing the percent mandibular volume exposed to 50 Gy may reduce ORN risk" (Tsai CJ, *IJROBP* 2013, PMID 22795804).
  - Danish cohort, 1,224 patients: mean mandibular dose HR 1.04 per Gy (CI 1.01–1.07) (Aarup-Kristensen S, *Acta Oncol* 2019, PMID 31364903).
  - At the level of mandible sub-regions: "OR = 1.05 per Gy" (Sijtsema ND, *Radiother Oncol* 2023, PMID 37315578).
- **Hyperfractionation:** "shows elevated risk of developing osteoradionecrosis" (Nabil S & Samman N, systematic review of 5,742 patients, 2012, PMID 22669065).
- **Dental extraction or mandibular surgery:**
  - Multivariable HR 2.09 (CI 1.1–3.98) (PMID 31364903).
  - Extraction on the same side as the bone region: OR 2.81 (PMID 37315578).
  - ORN after extraction in irradiated patients overall: "7%." The highest-risk setting is mandibular extraction after more than 60 Gy (Nabil & Samman 2011, PMID 21115324).
  - In an IMRT meta-analysis, extractions were linked to 53.6% of ORN cases. Extracting teeth before rather than after IMRT has "not been proven to reduce the incidence of ORN" (Balermpas P et al., 2022; [Strahlenther Onkol](https://link.springer.com/article/10.1007/s00066-021-01896-w)).
- **Tumor site:** oral cavity and oropharynx tumors carry the most risk. Pooled ORN incidence in oral cavity cancer treated with IMRT was 8% (95% CI 6–11%) (de Almeida-Silva et al.; [UB repository](https://diposit.ub.edu/dspace/handle/2445/192291)).
- **Treatment technique:** IMRT carries lower risk than 3D-CRT, with ORN below 10% (Céspedes-Ajún et al. 2022; [PMC9648642](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648642/)).

**Lifestyle and host factors**

- **Smoking at the start of radiotherapy:** OR 3.37 (CI 1.29–8.78) (PMID 37315578). In the Danish cohort, smoking was significant on univariable analysis (HR 1.69) but not after multivariable adjustment (PMID 31364903).

**Genetic susceptibility (weak, exploratory evidence)**

- **TGFB1:** in a systematic review, "SNPs of TGFβ1 were associated with osteoradionecrosis (OR, 4.2)" (Ghazali N, *Oral Oncol* 2012, PMID 22939215).
- **GSTP1 rs1695:** "more frequent in the patients with ORN (p = .02)." Levels of 8-oxo-dG, an oxidative DNA-damage marker, also differed between patient groups (Danielsson D, *Head Neck* 2016, PMID 25352150).
- **TP53 codon 72:** the "Pro allele of TP53 72 was associated with a higher risk of G3-4 osteoradionecrosis" (Borchiellini D, *Oral Oncol* 2017, PMID 28351583).
- **First GWAS:** "the first genome wide association study in HNC using ORN as the endpoint." It included 52 cases and 89 controls and produced an 18-SNP model with 92% accuracy (Brooker RC, *Radiother Oncol* 2021, PMID 34757119). This is a small study without independent replication.

### Protective factors

- **Lower dose to the mandible:** IMRT, sparing of the mandible, and possibly proton therapy (see Section 13).
- **Dental assessment and treatment before radiotherapy.**
- **Not smoking.**
- **No protective gene variants have been identified.**

### Gene–environment interaction

The candidate genes (TGFB1, GSTP1, TP53, the DNA-repair genes ERCC1/ERCC5) suggest that inherited differences in fibrotic signaling, oxidative-stress handling and DNA-damage response change how bone and soft tissue respond to a given radiation dose (PMIDs 22939215, 25352150, 28351583). Formal gene × dose interaction analyses were not found.

---

## 3. Phenotypes

Frequencies are rarely reported. Where no figure is given below, the feature is described qualitatively in reviews (PMID 29360644; [Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/24792-osteoradionecrosis)).

| Phenotype (suggested HPO label) | Type | Notes |
|---|---|---|
| Exposed, devitalized bone in the mouth (bone necrosis / avascular necrosis) | sign | Defining feature. ClinRad staging uses "presence/absence of exposed bone/fistula" (PMID 38691822). |
| Jaw pain | symptom | Pain was a major problem in 63% of 109 ORN patients (Chieng 2021, PMID 34325946). |
| Swelling | sign | Reported in reviews ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/24792-osteoradionecrosis)). |
| Orocutaneous or intraoral fistula | sign | Part of ClinRad and Notani grading (PMIDs 38691822, 12599284). |
| Pathologic fracture of the mandible | sign | Late or severe disease (Notani grade III; PMID 12599284). |
| Osteomyelitis / secondary infection | sign | Multiple species in the bacterial flora (PMID 21523230). Actinomyces is reported (PMIDs 6348637, 16360417). |
| Bone sequestrum | sign / imaging | Imaging description ([Radiopaedia rID 19023](https://doi.org/10.53347/rID-19023)). |
| Trismus, dysphagia, halitosis, numbness | symptom | Usually listed in reviews. I did not retrieve a study that quantifies them. |

**Typical course of symptoms**
- **Onset:** adults, months to years after radiotherapy. Median time to onset was 8 months (PMID 22795804) and 10.9 months (PMID 31364903). Reviews give a median latency of "1 to 2 years or less" (PMID 29360644).
- **Severity:** ranges from small asymptomatic exposed bone to fracture.
- **Progression:** often gets worse over time. Of 109 patients, the estimated proportion free of progression after diagnosis was 89% at 24 months and 73% at 60 months (PMID 34325946).

**Quality-of-life impact.** Among 109 patients, "50%" of those whose disease progressed rated their overall quality of life as less than good (PMID 34325946). Reconstructive surgery has been followed prospectively with QOL measures (PMIDs 30721560, 38927961, 39356696).

---

## 4. Genetic and molecular information

- **Causal genes, pathogenic variants (ClinVar/ACMG), chromosomal abnormalities:** none apply; this is a non-genetic disease.
- **Susceptibility and modifier candidates:** TGFB1, GSTP1 (rs1695), TP53 (codon 72 Pro allele), ERCC1/ERCC5, MDM2, and the GWAS 18-SNP model (PMIDs 22939215, 25352150, 28351583, 34757119). All are germline variants. None has been replicated well enough for clinical use.
- **Epigenetics:** no human ORN-specific methylation or chromatin data were found.

---

## 5. Environmental information

- **Radiation:**
  - External-beam photon radiotherapy, mostly 66–70 Gy for head and neck cancer (PMID 31364903).
  - Proton therapy: 10.6% ORN, with 5-year ORN of 11.5% in 122 adults (Singh A, *JAMA Otolaryngol* 2023, PMID 36547968).
  - Children treated with protons: 1.7% (2 of 117) (PMID 39674326).
  - Carbon-ion therapy: case series reported (PMID 34147522).
- **Lifestyle:** smoking (PMID 37315578). I did not retrieve primary data on alcohol.
- **Bacteria:** these are secondary contaminants or colonizers, not causes. 16S rRNA sequencing of 8 ORN specimens found "59 predominant species... 27% of which have not been cultivated," including *Fusobacterium nucleatum* and *Prevotella* species (Aas JA, *J Oral Microbiol* 2010, PMID 21523230). Actinomyces is also reported (*A. israelii*; PMIDs 6348637, 16360417).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Ionizing radiation hits bone, vessels and soft tissue.** This **leads to** reactive oxygen species and DNA damage in osteocytes, osteoblasts, endothelial cells and fibroblasts. This step is demonstrated in radiobiology; for ORN specifically, there is indirect human evidence from the 8-oxo-dG difference (PMID 25352150).
2. **Endothelial injury** **leads to** small-vessel thrombosis and loss of blood vessels. In Marx's model this produces "hypoxic-hypocellular-hypovascular tissue" (PMID 6572704).
3. **Branch A, classic hypoxia model (Marx).** Low oxygen and loss of cells **results in** tissue breakdown and a "chronic non-healing wound" (PMID 6572704). This rationale drove hyperbaric oxygen (HBO) treatment.
4. **Branch B, fibroatrophic model (Delanian & Lefaix).** Long-lasting oxidative stress and inflammation, with TGF-β signaling, activate myofibroblasts. This **leads to** fibrosis moving through "three successive clinical and histopathological phases": prefibrotic, organized, then late fibroatrophic (PMID 15542158). Bone turnover is disturbed, and osteoblasts and osteocytes are lost. The link to TGF-β is **inferred** from the TGFB1 SNP association and the fibrosis biology (PMID 22939215).
5. **A second hit** (tooth extraction, surgery, denture trauma) on this weakened bone **leads to** a wound that cannot heal and exposed bone (PMIDs 31364903, 21115324). Some cases arise spontaneously.
6. **Exposed dead bone is colonized by bacteria from the mouth** (PMID 21523230). This **results in** secondary osteomyelitis, sequestrum formation and fistulas.
7. **Necrosis continues to spread** and **results in** pathologic fracture, orocutaneous fistula and loss of function (PMID 12599284).

### Pathway, cellular and omics detail

**Pathways and processes**
- Pathways: TGF-β signaling, oxidative-stress and antioxidant response, and DNA damage response through p53 and nucleotide excision repair (inferred from the candidate genes).
- **Suggested GO labels:** response to ionizing radiation; response to oxidative stress; transforming growth factor beta receptor signaling pathway; angiogenesis; ossification; bone resorption; fibroblast proliferation; DNA repair.

**Cells**
- **Suggested CL labels:** osteocyte; osteoblast; osteoclast; endothelial cell; fibroblast; myofibroblast cell; macrophage.

**Molecular profiling**
- No human transcriptomic, proteomic, metabolomic, single-cell or spatial studies of ORN were retrieved. A PubMed title search for transcriptomic and histology terms returned no records.
- Rat-model studies on bone metabolism exist (PMID 39022252).

---

## 7. Anatomical structures affected

| Level | Details |
|---|---|
| **Organ** | Mandible (main site). Other sites: maxilla, skull base in nasopharyngeal carcinoma (PMID 36705558), and temporal bone (PMID 24834883). The spine is also mentioned ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/24792-osteoradionecrosis)). Systems: musculoskeletal and digestive (oral cavity). |
| **Sub-site** | Posterior mandible on the same side as the tumor, within the radiation field (PMID 36547968). |
| **Tissue** | Bone tissue (cortical and cancellous), bone marrow, oral mucosa, periosteum. |
| **Subcellular** | Nucleus (DNA damage) and mitochondria (source of ROS). These are inferred and not specific to ORN. |
| **Laterality** | Usually one-sided, matching the high-dose region. |

**Suggested UBERON labels:** mandible; maxilla; temporal bone; body of mandible; oral mucosa.

---

## 8. Temporal development

- **Onset:** adults, delayed and gradual. Median 8–11 months after radiotherapy, with 90% occurring by 37.4 months (PMID 31364903). Onset can be much later; late-onset ORN after high-dose radiation needed segmental resection (PMID 12599284).
- **Staging systems:**
  - Notani (grade I–III, by extent of bone involvement and fracture/fistula) (PMID 12599284).
  - **ClinRad** (2024): based on "vertical extent of bone necrosis and presence/absence of exposed bone/fistula." It identified serious ORN in 5.7% of patients and "statistically outperformed existing systems" (Watson EE, *JCO* 2024, PMID 38691822).
  - Agreement between raters using ClinRad was low (median Fleiss κ 0.05–0.22 by stage) ([ClinRad search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC11838654)). In a related study, pairing CT with panoramic radiograph (OPG) imaging improved diagnostic accuracy (AUC 0.79–0.98) (PMID 40320174).
- **Course:** chronic and usually progressive. Spontaneous healing is uncommon; I did not retrieve figures for spontaneous healing.
- **Critical window:** risk is highest in the first 1–3 years after radiotherapy, and dental surgery in irradiated bone is the key vulnerable moment.

---

## 9. Inheritance and population

- **Inheritance:** not inherited. Penetrance, anticipation, mosaicism, founder effects and carrier frequency do not apply.
- **Incidence among people treated with head and neck radiotherapy:**

| Setting | Incidence | Source |
|---|---|---|
| All head and neck radiotherapy, pooled, older series | about 2% | PMID 22669065 |
| Consecutive head and neck cancer patients (n = 2,732) | 8% (219 patients) | PMID 38691822 |
| Danish cohort, mostly IMRT (n = 1,224) | 4.6% | PMID 31364903 |
| Oropharynx cancer (n = 402) | 7.5% | PMID 22795804 |
| Range quoted in reviews | 5–10% | PMID 29360644 |
| Patient-education figure | 4–8% | [Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/24792-osteoradionecrosis) |

- **Population prevalence:** no figures per 100,000 were found. ORN depends on how many people receive radiotherapy.
- **Demographics:**
  - Older adults, reflecting the head and neck cancer population (mean age 63 in PMID 36547968).
  - Men predominate, reflecting head and neck cancer (63.1% men in PMID 36547968).
  - Skull-base ORN clusters where nasopharyngeal carcinoma is common (PMID 36705558); I did not retrieve figures.

---

## 10. Diagnostics

- **Clinical diagnosis:** exposed bone or fistula, or imaging evidence of bone necrosis, in a previously irradiated field, with tumor recurrence excluded. ClinRad and the ORAL-Consortium criteria apply (PMIDs 38691822, 39826846).
- **Imaging:** panoramic radiograph (OPG) and CT, ideally used together (PMID 40320174). CT findings for temporal-bone ORN have been described (PMID 24834883). MRI and bone scintigraphy are mentioned in the literature (PMID 11030400 covers scintigraphy of grafts). Imaging overview: [Radiopaedia](https://doi.org/10.53347/rID-19023).
- **Biopsy and histopathology:** used to rule out recurrent cancer. Specimens show necrotic bone with empty osteocyte spaces (lacunae), fibrosis and bacterial colonization (PMIDs 21523230, 16157248).
- **Laboratory tests and biomarkers:** none validated. 8-oxo-dG is investigational (PMID 25352150).
- **Genetic testing:** not indicated. A SNP-based risk model is research-only (PMID 34757119).
- **Differential diagnosis:**
  - Recurrent or second primary tumor (biopsy).
  - Medication-related osteonecrosis of the jaw: history of antiresorptive or antiangiogenic drugs, coded M87.180.
  - Osteomyelitis without radiation.
  - Soft-tissue necrosis without bone involvement.
- **Screening:** regular dental and oral exams for people who have had radiotherapy. There is no population screening.

---

## 11. Outcome and prognosis

- **Mortality:** ORN itself is rarely fatal. Survival figures in cohorts reflect the underlying cancer (3-year death rate 21.5% in PMID 36547968).
- **Progression:** see Section 3 (73% free of progression at 5 years; PMID 34325946).
- **Results by treatment:**
  - Initial cure rates: conservative management 39.7%, marginal mandibulectomy 50%, segmental mandibulectomy 86.7% (Notani 2003, PMID 12599284).
  - Free-flap reconstruction: total flap failure 3.1% (95% CI 1.3–5.4%), from a meta-analysis of 1,344 flaps (Kostares 2024, PMID 38750124).
- **Complications:** fracture, fistula, infection, failure of flap bone to unite, need for a second free flap (PMID 37334393), chronic pain, and nutritional problems.
- **Prognostic factors:** higher stage, mandibular fracture, and dose. A risk model separated high-risk from low-risk patients (12.7% vs 3.1%, AUC 0.71) (PMID 38691822). Severe complications after reconstruction have been modeled (PMID 24176184).

---

## 12. Treatment

**Current guideline.** The ISOO–MASCC–ASCO guideline (Peterson DE, *JCO* 2024, PMID 38691821) was based on 80 included publications. It concludes: "The use of hyperbaric oxygen in prevention and management of ORN remains largely unjustified." Guidance on putting it into practice: PMID 40071438.

| Intervention (suggested NCIT label) | Evidence |
|---|---|
| **Pentoxifylline + tocopherol ± clodronate (PENTOCLO)** | Phase II trial in refractory mandibular ORN: "All patients experienced complete recovery in a median of 9 months." The authors concluded that "Long-term PENTOCLO treatment is effective, safe, and curative" (Delanian 2011, PMID 20638190). Earlier reports: PMIDs 12036843, 15641107. Systematic and scoping reviews: PMIDs 30205911, 36641743, 34695271. Its stated mechanism is reversal of the fibroatrophic process through an antioxidant pathway (PMID 15542158). |
| **Hyperbaric oxygen therapy** | Not supported by the guideline (PMID 38691821); see also HOPON under Section 13. |
| **Antibiotics, irrigation, local wound care, conservative removal of loose dead bone** | Conservative care; initial cure rate 39.7% (PMID 12599284). |
| **Surgery:** marginal or segmental mandibulectomy, reconstruction with a vascularized free flap (e.g., fibula) | The definitive option for advanced disease (PMIDs 12599284, 38750124, 34918862). Skull-base ORN is managed endoscopically and with vascularized flaps (PMIDs 33131216, 42988578). |
| **Teriparatide** | Case reports only (2 patients) (PMID 29249017). |
| **Mesenchymal stem/stromal cells, exosomes** | Preclinical only (swine, rat) (PMIDs 22469112, 29140591, 34899907). |
| **Supportive care** | Pain control, nutrition, trismus therapy. No ORN-specific trials were retrieved. |

- **Gene therapy, RNA therapies, immunotherapy, pharmacogenomics:** none apply.
- **Clinical trials:** I could not search ClinicalTrials.gov in this session, so no NCT numbers are listed. For HOPON, the registry entry is ISRCTN39634732 ([ISRCTN](https://www.isrctn.com/pdf/ISRCTN39634732)) and the EU trial number is 2007-006225-27 ([EU CTR](https://www.clinicaltrialsregister.eu/ctr-search/trial/2007-006225-27/results)).

---

## 13. Prevention

**Primary prevention**
- **Lower dose to the mandible:** IMRT instead of 3D-CRT ([PMC9648642](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648642/)), and limiting the mandibular volume receiving 50 Gy or more (PMID 22795804). Review: "limiting the RT dose and volume of mandible irradiated" (PMID 29360644).
- **Dental assessment and treatment before radiotherapy.** The benefit of extracting teeth before radiotherapy is unproven (Balermpas 2022).
- **Stopping smoking** (PMID 37315578).

**Preventive treatments**
- **HBO around extractions:** the HOPON randomized trial found ORN in 6.4% of the HBO group versus 5.7% of controls at 6 months. The authors wrote that "The low incidence of ORN makes recommending HBO for dental extractions or implant placement" unjustified (Shaw RJ, *IJROBP* 2019, PMID 30851351; [DDRC PDF](https://www.ddrc.org/wp-content/uploads/2024/04/2019-Shaw-HOPON-rct.pdf)).
- **Cochrane review:** 4 randomized trials, 342 adults, all at high risk of bias. Evidence on HBO, platelet-rich plasma and other preventive measures is "uncertain" (El-Rabbany 2019, PMID 31745986).
- **Earlier pooled data:** after extraction in irradiated patients, ORN occurred in 7% overall versus 4% with preventive HBO, but that evidence was described as weak (PMID 21115324).

**Risk stratification and other prevention levels**
- Risk stratification: dose-based models and ClinRad-linked risk models (PMIDs 37315578, 38691822).
- Secondary prevention: regular dental and oral follow-up to catch early exposed bone.
- Tertiary prevention: PENTOCLO and staged surgery to prevent fracture or fistula.
- Not applicable: vaccines, genetic counseling.

---

## 14. Other species

- **Dogs** (*Canis lupus familiaris*): a case series of 13 dogs with jaw osteonecrosis in previously irradiated fields (1989–2014). Onset was 2–44 months after radiotherapy, and 3 cases followed dental extractions. The authors called it "a rare, but potentially fatal complication." Cited incidence after megavoltage radiotherapy for oral tumors is 6.4–7.6% (Frontiers Vet Sci 2015, PMID 26664934; [PMC4672169](https://pmc.ncbi.nlm.nih.gov/articles/PMC4672169)).
- **Comparison with humans:** the same triggers (radiation plus extraction) and similar progression.
- **Not applicable:** no OMIA entry, no breed predisposition, not zoonotic. NCBI Taxon IDs were not retrieved.

---

## 15. Model organisms

All models are induced (radiation, usually combined with tooth extraction). There are no genetic models.

| Model | Protocol | Findings | PMID |
|---|---|---|---|
| Rat (inbred Lewis) | 4 MV X-rays at 20–40 Gy plus molar extraction, with longitudinal µCT | "25 Gy as the minimum irradiation dose combined with the median molar extraction" to produce bone necrosis that does not regenerate | 34782666 |
| Rat | 35 Gy | Pentoxifylline + tocopherol "appears to promote angiogenesis and osteogenesis" | 32527622 |
| Rat (Sprague Dawley) | ORN model | Mechanism of bone metabolism | 39022252 |
| Rat | ORN model | Stem cells (bone marrow, tonsil-derived, dental pulp vesicles), BMP-2, IGF-1, propolis | 26220883, 29140591, 41550196, 42403027, 37909529 |
| Swine | Single 25 Gy dose plus extraction | Autologous bone-marrow MSCs "may be a promising therapeutic approach" | 22469112 |
| Other animal | Radiogenic bone damage | Early model | 20719407 |

**How well the models match human disease.** They reproduce the radiation-plus-extraction trigger, exposed necrotic bone and impaired healing. They do not reproduce fractionated radiotherapy at 66–70 Gy, the long latency, the coexisting cancer and chemotherapy, or smoking. No zebrafish, fly or worm models, and no MGI/IMPC genetic models, were found.

---

## Gaps in the evidence

- No GWAS Catalog, ClinVar or omics datasets are specific to ORN.
- Genetic associations come from small studies that have not been replicated.
- HPO, GO, CL, UBERON, ChEBI and NCIT terms are listed by label and still need ID mapping.
- I could not search ClinicalTrials.gov in this session.
- Two abstracts (PMIDs 36705558 and 38711314) were not available through E-utilities, so they are cited only for their subject matter.
- The Cochrane abstract (PMID 31745986) prints an HBO risk-ratio confidence interval that does not contain the risk ratio itself, so I left out that figure.

**Other sources used:** [Wikipedia – Osteoradionecrosis](https://en.wikipedia.org/wiki/Osteoradionecrosis), [Frontiers mini-review](https://www.frontiersin.org/articles/10.3389/froh.2022.980786/full), [PMC9366306](https://pmc.ncbi.nlm.nih.gov/articles/PMC9366306), [ASCO Post on ClinRad](https://ascopost.com/articles/2024/05-may/head-and-neck-cancer-osteoradionecrosis-of-the-jaw-classification-system/), [HOPON protocol PMC5761154](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5761154/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 43 |
| On topic | 37 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0043735` (5 mentions) - the report calls it "MONDO"; MONDO calls it **osteoradionecrosis**