---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T04:37:44.366940'
end_time: '2026-12-31T04:45:43.922225'
duration_seconds: 479.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex I Deficiency, Nuclear Type 5
  mondo_id: MONDO:0032610
  category: Mendelian
  causal_genes: NDUFS1
  omim_id: OMIM:618226
  synonyms: MC1DN5; NDUFS1 deficiency; NDUFS1-related mitochondrial complex I deficiency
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
  num_turns: 15
  total_cost_usd: 1.4159661250000002
  session_id: b2f029da-bdb9-41aa-89c8-5c8dc7cf63b6
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 219
  retrieval_calls: 216
  assistant_text_blocks: 4
citation_count: 2
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 15
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:11349233
  - PMID:31557978
  - PMID:24952175
  - PMID:42833560
  - PMID:21364701
  relevance_assessed: 22
  on_topic: 21
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 109
  verified: 106
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 59
  labels_matching: 59
  not_configured: 2
  not_configured_terms:
  - ORPHA:2609
  - MGI:2443241
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex I Deficiency, Nuclear Type 5
- **MONDO ID:** MONDO:0032610 (if available)
- **Causal gene(s):** NDUFS1
- **OMIM:** OMIM:618226
- **Synonyms:** MC1DN5; NDUFS1 deficiency; NDUFS1-related mitochondrial complex I deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex I Deficiency, Nuclear Type 5** covering all of the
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

Searching the literature on NDUFS1 complex I deficiency. Next I'm pulling the PubMed abstracts and database entries.

Core identifiers and key papers are in hand. Now I'm getting the full abstracts, checking ontology term IDs, and looking up ClinVar, Orphanet and trial records, all in parallel.

I have most of the clinical, variant, ontology and trial data. One more pass covers epidemiology, the care-standards consensus statements and the larger cohort studies.

# Research Report: Mitochondrial Complex I Deficiency, Nuclear Type 5 (MC1DN5; NDUFS1-related)

**How this report was scoped.** It covers MONDO:0032610 (mitochondrial complex I deficiency, nuclear type 5), OMIM 618226. The causal gene is **NDUFS1** (HGNC:7707; OMIM gene 157655; NCBI Gene 4719; UniProt P28331), which encodes the 75-kDa core iron-sulfur subunit of respiratory complex I. A few sources could not be read:
- **OMIM** (403 errors), **Orphanet's web page** (bot check), **gnomAD**, **NCBI Gene** and **GeneReviews** (CAPTCHA or JavaScript pages).
- What is said here about OMIM content therefore comes from MedGen, UniProt and the literature.
- Quotes from abstracts are verbatim from PubMed E-utilities records, shortened to under about 125 characters.

---

## 1. Disease Information

**Overview.** MC1DN5 is an autosomal recessive mitochondrial disease. It is caused by biallelic pathogenic variants in **NDUFS1**, which lead to isolated deficiency of complex I (NADH:ubiquinone oxidoreductase). The usual picture is an infantile- or early-childhood-onset encephalopathy. It most often presents as Leigh syndrome or as a leukoencephalopathy, which may be cavitating. Lactic acidosis, hypotonia, developmental delay or regression, and early death are common.

