---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-07T03:32:14.541094'
end_time: '2026-12-07T03:38:21.249258'
duration_seconds: 366.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: HNF1A-Related Hepatic Adenomatosis
  mondo_id: MONDO:0007718
  category: Complex
  causal_genes: HNF1A
  omim_id: OMIM:142330
  synonyms: hepatic adenoma, somatic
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
  num_turns: 14
  total_cost_usd: 0.9266101600000001
  session_id: ba94eb25-a2d4-42cc-b5da-d188a7208700
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 49
  retrieval_calls: 46
  assistant_text_blocks: 3
citation_count: 8
reference_validation:
  total_references: 28
  verified: 28
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 12
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:39408812
  relevance_assessed: 28
  on_topic: 14
  needs_review: true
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
  - term_id: MONDO:0007718
    reported_labels:
    - MONDO
    ontology_label: hepatic adenomas, familial
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HNF1A-Related Hepatic Adenomatosis
- **MONDO ID:** MONDO:0007718 (if available)
- **Causal gene(s):** HNF1A
- **OMIM:** OMIM:142330
- **Synonyms:** hepatic adenoma, somatic
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HNF1A-Related Hepatic Adenomatosis** covering all of the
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

Let me try PubMed E-utilities directly for abstracts.

Still gathering sources: PubMed blocks automated fetches, so I'm pulling abstracts through Europe PMC instead. Next I'm getting guidelines, MRI diagnosis, epidemiology and model-organism papers.

**Interpretation note:** I researched MONDO:0007718 / OMIM:142330 as hepatocellular adenomas (HCAs), single or multiple (adenomatosis), caused by two inactivated copies of **HNF1A** (hepatocyte nuclear factor 1-alpha, OMIM 142410, chromosome 12q24.31). The two hits are either both acquired in the liver cell (sporadic H-HCA) or one inherited and one acquired, in families with HNF1A-MODY (MODY3).

**Method limits:** PubMed blocked automated access in this session, so abstracts came from the Europe PMC API. Quotes are verbatim but kept short (under about 125 characters) because of tool limits. For two landmark papers (PMIDs 12355088 and 14598263) I could see only summaries, not the abstract text, so I give no quotes for them. I give ontology terms (HPO, GO, CL, UBERON, CHEBI, NCIT) as **labels only**. I did not look up their numeric IDs here, so they need mapping before going into the knowledge base. I did not search ClinVar, gnomAD, Orphanet, ICD or MeSH directly, and the report says so where it matters.

---

# HNF1A-Related Hepatic Adenomatosis (HNF1A-inactivated hepatocellular adenoma, H-HCA)

## 1. Disease information

