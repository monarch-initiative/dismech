---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:48:16.975446'
end_time: '2026-12-24T16:54:48.958770'
duration_seconds: 391.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MYH9-Related Disease
  mondo_id: MONDO:0015912
  category: Mendelian
  causal_genes: MYH9
  omim_id: OMIM:153640, OMIM:155100, OMIM:600208, OMIM:605249
  synonyms: Epstein syndrome; FTNS; Fechtner syndrome; MATINS; MHA; MYH9 related disorders;
    MYH9-RD; MYH9-related disorder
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
  - claude-opus-4-8
  web_search_requests: 10
  num_turns: 23
  total_cost_usd: 1.6055433949999998
  session_id: 421933da-7b1b-41aa-bd74-3778412551db
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  tool_calls: 75
  retrieval_calls: 69
  assistant_text_blocks: 7
citation_count: 25
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 16
  on_topic: 14
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 31
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MYH9-Related Disease
- **MONDO ID:** MONDO:0015912 (if available)
- **Causal gene(s):** MYH9
- **OMIM:** OMIM:153640, OMIM:155100, OMIM:600208, OMIM:605249
- **Synonyms:** Epstein syndrome; FTNS; Fechtner syndrome; MATINS; MHA; MYH9 related disorders; MYH9-RD; MYH9-related disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MYH9-Related Disease** covering all of the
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

I'll research MYH9-Related Disease comprehensively. Let me start by retrieving from authoritative sources in parallel.

Let me fetch the key authoritative sources and run additional searches in parallel.

Good material. Let me retrieve more on mechanism, epidemiology, diagnostics, and verify ontology terms.

Let me look up ontology terms via EBI OLS and verify identifiers, plus retrieve GeneReviews content another way.

Curl needs approval (non-interactive). Let me use the web-fetch agent for ontology lookups via the OLS API.

I have strong material. Let me fill remaining gaps on management specifics, nephropathy mechanism, and a couple more ontology terms.

I now have enough well-sourced material to write the report. Note on scope: I am reporting on the **Mendelian autosomal-dominant MYH9-related disease** (MONDO:0015912), caused by heterozygous *MYH9* mutations — distinct from the noncoding *MYH9* "E1 risk haplotype" that was reported as a susceptibility locus for kidney disease in African Americans and later largely attributed to the neighboring *APOL1* gene; I treat that GWAS story separately where relevant.

---

# MYH9-Related Disease — Comprehensive Research Report

**Scope/interpretation note:** This report covers the Mendelian, autosomal-dominant disorder **MYH9-related disease (MYH9-RD)**, `MONDO:0015912 (macrothrombocytopenia and granulocyte inclusions with or without nephritis or sensorineural hearing loss)`, caused by heterozygous pathogenic variants in **MYH9** (`HGNC:7579 (MYH9)`), which encodes the heavy chain of non-muscle myosin IIA (NMMHC-IIA / myosin-9). Where sources could only be reached as PMC articles, journal pages, or via secondary aggregators (MedlinePlus, StatPearls), I say so; the GeneReviews chapter and PubMed/MedlinePlus pages returned bot-check or proxy blocks and could not be read directly, so claims attributed to them come from indexed search snippets and are flagged.

---

## 1. Disease Information

