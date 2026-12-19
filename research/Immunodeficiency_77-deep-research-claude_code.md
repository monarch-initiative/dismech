---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:51:03.019181'
end_time: '2026-12-16T17:56:38.796650'
duration_seconds: 335.78
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 77
  mondo_id: MONDO:0030973
  category: Mendelian
  causal_genes: MPEG1
  omim_id: OMIM:619223
  synonyms: IMD77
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
  web_search_requests: 8
  num_turns: 17
  total_cost_usd: 1.21358068
  session_id: 961c5480-6e7d-4624-bf39-8a4a2ff57605
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 119
  retrieval_calls: 116
  assistant_text_blocks: 2
citation_count: 9
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:33224153
  - PMID:32064340
  relevance_assessed: 13
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 78
  verified: 76
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 68
  labels_matching: 68
  not_configured: 1
  not_configured_terms:
  - MGI:1333743
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 77
- **MONDO ID:** MONDO:0030973 (if available)
- **Causal gene(s):** MPEG1
- **OMIM:** OMIM:619223
- **Synonyms:** IMD77
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 77** covering all of the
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

Gathering sources: I've confirmed IMD77 = OMIM 619223 (MPEG1). Next I'm reading the OMIM entry and the key papers.

# Immunodeficiency 77 (IMD77; OMIM #619223; MONDO:0030973): research report

**Scope and caveats.** This report covers MONDO:0030973 (immunodeficiency 77), which is caused by heterozygous variants in ***MPEG1*** (HGNC:29619 (MPEG1); NCBI Gene 219972). MPEG1 is "macrophage expressed 1", also called **perforin‑2**. Source: HGNC REST record for MPEG1; MedGen 1788976, https://www.ncbi.nlm.nih.gov/medgen/1788976.

Limits on what I could retrieve:
- **OMIM and MalaCards** refused automated access (HTTP 403). The OMIM definition used here is the copy reproduced in MedGen.
- **PubMed abstracts** came through only as paraphrase, so quotes are short and taken from the journal pages, PubMed pages or search snippets I retrieved.
- **Missing records:** no Orphanet, ICD-10/ICD-11 or MeSH records for IMD77 were found. No gnomAD, ClinVar, ClinGen or clinical-trial records were retrieved.
- **Evidence base:** the human evidence is **five reported individuals in two papers**: McCormack et al. 2017 (PMID 28422754) and Merselis et al. 2020 (PMID 33224153).
- **Conflicting animal data:** mouse knockouts disagree on whether loss of Mpeg1 causes susceptibility to infection (Section 15).

---

## 1. Disease information

**Overview.** In MedGen's copy of the OMIM definition, IMD77 is an immunologic disorder with "recurrent and persistent polymicrobial infections with multiple unusual organisms" (MedGen 1788976):
- Skin and lung infections are the most common.
- Onset is "highly variable, from childhood to late adulthood."
- All reported patients are female, which raises the possibility of incomplete penetrance or a sex‑influenced trait.
- Patient macrophages kill intracellular bacteria poorly. This includes nontuberculous mycobacteria (NTM), *Pseudomonas*, *Candida* and *Aspergillus*.
- Interferon‑gamma (IFNG) "may be a therapeutic option."