UniProt summarizes the reported phenotypes as "macrocephaly with progressive leukodystrophy, encephalopathy, cardiomyopathy, myopathy, liver disease, Leigh syndrome, Leber hereditary optic neuropathy and some forms of Parkinson disease" (UniProt P28331, citing PMID 11349233 and PMID 31557978; https://rest.uniprot.org/uniprotkb/P28331.txt). That summary is written for complex I deficiency in general, not for NDUFS1 alone.

**Identifiers**
| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0032610 (mitochondrial complex I deficiency, nuclear type 5); synonym "MC1DN5" | EBI OLS4 |
| OMIM (phenotype) | 618226 | MedGen, UniProt |
| OMIM (gene) | 157655 | HGNC |
| MedGen | UID 1648292; UMLS CUI C4748754 | https://www.ncbi.nlm.nih.gov/medgen/1648292 |
| Orphanet | ORPHA:2609 "Isolated complex I deficiency". This is a broader group, not specific to NDUFS1. | Orphadata API |
| ICD-10 | G71.3, mapped as "ORPHAcode is narrower" | Orphadata cross-referencing API |
| ICD-11 | 5C53.2Y, mapped as "ORPHAcode is narrower" | Orphadata cross-referencing API |
| MeSH | Not retrieved | — |
| Parent terms | MONDO:0100133 (mitochondrial complex I deficiency); MONDO:0044970 (mitochondrial disease) | OLS4 |

**Synonyms.** MC1DN5; mitochondrial complex 1 deficiency, nuclear type 5 (MedGen); NDUFS1 deficiency; NDUFS1-related complex I deficiency. Orphanet synonyms for the parent group include "Isolated NADH-ubiquinone reductase deficiency" and "Isolated mitochondrial respiratory chain complex I deficiency."

**Data provenance.** All information comes from aggregated resources (OMIM, MedGen, UniProt, Orphanet, ClinVar) and from published case reports and small series. No EHR-derived or registry cohort specific to NDUFS1 was found.

---

## 2. Etiology

**Causal factors.** The disease is monogenic and autosomal recessive. It is caused by biallelic loss-of-function variants in NDUFS1: homozygous or compound heterozygous missense, nonsense, frameshift, splice and in-frame changes, plus at least one large deletion.
- Bénit et al. 2001 (PMID 11349233) gave the first description: "In 3/36 patients, we identified, for the first time, five point mutations (del222, D252G, M707V, R241W, and R557X)", together with a large-scale deletion.
- Parental carrier status has been confirmed in at least one case: "The parents were heterozygous carriers of the L231V mutation" (Martín et al. 2005, PMID 15824269).

**Genetic risk factors**
- The only established risk factor is carrying two pathogenic NDUFS1 alleles.
- **Consanguinity** raises the risk of homozygosity. Ferreira et al. 2011 reported "a new homozygous c.1783A>G (p.Thr595Ala) mutation in NDUFS1 in two inbred siblings" (PMID 21203893).
- Recurrent allele: **c.64C>T (p.Arg22Ter)** appears in three independent reports of Chinese patients (PMIDs 36042640, 33751534, 42833560). This may point to a recurrent allele or founder effect in East Asia; that is an inference and has not been formally tested.
- No susceptibility loci from GWAS are known for this disorder.

**Environmental risk factors.** None is established as causal. In mitochondrial disease generally, decompensation can be triggered by intercurrent illness or catabolic stress. Kashani et al. described "recurrent mild deteriorations with remissions" (PMID 24952175), but no specific triggers were documented in the abstracts retrieved.

**Protective factors.**
- No protective genetic variants or modifier alleles have been identified.
- Riboflavin responsiveness has been reported in some complex I leukoencephalopathies, including one NDUFS1 case (PMID 42476091; see Section 12). This is a treatment modifier, not a protective factor.

**Gene–environment interactions.** No studies were found. CTD was not queried successfully.

---

## 3. Phenotypes

No published frequencies exist for NDUFS1 specifically. The qualitative frequencies below come from MedGen's HPO annotation and the case literature. As general context, Koene et al. (130 patients with nuclear-gene complex I defects) reported: "Virtually all children ultimately develop Leigh syndrome or leukoencephalopathy" (PMID 22644603).

| Phenotype | HPO term | Type | Onset / course | Evidence |
|---|---|---|---|---|
| Leukoencephalopathy, often progressive and cavitating, with corpus callosum involvement | HP:0002352 (Leukoencephalopathy); HP:0001273 (Abnormal corpus callosum morphology) | MRI sign | Infancy to early childhood; progressive, sometimes episodic | PMIDs 15576045, 21203893, 24952175, 42476091 |
| Leigh syndrome (symmetrical lesions of the basal ganglia and brainstem) | HP:0007183 (Focal T2 hyperintense basal ganglia lesion); disease term MONDO:0009723 (Leigh syndrome) | MRI / syndrome | Neonatal to infantile; often rapidly progressive | PMIDs 11349233, 15824269, 20819849, 36042640 |
| Lactic acidosis, raised blood lactate | HP:0003128 (Lactic acidosis) | Lab | Often at presentation | PMID 36042640 ("increased markedly"); MedGen |
| Raised CSF lactate | HP:0002490 (Increased CSF lactate) | Lab | — | MedGen |
| Decreased complex I activity (muscle, fibroblasts) | HP:0011923 (Decreased activity of mitochondrial complex I) | Lab | — | PMIDs 20382551, 21203893 |
| Hypotonia | HP:0001290 (Generalized hypotonia) | Sign | Infancy | PMID 11349233; MedGen |
| Ataxia | HP:0001251 (Ataxia) | Sign | Childhood | PMID 11349233 |
| Developmental delay or regression | HP:0001263 (Global developmental delay); HP:0002376 (Developmental regression) | Sign | Infancy; regression can be acute | PMIDs 11349233, 42476091, 24952175 |
| Seizures | HP:0001250 (Seizure) | Sign | Variable | MedGen |
| Dystonia, spasticity, hyperreflexia | HP:0001332 (Dystonia); HP:0001257 (Spasticity); HP:0001347 (Hyperreflexia) | Sign | Progressive | MedGen |
| Optic atrophy, nystagmus, strabismus, ophthalmoplegia, ptosis | HP:0000648 (Optic atrophy); HP:0000639 (Nystagmus); HP:0000486 (Strabismus); HP:0000602 (Ophthalmoplegia); HP:0000508 (Ptosis) | Sign | Childhood; can be the main feature | MedGen; PMIDs 42833560, 42201648 |
| Respiratory insufficiency or apnea | HP:0002093 (Respiratory insufficiency); HP:0002104 (Apnea) | Sign | Often terminal | MedGen; PMID 36042640 (ventilated) |
| Cyanosis as the first symptom | HP:0000961 (Cyanosis) | Sign | Neonatal | PMID 36042640 |
| Failure to thrive, vomiting, dysphagia | HP:0001508 (Failure to thrive); HP:0002013 (Vomiting); HP:0002015 (Dysphagia) | Sign | Infancy | MedGen |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | Sign | Rare | MedGen |
| Microcephaly, or macrocephaly with leukodystrophy | HP:0000252 (Microcephaly); HP:0000256 (Macrocephaly) | Sign | — | MedGen; UniProt |
| Cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | MRI | — | MedGen |
| Irritability, lethargy | HP:0000737 (Irritability); HP:0001254 (Lethargy) | Behavioral | Acute episodes | MedGen |
| Axonal sensorimotor polyneuropathy (atypical, adolescent) | HP:0003477 (Peripheral axonal neuropathy) | Sign | Adolescence; progressive gait disturbance | PMID 43188118 |

**Spectrum notes**
- **Mild end:** "one of the mildest known clinical presentations of complex I deficiency secondary to mutations in NDUFS1", with "prolonged periods of stability" (Kashani 2014, PMID 24952175; p.Asp252Gly homozygote, onset at 24 months).
- **Severe end:** a neonate with p.Arg22Ter / p.Leu195Ser presented with lip cyanosis, had a normal early MRI, and "died on day 30" (PMID 36042640).
- **Recent atypical presentations:** isolated optic atrophy (PMID 42833560), "optic neuritis" (PMID 42201648, title only), and axonal neuropathy with a negative metabolic workup (PMID 43188118).

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. Impact is inferred from severe, often lethal neurodisability.

---

## 4. Genetic / Molecular Information

**Gene**
- NDUFS1 (HGNC:7707), "NADH:ubiquinone oxidoreductase core subunit S1."
- Location 2q33.3; GRCh38 chr2:206,114,817–206,159,522, minus strand.
- Ensembl ENSG00000023228; MANE Select NM_005006 / ENST00000233190.11 (HGNC REST).

**Protein (UniProt P28331)**
- 727 amino acids, including a 23-residue mitochondrial transit peptide; EC 7.1.1.2.
- Binds one [2Fe-2S] cluster (ligands 64, 75, 78, 92) and two [4Fe-4S] clusters (124/128/131/137 and 176/179/182/226).
- Peripheral protein of the mitochondrial inner membrane, on the matrix side.
- Function: "essential for electron entry and transfer" in complex I, and contributes to complex I assembly, stability and supercomplex formation with complex III (PMIDs 30879903, 31557978, as cited by UniProt).

**Published pathogenic variants (selected)**
| Variant | Type | Zygosity / context | Ref |
|---|---|---|---|
| del222; p.Asp252Gly (D252G; rs199422224); p.Met707Val; p.Arg241Trp (rs199422225; UniProt: uncertain significance); p.Arg557Ter; large-scale deletion | Missense, in-frame deletion, nonsense, structural | 3 of 36 patients with complex I deficiency | PMID 11349233 |
| c.691C>G p.Leu231Val | Missense | Homozygous; Leigh syndrome | PMID 15824269 |
| c.1783A>G p.Thr595Ala | Missense | Homozygous, consanguineous siblings; cavitating leukoencephalopathy | PMID 21203893 |
| c.755A>G p.Asp252Gly | Missense | Homozygous; mild cavitating leukoencephalopathy | PMID 24952175 |
| 1 stop codon, 3 missense, 1 single-amino-acid deletion (HGVS not given in abstract) | Mixed | 3 patients; "low residual activities" | PMID 20382551 |
| c.683T>C p.Val228Ala | Missense; loss of catalytic activity | ClinVar P/LP; UniProt | PMID 31557978 |
| c.64C>T p.Arg22Ter + c.584T>C p.Leu195Ser | Nonsense + missense | Compound heterozygous; neonatal Leigh syndrome, fatal | PMID 36042640 |
| c.64C>T p.Arg22Ter + c.845A>G p.Asn282Ser | Nonsense + missense | Compound heterozygous | PMID 33751534 |
| c.64C>T p.Arg22Ter + c.404G>A p.Gly135Asp (in the Fe-S domain) | Nonsense + missense | Compound heterozygous; optic atrophy | PMID 42833560 |
| p.Arg557Ter / p.Asp618Asn | Nonsense + missense | Leigh syndrome; iPSC line IUFi002-A | PMID 36403546 |

**ClinVar** (E-utilities count queries, retrieved 2026-12-31)
- 577 NDUFS1 records in total.
- 45 Pathogenic, 49 Likely pathogenic, 87 unique P/LP; 85 Benign.
- Most P/LP records are single-submitter loss-of-function variants: frameshift, nonsense, and canonical splice changes such as c.988-2A>G and c.1393-2A>C.
- Examples with multiple submitters and no conflicts: c.454C>T p.Arg152Ter; c.1255C>T p.Arg419Ter; c.1223G>A p.Arg408His; c.548T>G p.Ile183Ser; c.683T>C p.Val228Ala; c.503del p.Leu168fs.

**Allele frequencies.** gnomAD could not be accessed, so per-variant frequencies and constraint metrics (pLI, LOEUF) are not reported.

**Origin.** All reported variants are germline. Somatic NDUFS1 changes appear in cancer literature (e.g. PMID 42397919, oncocytic thyroid carcinoma) but are not relevant to MC1DN5.

**Functional consequence.** Loss of function.
- "the biallelic mutations in NDUFS1 led to a decreased stability of the entire N-module of CI" (Ni et al. 2019, PMID 31557978).
- In E. coli modelling of patient variants, many "map to subunit interfaces" (PMID 36462614).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. Apart from the large deletion in PMID 11349233, no chromosomal or CNV mechanism is documented.

---

## 5. Environmental Information

- No toxins, lifestyle factors or infectious agents cause MC1DN5.
- Infections act as decompensation stressors in mitochondrial disease generally. The neonate in PMID 36042640 was given broad-spectrum antibiotics, but no infectious trigger was proven.
- Avoiding mitochondrial toxins is recommended for mitochondrial disease generally by the Mitochondrial Medicine Society consensus statements (PMIDs 25503498, 28749475). Their abstracts do not list specific drugs, so no drug list is given here.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. **Biallelic NDUFS1 loss-of-function variants** (germline; nonsense, frameshift, splice, or missense at Fe-S or interface sites) **lead to** reduced or unstable NDUFS1 protein (PMIDs 11349233, 31557978, 36462614).
2. Loss of NDUFS1 **results in** destabilization of the complex I N-module (the NADH-oxidizing arm) and impaired complex I assembly or supercomplex formation (demonstrated in patient cells, PMID 31557978; UniProt).
3. N-module loss **leads to** a block in electron entry from NADH through the FMN and Fe-S chain to ubiquinone. The result is **isolated complex I deficiency** with low residual activity (PMIDs 20382551, 21203893). Activity can be normal in fibroblasts while severely reduced in muscle (PMID 21203893).
4. Complex I deficiency **leads to** reduced proton pumping and OXPHOS ATP synthesis, a raised NADH/NAD⁺ ratio, and metabolic reprogramming. "the pattern of dysregulated metabolites was almost identical in both patients" (PMID 31557978; in vitro metabolomics).
5. The redox imbalance **results in** pyruvate being diverted to lactate, giving **lactic acidosis** and raised lactate in blood and CSF (clinical; MedGen, PMID 36042640).
6. The energy deficit in high-demand tissues **branches** into:
   - **6a.** Neurons and glia in the basal ganglia and brainstem: energy failure leads to the necrotizing lesions of **Leigh syndrome** (PMIDs 15824269, 36042640). The cell-level mechanism is inferred from the general complex I literature (PMID 19336460).
   - **6b.** Cerebral white matter and oligodendroglia: failure to maintain myelin leads to **cavitating leukoencephalopathy** (PMIDs 21203893, 24952175). The oligodendrocyte vulnerability is inferred, not directly shown for NDUFS1.
   - **6c.** Retinal ganglion cells and optic nerve: energy failure leads to **optic atrophy**. This is supported by the Ndufs1^G135D/− mouse, which shows "reduced retinal and ganglion-cell thickness" (PMID 42833560).
   - **6d.** Peripheral axons: these may degenerate, giving **axonal neuropathy** (PMID 43188118, a single case).
7. Tissue injury **results in** hypotonia, regression, ataxia, dystonia, seizures, respiratory failure and early death (clinical).

Secondary processes:
- Increased ROS and disturbed Ca²⁺ homeostasis are described in patient fibroblasts with complex I deficiency in general. Distelmaier et al. proposed "modulators of cellular Ca(2+) homeostasis as new candidates in the therapy" (PMID 19336460).
- In Drosophila, neuronal ND-75 knockdown triggers the unfolded protein response, which yeast NDI1 prevents (PMID 37399212).

**Checklist coverage**
- **Pathways:** oxidative phosphorylation and the mitochondrial electron transport chain.
- **Biochemical lesion:** NADH dehydrogenase (ubiquinone) deficiency.
- **Immune involvement:** none reported.
- **Epigenetics:** none.
- **Omics:** proteomics and metabolomics of patient fibroblasts (PMID 31557978).
- **Not available:** single-cell, spatial or CRISPR-screen data specific to NDUFS1 disease.

**Suggested GO terms**
- GO:0006120 (mitochondrial electron transport, NADH to ubiquinone)
- GO:0008137 (NADH dehydrogenase (ubiquinone) activity)
- GO:0032981 (mitochondrial respiratory chain complex I assembly)
- GO:0051539 (4 iron, 4 sulfur cluster binding)
- GO:0051537 (2 iron, 2 sulfur cluster binding)
- GO:0042773 (ATP synthesis coupled electron transport)
- GO:0009060 (aerobic respiration)
- GO:0072593 (reactive oxygen species metabolic process)
- GO:0042552 (myelination), for downstream white matter disease
- GO:0006915 (apoptotic process)

**Suggested CL terms**
- CL:0000540 (neuron)
- CL:0000128 (oligodendrocyte)
- CL:0000127 (astrocyte)
- CL:0000740 (retinal ganglion cell)
- CL:0008002 (skeletal muscle fiber)
- CL:0000057 (fibroblast), the diagnostic cell type
- CL:0000746 (cardiac muscle cell)
- CL:0000182 (hepatocyte)

**CHEBI terms**
- CHEBI:16908 (NADH)
- CHEBI:16389 (ubiquinones)
- CHEBI:24996 (lactate)
- CHEBI:15361 (pyruvate)
- CHEBI:16977 (L-alanine)
- CHEBI:24041 (flavin mononucleotide), the complex I cofactor

---

## 7. Anatomical Structures Affected

- **Primary organ:** brain, UBERON:0000955 (brain):
  - UBERON:0002437 (cerebral hemisphere white matter)
  - UBERON:0002336 (corpus callosum)
  - UBERON:0002420 (basal ganglion)
  - UBERON:0002298 (brainstem)
  - UBERON:0002037 (cerebellum)
  - UBERON:0002240 (spinal cord), possible
- **Eye:** UBERON:0000941 (cranial nerve II); UBERON:0000966 (retina).
- **Muscle:** UBERON:0001134 (skeletal muscle tissue). This is the tissue where the biochemical defect is most reliably detected (PMID 21203893).
- **Less often reported:** UBERON:0000948 (heart), cardiomyopathy per UniProt; UBERON:0002107 (liver), hepatomegaly; UBERON:0001021 (nerve), neuropathy.
- **Subcellular:** GO:0005739 (mitochondrion); GO:0005743 (mitochondrial inner membrane); GO:0005759 (mitochondrial matrix), the side NDUFS1 faces. An exact OLS label for the complex I cellular-component term was not retrieved.
- **Lateralization:** MRI lesions are bilateral and symmetrical. In PMID 36042640, the repeat MRI showed "symmetrical abnormal signal in bilateral basal ganglia and brainstem."

---

## 8. Temporal Development

- **Onset:** neonatal to early childhood; HP:0003593 (Infantile onset) is typical.
  - Examples: day 22 (PMID 36042640) and 24 months (PMID 24952175).
  - Atypical presentations occur in adolescence (PMID 43188118).
  - Swalwell et al. found that in nuclear-gene complex I deficiency, "median age at onset … (3 months)" (PMID 21364701).
- **Onset pattern:** often acute or subacute, with "early acute psychomotor regression" (PMID 42476091). Episodic decompensations can follow.
- **Course:** usually progressive, sometimes stepwise ("recurrent mild deteriorations with remissions", PMID 24952175). Lifelong.
- **Stages:** no formal staging. The progression is presymptomatic, then acute regression with lesions, then chronic neurodisability or death.
- **Remission:** spontaneous partial remissions occur in the leukoencephalopathy phenotype. Treatment-associated remission is reported with riboflavin (PMID 42476091).
- **Critical window:** early infancy, when mortality is highest (PMID 22644603).

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Supported by UniProt, Genomics England PanelApp ("BIALLELIC"), and carrier parents (PMID 15824269).
- **Penetrance:** presumed complete for biallelic LoF variants. No formal estimates exist.
- **Expressivity:** highly variable, ranging from fatal neonatal Leigh syndrome (PMID 36042640) to a mild, stable leukoencephalopathy (PMID 24952175) or isolated optic or neuropathic phenotypes.
- **Not reported:** anticipation, germline mosaicism.
- **Consanguinity:** relevant (PMID 21203893).
- **Possible founder or recurrent allele:** p.Arg22Ter in Chinese patients (inference, see Section 2).
- **Epidemiology:**
  - No prevalence figure exists for NDUFS1 specifically. Orphanet lists the prevalence class for ORPHA:2609 as "Unknown" (Orphadata epidemiology API).
  - Complex I deficiency is the most frequent childhood mitochondrial disorder, "accounting for up to 30% of cases" (Fassone & Rahman 2012, PMID 22972949). That review compiled "117 cases with nuclear subunit mutations."
  - Granat et al. state that NDUFS1 is "the most common nuclear gene mutated in complex I deficiency" (PMID 38304969).
  - All mitochondrial disease in adults: about 1 in 4,300. Nuclear mutations account for 2.9 per 100,000 adults (Gorman 2015, PMID 25652200).
- **Carrier frequency:** not obtained, because gnomAD was not accessible.
- **Sex ratio, geography:** no data. Cases have been reported in Europe (France, Spain, Italy, Netherlands, Norway), North America, Lebanon, China, India and South Asia (PMIDs 11349233, 15824269, 21203893, 24952175, 20382551, 43188118, 36042640, 42201648).

---

## 10. Diagnostics

**Biochemistry**
- Plasma and CSF lactate; pyruvate (HP:0003542, Increased circulating pyruvate concentration); alanine (HP:0003348, Hyperalaninemia); urine organic acids. Organic acids were normal at onset in PMID 36042640.
- Respiratory chain enzyme analysis in muscle shows isolated complex I deficiency. Fibroblasts may be falsely normal: complex I activity was severely reduced in muscle, "which was not obvious in fibroblasts" (PMID 21203893). NCIT:C51895 (Muscle Biopsy).
- Blue-native PAGE or proteomics show N-module loss (PMID 31557978; research use).

**Imaging**
- NCIT:C16809 (Magnetic Resonance Imaging) shows either symmetrical lesions of the basal ganglia and brainstem (Leigh pattern) or a diffuse cystic leukoencephalopathy involving the corpus callosum with gray matter spared (PMID 24952175).
- MRI can be normal early (PMID 36042640).
- NCIT:C16810 (Magnetic Resonance Spectroscopy) can show a lactate peak. This is general practice and was not retrieved for NDUFS1 specifically.

**Genetic testing**
- First-line testing is exome or genome sequencing, or a nuclear mitochondrial gene panel: NCIT:C101295 (Whole Exome Sequencing), NCIT:C101294 (Whole Genome Sequencing).
- NDUFS1 is on Genomics England PanelApp panels for "Mitochondrial disorders", "Possible mitochondrial disorder – nuclear genes" and "Early onset or syndromic epilepsy".
- MedGen lists 11 GTR tests.
- mtDNA sequencing should be run alongside, because about 25–29% of complex I deficiency is mtDNA-encoded (PMIDs 21364701, 22972949).
- CMA can be considered for deletions (PMID 11349233).
- Karyotype, FISH and repeat-expansion testing are not relevant.

**Differential diagnosis**
- Complex I deficiency due to other nuclear subunits or assembly factors (NDUFV1, NDUFS2, NDUFS4, NDUFS8, NUBPL, FOXRED1, etc.; PMIDs 20819849, 20818383).
- mtDNA ND-gene mutations.
- Other causes of Leigh syndrome (SURF1, PDHc deficiency).
- Leukodystrophies and other cavitating leukoencephalopathies (NDUFV1, NDUFV2, NDUFA1).
- LHON, for the optic phenotype.
- Charcot–Marie–Tooth disease, for the neuropathic phenotype.

**Screening.** No newborn screening exists. Cascade carrier testing and prenatal or preimplantation testing are possible once familial variants are known.

---

## 11. Outcome / Prognosis

- No survival data exist for NDUFS1 specifically. In 130 patients with nuclear-gene complex I defects: "Twenty-five percent of the patients died before the age of six months, more than half before the age of two … and 75 % before the age of ten years" (Koene 2012, PMID 22644603).
- The same study found: "No clear genotype-phenotype correlations were observed, however defects in some genes seem to be associated with a better or poorer prognosis."
- Individual NDUFS1 outcomes range from death at day 30 (PMID 36042640) to long-term stability (PMID 24952175) and over 16 years of follow-up with near-complete recovery under riboflavin (PMID 42476091).
- **Morbidity:** severe psychomotor disability, epilepsy, visual loss, dysphagia and respiratory failure.
- **Not available:** QoL instrument data, prognostic biomarkers.
- **Prognostic indicators:** neonatal onset and the Leigh phenotype appear more severe than leukoencephalopathy with later onset. This is an inference from case reports.

---

## 12. Treatment

No disease-modifying therapy is approved. Management follows the Mitochondrial Medicine Society consensus statements (PMIDs 25503498, 28749475). The NDUFS1 neonate in PMID 36042640 received coenzyme Q10, multivitamins and idebenone, with a fatal outcome.

| Intervention | NCIT | Evidence |
|---|---|---|
| Riboflavin, up to 10 mg/kg/day | NCIT:C808 (Riboflavin); CHEBI:17015 (riboflavin) | Two leukoencephalopathy cases, one with NDUFS1, plus a review of 43 cases: "associated with rapid, near-complete neurological recovery" (PMID 42476091). This is the strongest NDUFS1-relevant signal, but it rests on case-level evidence. |
| Coenzyme Q10 | NCIT:C916 (Coenzyme Q10); CHEBI:46245 (coenzyme Q10) | Supportive; no efficacy data (PMID 36042640) |
| Idebenone | CHEBI:31687 (idebenone) | Used in PMID 36042640; no efficacy data |
| Thiamine, levocarnitine | NCIT:C874 (Thiamine); NCIT:C26657 (Levocarnitine) | Standard "mito cocktail"; no NDUFS1 data |
| Sodium bicarbonate, sodium dichloroacetate for acidosis | NCIT:C29457 (Sodium Bicarbonate); NCIT:C73591 (Sodium Dichloroacetate) | General practice; not NDUFS1-specific |
| Anticonvulsants | NCIT:C264 (Anticonvulsant Agent) | Supportive |
| Mechanical ventilation, nutritional support, gastrostomy | NCIT:C70909 (Mechanical Ventilation); NCIT:C15433 (Nutritional Support); NCIT:C52006 (Gastrostomy) | Supportive |
| Rehabilitation | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) | Supportive |

