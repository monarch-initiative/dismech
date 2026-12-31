---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T11:36:44.340981'
end_time: '2026-12-29T11:44:40.051750'
duration_seconds: 475.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LRP5-Related Primary Osteoporosis
  mondo_id: MONDO:0044675
  category: Mendelian
  causal_genes: LRP5
  omim_id: not recorded
  synonyms: LRP5-related juvenile osteoporosis; LRP5-related early-onset osteoporosis;
    heterozygous LRP5 osteoporosis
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
  web_search_requests: 4
  num_turns: 13
  total_cost_usd: 1.06822312
  session_id: a2f26502-ae54-4042-bf58-38228c08f35a
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 86
  retrieval_calls: 83
  assistant_text_blocks: 2
citation_count: 4
reference_validation:
  total_references: 39
  verified: 39
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 28
  quotes_valid: 27
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:39316135
  relevance_assessed: 39
  on_topic: 37
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 2
  not_configured_terms:
  - Orphanet:498481
  - GARD:0022031
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LRP5-Related Primary Osteoporosis
- **MONDO ID:** MONDO:0044675 (if available)
- **Causal gene(s):** LRP5
- **OMIM:** not recorded
- **Synonyms:** LRP5-related juvenile osteoporosis; LRP5-related early-onset osteoporosis; heterozygous LRP5 osteoporosis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LRP5-Related Primary Osteoporosis** covering all of the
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

I'm checking PubMed abstracts and ontology IDs now. Next I'll look at treatment, mouse-model papers and the HPO/GO/UBERON terms.

**Scope note:** This report covers MONDO:0044675 (LRP5-related primary osteoporosis), which is caused by **LRP5**. It means bone fragility in children or young adults that is not syndromic and is linked to rare LRP5 variants, mostly heterozygous loss-of-function ones. The related conditions osteoporosis-pseudoglioma syndrome (OPPG, MONDO:0009820) and LRP5 high-bone-mass disorders are discussed only where they help explain how the gene works. No OMIM phenotype entry was given or found for this disease; the gene's OMIM entry is 603506. Unless marked as a paraphrase, quotes are verbatim from PubMed abstracts I retrieved in this session through NCBI E-utilities.

---

## 1. Disease information

**Overview.** LRP5-related primary osteoporosis is a primary bone fragility disorder caused by LRP5 (HGNC:6697, 11q13.2, OMIM gene 603506, NCBI Gene 4041, Ensembl ENSG00000162337, UniProt O75197). Patients have low bone mineral density, vertebral compression fractures and recurrent low-trauma peripheral fractures. They do not have the extraskeletal features of osteogenesis imperfecta (OI) or the blindness seen in OPPG.

- Hartikka et al. 2005 (PMID 15824851): "Three of 20 patients with juvenile osteoporosis were found to have a heterozygous mutation in the LRP5 gene." Also: "These results indicate that heterozygous mutations in the LRP5 gene can cause osteoporosis in both children and adults."
- Korvala et al. 2012, titled "Mutations in LRP5 cause primary osteoporosis without features of OI by reducing Wnt signaling activity" (PMID 22487062).

**Identifiers.** These were checked against OLS4 and HGNC.
- MONDO:0044675 (LRP5-related primary osteoporosis). OLS lists no definition and no synonyms.
- Cross-references: Orphanet:498481, GARD:0022031, MedGen 1798664, UMLS C5567241.
- Parent concept: MONDO:0005298 (osteoporosis).
- OMIM phenotype number: not found.
- I did not retrieve ICD-10, ICD-11 or MeSH codes. The general osteoporosis codes would apply, but I have not verified them.

