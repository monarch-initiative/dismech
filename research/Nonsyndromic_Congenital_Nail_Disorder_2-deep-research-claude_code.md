---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:02:19.597718'
end_time: '2026-12-18T20:05:17.770935'
duration_seconds: 178.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Congenital Nail Disorder 2
  mondo_id: MONDO:0007867
  category: Genetic
  causal_genes: not recorded
  omim_id: OMIM:149300
  synonyms: nonsyndromic congenital nail disorder type 2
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
  web_search_requests: 3
  num_turns: 9
  total_cost_usd: 0.714448355
  session_id: c8b08dc7-9c70-400a-a7d0-7c03f0eb0624
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 23
  retrieval_calls: 21
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 11
  verified: 10
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.091
  relevance_assessed: 10
  on_topic: 4
  unresolved_references:
  - PMID:24537201
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 15
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 9
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0001598
    reported_labels:
    - Concave nail
    - Involvement of all 20 nails in some families
    ontology_label: Concave nail
  not_configured: 2
  not_configured_terms:
  - OMIM:149300
  - DOID:0080080
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Congenital Nail Disorder 2
- **MONDO ID:** MONDO:0007867 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:149300
- **Synonyms:** nonsyndromic congenital nail disorder type 2
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Congenital Nail Disorder 2** covering all of the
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

I'm still collecting sources for the hereditary koilonychia (NDNC2, OMIM 149300) report. Next I'm getting abstracts and PMIDs for the key reviews and family reports.

# Nonsyndromic Congenital Nail Disorder 2 (NDNC2; hereditary/congenital koilonychia): research report

