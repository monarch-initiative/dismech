---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:55:55.361677'
end_time: '2026-12-05T05:58:58.532698'
duration_seconds: 183.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Linear Skin Defects with Multiple Congenital Anomalies 2
  mondo_id: MONDO:0010474
  category: Mendelian
  causal_genes: COX7B
  omim_id: OMIM:300887
  synonyms: linear skin defects with multiple congenital anomalies 2, X-linked dominant;
    linear skin defects with multiple congenital anomalies type 2; COX7B microphthalmia
    with linear skin defects syndrome; microphthalmia with linear skin defects syndrome
    caused by mutation in COX7B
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
  web_search_requests: 13
  num_turns: 22
  total_cost_usd: 0.8355658699999999
  session_id: 286ad1b0-f299-4139-9ce5-03ecf72e4ad7
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 33
  retrieval_calls: 30
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 8
  verified: 6
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23122588
  quotes_not_checkable: 1
  relevance_assessed: 6
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 31
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 30
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Linear Skin Defects with Multiple Congenital Anomalies 2
- **MONDO ID:** MONDO:0010474 (if available)
- **Causal gene(s):** COX7B
- **OMIM:** OMIM:300887
- **Synonyms:** linear skin defects with multiple congenital anomalies 2, X-linked dominant; linear skin defects with multiple congenital anomalies type 2; COX7B microphthalmia with linear skin defects syndrome; microphthalmia with linear skin defects syndrome caused by mutation in COX7B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Linear Skin Defects with Multiple Congenital Anomalies 2** covering all of the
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

Gathering primary sources now: the 2012 AJHG paper, the OMIM entry, the GeneReviews chapter, and a 2026 follow-up report.

# Linear Skin Defects with Multiple Congenital Anomalies 2 (LSDMCA2), caused by COX7B variants: research report

**Scope and limits.** This report covers the disease linked to the X-linked gene **COX7B** (gene OMIM 300885), which is OMIM:300887 and MONDO:0010474. The MONDO ID comes from your template; I did not check it against MONDO. COX7B encodes a structural subunit of cytochrome c oxidase (mitochondrial respiratory chain complex IV). Two related diseases are out of scope: LSDMCA1 (gene *HCCS*) and LSDMCA3 (gene *NDUFB11*).

Most direct page fetches were blocked by the network proxy. That included PMC, PubMed, OMIM, GeneReviews full text, MDPI, Nature and ClinVar. So the evidence below comes from search-engine extracts of those primary pages, not full-text reading. I have flagged claims I could not verify in this session, and I do not give PMIDs I did not retrieve. Ontology IDs marked **(suggested)** are standard terms I did not look up here; check them before loading.

---

## 1. Disease information

