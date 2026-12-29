---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T11:45:49.634525'
end_time: '2026-12-29T11:51:37.466025'
duration_seconds: 347.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Short Stature, Oligodontia, Dysmorphic Facies, and Motor Delay
  mondo_id: MONDO:0030992
  category: Mendelian
  causal_genes: POLR3GL
  omim_id: OMIM:619234
  synonyms: SOFM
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
  web_search_requests: 9
  num_turns: 18
  total_cost_usd: 1.12561676
  session_id: 7946cbf7-a9bf-45fe-bcae-e73fb9cc4b40
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 137
  retrieval_calls: 135
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 4
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:31089205
  - PMID:31695177
  - PMID:32576691
  quotes_not_checkable: 1
  relevance_assessed: 9
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 86
  verified: 84
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 56
  labels_matching: 56
  not_configured: 1
  not_configured_terms:
  - MGI:1917120
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Short Stature, Oligodontia, Dysmorphic Facies, and Motor Delay
- **MONDO ID:** MONDO:0030992 (if available)
- **Causal gene(s):** POLR3GL
- **OMIM:** OMIM:619234
- **Synonyms:** SOFM
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Short Stature, Oligodontia, Dysmorphic Facies, and Motor Delay** covering all of the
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

Status: I've found the main POLR3GL papers (Terhal 2019, Beauregard-Lacroix 2020, the Wang 2020 mouse knockout study). Now I'm reading the full texts to get details and exact quotes.

# Short stature, oligodontia, dysmorphic facies, and motor delay (SOFM; MONDO:0030992; OMIM #619234): POLR3GL research report

**Scope:** This report covers the disease with identifiers MONDO:0030992 (short stature, oligodontia, dysmorphic facies, and motor delay) and OMIM #619234. It is caused by biallelic variants in **POLR3GL**, HGNC:28466 (POLR3GL), "RNA polymerase III subunit GL". The gene's OMIM number is *617457. I did not look at any other disease with a similar name.

**Access limits:**
- OMIM entry pages returned HTTP 403, so I only have the OMIM title and a search snippet.
- ClinVar pages returned a CAPTCHA.
- Direct PubMed E-utilities calls were not allowed in this run.
- The humandiseasegenes.nl clinical-characteristics page returned 404.

The clinical facts below come from the two primary case reports, a mouse knockout study, the Human Disease Genes (humandiseasegenes.nl / phenomegene.org) summary pages, and search-result summaries. I read the PMC full text of all three papers. Because the source pages were not pre-approved, quotes are short excerpts of 125 characters or fewer, not whole abstracts.

---

## 1. Disease information