**Synonyms.** These come from the template; OLS records none. LRP5-related juvenile osteoporosis; LRP5-related early-onset osteoporosis (EOOP); heterozygous LRP5 osteoporosis. MedlinePlus groups the condition under "juvenile primary osteoporosis" (https://medlineplus.gov/genetics/condition/juvenile-primary-osteoporosis).

**Type of evidence.** The evidence is aggregated at disease level from case series and cohorts of patients sequenced for early-onset osteoporosis (EOOP). There are no EHR-scale data, apart from one Dutch study that linked registry data on health-care use (PMID 37277619).

## 2. Etiology

**Cause.** The disease is caused by germline LRP5 variants that reduce canonical Wnt co-receptor signalling.
- Korvala 2012 (PMID 22487062): "The mutations causing primary osteoporosis reduce the signaling activity of the canonical Wnt signaling pathway"; "Such reductions may lead to decreased bone formation, and could explain the bone phenotype."
- Crabbe 2005 (PMID 16234968) found two pathogenic mechanisms: "impaired LRP5 synthesis in the case of 1067C>T and failure of protein trafficking to the cell surface for 1364C>T."

**Genetic risk factors**

| Factor | Evidence |
|---|---|
| Rare heterozygous LRP5 loss-of-function variants (main cause) | PMIDs 15824851, 22487062, 33118644 |
| Biallelic LRP5 variants: more severe EOOP, overlapping with OPPG | Caetano da Silva 2021: a "novel pathogenic homozygous variant, c.2918T>C, p.(Leu973Pro)" (PMID 33939331). Balagamage 2026: siblings with "homozygous c.1259 G>Cp.(Gly420Ala)" (PMID 41843941) |
| Digenic or oligogenic Wnt-pathway combinations (LRP5 plus DKK1 or WNT3A) | "Two-variant carriers of Wnt pathway genes had severe EOOP"; "double-variant carriers had a significantly lower BMD Z-score (-4.1 ± 0.8)" (PMID 33939331) |
| Common LRP5 p.Val667Met (rs4988321) and p.Ala1330Val (rs3736228) | Van Meurs 2008, 37,534 individuals: "Met667 and Val1330 variants both independently affected BMD"; "Both alleles were associated with vertebral fractures" (PMID 18349089). Richards 2008 GWAS: "A non-synonymous SNP in the LRP5 gene was associated with decreased bone mineral density" (PMID 18455228). Val667Met is enriched in EOOP cohorts: 22/123 (17.8%) (PMID 30283887) and 11% (PMID 35252483). It shows a mouse phenotype (PMID 37283650) |

**Non-genetic risk factors.**
- Pregnancy and lactation trigger presentation in women who carry variants. Butscheidt 2018: "Pregnancy was found to be a skeletal risk factor promoting the initial onset" (PMID 29594386). In a Chinese cohort with pregnancy- and lactation-associated osteoporosis (PLO), relevant variants were found "in 11 of 14 patients, predominantly in LRP5, WNT1, and COL1A1/A2" (PMID 40327138).
- Other risk factors, such as low calcium or vitamin D, immobility and glucocorticoids, have not been studied specifically in LRP5 carriers.

**Protective factors.** No protective modifiers are known for this disease. Gain-of-function LRP5 variants, such as p.Gly171Val, cause high bone mass. Boyden 2002: "valine substituted for glycine at codon 171 (LRP5V171)" (PMID 12015390). This shows that the bone-mass effect depends on dosage and direction of the change (PMID 12579474).

**Gene-environment interaction.** Carriers appear to unmask their fragility under the extra calcium demands of pregnancy and lactation (PMIDs 29594386, 37614308, 40327138). This is an inference from case series, not a formal gene-environment analysis. Searching CTD or dedicated GxE databases was not possible in this session.

## 3. Phenotypes

| Phenotype | HPO | Frequency / characteristics | Source |
|---|---|---|---|
| Reduced BMD / osteoporosis | HP:0004349 (Reduced bone mineral density); HP:0000939 (Osteoporosis) | Nearly universal in carriers studied. Worse at the spine than the hip: Z-score "-2.1 ± 1.3 versus -1.6 ± 0.8; p = .003" | PMID 33118644 |
| Osteopenia (milder carriers) | HP:0000938 (Osteopenia) | Variable; seen in some family members | PMIDs 33118644, 19673927 |
| Vertebral compression fractures | HP:0002953 (Vertebral compression fracture) | 18/50 (36%) of LRP5/LRP6 variant carriers | PMID 33118644 |
| Peripheral, long-bone and recurrent low-trauma fractures | HP:0002757 (Recurrent fractures) (flagged for obsoletion); HP:0002659 (Increased susceptibility to fractures) | Any fracture in 37/50 (74%); peripheral in 29/50 (58%) | PMID 33118644 |
| Height loss / kyphosis | HP:0002808 (Kyphosis) | Height loss in PLO patients with variants ("3.6 ± 2.1 cm vs. 0 cm") | PMID 40327138 |
| Back pain / bone pain | HP:0003418 (Back pain); HP:0002653 (Bone pain) | Not quantified in the abstracts I retrieved; inferred from vertebral fractures | — |
| Trabecular-predominant bone loss | — | Altered microarchitecture: "altered bone microarchitecture" | PMID 37283650 |
| Metabolic features (reported, uncertain) | — | Impaired glucose metabolism and hypercholesterolaemia in Finnish carriers; serotonin "trend towards higher concentrations" | PMID 19673927 |

- **Onset:** childhood or adolescence (HP:0011463 (Childhood onset), HP:0003621 (Juvenile onset)) through young adulthood. Mean age at first fracture in an adult EOOP cohort was "30.4 ± 17.4 years" (PMID 30283887). In children: "Heterozygous carriers typically show a milder phenotype, with reduced bone mass starting in early childhood" (PMID 40794150).
- **Severity:** variable (HP:0003828 (Variable expressivity)). Biallelic and digenic cases are more severe (PMID 33939331).
- **Quality of life:** I found no EQ-5D or SF-36 data. As a proxy, patients with LRP5, PLS3 or WNT1 variants "had 1.63 times more hospital admissions" than the general population (PMID 37277619).
- **Absent features:** eye disease (pseudoglioma or familial exudative vitreoretinopathy, FEVR) is typically absent in the heterozygous form; it defines OPPG. Korvala 2012 found no OI features (PMID 22487062).

## 4. Genetic and molecular information

- **Gene:** LRP5, HGNC:6697. It encodes the LDL receptor-related protein 5, a single-pass transmembrane Wnt co-receptor.
- **Variant types:**
  - Missense variants predominate. In children, "Eight heterozygous variants of the LRP5 gene were identified (6 missense, 2 nonsense)" (PMID 40794150).
  - Frameshift variants occur, e.g. the frameshift that segregated with osteoporosis in a father and brother (PMID 15824851).
  - In-frame deletions occur, e.g. "a unique heterozygous 12-bp deletion in exon 21" (PMID 24014470).
  - Recurrent Finnish variants include R570W and R1036Q (PMID 19673927).
  - Adult male variants c.1067C>T and c.1364C>T (PMID 16234968).
- **Classification:** many reported variants are variants of uncertain significance (VUS). In Stürznickel 2021, of 50 carriers, 17 had disease-causing variants, 14 had VUS and 19 had BMD-associated SNPs (paraphrased from PMID 33118644). Rare-variant burden is unclear. Cohen 2022: "cases did not have an increased burden of common LRP5 variants compared to controls" (PMID 34743040). I did not query ClinVar or gnomAD for specific allele frequencies, so these are not reported.
- **Diagnostic yield:**
  - 20.6% (14/68) in a French EOOP cohort (PMID 33939331).
  - LRP5 was "responsible for 8.2% of the positive results (47 patients)" among 577 patients with primary osteoporosis, with a "genetic etiology … explained in about 18% of cases" (PMID 39316135).
  - Rare LRP5 variants in 2/66 men with idiopathic osteoporosis (PMID 16234968).
  - None in 10 Italian children with idiopathic juvenile osteoporosis (PMID 25783012).
- **Origin and functional effect:** germline variants. They cause loss of function or hypomorphism, measured as reduced TOPflash or luciferase signalling: "LRP5 missense variants resulted in reduced luciferase activity" (PMID 30283887). Dominant-negative effects have not been demonstrated.
- **Modifier genes:** DKK1 and WNT3A (PMID 33939331); LRP6, WNT1 and PLS3 are co-tested genes. A homozygous MTHFR polymorphism was reported in one PAO family (PMID 24014470).
- **Epigenetics and chromosomal abnormalities:** no disease-specific data found.

## 5. Environmental information

- No toxins or infectious agents are implicated.
- Reproductive status (pregnancy and lactation) acts as a trigger (Section 2).
- Lifestyle factors have not been studied specifically in this group.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A germline heterozygous (or, in more severe cases, biallelic) LRP5 loss-of-function variant **leads to** reduced LRP5 protein at the cell surface. The mechanism may be impaired synthesis or failed trafficking to the cell surface; this has been shown in vitro (PMID 16234968).
2. Less functional co-receptor **results in** reduced canonical Wnt/β-catenin signalling, GO:0060070 (canonical Wnt signaling pathway). This has been shown in vitro by reporter assays (PMIDs 22487062, 30283887, 16252235).
3. Reduced Wnt signalling in osteoblast-lineage cells and osteocytes **leads to** lower osteoblast proliferation and less bone formation, GO:0033690 (positive regulation of osteoblast proliferation) and GO:0001649 (osteoblast differentiation). This has been shown in mice: Lrp5-null mice "develop a low bone mass phenotype" with a "Cbfa1-independent decrease in osteoblast proliferation" (PMID 11956231).
   - **Branch, the local bone mechanism (supported):** Lrp5 acts within bone. Cui 2011: "Lrp5 signaling functions locally" in osteocytes (PMID 21602802).
   - **Branch, the gut-serotonin mechanism (contested):** Lrp5 represses duodenal Tph1, and loss of Lrp5 raises circulating serotonin, which inhibits osteoblasts. Yadav 2008: "Lrp5 inhibits expression of Tph1, the rate-limiting biosynthetic enzyme for serotonin" (PMID 19041748). Cui 2011 contradicts this (PMID 21602802). In humans, serotonin was only a non-significant "trend" (PMID 19673927).
4. Reduced bone formation during growth **results in** low peak bone mass, GO:0001503 (ossification) and GO:0030282 (bone mineralization). OPPG carriers "have reduced bone mass when compared to age- and gender-matched controls" (PMID 11719191). Loss is mostly trabecular. Abnormal matrix composition has been shown in Val667Met mice (PMID 37283650).
5. Low bone mass and poorer bone quality **lead to** low-trauma vertebral and peripheral fractures. Pregnancy and lactation can precipitate them. This step is inferred from clinical cohorts.

**Additional detail**
- **Upstream regulators:** SOST (sclerostin) and DKK1 inhibit Wnt signalling by binding LRP5/6. Semënov 2005: "by binding to the extracellular domain of the Wnt coreceptors LRP5 and LRP6" (PMID 15908424). This is the basis for the sclerostin-antibody treatment rationale. In mice, "the Lrp5 OPPG phenotype was fully rescued in Sost(-/-);Lrp5(-/-) mice" (PMID 23901037).
- **GO terms:** GO:0042813 (Wnt receptor activity); GO:1990909 (Wnt signalosome); GO:0005886 (plasma membrane); GO:0046850 (regulation of bone remodeling).
- **Cell types:** CL:0000062 (osteoblast); CL:0000137 (osteocyte); CL:0000134 (mesenchymal stem cell). CL:0000092 (osteoclast) appears secondary; resorption is not primarily affected.
- **Not available:** immune, metabolomic, transcriptomic, single-cell or CRISPR-screen data specific to the human disease. The only screen-like work is zebrafish crispants (PMID 33957005).

## 7. Anatomical structures affected

- **Organ system:** UBERON:0001434 (skeletal system).
- **Sites:** UBERON:0001130 (vertebral column) and UBERON:0002414 (lumbar vertebra), where Z-scores are lowest (PMID 33118644); UBERON:0000981 (femur), including femoral neck BMD (PMID 19673927).
- **Tissue:** UBERON:0002481 (bone tissue); UBERON:0002483 (trabecular bone tissue) is predominant; UBERON:0001439 (compact bone tissue).
- **Subcellular:** plasma membrane, Wnt signalosome.
- **Laterality:** the disease is systemic and bilateral.
- **Eye:** typically spared in heterozygotes. Retinal vessel tortuosity was seen in Val667Met mice (PMID 37283650).

## 8. Temporal development

- **Onset:** insidious, from childhood to young adulthood. Pregnancy- and lactation-associated presentation occurs in women (PMIDs 29594386, 37614308).
- **Course:** chronic and lifelong. Low peak bone mass is followed by fragility in adulthood (PMID 15824851: affected fathers and brothers).
- **Remission:** none spontaneous; BMD improves with treatment.
- **Critical periods:** childhood and adolescence, during bone accrual (PMID 11719191, "affects bone accrual"); pregnancy and lactation.
- **Staging:** no formal staging system exists.

## 9. Inheritance and population

- **Inheritance:**
  - HP:0000006 (Autosomal dominant inheritance) for heterozygous forms, per GARD/MedGen, retrieved via search summary (https://rarediseases.info.nih.gov/assets/singles/22031.json).
  - HP:0000007 (Autosomal recessive inheritance) for more severe biallelic forms (PMIDs 33939331, 41843941).
  - Oligogenic combinations also occur.
- **Penetrance:** incomplete (HP:0003829 (Typified by incomplete penetrance)). Cook 2014: "Her mother had a normal BMD, no history of fractures…"; "OP did not cosegregate in her family with the LRP5 mutation" (PMID 24014470). Caetano da Silva: "Analysis of the family segregation suggests the inheritance of BMD trait" (PMID 33939331).
- **Expressivity:** variable (HP:0003828).
- **Anticipation and mosaicism:** none reported.
- **Founder variants:** recurrent R570W in Finland (PMID 19673927). No formal founder analysis has been done.
- **Prevalence:** unknown. MedlinePlus states that the prevalence of juvenile primary osteoporosis is unknown. In referral cohorts, LRP5 explains about 8–20% of molecular diagnoses or tested EOOP patients (PMIDs 39316135, 33939331).
- **Sex ratio:** no robust data. Cohorts include both sexes (PMID 35252483: 28 males and 38 females). Pregnancy-associated presentation is by definition female.

## 10. Diagnostics

- **Imaging:**
  - DXA of the lumbar spine and hip; use Z-scores in children and premenopausal adults.
  - Vertebral fracture assessment or spine radiographs.
  - HR-pQCT shows trabecular deficits (PMIDs 25783012, 37283650).
- **Laboratory tests:**
  - Exclude secondary causes: calcium, phosphate, 25-OH vitamin D, PTH, alkaline phosphatase, and tests for coeliac disease and endocrine disorders.
  - Bone turnover markers are usually unremarkable. "No significant differences were found regarding the various clinical, biological and radiological characteristics" between gene-positive and gene-negative patients (PMID 35252483).
- **Biopsy:** histomorphometry was done in an idiopathic juvenile osteoporosis series (PMID 25783012). There are no LRP5-specific diagnostic biopsy features.
- **Genetic testing:**
  - Recommended approach: a multigene bone-fragility panel or exome sequencing. The panel should cover LRP5, LRP6, WNT1, PLS3, COL1A1, COL1A2, SGMS2, ALPL and DKK1/WNT3A (PMIDs 35252483, 39316135, 41517371).
  - Single-gene LRP5 testing is for known familial variants.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion tests are not relevant.
  - Variant interpretation needs functional or segregation data because VUS are common (PMID 33118644).
- **Differential diagnosis:**
  - OI (blue sclerae, dentinogenesis imperfecta, COL1A1/2 variants).
  - OPPG (blindness, biallelic LRP5).
  - WNT1-related osteoporosis.
  - PLS3 X-linked osteoporosis (male predominance).
  - Idiopathic juvenile osteoporosis.
  - Hypophosphatasia (low alkaline phosphatase, ALPL).
  - Secondary osteoporosis.
  - Collet 2017: "The clinical phenotype of patients carrying causal gene variants was indistinguishable" (PMID 30283887), so genotyping is required to separate these.
- **Screening:** cascade testing of relatives once a variant is identified. There is no newborn screening.

## 11. Outcome and prognosis

- **Survival:** no data on mortality or life expectancy. No disease-specific excess mortality has been reported.
- **Morbidity:** recurrent fractures, vertebral deformity and height loss (PMID 40327138), and greater medical care use, with "1.63 times more hospital admissions" (PMID 37277619).
- **Complications:** atypical femoral fractures during long-term bisphosphonate treatment. These were reported in twins with LRP5 variants on zoledronic acid (PMID 40821177) and in a Dutch atypical femur fracture cohort enriched for LRP5 and other monogenic variants (PMID 37076969).
- **Prognostic factors:** biallelic or digenic genotypes are more severe (PMID 33939331). Lower spine Z-scores are typical (PMID 33118644).

## 12. Treatment

There are no randomised trials and no disease-specific guidelines. All evidence below comes from small case series.

| Treatment | NCIT / CHEBI | Evidence |
|---|---|---|
| Zoledronic acid (IV bisphosphonate) | NCIT:C1699 (Zoledronic Acid); CHEBI:46557 (zoledronic acid) | Lumbar spine BMAD Z-scores improved by +1.0, +0.7 and +2.7; "Zoledronate appears effective in improving bone density, reducing fracture frequency" (PMID 41843941, n=4 treated) |
| Bisphosphonates in general (alendronate CHEBI:2567 (alendronic acid); pamidronate) | — | In children, "BMD increased in all patients (3-103%, mean: 55%)"; 5 of 7 received bisphosphonates and 1 denosumab (PMID 40794150). In PLO, lumbar spine BMD rose "13.5 ± 8.8%" (PMID 40327138) |
| Teriparatide (PTH 1-34 analogue) | NCIT:C61966 (Teriparatide); CHEBI:135983 (teriparatide) | Used in PLO with LRP5/WNT1 variants (PMID 37614308). One OPPG adolescent: "no further fractures were observed besides the gradual rise in bone mineral density" (PMID 35993038) |
| Romosozumab (anti-sclerostin monoclonal antibody) | NCIT:C152246 (Romosozumab) | In 27 postmenopausal women with LRP5, LRP6 or WNT1 variants, lumbar spine BMD change was "ROMO = + 15.74% ± 7.63%" versus +3.97% with antiresorptives; "romosozumab was superior to established antiresorptive treatments" (PMID 41813941). However, one LRP5 patient had "5 new vertebral fractures, despite a strong increase in bone mineral density" (LS +58%) (PMID 39726666) |
| Denosumab | NCIT:C61313 (Denosumab) | Single paediatric use (PMID 40794150); its efficacy in this disease has not been characterised |
| Calcium and vitamin D supplementation | CHEBI:27300 (vitamin D) | Supportive standard of care (PMID 41517371) |
| Physiotherapy; genetic counselling | NCIT:C15302 (Physical Therapy); NCIT:C15240 (Genetic Counseling) | Supportive; no disease-specific outcome data |

- **Genotype-guided rationale:** in mice, loss of sclerostin rescues the Lrp5-null phenotype (PMID 23901037). The authors infer that patients with LRP5 loss of function "should benefit from principles antagonizing SOST/sclerostin action". A serotonin-synthesis (Tph1) inhibitor "cures the low bone mass of Lrp5-deficient mice" (PMID 21608033), but this is preclinical only.
- **Gene, cell and RNA therapy:** none.
- **Clinical trials:** I did not search for NCT trials specific to LRP5 and found none.
- **Safety:** romosozumab carries a cardiovascular-risk signal (PMID 35646527). Long-term bisphosphonates carry a risk of atypical femoral fracture (PMIDs 40821177, 37076969).

## 13. Prevention

- **Primary prevention:** none possible beyond genetic counselling and reproductive options. Prenatal or preimplantation testing is technically possible for known variants, but I found no literature on its use.
- **Secondary prevention:** cascade genotyping and DXA of relatives. This is supported by affected relatives found through segregation (PMIDs 15824851, 33118644).
- **Tertiary prevention:**
  - Early treatment; fall prevention.
  - Calcium and vitamin D sufficiency; weight-bearing exercise.
  - Pre-pregnancy assessment and monitoring for carriers. Stürznickel 2023 described "optimized management during subsequent pregnancy" in three women with a history of PLO (PMID 37614308).
  - Bisphosphonate holidays to limit the risk of atypical femoral fracture.
- **Vaccination and public-health measures:** not applicable.

## 14. Other species and natural disease

- I found no naturally occurring LRP5 osteoporosis in companion or farm animals; OMIA was not queried.
- Orthologues are conserved: mouse Lrp5 (NCBITaxon:10090 (Mus musculus)) and zebrafish lrp5 (PMID 33957005).
- There is no zoonotic relevance.

## 15. Model organisms

| Model | Phenotype and recapitulation | PMID |
|---|---|---|
| Lrp5-null mouse | "low bone mass phenotype"; reduced osteoblast proliferation; persistent embryonic eye vascularisation; "recapitulate human osteoporosis-pseudoglioma syndrome" | 11956231 |
| Lrp5 p.Val667Met knock-in mouse | "decreased BMD at the femur (p < 0.01) and lumbar spine (p < 0.01)"; altered matrix composition; retinal vessel tortuosity. Closest model of a human osteoporosis-associated variant | 37283650 |
| Osteocyte-specific inducible Lrp5 mouse | Shows Lrp5 acts locally in bone; effects in the limb but not the spine | 21602802 |
| Gut-specific Lrp5 / Tph1 mouse models | Support the serotonin hypothesis (contested) | 19041748, 20333369 |
| Sost−/−;Lrp5−/− mouse | OPPG phenotype rescued; supports sclerostin inhibition as a treatment | 23901037 |
| Zebrafish lrp5 knockout and crispants | "decreased vertebral bone volume and bone mineralization"; "reduced Wnt signaling activity"; a platform for screening candidate genes | 33957005 |

- **Limitations:** most mouse models are homozygous knockouts, so they model OPPG more closely than the heterozygous human disease. Heterozygous mice have milder phenotypes. The gut-versus-bone mechanism is still debated (PMIDs 19041748, 21602802).
- **Resources:** MGI and IMPC were not queried in this session.

---

## Sources

The main PubMed records are listed below. All other PMIDs cited inline were retrieved from PubMed in this session.

- 11719191 (Gong 2001, Cell)
- 15824851 (Hartikka 2005, JBMR)
- 22487062 (Korvala 2012, BMC Med Genet)
- 16234968 (Crabbe 2005, JBMR)
- 18349089 (van Meurs 2008, JAMA)
- 18455228 (Richards 2008, Lancet)
- 30283887 (Collet 2017, JBMR Plus)
- 33118644 (Stürznickel 2021, JBMR)
- 33939331 (Caetano da Silva 2021, MGGM)
- 35252483 (Rouleau 2022, Bone Rep)
- 39316135 (Mancini 2024, Calcif Tissue Int)
- 40794150 (Ubertini 2025, Calcif Tissue Int)
- 41843941 (Balagamage 2026, J Pediatr Endocrinol Metab)
- 41813941 (von Brackel 2026, Osteoporos Int)
- 39726666 (van Velsen 2024, JCEM Case Rep)
- 11956231 (Kato 2002, J Cell Biol)
- 19041748 (Yadav 2008, Cell)
- 21602802 (Cui 2011, Nat Med)
- 23901037 (Chang 2014, JBMR)
- 37283650 (Fabre 2023, JBMR Plus)
- 33957005 (Bek 2021, JBMR)

Web resources:
- [GARD 22031](https://rarediseases.info.nih.gov/assets/singles/22031.json)
- [MedlinePlus: juvenile primary osteoporosis](https://medlineplus.gov/genetics/condition/juvenile-primary-osteoporosis)
- [Korvala 2012, PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3374890)
- [OMIM 603506](https://view.ncbi.nlm.nih.gov/omim/603506)

Ontology IDs were checked with EBI OLS4 and the HGNC REST API.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 39 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 28 |
| Quoted claims found in source | 27 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 39 |
| On topic | 37 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39316135` *(abstract only)*: "genetic etiology … explained in about 18% of cases"
  - closest text in source: "A genetic etiology was explained in about 18% of cases, while the others remain unexplained"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0003828` - called "Variable expressivity", "Expressivity:** variable"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Orphanet:498481` (1 mention)
- `GARD:0022031` (1 mention)

49 of 52 terms resolved to a current term; the rest could not be looked up either way.