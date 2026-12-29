---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:15.133367'
end_time: '2026-12-08T21:43:32.863792'
duration_seconds: 377.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PLVAP Deficiency
  mondo_id: MONDO:0032586
  category: Mendelian
  causal_genes: PLVAP
  omim_id: OMIM:618183
  synonyms: DIAR10; PLVAP-associated protein-losing enteropathy; congenital chronic
    diarrhea with protein-losing enteropathy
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
  num_turns: 11
  total_cost_usd: 0.9941367449999998
  session_id: ad2547a9-fc33-416f-a6ec-344852870664
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 105
  retrieval_calls: 103
  assistant_text_blocks: 2
citation_count: 24
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 22
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 45
  labels_matching: 45
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PLVAP Deficiency
- **MONDO ID:** MONDO:0032586 (if available)
- **Causal gene(s):** PLVAP
- **OMIM:** OMIM:618183
- **Synonyms:** DIAR10; PLVAP-associated protein-losing enteropathy; congenital chronic diarrhea with protein-losing enteropathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PLVAP Deficiency** covering all of the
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

I'm checking for more case reports and treatment details, then I'll write the report.

# PLVAP Deficiency (Diarrhea 10, protein-losing enteropathy type; DIAR10) — Research Report

**How I read the request and what limits the report:** I took the disease to be MONDO:0032586 (diarrhea 10, protein-losing enteropathy type), OMIM 618183. Its causal gene is **PLVAP** (plasmalemma vesicle-associated protein), HGNC:13635 (PLVAP), on 19p13.11. Sources were retrieved this session from PubMed and Europe PMC records, the PMC full text of one case report, EBI OLS, HGNC, and secondary gene–disease resources (MedGen, PanelApp, GeneCards).

Several sources could not be read:
- **Orphanet** returned a bot-check page, so no Orphanet number was obtained.
- **ClinVar, gnomAD and OMIM** were not queried directly.
- **Kurolap 2018 full text** was blocked (HTTP 403).
- **Elkadri 2015 full text** was not fetched; only its abstract was read.

As a result, ICD codes, ClinVar classifications, and detailed lab and treatment data for most patients are not reported. Where a section has no retrieved evidence, it says so.

---

## 1. Disease Information

**Overview.** DIAR10 is a very rare autosomal recessive **protein-losing enteropathy (PLE)**. It is caused by biallelic loss-of-function or hypomorphic variants in PLVAP.
- PLVAP encodes PV1. PV1 is the only known structural component of the **diaphragms** that span endothelial fenestrae, caveolae and transendothelial channels.
- When PV1 is lost, plasma proteins and lipoproteins leak out of fenestrated capillaries, notably in the gut.
- The result is early-onset hypoproteinemia, hypoalbuminemia, hypertriglyceridemia, edema or anasarca, and diarrhea in some patients.