**How I read the request:** The identifiers given are MONDO:0007867 and OMIM:149300. Both resolve to *nonsyndromic congenital nail disorder 2*, which is hereditary (familial, congenital) koilonychia, also called "spoon nails." **No causal gene has been identified.** OMIM lists the entry as a phenotype whose molecular basis is unknown, with autosomal dominant inheritance ([search summary of OMIM/MedGen/DO records](https://www.cismef.org/page/detail/en/MIM_PH_149300)). This disease is easy to confuse with NDNC3, which is caused by *PLCD1* (OMIM 151600, leukonychia). That gene is **not** the cause of NDNC2.

**Limits of what I could retrieve:** Several primary sources failed to load: the PubMed abstract pages and the StatPearls chapter both returned CAPTCHA pages, and the Orphanet/PhenoDis server refused the connection. My tools also did not return verbatim abstract text, so most literature claims below are paraphrased. The published evidence for this disease is almost entirely pedigree case reports from 1950–2010. Where the template asks for something that does not exist for NDNC2 (genes, variants, models, trials), I say so.

---

## 1. Disease information

- **Overview:** An isolated, inherited nail dystrophy. The nails are abnormally thin and concave from side to side, with the edges turned up into a spoon shape. One or several fingernails and/or toenails can be involved, and nothing else in the body is abnormal. The Disease Ontology definition, as retrieved from [MGI](https://www.informatics.jax.org/disease/OMIM:149300), reads: *"A nonsyndromic congenital nail disorder that is characterized by nails that are abnormally thin and concave from side to side, with turned up edges."*
- **Identifiers:**
  - MONDO:0007867 (nonsyndromic congenital nail disorder 2)
  - OMIM:149300
  - DOID:0080080 ([MGI](https://www.informatics.jax.org/disease/OMIM:149300))
  - MedGen: UID 75593 is the congenital koilonychia/NDNC2 concept. UID 66369 is the general finding "Koilonychia" (C0221261) ([MedGen](https://ncbi.nlm.nih.gov/medgen/66369)).
  - SNOMED CT 66270006, for the finding koilonychia/spoon nails.
  - ICD-10: a secondary dermatology source lists hereditary koilonychia under L60.83 ([Altmeyer](https://www.altmeyers.org/en/dermatology/hereditary-koilonychia-132428)). I did not verify this against WHO ICD-10. The official ICD-10 code for nail dystrophy is in the L60.x range.
  - Orphanet: I found no dedicated entry. An ORDO search for "koilonychia" returned only conditions in which koilonychia is one feature (Plummer-Vinson syndrome, Orphanet_54028; FLOTCH syndrome, Orphanet_2045).
  - MeSH: I did not retrieve a dedicated heading.
- **Synonyms (from MONDO):** nail disorder, nonsyndromic congenital, 2; nonsyndromic congenital nail disorder type 2; NDNC2; congenital koilonychia; familial koilonychia; hereditary koilonychia.
- **Source type:** Everything known comes from aggregated, disease-level resources (OMIM, MONDO, DO) built on published family pedigrees. No EHR or registry data exist.

## 2. Etiology

- **Cause:** A single-gene (monogenic), autosomal dominant trait whose gene is not known. The founding pedigrees are listed below; the details come from a search summary of these reports ([Cambridge note](https://cambridge.org/core/journals/amg-acta-geneticae-medicae-et-gemellologiae-twin-research/article/note-in-the-genetics-of-koilonychia/1DA30C4B2F0690EEEF7403CB7126CA53); [Scilit, Bumpers & Bishop](https://scilit.com/publications/c1463298a2a1ebcc2970d91cfac878a1)).
  - **Hellier, 1950** (*Br J Dermatol Syph*; PMID 24537201): 14 affected people across 4 generations. The pattern pointed to a dominant gene with high penetrance, variable expressivity, and males and females affected alike.
  - **Schleutermann et al., 1970:** 8 affected people across 5 generations. No abnormality outside the nails was found, and the pattern was consistent with autosomal dominant inheritance.
  - **Bumpers & Bishop, 1980** (*Arch Dermatol* 116(7):845; DOI 10.1001/archderm.1980.01640310115033): 16 affected people across 4 generations, with every fingernail and toenail involved. The trait first appeared in the proband's great-grandfather, whose parents and six siblings were unaffected, which suggests a new (de novo) dominant mutation.
  - **Handa et al. (Wakayama, Japan):** 36 affected people across 5 generations, explained by a single autosomal dominant gene.
  - **Other family reports:**
    - Char, 1971 (PMID 5173282)
    - Almagor & Haim, 1981 (PMID 7250474)
    - Crosby & Petersen, 1989 (PMID 2791642)
    - Gao et al., 2001 (PMID 11454091): a 2-year-old boy, his mother and his maternal grandmother were affected. Snippet from the listing: "…fingernail plates of the boy's mother showed numerous parakeratotic cells…"
    - Prathap & Asokan, 2010 (PMID 21430906)
    - Wesener, 1954 (PMID 13173208)
- **Genetic risk factors:** The only known risk factor is family history, i.e. an affected parent. No susceptibility loci, GWAS signals or modifier genes have been reported, and ClinVar has no variants tied to the disease.
- **Environmental risk factors:** None cause the hereditary form. Many environmental factors do cause *acquired* koilonychia, which makes them important for differential diagnosis rather than etiology. Walker et al. 2016 (PMID 27531645) note that koilonychia *"has multiple aetiologies and may be hereditary, acquired or idiopathic."* Acquired associations include iron deficiency, Plummer-Vinson syndrome, nutritional deficiency, occupational or traumatic causes, psoriasis, lichen planus and onychomycosis.
- **Protective factors and gene–environment interactions:** None reported. Repeated trauma or occupational exposure could plausibly make the nail deformity more pronounced, but this is my inference and has not been documented for NDNC2.

## 3. Phenotypes

| Phenotype | HPO term | Onset | Severity / course | Frequency |
|---|---|---|---|---|
| Spoon-shaped (concave) nails on fingers and/or toes | HP:0001598 (Concave nail); exact synonyms "Koilonychia" and "Spoon-shaped nails" | Congenital or early childhood | Variable in how many nails are involved and how deeply; stable and lifelong | 100% (the defining feature) |
| Thin nail plate | HP:0001816 (Thin nail); HP:0012742 (Thin fingernail); HP:0012746 (Thin toenail) | Congenital | Variable | Common (part of the definition) |
| Involvement of all 20 nails in some families | HP:0001598 | Congenital | — | Pedigree-specific (Bumpers & Bishop 1980) |

- **Variable expressivity** in the number of nails involved and the degree of concavity is documented within families (Hellier 1950).
- **Histology** in one report showed parakeratotic cells in the nail plate (PMID 11454091). This is a finding, not a validated laboratory marker.
- **Keratosis pilaris** occurred together with hereditary koilonychia in one autosomal dominant family (Thai & Sinclair, *J Am Acad Dermatol* 2001). I did not retrieve a PMID for this report. It is unclear whether the keratosis pilaris belongs to NDNC2 or is a separate entity.
- **Quality of life:** No studies exist. The expected impact is cosmetic, plus possible brittleness or difficulty with fine manual tasks. This is not quantified.

## 4. Genetic and molecular information

- **Causal gene:** Not identified. There is no linkage mapping in the retrieved literature and no HGNC gene.
- **Pathogenic variants, ClinVar/ClinGen entries, allele frequencies:** None.
- **Somatic or germline:** Germline, as shown by vertical transmission. One pedigree suggests a de novo germline mutation (Bumpers & Bishop 1980).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.
- **Related nail genes:** Other NDNC entries have known genes, for example *PLCD1* for NDNC3 (OMIM 151600). Koilonychia also appears as one feature in syndromes with known genes, including nail-patella syndrome (*LMX1B*), ectodermal dysplasias and Costello syndrome ([MedGen](https://ncbi.nlm.nih.gov/medgen/66369)). None of these has been shown to cause NDNC2.

## 5. Environmental information

No environmental, lifestyle or infectious cause applies to the hereditary form. Occupational koilonychia (e.g. PMID 884889, "Occupational koilonychia") and iron-deficiency koilonychia are separate acquired conditions and belong in the differential diagnosis (PMID 27531645).

## 6. Mechanism and pathophysiology

**Causal chain.** The mechanism has not been studied in NDNC2. Every step after step 1 is inferred from general nail biology and the reviews on koilonychia.

1. A germline dominant mutation in an unknown gene (demonstrated genetically by pedigrees; gene unknown) **is presumed to lead to** abnormal function of the nail matrix (inferred).
2. Abnormal matrix keratinocyte proliferation or differentiation **is presumed to result in** a thin, abnormally keratinized nail plate. Parakeratotic cells seen in one family support defective keratinization (PMID 11454091; a single observation).
3. A thin nail plate that lacks normal stiffness, possibly together with altered growth geometry between the distal matrix and the nail bed, **leads to** loss or reversal of the normal convex curvature of the nail, which is how the HPO definition describes koilonychia: *"The natural longitudinal (posterodistal) convex arch is not present or is inverted."* (inferred mechanism)
4. The concave plate **results in** the clinical spoon nail, present from birth or infancy and persisting for life.
   - **Branch:** In infants, transient physiologic toenail koilonychia arises from the thin, soft nail itself (PMID 27531645; PMID 38972583). The hereditary form persists, while the physiologic form resolves.

**Checklist categories:**
- **Pathway, protein, metabolic, immune and omics data (including single-cell, spatial and screens):** None exist for NDNC2.
- **Suggested GO term:** GO:0035878 (nail development).
- **Suggested CL terms:** CL:4052064 (nail matrix keratinocyte) and CL:4033056 (onychocyte).

## 7. Anatomical structures affected

- **Organ and system:** Nails only, part of the integumentary system. No other organs are involved; Schleutermann et al. 1970 found no abnormality outside the nails.
- **UBERON terms:**
  - UBERON:0001705 (nail)
  - UBERON:0008198 (nail plate)
  - UBERON:0002283 (nail matrix)
  - UBERON:0009565 (nail of manual digit)
  - UBERON:0009567 (nail of pedal digit)
- **Cell types:** Nail matrix keratinocytes and onychocytes (CL terms in section 6).
- **Subcellular level:** Not studied. Keratinization involves keratin intermediate filaments, but this has not been tested in NDNC2.
- **Laterality:** Bilateral and typically symmetric, often involving all 20 nails (Bumpers & Bishop 1980). Some families have only a subset of nails involved.

## 8. Temporal development

- **Onset:** Congenital or in early infancy.
- **Course:** Stable and lifelong. There are no disease stages, no progression and no spontaneous remission, which separates it from transient physiologic infant koilonychia.
- **Critical periods:** None defined. Investigation for acquired causes (e.g. iron studies) is mainly relevant when onset is late or there is no family history.

## 9. Inheritance and population

- **Inheritance:** Autosomal dominant (OMIM 149300). An affected parent has a 50% chance of passing it to each child.
- **Penetrance:** High, judged from the pedigrees (Hellier 1950).
- **Expressivity:** Variable.
- **Anticipation and mosaicism:** None reported.
- **De novo cases:** Suggested by one pedigree (Bumpers & Bishop 1980).
- **Consanguinity:** Not relevant for a dominant trait.
- **Founder effects and carrier frequency:** Not applicable or unknown.
- **Prevalence and incidence:** Unknown, since there are no epidemiological data. The condition is rare, with roughly 26 PubMed records on hereditary or familial koilonychia.
- **Populations reported:** Families from Britain, the USA, Japan, Israel, China and India.
- **Sex ratio:** Males and females are affected equally.

## 10. Diagnostics

- **Clinical diagnosis:** Lifelong spoon nails, no other findings, and a vertically transmitted family history.
- **Laboratory tests:** Their main use is to exclude acquired causes: complete blood count, ferritin and iron studies for iron deficiency and Plummer-Vinson syndrome, and fungal microscopy and culture for onychomycosis. Walker et al. 2016 propose an algorithm for evaluating koilonychia (PMID 27531645).
- **Biopsy:** Not routine. Parakeratosis was reported in one family (PMID 11454091).
- **Genetic testing:** No single-gene test exists. Exome or genome sequencing in families could be used for research to find the gene. Nail and ectodermal dysplasia gene panels can help rule out syndromic causes.
- **Chromosomal microarray, karyotype, FISH, mtDNA, repeat-expansion testing and omics-based diagnostics:** Not indicated.
- **Differential diagnosis:**
  - Physiologic infant toenail koilonychia, which is transient (PMID 38972583)
  - Iron-deficiency or Plummer-Vinson koilonychia (Orphanet_54028)
  - Occupational or traumatic koilonychia
  - Koilonychia secondary to psoriasis, lichen planus or onychomycosis
  - Syndromic causes: nail-patella syndrome, ectodermal dysplasias, trichothiodystrophy, Costello syndrome ([MedGen](https://ncbi.nlm.nih.gov/medgen/66369))
  - Other NDNCs, such as NDNC3 leukonychia
- **Screening:** None. Examining relatives at risk is enough.

## 11. Outcome and prognosis

- **Survival:** Normal life expectancy and no mortality from the disease, since it is an isolated nail trait.
- **Morbidity:** Mainly cosmetic. The thin nails may break or split. No quality-of-life studies exist.
- **Complications:** None documented. Secondary nail trauma is plausible but has not been reported.
- **Recovery:** The trait persists for life. No prognostic biomarkers exist.

## 12. Treatment

- **Disease-specific treatment:** None. Management is reassurance and nail protection.
- **Supportive measures** (general practice for nail dystrophy; no NDNC2-specific evidence): keep nails short, avoid trauma and harsh chemicals, use cosmetic camouflage, and treat any secondary infection.
- **Treat acquired causes when present:** e.g. iron replacement for iron-deficiency koilonychia (PMID 27531645). Iron replacement does not help hereditary NDNC2.
- **Gene, cell, RNA, targeted or immune therapies; clinical trials; pharmacogenomics:** None.
- **NCIT terms:** I did not look these up, so I give none.

## 13. Prevention

- **Primary prevention:** Not applicable.
- **Genetic counseling:** 50% recurrence risk for each child of an affected person. Because the condition is benign, prenatal or preimplantation testing is neither available (no known gene) nor usually justified.
- **Secondary and tertiary prevention:** Exclude acquired causes and protect the nails.
- **Vaccination, public health or environmental measures:** Not applicable.

## 14. Other species

No naturally occurring counterpart has been reported. With no known gene, orthologues cannot be named. I did not search OMIA and found no OMIA entry in passing.

## 15. Model organisms

The MGI disease page for OMIM:149300 / DOID:0080080 lists **0 mouse models and 0 associated mouse genes** ([MGI](https://www.informatics.jax.org/disease/OMIM:149300)). No zebrafish, Drosophila, cell-line or organoid models exist. Models could only be built after the gene is identified.

---

## Key evidence items

| PMID | Citation | Evidence type | Support |
|---|---|---|---|
| 24537201 | Hellier FF. *Br J Dermatol Syph* 1950, "Hereditary koilonychia" | Human pedigree | AD inheritance; 14 affected across 4 generations; high penetrance; variable expressivity |
| 5173282 | Char F. *Birth Defects Orig Artic Ser* 1971 | Human case report | Hereditary koilonychia |
| 7250474 | Almagor G, Haim S. *Dermatologica* 1981 | Human case report | Familial koilonychia |
| 2791642 | Crosby DL, Petersen MJ. *Cutis* 1989 | Human case report | Familial koilonychia |
| 11454091 | Gao XH et al. *Int J Dermatol* 2001;40:290–1 | Human, 3 generations | Parakeratotic cells in the nail plate |
| 21430906 | Prathap P, Asokan N. *Indian J Dermatol* 2010 | Human case report | Familial koilonychia |
| 13173208 | Wesener G. *Dermatol Wochenschr* 1954 | Human case report | Familial koilonychia |
| 27531645 | Walker J, Baran R, Vélez N, Jellinek N. *JEADV* 2016;30:1985–91 | Review | "may be hereditary, acquired or idiopathic"; differential diagnosis; algorithm |
| 38972583 | Bernal Masferrer L et al. *Actas Dermosifiliogr* 2024;115:T773–80 | Review | Physiologic koilonychia in neonates; hereditary nail disease |
| 42896635 | Ricardo JW et al. *J Am Acad Dermatol* 2026 | CME review | Pediatric congenital and hereditary nail disorders |
| — (no PMID retrieved) | Bumpers & Bishop, *Arch Dermatol* 1980;116:845 | Human pedigree | 16 affected across 4 generations, all 20 nails; probable de novo origin |

### Sources
- [MGI – OMIM:149300 / DOID:0080080](https://www.informatics.jax.org/disease/OMIM:149300)
- [MedGen – Koilonychia](https://ncbi.nlm.nih.gov/medgen/66369)
- [CISMeF – Nail disorder, nonsyndromic congenital, 2](https://www.cismef.org/page/detail/en/MIM_PH_149300)
- [Disease Ontology DOID:0080080](https://disease-ontology.org/term/DOID:0080080/owl)
- [Altmeyer – Hereditary koilonychia](https://www.altmeyers.org/en/dermatology/hereditary-koilonychia-132428)
- [Note in the genetics of koilonychia (Cambridge)](https://cambridge.org/core/journals/amg-acta-geneticae-medicae-et-gemellologiae-twin-research/article/note-in-the-genetics-of-koilonychia/1DA30C4B2F0690EEEF7403CB7126CA53)
- [Scilit – Familial Koilonychia (Bumpers & Bishop 1980)](https://scilit.com/publications/c1463298a2a1ebcc2970d91cfac878a1)
- [PubMed 11454091](https://pubmed.ncbi.nlm.nih.gov/11454091/)
- [PubMed 884889 – Occupational koilonychia](https://pubmed.ncbi.nlm.nih.gov/884889/)
- [Thai & Sinclair 2001 (Ovid)](https://www.ovid.com/journals/jaade/pdf/00004725-200110000-00028~keratosis-pilaris-and-hereditary-koilonychia-without)
- Ontology lookups (MONDO, HP, UBERON, CL, GO, ORDO) via [EBI OLS4](https://www.ebi.ac.uk/ols4/); literature metadata via [Europe PMC](https://europepmc.org/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:24537201` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 15 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 10 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001598` (2 mentions) - the report calls it "Concave nail", "Involvement of all 20 nails in some families"; HP calls it **Concave nail**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001598` - called "Concave nail", "Involvement of all 20 nails in some families"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:149300` (9 mentions)
- `DOID:0080080` (6 mentions)