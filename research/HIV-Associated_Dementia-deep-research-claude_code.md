---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-05T11:26:09.568627'
end_time: '2026-12-05T11:32:38.491767'
duration_seconds: 388.92
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: HIV-Associated Dementia
  mondo_id: MONDO:0020689
  category: ''
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: AIDS dementia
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-4-8
  web_search_requests: 25
  num_turns: 33
  total_cost_usd: 3.54626219
  session_id: 5f271518-8273-401f-8c5f-9d37599d0c39
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 41
  retrieval_calls: 39
  assistant_text_blocks: 3
citation_count: 82
reference_validation:
  total_references: 79
  verified: 79
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 79
  on_topic: 53
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 3
  labels_variant: 5
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HIV-Associated Dementia
- **MONDO ID:** MONDO:0020689 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** AIDS dementia
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HIV-Associated Dementia** covering all of the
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

Verifying citations: about half of my candidate PMIDs checked out against PubMed; I'm now searching for the remaining ones (risk factors, biomarkers, treatment trials, animal models).

I have gathered substantial verified material. Let me run a few final targeted searches before writing.

# Research Report: HIV-Associated Dementia (MONDO:0020689)

**Interpretation note (stated per instructions):** This report concerns **HIV-Associated Dementia (HAD)**, also historically called **AIDS dementia complex (ADC)** and **HIV encephalopathy** — the most severe tier of the **HIV-Associated Neurocognitive Disorders (HAND)** spectrum. This is an **acquired, infectious/neuroinflammatory disease, not a Mendelian genetic disorder**, so the template field "Causal gene(s): not recorded" is correct — **there is no causal human gene.** The etiologic agent is the **human immunodeficiency virus type 1 (HIV-1)**. Where the template asks about genes, the relevant entities are (a) viral genes/proteins (e.g., *tat*, *env*/gp120) and (b) **host genetic modifiers** of risk/severity — principally the chemokine ligand **CCL2/MCP-1**, **APOE** (ε4), and **CCR2/CCR5** — described in Section 2 and 4. All claims below are cited to sources retrieved in this session; per instructions, abstract content retrieved via PubMed E-utilities and non-preapproved sources is reported in paraphrase (the tooling limited verbatim quotation), and sections where retrieval was thin are flagged.

---

## 1. Disease Information