**Overview.** SOFM is an ultra-rare autosomal recessive Pol III-related ("POLR3-opathy") developmental disorder caused by biallelic POLR3GL variants.
- The OMIM entry is titled "#619234 – SHORT STATURE, OLIGODONTIA, DYSMORPHIC FACIES, AND MOTOR DELAY; SOFM". It is attributed to "homozygous or compound heterozygous mutation in the POLR3GL gene on chromosome 1q21" ([OMIM 619234](https://omim.org/entry/619234), search snippet only).
- The founding report says the phenotypes are "mainly characterized by axial endosteal hyperostosis, oligodontia, short stature, and mild facial dysmorphisms" (Terhal et al., 2020, PMID 31089205, DOI 10.1038/s41431-019-0427-0; [PMC6906301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6906301/)).

**Two overlapping presentations.** Human Disease Genes states: "Biallelic variants in POLR3GL have been associated with two overlapping disorders. Shared features include oligodontia and short stature" ([humandiseasegenes.nl/polr3gl/professionals](https://humandiseasegenes.nl/polr3gl/professionals)).
- **Splice-variant presentation (3 individuals):** endosteal hyperostosis, mild facial dysmorphism and motor delay (PMID 31089205).
- **Nonsense-variant presentation (1 individual):** a neonatal progeroid / Wiedemann–Rautenstrauch-like phenotype (Beauregard-Lacroix et al., 2020, PMID 31695177, DOI 10.1038/s41431-019-0539-6; [PMC7080780](https://pmc.ncbi.nlm.nih.gov/articles/PMC7080780/)).
- OMIM's description mentions "a 3-year-old French-Canadian girl… [with] some progeria-like features". This suggests OMIM files both presentations under #619234, but I could not confirm that from the full entry.

**Identifiers**
- MONDO:0030992 (short stature, oligodontia, dysmorphic facies, and motor delay). The OLS exact synonym is "SOFM".
- OMIM #619234 (phenotype); OMIM *617457 (gene).
- HGNC:28466 (POLR3GL); NCBI Gene 84265 ([NCBI Gene](https://https.ncbi.nlm.nih.gov/gene/84265)).
- A MalaCards card exists ([MalaCards](https://www.malacards.org/card/short_stature_oligodontia_dysmorphic_facies_and_motor_delay)).
- Orphanet, ICD-10/ICD-11 and MeSH: I found no disease-specific code. It likely falls under umbrella rare-disease codes, but that is not verified.
- Related MONDO terms: MONDO:0700282 (POLR3-related leukodystrophy); MONDO:0009910 (Wiedemann-Rautenstrauch syndrome).

**Synonyms:** SOFM; POLR3GL-related disorder; "endosteal hyperostosis and oligodontia" (the title of PMID 31089205).

**Type of evidence:** All of it comes from individual patient case reports (n = 4), summarised in disease-level resources (OMIM, Human Disease Genes). There are no EHR or registry data.

---

## 2. Etiology

- **Cause:** biallelic germline loss-of-function or hypomorphic POLR3GL variants (PMIDs 31089205, 31695177).
- **Genetic risk:** having two pathogenic alleles. Distant parental relatedness was present in family 1 (a shared ancestor 7 generations back) (PMID 31089205).
- **Environmental, protective and gene–environment factors:** none reported. This is not applicable or not studied.
- **Possible genetic modifier: the paralogue POLR3G.**
  - In mice, losing one Polr3g allele on a Polr3gl-null background shortened lifespan to about 10 days (Wang et al., 2020, PNAS, PMID 32576691, DOI 10.1073/pnas.1922821117; [PMC7355021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7355021/)). The authors conclude "POLR3G can substitute partially for POLR3GL".
  - Terhal et al. state: "In theory, the isoform POLR3G could compensate for the reduced POLR3GL function."
  - No human modifier has been shown.

---

## 3. Phenotypes

Frequencies use n = 3 for the splice-variant cohort (PMID 31089205) and n = 1 for the nonsense-variant case (PMID 31695177). All three splice-variant patients were female, as was the nonsense-variant patient.

| Phenotype | HPO term | Frequency / details | Onset |
|---|---|---|---|
| Short stature | HP:0004322 (Short stature) | 4/4. Adult or near-adult heights −4.5 to −4.7 SD (140 cm; 136 cm at 15 y; 142.8 cm). Nonsense case −6.7 SD at 34 months. Growth hormone was not deficient. | Childhood (prenatal in the nonsense case) |
| Oligodontia | HP:0000677 (Oligodontia) | 3/3 splice cases had "only 8 (P1) and 14 teeth (P2)" and "only seven teeth" (P3) in the permanent dentition. Nonsense case: hypodontia with early eruption and early tooth loss. | Childhood (dentition) |
| Taurodontism | HP:0000679 (Taurodontia) | Taurodontic molars in P1 and P3 | Childhood |
| Endosteal hyperostosis / sclerosis (axial) | No exact HPO term found. Nearest: HP:0011001 (Increased bone mineral density). Skull-specific: HP:0005890 (Hyperostosis cranialis interna) | 3/3 splice cases; 0/1 nonsense case. Sites: neurocranium and skull base, C1–C2, ribs, cervical and thoracic vertebrae, iliac and pubic bones, proximal femora. Bone metabolism markers normal. | Seen on X-rays from age 6 (P2) |
| Scoliosis / kyphosis | HP:0002650 (Scoliosis); HP:0002808 (Kyphosis) | P2 | Childhood/adolescence |
| Coxa valga; hip osteoarthritis | HP:0002673 (Coxa valga); HP:0008843 (Hip osteoarthritis) | P2 had coxa valga. P3 had bilateral coxarthrosis and a right hip arthroplasty at 34 y. | Adult (osteoarthritis) |
| Club feet | HP:0001762 (Talipes equinovarus) | 3/3 (very mild in P3) | Congenital |
| Toe syndactyly; brachydactyly | HP:0001770 (Toe syndactyly); HP:0001156 (Brachydactyly) | Syndactyly of toes 2–3 in all three; brachydactyly in P3 | Congenital |
| Motor delay | HP:0001270 (Motor delay) | 3/3 splice cases (slight in P3). The nonsense case had global delay: sat but did not walk at 39 months. | Infancy |
| Spastic diplegia | HP:0001264 (Spastic diplegia) | P2 only, described as "non-progressive congenital spastic diplegia". She never walked independently. MRI changes attributed to perinatal asphyxia. | Congenital |
| Hypotonia | HP:0001252 (Hypotonia) | P1, P3, and the nonsense case (axial) | Infancy |
| Delayed speech | HP:0000750 (Delayed speech and language development) | P1 (also PDD-NOS) | Childhood |
| Dysarthria | HP:0001260 (Dysarthria) | P2 (pseudobulbar) | Childhood |
| Neurogenic bladder | HP:0000011 (Neurogenic bladder) | P1 | Adolescence |
| Microcephaly | HP:0000252 (Microcephaly) | P2 (Table 1); nonsense case (−2.2 SD) | Congenital |
| Delayed puberty | HP:0000823 (Delayed puberty) | 2/3 (menarche at 17 y and 17 y 9 mo) | Adolescence |
| Facial: upslanting palpebral fissures; thin lips; downturned mouth corners; flat philtrum; long columella; retrognathia; proptosis; high nasal bridge; broad nasal tip | HP:0000582 (Upslanted palpebral fissure); HP:0000219 (Thin upper lip vermilion); HP:0002714 (Downturned corners of mouth); HP:0000319 (Smooth philtrum); HP:0000278 (Retrognathia); HP:0000520 (Proptosis); HP:0000426 (Prominent nasal bridge); HP:0000455 (Broad nasal tip). No exact HPO match was found for "long columella". | Twins: upslanting fissures, thin lips, downturned corners, flat philtrum, beaked nose with long columella. P3: high nasal bridge, long columella, broad nasal tip, mild proptosis, downturned corners, retrognathia. | Congenital |
| Conductive hearing loss | HP:0000405 (Conductive hearing impairment) | P3, progressive from 18 y (?tympanosclerosis) | Adult |
| Eye findings | HP:0000540 (Hypermetropia); HP:0100704 (Cerebral visual impairment); HP:0007787 (Posterior subcapsular cataract); HP:0000646 (Amblyopia) | Hypermetropia in P1 and P2; cerebral visual impairment in P2; cataract and amblyopia in P3. No myopia (0/3). | Variable |
| Cerebellar signs, intellectual disability, hypomyelination | — | 0/3 cerebellar signs, 0/3 intellectual disability. Hypomyelination absent in P2 and unknown in P1 and P3. Nonsense case had normal white matter. | — |

**Additional features of the nonsense-variant (progeroid-like) case** (PMID 31695177):
- HP:0001511 (Fetal growth restriction)
- Preterm birth at 33 1/7 weeks, birth weight 910 g (−2.75 SD)
- HP:0011220 (Prominent forehead) and prominent scalp veins
- HP:0000316 (Hypertelorism)
- Midface hypoplasia
- HP:0000453 (Choanal atresia)
- HP:0001647 (Bicuspid aortic valve) and HP:0001631 (Atrial septal defect)
- Bronchopulmonary dysplasia and pulmonary hypertension (HP:0002092, Pulmonary arterial hypertension)
- HP:0002119 (Ventriculomegaly), with possible communicating hydrocephalus
- HP:0011968 (Feeding difficulties), managed with a gastrostomy
- Infantile hemangiomas (no HPO match found)
- HP:0001263 (Global developmental delay)
- Lipodystrophy and natal teeth were absent: "No lipodystrophy, nor even a tendency towards lipodystrophy, was noted on examination."

**Course and quality of life.**
- The skeletal phenotype appears static or slowly evolving. Secondary degenerative hip disease developed in adulthood.
- Neurological signs were "not… a progressive neurological disorder with cerebellar, pyramidal or extrapyramidal signs" (PMID 31089205).
- Quality-of-life effects reported: P1 has used a wheelchair since age 16 because of back and foot pain and attends a school for physically handicapped children. P2 never walked independently. P3 attended regular school with support.
- No formal QoL instruments (EQ-5D, SF-36) have been used.

---

## 4. Genetic and molecular information

**Gene.** POLR3GL, HGNC:28466, on 1q21 (OMIM). It is the 32-kDa RPC7/RPC32β subunit of RNA polymerase III, GO:0005666 (RNA polymerase III complex).
- Its paralogue POLR3G is on chromosome 5. The two "share 46% of their residues but have distinct expression patterns" (PMID 31695177).
- POLR3GL lies within an intron of NBPF10 (PMID 31695177).

**Reported variants (all germline, biallelic)**

| Variant (NM_032305) | Type | Zygosity / patient | Consequence | gnomAD |
|---|---|---|---|---|
| c.326-1G>A, p.? | Canonical splice acceptor | Homozygous in monozygotic twins P1/P2; paternal allele in P3 | Exon 5 skipping. In-frame deletion predicted as "p.(Asp109_Arg128delinsGly)", a protein missing 19 of 218 amino acids | 0.000007955, heterozygotes only (PMID 31089205) |
| c.-41-1G>A, p.? (rs782661984) | Splice acceptor (5′UTR intron, exon 2) | Maternal allele in P3 | Exon 2 loss removes the start codon, so translation may start at Met71: "p.(Met1_Ala70del)" or a non-functional allele | 0.00002475, heterozygotes only |
| c.358C>T, p.(Arg120Ter) | Nonsense, exon 5 | Homozygous in a French-Canadian girl (non-consanguineous parents) | Nonsense-mediated decay: "84% decrease in POLR3GL mRNA level" in blood | Found in 3 heterozygotes; never homozygous (PMID 31695177) |

**Classification.**
- A search result reports that ClinVar lists c.-41-1G>A as Pathogenic (VCV000617676; record first submitted November 2023).
- ClinVar VCV000617636 also exists and is likely c.326-1G>A, but I could not open it to confirm the classification.
- The PMID 31089205 authors submitted their variants to ClinVar.

**Functional class.**
- The splice variants are thought to be hypomorphic: "These observations suggest that the variants are hypomorphic" (PMID 31089205). The authors also write that "it is likely that these variants do not lead to a full loss-of-function".
- The nonsense variant causes loss of function through nonsense-mediated decay (PMID 31695177).
- Total POLR3GL transcript abundance was not changed with the splice variants. There was "no expression of full-length POLR3GL transcripts containing both exon 2 and exon 5" in P3.

**Not reported:** modifier genes in humans (POLR3G is the plausible candidate, from mouse data), epigenetic changes, chromosomal abnormalities and somatic variants.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported. This section is not applicable. In P2, perinatal asphyxia probably contributed to the spastic diplegia and white-matter changes; this is a confounder, not a cause (PMID 31089205).

---

## 6. Mechanism and pathophysiology

**Causal chain (the patient-level steps after step 3 are largely inferred)**
1. Biallelic POLR3GL variants (splice acceptor or nonsense) **lead to** abnormal transcripts: exon skipping, or mRNA degradation by nonsense-mediated decay. This is shown in patient blood RNA (PMIDs 31089205, 31695177). GO:0008380 (RNA splicing); GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay).
2. The abnormal transcripts **result in** an absent or internally deleted RPC7β/POLR3GL protein. This is predicted, not shown at protein level in patients.
3. Loss of POLR3GL **leads to** less assembled Pol III and less Pol III bound to its target genes. This is shown in Polr3gl-knockout mouse liver and cerebellum: "reductions both in the total amount of Pol III and in Pol III binding to target genes", with occupancy "decreased by 50 to 75%" (PMID 32576691). GO:0006383 (transcription by RNA polymerase III); GO:0042797 (tRNA transcription by RNA polymerase III).
4. Reduced Pol III output (tRNA, 5S rRNA, U6, 7SK) is **inferred to impair** protein-synthesis capacity in fast-growing or highly biosynthetic tissues. This is inferred from the general Pol III disease model; Pol III transcript levels were not measured in patients or in knockout mice.
5. The mechanism branches into tissue effects:
   - **5a.** Tooth development (GO:0042476, odontogenesis) **is disrupted, resulting in** oligodontia and taurodontism. Inferred; this is shared with POLR3A, POLR3B, POLR1C and POLR3K disease.
   - **5b.** Linear growth **is reduced, resulting in** short stature without growth-hormone deficiency. Mouse Polr3gl-null pups reach "only half of the body weight of their wild-type siblings" (PMID 32576691).
   - **5c.** Bone remodelling (GO:0046849, bone remodeling; GO:0001503, ossification) **is altered, resulting in** axial endosteal hyperostosis. The mechanism is unknown; the authors note endosteal hyperostosis "has only been reported in two individuals with POLR3B variants".
   - **5d.** Neurodevelopment (GO:0021549, cerebellum development) **is affected, resulting in** motor delay and hypotonia. Mice have a smaller cerebellum and ataxia; patients do not have cerebellar signs.
   - **5e.** With complete loss of function (the nonsense variant), a more severe, global prenatal growth failure **results in** a neonatal progeroid phenotype. Inferred from genotype–phenotype contrast with n = 1. The authors suggest the difference "could be explained by the different effects of the variants".
6. Partial compensation by the paralogue POLR3G (an alternative Pol III isoform) **modulates** severity. In mice, POLR3G rose 5- to 10-fold in Polr3gl-null mice but was "insufficient to ensure long-term survival". The authors conclude "the total Pol III level… is the main factor" (PMID 32576691).

**Supporting detail**
- **Expression and isoform regulation.** POLR3GL is constitutively expressed. Per PMID 31695177: "All RNA polymerase III subunits' expression can be activated by MYC, except for POLR3GL". The POLR3G promoter binds MYC; the POLR3GL promoter does not (Renaud et al., 2014, Genome Res 24:37–51, [genome.cshlp.org/content/24/1/37](https://genome.cshlp.org/content/24/1/37)).
- **Cell-survival dependence.** In HeLa and Huh7 cells, an siRNA study found POLR3GL, but not POLR3G, was essential for survival (Haurie et al., 2010, PNAS, as summarised in search results; I did not retrieve its PMID). Terhal et al. note that "at least in HeLa and Huh7… POLR3G cannot fully compensate".
- **Structural role.** POLR3GL forms a subcomplex with POLR3F and POLR3C that is involved in transcription initiation (PMID 31695177 discussion; the paper names POLR1C here, which may be an error for POLR3C).
- **Immune, metabolic, epigenetic and omics data:** none reported.
- **Cell types (suggested, not shown):**
  - Odontogenic cells: CL:0000060 (odontoblast), CL:0000059 (ameloblast)
  - Bone: CL:0000062 (osteoblast), CL:0000092 (osteoclast)
  - Cerebellum, from the mouse data: CL:0000121 (Purkinje cell), CL:0001031 (cerebellar granule cell)
  - CL:0000128 (oligodendrocyte) is relevant to the POLR3 leukodystrophy spectrum, but hypomyelination has not been shown in POLR3GL disease.

---

## 7. Anatomical structures affected

- **Dentition:** UBERON:0003672 (dentition), UBERON:0007774 (secondary dentition), UBERON:0001091 (calcareous tooth). Bilateral and symmetric.
- **Skeleton:** UBERON:0001434 (skeletal system); UBERON:0003129 (skull); UBERON:0001130 (vertebral column); UBERON:0002228 (rib); UBERON:0002355 (pelvic region of trunk); UBERON:0000981 (femur). Axial endosteal hyperostosis is bilateral or diffuse.
- **Nervous system:** motor system involvement. Cerebellum (UBERON:0002037, cerebellum) in the mouse model only. UBERON:0003544 (brain white matter) is not proven to be affected in patients.
- **Other:** eye, middle ear (conductive hearing loss), genitourinary (neurogenic bladder), puberty timing. In the nonsense case: heart, lung, choanae and brain ventricles.
- **Subcellular:** nucleus. GO:0005654 (nucleoplasm); GO:0005666 (RNA polymerase III complex).

---

## 8. Temporal development

- **Onset:** congenital or early childhood (club feet and syndactyly at birth; motor delay in infancy; oligodontia noticed when permanent teeth fail to erupt). In the nonsense case, onset was prenatal (nuchal translucency 5.69 mm, severe fetal growth restriction).
- **Course:** chronic and lifelong. Neurology is non-progressive (PMID 31089205). Skeletal sclerosis was documented from age 6 to adulthood, and secondary hip osteoarthritis appeared in the fourth decade. Puberty was delayed but occurred spontaneously.
- **Remission or staging:** not applicable.
- **Critical windows:** dental planning in childhood and adolescence, and growth monitoring. These are inferred.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). "The condition is inherited in an autosomal recessive manner. Prevalence is unknown" (humandiseasegenes.nl).
- **Number of reported patients:** 4 individuals from 3 families, including one monozygotic twin pair. "To date, 4 individuals, including a pair of monozygotic twins, were described" (humandiseasegenes.nl, page updated 26-10-2026). Searches did not find any newer POLR3GL case reports from 2021–2025.
- **Populations:** Dutch-ascertained families (PMID 31089205; ancestry not stated) and one French-Canadian family (PMID 31695177). The c.326-1G>A variant recurs in two unrelated Dutch families. A founder effect is possible but has not been tested.
- **Consanguinity:** distant parental relatedness in family 1; none in the French-Canadian family.
- **Variant frequency:** all variants are very rare in gnomAD (≤2.5×10⁻⁵, heterozygotes only).
- **Other:** penetrance appears complete in reported homozygotes, with variable expressivity even between monozygotic twins (P2 more severe, partly because of asphyxia). Sex ratio cannot be judged (all 4 patients female). No anticipation or mosaicism has been reported.

---

## 10. Diagnostics

- **Genetic testing:**
  - Exome sequencing (NCIT:C101295, Whole Exome Sequencing) identified all cases.
  - "All reported variants are sequence variants that can be detected by sequencing POLR3GL, either in a single-gene testing approach, as part of a multigene panel or by exome/genome sequencing" (humandiseasegenes.nl).
  - POLR3GL appears on Genomics England and Australian PanelApp panels ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/entities/POLR3GL)).
  - Terhal et al.: POLR3GL "should be included in genetic testing if such disorders are suspected".
  - For POLR3A-negative neonatal progeroid syndrome, Beauregard-Lacroix et al. suggest that "sequencing of POLR3GL might be considered".
- **RNA studies:** blood RNA-seq or RT-PCR showed exon skipping and nonsense-mediated decay. This is useful for classifying splice variants or VUS.
- **Imaging:** a skeletal survey shows axial endosteal sclerosis. Dental panoramic radiographs show missing teeth and taurodontism. Brain MRI is useful to look for hypomyelination as part of POLR3 differential diagnosis.
- **Laboratory:** bone markers, IGF-1, IGFBP3, thyroid tests and GH were normal. They help exclude other causes rather than confirm this one.
- **Karyotype and chromosomal microarray:** normal in the nonsense case. Not diagnostic.
- **Differential diagnosis (distinguishing features):**
  - POLR3-related leukodystrophy (MONDO:0700282; POLR3A/POLR3B/POLR1C/POLR3K): cerebellar signs, myopia and hypomyelination. These were absent in POLR3GL patients (0/3 cerebellar signs, 0/3 myopia).
  - Wiedemann–Rautenstrauch syndrome (MONDO:0009910; POLR3A): lipodystrophy and natal teeth, both absent in the POLR3GL nonsense case.
  - Other sclerosing bone dysplasias.
  - Treacher Collins syndrome: only minor overlap (midface hypoplasia, choanal atresia).
- **Screening:** no newborn screening. Cascade carrier testing is possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** splice-variant patients survive to adulthood (ages 19, 19 and 36 at report). The nonsense-variant child was alive at 39 months, home oxygen had been stopped at 32 months, and she had severe ongoing morbidity. No mortality data exist.
- **Morbidity:**
  - Mobility limitation: wheelchair use from 16 y in P1; P2 never walked independently.
  - Hip osteoarthritis needing arthroplasty (P3, age 34).
  - Progressive conductive hearing loss (P3).
  - Delayed puberty.
  - Dental disability.
  - In the nonsense case: feeding dependence (gastrostomy) and cardiopulmonary disease.
- **Prognostic factors:** genotype may matter. Hypomorphic splice variants give a milder, survivable skeletal and dental phenotype; a null nonsense variant gives a severe progeroid-like phenotype. This rests on n = 4 and is not validated.
- **Quality-of-life instruments:** none applied.

---

## 12. Treatment

No disease-specific therapies, clinical trials, gene therapies or pharmacogenomic data exist. ClinicalTrials.gov was not searched; given n = 4, none are expected. Management is supportive and inferred from the case reports:
- **Dental rehabilitation** for oligodontia: NCIT:C64248 (Orthodontic Treatment); NCIT:C63718 (Dental Implant).
- **Orthopaedic care:** club-foot management, scoliosis surveillance, hip arthroplasty for coxarthrosis (P3; no NCIT term found).
- **Rehabilitation:** NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy).
- **Other monitoring:** audiology (conductive hearing loss); ophthalmology; urology (neurogenic bladder); endocrine follow-up for delayed puberty. GH was not deficient, and there is no evidence on GH therapy.
- **Nonsense-case care:** gastrostomy feeding, respiratory support, cardiology follow-up.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counselling** (NCIT:C15240, Genetic Counseling): carrier parents have a 25% recurrence risk per pregnancy, which follows from AR inheritance. Once both familial variants are known, carrier testing of relatives and prenatal or preimplantation diagnosis are possible.
- **Tertiary prevention:** early dental, orthopaedic, hearing and endocrine surveillance to reduce complications (inferred).
- **Vaccines, prophylaxis, public-health measures:** not applicable.

---

## 14. Other species and natural disease

- I found no naturally occurring POLR3GL disease in animals. OMIA was not searched successfully.
- Orthologues: mouse Polr3gl, MGI:1917120 ([MGI](https://informatics.jax.org/marker/MGI:1917120)), in NCBITaxon:10090 (Mus musculus). Human is NCBITaxon:9606 (Homo sapiens).
- The POLR3G/POLR3GL pair arose from gene duplication followed by neofunctionalisation (Renaud et al., 2014).
- Zoonotic potential: not applicable.

---

## 15. Model organisms

- **Polr3gl knockout mouse** (knockout-first "functional null" allele, plus conditional fl and Δ alleles; C57BL/6; Wang et al., 2020, PMID 32576691):
  - Embryonic development is normal: "POLR3GL knockout mice complete embryonic development without noticeable defects but die at about 3 wk after birth."
  - Mice die between P19 and P25 at about half the weight of wild-type siblings.
  - The cerebellum is "statistically smaller than wild type when normalized to body weight". Mice show "poor body balance and… locomotor ataxia" after P16.
  - Other organs were normal on histology.
  - Pol III protein levels and target-gene occupancy were reduced, and POLR3G was upregulated.
  - Polr3g+/−; Polr3gl−/− mice lived about 10 days on average.
- **Polr3g knockout:** lethal between E3.5 and E6.5. In embryonic stem cells, POLR3GL overexpression rescues the differentiation defect of Polr3g-null cells.
- **How well the mouse matches the human disease:**
  - It reproduces the growth failure.
  - It does not show tooth or skeletal phenotypes; these were not reported.
  - It is far more severe than the human disease (lethal at weaning), consistent with the human splice variants being hypomorphic.
  - The cerebellar defect has no counterpart in patients so far.
- **Resources:** IMPC ([mousephenotype.org MGI:1917120](https://mousephenotype.org/data/genes/MGI:1917120)); MGI.
- No zebrafish, Drosophila or patient iPSC models were found.

---

## Key references

- **Terhal PA et al.** "Biallelic variants in POLR3GL cause endosteal hyperostosis and oligodontia." *Eur J Hum Genet* 2020;28(1):31–39. PMID 31089205. DOI 10.1038/s41431-019-0427-0. [PMC6906301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6906301/). Human clinical and RNA evidence.
- **Beauregard-Lacroix E et al.** "A variant of neonatal progeroid syndrome, or Wiedemann–Rautenstrauch syndrome, is associated with a nonsense variant in POLR3GL." *Eur J Hum Genet* 2020;28(4):461–468. PMID 31695177. DOI 10.1038/s41431-019-0539-6. [PMC7080780](https://pmc.ncbi.nlm.nih.gov/articles/PMC7080780/). Human clinical and RNA evidence.
- **Wang X, Gerber A, Chen WY, Roeder RG.** "Functions of paralogous RNA polymerase III subunits POLR3G and POLR3GL in mouse development." *PNAS* 2020;117(27):15702–15711. PMID 32576691. DOI 10.1073/pnas.1922821117. [PMC7355021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7355021/). Model organism evidence.
- **Renaud M et al.** "Gene duplication and neofunctionalization: POLR3G and POLR3GL." *Genome Res* 2014;24(1):37–51. [genome.cshlp.org/content/24/1/37](https://genome.cshlp.org/content/24/1/37). In vitro and genomic evidence; PMID not retrieved.
- **OMIM.** #619234 ([omim.org/entry/619234](https://omim.org/entry/619234)) and *617457 ([omim.org/entry/617457](https://omim.org/entry/617457)). Only titles and snippets retrieved.
- **Human Disease Genes, POLR3GL.** [humandiseasegenes.nl/polr3gl](https://humandiseasegenes.nl/polr3gl).
- **ClinVar.** [VCV000617676](https://www.ncbi.nlm.nih.gov/clinvar/variation/617676/) and [VCV000617636](https://www.ncbi.nlm.nih.gov/clinvar/variation/617636/). Details known only from search summaries.
- **MalaCards.** [Card](https://www.malacards.org/card/short_stature_oligodontia_dysmorphic_facies_and_motor_delay).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31089205` *(abstract only)*: "endosteal hyperostosis and oligodontia"
  - Text part not found as substring: 'endosteal hyperostosis and oligodontia' (note: only abstract available for PMID:31089205, full text may contain this excerpt)
- `PMID:31089205` *(abstract only)*: "not… a progressive neurological disorder with cerebellar, pyramidal or extrapyramidal signs"
  - Text part not found as substring: 'not… a progressive neurological disorder with cerebellar, pyramidal or extrapyramidal signs' (note: only abstract available for PMID:31089205, full text may contain this excerpt)
- `PMID:31695177`: "share 46% of their residues but have distinct expression patterns"
  - closest text in source: "POLR3GL also encodes a subunit of RNA polymerase III and has recently been associated with endosteal hyperostosis and oligodontia in three patients with a phenotype distinct from the patient described here"
- `PMID:31089205` *(abstract only)*: "These observations suggest that the variants are hypomorphic"
  - closest text in source: "These features largely fit within the spectrum of phenotypes caused by previously described biallelic variants in POLR3A, POLR3B, POLR1C, and POLR3K"
- `PMID:32576691`: "the total Pol III level… is the main factor"
  - closest text in source: "Altogether, our observations provide very strong evidence to support the conclusion that the total Pol III level, and not which Pol III isoforms are selectively expressed, is the main factor regulating the transition between ESC proliferation and differentiation"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/s41431-019-0427-0`: "mainly characterized by axial endosteal hyperostosis, oligodontia, short stature, and mild facial dysmorphisms"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 86 |
| Resolved | 84 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 56 |
| Terms named correctly | 56 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1917120` (6 mentions)

84 of 86 terms resolved to a current term; the rest could not be looked up either way.