**Overview.** HNF1A-related hepatic adenomatosis is a benign growth of liver cells. It is caused by loss of function of both copies of **HNF1A**, a transcription factor. OMIM 142330 ("Hepatic adenomas, familial"; listed in the gene table as "Hepatic adenoma, somatic") links the disease to HNF1A at 12q24.31 and gives autosomal dominant inheritance for the familial form ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/142330); [MedGen 374515](https://www.ncbi.nlm.nih.gov/medgen/374515)).

- The founding paper is Bluteau et al. 2002, "Bi-allelic inactivation of TCF1 in hepatic adenomas" (Nat Genet; PMID 12355088). TCF1 is the old name for HNF1A. I saw only a summary of the abstract.
- H-HCA is one of the main molecular subtypes of HCA. Biallelic somatic TCF1/HNF1A mutations are "found in 50% of the hepatocellular adenoma (HCA) cases" (Jeannot 2007, PMID 17363580).
- Adenomatosis is usually defined as 10 or more adenomas ([PMC7054351](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7054351/)).

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0007718 | As given in the request |
| OMIM (disease) | 142330 | Confirmed in OMIM mirror and MedGen |
| OMIM (gene) | 142410 (HNF1A) | Confirmed |
| MedGen | 374515 | Confirmed |
| LOVD | disease #01364 | Confirmed |
| Orphanet, ICD-10/ICD-11, MeSH | — | Not looked up |

ICD-10 D13.4 (benign neoplasm of liver) is a likely general code, but I did not verify it.

**Synonyms:** hepatic adenomas, familial; hepatic adenoma, somatic; HNF1A-inactivated / HNF1A-mutated hepatocellular adenoma (H-HCA); familial liver adenomatosis; TCF1-mutated adenoma.

**Evidence type:** Disease-level resources (OMIM, guidelines) plus patient-level case series, family studies and tumour sequencing cohorts. No EHR-derived data were found.

## 2. Etiology

### Cause

The cause is loss of both working copies of HNF1A in a liver cell.

- **Sporadic form (most cases):** both hits are somatic, meaning acquired only in the tumour.
- **Familial / MODY3 form:** one hit is inherited (germline) and the second is acquired in the tumour.
  - Reznik 2004 (PMID 15001650): "The HNF-1 alpha hot-spot germline mutation P291fs was identified in the two probands and in 16 relatives." Also: "The analysis of liver-cell tumors from two affected patients evidenced the biallelic inactivation of HNF-1 alpha."
  - Bacq 2003 (PMID 14598263; summary only) described two families with germline HNF1A mutations, adenomatosis and diabetes, with the second allele inactivated in the tumours.
  - Fu 2020 (PMID 31754975) found somatic deletion of the second allele in the tumours of both probands.

### Genetic risk factors

- **Germline pathogenic HNF1A variants (MODY3).** Examples include p.Pro291fs (PMID 15001650) and c.815G>A p.(Arg272His) in a 17-year-old male with six adenomas (Faini 2024, PMID 39408812).
  - Fu 2020 (PMID 31754975): "There are a total of ten cases of both MODY 3 and HCA phenotypes reported in the literature to date."
- **Germline CYP1B1 inactivating variants as a modifier.** A heterozygous CYP1B1 mutation was found "in 4 of 32 women presenting HNF1alpha-mutated adenomas". The mutations were absent in 98 controls (P = 0.0003). The authors suggest they "might increase the incidence of HCA in women with HNF1alpha mutations" (PMID 17363580).

### Environmental risk factors

- **Oral contraceptives (OCs) and female sex.** HCAs are "predominantly developed in women using oral contraceptives" (Pilati 2014, PMID 24735922).
  - Rooks 1979 (PMID 221698): "Increasing duration of OC use increases the risk of HCA." Also: "Long-term users of OCs have an estimated annual incidence of HCA of 3 to 4 per 100,000."
  - These data cover all HCA subtypes, not H-HCA specifically.
- **Obesity / metabolic syndrome.** This is associated with HCA in general (Nault 2017, PMID 27939373). In TSOD mice with metabolic syndrome, H-HCA-like tumours arise spontaneously (PMID 41810320).
- **Possible genotoxic exposure.** Somatic HNF1A mutations show "The high frequency of G-to-T tranversions", which suggests genotoxic damage (Jeannot 2010, PMID 20393147). The specific agent is unknown.

### Protective factors

None identified.

### Gene–environment interaction

Two interactions have support, but neither is proven:

- **CYP1B1 and oestrogen.** CYP1B1 metabolises oestrogen. Its germline loss in women with H-HCA (PMID 17363580), together with reduced oestradiol-detoxification gene expression in H-HCA (Pelletier 2010, PMID 20041408), suggests an interaction between oestrogen/OC exposure and HNF1A loss. This is inferred.
- **Mutation spectrum.** The somatic mutation pattern suggests genotoxic exposure acting on HNF1A (PMID 20393147).

## 3. Phenotypes

| Phenotype (HPO label, ID to map) | Type | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Hepatocellular adenoma ("Hepatic adenoma") | Tumour | Young adult; adolescent onset possible in germline cases | Defining feature. Liver adenomatosis means 10 or more lesions | PMC7054351; PMID 39408812 |
| Hepatic steatosis within tumour | Histological / imaging sign | — | Characteristic: "HNF1A-inactivated HCAs often show a prominent steatosis" | PMID 40471284 |
| Diabetes mellitus / maturity-onset diabetes of the young | Metabolic | Adolescence to young adult | In MODY3 kindreds, "all the patients with HCA developed diabetes" | PMID 31754975; PMID 15001650 |
| Intra-abdominal / intrahepatic haemorrhage | Complication | Variable | Bleeding in 14% across all HCAs; a father and son had haemorrhagic rupture | PMID 27939373; PMID 14598263 |
| Hepatocellular carcinoma | Complication | Adult | 3% of all HCA patients; about 10% in published adenomatosis cases (likely biased upward) | PMID 27939373; PMID 42923951 |
| Hepatomegaly, abdominal pain | Symptom | — | Seen in the mouse model; symptoms not quantified for H-HCA in the sources retrieved | PMID 8598044 |

- Lesions are often found incidentally on imaging (PMID 38958301).
- No quality-of-life data specific to this disease were found.

## 4. Genetic / molecular information

- **Gene:** HNF1A (formerly TCF1), 12q24.31, OMIM 142410. It encodes a POU-homeodomain transcription factor. The HGNC ID was not looked up.
- **Mechanism:** loss of function. The tumour needs two hits (Knudson model): a germline plus somatic hit, or two somatic hits.
- **Variant types:**
  - Germline: frameshift (p.Pro291fs hot spot) and missense, e.g. p.Arg272His (PMIDs 15001650, 39408812, 31754975).
  - Second hit: point mutations or allelic deletion / loss of heterozygosity (PMIDs 31754975, 12355088).
- **Somatic spectrum:** Jeannot 2010 compared "151 somatic HNF1A mutations in HCA with 364 germline mutations described in MODY3" and found a spectrum that "significantly differed" (PMID 20393147). The paper also notes that some MODY3 patients with germline mutations outside the POU-H domain developed other HCA subtypes.
- **Mutual exclusivity:** "No tumors were mutated in both HNF1alpha and beta-catenin" (Zucman-Rossi 2006, PMID 16496320).
- **Additional somatic events:** an ARID1A variant in one tumour (PMID 39408812). Malignant transformation involves later CTNNB1 and TERT-promoter mutations, shown across HCA subtypes (PMID 24735922).
- **Modifier gene:** CYP1B1 (PMID 17363580).
- **ACMG classification, allele frequencies and COSMIC data:** not retrieved. Check ClinVar and gnomAD for HNF1A.
- **Epigenetic findings and chromosomal abnormalities:** apart from 12q loss of heterozygosity (PMID 12355088, summary), none were found.

## 5. Environmental information

- **Exposures:** OC/oestrogen exposure (PMID 221698), obesity (PMID 27939373) and a presumed genotoxic agent (PMID 20393147).
- **Infectious agents:** not applicable.
- **Lifestyle factors:** none specific to H-HCA were documented beyond these.

## 6. Mechanism / pathophysiology

### Causal chain

1. A germline (MODY3) or somatic loss-of-function HNF1A variant **is followed by** a second somatic hit (mutation or deletion). This **results in** complete loss of HNF1α in a hepatocyte clone (PMIDs 12355088, 15001650, 31754975). *Demonstrated.*
2. Loss of HNF1α transcription **leads to** reduced expression of its liver targets, including LFABP (FABP1). Absent "liver-fatty acid binding protein (L-FABP) expression rightly indicated HNF1alpha mutation" (PMID 17663417). *Demonstrated.*
3. In parallel, **branch A (metabolic):** the metabolic programme is rewired. Gluconeogenesis is repressed, and glycolysis, the citrate shuttle and fatty-acid synthesis are activated, independently of SREBP-1 and ChREBP. This **results in** steatosis: steatosis "results mainly from an aberrant promotion of lipogenesis" (Rebouissou 2007, PMID 17379603). Loss of FABP1 may add to fat accumulation by impairing fatty-acid trafficking (inferred, PMC6365190).
4. **Branch B (growth signalling):** growth-factor-receptor and mTOR pathway activation **leads to** hepatocyte proliferation and benign clonal expansion (PMID 20041408, transcriptomics plus HNF1A silencing in HepG2 and Hep3B cells). Faini 2024 likewise reports up-regulation of the TCA cycle, fatty-acid metabolism and mTOR, with down-regulated angiogenesis and immune response (PMID 39408812).
5. **Branch C (hormonal):** reduced oestradiol-detoxification gene expression (PMID 20041408), possibly worsened by CYP1B1 loss (PMID 17363580), **may increase** the local oestrogen effect and so favour tumour growth under OC exposure. *Inferred.*
6. Clonal growth **results in** one or many steatotic adenomas. A precursor stage of clear-cell foci exists in mice (PMID 41810320).
7. Tumour growth **can lead to** haemorrhage (PMID 27939373). Rarely, additional hits (CTNNB1, then TERT promoter) **lead to** hepatocellular carcinoma (PMID 24735922; Bluteau 2002 also reported biallelic HNF1A loss in well-differentiated HCC).
8. **Parallel germline effect in β-cells:** the heterozygous germline variant **results in** MODY3 diabetes, which co-segregates with adenomatosis (PMID 15001650).

### Checklist annotations (labels only)

- **GO biological processes:** fatty acid biosynthetic process; glycolytic process; gluconeogenesis (negatively affected); TOR signaling; regulation of DNA-templated transcription; hepatocyte proliferation; estrogen metabolic process.
- **CL cell types:** hepatocyte; pancreatic beta cell (in MODY3).
- **CHEBI chemicals:** estradiol; fatty acid; triglyceride.
- **Single-cell, spatial and CRISPR data:** none found.

## 7. Anatomical structures

- **Primary organ:** liver (UBERON "liver").
- **Tissue and cells:** hepatic parenchyma; hepatocytes (CL "hepatocyte").
- **Secondary organ:** pancreatic islets / β-cells in germline carriers (UBERON "islet of Langerhans").
- **Body systems:** digestive and endocrine.
- **Subcellular:** nucleus, where the HNF1α transcription factor acts (GO "nucleus"); lipid droplets / cytoplasm in steatosis (GO "lipid droplet").
- **Distribution:** multifocal in adenomatosis, involving both liver lobes (PMC7054351). No lateralisation.

## 8. Temporal development

- **Onset:**
  - HCA overall: median age 38, with 85% of cases in women (PMID 27939373).
  - Germline carriers can present in adolescence, e.g. the 17-year-old male in PMID 39408812.
  - Onset is insidious and chronic.
- **Course:** tumours can stay stable or grow. Adenomatosis is lifelong and multifocal.
- **Stages:** clear-cell foci → adenoma → (rarely) carcinoma, shown in mice (PMID 41810320) and in transformation genomics (PMID 24735922).
- **Remission:** not documented specifically for H-HCA. The idea that adenomas regress after stopping OCs is a general HCA concept I did not retrieve here.

## 9. Inheritance and population

- **Prevalence:** no H-HCA-specific prevalence was found.
  - HCA incidence is 3–4 per 100,000 per year among long-term OC users (PMID 221698).
  - H-HCA makes up about 30–50% of HCAs: 44 of the genotyped adenomas in PMID 16496320 and "50%" in PMID 17363580.
- **Inheritance:**
  - Familial form: autosomal dominant transmission of the germline allele (OMIM).
  - Tumour level: recessive, needing a second hit.
  - Most H-HCA cases are not inherited.
- **Penetrance of adenomas among MODY3 carriers:** incomplete — "incomplete penetrance for HCA was observed" (PMID 31754975). Expressivity is variable (from a single tumour to adenomatosis).
- **Not reported:** anticipation, germline mosaicism, founder effects, consanguinity.
- **Sex:** female predominance in HCA overall (85%, PMID 27939373). Familial cases include males (PMIDs 14598263, 39408812).

## 10. Diagnostics

### Imaging

- MRI is the key test. In-tumour steatosis gives a diffuse signal drop on chemical-shift (opposed-phase) MRI. The specific MRI-genotype paper could not be retrieved.
- Ronot 2011 (PMID 21480324): "Radiologists correctly classified HCAs in 85%". Also: "MRI and biopsy analysis are two efficient methods in subtyping HCAs".
- The guidelines retrieved were the ACG 2024 Focal Liver Lesions guideline (PMID 38958301) and the EASL 2016 benign liver tumour guideline (PMID 27085809; abstract not available).

### Histopathology and immunohistochemistry

- Findings: steatotic adenoma and loss of LFABP staining.
- Bioulac-Sage 2007 (PMID 17663417) validated four immunohistochemical markers: LFABP for H-HCA; SAA/CRP for inflammatory HCA; β-catenin and glutamine synthetase for β-catenin-mutated HCA. Using these, "a series of 93 HCA was unambiguously classified".
- Biopsy with immunohistochemistry classified 81.6% of HCAs correctly (PMID 21480324).
- **Caveats:**
  - LFABP loss also occurs in fibrolamellar carcinoma (PMID 27015136) and in some HCCs, including HCCs arising in H-HCA ([PMC5224915](https://pmc.ncbi.nlm.nih.gov/articles/PMC5224915)).
  - Some H-HCAs show only focal steatosis ([PMC7987522](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987522)).

### Genetic testing

- **Germline HNF1A sequencing (single gene or MODY panel)** is indicated for:
  - adenomatosis;
  - H-HCA together with diabetes or a family history of diabetes or adenomas;
  - young or male patients.
- Tumour sequencing shows two HNF1A hits. Comparing tumour and blood DNA tells germline from somatic origin.
- No role is documented for karyotype, FISH, chromosomal microarray, mitochondrial DNA testing or repeat-expansion testing.
- **Biomarkers:** no serum biomarker identified. Screen for diabetes in carriers (HbA1c, glucose).

### Differential diagnosis

- Other HCA subtypes: inflammatory, β-catenin-mutated, sonic hedgehog (INHBE-GLI1 fusion), unclassified (PMID 27939373).
- Focal nodular hyperplasia; well-differentiated HCC; fibrolamellar carcinoma (PMID 27015136).
- Adenomas due to glycogen storage disease types I/III (OMIM synopsis).

## 11. Outcome / prognosis

All figures below are for HCA overall; H-HCA-specific rates were not retrieved.

| Outcome | Figure | Source |
|---|---|---|
| Symptomatic bleeding | 14% | Nault 2017, PMID 27939373 (533 HCAs, 411 patients) |
| Progression to HCC | 3% of patients | PMID 27939373 |
| Haemorrhage and malignant transformation in published adenomatosis cases | "approximately 10% each" (authors cite publication and severity bias) | Stirrat 2026, PMID 42923951 |
| General HCA risk estimates | Haemorrhage 15%, malignancy 5% | PMC7054351 |

- Malignancy risk is concentrated in β-catenin-activated tumours: "adenomas with beta-catenin activation have a higher risk of malignant transformation" (PMID 16496320). This implies H-HCA is relatively lower-risk; the comparison is inferred.
- **Additional prognostic factors:** diabetes severity in MODY3 carriers was not related to whether HCA occurred (PMID 31754975).
- **Survival and quality of life:** no specific data. Mortality is mainly from haemorrhage (PMID 221698) or HCC.

## 12. Treatment

- **Surgery** (NCIT labels: "Hepatectomy"; "Liver Transplantation" for diffuse disease):
  - Resection for large lesions. In paediatric HCA, "Small lesions can be monitored while larger (>5.0 cm) lesions are excised" (PMID 37835484).
  - Specific guideline thresholds are in EASL 2016 (PMID 27085809) and ACG 2024 (PMID 38958301); I could not retrieve their text.
- **Interventional:** embolisation for bleeding and ablation are used in HCA. These were not retrieved specifically.
- **Pharmacotherapy:**
  - Stop OCs (OC withdrawal) (PMID 221698).
  - Manage MODY3 diabetes. Sulfonylurea sensitivity in MODY3 is general knowledge and was not retrieved here.
- **Experimental / targeted:**
  - mTOR is proposed as a target: "mTOR appears as a potential new attractive therapeutic target" (PMID 20041408; supported by PMID 39408812).
  - No clinical trials of mTOR inhibitors for H-HCA were found, and no NCT records.
- **Gene, cell or RNA therapy:** none.
- **Pharmacogenomics:** not established.

## 13. Prevention

- **Primary:** avoid or stop oestrogen OCs, especially in known HNF1A carriers (inferred from PMIDs 221698, 17363580). Control weight (PMID 27939373).
- **Secondary:**
  - Cascade genetic testing of relatives of MODY3 / adenomatosis probands.
  - Liver imaging of germline carriers. Family studies screened relatives for diabetes, adenomas and germline mutations (PMID 14598263).
  - Diabetes screening.
- **Tertiary:** imaging follow-up for growth, bleeding or malignant change.
- **Genetic counselling:** 50% chance of transmission to offspring with autosomal dominant inheritance. Adenoma penetrance is incomplete (PMID 31754975).
- **Vaccination and prophylactic drugs:** not applicable.

## 14. Other species / natural disease

- No naturally occurring HNF1A-related adenomatosis is documented in OMIA from these searches; OMIA was not searched directly.
- HNF1A orthologues exist in mouse (*Hnf1a*) and other vertebrates. NCBI Gene IDs were not retrieved.
- Spontaneous H-HCA-like tumours occur in TSOD mice with metabolic syndrome (PMID 41810320). There is no zoonotic potential.

## 15. Model organisms

- ***Hnf1a* knockout mouse (Pontoglio 1996, PMID 8598044):** "Mice lacking HNF1 fail to thrive and die around weaning", "with a marked liver enlargement", plus phenylketonuria and renal Fanconi syndrome.
  - Adenomas are not reported in the abstract, so it models HNF1α loss in liver but not tumour formation.
- ***Hnf1a*-/- mouse (Lee 1998, PMID 9566924):** shows "a phenotype reminiscent of both Laron-type dwarfism and non-insulin-dependent diabetes mellitus". It models the MODY side.
- **TSOD mouse (spontaneous, metabolic syndrome; PMID 41810320):**
  - Clear-cell foci "first appeared at 24 weeks and increased markedly with age (from 11% to 81%)".
  - H-HCA (glutamine synthetase-negative, reduced L-FABP) "emerged at 40 weeks and reached an incidence of 29% at 48 weeks".
  - This is the best phenotypic recapitulation found, though the *Hnf1a* genotype in these tumours is not described in the abstract.
- **Cell models:** HNF1A silencing in HepG2 and Hep3B cells reproduces the H-HCA transcriptome (PMID 20041408). Cellosaurus was not queried.
- **Limitations:** no model with a germline heterozygous variant plus a somatic second hit was identified. A liver-specific conditional knockout with adenoma development was not found in these searches.
- **Resources to check:** MGI / IMSR for *Hnf1a* alleles (not queried).

---

## Key references (retrieved this session)

| PMID | First author, year, journal | Topic |
|---|---|---|
| 12355088 | Bluteau 2002, Nat Genet | Biallelic TCF1 inactivation in HCA (summary only) |
| 14598263 | Bacq 2003, Gastroenterology | Familial adenomatosis with germline HNF1A (summary only) |
| 15001650 | Reznik 2004, J Clin Endocrinol Metab | Co-segregation with MODY3 |
| 16496320 | Zucman-Rossi 2006, Hepatology | Genotype–phenotype classification |
| 17663417 | Bioulac-Sage 2007, Hepatology | Immunohistochemistry classification / LFABP |
| 17363580 | Jeannot 2007, Cancer Res | CYP1B1 modifier |
| 17379603 | Rebouissou 2007, J Biol Chem | Lipogenesis |
| 20041408 | Pelletier 2010, Hepatology | mTOR, oestradiol detoxification |
| 20393147 | Jeannot 2010, Diabetes | Somatic vs germline mutation spectrum |
| 21480324 | Ronot 2011, Hepatology | MRI / biopsy accuracy |
| 24735922 | Pilati 2014, Cancer Cell | HCA genomics and transformation |
| 27939373 | Nault 2017, Gastroenterology | Molecular classification, bleeding, HCC |
| 27015136 | (2016) | LFABP loss in fibrolamellar carcinoma |
| 31754975 | Fu 2020, Endocrine | MODY3 + HCA review |
| 39408812 | Faini 2024, Int J Mol Sci | Multi-omics of germline H-HCA |
| 42923951 | Stirrat 2026, GE Port J Gastroenterol | Adenomatosis systematic review |
| 41810320 | Jargalsaikhan 2026, Acta Histochem Cytochem | TSOD mouse |
| 8598044 | Pontoglio 1996, Cell | *Hnf1a* knockout mouse |
| 9566924 | Lee 1998, Mol Cell Biol | *Hnf1a* knockout mouse |
| 221698 | Rooks 1979, JAMA | OC epidemiology |
| 27085809 | EASL 2016 | Benign liver tumour guideline |
| 38958301 | Frenette 2024 (ACG) | Focal liver lesions guideline |
| 37835484 | Espinoza 2023, Cancers | Paediatric HCA review |
| 40471284 | Straub 2025, Pathologie | HCA subtyping |

Web sources: [OMIM 142330 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/142330), [MedGen 374515](https://www.ncbi.nlm.nih.gov/medgen/374515), [LOVD #01364](https://databases.lovd.nl/shared/diseases/01364), [PMC7054351](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7054351/), [PMC5224915](https://pmc.ncbi.nlm.nih.gov/articles/PMC5224915), [PMC6365190](https://pmc.ncbi.nlm.nih.gov/articles/PMC6365190), [PMC7987522](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987522), [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 28 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39408812` *(abstract only)*: "mTOR appears as a potential new attractive therapeutic target"
  - closest text in source: "This work provides a complete molecular signature of HNF1A-associated HAs, analyzing the association between specific HNF1A variants and the development of HA while identifying potential new therapeutic targets for non-surgical treatment."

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

- `MONDO:0007718` (2 mentions) - the report calls it "MONDO"; MONDO calls it **hepatic adenomas, familial**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.