Disease summaries derived from OMIM (MedGen C4748579; [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C4748579/index.html); [Abcam/UniProt summary](https://www.abcam.com/en-us/targets/plvap/22487)) list:
- early-onset anasarca, severe hypoalbuminemia, hypogammaglobulinemia, hypertriglyceridemia and electrolyte abnormalities;
- in some patients, facial dysmorphism and cardiac and renal anomalies;
- variable severity, with death in infancy in severe cases.

**Identifiers**
| Resource | ID |
|---|---|
| MONDO | MONDO:0032586 (diarrhea 10, protein-losing enteropathy type) |
| Parent concept | MONDO:0009174 (protein-losing enteropathy) |
| OMIM | 618183 (phenotype); PLVAP gene, 607647 (gene MIM not verified this session) |
| MedGen | C4748579 |
| Orphanet | Not retrieved (site blocked). |
| ICD-10/ICD-11 | No disease-specific code found. PLE in general is usually coded under K90.4 / ICD-11 DA96.0 (not verified this session). |
| Gene | HGNC:13635 (PLVAP); NCBI Gene 83483; Ensembl ENSG00000130300 |

**Synonyms:** DIAR10; PLVAP-associated PLE; congenital chronic diarrhea with protein-losing enteropathy; "PLE and hypertriglyceridaemia syndrome" ([Kurolap 2018, PMID 29875123](https://pubmed.ncbi.nlm.nih.gov/29875123/)); "sieving PLE" ([Elkadri 2015, PMID 26207260](https://pubmed.ncbi.nlm.nih.gov/26207260/)).

**Source of the data.** All knowledge comes from individual case reports (about 7 patients in 5 families) plus mouse data. There is no registry or EHR cohort.

---

## 2. Etiology

**Cause.** The disease is monogenic and autosomal recessive. It requires biallelic germline PLVAP variants: homozygous nonsense, homozygous frameshift, homozygous missense, or compound-heterozygous missense.

**Genetic risk factors.** The only established risk factors are the pathogenic PLVAP alleles listed in Section 4. Three of the five reported families were consanguineous or homozygous:
- Elkadri 2015: consanguineous parents.
- Kurolap 2018: related cousins.
- Gorukmez 2019 (Turkey): homozygous.

**Environmental risk, protective and gene–environment factors.** No modifier genes, protective alleles or gene–environment interactions have been reported. In PLE generally, dietary long-chain fat increases intestinal lymph flow. No PLVAP-specific study of this was retrieved.

---

## 3. Phenotypes

Frequencies are given as counts among published patients where I could determine them (n ≈ 7). Severity depends on genotype: null alleles cause severe neonatal or infantile disease that is often fatal; missense alleles cause an attenuated, chronic form.

| Phenotype | HPO | Onset | Severity / course | Frequency (approx.) | Source |
|---|---|---|---|---|---|
| Protein-losing enteropathy | HP:0002243 (Protein-losing enteropathy) | Neonatal to infancy; also childhood or adult (missense) | Severe and lethal (null) to chronic and stable (missense) | 7/7 | PMIDs 26207260, 29661969, 29875123, 31215290, 42843634 |
| Hypoalbuminemia | HP:0003073 (Hypoalbuminemia) | Infancy | Severe; albumin nadir 15 g/L in the 2026 case | Reported in all where described | PMID 42843634; OMIM-derived summary |
| Hypoproteinemia | HP:0003075 (Hypoproteinemia) | Infancy | Severe | Frequent | PMID 26207260 (title) |
| Hypertriglyceridemia | HP:0002155 (Hypertriglyceridemia) | Infancy | TG 10.0 mmol/L in the 2026 case | Frequent; called a "syndrome" feature | PMIDs 26207260, 29875123, 42843634 |
| Hypercholesterolemia | HP:0003124 (Hypercholesterolemia) | Infancy | Cholesterol 11.1 mmol/L | ≥1 | PMID 42843634 |
| Hypogammaglobulinemia | Not looked up (no exact HPO match retrieved) | Infancy | IgG 1.32 g/L | Frequent | PMID 42843634; OMIM-derived summary |
| Edema / anasarca | HP:0000969 (Edema); HP:0012050 (Anasarca) | Infancy (oedema at 15 mo in the attenuated case) | Progressive if untreated | Frequent | PMID 42843634; MedGen |
| Chronic diarrhea | HP:0002028 (Chronic diarrhea); possibly HP:0005208 (Secretory diarrhea) | Neonatal | Variable; **absent** in the 2026 case ("No diarrhoea at presentation or during follow-up") | Most, not all | OMIM category; PMID 42843634 |
| Electrolyte disturbance, e.g. hypocalcemia | HP:0002901 (Hypocalcemia) | Infancy | — | ≥1 | PMID 42843634; MedGen |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape) | Congenital | — | 1/7 | PMID 29661969 |
| Renal anomaly | HP:0000077 (Abnormality of the kidney) | Congenital | — | 1/7 | PMID 29661969 |
| Cardiac anomaly | HP:0001627 (Abnormal heart morphology) | Congenital | — | 1/7 | PMID 29661969 |
| Ocular anomaly | Not looked up | Congenital | — | 1/7 | PMID 29661969 |
| Growth failure | HP:0001508 (Failure to thrive) | Childhood | Length and weight below the 3rd centile | ≥1 | PMID 42843634 |
| Death in infancy | HP:0001522 (Death in infancy) | 0–12 mo | — | 3 of the 4 null-allele cases are reported as fatal (Elkadri, Broekaert, Gorukmez); outcome of the fourth not retrieved | PMIDs 26207260, 29661969, 31215290 |

Other phenotypes are plausible from mouse data but have not been shown in humans: anemia HP:0001903 (Anemia), and hepatic steatosis/hyperlipoproteinemia (see Section 15).

Key quotes:
- Broekaert 2018: the patient was a newborn with "fatal PLE" plus "facial dysmorphism and renal, ocular and cardiac anomalies" ([PMID 29661969](https://pubmed.ncbi.nlm.nih.gov/29661969/)).
- Kurolap 2018: "Biallelic missense variants in PLVAP can cause an attenuated form of the PLE and hypertriglyceridaemia syndrome" ([PMID 29875123](https://pubmed.ncbi.nlm.nih.gov/29875123/)).

**Quality of life.** No QoL instrument (EQ-5D, SF-36, PedsQL) has been used in DIAR10. The burden inferred from case reports includes:
- dependence on parenteral nutrition in the neonatal period (2026 case);
- growth failure;
- repeated hospital care.

---

## 4. Genetic / Molecular Information

**Gene.** PLVAP, HGNC:13635 (PLVAP), 19p13.11, NCBI Gene 83483, transcript NM_031310. PV1 is a type II single-pass transmembrane glycoprotein. It forms homodimers that build the radial fibrils of endothelial diaphragms (review: [Denzer 2023, PMID 36781482](https://pubmed.ncbi.nlm.nih.gov/36781482/)): "PLVAP is considered as a major factor influencing the permeability of endothelial cells."

**Reported disease variants (germline, biallelic)**
| Variant (NM_031310) | Type | Zygosity | Phenotype | Reference |
|---|---|---|---|---|
| c.1072C>T, p.Arg358* | Nonsense (NMD) | Homozygous | Severe PLE; death at 5 mo | Elkadri 2015, [PMID 26207260](https://pubmed.ncbi.nlm.nih.gov/26207260/) |
| c.988C>T, p.Gln330* | Nonsense | Homozygous | Fatal syndromic neonatal PLE | Broekaert 2018, [PMID 29661969](https://pubmed.ncbi.nlm.nih.gov/29661969/) |
| c.101T>C, p.Leu34Pro (NM_031310.2) | Missense (transmembrane/N-terminal region) | Homozygous | Attenuated PLE; onset at 2.5 y and 22 y | Kurolap 2018, [PMID 29875123](https://pubmed.ncbi.nlm.nih.gov/29875123/) |
| c.339dupT, p.Ala114Cysfs*9 | Frameshift (exon 1) | Homozygous | Fatal infantile PLE | Gorukmez 2019, [PMID 31215290](https://pubmed.ncbi.nlm.nih.gov/31215290/) |
| c.712C>T p.(Arg238Cys) + c.872G>C p.(Arg291Pro) (NM_031310.3) | Missense | Compound heterozygous (in trans) | Attenuated PLE; alive at 3 y | Zídková 2026, [PMID 42843634](https://pubmed.ncbi.nlm.nih.gov/42843634/) / [PMC13728968](https://pmc.ncbi.nlm.nih.gov/articles/PMC13728968) |

- **Elkadri 2015:** mutant mRNA and protein were absent, "presumably secondary to nonsense-mediated mRNA decay." The authors report "disruption of endothelial fenestrated diaphragms."
- **Broekaert 2018:** the variant is "predicted to result in complete loss of PLVAP protein expression."
- **Kurolap 2018:** "Electron microscopy and PLVAP immunohistochemistry demonstrated apparently normal diaphragm morphology, predicted to be functionally affected."
- **Gorukmez 2019:** described as "the fifth case reported with a mutation in PLVAP associated with PLE and DIAR10."

**Classification.** The two 2026 missense variants are "currently classified as variants of uncertain significance according to ACMG/AMP criteria." Their population frequencies are MAF 9.3×10⁻⁶ and 8.5×10⁻⁷, with CADD scores of 22.8 and 24.2 (PMC13728968). ClinVar classifications for the other variants were not retrieved. An in-silico study prioritized other nsSNPs (R26H, I35T, E175G, V44G, I39S) as potentially damaging. These are computational predictions only ([PMID 41428257](https://pubmed.ncbi.nlm.nih.gov/41428257/)).

**Functional consequence.** Loss of function: null alleles abolish the protein, and missense alleles are hypomorphic. No dominant-negative or gain-of-function mechanism has been described.

**Gene–disease validity.** Genomics England PanelApp rates PLVAP **Green** (high evidence) on its intestinal failure/congenital diarrhoea panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/514/gene/PLVAP/)).

**Not reported for this disease:** modifier genes, epigenetic mechanisms, chromosomal abnormalities, and somatic variants.

---

## 5. Environmental Information

No toxin, lifestyle or infectious trigger is known; the disease is purely genetic. Two unrelated findings involve PLVAP expression, not DIAR10:
- PLVAP is upregulated in vascular permeability states such as colitis models ([PMID 42061646](https://pubmed.ncbi.nlm.nih.gov/42061646/)).
- PLVAP is upregulated in hyperglycemic zebrafish ([PMID 41857066](https://pubmed.ncbi.nlm.nih.gov/41857066/)).

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic PLVAP variants (nonsense or frameshift → NMD; missense → presumed hypomorphic) **lead to** absent or dysfunctional PV1 protein in endothelial cells. This is shown for p.Arg358* in human tissue (PMID 26207260) and inferred for the others.
2. Absent PV1 **results in** loss of fenestral, stomatal and transendothelial-channel diaphragms. This is shown in humans (PMID 26207260) and in mice (PMID 23237953). For missense alleles, diaphragms look normal but are inferred to be functionally defective (PMID 29875123).
3. Loss of diaphragms **leads to** loss of the size-selective barrier of fenestrated capillaries, while the fenestrae themselves still form. Mouse evidence: "Loss of diaphragms did not affect the fenestrae and transendothelial channels formation but disrupted the barrier function of fenestrated capillaries" (Stan 2012, [PMID 23237953](https://pubmed.ncbi.nlm.nih.gov/23237953/)).
4. Barrier failure in intestinal mucosal capillaries **results in** plasma proteins (albumin, immunoglobulins) and lipoproteins leaking into the lamina propria and gut lumen. This is protein-losing enteropathy. Mouse: "severe noninflammatory protein-losing enteropathy" (PMID 23237953).
5. **Branch A:** enteric protein loss **leads to** hypoalbuminemia, hypoproteinemia and hypogammaglobulinemia. These **lead to** reduced oncotic pressure, which leads to edema/anasarca and effusions. The oncotic step is inferred physiology.
6. **Branch B:** dysregulated lipoprotein handling **results in** hypertriglyceridemia and hypercholesterolemia.
   - In mice, loss of liver sinusoidal PLVAP causes chylomicron-remnant accumulation, "milky plasma", steatosis and fibrosis (Herrnberger 2014, [PMID 25541982](https://pubmed.ncbi.nlm.nih.gov/25541982/)).
   - That the same hepatic mechanism operates in human hypertriglyceridemia is **inferred**.
7. **Branch C:** loss of the endothelial barrier in other fenestrated beds (kidney, eye, heart development, endocrine glands) may explain the extra-intestinal anomalies in the Broekaert patient. This is **speculative**.
8. Together, these **result in** the clinical picture: diarrhea, failure to thrive, infections from hypogammaglobulinemia (inferred), and death in infancy with null alleles.

**Upstream vs downstream.** The PV1/diaphragm defect is upstream. Protein and lipid loss are intermediate. Edema, growth failure and death are downstream.

**Cell-autonomy.** The defect is endothelial and cell-autonomous. Stan 2012: "Deletion of PV1 in endothelium, but not in the hematopoietic compartment, recapitulates the phenotype of global PV1 deletion, whereas endothelial reconstitution of PV1 rescues the phenotype."

**Immune component.** Mouse PV1 also regulates:
- lymphocyte and antigen entry into lymph nodes ("PLVAP forms a physical sieve…", [PMID 25665101](https://pubmed.ncbi.nlm.nih.gov/25665101/));
- exit of macrophage precursors from fetal liver ([PMID 27732581](https://pubmed.ncbi.nlm.nih.gov/27732581/));
- B-cell homeostasis ([PMID 27742829](https://pubmed.ncbi.nlm.nih.gov/27742829/)).

The relevance of these findings to human disease is unknown. The enteropathy itself is non-inflammatory.

**GO terms:** GO:0043114 (regulation of vascular permeability); GO:0045056 (transcytosis); GO:0005901 (caveola); GO:0005886 (plasma membrane); GO:0036053 (glomerular endothelium fenestra), relevant to the renal bed only. I did not retrieve a generic "fenestral diaphragm" GO CC term.

**CL terms:** CL:0000666 (fenestrated endothelial cell); CL:0002144 (capillary endothelial cell); CL:0000115 (endothelial cell); CL:1000398 (endothelial cell of hepatic sinusoid), relevant to the mouse lipid phenotype.

**Molecular profiling.** No transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data specific to DIAR10 were found.

---

## 7. Anatomical Structures Affected

**Primary**
- UBERON:0002108 (small intestine)
- UBERON:0001213 (intestinal villus)
- UBERON:0000030 (lamina propria)
- UBERON:0001982 (capillary), the fenestrated mucosal capillaries

**Secondary**
- UBERON:0002107 (liver): lipid handling (mouse)
- UBERON:0001179 (peritoneal cavity): ascites, HP:0001541 (Ascites); pleural effusion, HP:0002202 (Pleural effusion). These follow from anasarca; their occurrence in specific patients was not individually verified.
- Syndromic involvement in one patient: UBERON:0002113 (kidney), UBERON:0000948 (heart), UBERON:0000970 (eye).

**Body systems:** digestive, cardiovascular (microvascular endothelium), immune (secondary), and metabolic (lipids).

**Subcellular:** endothelial plasma membrane; caveolae (GO:0005901); fenestrae and transendothelial channels.

**Lateralization:** systemic, not applicable.

---

## 8. Temporal Development

**Onset**
- Null alleles: congenital, neonatal or early infantile.
- Missense alleles: childhood or adult. Kurolap's patients presented at 2.5 y and 22 y; the 2026 patient had oedema at 15 mo.
- The 2026 case also had IUGR and anhydramnios prenatally. A causal link to PLVAP is not established.

**Course**
- Null alleles: rapidly progressive and lethal in infancy (death at 5 mo in Elkadri).
- Missense alleles: chronic and lifelong, described as a "chronic, clinically stable course" (PMC13728968).

No disease staging, spontaneous remission or defined critical periods have been reported.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** fewer than 10 reported patients worldwide. No incidence data exist.
- **Penetrance:** appears complete for biallelic null alleles. Carriers (parents) are unaffected.
- **Expressivity:** variable, driven by allele class.
- **Consanguinity:** important in most families. The 2026 Czech family was non-consanguineous and compound heterozygous.

**Reported populations**
- Elkadri 2015: consanguineous family (Canadian center).
- Broekaert 2018: German center.
- Kurolap 2018: Israeli center.
- Gorukmez 2019: Turkey.
- Zídková 2026: Czech Republic.

**Not reported:** founder alleles, anticipation, germline mosaicism, sex bias, and carrier frequency. PLVAP-wide carrier frequency in gnomAD was not retrieved.

---

## 10. Diagnostics

**Laboratory findings that suggest PLE**
- Low serum albumin, total protein and IgG.
- High triglycerides and cholesterol.
- Electrolyte and calcium disturbances.
- Lymphopenia is common in PLE generally, but its occurrence in DIAR10 patients was not verified this session.

Fecal alpha-1-antitrypsin clearance is the standard confirmatory test for PLE. Its use in DIAR10 patients was not retrieved.

**Exclusions.** Rule out renal protein loss; the 2026 case had 24-h urine protein of 0.1 g. Rule out liver synthetic failure; liver enzymes were normal in the 2026 case.

**Histology and EM.** Endothelial PV1 immunostaining can be absent in null cases, and electron microscopy shows absent fenestral diaphragms (PMID 26207260). In missense cases, both EM and immunohistochemistry can look **normal** (PMID 29875123), so normal histology does not exclude the disease.

**Genetic testing**
- WES was diagnostic in all recent cases: Broekaert, Gorukmez, and trio WES in Zídková.
- Multigene congenital-diarrhea or intestinal-failure panels include PLVAP (PanelApp panels 514, 479 and 101; [Australian Congenital Diarrhoea panel](https://panelapp-aus.org/panels/89/gene/PLVAP/)).
- GTR lists tests ([GTR gene 83483](https://ncbi.nlm.nih.gov/gtr/genes/83483)).
- CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.

**Differential diagnosis**
- Primary intestinal lymphangiectasia, HP:0002593 (Intestinal lymphangiectasia).
- Other monogenic PLEs, e.g. CD55 deficiency (CHAPLE) and DGAT1 deficiency.
- Congenital diarrheas such as DIAR7, which GeneCards also links to PLVAP.
- Cardiac PLE (Fontan, constrictive pericarditis).
- Food-protein-induced PLE.
- Nephrotic syndrome and liver failure.

The distinguishing feature of DIAR10 is PLE combined with prominent hypertriglyceridemia and no lymphatic dilation. That last point is inferred and should be confirmed per case.

**Screening.** No newborn screening exists. Cascade carrier testing and prenatal testing are possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Null alleles:** 3 of the 4 homozygous null patients died in infancy. The fourth's outcome was not retrieved. The 2026 report summarizes that homozygous null variants caused neonatal or early-infantile disease with "high mortality."
- **Missense alleles:** survival into childhood and adulthood. Kurolap's oldest patient presented at 22 y, and the 2026 patient was alive at 3 y.
- **Main prognostic factor:** genotype, null versus missense.
- **Complications (inferred or reported):** anasarca, infection risk from hypogammaglobulinemia, growth failure, and electrolyte disturbance.

No survival statistics, QoL measures or prognostic biomarkers exist.

---

## 12. Treatment

No disease-specific therapy, trial or guideline exists. Retrieved reports describe only "supportive management" (2026 case) and neonatal parenteral nutrition. Usual PLE supportive measures can be considered, but **their use and efficacy in DIAR10 patients were not documented in the sources retrieved**:

| Measure | NCIT term |
|---|---|
| Parenteral nutrition | NCIT:C29484 (Total Parenteral Nutrition) |
| Albumin infusion | NCIT:C65218 (Albumin (Human)) |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) |
| Somatostatin analogue | NCIT:C711 (Octreotide) |
| Low-long-chain-fat, MCT-enriched diet | Medium-chain triglycerides, CHEBI:757465 (medium-chain triglycerides) |

- **Liver transplantation** (NCIT:C15271 (Liver Transplantation)) has **no** reported use.
- **Gene therapy:** mouse endothelial re-expression of PV1 rescues the phenotype (PMID 23237953). This proof of concept suggests endothelial-targeted gene replacement could be explored, but no human study exists.
- **Clinical trials:** none found. ClinicalTrials.gov was not specifically searched.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- Primary prevention through genetic counseling (NCIT:C15240 (Genetic Counseling)) for consanguineous or carrier couples, with prenatal or preimplantation testing for known familial variants.
- Secondary prevention: early WES (NCIT:C101295 (Whole Exome Sequencing)) in infants with PLE plus hypertriglyceridemia.
- Tertiary prevention: nutritional, protein and immunoglobulin replacement to prevent complications (inferred).
- No vaccine or public-health measures apply.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found; OMIA was not checked.
- Orthologs: mouse *Plvap* (NCBI Gene 84094; NCBITaxon:10090 (Mus musculus)); zebrafish *plvapa* (NCBI Gene 100136858) and *plvapb* (NCBI Gene 570276) (NCBITaxon:7955 (Danio rerio)).
- PV1's diaphragm function is conserved between mouse and zebrafish. In zebrafish, "plvapb mutants display deficiencies in fenestral diaphragms and increased density of hypophyseal fenestrae" (Gordon 2019, [PMID 31740533](https://pubmed.ncbi.nlm.nih.gov/31740533/)).
- No zoonotic relevance.

---

## 15. Model Organisms

**Mouse *Plvap*⁻/⁻ (global knockout)**
- Absent diaphragms, severe non-inflammatory PLE and early death (Stan 2012, PMID 23237953).
- Embryonic subcutaneous edema and hemorrhage; adults show "considerable retardation of postnatal growth and anemia" (Herrnberger 2012, [PMID 22782339](https://pubmed.ncbi.nlm.nih.gov/22782339/)).
- Hyperlipoproteinemia ("milky plasma") with chylomicron-remnant accumulation and steatohepatitis (PMID 25541982).
- Recapitulates PLE, hypoproteinemia and hypertriglyceridemia: good face validity.

**Mouse endothelial-specific deletion and rescue**
- Endothelial deletion reproduces the phenotype, and endothelial PV1 re-expression rescues it (PMID 23237953). This establishes endothelial causality.

**Other mouse findings**
- Absent Schlemm's canal stomatal diaphragms (PMID 23063469).
- Transient delay in retinal vascular development (PMID 30698992).
- Liver-sinusoid fenestration number preserved (PMID 31666588).
- Hepatic stellate-cell PLVAP regulates insulin signaling (PMID 40037362).

**Zebrafish**
- *plvapb* mutants (PMID 31740533).
- Tg(*plvap*:EGFP) reporter of immature or leaky brain endothelium (PMID 28365243).
- No zebrafish PLE model was reported.

**Limitations**
- Mouse knockouts often die early, and severity depends on strain background (not detailed here).
- No model of the human missense alleles (p.Leu34Pro, p.Arg238Cys, p.Arg291Pro) exists.
- Syndromic facial, renal, ocular and cardiac anomalies have not been modeled.
- No iPSC or organoid models were found.

**Resources:** MGI (*Plvap*), ZFIN (*plvapa*/*plvapb*).

---

### Key references (PMIDs)
- 26207260 Elkadri 2015 CMGH
- 29661969 Broekaert 2018 J Med Genet
- 29875123 Kurolap 2018 J Med Genet
- 31215290 Gorukmez 2019 Fetal Pediatr Pathol
- 42843634 Zídková 2026 Clin Genet ([PMC13728968](https://pmc.ncbi.nlm.nih.gov/articles/PMC13728968))
- 23237953 Stan 2012 Dev Cell
- 22782339 / 23063469 Herrnberger 2012
- 25541982 Herrnberger 2014 PLoS One
- 36781482 Denzer 2023 review
- 31740533 Gordon 2019 Development
- 25665101, 27732581, 27742829 (immune roles in mouse)

Other sources: [GeneCards PLVAP](https://www.genecards.org/card/PLVAP); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/514/gene/PLVAP/); [MedGen C4748579](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C4748579/index.html); [Abcam/UniProt](https://www.abcam.com/en-us/targets/plvap/22487); [ScienceDaily 2015](https://www.sciencedaily.com/releases/2015/07/150722101804.htm).

**Note on evidence.** Some quotes for the newest records (2025–2026) came from page summaries and should be checked against PubMed before deposit. The Zídková 2026 details were read from the full text.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 22 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 45 |
| Terms named correctly | 45 |
| Terms named as a **different** term | 0 |

50 of 51 terms resolved to a current term; the rest could not be looked up either way.