- **Overview.** LSDMCA2 is an X-linked dominant disorder, usually lethal in males. Its main features are congenital linear skin defects of the face and neck that follow Blaschko's lines, plus variable congenital anomalies such as microcephaly, short stature/poor growth, facial asymmetry and dysmorphism, and sometimes heart or other defects. Unlike the classic HCCS form, the eyes are often spared. It is grouped with "microphthalmia with linear skin defects (MLS) syndrome" and is described as an "unconventional mitochondrial disease" (Indrieri et al., *Am J Hum Genet* 2012;91(5):942-9, **PMID 23122588**, https://pubmed.ncbi.nlm.nih.gov/23122588/).
- **Identifiers**
  - OMIM phenotype #300887; COX7B gene *300885, located at Xq21.1 (https://omim.org/entry/300887; https://omim.org/entry/300885).
  - MONDO:0010474 (as given in the template). MedGen 763835 is a candidate record (https://https.ncbi.nlm.nih.gov/medgen/763835); I did not confirm its content.
  - The umbrella MLS syndrome is Orphanet **ORPHA:2556**. Its ICD-10 code is listed as **Q11.2**, as reproduced by PhenoDis (https://iegext02.helmholtz-munich.de/phenodis/disease/show/3084). I found no LSDMCA2-specific Orphanet or ICD-11 code.
  - LOVD disease #01156 (https://databases.lovd.nl/shared/diseases/01156).
  - MeSH: I found no specific descriptor.
- **Synonyms**
  - LSDMCA2
  - Linear skin defects with multiple congenital anomalies 2, X-linked dominant
  - MLS syndrome due to COX7B
  - COX7B microphthalmia with linear skin defects syndrome
  - The 2026 literature uses "LSDMCA type 2 (COX7B)" (*Eur J Hum Genet* 2026, https://www.nature.com/articles/s41431-026-02098-7; PMC13342626).
- **Evidence base.** Almost all knowledge comes from single-patient and family case reports, not registries or EHR cohorts.

## 2. Etiology

- **Cause.** Heterozygous loss-of-function variants in *COX7B* cause the disease. Indrieri et al. screened "14 available MLS-affected females" without *HCCS* mutations and found three *COX7B* mutations: "deleterious de novo mutations in two simplex cases and a nonsense mutation, which segregates with the disease, in a familial case" (PMID 23122588).
- **Genetic risk factors.** The main risk is carrying a pathogenic *COX7B* allele, usually arising de novo and sometimes inherited from a mildly affected or apparently unaffected mother (GeneReviews, PMID 20301767). No susceptibility loci, GWAS signals or modifier genes have been reported. Skewed X-inactivation is the main proposed modifier of how severe the disease is (see §6).
- **Environmental risk factors, protective factors and gene–environment interactions.** None have been described. This is a monogenic developmental disorder.

## 3. Phenotypes

Only a handful of cases have been described: 3 families in 2012 plus a few later cases. Frequencies are therefore qualitative.

| Phenotype | Type / onset / course | Frequency | HPO (suggested) |
|---|---|---|---|
| Congenital linear skin defects of face and neck, following Blaschko's lines; they heal with age and sometimes scar | Physical sign; congenital; improves over time | Nearly all. A 2026 review counts skin defects in 7/8 *COX7B*/*NDUFB11* patients. The only known missense *COX7B* case and the 2026 46,XY male had no skin lesions. | Aplasia cutis congenita HP:0001057; Hyperpigmented streaks / Blaschko lines |
| Microcephaly | Sign; congenital | Frequent (Indrieri 2012 patients; OMIM) | HP:0000252 |
| Poor growth / short stature | Sign; childhood | Frequent | HP:0004322 |
| Facial asymmetry, small chin, limited eyelid closure, dysmorphism | Sign; congenital | Reported (OMIM) | HP:0000324; Micrognathia HP:0000347 |
| Microphthalmia / eye anomalies | Sign; congenital | Rare in COX7B: "no or very limited involvement of the eye (0/8 patients)" in *COX7B* + *NDUFB11* (2026 EJHG). Mild myopia was reported in one 2012 case. | HP:0000568; Myopia HP:0000545 |
| Neurodevelopmental delay / mild intellectual disability | Behavioral/neuro; childhood | *COX7B* and *NDUFB11* "may be more frequently associated with neurodevelopmental delay", though the sample is small (2026 EJHG). Normal cognition was reported in one 2012 patient. | HP:0001263; HP:0001256 |
| Heart defects, diaphragmatic hernia, kidney anomalies | Congenital malformations | Occasional, in OMIM-cited historical cases | HP:0001627; HP:0000776; HP:0000077 |
| Cryptorchidism | Male case only | 1 case (2026) | HP:0000028 |

- **Quality of life.** No studies exist using EQ-5D, SF-36 or similar instruments. The expected effects come from cosmetic and scarring skin lesions, growth problems, and possible developmental delay.

## 4. Genetic and molecular information

- **Gene.** *COX7B* (cytochrome c oxidase subunit 7B) at Xq21.1, OMIM *300885. It is "a poorly characterized structural subunit of cytochrome c oxidase" (PMID 23122588). I did not retrieve the HGNC ID in this session.
- **Reported variants** (Indrieri 2012, PMID 23122588)
  - **c.196delC**: frameshift in exon 3 that produces "a C-terminally truncated protein with 46 novel amino acids". It arose de novo. Human mRNA carrying c.196delC failed to rescue the medaka knockdown, showing that the variant is a loss of function.
  - **c.41-2A>G**: canonical splice-acceptor variant in intron 1; de novo.
  - **c.55C>T, p.(Gln19\*)**: nonsense variant in exon 2 that segregates in a family. Some tables write it as p.Glu19\*. The c.55 position is the first base of codon 19, so a C>T change is consistent with CAG→TAG (Gln→stop), which supports p.Gln19\*.
  - **ClinVar** VCV000039767 appears to be one of these variants (https://www.ncbi.nlm.nih.gov/clinvar/variation/39767/). The page could not be fetched, so its classification is unverified.
  - **2026 report** (EJHG, s41431-026-02098-7): a novel *COX7B* variant in a 46,XY male without X-chromosome rearrangement. Functional studies "confirmed that the COX7B variant impairs mitochondrial respiratory chain (MRC) function". The search extracts did not give the exact HGVS. The same paper says the only known missense *COX7B* case is the only patient without skin lesions.
- **Variant spectrum.** Mostly truncating (frameshift, nonsense, splice), plus at least one missense.
- **Origin and mechanism.** Germline, usually de novo, and heterozygous in females. The functional effect is loss of function.
- **Allele frequency.** gnomAD data were not retrieved. The variants are expected to be absent from population databases.
- **Modifiers.** None known apart from the X-inactivation pattern.
- **Epigenetics.** *COX7B* is subject to X-inactivation (PMID 23122588; Indrieri & Franco 2021, doi:10.3390/genes12020263). Females are therefore functional mosaics.
- **Chromosomal abnormalities.** None are specific to *COX7B*. The Xp22 deletions involving *HCCS* define LSDMCA1. OMIM notes that FISH in the original Zvulunov patient showed no Xp22 deletion.

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous loss-of-function *COX7B* variant on one X chromosome **leads to** loss of functional COX7B protein in cells where that X is active. This is demonstrated by the patient variants and the failed rescue with c.196delC mRNA (PMID 23122588).
2. Loss of COX7B **results in** defective cytochrome c oxidase (complex IV) assembly and activity. "COX7B is indispensable for COX assembly, COX activity and mitochondrial respiration" (PMID 23122588; shown in cell-based knockdown studies).
3. Defective complex IV **leads to** impaired mitochondrial respiration and oxidative phosphorylation. The 2026 study demonstrated respiratory-chain dysfunction in patient material.
4. In tissues with high energy demand that are expanding during organogenesis (brain, eye, skin), respiratory failure **triggers** cell death. This step is **inferred from models**. For the related *HCCS* form, cell death in medaka occurs through a "mitochondrial caspase-9-dependent", non-canonical (apoptosome-independent) pathway in brain and eye (Indrieri et al., *EMBO Mol Med* 2013, **PMID 23239471**). The same pathway is proposed for *COX7B* but has not been directly shown.
5. Branch, in females:
   - Through random X-inactivation, cells expressing the mutant X are lost or selected against. This **leads to** skewed X-inactivation, and the review notes that COX activity is normal in patient cells (Indrieri & Franco 2021, doi:10.3390/genes12020263; the selective-death explanation is the review's interpretation).
   - Where that loss happens in mosaic skin clones, it **results in** Blaschko-line skin defects.
   - Where it happens in neural or ocular progenitors, it **results in** microcephaly and, less often, microphthalmia.
6. Branch, in males (hemizygous): complete loss **leads to** embryonic lethality (GeneReviews: "usually lethal in males"). The 2026 46,XY survivor suggests that a hypomorphic or tissue-variable allele can escape lethality (inferred).
7. Downstream outcomes: growth failure, facial asymmetry, neurodevelopmental delay, and occasional cardiac or other anomalies.

**Checklist coverage**

- **Pathway:** mitochondrial electron transport, from cytochrome c to oxygen; oxidative phosphorylation.
- **Cellular processes:** respiratory complex IV assembly; intrinsic apoptosis; X-inactivation mosaicism.
- **Immune involvement:** not reported.
- **Omics:** no transcriptomic, proteomic or single-cell data exist for this disease.
- **Suggested GO terms**
  - cytochrome-c oxidase activity GO:0004129
  - mitochondrial respiratory chain complex IV GO:0005751
  - mitochondrial inner membrane GO:0005743
  - mitochondrial electron transport, cytochrome c to oxygen GO:0006123
  - mitochondrial respiratory chain complex IV assembly GO:0033617
  - intrinsic apoptotic signaling pathway GO:0097193
- **Suggested CL terms:** keratinocyte CL:0000312; neural progenitor cell CL:0011020; retinal cell CL:0009004.

## 7. Anatomical structures affected

- **Primary:**
  - skin of face and neck (UBERON:0001456 face, UBERON:0000974 neck, UBERON:0002097 skin of body)
  - brain (UBERON:0000955), affected through microcephaly
  - eye (UBERON:0000970), affected only rarely
- **Secondary:** heart (UBERON:0000948), diaphragm, kidney, testis (cryptorchidism).
- **Subcellular:** mitochondrion and inner-membrane complex IV.
- **Lateralization:** asymmetric and mosaic, following Blaschko's lines; facial asymmetry is common.

## 8. Temporal development

- **Onset:** congenital; skin lesions are present at birth.
- **Course:** non-progressive developmental disorder.
  - Skin lesions heal or fade with age, sometimes leaving scars; OMIM notes they were "still evident on the cheeks and chin" at follow-up.
  - Growth and developmental problems persist.
- **Critical period:** embryonic organogenesis, the window for cell death in eye and brain. There is no recognized postnatal window for intervention.

## 9. Inheritance and population

- **Inheritance:** X-linked dominant, male-lethal. "only female or XX male individuals can be observed" (Indrieri & Franco 2021). The 2026 46,XY male is the first exception without a chromosomal rearrangement.
- **Penetrance:** incomplete. Heterozygous carrier mothers may be unaffected (GeneReviews).
- **Expressivity:** highly variable, mostly attributed to the X-inactivation pattern.
- **Anticipation, founder effects and consanguinity:** none.
- **Germline mosaicism:** not documented specifically for *COX7B*.
- **Epidemiology**
  - MLS overall: Orphanet lists "<50 cases"; MedlinePlus lists ">50 affected individuals" with unknown prevalence (https://medlineplus.gov/genetics/condition/microphthalmia-with-linear-skin-defects-syndrome).
  - *COX7B* accounts for about 5% of MLS cases (GeneReviews NBK7041, via search extract).
  - Fewer than 10 *COX7B* patients have been reported.
- **Sex ratio:** almost all patients are female.

## 10. Diagnostics

- **Clinical criteria (GeneReviews, PMID 20301767; updated 5 Nov 2026).** Diagnosis is clinical when there are "two major criteria (microphthalmia and/or anophthalmia AND linear skin defects)". Otherwise it is molecular: a heterozygous or hemizygous pathogenic variant in *COX7B*, *HCCS* or *NDUFB11*, or an Xp22.2 deletion involving *HCCS*. Many *COX7B* patients have no eye involvement, so molecular confirmation is essential.
- **Genetic testing**
  - Exome or genome sequencing, or a multigene panel. Genomics England PanelApp includes *COX7B* on the "Pigmentary skin disorders" panel (https://panelapp.genomicsengland.co.uk/panels/559/gene/COX7B/).
  - Chromosomal microarray, karyotype or FISH to exclude Xp22 deletions or X rearrangements, especially in affected males.
  - X-inactivation assay as an adjunct.
- **Other tests (supportive):**
  - fibroblast respiratory-chain studies, including COX activity and oxygen consumption, as used in the 2026 study
  - brain MRI for microcephaly or malformations
  - ophthalmology examination
  - echocardiography
  - skin biopsy (non-specific)
- **Differential diagnosis:**
  - LSDMCA1 (*HCCS*) and LSDMCA3 (*NDUFB11*)
  - Goltz syndrome / focal dermal hypoplasia (*PORCN*)
  - Aicardi syndrome
  - incontinentia pigmenti (*IKBKG*)
  - oculocerebrocutaneous syndrome
- **Screening:** no newborn screening exists. Cascade testing of the mother is used.

## 11. Outcome and prognosis

No survival or natural-history data exist. Reported patients survive into childhood and beyond. Most of the long-term burden comes from growth failure, neurodevelopment and scarring. Male conceptuses are usually non-viable. There are no prognostic biomarkers.

## 12. Treatment

There is no disease-specific therapy. Management follows GeneReviews:

- dermatologic care for skin lesions
- ophthalmology, including prosthesis or conformers for microphthalmia, and low-vision services
- neurology and developmental care
- cardiology when indicated
- multidisciplinary surveillance

**Suggested NCIT intervention terms:** supportive care, genetic counseling, ocular prosthesis.

**Experimental:** In the medaka *cox7b* knockdown model, a SINEUP (a synthetic long non-coding RNA that upregulates translation) designed against *cox7b* mRNA rescued "microphthalmia and microcephaly in 50% of cox7B-morphants" and restored complex IV protein levels (Indrieri et al., *Sci Rep* 2016;6:27315, **PMID 27265476**). This was preclinical only. No clinical trials were found.

Pharmacogenomics, gene therapy and cell therapy are not applicable or not studied.

## 13. Prevention

- **Genetic counseling (GeneReviews):**
  - An affected or carrier mother has a 50% chance per conception of transmitting the variant.
  - The chance of a live-born affected child is "less than 50%" because affected male conceptuses are usually lost.
  - Prenatal testing and preimplantation genetic testing are possible once the familial variant is known.
  - Most cases are de novo, so the recurrence risk for parents who do not carry the variant is low, though germline mosaicism cannot be excluded.
- No primary, environmental or vaccine-based prevention applies.

## 14. Other species and natural disease

No naturally occurring animal disease has been reported (OMIA not searched successfully). COX7B is a vertebrate-conserved complex IV subunit, and its medaka ortholog *cox7b* (Oryzias latipes, NCBITaxon:8090) reproduces the phenotype. There is no zoonotic relevance.

## 15. Model organisms

- **Medaka morpholino knockdown of *cox7b*** (PMID 23122588; PMID 27265476):
  - It produced a dose-dependent "microcephaly and microphthalmia that recapitulated the MLS phenotype".
  - Wild-type human *COX7B* restored the phenotype; c.196delC mRNA did not.
  - Search extracts also mention cardiac defects (failure of heart looping, pericardial edema), but that description may belong to the *hccs* model.
- **Limitations:**
  - It is a transient knockdown, not a heterozygous X-linked mosaic, so it cannot model skin lesions or X-inactivation.
  - No *Cox7b* mouse model was identified in this session.
- **Related model:** medaka *hccs* morphants (PMID 23239471) define the caspase-9-dependent cell-death mechanism that is extrapolated to *COX7B*.
- **Applications:** genotype–function testing of variants, and preclinical RNA therapeutics (SINEUPs).

---

### Key sources

| Source | Identifier | Link |
|---|---|---|
| Indrieri et al., *Am J Hum Genet* 2012 | PMID 23122588 | https://pubmed.ncbi.nlm.nih.gov/23122588/ ; https://www.cell.com/ajhg/fulltext/S0002-9297(12)00524-1 |
| Indrieri et al., *EMBO Mol Med* 2013 | PMID 23239471 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3569643/ |
| Indrieri et al., *Sci Rep* 2016 | PMID 27265476 | https://doi.org/10.1038/srep27315 |
| Indrieri & Franco, *Genes* 2021 (review) | doi:10.3390/genes12020263 (PMID not retrieved) | https://www.mdpi.com/2073-4425/12/2/263 |
| "Revisiting LSDMCA", *Eur J Hum Genet* 2026 | PMC13342626 | https://www.nature.com/articles/s41431-026-02098-7 |
| GeneReviews: MLS syndrome | PMID 20301767 | https://www.ncbi.nlm.nih.gov/books/NBK7041/ |
| OMIM 300887 and 300885 | — | https://omim.org/entry/300887 ; https://omim.org/entry/300885 |
| MedlinePlus Genetics (MLS) | — | https://medlineplus.gov/genetics/condition/microphthalmia-with-linear-skin-defects-syndrome |
| PhenoDis (Orphanet data) | — | https://iegext02.helmholtz-munich.de/phenodis/disease/show/3084 |
| Genomics England PanelApp | — | https://panelapp.genomicsengland.co.uk/panels/559/gene/COX7B/ |
| LOVD | — | https://databases.lovd.nl/shared/diseases/01156 |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 6 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23122588` *(abstract only)*: "unconventional mitochondrial disease"
  - Text part not found as substring: 'unconventional mitochondrial disease' (note: only abstract available for PMID:23122588, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC13342626`: "LSDMCA type 2 (COX7B)"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 31 |

### Terms the ontology service could not be reached for

30 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORPHA:2556` (1 mention)
- `HP:0001057` (1 mention)
- `HP:0000252` (1 mention)
- `HP:0004322` (1 mention)
- `HP:0000324` (1 mention)
- `HP:0000347` (1 mention)
- `HP:0000568` (1 mention)
- `HP:0000545` (1 mention)
- `HP:0001263` (1 mention)
- `HP:0001256` (1 mention)
- `HP:0001627` (1 mention)
- `HP:0000776` (1 mention)
- `HP:0000077` (1 mention)
- `HP:0000028` (1 mention)
- `GO:0004129` (1 mention)
- `GO:0005751` (1 mention)
- `GO:0005743` (1 mention)
- `GO:0006123` (1 mention)
- `GO:0033617` (1 mention)
- `GO:0097193` (1 mention)
- `CL:0000312` (1 mention)
- `CL:0011020` (1 mention)
- `CL:0009004` (1 mention)
- `UBERON:0001456` (1 mention)
- `UBERON:0000974` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0000970` (1 mention)
- `UBERON:0000948` (1 mention)
- `NCBITaxon:8090` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

1 of 32 terms resolved to a current term; the rest could not be looked up either way.