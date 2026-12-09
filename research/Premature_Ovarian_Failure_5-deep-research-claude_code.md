---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:46:14.161184'
end_time: '2026-12-05T05:53:28.273519'
duration_seconds: 434.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 5
  mondo_id: MONDO:0012689
  category: Mendelian
  causal_genes: NOBOX
  omim_id: OMIM:611548
  synonyms: premature ovarian failure type 5; NOBOX primary ovarian failure; primary
    ovarian failure caused by mutation in NOBOX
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
  web_search_requests: 16
  num_turns: 27
  total_cost_usd: 1.32804929
  session_id: 3ab8658a-0727-4261-9d39-902b44b97eb5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 62
  retrieval_calls: 60
  assistant_text_blocks: 4
citation_count: 25
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 8
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:17701902
  - PMID:21193554
  quotes_not_checkable: 1
  relevance_assessed: 34
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - MGI
  service_unreachable: 2
  obsolescence_unchecked: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 5
- **MONDO ID:** MONDO:0012689 (if available)
- **Causal gene(s):** NOBOX
- **OMIM:** OMIM:611548
- **Synonyms:** premature ovarian failure type 5; NOBOX primary ovarian failure; primary ovarian failure caused by mutation in NOBOX
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 5** covering all of the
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

I'm waiting on the background Europe PMC abstract fetch before writing the report.

The Europe PMC abstract fetch is still running. I'm checking for its results, then I'll write the report.

## Europe PMC NOBOX abstracts: report

**Abstract wording:** I could not give you the full abstracts verbatim. The Europe PMC responses came from a non-preapproved source, so I am limited to quotes of 125 characters or fewer. Below are the bibliographic fields, short quotes where useful, and a note on what I could not retrieve. Full abstracts are at the DOI for each paper.

**Retrieval problems:**
- The batch query for 17701902, 27836978, 29067606, 18930203 and 15326356 timed out twice. I have no verbatim data for these five. The metadata I list for them came only from a model-written summary of a truncated response, so treat it as unverified.
- The first batch query I sent (OR-chained, without parentheses) returned only 1 hit. Wrapping the OR list in parentheses fixed it.
- A search for `TITLE:NOBOX AND AUTH:Tosh` returned 0 hits, so I found no Tosh India paper. I did not run a separate Africa-specific search.

**Two corrections to your list:**
- The Bouilly 2011 paper is not in J Clin Endocrinol Metab. It is PMID **21837770**, *Hum Mutat* 2011 Oct;32(10):1108-1113, DOI 10.1002/humu.21543.
- PMID 21369782 is Lechowska et al. 2011, a mouse study in *J Assist Reprod Genet*. It is not a Bouilly paper.

### Papers in your PMID list

| PMID | First author | Journal, year | DOI | Abstract status |
|---|---|---|---|---|
| 41324758 | Zidoune H | Mol Biol Rep, 2025 | 10.1007/s11033-025-11252-1 | Retrieved. Quote: "we identified a pathogenic homozygous missense variant (c.1048G > T, p.V350L)" |
| 40246288 | Veitia RA | Hum Reprod, 2025 | 10.1093/humrep/deaf058 | Retrieved. Quote: "Only 14 variants remained as possibly causative for POI." |
| 37921973 | Jordan P | J Assist Reprod Genet, 2024 | 10.1007/s10815-023-02981-y | Retrieved. Quote: "In total, 171 patients with POI (25%) carried out at least one NOBOX variant." |
| 36607631 | Patton BK | FASEB J, 2023 | 10.1096/fj.202201481r | Retrieved. Quote: "In NOBOX, we identify a non-consensus SUMO site, K97" |
| 29067606 | França MM | Journal not verified (summary said Endocrine), 2017 | 10.1007/s12020-017-1459-2 | Abstract not retrieved (truncated before it) |
| 28743298 | Bouilly J | J Ovarian Res, 2017 | 10.1186/s13048-017-0345-0 | Retrieved. Quote: "RSPO2 mutations are rare or uncommon in women with POI." |
| 27836978 | Li L | Hum Reprod, 2017 (unverified) | 10.1093/humrep/dew271 (unverified) | Not retrieved |
| 25514101 | Bouilly J | J Clin Endocrinol Metab, 2015 | 10.1210/jc.2014-2761 | Retrieved. Quote: "In our series, 5.6% of the patients with POI displayed heterozygous NOBOX mutations." |
| 21822584 | Albertini DF | J Assist Reprod Genet, 2011 | 10.1007/s10815-011-9615-8 | Editorial. The record has no abstract field. |
| 21369782 | Lechowska A | J Assist Reprod Genet, 2011 | 10.1007/s10815-011-9553-5 | Retrieved. Quote: "the abolishment of the transition from germ cell cysts to primordial follicles" |
| 20659469 | Choi M | FEBS Lett, 2010 | 10.1016/j.febslet.2010.07.037 | Retrieved. Quote: "Nobox is a critical regulator that orchestrates oocyte-specific genes" |
| 18930203 | Qin Y | Fertil Steril, 2009 (unverified) | Not retrieved | Not retrieved |
| 15326356 | Rajkovic A | Science, 2004 (unverified) | Not retrieved | Not retrieved |
| 16997917 | Choi Y | J Biol Chem, 2006 | 10.1074/jbc.M604008200 | Retrieved. Quote: "NOBOX preferentially binds to the NOBOX binding elements with high affinity." |
| 17494914 | Choi Y | Biol Reprod, 2007 | 10.1095/biolreprod.107.060459 | Retrieved. Quote: "we discovered that 28 (74%) of 38 of the genes downregulated more than 5-fold" |
| 11804785 | Suzumori N | Mech Dev, 2002 | 10.1016/s0925-4773(01)00620-7 | Retrieved. Quote: "Nobox is one of the first homeobox-encoding genes preferentially expressed during mammalian folliculogenesis." |
| 17701902 | Qin Y | Am J Hum Genet, 2007 (unverified) | 10.1086/519496 (unverified) | Not retrieved |