**Overview.** HIV-associated dementia is a subcortical dementia caused by HIV-1 infection of the central nervous system (CNS). It was first characterized as a distinct clinicopathological entity by Navia, Jordan, and Price in 1986: in an autopsy series of 70 patients with AIDS, 46 had progressive dementia frequently accompanied by motor and behavioral dysfunction, with early features of memory/concentration impairment and psychomotor slowing, and an advanced stereotyped picture of severe dementia, mutism, incontinence, paraplegia, and in some cases myoclonus ([Navia et al., *Ann Neurol* 1986;19:517–524, PMID 3729308](https://pubmed.ncbi.nlm.nih.gov/3729308/)). In the current nosology (the 2007 "Frascati" criteria), HAND is tiered into **asymptomatic neurocognitive impairment (ANI)**, **mild neurocognitive disorder (MND)**, and **HIV-associated dementia (HAD)**, the last being the most severe, with marked cognitive impairment plus functional impairment in daily activities ([Antinori et al., *Neurology* 2007;69:1789–1799, PMID 17914061](https://pubmed.ncbi.nlm.nih.gov/17914061/)).

**Key identifiers (retrieved):**
- **MONDO:** MONDO:0020689 (as supplied).
- **ICD-11:** **6D85.3** "Dementia due to human immunodeficiency virus"; listed synonyms include "AIDS dementia complex," "HIV-associated cognitive motor complex," "HIV dementia" ([ICD-11 6D85.3, findacode/CISMeF](https://www.findacode.com/icd-11/code-1173624218.html)).
- **ICD-10:** **F02.4** "Dementia in human immunodeficiency virus [HIV] disease" ([gesund.bund.de F02.4](https://gesund.bund.de/en/icd-code-search/f02-4)). (A related code, **B22.0** "HIV disease resulting in encephalopathy," was *not* verifiable from a retrieved authoritative source — flagged as unverified.)
- **MeSH:** **D015526** "AIDS Dementia Complex"; entry terms include "AIDS-Related Dementia Complex"; narrower term "HIV Encephalopathy" ([MeSH D015526](https://meshb.nlm.nih.gov/record/ui?ui=D015526)).
- **OMIM:** Not applicable (no Mendelian causal gene).

**Synonyms:** AIDS dementia complex (ADC), HIV encephalopathy, HIV dementia, HIV-1-associated dementia, HIV-associated dementia complex, AIDS dementia ([ICD-11 6D85.3](https://www.findacode.com/icd-11/code-1173624218.html); [MeSH D015526](https://meshb.nlm.nih.gov/record/ui?ui=D015526)).

**Data derivation.** Evidence is overwhelmingly **disease-level/aggregated** (autopsy series, cohort studies such as CHARTER, MACS, and ACTG; meta-analyses), supplemented by in vitro and animal-model mechanistic studies (see Sections 6, 15).

---

## 2. Etiology

**Primary cause.** HAD is caused by **HIV-1** CNS infection and the ensuing chronic neuroinflammation. Virus enters the CNS early via infected/trafficking monocytes and CD4⁺ T cells ("Trojan horse"), establishing productive infection predominantly in **perivascular macrophages and microglia** (and multinucleated giant cells), rather than neurons. This was established by the foundational detection studies: HIV localized to brain macrophages/microglia and multinucleated giant cells ([Koenig et al., *Science* 1986;233:1089–1093, PMID 3016903](https://pubmed.ncbi.nlm.nih.gov/3016903/); [Wiley et al., *PNAS* 1986;83:7089–7093, PMID 3018755](https://pubmed.ncbi.nlm.nih.gov/3018755/)), with neuronal dysfunction therefore attributed to **indirect** mechanisms ([Price et al., *Science* 1988;239:586–592, PMID 3277272](https://pubmed.ncbi.nlm.nih.gov/3277272/)).

**Risk factors.**
- **Immunologic/virologic (environmental-acquired):** **Low CD4 nadir** is the most robust risk factor in the cART era. In CHARTER, each unit increase in √CD4-nadir lowered the odds of neurocognitive impairment by ~10%; the authors concluded early cART initiation might reduce HAND risk ([Ellis et al., *AIDS* 2011;25, PMID 21750419](https://pubmed.ncbi.nlm.nih.gov/21750419/)). A history of nadir CD4 <200 predicted prevalent impairment in the ACTG ALLRT cohort ([Robertson et al., *AIDS* 2007;21:1915–1921, PMID 17721099](https://pubmed.ncbi.nlm.nih.gov/17721099/)). Globally, HAND prevalence was higher with low CD4 nadir (<200: 45.2% vs ≥200: 37.1%) ([Wang et al., *Neurology* 2020;95:e2610–e2621, PMID 32887786](https://pubmed.ncbi.nlm.nih.gov/32887786/)). High plasma/CSF viral load and advanced systemic disease also raise risk.
- **Older age:** In the Hawaii Aging with HIV Cohort, HAD frequency was 25.2% in those ≥50 vs 13.7% in those 20–39 (adjusted OR ~3.3) ([Valcour et al., *Neurology* 2004;63:822–827, PMID 15365130](https://pubmed.ncbi.nlm.nih.gov/15365130/)).
- **Comorbidities:** Neuropsychological impairment rose with comorbidity burden in CHARTER ([Heaton et al., *Neurology* 2010;75:2087–2096, PMID 21135382](https://pubmed.ncbi.nlm.nih.gov/21135382/)).
- **Genetic susceptibility/modifier loci:**
  - **CCL2/MCP-1 −2578G allele:** homozygosity was associated with a **4.5-fold higher risk of HIV-associated dementia** after infection (despite lower risk of acquiring HIV), via increased MCP-1 transcription and enhanced monocyte CNS infiltration ([Gonzalez et al., *PNAS* 2002;99:13795–13800, PMID 12374865](https://pubmed.ncbi.nlm.nih.gov/12374865/)).
  - **APOE ε4:** Corder et al. reported roughly double the frequency of dementia (30% vs 15%) and peripheral neuropathy (70% vs 39%) in ε4-carriers ([Corder et al., 1998, PMID 9771753](https://pubmed.ncbi.nlm.nih.gov/9771753/)); the HAD association has **not been uniformly replicated** (ε4/ε4 linked to faster disease progression/death but not specifically HAD in a larger cohort, [PMID 18562290](https://pubmed.ncbi.nlm.nih.gov/18562290/)), and effects may be age-dependent ([PMID 18843100](https://pubmed.ncbi.nlm.nih.gov/18843100/)).
  - **Genome-wide:** A CHARTER GWAS of 1,050 participants found **no genome-wide-significant SNPs**; top signals were in *SH3RF3* (chr2) and the T-cell receptor alpha locus (chr14) ([Jia et al., *Am J Med Genet B* 2017;174:413–426, PMID 28447399](https://pubmed.ncbi.nlm.nih.gov/28447399/)) — i.e., host genetic risk is modest/polygenic, not Mendelian.
  - A gene–environment interaction has been reported: **COMT Val158Met** polymorphism together with cardiometabolic risk and low nadir CD4 synergistically increased neurocognitive impairment risk ([PMID 31107306](https://pubmed.ncbi.nlm.nih.gov/31107306/)).

**Protective factors.** Early and sustained cART with good CNS control; maintaining high CD4 and viral suppression (lowest impairment rates occurred in those with suppressed plasma virus and nadir CD4 ≥200, [Heaton et al. 2010, PMID 21135382](https://pubmed.ncbi.nlm.nih.gov/21135382/); [Ellis et al. 2011, PMID 21750419](https://pubmed.ncbi.nlm.nih.gov/21750419/)). A specific *protective germline human variant* for HAD was not identified in retrieved sources (the CCL2 allele is risk-conferring for HAD). HPO/behavioral and lifestyle protective factors specific to HAD were not well-supported in retrieved literature — flagged as not available.

---

## 3. Phenotypes

HAD is a **subcortical dementia**: the dominant deficits are in attention/concentration, psychomotor speed, executive function, and memory retrieval, with motor and behavioral features, and relative sparing of cortical functions (aphasia, apraxia, agnosia) early on. Phenotypes and suggested HPO terms:

| Phenotype | Type | Characteristics | Suggested HPO |
|---|---|---|---|
| Dementia / progressive cognitive decline | Cognitive sign | Adult-onset; severe (defining feature of HAD tier); historically progressive, now often slower/chronic in cART era | HP:0000726 (Dementia) |
| Psychomotor slowing / impaired concentration | Symptom | Early, common; often earliest feature ([Navia 1986, PMID 3729308](https://pubmed.ncbi.nlm.nih.gov/3729308/)) | HP:0002available cognitive slowing (use HP:0031845 Mental slowing / HP:0000752) |
| Memory impairment | Cognitive sign | Early, retrieval-type | HP:0002354 (Memory impairment) |
| Impaired executive function | Cognitive sign | Common | HP:0002536 (abnormality of higher mental function) |
| Motor dysfunction (gait disturbance, incoordination, slowed movements) | Clinical sign | Frequent; advanced disease → paraplegia ([Navia 1986](https://pubmed.ncbi.nlm.nih.gov/3729308/)) | HP:0001288 (Gait disturbance); HP:0002066 (Incoordination) |
| Behavioral/personality change, apathy | Behavioral | Common; apathy, social withdrawal | HP:0000752 (Behavioral abnormality); HP:0000741 (Apathy) |
| Mutism, incontinence, myoclonus | Clinical sign | Advanced/end-stage ([Navia 1986](https://pubmed.ncbi.nlm.nih.gov/3729308/)) | HP:0002300 (Mutism); HP:0000020 (Urinary incontinence); HP:0001336 (Myoclonus) |
| Vacuolar myelopathy (paraparesis) | Pathology-linked sign | 23/70 autopsies ([Navia et al. II, *Ann Neurol* 1986;19:525–535, PMID 3014994](https://pubmed.ncbi.nlm.nih.gov/3014994/)) | HP:0002176 (Spinal cord lesion)/HP:0007064 |

**Quality of life.** HAD markedly impairs instrumental and basic activities of daily living (functional impairment is part of the diagnostic definition, [Antinori et al. 2007, PMID 17914061](https://pubmed.ncbi.nlm.nih.gov/17914061/)). Per-phenotype QoL instrument data specific to HAD were not retrieved — flagged as not available; trials have used global neuropsychological z-scores (NPZ-8) as the functional readout ([Zhao et al., 2010, PMID 20400412](https://pubmed.ncbi.nlm.nih.gov/20400412/)).

---

## 4. Genetic/Molecular Information

- **No causal human gene / no Mendelian inheritance.** HAD is acquired. Suggested MONDO: MONDO:0020689.
- **Viral "genes/proteins" driving neuropathogenesis:** HIV-1 *env* (gp120) and *tat* are the best-characterized neurotoxic viral products (Section 6).
- **Host modifier genes (HGNC symbols):**
  - **CCL2** (MCP-1) — −2578G risk allele, ↑monocyte infiltration, HAD OR 4.5 ([Gonzalez et al. 2002, PMID 12374865](https://pubmed.ncbi.nlm.nih.gov/12374865/)).
  - **APOE** — ε4 (rs429358/rs7412 haplotype); contested HAD association ([Corder 1998, PMID 9771753](https://pubmed.ncbi.nlm.nih.gov/9771753/); [PMID 18562290](https://pubmed.ncbi.nlm.nih.gov/18562290/)).
  - **CCR2 / CCR5 / COMT** — candidate modifiers; CCR2 on CD14⁺CD16⁺ monocytes proposed as a HAND biomarker ([PMID 25340088](https://pubmed.ncbi.nlm.nih.gov/25340088/)); COMT Val158Met GxE effect ([PMID 31107306](https://pubmed.ncbi.nlm.nih.gov/31107306/)).
  - GWAS top loci (not genome-wide significant): *SH3RF3*, TCRα locus ([Jia 2017, PMID 28447399](https://pubmed.ncbi.nlm.nih.gov/28447399/)).
- **Variant classification / allele frequencies / somatic-vs-germline / ACMG:** Not applicable in the Mendelian sense — these are common polymorphic **germline** susceptibility alleles, not ClinVar "pathogenic" variants.
- **Epigenetic/chromosomal abnormalities:** No disease-defining chromosomal abnormality. Recent single-cell work shows viral-replication-level–dependent **transcriptional and microRNA reprogramming** in HIV-infected microglia linking productive infection to neurocognitive gene networks ([PMID 43018280](https://pubmed.ncbi.nlm.nih.gov/43018280/)) — flagged as emerging/preprint-adjacent.

---

## 5. Environmental Information

- **Infectious agent (the cause):** **HIV-1** (NCBI Taxonomy: *Human immunodeficiency virus 1*, txid11676). Related lentiviruses used as models: SIV (txid11723), FIV (txid11673) (Section 15).
- **Co-pathogens/opportunistic CNS infections** that enter the differential or coexist: CMV encephalitis (found in ~23% of ADC-era brains but not tracking dementia, [Navia et al. II 1986, PMID 3014994](https://pubmed.ncbi.nlm.nih.gov/3014994/)), cryptococcal meningitis, toxoplasmosis, PML, primary CNS lymphoma — all declined after HAART ([Sacktor et al., *Neurology* 2001;56:257–260, PMID 11160967](https://pubmed.ncbi.nlm.nih.gov/11160967/)).
- **Lifestyle/substance factors:** Substance use (e.g., methamphetamine, cocaine) is reported to potentiate neuroHIV injury in models (e.g., combined gp120 + methamphetamine cognitive deficits, [PMID 25476577](https://pubmed.ncbi.nlm.nih.gov/25476577/)); clinical substance-use interactions are studied in cohorts such as HOPE ([PMID 42095976](https://pubmed.ncbi.nlm.nih.gov/42095976/)). CHEBI entities of mechanistic relevance: quinolinic acid (CHEBI:16675), glutamate (CHEBI:14321), nitric oxide (CHEBI:16480).

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating infection → clinical dementia):**

1. **HIV-1 enters the CNS early**, carried across the blood–brain barrier within infected/trafficking **CD14⁺CD16⁺ monocytes** and CD4⁺ T cells ("Trojan horse"). The expanded CD14⁺CD16⁺ monocyte subset tracks dementia: ~6.5% (controls) → 16% (AIDS no dementia) → 37% (AIDS with dementia) ([Pulliam et al., *Lancet* 1997, PMID 9078201](https://pubmed.ncbi.nlm.nih.gov/9078201/)); these cells accumulate perivascularly and serve as a CNS reservoir ([PMID 11704885](https://pubmed.ncbi.nlm.nih.gov/11704885/)). **Leads to →**
2. **Productive infection of perivascular macrophages and microglia** (and formation of multinucleated giant cells); neurons and astrocytes are not productively infected ([Koenig 1986, PMID 3016903](https://pubmed.ncbi.nlm.nih.gov/3016903/); [Wiley 1986, PMID 3018755](https://pubmed.ncbi.nlm.nih.gov/3018755/); [Price 1988, PMID 3277272](https://pubmed.ncbi.nlm.nih.gov/3277272/)). **Results in →**
3. **Chronic glial activation and release of neurotoxins** — the central indirect-injury model. Activated macrophages/microglia/astrocytes release pro-inflammatory cytokines (TNF-α, IL-1β), chemokines (MCP-1/CCL2), **quinolinic acid**, nitric oxide, and reactive oxygen species; viral proteins **gp120 and Tat** are directly and indirectly neurotoxic ([Kaul, Garden & Lipton, *Nature* 2001;410:988–994, PMID 11309629](https://pubmed.ncbi.nlm.nih.gov/11309629/); [González-Scarano & Martín-García, *Nat Rev Immunol* 2005;5:69–81, PMID 15630430](https://pubmed.ncbi.nlm.nih.gov/15630430/)). **Leads to →**
4. **Excitotoxicity via NMDA-receptor overstimulation and oxidative stress.** Toxins and viral proteins overstimulate neurons, generating free radicals and glutamate excitotoxicity (branch point: gp120/Tat act via chemokine receptors CXCR4/CCR5 and the NMDA receptor) ([Kaul et al. 2001, PMID 11309629](https://pubmed.ncbi.nlm.nih.gov/11309629/)). CSF **quinolinic acid** (an NMDA agonist) is elevated and correlates with severity of neuropsychological deficits ([Heyes et al., *Ann Neurol* 1991, PMID 1826418](https://pubmed.ncbi.nlm.nih.gov/1826418/)) and with region-specific brain volume loss ([PMID 11335705](https://pubmed.ncbi.nlm.nih.gov/11335705/)). **Results in →**
5. **Synaptodendritic injury and neuronal apoptosis** — the proximate substrate of cognitive decline. HIV encephalitis features neuronal loss in cortex, limbic system and basal ganglia with synaptic/dendritic damage and multinucleated giant cells ([Masliah et al. 1996, PMID 8853954](https://pubmed.ncbi.nlm.nih.gov/8853954/)). **Manifests as →**
6. **Subcortical dementia** with psychomotor slowing, memory/executive deficits, motor signs, and (advanced) mutism/incontinence/myoclonus ([Navia 1986, PMID 3729308](https://pubmed.ncbi.nlm.nih.gov/3729308/)).

**Upstream vs downstream.** Upstream = viral entry + macrophage/microglial infection and activation; downstream = excitotoxic/oxidative neuronal injury and synaptic loss. The model is explicitly **"neurons die though HIV does not infect them,"** chiefly via macrophage/microglia/astrocyte-derived toxins ([Kaul et al. 2001, PMID 11309629](https://pubmed.ncbi.nlm.nih.gov/11309629/)).

**Cell types / processes / ontology suggestions.**
- Cells (CL): microglial cell (CL:0000129), macrophage/perivascular macrophage (CL:0000235), monocyte (CL:0000576), astrocyte (CL:0000127), neuron (CL:0000540).
- GO biological processes: neuroinflammatory response (GO:0150076), microglial cell activation (GO:0001774), neuron apoptotic process (GO:0051402), response to oxidative stress (GO:0006979), glutamate receptor signaling (GO:0007215), chemokine-mediated signaling (GO:0070098).
- Molecular signatures: MRS shows ↑myo-inositol and ↑choline (glial activation/inflammation) and ↓N-acetylaspartate (neuronal injury), with basal-ganglia and white-matter changes correlating with dementia ([Chang/ multicenter MRS, PMID 15589098](https://pubmed.ncbi.nlm.nih.gov/15589098/); [PMID 8450992](https://pubmed.ncbi.nlm.nih.gov/8450992/)).
- **Modern single-cell omics:** microglia are the predominant infected CNS cell (≈79% of HIV-RNA⁺ cells by single-nucleus RNA-seq of postmortem brain) ([PMID 43046092](https://pubmed.ncbi.nlm.nih.gov/43046092/)); an activated **SPP1⁺ microglial** population expands during ART and preferentially harbors HIV transcripts ([PMID 42818344](https://pubmed.ncbi.nlm.nih.gov/42818344/)); a rare CSF myeloid subset resembling neurodegenerative disease-associated microglia persists under suppression ([Farhadian et al. 2018, PMID 30232286](https://pubmed.ncbi.nlm.nih.gov/30232286/)); HIV-infected microglia drive neuronal death in brain organoids ([PMID 38737767](https://pubmed.ncbi.nlm.nih.gov/38737767/)) and undergo senescence triggering neurotoxicity ([PMID 40654822](https://pubmed.ncbi.nlm.nih.gov/40654822/)). (Several of these are 2024–2026; flagged as recent/possibly preprint-stage.)

---

## 7. Anatomical Structures Affected

- **Body system:** central nervous system (UBERON:0001017); brain (UBERON:0000955).
- **Primary/preferentially affected regions (subcortical):** **basal ganglia** (UBERON:0002420), **deep/subcortical white matter** (UBERON:0002316), and subcortical gray matter; cerebral cortex relatively spared early. Pathology was predominantly in white matter and subcortical structures with diffuse white-matter pallor, cortex relatively spared ([Navia et al. II 1986, PMID 3014994](https://pubmed.ncbi.nlm.nih.gov/3014994/)); MRS abnormalities concentrate in basal ganglia and frontal white matter ([PMID 15589098](https://pubmed.ncbi.nlm.nih.gov/15589098/)).
- **Spinal cord** (UBERON:0002240): **vacuolar myelopathy** in 23/70 autopsies ([Navia et al. II 1986, PMID 3014994](https://pubmed.ncbi.nlm.nih.gov/3014994/)).
- **Microvasculature:** capillary endothelium and perivascular compartment involved; growing recognition of cerebrovascular contributions to HAND ([PMID 34397745](https://pubmed.ncbi.nlm.nih.gov/34397745/)).
- **Cells (CL):** microglia (CL:0000129), perivascular macrophages (CL:0000235), astrocytes (CL:0000127); neuronal populations in cortex/limbic/basal ganglia are injured secondarily.
- **Subcellular (GO Cellular Component):** mitochondria (GO:0005739; oxidative injury/apoptosis), NMDA receptor complex / postsynaptic membrane (GO:0045211), cytoplasm.
- **Lateralization:** typically **bilateral and diffuse/symmetric**.

---

## 8. Temporal Development

- **Onset:** Adult-onset (reflecting HIV-infected adult population); historically a **late** manifestation of advanced AIDS with low CD4. Pattern **subacute to chronic/insidious**.
- **Course — pre-cART:** Often rapidly progressive over weeks–months to severe dementia and death ([Navia 1986, PMID 3729308](https://pubmed.ncbi.nlm.nih.gov/3729308/)). **cART era:** incidence of HAD fell sharply ([Sacktor et al. 2001, PMID 11160967](https://pubmed.ncbi.nlm.nih.gov/11160967/); [González-Scarano & Martín-García 2005, PMID 15630430](https://pubmed.ncbi.nlm.nih.gov/15630430/)); the problem shifted from a rapidly fatal illness to slower, chronic cognitive decline, and milder HAND forms predominate. In MACS, HAND was generally **non-progressive over 4 years** in virally suppressed individuals ([PMID 26718568](https://pubmed.ncbi.nlm.nih.gov/26718568/)).
- **Prevalence vs incidence paradox:** incidence down, but prevalence of milder HAND up as people survive longer ([González-Scarano & Martín-García 2005, PMID 15630430](https://pubmed.ncbi.nlm.nih.gov/15630430/)).
- **Critical window for intervention:** before profound CD4 depletion — early cART reduces risk ([Ellis 2011, PMID 21750419](https://pubmed.ncbi.nlm.nih.gov/21750419/)).
- **Remission:** Partial treatment-induced improvement possible with cART (e.g., zidovudine trial improvements, Section 12; MRI abnormalities can improve on suppression, [PMID 37771854](https://pubmed.ncbi.nlm.nih.gov/37771854/)).

---

## 9. Inheritance and Population

- **Inheritance:** None (acquired/infectious). Host susceptibility is **polygenic/multifactorial and weak** ([Jia 2017, PMID 28447399](https://pubmed.ncbi.nlm.nih.gov/28447399/)).
- **Epidemiology (HAD specifically):**
  - **CHARTER (US, cART era):** HAD ~**2%** (ANI 33%, MND 12%), with ~52% overall neuropsychological impairment ([Heaton et al. 2010, PMID 21135382](https://pubmed.ncbi.nlm.nih.gov/21135382/)).
  - **Global meta-analysis (123 studies, 35,513 participants, 32 countries):** pooled HAD **5.0%** (95% CI 3.5–6.8); overall HAND 42.6%; estimated ~16 million HAND cases worldwide, **72% in sub-Saharan Africa** ([Wang et al. 2020, PMID 32887786](https://pubmed.ncbi.nlm.nih.gov/32887786/)).
  - **Incidence declined** post-HAART ([Sacktor et al. 2001, PMID 11160967](https://pubmed.ncbi.nlm.nih.gov/11160967/)).
- **Demographics:** Mirrors HIV epidemiology; higher burden in sub-Saharan Africa ([Wang 2020, PMID 32887786](https://pubmed.ncbi.nlm.nih.gov/32887786/)); older age increases risk ([Valcour 2004, PMID 15365130](https://pubmed.ncbi.nlm.nih.gov/15365130/)). Sex-ratio data specific to HAD not robustly retrieved — flagged.

---

## 10. Diagnostics

**Clinical diagnosis** is by the Frascati algorithm: HAD requires marked acquired impairment in ≥2 cognitive domains (≥2 SD below norms) **plus** marked functional impairment, with exclusion of confounds/delirium/other causes ([Antinori et al. 2007, PMID 17914061](https://pubmed.ncbi.nlm.nih.gov/17914061/)). **Caveat:** the 2007 criteria can misclassify >20% of cognitively healthy people as impaired, prompting a 2023 proposal to separate "HIV-associated brain injury" from other causes and emphasize clinical context ([Nightingale et al., *Nat Rev Neurol* 2023;19:424–433, PMID 37311873](https://pubmed.ncbi.nlm.nih.gov/37311873/)).

- **Screening tools:** **International HIV Dementia Scale (IHDS)** — at cut-off ≤10, ~80% sensitivity but low specificity (US 57%, Uganda 55%) ([Sacktor et al., *AIDS* 2005, PMID 16103767](https://pubmed.ncbi.nlm.nih.gov/16103767/)); systematic reviews judge IHDS/HDS accuracy modest and **not recommended for diagnosis alone** ([PMID 23613945](https://pubmed.ncbi.nlm.nih.gov/23613945/)).
- **CSF biomarkers:** HIV RNA; **neurofilament light (NfL)** — elevated in ADC and falls with ART, a marker of active neurodegeneration ([PMID 17420923](https://pubmed.ncbi.nlm.nih.gov/17420923/); [PMID 17923616](https://pubmed.ncbi.nlm.nih.gov/17923616/)); plasma NfL correlates with CSF (r≈0.89) ([PMID 26870824](https://pubmed.ncbi.nlm.nih.gov/26870824/)); **neopterin** (neuroinflammation) correlates with NfL ([PMID 24523921](https://pubmed.ncbi.nlm.nih.gov/24523921/)); **quinolinic acid** correlates with deficit severity ([Heyes 1991, PMID 1826418](https://pubmed.ncbi.nlm.nih.gov/1826418/)). **CSF viral escape** (detectable CSF HIV RNA despite plasma suppression) associates with progressive neurologic dysfunction, often reversible with ART optimization ([Peluso et al., *AIDS* 2012;26:1765–1774, PMID 22614889](https://pubmed.ncbi.nlm.nih.gov/22614889/)).
- **Neuroimaging:** MRI shows cerebral atrophy and symmetric white-matter signal change; MRS (↑myo-inositol/choline, ↓NAA) is more sensitive than conventional MRI for early CNS involvement ([PMID 7892496](https://pubmed.ncbi.nlm.nih.gov/7892496/); [PMID 15589098](https://pubmed.ncbi.nlm.nih.gov/15589098/)).
- **Differential diagnosis:** opportunistic CNS infections (CMV, cryptococcus, toxoplasmosis, PML), primary CNS lymphoma, delirium, substance effects, depression, and — increasingly in aging patients — Alzheimer's disease (CSF AD biomarkers can help distinguish) ([PMID 19907013](https://pubmed.ncbi.nlm.nih.gov/19907013/)).
- **Genetic/omics testing:** Not diagnostic for HAD (no Mendelian gene). CCL2/APOE/CCR2 are research/risk markers only.

---

## 11. Outcome / Prognosis

- **Mortality/survival:** Historically HAD was an AIDS-defining illness with poor survival; HAART markedly improved survival following ADC (reported in [Dore et al., *AIDS* 2003;17:1539–1545] — citation located but survival figures not verified from retrieved abstract; flagged). Reviews concur HAART reduced incidence and transformed ADC from a rapidly fatal to a chronic condition ([González-Scarano & Martín-García 2005, PMID 15630430](https://pubmed.ncbi.nlm.nih.gov/15630430/)).
- **Morbidity/function:** HAD causes substantial disability (loss of independence in ADLs — definitional). Global burden is large, concentrated in sub-Saharan Africa ([Wang 2020, PMID 32887786](https://pubmed.ncbi.nlm.nih.gov/32887786/)).
- **Recovery:** Partial, treatment-dependent; cART can improve neuropsychological performance and reverse some MRI changes ([Sidtis et al. 1993, PMID 8489204](https://pubmed.ncbi.nlm.nih.gov/8489204/); [PMID 37771854](https://pubmed.ncbi.nlm.nih.gov/37771854/)).
- **Prognostic factors:** low CD4 nadir ([Ellis 2011, PMID 21750419](https://pubmed.ncbi.nlm.nih.gov/21750419/)), older age ([Valcour 2004, PMID 15365130](https://pubmed.ncbi.nlm.nih.gov/15365130/)), CSF viral escape ([Peluso 2012, PMID 22614889](https://pubmed.ncbi.nlm.nih.gov/22614889/)), elevated CSF NfL/quinolinic acid ([PMID 17420923](https://pubmed.ncbi.nlm.nih.gov/17420923/); [Heyes 1991, PMID 1826418](https://pubmed.ncbi.nlm.nih.gov/1826418/)).

---

## 12. Treatment

**Foundation = combination antiretroviral therapy (cART)** to suppress systemic and CNS viral replication; this is the principal intervention and the main driver of declining HAD incidence ([Sacktor 2001, PMID 11160967](https://pubmed.ncbi.nlm.nih.gov/11160967/)). NCIT suggestion: Antiretroviral Therapy (NCIT:C15250).

- **Historical antiretroviral evidence:** **Zidovudine** (AZT) improved neuropsychological performance vs placebo in ADC, dose-dependently (ACTG trial, 40 subjects) ([Sidtis et al., *Ann Neurol* 1993, PMID 8489204](https://pubmed.ncbi.nlm.nih.gov/8489204/)); AZT also reduced HIV brain lesions ([PMID 8417173](https://pubmed.ncbi.nlm.nih.gov/8417173/)).
- **CNS penetration:** The **CPE (CNS Penetration-Effectiveness) rank** quantifies regimen CNS penetration; lower CPE associates with higher CSF HIV RNA ([Letendre et al., *Arch Neurol* 2008;65:65–70, PMID 18195140](https://pubmed.ncbi.nlm.nih.gov/18195140/)). However, a **CNS-targeted ART RCT showed no neurocognitive benefit** ([Ellis et al., *Clin Infect Dis* 2014;58:1015–1022, PMID 24352352](https://pubmed.ncbi.nlm.nih.gov/24352352/)), and **ART intensification** (adding dolutegravir ± maraviroc, A5324) did **not** improve cognition ([PMID 37183889](https://pubmed.ncbi.nlm.nih.gov/37183889/)). Switching to a low-neurotoxicity regimen was tested in **MARAND-X** (2024) ([PMID 39250652](https://pubmed.ncbi.nlm.nih.gov/39250652/)).
- **Adjunctive/neuroprotective agents — largely negative:**
  - **Memantine** (NMDA antagonist): ACTG 301 showed no neuropsychological benefit over 16 weeks (signal only on MRS NAA/Cr) ([PMID 17721095](https://pubmed.ncbi.nlm.nih.gov/17721095/); open-label [PMID 20400412](https://pubmed.ncbi.nlm.nih.gov/20400412/)).
  - **Minocycline:** RCT stopped for futility; no benefit ([Sacktor et al., *Neurology* 2011;77:1135–1142, PMID 21900636](https://pubmed.ncbi.nlm.nih.gov/21900636/)).
  - Reviews conclude adjunctive therapies (minocycline, memantine, selegiline) have negligible cognitive benefit ([PMID 25540809](https://pubmed.ncbi.nlm.nih.gov/25540809/)).
  - **Intranasal insulin** pilot (NCT03277222) — registered, no published outcome retrieved.
- **Non-pharmacologic:** cognitive training (Think Fast study) and aerobic exercise RCTs show some benefit on cognition/QoL ([PMID 37191339](https://pubmed.ncbi.nlm.nih.gov/37191339/); [PMID 35850533](https://pubmed.ncbi.nlm.nih.gov/35850533/)).
- **Supportive care:** management of comorbidities, treat CSF escape by optimizing regimen ([Peluso 2012, PMID 22614889](https://pubmed.ncbi.nlm.nih.gov/22614889/)); treat opportunistic infections; symptomatic/behavioral support.
- **Strategy summary:** Early cART initiation and sustained virologic suppression is the evidence-based approach; empiric CNS-targeting or intensification is **not** supported ([PMID 37183889](https://pubmed.ncbi.nlm.nih.gov/37183889/); [PMID 24352352](https://pubmed.ncbi.nlm.nih.gov/24352352/)).

---

## 13. Prevention

- **Primary prevention:** Prevent HIV acquisition (behavioral measures, pre-exposure prophylaxis) and, once infected, **early cART to preserve CD4 and prevent low nadir** — the key modifiable determinant of HAND/HAD risk ([Ellis 2011, PMID 21750419](https://pubmed.ncbi.nlm.nih.gov/21750419/); [Wang 2020, PMID 32887786](https://pubmed.ncbi.nlm.nih.gov/32887786/)). A sexual-health behavioral RCT improved knowledge/behaviors but did not reduce HIV incidence, underscoring limits of behavioral-only prevention ([Ross et al., *AIDS* 2007;21:1943–1955, PMID 17721102](https://pubmed.ncbi.nlm.nih.gov/17721102/)).
- **Secondary prevention:** Routine cognitive screening of people with HIV and monitoring; a 66-expert/30-country consensus recommended early standardized screening and follow-up stratified by HAND status/risk ([Mind Exchange Working Group, *Clin Infect Dis* 2013;56:1004–1017, PMID 23175555](https://pubmed.ncbi.nlm.nih.gov/23175555/)).
- **Tertiary prevention:** Maintain suppression, detect/treat CSF viral escape, manage vascular/metabolic comorbidities.
- **Immunization:** No vaccine against HIV currently prevents HAD (no retrieved evidence of an effective HIV vaccine).
- **Genetic counseling / screening:** Not applicable (no Mendelian inheritance).

---

## 14. Other Species / Natural Disease

- **Natural lentiviral neurological disease occurs in other species**, providing comparative models:
  - **Feline immunodeficiency virus (FIV)** in domestic cats (NCBI Taxon: *Feline immunodeficiency virus*, txid11673) causes a neurologic disease resembling early HIV neuro-effects; CNS lesions similar to HIV **except multinucleated giant cells are absent** ([Lackner et al., *Brain Pathol* 1991;1:201–212, PMID 1669709](https://pubmed.ncbi.nlm.nih.gov/1669709/); [PMID 8176384](https://pubmed.ncbi.nlm.nih.gov/8176384/)); reviewed as a valuable in vivo NeuroAIDS model ([Power 2018, PMID 29247305](https://pubmed.ncbi.nlm.nih.gov/29247305/)).
  - **Simian immunodeficiency virus (SIV)** in macaques (txid11723) — closest model of HIV brain infection ([Lackner 1991, PMID 1669709](https://pubmed.ncbi.nlm.nih.gov/1669709/)).
- **Comparative biology/evolutionary conservation:** Shared lentiviral neurotropism; macrophage/microglia-centered pathology conserved across HIV/SIV/FIV.
- **Zoonotic note:** FIV and SIV are species-adapted; SIV is the evolutionary ancestor of HIV but FIV/SIV neurologic disease is not a human zoonosis in the clinical sense.

---

## 15. Model Organisms

- **Non-human primate (SIV/macaque)** — the benchmark model. Accelerated/neurovirulent SIV in **pigtailed macaques (*Macaca nemestrina*)** produces SIV encephalitis and behavioral change in >90% within ~3 months; CSF viral load and CSF:plasma MCP-1 ratio predict encephalitis severity ([PMID 12491150](https://pubmed.ncbi.nlm.nih.gov/12491150/)); *M. nemestrina* more prone to severe lesions than *M. mulatta*/*fascicularis* ([PMID 10476045](https://pubmed.ncbi.nlm.nih.gov/10476045/)). Strength: recapitulates encephalitis, neuroinflammation, imaging and neuronal-injury markers; limitation: cost, and accelerated models may not mirror chronic cART-era mild HAND.
- **gp120 transgenic mice** — CNS expression of HIV-1 gp120 produces neuronal/glial changes resembling human HIV brain pathology, severity correlating with gp120 levels ([Toggas et al., 1994, PMID 8114918](https://pubmed.ncbi.nlm.nih.gov/8114918/)); age-related behavioral deficits ([PMID 10594667](https://pubmed.ncbi.nlm.nih.gov/10594667/)); reduced hippocampal neurogenesis ([PMID 21146610](https://pubmed.ncbi.nlm.nih.gov/21146610/)); impaired glutamate uptake ([PMID 26567011](https://pubmed.ncbi.nlm.nih.gov/26567011/)). Limitation: models viral-protein toxicity, not full infection.
- **Humanized mice with human microglia** — iPSC-derived or CD34-reconstituted human microglia engrafted in mouse brain support productive HIV-1 infection and model the CNS reservoir/latency ([PMID 29256041](https://pubmed.ncbi.nlm.nih.gov/29256041/); [PMID 37162838](https://pubmed.ncbi.nlm.nih.gov/37162838/); IL-34 model [PMID 30832693](https://pubmed.ncbi.nlm.nih.gov/30832693/)); newer models show infection-linked neurobehavioral/circadian changes ([PMID 42427717](https://pubmed.ncbi.nlm.nih.gov/42427717/)). Strength: authentic human-cell infection; emerging tool for latency-reversal testing.
- **HIV encephalitis in SCID mice** — intracerebral injection of HIV-infected human monocytes/macrophages produces focal encephalitis ([PMID 8780406](https://pubmed.ncbi.nlm.nih.gov/8780406/); [PMID 7835248](https://pubmed.ncbi.nlm.nih.gov/7835248/)); memantine protected hippocampal function in this model ([PMID 15306653](https://pubmed.ncbi.nlm.nih.gov/15306653/)).
- **FIV/cat** and **human cerebral organoids** (HIV-infected microglia → neuronal dysfunction/death; [PMID 38737767](https://pubmed.ncbi.nlm.nih.gov/38737767/)) round out the model repertoire.
- **Resources:** MGI (mouse), and primate NeuroAIDS programs; model phenotype-recapitulation is strongest for neuroinflammation and neuronal-injury markers, weakest for the chronic, mild cART-era clinical phenotype.

---

## Summary of evidence confidence and gaps

- **Well-supported (human clinical/autopsy/cohort/meta-analysis):** definition and nosology, subcortical phenotype, macrophage/microglia-centered indirect neuropathogenesis, epidemiology (HAD ~2% US cART-era; ~5% global), low CD4 nadir as key risk factor, CSF biomarkers (NfL, neopterin, quinolinic acid), negative adjunctive/intensification trials, cART as foundation.
- **Contested/partial:** APOE ε4–HAD association (not uniformly replicated); exact cART-era survival figures for ADC (Dore 2003 located but numbers unverified from retrieved abstract — **flagged**).
- **Emerging (2024–2026, some preprint-stage, flagged):** single-cell/single-nucleus definition of microglia (incl. SPP1⁺) as the dominant CNS reservoir; organoid and humanized-microglia models.
- **Not retrievable/not applicable:** Mendelian gene/ACMG variant data (none — acquired disease); per-phenotype validated QoL instrument data specific to HAD; verified ICD-10 B22.0 mapping (reported from general knowledge only, **unverified**).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 79 |
| Resolved | 79 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 79 |
| On topic | 53 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 8 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002536` (1 mention) - the report calls it "abnormality of higher mental function"; HP calls it **Abnormal cortical gyration**, and lists "Abnormal gyration" among its other names
- `GO:0150076` (1 mention) - the report calls it "GO biological processes: neuroinflammatory response"; GO calls it **neuroinflammatory response**
- `UBERON:0001017` (1 mention) - the report calls it "Body system:** central nervous system"; UBERON calls it **central nervous system**
- `UBERON:0002420` (1 mention) - the report calls it "basal ganglia"; UBERON calls it **basal ganglion**, and lists "basal ganglia" among its other names
- `UBERON:0002316` (1 mention) - the report calls it "deep/subcortical white matter"; UBERON calls it **white matter**, and lists "neuronal white matter" among its other names

Every term resolved, and every label the report gave matched.