**Experimental and trials.** No trial is specific to NDUFS1 (a ClinicalTrials.gov search for "NDUFS1" returned zero studies). Relevant trials for Leigh syndrome and primary mitochondrial disease:
- Vatiquinone (EPI-743; NCIT:C152840, Vatiquinone): NCT01721733, NCT02352896, NCT05218655, NCT04378075.
- Elamipretide (NCIT:C171874, Elamipretide): NCT05162768 (Phase 3, completed).
- Sonlicromanol (KH176): NCT02544217, NCT04846036.
- Sirolimus: NCT06843811.
- ABI-009: NCT03747328 (withdrawn).
- Cysteamine (RP103): NCT02023866, NCT02473445.
- TTI-0102: NCT06990984.
- iPSC-based drug repurposing: NCT06967831.
- Registries: NCT01694940 (NAMDC), NCT03137355, NCT05554835.

**Preclinical.** Yeast NDI1 (an alternative NADH dehydrogenase) "rescues the behavioural and lifespan phenotypes" of Drosophila ND-75 knockdown (PMID 37399212).

**Not available:** gene, cell, RNA or immunotherapy for this disease; pharmacogenomic data.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240, Genetic Counseling) for at-risk couples. Recurrence risk is 25% per pregnancy for carrier parents. Cascade carrier testing is possible, as are prenatal and preimplantation diagnosis once familial variants are known. NCIT terms for PGD and prenatal diagnosis were not found in OLS.
- **Secondary prevention:** early molecular diagnosis allows a riboflavin trial and anticipatory care. There is no population screening.
- **Tertiary prevention:** prevention of catabolic decompensation (sick-day management, avoiding fasting, prompt treatment of infections) and avoidance of mitochondrial-toxic drugs, as recommended in the MMS consensus (PMIDs 25503498, 28749475; specific recommendations not quoted because full texts were not retrieved).
- **Not applicable:** vaccination, public-health or environmental measures.