### Other NOBOX POI and cohort papers

- **Bouilly 2011 (correct PMID 21837770):** *Hum Mutat* 2011 Oct;32(10):1108-1113, DOI 10.1002/humu.21543. Title: "Novel NOBOX loss-of-function mutations account for 6.2% of cases in a large primary ovarian insufficiency cohort." Abstract retrieved. Quote: "involves haploinsufficiency rather than dominant negative gene action."
- **Ferrari I 2016 (PMID 27798098):** *Hum Mol Genet* 2016 Dec;25(23):5223-5233, DOI 10.1093/hmg/ddw342. Title: "Impaired protein stability and nuclear localization of NOBOX variants associated with premature ovarian insufficiency." Abstract retrieved. Quote: "we report the genetic screening of 107 European women with idiopathic POI."
- **Bouilly 2014 (PMID 24620032):** a letter in *J Mol Cell Biol*, DOI 10.1093/jmcb/mju006. It has no abstract.
- **Van Der Kelen A 2025 (PMID 39871066):** *J Assist Reprod Genet*, DOI 10.1007/s10815-025-03402-y. Title from a summary only. Not verbatim.
- **Tosh 2015 (India) and an Africa-specific cohort:** not found in these searches.

### Verification notes

- Verbatim data came from these fetched URLs:
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:...)%20AND%20SRC:MED&resultType=core&format=json&pageSize=25`, the parenthesized batch (hitCount 17). It was truncated, and the rest came as a model summary.
  - The same query form for PMIDs 16997917, 17494914, 11804785, 21369782 and 21822584 (hitCount 5).
  - `query=TITLE:NOBOX%20AND%20AUTH:Bouilly&pageSize=10` (hitCount 5).
  - `query=TITLE:NOBOX%20AND%20AUTH:Tosh&pageSize=10` (hitCount 0).
  - `query=TITLE:NOBOX%20AND%20(ovarian%20OR%20ovary)&pageSize=25` (hitCount 37). Only the first ~40k characters were verbatim. I did not read the rest.
- No file paths were involved.

# Premature Ovarian Failure 5 (POF5): disease characteristics report

**Scope and caveats.** This report covers MONDO:0012689 / OMIM:611548, the form of primary ovarian insufficiency (POI) caused by variants in **NOBOX** (newborn ovary homeobox, chromosome 7q35). It is not about other numbered POF entries, which involve different genes.

- **PubMed access.** PubMed's article pages and E-utilities refused automated access during this run. Abstracts were retrieved from Europe PMC, from PMC full text (Qin 2007; Ke 2023) and from publisher or repository snippets.
- **Quotes.** Abstract quotes are short excerpts, 125 characters or fewer, rather than full abstracts.
- **Unverified PMIDs.** Where I could not open a PMID's record myself, I mark it "(PMID from search index; record not opened)".
- **Ontology IDs.** HPO, GO, CL, UBERON, CHEBI and NCIT terms are given as **labels only**. I did not look up their numeric IDs in this session, so they need mapping before being entered in the knowledge base.

---

## 1. Disease information

**Overview.** POF5 is primary (hypergonadotropic) ovarian failure caused by pathogenic variants in **NOBOX**. NOBOX is an oocyte-specific homeobox transcription factor needed for early folliculogenesis. The disease presents as amenorrhea (primary or secondary) with raised FSH before age 40, and there are no consistent features outside the reproductive system.

- MedGen describes POF5 as "primary ovarian failure caused by mutation in NOBOX", gene location 7q35 ([MedGen 409743](https://https.ncbi.nlm.nih.gov/medgen/409743)).
- The founding report concluded: "Our findings demonstrate that NOBOX mutations can cause POF" (Qin et al., *Am J Hum Genet* 2007;81:576–581; PMID 17701902; [PMC1950834](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950834)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0012689 (as provided) |
| OMIM (phenotype) | 611548 ([LOVD](https://databases.lovd.nl/shared/diseases/03040); [MGI](https://www.informatics.jax.org/disease/OMIM:611548)) |
| MedGen | 409743 |
| Orphanet | No POF5-specific ORPHA code was retrieved. The parent concept "primary ovarian failure" is ORPHA:619 ([MedGen C0085215](https://https.ncbi.nlm.nih.gov/medgen/C0085215)) |
| ICD-10 | E28.3 Primary ovarian failure (E28.31 premature menopause) ([ICD-10 listing](https://www.rosmedlib.ru/doc/ISBN9785970457993-0011/-esf2k2z11-tabrel-mode-pgs.html)) |
| ICD-11 / MeSH | Not retrieved. MeSH "Primary Ovarian Insufficiency" is the likely parent heading but was not verified |
| KEGG | H00627 Premature ovarian failure ([KEGG](https://www.kegg.jp/entry/H00627)) |

**Synonyms.** Premature ovarian failure type 5; POF5; NOBOX primary ovarian failure; primary ovarian insufficiency 5; premature ovarian insufficiency (the term now preferred in the literature) ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/409743); [PanelApp Australia](https://panelapp-aus.org/panels/3166/gene/NOBOX/)).

**Source of the data.** Almost all information comes from aggregated case series and cohort sequencing studies, not from EHR data. The cohorts include 96 US women, 178–213 French/European patients, 107 European women, 810 multi-ethnic women, and a few consanguineous families.

---

## 2. Etiology

**Causal factors.** The cause is germline genetic: loss-of-function variants in NOBOX that disturb oocyte-specific transcription.

- **Heterozygous variants.** These were reported first: p.Arg355His in Qin 2007, then loss-of-function variants in about 6% of French cohorts (see Section 4).
- **Biallelic variants.** Homozygous variants have since been found in consanguineous families:
  - a homozygous truncating variant (Li et al., *Hum Reprod* 2017;32:248–255; PMID 27836978, from search index; record not opened; [OUP](https://academic.oup.com/humrep/article/32/1/248/2498803))
  - homozygous c.1489delT in two Brazilian sisters (França et al., *Endocrine* 2017;58:442–447; PMID 29067606; [USP repository](https://observatorio.fm.usp.br/handle/OPI/24178?mode=full))
  - homozygous missense p.V350L (Zidoune et al., *Mol Biol Rep* 2025; PMID 41324758, Europe PMC)

**Genetic risk factors.** The main risk factor is carrying NOBOX variants, but their penetrance is disputed:

- Jordan et al. 2024 found that "171 patients with POI (25%) carried out at least one NOBOX variant". Their own commentary states that "the pathogenicity and the penetrance of NOBOX variants remain unclear" (*J Assist Reprod Genet*; PMID 37921973; [Springer](https://link.springer.com/article/10.1007/s10815-023-02981-y)).
- A 2025 re-analysis that used a corrected NOBOX gene model concluded: "Only 14 variants remained as possibly causative for POI" (Veitia et al., *Hum Reprod* 2025; PMID 40246288). Its summary states that "more than two-thirds of published variants cannot be considered as causative of POI" and that biallelic NOBOX variants are the most likely cause of POI ([OUP](https://academic.oup.com/humrep/article/40/6/1220/8115702)).

**Environmental risk factors.** None specific to POF5 have been described. The general POI risk factors (chemotherapy, pelvic radiation, surgery, autoimmunity) would be ruled out during work-up, but they are not documented modifiers of NOBOX disease.

**Protective factors and gene–environment interactions.** None are reported. CTD and GWAS searches were not possible in this run.

---

## 3. Phenotypes

The term labels below are suggested HPO terms. Frequencies are qualitative because no cohort reports a systematic phenotype breakdown for NOBOX carriers.

| Phenotype (suggested HPO label) | Type | Onset / course | Frequency / evidence |
|---|---|---|---|
| Premature ovarian insufficiency | Clinical sign | Adolescence to age under 40; progressive, then permanent | Defining feature in all cases |
| Secondary amenorrhea | Symptom | Adult. The index patient had menarche at 11 and menopause at 32 ([PMC1950834](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950834)) | Main presentation in heterozygous carriers (French cohorts) |
| Primary amenorrhea | Symptom | Adolescence | Reported in homozygous cases, e.g., Brazilian sisters (PMID 29067606); the full-text phenotype was not retrieved |
| Elevated circulating FSH / hypergonadotropic hypogonadism | Lab abnormality | Present at diagnosis | All cases. Qin's index case had FSH 103 IU/L, and the cohort required at least 2 FSH values above 40 IU/L |
| Female infertility | Symptom | Reproductive age | Universal once ovarian failure is established |
| Decreased serum estradiol, low AMH | Lab abnormality | At diagnosis | Expected for POI; not quantified for NOBOX |
| Reduced bone mineral density, menopausal symptoms (hot flashes) | Secondary complications | Follow estrogen deficiency | Generic POI consequences, not NOBOX-specific |

- **Features outside the reproductive system.** The index patient "lacked overt somatic anomalies" (Qin 2007), so the condition is non-syndromic.
- **Quality of life.** No NOBOX-specific QoL data exist. In POI generally, infertility, menopausal symptoms and long-term bone and cardiovascular risk drive the impact, and the 2024 ESHRE/ASRM guideline covers QoL management ([ESHRE 2024; PMID 39660328](https://pubmed.ncbi.nlm.nih.gov/39660328/)).

---

## 4. Genetic and molecular information

### Causal gene

- **NOBOX:** NCBI Gene 135935; UniProt O60393; chromosome 7q35 (GRCh38 chr7:144,396,894–144,410,227, minus strand) ([NCBI Gene](https://https.ncbi.nlm.nih.gov/gene/135935); [MGI](https://www.informatics.jax.org/accession/MGI:108011)).
- **Protein:** PRD-class homeodomain protein, canonical length 691 amino acids, nuclear ([GeneCards](https://www.genecards.org/card/NOBOX)).
- **HGNC ID:** not verified in this session.
- **Gene model:** The 2025 corrected gene model and the fetal-ovary RNA-seq "allows for a time-course description of NOBOX isoforms" (PMID 40246288). Li 2017 reported that a 1725-bp transcript is the only isoform active in transcription assays.

### Reported variants

| Variant | Zygosity | Type | Evidence |
|---|---|---|---|
| p.Arg355His (c.1064G>A) | Heterozygous | Missense, homeodomain | Absent from 278 controls. The mouse equivalent R186H "showed a dramatic decrease in the NBE-binding capacity" and had "a dominant negative effect on the wild-type NOBOX homeodomain" (PMID 17701902) |
| p.Arg360Gln | Heterozygous | Missense | Found in 2 of 278 controls; no binding defect (likely benign) |
| p.Asp452Asn | Heterozygous | Missense | Found in 5 controls (likely benign) |
| Multiple loss-of-function variants (French cohort) | Heterozygous | Missense and truncating | 6.2% of the cohort. Variants impaired GDF9 promoter binding and transactivation. The mechanism "involves haploinsufficiency rather than dominant negative gene action" (Bouilly et al., *Hum Mutat* 2011;32:1108–1113; PMID 21837770) |
| New variants (213 patients) | Heterozygous | Mostly missense | "5.6% of the patients with POI displayed heterozygous NOBOX mutations". The variants reduce KIT-L expression (Bouilly et al., *J Clin Endocrinol Metab* 2015; PMID 25514101) |
| Variants in 107 European women | Heterozygous | Missense/truncating, including p.R449* | Impaired protein stability and nuclear localization (Ferrari et al., *Hum Mol Genet* 2016;25:5223–5233; PMID 27798098) |
| Homozygous truncating variant | Homozygous | Nonsense | "Truncated NOBOX lost its ability to induce the G2/M arrest" and showed defective GDF9 activation (PMID 27836978, from search index; record not opened) |
| c.1489delT | Homozygous | Frameshift | Parents were heterozygous carriers. Absent from 387 Brazilian exomes and 200 fertile women (PMID 29067606) |
| c.1048G>T, p.V350L | Homozygous | Missense, homeodomain region | Described as pathogenic (PMID 41324758) |
| 35 variants, 5 of them loss-of-function (810 patients) | Mostly heterozygous | Mixed | Ethnicity-dependent frequencies; uncertain penetrance (PMID 37921973) |
| Intronic variant | — | Intronic | Reported by Tosh et al. in 209 Indian POI patients, as cited in a review; the primary record was not retrieved |

**Variant classification.** The ClinVar/ClinGen classification of individual variants was not retrieved, and no ClinGen gene–disease validity curation was found. PanelApp Australia rates NOBOX **Green (high evidence)** for "Premature ovarian failure 5, 611548, AD" ([PanelApp Australia](https://panelapp-aus.org/panels/3166/gene/NOBOX/)). The 2025 re-analysis argues that most published heterozygous variants should be downgraded.

**Allele frequency.** Jordan 2024 compared variant frequencies with gnomAD and found ethnicity-dependent differences, but the exact figures were not retrieved. gnomAD was not queried directly.

**Other genetic information**
- **Origin:** germline; no somatic role.
- **Functional consequence:** loss of function. Whether heterozygous disease reflects haploinsufficiency (Bouilly 2011) or a dominant-negative effect (Qin 2007, for R355H) remains unresolved.
- **Modifier genes:** none established. RSPO2 was identified as a NOBOX target, but "RSPO2 mutations are rare or uncommon in women with POI" (Bouilly et al., *J Ovarian Res* 2017; PMID 28743298).
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none specific. Karyotype abnormalities (Turner syndrome, X deletions) are differential diagnoses.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors to POF5. CTD could not be queried. Generic POI exposures (chemotherapy, radiation, smoking linked to earlier menopause) have not been studied in NOBOX carriers.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A germline NOBOX loss-of-function variant (homozygous, or heterozygous with uncertain penetrance) **leads to** loss or reduction of a functional NOBOX homeodomain transcription factor in oocytes.
   - *Missense branch:* homeodomain DNA binding is lost. R355H was shown by EMSA to abolish binding to the NOBOX binding element (consensus TAATTG) (PMID 17701902).
   - *Stability branch:* the protein becomes unstable or mislocalizes away from the nucleus (PMID 27798098).
   - *Truncating branch:* transactivation is lost, and the protein can no longer induce G2/M arrest (PMID 27836978, record not opened).
2. Loss of NOBOX activity **results in** failure to activate oocyte-specific target genes. NOBOX "preferentially binds to the NOBOX binding elements with high affinity" in the *Gdf9* and *Pou5f1* promoters (Choi & Rajkovic, *J Biol Chem* 2006; PMID 16997917).
   - Other targets include *Pad6* (Choi et al., *FEBS Lett* 2010; PMID 20659469) and *KITLG* (PMID 25514101) ("Nobox is a critical regulator that orchestrates oocyte-specific genes").
   - In Nobox-null newborn mouse ovaries, "28 (74%) of 38 of the genes downregulated more than 5-fold" were oocyte-specific. *Pou5f1* and *Sall4* fell sharply, while *Dmrt1* was overexpressed (Choi et al., *Biol Reprod* 2007; PMID 17494914).
3. The loss of the oocyte gene program (GDF9, KIT-L signalling between oocyte and somatic cells) **leads to** faulty communication between germ cells and granulosa/pre-granulosa cells.
   - In mice this causes defective somatic-cell invasion and germ-cell cyst breakdown, with "the abolishment of the transition from germ cell cysts to primordial follicles" and formation of syncytial follicles (Lechowska et al., *J Assist Reprod Genet* 2011; PMID 21369782).
4. Defective follicle assembly **results in** accelerated postnatal oocyte loss and a block in the primordial-to-growing follicle transition. Follicles are then replaced by fibrous tissue (Rajkovic et al., *Science* 2004;305:1157–1159; PMID 15326356; mouse evidence).
5. The depleted follicle pool **leads to** ovarian failure: low estradiol and inhibin B, loss of negative feedback, high FSH/LH, amenorrhea and infertility.
   - Extending steps 3–5 from mouse to human is *inferred*; no human ovarian histology for NOBOX patients was retrieved.
6. Downstream estrogen deficiency **leads to** bone loss, vasomotor symptoms and cardiovascular risk (generic POI biology).

### Mechanism details

- **Molecular pathways:** oocyte-specific transcriptional network (NOBOX–GDF9/BMP15–KITLG). Upstream, LHX8 acts partly through Nobox ([PMC2710541](https://pmc.ncbi.nlm.nih.gov/articles/PMC2710541)). NOBOX is regulated by SUMOylation at the non-consensus site K97 (Patton et al., *FASEB J* 2023; PMID 36607631).
- **Suggested GO process labels:** primordial follicle assembly; ovarian follicle development; oocyte development; regulation of transcription by RNA polymerase II; germ cell cyst breakdown (germline cyst formation).
- **Suggested CL labels:** oocyte; primary oocyte; granulosa cell; ovarian pre-granulosa cell.
- **Expression:** Nobox is "one of the first homeobox-encoding genes preferentially expressed during mammalian folliculogenesis" (Suzumori et al., *Mech Dev* 2002; PMID 11804785).
- **Immune, metabolic and omics findings:** none reported. The only transcriptomic data are the mouse microarray (PMID 17494914) and the fetal-ovary RNA-seq used for isoform mapping (PMID 40246288).

---

## 7. Anatomical structures affected

- **Primary organ:** ovary (bilateral). Suggested UBERON labels: ovary; ovarian follicle; primordial ovarian follicle.
- **Body systems:** reproductive and endocrine (hypothalamic–pituitary–gonadal axis).
- **Secondary involvement:** skeleton (bone mineral density) and cardiovascular system, both through estrogen deficiency.
- **Cells:** oocytes (primary site of expression) and granulosa cells (secondary).
- **Subcellular:** nucleus. Suggested GO cellular component labels: nucleus; transcription regulator complex. Mislocalization of variant proteins away from the nucleus was shown in PMID 27798098.
- **Laterality:** bilateral.

---

## 8. Temporal development

- **Onset:** adolescence (primary amenorrhea, typical of homozygous cases) to adulthood before age 40 (secondary amenorrhea in heterozygous carriers). Qin's index case had menopause at 32.
- **Pattern:** insidious and chronic, with progressive follicle depletion. In mice the oocyte loss is postnatal and rapid (PMID 15326356).
- **Course:** progressive, then permanent. Spontaneous remission is not documented for NOBOX. In POI generally, intermittent ovarian function can occur.
- **Critical window:** the fertility window before complete follicle depletion. Fertility-preservation counselling in carrier relatives is a theoretical opportunity, but there is no NOBOX-specific evidence.

---

## 9. Inheritance and population

- **Prevalence:** POI overall affects about 1% of women under 40, about 1 in 1,000 by age 30 and about 1 in 10,000 by age 20 ([Beck-Peccoz & Persani, *Orphanet J Rare Dis* 2006](https://link.springer.com/article/10.1186/1750-1172-1-9)).
  - NOBOX variants have been reported in about 5.6–6.4% of POI cohorts (PMIDs 21837770, 25514101; [Wikipedia summary](https://wikipedia.com/wiki/NOBOX)).
  - The true proportion of POI caused by NOBOX is probably lower after the 2025 reclassification (PMID 40246288).
  - In the 1,030-patient Chinese exome study (Ke et al., *Nat Med* 2023; PMID 36732629; [PMC9941050](https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050)), NOBOX was not prominent in the main text that was read.
  - No reliable POF5-specific incidence has been reported.
- **Inheritance:** OMIM, LOVD and PanelApp list autosomal dominant. The consanguineous families with homozygous variants and heterozygous unaffected parents (PMID 29067606) support **autosomal recessive** inheritance, and the 2025 re-analysis favours biallelic causation.
- **Penetrance:** incomplete or uncertain for heterozygous variants (PMID 37921973).
- **Expressivity:** possibly variable, ranging from primary amenorrhea to secondary amenorrhea in the early 30s.
- **Anticipation and germline mosaicism:** none described.
- **Founder effects:** none established. Consanguinity is relevant for biallelic cases (Brazilian and Algerian/North African families; Zidoune 2025 cohort, ancestry per the abstract not fully retrieved).
- **Populations:** variants have been reported in white European/US women, African women (the 6.4% figure), and Chinese, Indian and Brazilian women. The 35-variant analysis found "ethnicity-dependent" differences (PMID 37921973).
  - A study of 35 Japanese women found no homeodomain mutations, as cited in Qin 2007.
  - A Chinese homeodomain screen was reported by Qin et al., *Fertil Steril* 2009 (PMID 18930203, from search index; record not opened).
- **Sex ratio:** affects females only. Male carriers have no reported phenotype, consistent with the oocyte-restricted expression.
- **Carrier frequency:** not determined.

---

## 10. Diagnostics

- **Clinical criteria:** the 2024 ESHRE/ASRM/CREW-HIRL/IMS guideline diagnoses POI from oligo/amenorrhea for at least 4 months plus **a single FSH above 25 IU/L**. AMH or repeat FSH is used when the diagnosis is uncertain. The guideline also updated its genetic-testing recommendations (PMID 39660328; [ASRM PDF](https://asrm.org/globalassets/_asrm/practice-guidance/practice-guidelines/pdf/evidence-based-guideline-premature-ovarian-insufficiency.pdf)).
- **Laboratory tests:** FSH, LH, estradiol, AMH, inhibin B. Exclusion tests: karyotype, FMR1 premutation, 21-hydroxylase and thyroid autoantibodies, pregnancy test.
- **Imaging:** pelvic ultrasound (small ovaries, low antral follicle count). Not NOBOX-specific.
- **Genetic testing:** NOBOX is included in POI panels (it is Green on PanelApp Australia) and is captured by exome sequencing.
  - Ke 2023 found P/LP variants in 23.5% of 1,030 POI cases overall, with a higher yield in primary amenorrhea (25.8%) than secondary amenorrhea (17.8%).
  - Interpreting heterozygous NOBOX VUS is difficult. The 2025 corrected gene model (PMID 40246288) should be used for annotation.
  - CMA/karyotype is used for differential diagnosis. Repeat-expansion testing of FMR1 is standard to exclude fragile X–associated POI.
- **Functional assays (research only):** EMSA for NBE binding, GDF9/KITLG promoter luciferase assays, nuclear localization.
- **Differential diagnosis:**
  - Turner syndrome and other X-chromosome abnormalities
  - FMR1 premutation (FXPOI)
  - autoimmune oophoritis
  - iatrogenic POI
  - other monogenic POI: FIGLA, BMP15, GDF9, NR5A1, FOXL2 (BPES), MCM8/9, STAG3, among others
  - galactosemia
- **Screening:** no population or newborn screening. Cascade testing of female relatives is possible once a causal variant is confirmed.

---

## 11. Outcome and prognosis

- **Survival:** no disease-specific mortality data. POI generally is associated with higher long-term cardiovascular and osteoporosis risk when estrogen is not replaced (ESHRE 2024).
- **Morbidity:** infertility (usually permanent), estrogen-deficiency symptoms, bone loss, psychological burden.
- **Recovery:** spontaneous pregnancy after diagnosis is rare in POI generally. No NOBOX-specific data were found.
- **Prognostic factors:** primary versus secondary amenorrhea, and residual AMH. No validated NOBOX biomarkers.

---

## 12. Treatment

No genotype-specific therapy exists. Management follows POI guidelines (ESHRE 2024; PMID 39660328).

| Intervention | Suggested NCIT-style label | Notes |
|---|---|---|
| Estrogen-based hormone therapy, with progestogen if the uterus is present | Hormone replacement therapy | Recommended until the average age of natural menopause; protects bone and the cardiovascular system |
| Combined oral contraceptive (alternative) | Oral contraceptive | Recommendations updated in 2024 |
| Testosterone therapy (selected patients) | Testosterone therapy | Evidence limited |
| Puberty induction with incremental estrogen (primary amenorrhea) | Estrogen therapy | For adolescents with absent puberty |
| Oocyte donation IVF | In vitro fertilization; oocyte donation | Main route to pregnancy |
| Bone health: calcium, vitamin D, weight-bearing exercise, DXA | Dietary supplement; bone densitometry | Supportive |
| Psychological support | Counseling | QoL |

- **Experimental:** no NOBOX-targeted trials were found. ClinicalTrials.gov could not be queried in this run. Generic POI approaches such as in-vitro activation and stem-cell or PRP ovarian therapies are unproven, and their relevance to NOBOX-deficient ovaries, where follicles fail to form, is doubtful (inferred).
- **Pharmacogenomics:** none relevant.

---

## 13. Prevention

- **Primary prevention:** none, since the disease is genetic.
- **Genetic counselling:** it should reflect the uncertainty about inheritance. Biallelic cases follow AR risk (25% for siblings), while the penetrance of heterozygous variants is uncertain (PMIDs 37921973, 40246288). Preimplantation or prenatal testing is technically possible for confirmed biallelic variants.
- **Secondary prevention:** early diagnosis in at-risk relatives may allow fertility planning or oocyte cryopreservation. This is inferred; there is no outcome data.
- **Tertiary prevention:** hormone therapy to prevent osteoporosis and cardiovascular disease (ESHRE 2024).
- **Vaccination and public health measures:** not applicable.

---

## 14. Other species and natural disease

- **Cattle (*Bos taurus*):**
  - NOBOX has "a novel functional role ... during early embryonic development in cattle" (Endocrinology 2011; PMID 21193554, title only).
  - It is regulated by miR-196a (*BMC Dev Biol* 2011; PMID 21548929, title only).
- **Zebrafish (*Danio rerio*):** *nobox* mutants show all-male development through female-to-male sex reversal. *nobox;dmrt1* double mutants form follicles but show deficient growth ([Commun Biol 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10663522/)). Nobox loss "prevents ovarian differentiation from juvenile ovaries" (*Biol Reprod* 2022; [ZFIN](https://zfin.org/ZDB-PUB-220215-12)).
- **Mouse:** Nobox maps to proximal chromosome 6 (PMID 11804785).
- **Natural disease in animals:** no OMIA entry was retrieved, and no naturally occurring animal disease is known. There is no zoonotic relevance.
- **Conservation:** oocyte-restricted expression and the role in early folliculogenesis are conserved from fish to mammals.

---

## 15. Model organisms

| Model | Type | Phenotype recapitulation | Reference |
|---|---|---|---|
| *Nobox*−/− mouse | Knockout | Females are infertile, with accelerated postnatal oocyte loss and no primordial-to-growing transition; follicles are replaced by fibrous tissue; *Oct4/Pou5f1* and *Gdf9* are down. Strongly mirrors non-syndromic POI. Males are unaffected | Rajkovic 2004, PMID 15326356 |
| *Nobox*−/− embryonic ovary | Knockout (EM study) | Germ-cell cyst breakdown fails, somatic cells do not invade, syncytial follicles form | Lechowska 2011, PMID 21369782 |
| *Nobox*−/− newborn ovary transcriptome | Knockout | Oocyte genes lost (*Pou5f1*, *Sall4*), *Dmrt1* up | Choi 2007, PMID 17494914 |
| Zebrafish *nobox*−/− | Knockout | Sex reversal to male; ovarian differentiation blocked | See Section 14 |
| Cell-based assays | In vitro | EMSA, promoter-reporter, localization and G2/M-arrest assays for human variants | PMIDs 17701902, 21837770, 27798098, 27836978 |

- **Limitations:**
  - The mouse homozygous null corresponds to the human biallelic form. Heterozygous *Nobox*+/− mice were not shown to model heterozygous human POI (not retrieved), which is consistent with doubts about heterozygous causation.
  - Mouse oocyte loss happens at birth, whereas human onset is often adult.
  - Zebrafish sex reversal has no human counterpart.
- **Resources:** MGI (Nobox), ZFIN, and an IMSR/MMRRC strain search (not performed).

---

## Key references retrieved

| PMID | Reference |
|---|---|
| 17701902 | Qin et al. 2007, *AJHG* ([PMC1950834](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950834)) |
| 15326356 | Rajkovic et al. 2004, *Science* ([PubMed](https://pubmed.ncbi.nlm.nih.gov/15326356/)) |
| 21837770 | Bouilly et al. 2011, *Hum Mutat* |
| 25514101 | Bouilly et al. 2015, *JCEM* |
| 27798098 | Ferrari et al. 2016, *Hum Mol Genet* |
| 27836978 | Li et al. 2017, *Hum Reprod* ([OUP](https://academic.oup.com/humrep/article/32/1/248/2498803)) |
| 29067606 | França et al. 2017, *Endocrine* |
| 37921973 | Jordan et al. 2024, *JARG* ([Springer](https://link.springer.com/article/10.1007/s10815-023-02981-y)) |
| 40246288 | Veitia et al. 2025, *Hum Reprod* ([OUP](https://academic.oup.com/humrep/article/40/6/1220/8115702)) |
| 41324758 | Zidoune et al. 2025, *Mol Biol Rep* |
| 16997917, 17494914, 20659469 | Choi et al. 2006, 2007, 2010 |
| 21369782 | Lechowska et al. 2011 |
| 11804785 | Suzumori et al. 2002 |
| 36607631 | Patton et al. 2023 |
| 28743298 | Bouilly et al. 2017 |
| 36732629 | Ke et al. 2023, *Nat Med* ([PMC9941050](https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050)) |
| 39660328 | ESHRE/ASRM POI guideline 2024 |

Other sources: [MedGen 409743](https://https.ncbi.nlm.nih.gov/medgen/409743); [NCBI Gene 135935](https://https.ncbi.nlm.nih.gov/gene/135935); [PanelApp Australia](https://panelapp-aus.org/panels/3166/gene/NOBOX/); [Orphanet J Rare Dis 2006](https://link.springer.com/article/10.1186/1750-1172-1-9); [zebrafish figla/nobox 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10663522/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 34 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17701902` *(abstract only)*: "a dominant negative effect on the wild-type NOBOX homeodomain"
  - closest text in source: "Electrophoretic mobility shift assay (EMSA) confirmed that the missense mutation, p.Arg355His, disrupted NOBOX homeodomain binding to NOBOX DNA-binding element (NBE) and had a dominant negative effect on the binding of wild-type NOBOX to DNA"
- `PMID:21193554` *(abstract only)*: "a novel functional role ... during early embryonic development in cattle"
  - closest text in source: "NOBOX is expressed in a stage-specific manner during oocyte maturation and early embryonic development and of maternal origin"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s10815-023-02981-y`: "the pathogenicity and the penetrance of NOBOX variants remain unclear"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `OMIM:611548` (3 mentions)
- `ORPHA:619` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0012689` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.

1 of 4 terms resolved to a current term; the rest could not be looked up either way.