MYH9-RD is a single autosomal-dominant disorder of non-muscle myosin IIA that unifies four historically separate syndromes — **May-Hegglin anomaly, Sebastian syndrome, Fechtner syndrome, and Epstein syndrome**. All affected individuals are born with **thrombocytopenia and large/giant platelets** (congenital macrothrombocytopenia with leukocyte inclusions), and a subset develop one or more non-congenital features later in life: **sensorineural hearing loss, proteinuric nephropathy that can progress to kidney failure, presenile cataract, and elevated liver enzymes** ([Seri et al. 2003, Medicine, PMID 12792306](https://pubmed.ncbi.nlm.nih.gov/12792306/); [MedlinePlus: MYH9-related disorder](https://medlineplus.gov/genetics/condition/myh9-related-disorder) — secondary). Seri et al. 2003 concluded that these four named entities "are not distinct … but rather a single disorder with a continuous clinical spectrum," prompting the unifying term MYH9-RD ([PMID 12792306](https://pubmed.ncbi.nlm.nih.gov/12792306/)).

**Key identifiers:**
- MONDO: **MONDO:0015912** (verified via OLS; label "macrothrombocytopenia and granulocyte inclusions with or without nephritis or sensorineural hearing loss")
- OMIM (per template and corroborated by sources): 155100 (May-Hegglin anomaly / MATINS), 153640 (Fechtner syndrome), 605249 (Sebastian syndrome), 153650 (Epstein syndrome); the condition is grouped in OMIM under the term **MATINS** (macrothrombocytopenia and granulocyte inclusions with/without nephritis and sensorineural hearing loss) ([PMC6671427](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671427))
- Gene: **MYH9**, `HGNC:7579`; chromosome 22q12.3, >106 kbp, 41 exons ([search snippet of GeneReviews/Semin Thromb Hemost 2009](https://thieme-connect.de/products/ejournals/html/10.1055/s-0029-1220327))
- Synonyms: MYH9-RD, MYH9-related disorder(s), May-Hegglin anomaly (MHA), Fechtner syndrome (FTNS), Sebastian syndrome, Epstein syndrome, "Alport syndrome with macrothrombocytopenia" (obsolete) ([PMC6671427](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671427)).

**Information source type:** The core knowledge base is **aggregated disease-level** evidence — principally the **Italian Registry for MYH9-RD** (e.g., 255 patients/121 families in Pecci et al. 2014) and a French cohort — supplemented by individual case reports; it is not primarily EHR-derived ([Pecci et al. 2014, PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).

---

## 2. Etiology

**Primary cause — genetic:** Heterozygous (monoallelic) pathogenic variants in **MYH9**. MYH9-RD is a monogenic, fully genetic disease; there is no infectious or environmental cause of the disorder itself ([Seri et al. 2003, PMID 12792306](https://pubmed.ncbi.nlm.nih.gov/12792306/); [PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).

**Genetic risk factors / genotype as the dominant determinant:** The specific *MYH9* residue affected is the principal determinant of which non-congenital features develop and how severely — i.e., genotype is the main "risk factor." Six residues — **S96, R702, R1165, D1424, E1841, and R1933** — account for roughly 80–85% of families ([Pecci et al. 2014, PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)). Motor (head)-domain substitutions (especially **R702**) carry the highest risk of early kidney failure and deafness; tail/rod and C-terminal truncating variants (e.g., **R1933\***, **E1841K**, **D1424N**) carry lower risk of non-congenital disease ([PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).

**Modifier factors:** For the coiled-coil mutations that nonetheless progress to ESRD, Pecci et al. suggested additional genetic or environmental modifiers are likely, since no second *MYH9* mutation was found in screened ESRD patients (from the article's Discussion, via extracted summary of [PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870) — treat as provisional).

**Environmental / lifestyle risk & protective factors:** No established environmental or lifestyle risk or protective factors cause or prevent MYH9-RD. The one actionable non-genetic factor is a **phenotype modifier on bleeding**: antiplatelet/anticoagulant drugs and other hemostatic challenges increase bleeding risk, and conventional cardiovascular risk management / blood-pressure control is relevant to nephropathy progression (general clinical consensus; not a disease-causing factor). **Not applicable/not found:** no toxin, radiation, dietary, or infectious trigger of MYH9-RD was identified in retrieved sources.

**Gene–environment interactions:** In the context of the *acquired* nephropathy, the common **E1841K** variant "alters podocyte cytoskeletal structure and renders podocytes more susceptible to injury after a damaging stimulus," implying a gene-by-second-hit interaction at the kidney ([search snippet, podocyte Myh9 literature; see §6](https://insight.jci.org/references/scholar/344/B30)). This is distinct from the *APOL1/MYH9* susceptibility story below.

**Important distinction (separate from Mendelian MYH9-RD):** A noncoding **MYH9 "E1 risk haplotype"** was identified by GWAS in 2008 as a major susceptibility locus for non-diabetic ESRD/FSGS in African Americans; subsequent fine-mapping attributed most of that signal to the adjacent **APOL1** gene (after adjusting for APOL1 variants, the MYH9 association was largely lost) ([search snippets; APOL1/MYH9 reviews, e.g. PMC3133349](https://pmc.ncbi.nlm.nih.gov/articles/PMC3133349); [Nature Medicine nm.4287](https://www.nature.com/articles/nm.4287.pdf)). This common-variant susceptibility is **not** the Mendelian MYH9-RD that is the subject of this report.

---

## 3. Phenotypes

Frequencies below are drawn chiefly from the Italian Registry genotype-phenotype analysis (255 patients/121 families; [Pecci et al. 2014, PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)) and secondary summaries (MedlinePlus, StatPearls). Per-genotype risk percentages in the table under §4 come from a model-extracted summary of PMC6233870 and should be verified against the full article.

| Phenotype | Type | Onset | Frequency | Course | Suggested ontology term |
|---|---|---|---|---|---|
| Thrombocytopenia | Lab abnormality / clinical sign | Congenital | ~100% (defining) | Stable, lifelong | `HP:0001873 (Thrombocytopenia)` |
| Giant/large platelets (macrothrombocytopenia) | Lab abnormality | Congenital | ~100% (defining) | Stable | `HP:0040185 (Macrothrombocytopenia)`; `HP:0001902 (Giant platelets)` |
| Leukocyte (neutrophil) cytoplasmic inclusions (Döhle-like bodies) | Lab/pathology sign | Congenital | Very common (not always visible on smear) | Stable | — (no confident HP term retrieved) |
| Bleeding tendency (usually mild: epistaxis, gum bleeding, menorrhagia, bruising) | Symptom/sign | Lifelong | Variable; many mild/none | Episodic, trigger-related | `HP:0001892 (Abnormal bleeding)`; `HP:0000421 (Epistaxis)`; `HP:0000225 (Gingival bleeding)`; `HP:0000132 (Menorrhagia)` |
| Sensorineural hearing loss | Clinical sign | Congenital→young adult | Common; genotype-dependent (see §4) | Progressive | `HP:0000407 (Sensorineural hearing impairment)` |
| Nephropathy (proteinuria→hematuria→CKD) | Lab/clinical | Usually early adulthood | ~30–70% (varies by source & genotype) | Progressive; may reach ESRD | `HP:0000112 (Nephropathy)`; `HP:0000093 (Proteinuria)`; `HP:0000790 (Hematuria)`; `HP:0003774 (Stage 5 chronic kidney disease)` |
| Presenile cataract | Clinical sign | Young/middle adult | Least common feature | Progressive | `HP:0000518 (Cataract)` |
| Elevated liver transaminases (usually asymptomatic) | Lab abnormality | Variable | Reported in subset (e.g., 7 patients in one renal cohort) | Usually stable/benign | `HP:0002910 (Elevated circulating hepatic transaminase concentration)` |

**Onset & progression summary:** Hematologic features (thrombocytopenia, giant platelets, inclusions) are **congenital and stable**; hearing loss, nephropathy, and cataract are **non-congenital, progressive**, and emerge from childhood to adulthood depending on genotype ([PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870); [MedlinePlus](https://medlineplus.gov/genetics/condition/myh9-related-disorder) — secondary).

**Severity:** Bleeding is typically mild-to-moderate and many patients are asymptomatic despite low counts; serious/spontaneous bleeding is less common but possible, especially around surgery or trauma ([StatPearls, May-Hegglin Anomaly](https://www.statpearls.com/articlelibrary/viewarticle/24793) — secondary).

**Quality-of-life impact:** Retrieved sources do not provide formal QoL instrument (EQ-5D/SF-36/PROMIS) data specific to MYH9-RD. The principal QoL burdens inferred from clinical descriptions are progression to dialysis/transplant (nephropathy), communication disability (hearing loss), and visual impairment (cataract), plus bleeding-related activity restrictions. **Formal QoL metrics: not found** in retrieved literature.

---

## 4. Genetic / Molecular Information

**Causal gene:** **MYH9** (`HGNC:7579`), 22q12.3, 41 exons, encoding **NMMHC-IIA / myosin-9** (UniProt P35579) ([Semin Thromb Hemost 2009 snippet](https://thieme-connect.de/products/ejournals/html/10.1055/s-0029-1220327)).

**Pathogenic variant classes:** Predominantly **missense** substitutions at conserved residues of the motor (head) domain and the coiled-coil rod, plus **nonsense/frameshift truncating** variants affecting the C-terminal non-helical tailpiece ([PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)). Pecci et al. identified **34 different mutations** across 121 families, with six hotspot residues (S96, R702, R1165, D1424, E1841, R1933) accounting for ~80–85% of cases ([PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)). An earlier cohort found the four most frequent were **R702C, D1424N, E1841K, and R1933X** ([Heath/Seri cohort, PMID 11590545](https://pubmed.ncbi.nlm.nih.gov/11590545/)).

**Variant classification & NGS:** Variants are classified per ACMG/AMP; a dedicated NGS pathogenicity-prediction study for MYH9-RD exists ([Next-generation sequencing for the diagnosis of MYH9-RD, PMID 31562665](https://pubmed.ncbi.nlm.nih.gov/31562665/)). (ClinVar/VarSome not directly retrieved in this session.)

**Origin:** **Germline, autosomal dominant**; a substantial fraction arise **de novo** (reported ~30% in the literature; exact figure not re-verified here). **Somatic variants are not a feature** of this Mendelian disease (COSMIC/somatic context relates to cancer biology of MYH9, not MYH9-RD).

**Functional consequence:** Dominant mechanism — most evidence supports **dominant-negative / assembly-disrupting** effects (rod mutations impair NMMHC-IIA filament assembly; motor-domain mutations impair ATPase/actin-based motor function) ([Franke et al. 2005 snippet](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348894); see §6).

**Genotype–phenotype correlations** (abstract-verified statements from [PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)):
- *Verbatim:* "**Mutations hitting residue R702 demonstrated a complete penetrance for early-onset ESRD and deafness.**"
- *Verbatim:* "**The p.D1424H substitution associated with high risk of developing all the non-congenital manifestations of disease.**"
- *Verbatim:* "**Patients with p.E1841K, p.D1424N and C-terminal deletions had low risk of non-congenital defects.**"
- R1165 substitutions / hydrophobic-seam head-domain mutations: high deafness risk but low nephropathy/cataract risk.

**Per-genotype risk percentages** (⚠️ from a model-extracted partial-text summary of PMC6233870 — verify against the full article before use):

| Genotype | Nephropathy | Deafness | Cataract |
|---|---|---|---|
| R702 (all) | ~77% | ~93% | ~14% |
| R702C | ~89% | ~94% | ~22% |
| R702H | ~55% | ~90% | 0% |
| D1424H | ~48% | ~78% | ~45% |
| D1424N | 0% | ~9% | 0% |
| R1165 (group) | ~19% | ~53% | ~18% |
| E1841 (group) | ~18% | ~43% | ~23% |
| R1933* | ~2% | ~21% | ~2% |
| C-terminal (NHT) deletions | ~4% | ~23% | ~5% |

**Genotype counts (Table 1, verbatim)** from PMC6233870, total enrolled (families): S96L 6(5); R702C 19(17); R702H 11(6); R702S 1(1); R1165C 18(8); R1165L 5(2); D1424H 33(9); D1424N 13(8); D1424Y 7(3); E1841K 34(15); R1933* 44(20).

**Modifier genes / epigenetics / chromosomal abnormalities:** No validated Mendelian modifier gene is established; additional modifiers are hypothesized for coiled-coil-mutation ESRD (above). **Epigenetic mechanisms and chromosomal abnormalities: not reported / not applicable** for this single-gene disorder in retrieved sources.

**Allele frequencies:** Pathogenic MYH9-RD variants are private/rare; population-database (gnomAD) frequencies were **not directly retrieved** in this session.

---

## 5. Environmental Information

MYH9-RD is a **monogenic disorder with no established environmental, lifestyle, or infectious cause**. Döhle-like neutrophil inclusions resembling those of MYH9-RD can be seen transiently in **reactive inflammatory/infectious** states, which is a diagnostic pitfall (mimic), not an etiology ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24793); [Lab Invest 2003 immunofluorescence study, PMID 12533692](https://pubmed.ncbi.nlm.nih.gov/12533692/)). Environmental relevance is limited to **secondary-hit modifiers** of the acquired nephropathy and to **bleeding-risk modifiers** (antiplatelet drugs, trauma, surgery). **Infectious agents: not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **heterozygous MYH9 mutation** alters NMMHC-IIA either in the **motor/head domain** (actin-binding/ATPase, e.g., R702C) or in the **coiled-coil rod / non-helical tailpiece** (e.g., E1841K, D1424N, R1933*) → **leads to** a structurally/functionally abnormal myosin-9 heavy chain (`HGNC:7579`) ([Franke et al. 2005 snippet, PMC7348894](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348894)).
2. The mutant chain **results in** defective non-muscle myosin IIA function — rod mutations impair **bipolar filament assembly/lateral packing**; motor mutations impair **actin-activated ATPase and force generation** (dominant-negative, since one mutant allele perturbs the dimeric/filament machinery) ([Franke et al. 2005 snippet](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348894); mouse functional data below). *Inferred* that these two lesion classes converge on reduced actomyosin contractility.
3. In **neutrophils**, abnormal NMMHC-IIA **leads to** its mislocalization into cytoplasmic **aggregates (Döhle-like inclusions)** — demonstrated in every neutrophil of mutation carriers by immunofluorescence ([Kunishima et al. 2003, Lab Invest, PMID 12533692](https://pubmed.ncbi.nlm.nih.gov/12533692/)).
4. In **megakaryocytes**, impaired myosin IIA contractility **results in** abnormal proplatelet formation and megakaryocyte migration/ectopic platelet release → **leads to** reduced platelet number and abnormally large platelets (**macrothrombocytopenia**) ([Blood 2020 megakaryocyte study snippet, PMC7243143](https://pmc.ncbi.nlm.nih.gov/articles/PMC7243143); knock-in mouse models below).
5. In **platelets**, cytoskeletal myosin dysfunction additionally **results in** reduced platelet contractile forces → **contributes to** impaired hemostasis/bleeding (demonstrated in mouse models; tranexamic acid improved hemostasis) ([Science Advances 2022 / bioRxiv 2021](https://www.biorxiv.org/content/10.1101/2021.11.10.468045.full.pdf)).
6. In the **kidney podocyte** (`CL:0000653`), mutant/deficient NMMHC-IIA **leads to** a disorganized actomyosin cytoskeleton and foot-process vulnerability; after a **second injurious hit**, this **results in** proteinuria and **focal segmental glomerulosclerosis**-type injury progressing to CKD/ESRD. Branch point: whether injury manifests depends on genotype + modifier/second hit ([podocyte-specific Myh9-knockout mouse, JCI Insight snippet](https://insight.jci.org/references/scholar/344/B30); E1841K podocyte-susceptibility snippet). *Mechanism of progression after proteinuria onset is explicitly stated to be unclear* ([RAS-blockade review snippets](https://academic.oup.com/ndt/article/23/8/2690/1844386)).
7. In the **cochlea** (`UBERON:0001844`) and **lens** (`UBERON:0000965 (lens of camera-type eye)`), NMMHC-IIA dysfunction in inner-ear/lens structures **leads to** progressive sensorineural hearing loss and presenile cataract, respectively (mechanism less fully defined; inferred from NMMHC-IIA expression and model phenotypes) ([R702C knock-in mouse with hearing disability, PMC3748045](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3748045)).

### Supporting detail by category
- **Molecular pathways / cellular processes:** actomyosin-based contractility, `GO:0030220 (platelet formation)`, `GO:0051015 (actin filament binding)`, `GO:0031034 (myosin filament assembly)`, `GO:0016477 (cell migration)`, `GO:0000910 (cytokinesis)`, `GO:0005826 (actomyosin contractile ring)`.
- **Protein dysfunction:** loss-of-function of the motor and/or assembly-incompetent rod; dominant-negative assembly disruption (rod) vs. impaired motor activity (head) ([Franke et al. 2005 snippet](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348894)).
- **Subcellular compartments:** cytoplasmic NMMHC-IIA aggregates in neutrophils; cytoskeleton of megakaryocytes/platelets/podocytes.
- **Immune/metabolic involvement:** no autoimmune or primary metabolic mechanism; MYH9-RD is a **structural cytoskeletal disease**, not an immune or metabolic one.
- **Molecular profiling / single-cell / omics:** Mechanistic work is primarily **model-organism and in vitro** (knock-in mice, podocyte models, platelet biophysics); no disease-defining transcriptomic/proteomic/metabolomic signature was retrieved.

**Cell types (CL):** `CL:0000556 (megakaryocyte)`, `CL:0000233 (platelet)`, `CL:0000775 (neutrophil)`, `CL:0000653 (podocyte)`.
**Anatomy (UBERON):** `UBERON:0000074 (renal glomerulus)`, `UBERON:0001844 (cochlea)`, `UBERON:0000965 (lens of camera-type eye)`, `UBERON:0002107 (liver)`.

---

## 7. Anatomical Structures Affected

- **Primary (congenital, universal):** hematopoietic / bone-marrow megakaryocyte–platelet lineage and circulating neutrophils → `CL:0000556 (megakaryocyte)`, `CL:0000233 (platelet)`, `CL:0000775 (neutrophil)`.
- **Secondary organ involvement (non-congenital, genotype-dependent):**
  - **Kidney** — glomerulus/podocyte; proteinuric glomerulopathy → `UBERON:0002113 (kidney)`, `UBERON:0000074 (renal glomerulus)`, `CL:0000653 (podocyte)`.
  - **Inner ear / cochlea** — sensorineural hearing loss → `UBERON:0001844 (cochlea)`.
  - **Eye / lens** — presenile cataract → `UBERON:0000965 (lens of camera-type eye)`.
  - **Liver** — elevated transaminases (usually subclinical) → `UBERON:0002107 (liver)`.
- **Body systems involved:** hematologic/hemostatic, renal/urinary, auditory (special sense), ophthalmic, hepatic.
- **Tissue/cell level:** glomerular epithelium/podocytes; cochlear structures; lens epithelium; megakaryocyte/platelet cytoskeleton; neutrophil cytoplasm (inclusion bodies).
- **Subcellular (GO cellular component):** cytoplasmic NMMHC-IIA aggregates; actomyosin cytoskeleton; `GO:0005826 (actomyosin contractile ring)` (cytokinesis context). **Lateralization:** kidney and hearing involvement are **bilateral**; cataract bilateral.

([Sources: PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870); [PMC3748045](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3748045); [immunofluorescence PMID 12533692](https://pubmed.ncbi.nlm.nih.gov/12533692/))

---

## 8. Temporal Development

- **Onset:** Hematologic features are **congenital** (present from birth). Non-congenital features (hearing loss, nephropathy, cataract) typically appear from **childhood through early/mid adulthood**; MedlinePlus states renal disease "usually begin[s] in early adulthood" ([MedlinePlus](https://medlineplus.gov/genetics/condition/myh9-related-disorder) — secondary).
- **Onset pattern:** congenital + chronic/insidious progression of secondary features.
- **Progression:** thrombocytopenia is **stable/non-progressive**; nephropathy, hearing loss, cataract are **progressive**. Nephropathy course: proteinuria → declining GFR → in high-risk genotypes, **ESRD** (R702: early-onset, high penetrance) ([PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).
- **Rate:** genotype-dependent — rapid/early with R702/D1424H; slow or absent with D1424N, E1841K, R1933*, C-terminal deletions.
- **Duration:** **chronic, lifelong.**
- **Remission/critical windows:** no spontaneous remission; the actionable intervention window is **early proteinuria**, when RAS blockade may slow renal progression ([NDT 2008, PMID 18503011](https://academic.oup.com/ndt/article/23/8/2690/1844386)).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal dominant** — `HP:0000006 (Autosomal dominant inheritance)` ([PMID 12792306](https://pubmed.ncbi.nlm.nih.gov/12792306/); [PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).
- **Penetrance:** Complete for the **congenital hematologic** phenotype; **variable/genotype-dependent, age-dependent** for non-congenital features — `HP:0003829 (Typified by incomplete penetrance)` for the secondary manifestations (R702 = complete penetrance for early ESRD/deafness) ([PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).
- **Expressivity:** **Variable** — `HP:0003828 (Variable expressivity)`.
- **De novo:** A substantial proportion are de novo (commonly cited ~30%; not re-verified here).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** Not relevant to a dominant, largely private-variant disorder; **no founder effect or carrier-frequency data retrieved**. (Consanguinity not relevant for AD disease.)
- **Epidemiology:** True prevalence **unknown and likely underestimated** due to misdiagnosis/underreporting. MedlinePlus: incidence unknown, >200 affected families reported ([MedlinePlus](https://medlineplus.gov/genetics/condition/myh9-related-disorder) — secondary). A *Clinical Kidney Journal* editorial estimated frequency **"at least 1 in 20,000–25,000"** ([PMC6671427](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671427)). (A StatPearls figure of "3.75 per 1,000,000,000" appears erroneous and should not be used.)
- **Sex ratio:** Autosomal → no strong sex bias; registry was 134 M / 121 F ([PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).
- **Geographic/ethnic distribution:** Reported worldwide; no established ethnic predilection for the Mendelian disease. (The African-American ESRD **APOL1/MYH9** susceptibility haplotype is a separate common-variant phenomenon — §2/§4.)

---

## 10. Diagnostics

**Workflow (consensus):** examine peripheral smear → neutrophil NMMHC-IIA immunofluorescence → confirm with MYH9 sequencing.

- **Peripheral blood smear:** **giant platelets** + **Döhle-like basophilic neutrophil inclusions** (one report: inclusions in 83% of neutrophils). Inclusions are **not always visible** on May-Grünwald-Giemsa smears and are **not specific** (also seen in reactive states) ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24793); [PMID 12533692](https://pubmed.ncbi.nlm.nih.gov/12533692/)).
- **NMMHC-IIA immunofluorescence (key screening test):** Kunishima et al. 2003 found **abnormal subcellular NMMHC-IIA localization in every neutrophil** of mutation carriers, including 3 cases where routine smears missed inclusions; concluded it is "useful as a screening test" ([PMID 12533692](https://pubmed.ncbi.nlm.nih.gov/12533692/)).
- **Platelet count/size:** automated counters often undercount giant platelets; manual review needed. Platelet function/aggregation generally near-normal.
- **Genetic testing (confirmatory):** **single-gene MYH9 sequencing** or inherited-thrombocytopenia **gene panels**; NGS with pathogenicity prediction validated for MYH9-RD ([PMID 31562665](https://pubmed.ncbi.nlm.nih.gov/31562665/)). WES/WGS and CMA are not first-line but can be used in undiagnosed cases. Karyotype/FISH/mtDNA/repeat-expansion testing: **not applicable**.
- **Monitoring tests:** urinalysis/proteinuria (spot protein:creatinine), serum creatinine/eGFR, audiometry, ophthalmologic exam, liver enzymes ([renal cohort PMC6671426](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671426)).
- **Differential diagnosis:** other inherited macrothrombocytopenias (Bernard-Soulier syndrome, *ACTN1*-, *TUBB1*-, *GP1BA/B*-related), ITP (to avoid inappropriate immunosuppression/splenectomy), Alport syndrome (overlapping deafness+nephropathy — historical "Alport with macrothrombocytopenia") ([PMC6671427](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671427)).
- **Omics-based diagnostics / liquid biopsy:** not applicable.

---

## 11. Outcome / Prognosis

- **Survival/life expectancy:** With appropriate management, overall life expectancy is generally near-normal; prognosis is driven by **renal outcome** and bleeding complications. No disease-specific mortality rate retrieved.
- **Key morbidity:** progression to **ESRD** requiring dialysis/transplant (high-risk genotypes), disabling **sensorineural hearing loss**, **visual impairment** from cataract, and **bleeding**.
- **Prognostic factor — genotype is the dominant predictor:** Pecci et al. built a **prognostic model** from genotype-phenotype correlations; R702 → complete penetrance for early-onset ESRD and deafness; D1424H → high risk of all non-congenital features; D1424N / E1841K / C-terminal deletions → low risk ([PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)).
- **Recovery:** congenital hematologic features are permanent but stable; secondary features are progressive and not reversible, though renal progression may be slowed (RAS blockade) and hearing/vision rehabilitated (aids/implants/surgery).
- **Complications:** bleeding (peri-operative, menorrhagia), ESRD, deafness, cataract; after kidney transplant, no disease recurrence in the graft is expected (podocyte defect is intrinsic to native kidney genotype — general expectation; transplant-outcome data were **not retrieved**).
- **Formal QoL/disability metrics:** not found in retrieved sources.

---

## 12. Treatment

Management is **supportive and organ-specific** (no disease-modifying/curative therapy exists).

**Hematologic / bleeding:**
- **Eltrombopag** (oral thrombopoietin-receptor agonist; `NCIT:C71634 (Eltrombopag)`): raises platelet counts in MYH9-RD. In Pecci's proof-of-concept study, **12 adults** with platelets <50×10⁹/L took 50 mg/day for 3 weeks; **11/12 responded** ([NCT01133860; study summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC2980510)). A later phase II trial (Zaninetti, Pecci et al., *Haematologica* 2019/2020) enrolled 24 patients with inherited thrombocytopenias including MYH9-RD ([NCT02422394; Haematologica](https://haematologica.org/article/view/9299/67500)); eltrombopag has also been used **short-term before surgery** ([publicatt PDF](https://publicatt.unicatt.it/retrieve/e309db6d-dc2c-0599-e053-3705fe0a55db/Eltrombopag%20haematol.2019.223966.full.pdf)) and in a child ([Children 2022](https://doi.org/10.3390%2Fchildren9121839)).
- **Desmopressin** (`CHEBI:4450 (desmopressin)`): can shorten bleeding time for minor procedures (clinical practice).
- **Antifibrinolytics — tranexamic acid** (`CHEBI:48669 (tranexamic acid)`): for mucosal bleeding/menorrhagia; improved hemostasis in MYH9-RD mouse models ([bioRxiv 2021/Sci Adv 2022](https://www.biorxiv.org/content/10.1101/2021.11.10.468045.full.pdf)).
- **Platelet transfusion** (`NCIT:C15366 (Platelet Transfusion)`): reserved for major bleeding/surgery (HLA-matched preferred).
- **Avoid** inappropriate ITP therapy (steroids/IVIG/splenectomy) and antiplatelet drugs.

**Renal:**
- **RAS blockade — ACE inhibitors** (`NCIT:C247 (ACE Inhibitor)`) **and/or ARBs (e.g., losartan**, `CHEBI:6541 (losartan)`): reduce proteinuria and may slow progression; small case series (ramipril ± telmisartan/losartan) showed benefit ([NDT 2008, PMID 18503011](https://academic.oup.com/ndt/article/23/8/2690/1844386); [Intern Med 2019 case, PMC6859379](https://pmc.ncbi.nlm.nih.gov/articles/PMC6859379)).
- **Dialysis / kidney transplantation** (`NCIT:C15265 (Kidney Transplantation)`) for ESRD.

**Auditory:** **hearing aids** (`NCIT:C183182 (Hearing Aid)`) and **cochlear implants** (`NCIT:C157820 (Cochlear Implant)`) for advanced loss.

**Ophthalmic:** cataract surgery for visually significant presenile cataract.

**Pharmacogenomics / gene / cell / RNA / targeted / immunotherapy:** none established or in routine use for MYH9-RD; **not applicable** beyond the investigational agents above.

**Treatment outcomes / adverse events:** eltrombopag response was high in small studies; monitor for hepatotoxicity/thrombosis (class effects). Evidence base is **small, open-label** ([PMC2980510](https://pmc.ncbi.nlm.nih.gov/articles/PMC2980510)).

---

## 13. Prevention

MYH9-RD cannot be prevented (monogenic, often de novo). Prevention is therefore **tertiary** (complication prevention) and **reproductive**:

- **Secondary/tertiary:** regular surveillance (urinalysis/proteinuria, eGFR, audiometry, eye exams, liver enzymes); early **RAS blockade** at onset of proteinuria to delay ESRD ([NDT 2008, PMID 18503011](https://academic.oup.com/ndt/article/23/8/2690/1844386)); peri-operative bleeding prophylaxis (eltrombopag, desmopressin, tranexamic acid, platelet transfusion).
- **Behavioral:** avoid antiplatelet/anticoagulant drugs unless necessary; blood-pressure control; contact-sport/bleeding-risk counseling.
- **Genetic counseling:** autosomal-dominant 50% transmission risk; prenatal and **preimplantation genetic testing** possible when the familial variant is known (standard for AD disorders; NSGC/ACMG principles). Cascade testing of at-risk relatives.
- **Immunization / public-health / environmental / chemoprophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologue / taxonomy:** *Myh9* is conserved in mouse (*Mus musculus*, `NCBITaxon:10090` — commonly used ID, not re-verified via lookup this session). Human gene is `HGNC:7579 (MYH9)`.
- **Naturally occurring disease in other species:** **Not identified** in retrieved sources (no OMIA companion-animal entry retrieved). Reported disease biology in other species is overwhelmingly from **engineered models**, not spontaneous natural disease.
- **Comparative biology:** Knock-in mice carrying human MYH9-RD mutations recapitulate macrothrombocytopenia, leukocyte inclusions, glomerulosclerosis, and hearing loss (below), supporting strong cross-species conservation of mechanism ([PMC3748045](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3748045)).
- **Zoonotic/cross-species transmission:** not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

**Mouse (primary models):**
- Three **knock-in lines** reproducing the most frequent human mutations — **R702C, D1424N, E1841K** — each developing MYH9-RD-like disease; mutants show **reduced platelet count and increased platelet size** ([Zhang et al. and related; PMC3748045 / osaka PLoS ONE 2013](https://ir.library.osaka-u.ac.jp/repo/ouka/all/78605/PLoSONE_08_08_e71187.pdf)).
- **R702C heterozygous knock-in** (Suzuki et al.): macrothrombocytopenia **with leukocyte inclusion bodies, renal glomerulosclerosis, and hearing disability** — i.e., recapitulates the full human syndrome; **homozygous R702C is embryonic lethal (E10.5–11.5)**, whereas homozygous D1424N and E1841K are viable ([PMC3748045](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3748045)).
- **Megakaryocyte biology:** patient and mouse MKs form **proplatelets with thicker, fewer branches** producing fewer/larger platelets; thrombocytopenia linked to **megakaryocyte migration defects** ([Blood 2020, PMC7243143](https://pmc.ncbi.nlm.nih.gov/articles/PMC7243143)).
- **Platelet biophysics:** the three lines showed **reduced platelet contractile forces** underlying impaired hemostasis, improved by **tranexamic acid** ([bioRxiv 2021 / Sci Adv 2022](https://www.biorxiv.org/content/10.1101/2021.11.10.468045.full.pdf)).
- **Podocyte-specific *Myh9* knockout** (conditional): mice became susceptible to **Adriamycin-induced glomerulosclerosis** but not to several other injury models — supporting a "second-hit" model of MYH9 nephropathy ([JCI Insight scholar ref](https://insight.jci.org/references/scholar/344/B30)).

**Model types available:** knock-in (humanized point mutations), conditional/tissue-specific knockout. **Phenotype recapitulation:** high — hematologic, renal, and auditory features all reproduced. **Limitations:** cataract and some progression features less emphasized; homozygous lethality limits certain designs; nephropathy often requires an additional injury stimulus to manifest.

**Zebrafish / invertebrate / cellular models:** **not retrieved** in this session (no zebrafish MYH9-RD model found in searches). iPSC/organoid models were not identified in retrieved sources.

**Model databases:** MGI (mouse *Myh9*) would be the primary resource (not directly queried this session).

---

## Evidence Source Summary & Caveats
- **Human clinical / registry:** Seri 2003 ([PMID 12792306](https://pubmed.ncbi.nlm.nih.gov/12792306/)); Pecci 2014 Italian Registry ([PMID 24186861 / PMC6233870](https://pmc.ncbi.nlm.nih.gov/articles/PMC6233870)); French cohort ([PMID 25077172](https://pubmed.ncbi.nlm.nih.gov/25077172/)); earlier cohort ([PMID 11590545](https://pubmed.ncbi.nlm.nih.gov/11590545/)); NGS diagnostics ([PMID 31562665](https://pubmed.ncbi.nlm.nih.gov/31562665/)); immunofluorescence ([PMID 12533692](https://pubmed.ncbi.nlm.nih.gov/12533692/)); RAS blockade ([PMID 18503011](https://academic.oup.com/ndt/article/23/8/2690/1844386)); eltrombopag trials (NCT01133860, NCT02422394).
- **Model organism / in vitro:** knock-in mice ([PMC3748045](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3748045)), megakaryocyte study ([PMC7243143](https://pmc.ncbi.nlm.nih.gov/articles/PMC7243143)), platelet-force study ([bioRxiv](https://www.biorxiv.org/content/10.1101/2021.11.10.468045.full.pdf)).
- **Flagged uncertainties:** (1) Per-genotype risk percentages in §4 are from a **partial-text model summary** of PMC6233870 — verify against the full paper; a stated R702 ESRD discrepancy (61% vs. "all patients") is unresolved. (2) **GeneReviews (NBK2689), MedlinePlus, and several PubMed pages could not be fetched** directly (bot/proxy blocks); claims tied to them rest on search-engine snippets and should be re-verified. (3) The **APOL1/MYH9 common-variant ESRD** literature concerns a different genetic mechanism than Mendelian MYH9-RD and is reported here only for disambiguation. (4) `NCBITaxon:10090` for mouse and OMIM numbers for the sub-syndromes were not re-verified by direct ontology/database lookup this session.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 16 |
| On topic | 14 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 32 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0015912` (3 mentions) - the report calls it "Mendelian autosomal-dominant MYH9-related disease", "macrothrombocytopenia and granulocyte inclusions with or without nephritis or sensorineural hearing loss"; MONDO calls it **macrothrombocytopenia and granulocyte inclusions with or without nephritis or sensorineural hearing loss**, and lists "MYH9-related disease" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0015912` - called "Mendelian autosomal-dominant MYH9-related disease", "macrothrombocytopenia and granulocyte inclusions with or without nephritis or sensorineural hearing loss"

43 of 44 terms resolved to a current term; the rest could not be looked up either way.