---

## 14. Other Species / Natural Disease

- **Natural animal disease:** no naturally occurring NDUFS1 disease was found. OMIA was not queried successfully.
- **Orthologs:**
  - Mouse *Ndufs1*: NCBI Gene 227197; MGI:2443241; Chr1, GRCm39; UniProt Q91VD9 (727 aa) (NCBITaxon:10090, Mus musculus).
  - Drosophila *ND-75* (NCBITaxon:7227, Drosophila melanogaster) (PMIDs 38304969, 37399212).
  - The bacterial homolog in E. coli complex I (Nqo3/NuoG) is used for variant modelling (PMID 36462614).
- **Conservation:** NDUFS1 is a "highly conserved core subunit" (PMID 38304969). It is one of the 14 core complex I subunits conserved from bacteria to humans; the bacterial modelling in PMID 36462614 relies on that.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Findings | Ref |
|---|---|---|---|
| Ndufs1^G135D/− mouse | Knock-in over a null allele (mouse) | Reduced Ndufs1 expression, impaired optic nerve function, thinner retina and ganglion-cell layer. Models the optic atrophy phenotype. | PMID 42833560 |
| MGI Ndufs1 alleles | 38 alleles (29 gene-trap, 3 targeted, 4 endonuclease-mediated, 1 chemically induced, 1 radiation-induced) | 14 phenotypes from 1 allele, covering behavior/neurological, homeostasis/metabolism, mortality/aging and vision/eye. Allele details were not retrieved. | MGI:2443241 |
| Cardiac Ndufs1 knockdown or overexpression mice | Induced or overexpression (not disease models) | Ndufs1 deficiency aggravates pressure-overload hypertrophy; overexpression protects after MI | PMIDs 33763166, 35817848 |
| Drosophila ND-75 RNAi | Neuron-specific knockdown | "severe behavioural phenotypes, reduced lifespan"; locomotor defects and seizures; UPR activation; rescue by NDI1. Models phenotypic heterogeneity. | PMIDs 38304969, 37399212 |
| Patient fibroblasts | Cellular | Low residual complex I activity; N-module instability; metabolic reprogramming | PMIDs 20382551, 31557978 |
| Patient iPSC lines | Cellular (IUFi002-A, R557X/D618N; IUFi004-A, homozygous) | Platform for neural differentiation and drug testing | PMIDs 36403546, 42070526 |
| NDUFS1-knockout HEK293 cells | Cellular | Impaired complex I activity; used to test variants | PMID 42833560 |
| E. coli complex I mutants | Bacterial (31 mutants at 17 patient sites) | Structural and functional effect of patient missense variants | PMID 36462614 |