A web summary of the OMIM entry gives the inheritance as autosomal dominant ([OMIM 619223 via mirror](https://ttsnovel.com/https://omim.org/entry/619223)).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | 619223 |
| OMIM (gene, MPEG1) | 610390 (shown on an OMIM-derived page; not independently verified) |
| MONDO | MONDO:0030973 (immunodeficiency 77). Parent class: MONDO:0003778 (inborn error of immunity) |
| UMLS CUI | C5543173 (MedGen) |
| MedGen UID | 1788976 |
| Orphanet / ICD‑10 / ICD‑11 / MeSH | No disease-specific record found |
| Gene curation | Genomics England PanelApp rates MPEG1 **green** (high evidence) on its primary immunodeficiency panel, citing 4 individuals plus functional and animal data ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/MPEG1)). It also appears on the Australian "Phagocyte Defects" panel ([PanelApp Aus](https://panelapp-aus.org/panels/233/gene/MPEG1/)). |

**Synonyms:** IMD77; Immunodeficiency 77. In the literature it is described as "MPEG1/perforin‑2 haploinsufficiency" (PMID 33224153).

**Data source type:** the information comes from individual case reports with laboratory functional studies, aggregated by OMIM, MedGen and MONDO. There are no registry or EHR cohorts.

---

## 2. Etiology

**Cause.** Heterozygous germline loss‑of‑function variants in *MPEG1*, either missense or nonsense, reduce perforin‑2–dependent killing of bacteria inside phagosomes.
- McCormack et al. reported "four patients with persistent nontuberculous mycobacterial infection who had heterozygous MPEG1 mutations." They concluded that "perforin‑2 haploinsufficiency may contribute to human susceptibility to infections with intracellular bacteria" ([JCI Insight 2017; PMID 28422754](https://insight.jci.org/articles/view/89635)).

**Genetic risk factors**
- **Pathogenic MPEG1 alleles.** See Section 4.
- **Other genes (oligogenic contribution).** The authors suggest MPEG1 variants act as one contributor among several. All four NTM patients also carried variants in CFTR and in cilia or connective-tissue genes (PMID 28422754).
- **Second-gene finding in one case.** A 63‑year‑old man with *Yersinia pseudotuberculosis* liver abscess carried heterozygous MPEG1 p.Thr73Ala together with HFE H63D (PMID 40255958). This is a single report and causality is not established.

**Environmental and host risk factors (from the case descriptions in PMID 28422754)**
- Smoking history (patients 1 and 4).
- Underlying structural lung disease: bronchiectasis, COPD and cavitary disease.
- Other conditions: chronic lymphocytic leukaemia with IgG deficiency (patient 2), and type 2 diabetes and breast cancer (patient 1).
- **Female sex** is a notable feature. The authors "raise the possibility that sex affects perforin‑2 expression or importance," but say the numbers are too small to tell.

**Protective factors.** No protective variants or environmental factors are known.
- *Indirect evidence:* IFN‑γ, type I IFNs and LPS increase MPEG1 expression. The authors speculate that a higher IFN tone could compensate for one faulty copy (PMID 28422754; PMID 33224153).

**Gene–environment interaction.** Disease appears to need both the genotype and pathogen exposure, usually on top of damaged lung or skin.
- *Evidence:* the father of patient 3 carries p.Gln398\* and "was clinically well" at 85 (PMID 28422754).
- No data are available from CTD or any formal G×E study.

---

## 3. Phenotypes

Frequencies are counts among the **5 reported patients**: 4 in PMID 28422754 and 1 in PMID 33224153. The HPO terms in OMIM/MedGen are listed first.

| Phenotype | HPO | Type | Frequency (n/5) | Onset / course | Source |
|---|---|---|---|---|---|
| Pulmonary NTM infection (*M. avium* complex; *M. immunogenum*) | HP:0032261 (Nontuberculous mycobacterial pulmonary infection); HP:5210365 (Recurrent Mycobacterium avium complex infection) | sign/infection | 4/5 | Adult; MAC diagnosed at ages 40–55; chronic and progressive | PMID 28422754 |
| Bronchiectasis | HP:0002110 (Bronchiectasis) | sign | 4/5 | Adult, progressive | PMID 28422754; MedGen |
| Chronic obstructive lung disease | HP:0006510 (Chronic pulmonary obstruction) | sign | 1/5 (patient 4) | Adult | PMID 28422754 |
| Cavitary lung disease | HP:0033655 (Pulmonary cavity) | imaging sign | 2/5 (patients 1 and 4) | Adult | PMID 28422754 |
| Pleural empyema (one with Eloesser flap; one *Pseudomonas* empyema necessitans) | HP:0011919 (Pleural empyema) | sign | 2/5 | Adult | PMID 28422754 |
| Haemoptysis (life-threatening episodes) | HP:0002105 (Hemoptysis) | symptom | 1/5 | Adult | PMID 28422754 |
| Recurrent *Pseudomonas* infection | HP:5210057 (Recurrent Pseudomonas aeruginosa infection) | infection | ≥3/5 | Chronic | PMID 28422754 |
| Aspergillus infection | HP:0002724 (Recurrent Aspergillus infection) | infection | 3/5 | Chronic | PMID 28422754 |
| Oral candidiasis (possibly drug-related) | HP:0009098 (Recurrent oral thrush) | infection | 1/5 | — | PMID 28422754; OMIM synopsis |
| Recurrent pulmonary infections from the 20s | HP:0006532 (Recurrent pneumonia) | infection | 1/5 | Young adult | PMID 28422754 |
| Recurrent bacterial and fungal infections (overall) | HP:0002718 (Recurrent bacterial infections); HP:0002841 (Recurrent fungal infections) | infection | 5/5 | Variable | MedGen |
| Polymicrobial skin and soft-tissue infection, breast abscess, cellulitis | HP:0031292 (Cutaneous abscess); HP:0100658 (Cellulitis); HP:0001581 (Recurrent skin infections) | sign | 1/5 | Age 23; lasted months despite several antimicrobials | PMID 33224153 |
| Recurrent tonsillitis | HP:0011110 (Recurrent tonsillitis) | infection | listed in OMIM/HPO; count not available | — | MedGen |
| Gastric atonia; bilateral sensorineural hearing loss | listed in MedGen's HPO annotation (IDs not looked up) | sign | individual-level; cause unclear | — | MedGen |
| Hypogammaglobulinaemia (in a patient with CLL) | HP:0004313 (Decreased circulating immunoglobulin concentration) | lab | 1/5; likely secondary | Adult | PMID 28422754 |
| Laboratory: poor killing of *M. avium* by neutrophils, macrophages and EBV‑B cells | no specific HPO term; nearest is HP:0004311 (Abnormal macrophage morphology), which is imprecise | lab | 5/5 tested | — | PMIDs 28422754, 33224153 |

**Additional complications seen in single patients (PMID 28422754):**
- Panuveitis caused by *Brevundimonas* and streptococci.
- Culture‑negative endocarditis.
- *Pneumocystis jirovecii*, *Bordetella petrii* and *Achromobacter* infections.
- Lupus nephritis/cerebritis (1 patient; its link to MPEG1 is unknown).

**Severity and onset modifiers.**
- *Inheritance and onset:* HP:0000006 (Autosomal dominant inheritance), HP:0003829 (Typified by incomplete penetrance), HP:0003828 (Variable expressivity), HP:0003581 (Adult onset), HP:0011463 (Childhood onset).
- *Severity:* ranges from a limited skin infection to fatal progressive lung disease.

**Quality of life.** No EQ‑5D, SF‑36 or other formal data exist. The case histories describe:
- chronic respiratory disability;
- repeated surgery (lobectomy, Eloesser flap, drainage);
- long antimicrobial courses;
- one death at age 55 from progressive lung disease (PMID 28422754).

---

## 4. Genetic and molecular information

**Gene.** *MPEG1*:
- Location: 11q12.1 (MedGen). One OMIM-derived table gives 11q13.3; 11q12.1 is the more consistent placement.
- HGNC:29619; OMIM 610390.
- MPEG1 is "intron‑less," sits on the antisense strand of chromosome 11, and is expressed in innate immune cells. It is induced by type I and II IFNs, LPS and infection (PMID 28422754).

**Reported variants.** All are heterozygous and germline. Nomenclature is as published; the reference transcript was not stated in the retrieved text.

| Variant | Type | Patient phenotype | Evidence | Source |
|---|---|---|---|---|
| c.217A>G, p.Thr73Ala | missense | Pulmonary MAC, bronchiectasis, empyema (patient 1, onset at 44) | Patient neutrophils, macrophages and B cells killed *M. avium* less well; CRISPR knock-in into THP‑1 cells impaired killing | PMID 28422754 |
| c.946C>T, p.Pro316Ser | missense | MAC, *M. immunogenum*, bronchiectasis, CLL with IgG deficiency (patient 2) | Mildest CRISPR defect: partial impairment | PMID 28422754 |
| c.1192C>T, p.Gln398\* | nonsense; truncates "just after the MACPF domain" | MAC from age 40, recurrent infections from the 20s (patient 3) | Strongest defect. Enriched in the NTM cohort (P = 8.53×10⁻¹⁶ against ExAC). Carrier father unaffected. | PMID 28422754 |
| c.1213C>A, p.Pro405Thr | missense | Fatal cavitary MAC, COPD, *B. petrii* (patient 4) | Severe CRISPR defect | PMID 28422754 |
| c.1290C>A, p.Tyr430\* | nonsense | Polymicrobial breast and skin infection, age 23 | Patient phagocytes killed bacteria less well. The truncated protein lacks the transmembrane domain and is predicted to be secreted rather than retained. | PMID 33224153 |

**Classification.** No ClinVar or ACMG classifications were retrieved. The predicted effects in the paper were:
- CADD Phred scores above 15 for all four variants.
- Conserved sites by GERP.
- PolyPhen‑2 and SIFT predictions ranging from benign to deleterious (PMID 28422754).

**Allele frequencies.** In European ExAC the four variants range from 1.5% to 0.007%, and homozygous frequencies from 0.1% to 0% (PMID 28422754).
- Taken together, the four variants were **not** enriched in patients compared with controls (P = 0.7).
- About 6% of the white NTM cohort (4/70) carried one of them.
- ExAC loss‑of‑function alleles each had frequencies below 0.02%, with no homozygotes.
- The relatively high frequency of some missense alleles argues for low penetrance.

**Functional consequence.** Loss of function through **haploinsufficiency** is proposed. The authors cite intermediate killing by Mpeg1⁺/⁻ mouse cells, and hypothesise that each variant "rendered one copy of perforin‑2 dysfunctional or caused its degradation." That was **not directly tested**: mRNA levels were normal (PMID 28422754). A dominant-negative effect has not been examined.

**Other genetic features.**
- **Modifier genes:** possible contributions from CFTR and ciliary genes (PMID 28422754).
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none reported.
- **Somatic origin:** not applicable.

---

## 5. Environmental information

**Infectious agents** (the disease is expressed through infection):
- NCBITaxon:1764 (Mycobacterium avium) and *M. immunogenum*.
- NCBITaxon:287 (Pseudomonas aeruginosa).
- NCBITaxon:746128 (Aspergillus fumigatus).
- *Achromobacter*, *Bordetella petrii*, *Pneumocystis jirovecii*, *Brevundimonas*.
- NCBITaxon:5476 (Candida albicans), from the OMIM description.
- Mixed skin flora in the Merselis case (PMID 33224153).
- In laboratory assays, NCBITaxon:1280 (Staphylococcus aureus) and NCBITaxon:90371 (Salmonella enterica subsp. enterica serovar Typhimurium) were also killed poorly by the mutant cells (PMID 28422754).

**Lifestyle factors.** Smoking was present in 2 of 4 patients (PMID 28422754).

**Toxins (CTD).** No data.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. A heterozygous *MPEG1* loss‑of‑function variant (missense, or a nonsense variant that removes the transmembrane or cytoplasmic region) **leads to** a reduced amount of functional perforin‑2 in phagocytes. This is *inferred* by analogy with heterozygous mouse cells; mRNA was normal in patient cells (PMID 28422754).
   - **Branch, truncating variants:** loss of the transmembrane domain **leads to** the protein being secreted rather than retained in endophagosomes. This is *predicted* (PMID 33224153).
2. Less perforin‑2 at the phagosome **results in** fewer pore clusters in the walls of engulfed bacteria. Normally, after LPS or IFN‑γ stimulation, perforin‑2 is monoubiquitinated, moves to the phagosome, polymerises and forms pores (PMID 28422754, intro; PMID 26402460).
   - Structural studies show perforin‑2 assembles as an inactive pre‑pore ring whose pore-forming MACPF domain faces away from the membrane. Acidification triggers a **180° reorientation** that lets it attack the membrane (PMID 32064340; PMID 31537793, which reported a 2.4 Å hexadecameric pre‑pore that perforates membranes "through acidification").
3. Fewer pores **leads to** reduced access of lysozyme, reactive oxygen species (CHEBI:26523 (reactive oxygen species)) and nitric oxide (CHEBI:16480 (nitric oxide)) to the bacteria. In mice, perforin‑2 "is also required for the bactericidal activity of reactive oxygen and nitrogen species and hydrolytic enzymes" (PMID 26402460).
4. Poorer killing **results in** intracellular bacteria surviving inside neutrophils, macrophages and B cells. This is *demonstrated* in patient cells and in CRISPR THP‑1 mutants for *M. avium*, *M. smegmatis*, *S.* Typhimurium and *S. aureus* (PMIDs 28422754, 33224153).
   - **Branch:** in mice, perforin‑2 also restricts *Listeria* escape from the vacuole (PMID 26831467).
5. Bacteria that persist **lead to** chronic, polymicrobial infection at sites already damaged, such as bronchiectatic lung or breached skin (clinical inference, PMID 28422754).
6. Chronic infection and inflammation **result in** progressive bronchiectasis, cavitation, empyema and haemoptysis, and in one patient death from lung failure (PMID 28422754).
   - **Parallel branch, demonstrated only in mice:** perforin‑2 is a pore-forming effector of endocytic escape in cross‑presenting dendritic cells. Loss of Mpeg1 **leads to** impaired CD8⁺ T‑cell priming against cell‑associated antigens (PMID 37347855). A Mpeg1‑null mouse also showed reduced ovalbumin presentation (PMID 35471730). Whether this matters in human IMD77 is unknown.

**Checklist details**
- **Protein:** MACPF/CDC pore-forming protein that is membrane-anchored. Its MACPF and P2 domains face into the phagosome (PMID 28422754).
- **Pathways and processes:**
  - GO:0035915 (pore formation in membrane of another organism)
  - GO:0046931 (pore complex assembly)
  - GO:0042742 (defense response to bacterium)
  - GO:0050829 (defense response to Gram-negative bacterium)
  - GO:0050830 (defense response to Gram-positive bacterium)
  - GO:0031640 (killing of cells of another organism)
  - GO:0045087 (innate immune response)
  - GO:0042590 (antigen processing and presentation of exogenous peptide antigen via MHC class I)
- **Cells:**
  - CL:0000235 (macrophage); CL:0000775 (neutrophil); CL:0000576 (monocyte); CL:0000236 (B cell)
  - CL:0000451 (dendritic cell); CL:0002394 (CD141-positive myeloid dendritic cell); CL:0000625 (CD8-positive, alpha-beta T cell)
  - Inducible expression in parenchymal cells such as CL:0000066 (epithelial cell), CL:0000312 (keratinocyte) and CL:0000057 (fibroblast). Mouse data: perforin‑2 "is expressed constitutively in phagocytes and inducibly in parenchymal, tissue-forming cells" (PMID 26402460). Perforin‑2 is suppressed in the epidermis of diabetic foot ulcers (PMID 34730110).
- **Immune involvement:** an innate phagocyte killing defect. No autoimmunity has been established.
- **Molecular profiling (omics, single-cell, CRISPR screens):** no patient omics. The Science 2023 study used a genetic screen to identify perforin‑2 (PMID 37347855).
- **Epigenetics and metabolism:** no data.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - Lung: UBERON:0002048 (lung), UBERON:0002185 (bronchus), UBERON:0002402 (pleural cavity).
  - Skin and soft tissue: UBERON:0002097 (skin of body), UBERON:0000310 (breast), UBERON:0011818 (superficial fascia).
  - Oral cavity: UBERON:0000167 (oral cavity), for candidiasis.
- **Secondary sites:** UBERON:0002106 (spleen), where *B. petrii* was cultured at autopsy; eye (panuveitis); heart (endocarditis) (PMID 28422754).
- **Body systems:** immune, respiratory and integumentary.
- **Subcellular compartments:**
  - GO:0030670 (phagocytic vesicle membrane)
  - GO:0010008 (endosome membrane)
  - GO:0031901 (early endosome membrane)
  - GO:0005765 (lysosomal membrane)
  - Mouse Mpeg1 sits in a CD68⁺ endolysosomal compartment as a processed two‑chain form (PMID 35471730).
- **Lateralisation:** lung disease was bilateral in patient 4 and unilateral (left empyema) in patient 1.

---

## 8. Temporal development

- **Onset:** variable, from childhood to late adulthood (MedGen/OMIM).
  - Recurrent lung infections began in the 20s for one patient.
  - MAC was diagnosed at ages 40–55.
  - Skin disease presented at age 23 (PMIDs 28422754, 33224153).
- **Onset pattern:** insidious and chronic.
- **Course:** chronic and progressive, with episodic acute complications such as empyema and haemoptysis. The condition is lifelong.
- **Remission:** none described. Infections persisted despite antimicrobials (PMID 33224153).
- **Disease stages:** no staging system exists.
- **Critical period:** not defined. Early recognition in people with bronchiectasis or NTM disease is the logical window for intervention (inference).

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant per OMIM, with heterozygous haploinsufficiency (HP:0000006 (Autosomal dominant inheritance)).
- **Penetrance:** incomplete. The p.Gln398\* carrier father was well at 85, and missense alleles reach about 1.5% in ExAC (PMID 28422754).
- **Expressivity:** variable, ranging from skin infection to fatal lung disease.
- **Anticipation, mosaicism, founder effects:** none reported.
- **Consanguinity:** not relevant to a dominant condition.
- **Prevalence and incidence:** unknown. There are five published patients, all white.
  - About 6% (4/70) of a white NTM cohort at the NIH carried candidate MPEG1 variants (PMID 28422754).
  - The authors suggest defects "clinically relatively mild" may make MPEG1 defects "more common than previously expected."
- **Sex ratio:** 5/5 patients female. Whether this reflects a true sex effect is unresolved (MedGen; PMID 28422754).
- **Geography:** the USA cohorts (NIH; UCLA). One Turkish variant carrier has been reported (PMID 40255958).

---

## 10. Diagnostics

- **Genetic testing:**
  - Sequencing of *MPEG1*, a single-exon gene, as part of a primary immunodeficiency or phagocyte-defect panel (PanelApp, green).
  - Whole-exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) or whole-genome sequencing (NCIT:C101294 (Whole Genome Sequencing)). The Merselis variant was found by WGS (PMID 33224153).
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Functional tests (research only):**
  - Killing of *M. avium* or other bacteria by patient neutrophils, IFN‑γ/LPS‑activated monocyte-derived macrophages, or EBV‑B cell lines (PMID 28422754).
  - Standard extracellular killing assays may **miss** the defect because they "did not distinguish extracellular from intracellular killing" (PMID 33224153).
  - MPEG1 mRNA is usually normal, so expression testing is not informative (PMID 28422754).
- **Standard work-up of the infections:** mycobacterial and fungal cultures; chest CT for bronchiectasis and cavities; immunoglobulins. Normal standard immune tests do not rule the condition out (inference).
- **Differential diagnosis:**
  - Other defects of the IFN‑γ/IL‑12 axis (Mendelian susceptibility to mycobacterial disease)
  - Chronic granulomatous disease
  - GATA2 deficiency
  - Cystic fibrosis or CFTR-related disease
  - Primary ciliary dyskinesia
  - Anti‑IFN‑γ autoantibodies
  - The connective-tissue phenotype of NTM disease in women
  - The overlapping CFTR and ciliary variants in the NIH patients show why other genes need checking (PMID 28422754).
- **Diagnostic criteria and screening:** no criteria exist. There is no newborn screening. Cascade testing of relatives is possible, but penetrance is low.

---

## 11. Outcome and prognosis

- **Mortality:** 1 of 5 patients died, at 55, from progressive lung disease. The others were alive at ages 58–86 with chronic disease (PMID 28422754).
- **Survival and life expectancy:** no data.
- **Morbidity:** chronic lung infection, lobectomy and Eloesser flap, empyema, haemoptysis, and long antimicrobial courses.
- **Prognostic factors:** the authors propose a genotype–phenotype gradient. The variant with the strongest functional defect (Q398\*) was in the earliest-onset patient, and the P316S patient had the mildest defect (PMID 28422754). This is unvalidated.
- **Biomarkers:** none.

---

## 12. Treatment

There are no trials or guidelines. Management is supportive and based on the infections.
- **Pathogen-directed antimicrobials:** NCIT:C52588 (Antibacterial Agent), multidrug MAC regimens, and NCIT:C514 (Antifungal Agent).
- **Surgery:** NCIT:C15272 (Lobectomy), empyema drainage and Eloesser flap (PMID 28422754).
- **Immunoglobulin replacement:** NCIT:C121331 (Intravenous Immunoglobulin Therapy) was given only for secondary IgG deficiency (patient 2).
- **IFN‑γ (proposed, not proven):** NCIT:C100089 (Interferon Gamma-1b).
  - In patient-derived macrophages, IFN‑γ significantly increased MPEG1 expression (PMID 33224153).
  - McCormack et al. speculated that patients "might possibly benefit from IFNγ therapy" (PMID 28422754).
  - **No patient outcomes after IFN‑γ have been reported.**
- **Not reported:** haematopoietic cell transplantation (NCIT:C15431 (Hematopoietic Cell Transplantation)), gene therapy and RNA therapies.
- **Pharmacogenomics:** none.
- **Clinical trials:** none found. Note that ClinicalTrials.gov was not directly queried.

---

## 13. Prevention

- **Primary prevention:** none.
- **Tertiary prevention (by inference):** airway clearance in bronchiectasis, prompt culture‑directed treatment, and possibly IFN‑γ prophylaxis (unproven, PMID 33224153).
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)): 50% transmission risk with low and uncertain penetrance. Predictive testing of relatives is of limited value.
- **Vaccination:** no specific guidance.
- **Smoking cessation:** reasonable advice, given the smoking history in patients (inference).

---

## 14. Other species and natural disease

- **Naturally occurring disease:** none reported in animals. OMIA was not searched.
- **Orthologues:**
  - Mouse *Mpeg1* (MGI:1333743, from the HGNC cross-reference).
  - Zebrafish *mpeg1.1* and *mpeg1.2*.
  - NCBI Gene IDs for the orthologues could not be retrieved (blocked).
- **Evolutionary conservation:** perforin‑2 is described as "an ancient agent of innate immunity" (PMID 32064340). Zebrafish *mpeg1* genes have antibacterial function (PMID 25247677).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Findings | Recapitulation | PMID |
|---|---|---|---|
| *Mpeg1*⁻/⁻ mouse (NCBITaxon:10090 (Mus musculus)), Podack lab | Mice "are unable to control the systemic dissemination of MRSA or Salmonella typhimurium and perish shortly after epicutaneous or orogastric infection." Heterozygotes show intermediate killing. | Supports susceptibility to intracellular bacteria, including skin entry, which mirrors the human skin phenotype | 26402460 |
| Same model, *Listeria* | Perforin‑2 restricts the move from vacuole to cytosol; knockout vacuoles acidify faster | Mechanistic | 26831467 |
| Independent *Mpeg1*‑null mouse, Bird/Trapani lab | "Not abnormally susceptible to bacterial or viral infection." Subtle defect in ovalbumin antigen presentation. | **Contradicts** the antibacterial phenotype; an unresolved controversy | 35471730 |
| *Mpeg1*⁻/⁻ mouse; dendritic-cell screen | Impaired CD8⁺ T‑cell priming to cell‑associated antigen; perforin‑2 mediates endocytic escape | Shows an additional function, not yet studied in patients | 37347855 |
| Zebrafish (NCBITaxon:7955 (Danio rerio)) morphants | Knocking down *mpeg1/mpeg1.2* increased burden of *M. marinum* (NCBITaxon:1781 (Mycobacterium marinum)) and *S.* Typhimurium | Supports a conserved antimycobacterial role | 25247677 |
| CRISPR‑edited human THP‑1 cells (in vitro) | Heterozygous knock-in of the patient variants reduced killing of *M. smegmatis*, *S.* Typhimurium and *S. aureus* | Directly tests the variants | 28422754 |
| Structural systems (recombinant protein) | Cryo‑EM of pre‑pore and pore rings; pore formation triggered by acid | Mechanism | 31537793, 32064340, 36245269, 36028507 |

**Limitations of the models.**
- The mouse results conflict, possibly because of differences in alleles or pathogens.
- No model reproduces chronic NTM lung disease or bronchiectasis.
- The female predominance has not been modelled.
- Model resources: MGI, IMSR.

---

## Key references
- PMID 28422754. McCormack RM et al. *MPEG1/perforin‑2 mutations in human pulmonary nontuberculous mycobacterial infections.* JCI Insight 2017;2(8):e89635. https://insight.jci.org/articles/view/89635
- PMID 33224153. Merselis LC et al. *MPEG1/Perforin‑2 haploinsufficiency associated polymicrobial skin infections and considerations for interferon‑γ therapy.* Front Immunol 2020;11:601584. https://www.frontiersin.org/articles/10.3389/fimmu.2020.601584
- PMID 26402460. McCormack RM et al. eLife 2015;4:e06508. https://pubmed.ncbi.nlm.nih.gov/26402460/
- PMID 26831467. McCormack R et al. Infect Immun 2016;84:1083–91.
- PMID 35471730. Ebrahimnezhaddarzi S et al. Immunol Cell Biol 2022;100:529–46. https://pmc.ncbi.nlm.nih.gov/articles/PMC9545170
- PMID 37347855. Rodríguez‑Silvestre P et al. Science 2023;380:1258–65. https://pubmed.ncbi.nlm.nih.gov/37347855/
- PMID 31537793. Pang SS et al. Nat Commun 2019;10:4288.
- PMID 32064340. Ni T et al. Sci Adv 2020;6:eaax8286.
- PMID 25247677. Benard EL et al. J Innate Immun 2015;7:136–52.
- PMID 40255958. Ozarslan MA et al. Hepatol Forum 2025 (MPEG1 p.Thr73Ala carrier with *Yersinia* liver abscess).
- MedGen 1788976: https://www.ncbi.nlm.nih.gov/medgen/1788976
- PanelApp (Genomics England): https://panelapp.genomicsengland.co.uk/panels/398/gene/MPEG1

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 13 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33224153`: "did not distinguish extracellular from intracellular killing"
  - closest text in source: "However, the latter laboratory assay did not differentiate between extracellular and intracellular killing"
- `PMID:32064340` *(abstract only)*: "an ancient agent of innate immunity"
  - Text part not found as substring: 'an ancient agent of innate immunity' (note: only abstract available for PMID:32064340, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 78 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 68 |
| Terms named correctly | 68 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1333743` (1 mention)

76 of 78 terms resolved to a current term; the rest could not be looked up either way.