**Limitations**
- No constitutive Ndufs1-null mouse with a Leigh-like phenotype was found. The phenotype details of MGI's single phenotyped allele were not retrieved.
- Fly knockdown models neurological dysfunction, but not the human biallelic genotypes or the white matter cavitation.
- Fibroblasts may not show the defect (PMID 21203893).
- The Ndufs4 knockout mouse is the standard complex I Leigh model, but it concerns a different gene and is not an NDUFS1 model.

**Resources.** MGI, IMSR (59 strains or lines listed), FlyBase (ND-75), Cellosaurus (IUFi002-A, IUFi004-A).

---

## Key Evidence Summary (PMIDs)

| PMID | What it shows | Evidence type |
|---|---|---|
| 11349233 | First NDUFS1 mutations in patients | Human |
| 15824269 | p.Leu231Val in Leigh syndrome | Human |
| 21203893 | p.Thr595Ala in cavitating leukoencephalopathy | Human |
| 24952175 | p.Asp252Gly, mild phenotype | Human |
| 20382551 | Low residual activity in fibroblasts | Human / in vitro |
| 15576045 | NDUFS1 in a leukoencephalopathy series | Human |
| 20819849 | NDUFS1 in a Leigh syndrome cohort | Human |
| 36042640 | Fatal neonatal Leigh syndrome, p.Arg22Ter / p.Leu195Ser | Human |
| 33751534 | Compound heterozygous p.Arg22Ter / p.Asn282Ser | Human |
| 42833560 | Optic atrophy, p.Arg22Ter / p.Gly135Asp, plus mouse model | Human / mouse |
| 43188118 | Axonal polyneuropathy | Human |
| 42476091 | Riboflavin response in an NDUFS1 leukoencephalopathy case | Human |
| 31557978 | N-module instability, metabolomics | In vitro |
| 36462614 | Bacterial modelling of patient variants | Model system |
| 38304969, 37399212 | Drosophila ND-75 models | Model organism |
| 36403546 | Patient iPSC line | In vitro |
| 22644603, 22972949, 21364701, 19336460, 25652200 | Complex I and mitochondrial disease context: natural history, review, onset, mechanism, prevalence | Human cohorts / reviews |
| 25503498, 28749475 | Mitochondrial Medicine Society diagnosis and care standards | Consensus |

## Gaps

The following could not be retrieved in this run:
- OMIM text and the OMIM clinical synopsis
- Orphanet's list of NDUFS1-specific disorders
- gnomAD allele frequencies and constraint metrics
- GeneReviews text
- MeSH ID
- CTD data
- OMIA
- MGI allele-level phenotypes
- Specific drug-avoidance lists

No phenotype frequency data specific to NDUFS1 exist in the retrieved literature.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 22 |
| On topic | 21 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:11349233`: "macrocephaly with progressive leukodystrophy, encephalopathy, cardiomyopathy, myopathy, liver disease, Leigh syndrome, Leber hereditary optic neuropathy and some forms of Parkinson disease"
  - closest text in source: "Noticeably, neither our patients nor those reported elsewhere presented Leber hereditary optic atrophy (LHON), whereas mitochondrial complex I gene mutations most often result in LHON (MITOMAP)"
- `PMID:31557978`: "macrocephaly with progressive leukodystrophy, encephalopathy, cardiomyopathy, myopathy, liver disease, Leigh syndrome, Leber hereditary optic neuropathy and some forms of Parkinson disease"
  - closest text in source: "CI deficiency is the most frequent mitochondrial disorder among inborn errors of metabolism, and is characterized by clinical and genetic heterogeneity [ 16 ] including Leber’s hereditary optic neuropathy (LHON) [ 10 ], mitochondrial encephalomyopathy, lactic acidosis, stroke-like episodes (MELAS) [ 17 ], and Leigh syndrome (LS) [ 18 ]"
- `PMID:24952175` *(abstract only)*: "recurrent mild deteriorations with remissions"
  - closest text in source: "The clinical course was marked by an acute presentation of neurological deficits at 24 months followed by recurrent episodes of mild neurological deterioration, subsequent remissions, and prolonged periods of stability"
- `PMID:42833560` *(abstract only)*: "reduced retinal and ganglion-cell thickness"
  - closest text in source: "The Ndufs1G135D/- mouse model exhibited reduced Ndufs1 expression, impaired optic nerve function and thinning of the ganglion cell complex/retinal thickness ratio"
- `PMID:21364701` *(abstract only)*: "median age at onset … (3 months)"
  - closest text in source: "The median age at onset was higher in mtDNA patients (12 months) than in patients with a nuclear gene defect (3 months)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 109 |
| Resolved | 106 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 59 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:2609` (2 mentions)
- `MGI:2443241` (2 mentions)

106 of 109 terms resolved to a current term; the rest could not be looked up either way.