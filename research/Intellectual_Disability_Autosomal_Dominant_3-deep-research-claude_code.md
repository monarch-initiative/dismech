---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:04:03.994376'
end_time: '2026-12-18T20:06:51.668271'
duration_seconds: 167.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Disability, Autosomal Dominant 3
  mondo_id: MONDO:0012946
  category: Mendelian
  causal_genes: CDH15
  omim_id: OMIM:612580
  synonyms: autosomal dominant intellectual disability 3; intellectual disability,
    autosomal dominant type 3; CDH15 autosomal dominant non-syndromic intellectual
    disability; MRD3; autosomal dominant non-syndromic intellectual disability caused
    by mutation in CDH15; mental retardation, autosomal dominant type 3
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
  num_turns: 16
  total_cost_usd: 0.8174725749999998
  session_id: 7a5d049d-dc2d-404b-9837-8fab9d91b7ce
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 65
  retrieval_calls: 63
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 1
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:19012874
  relevance_assessed: 8
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 33
  not_configured: 5
  not_configured_terms:
  - OMIM:612580
  - ORPHA:178469
  - DOID:0070033
  - GARD:0016454
  - MGI:106672
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Disability, Autosomal Dominant 3
- **MONDO ID:** MONDO:0012946 (if available)
- **Causal gene(s):** CDH15
- **OMIM:** OMIM:612580
- **Synonyms:** autosomal dominant intellectual disability 3; intellectual disability, autosomal dominant type 3; CDH15 autosomal dominant non-syndromic intellectual disability; MRD3; autosomal dominant non-syndromic intellectual disability caused by mutation in CDH15; mental retardation, autosomal dominant type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Disability, Autosomal Dominant 3** covering all of the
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

I'm pulling the original Bhalla 2008 paper and the ClinGen curation for details on variants and patients, and looking up ontology identifiers.

# Intellectual Disability, Autosomal Dominant 3 (MRD3; CDH15): Research Report

**Scope.** This report covers MONDO:0012946 (intellectual developmental disorder, autosomal dominant 3), OMIM:612580. Its causal gene is **CDH15**, HGNC:1754 (CDH15), which encodes cadherin-15, also called M-cadherin, at 16q24.3. Similarly numbered "MRD" entries with other genes were not researched.

**Main conclusion.** This is a provisional, poorly supported gene–disease entity. The ClinGen ID/Autism Gene Curation Expert Panel classified CDH15 as **Disputed** for autosomal dominant intellectual disability on 2021-02-17. Several other curators rate it "Limited." Much of the template (epidemiology, natural history, treatment, prognosis) has no disease-specific data, and this is stated in each section.

**Methods and limits.**
- Sources were found by web search, by fetching the PMC full text of the founding paper and the ClinGen/GenCC records, and by looking up ontology terms in EBI OLS4.
- Direct PubMed E-utilities access was not available in this session. PMIDs other than 19012874 and 12052883 are cited as listed in the ClinGen curation; I did not retrieve their abstracts.
- Exact quotes are limited to short fragments that were actually retrieved.

---

## 1. Disease Information

**Overview.** OMIM defines MRD3 from one report: Bhalla et al. 2008 (PMID 19012874).
- In a woman with severe intellectual disability (ID), an apparently balanced translocation disrupted two cell-adhesion genes, CDH15 and KIRREL3.
- Rare heterozygous CDH15 missense variants were then found in other patients with ID.
- The abstract says CDH15 and KIRREL3 were disrupted by "a chromosomal translocation t(11;16) in a female patient with intellectual disability (ID)". It concludes cautiously that alterations in these genes, "either alone or in combination with other factors, could play a role in phenotypic expression of ID in some patients" ([PMC2668064](https://pmc.ncbi.nlm.nih.gov/articles/PMC2668064); [PubMed 19012874](https://www.pubmed.gov/19012874/)).

**Identifiers** (MONDO cross-references retrieved from OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0012946 (intellectual developmental disorder, autosomal dominant 3) |
| Parent concept used by ClinGen | MONDO:0001071 (intellectual disability) |
| OMIM | 612580 |
| Orphanet | ORPHA:178469 (autosomal dominant non-syndromic intellectual disability; group entity, per the Orphanet GenCC submission) |
| MeSH | C567241 (supplementary concept) |
| UMLS / MedGen | C2675488 / 436447 |
| DOID / GARD | DOID:0070033 / GARD:0016454 |
| ICD-10 / ICD-11 | No specific code. Generic ID codes (ICD-10 F70–F79; ICD-11 6A00) apply. No specific code was retrieved. |

**Synonyms (MONDO):**
- MRD3
- mental retardation, autosomal dominant 3 / type 3
- intellectual disability, autosomal dominant 3 / type 3
- autosomal dominant intellectual disability 3
- CDH15 autosomal dominant non-syndromic intellectual disability
- autosomal dominant non-syndromic intellectual disability caused by mutation in CDH15

**Source of data.** All information comes from individual published case and cohort reports (about 5–6 individuals in total), aggregated by disease-level resources (OMIM, ClinGen, GenCC). No EHR or registry data exist.

**Gene–disease validity across curators** (GenCC, [thegencc.org/genes/HGNC:1754](https://search.thegencc.org/genes/HGNC:1754)):

| Submitter | Classification | Evaluated |
|---|---|---|
| ClinGen ID/Autism GCEP | **Disputed** | 2021-02-17 |
| G2P | Limited | 2016-09-22 |
| Labcorp/Invitae | Limited | 2020-04-09 |
| Ambry | Limited | 2022-12-21 |
| Orphanet | Supportive | 2021-09-14 |

PanelApp ratings conflict. Genomics England records a downgrade from Green to Red. PanelApp Australia lists CDH15 as Red, noting that microdeletions spanning CDH15 "may contribute to a more severe neurological phenotype" ([Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/285/gene/CDH15/); [PanelApp Australia](https://panelapp-aus.org/panels/250/gene/CDH15/)).

## 2. Etiology

**Proposed cause:** heterozygous germline disruption or missense variation of CDH15, thought to impair homophilic Ca²⁺-dependent cell–cell adhesion (PMID 19012874). Causality is unproven.

The ClinGen summary ([GenCC SGC-104385.4](https://search.thegencc.org/submissions/GENCC_000102-HGNC_1754-MONDO_0001071-HP_0000006-GENCC_100005)) gives the reasons:
- **The translocation case was not scored** because KIRREL3 was disrupted at the same time and its contribution could not be ruled out.
- **The four missense variants were not scored.** They are present in gnomAD at frequencies too high to cause a dominant ID; one was inherited from an apparently unaffected father.
- **A 97 kb deletion containing CDH15 and part of ACSF3 was not scored** (PMID 22825934, as cited by ClinGen). The deletion was found in a 9-month-old girl with profound developmental delay, Rett-like and autistic features, and seizures, and was inherited from a healthy father.
- **A further heterozygous missense variant was not scored** (PMID 26077850, as cited by ClinGen). The proband had speech delay and hyperactivity; the variant is also in gnomAD, with unknown inheritance and function.
- **A homozygous splice variant** in the last intron, in an 11-year-old with ID, was excluded because biallelic variants were outside the curation's scope. ClinGen cites PMID 28940097, a 2017 Human Genetics paper titled "Expanding the genetic heterogeneity of intellectual disability" ([record](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/pubmed.ncbi.nlm.nih.gov/28940097/index.html)). I did not verify the CDH15 detail from that paper's text.
- **Constraint and dosage:**
  - gnomAD v2.1.1 shows no constraint: "pLI = 0, Z score = -1.01" (quoted via the ClinGen summary).
  - ClinGen Dosage gives a haploinsufficiency score of 0 and a triplosensitivity score of 0 (ISCA-12948, evaluated 2013-08-08) ([ClinGen Dosage](https://dosage.clinicalgenome.org/clingen_gene.cgi?sym=CDH15)).

**Other factors:**
- **Genetic risk/modifiers:** KIRREL3 co-disruption is a possible confounder or co-contributor (PMID 19012874). Larger 16q24.3 deletions that include ANKRD11 cause KBG-spectrum phenotypes, in which CDH15 is only a flanking gene ([Novara et al. 2017, PMC5533198](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533198)).
- **Environmental risk, protective factors, gene–environment interactions:** none reported. CTD contains no disease-specific data that I found.

## 3. Phenotypes

The phenotype data come from about 5–6 published individuals.

| Phenotype | HPO term | Details and source |
|---|---|---|
| Intellectual disability (core) | HP:0001249 (Intellectual disability) | All index cases. Severity ranges from mild to severe (PMID 19012874). |
| Severe ID | HP:0010864 (Severe intellectual disability) | Translocation patient CMS3377: 56-year-old woman, IQ 16 (PMID 19012874). |
| Mild ID | HP:0001256 (Mild intellectual disability) | Carriers of p.R92W and p.A122V (PMID 19012874). |
| Delayed walking / developmental delay | HP:0001263 (Global developmental delay) | CMS3377 walked at about 3 years. The 97 kb deletion case had profound delay (ClinGen). |
| Learning and memory difficulty | (no HPO ID retrieved) | Son of the p.R92W carrier. He "also has learning and memory difficulties" (PMID 19012874). |
| Autistic features | HP:0000729 (Autistic behavior) | 97 kb deletion case only, which is confounded (ClinGen; PMID 22825934). |
| Seizures, Rett-like features | (no HPO ID retrieved) | 97 kb deletion case only (ClinGen). |
| Speech delay, hyperactivity | (no HPO ID retrieved) | One missense carrier (ClinGen; PMID 26077850). |
| Dysmorphism and limb findings | (no HPO IDs retrieved) | Translocation patient only: alternating exotropia, flat midface, downslanting lower eyelids, thin nasal bridge, small chin, short fifth fingers, 2-3-4 / 2-3 toe syndactyly. Head circumference normal (54.5 cm, 45th centile) (PMID 19012874). These may reflect the KIRREL3 disruption or chance. |

- **Onset:** developmental, from infancy or childhood.
- **Course:** non-progressive, as expected for ID. No natural-history data exist.
- **Frequencies:** cannot be estimated.
- **Quality of life:** no disease-specific QoL data. The impact is that of ID generally.
- **Mode of inheritance:** HP:0000006 (Autosomal dominant inheritance), as proposed.

## 4. Genetic and Molecular Information

**Gene.** CDH15, HGNC:1754, NCBI Gene 1013, 16q24.3. It encodes the type I classical cadherin M-cadherin, which has five extracellular cadherin (EC) repeats, a transmembrane domain and a catenin-binding cytoplasmic tail. Bhalla et al. describe its expression as "predominantly located in skeletal muscle and human brain" (PMID 19012874).

**Variants reported** (PMID 19012874; all heterozygous; absent from 800 controls in 2008, but later found in gnomAD per ClinGen):

| Variant | Patient | Inheritance | Adhesion assay |
|---|---|---|---|
| c.22G>C p.(Val8Leu) | ID | Not stated | Not tested |
| c.178C>T p.(Arg60Cys), EC1 | ID | Not stated | Adhesion reduced >80% |
| c.274C>T p.(Arg92Trp), EC1 | Female, mild ID | Maternal; transmitted to her son, who has learning and memory difficulties | Adhesion reduced >80% |
| c.365C>T p.(Ala122Val), EC1 | Female, mild ID | Paternal; father reportedly cognitively normal | Adhesion reduced >80% |
| t(11;16)(q24.2;q24) | Female, severe ID | Parents deceased; de novo status not established | CDH15 breakpoint in intron 2; KIRREL3 breakpoint in intron 1 |

- **Classification:** none of these variants were scored by ClinGen. They would be VUS or likely benign under ACMG criteria.
- **ClinVar:** about 35 variant records are linked to MRD3 ([search summary of ClinVar/genebe](https://genebe.net/gene/hg38/CDH15)). I did not verify individual classifications.
- **Origin:** all germline.
- **Proposed functional consequence:** loss of adhesive function (in vitro). Haploinsufficiency is not established (ClinGen Dosage HI score 0).
- **Modifier genes:** KIRREL3, HGNC:23204, was co-disrupted in the index case (PMID 19012874). The paper reports that KIRREL3 "colocalizes and interacts with the synaptic scaffolding protein, CASK."
- **Epigenetics:** no data.
- **Chromosomal abnormalities:**
  - The balanced t(11;16) translocation.
  - The 97 kb 16q24.3 deletion (CDH15 plus part of ACSF3) (PMID 22825934 via ClinGen).
  - Larger 16q24.3 deletions that include ANKRD11 produce a distinct phenotype (PMC5533198).

## 5. Environmental Information

There are no environmental, lifestyle or infectious factors. Not applicable.

## 6. Mechanism and Pathophysiology

**Proposed causal chain.** Steps 4–6 are inferred, not demonstrated in humans.

1. A heterozygous CDH15 missense variant in EC1 (or breakage of the gene by translocation) **leads to** an M-cadherin protein that reaches the cell surface normally but cannot mediate adhesion. This was shown in vitro: in cadherin-null mouse L cells, "cell-cell adhesion … was decreased by greater than 80%", with surface expression equal to wild type (PMID 19012874).
2. *Translocation branch:* breakage within intron 2 **results in** reduced CDH15 expression. Patient cells showed 38–45% lower CDH15 and KIRREL3 expression ("data not shown"; PMID 19012874). The concurrent disruption of KIRREL3, a CASK-interacting synaptic adhesion molecule, is a parallel, confounding branch.
3. Loss of Ca²⁺-dependent homophilic adhesion **is proposed to impair** adherens-junction-type contacts in the brain. CDH15 transcript was detected mainly in whole brain and cerebellum, with "very faint or no detectable expression" in occipital lobe, thalamus and hippocampus (PMID 19012874).
4. *(Inferred)* Defective adhesion in cerebellar granule cell contacts (mossy-fibre/granule-cell junctions) **would lead to** abnormal neural circuit development.
5. *(Inferred)* Abnormal circuit development **would result in** cognitive impairment (ID).
6. **Counter-evidence at steps 3–4.** In Cdh15-null mice, cerebellar junctions "were present and similar in size and numbers" to wild type. N-cadherin was upregulated, suggesting compensation (Hollnagel et al. 2002, PMID 12052883, [PMC133893](https://pmc.ncbi.nlm.nih.gov/articles/PMC133893)). Together with lack of human constraint (pLI = 0), this undermines a haploinsufficiency mechanism.

**Ontology terms:**
- **GO:**
  - GO:0098609 (cell-cell adhesion)
  - GO:0005509 (calcium ion binding)
  - GO:0045296 (cadherin binding)
  - GO:0005912 (adherens junction)
  - GO:0005886 (plasma membrane)
  - GO:0045202 (synapse)
  - GO:0007519 (skeletal muscle tissue development)
- **CL:** CL:0000540 (neuron), CL:0001031 (cerebellar granule cell)
- **CHEBI:** CHEBI:29108 (calcium(2+)), the cation that cadherin adhesion depends on.

**Not available:** no data on metabolic, immune, tissue-damage, transcriptomic, proteomic, single-cell, or CRISPR-screen findings for this disease.

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain). The highest expression is in UBERON:0002037 (cerebellum) (PMID 19012874). UBERON:0000956 (cerebral cortex) is presumed involved through the ID phenotype, but there is no direct evidence.
- **Non-CNS expression:** UBERON:0001134 (skeletal muscle tissue), in CL:0000594 (skeletal muscle satellite cell) and CL:0000056 (myoblast).
  - Golann et al. (Stem Cell Reports, 2026) reported that Cdh15 deletion abolishes adherens junctions in fetal muscle, reduces secondary myofibers, and lowers adult myofiber number and muscle mass. In humans, predicted loss-of-function CDH15 carriers had significantly reduced lean mass ([Mount Sinai Scholars record](https://scholars.mssm.edu/en/publications/m-cadherin-regulates-the-formation-of-adherens-junctions-and-seco/)).
  - No PMID was retrieved for this paper.
  - Muscle phenotypes have not been described in MRD3 patients.
- **Subcellular:** plasma membrane and adherens junctions (GO terms above).
- **Laterality:** not applicable.

## 8. Temporal Development

- **Onset:** congenital or neurodevelopmental, recognised in childhood. The translocation patient walked at about 3 years.
- **Course:** presumed static and lifelong. The oldest reported patient was 56 years old.
- **Stages, remission, critical periods:** no data. The general early-intervention window for ID applies.

## 9. Inheritance and Population

- **Inheritance:** proposed autosomal dominant (OMIM).
  - Penetrance appears incomplete: p.A122V was inherited from a father described as cognitively normal, and the 97 kb deletion from a healthy father.
  - Expressivity appears variable: severity ranges from mild to severe.
  - These observations are equally consistent with non-pathogenicity (ClinGen).
  - Suggested HPO terms: HP:0003829 (Typified by incomplete penetrance) and HP:0003828 (Variable expressivity).
- **Not reported:** anticipation, germline mosaicism, founder effects, consanguinity effects or carrier frequency.
- **Biallelic form:** an autosomal recessive possibility was raised by the homozygous splice variant (PMID 28940097 via ClinGen), but it is not established.
- **Epidemiology:** prevalence and incidence are unknown. Orphanet gives no figure. Fewer than 10 cases have been published.
- **Sex ratio:** reported probands are mostly female, but numbers are too small to interpret.

## 10. Diagnostics

- **No clinical or biochemical biomarkers exist.** No imaging, EEG or pathology findings are specific to this condition.
- **Genetic testing approach:** standard first-tier testing for ID:
  - Exome or genome sequencing: NCIT:C101295 (Whole Exome Sequencing).
  - Chromosomal microarray. The closest NCIT term retrieved was NCIT:C198497 (Array-based Comparative Genomic Hybridization), which is only a candidate match.
  - CDH15 appears on some ID panels (Genomics England, PanelApp Australia), with Red or low-evidence status.
  - Karyotype or genome sequencing can detect balanced translocations such as t(11;16).
- **Interpreting a CDH15 variant:** because the gene–disease link is ClinGen-Disputed, a heterozygous CDH15 variant should generally **not** be reported as diagnostic. A search for an alternative cause should continue.
- **No other test modalities apply:** FISH, mtDNA, repeat-expansion testing and omics-based tests have no specific role.
- **Differential diagnosis:** any non-syndromic ID. For 16q24.3 deletions, consider ANKRD11-related KBG syndrome, a clearly established gene–disease relationship (PMC5533198).
- **Screening:** none.

## 11. Outcome and Prognosis

No disease-specific survival, mortality, QoL or complication data exist. Prognosis is expected to follow the severity of ID. The reported patient with severe ID was alive at 56.

## 12. Treatment

**No disease-specific therapy, clinical trial (NCT), gene therapy or pharmacogenomic data exist.** Management is supportive, as for ID generally:
- NCIT:C159269 (Special Education)
- Speech therapy; the closest NCIT term retrieved was NCIT:C159273 (Speech Language Therapy)
- NCIT:C121351 (Occupational Therapy)
- NCIT:C15302 (Physical Therapy)
- NCIT:C15240 (Genetic Counseling)
- Symptomatic treatment of seizures or behaviour problems if present

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counseling** (NCIT:C15240) should stress the disputed gene–disease validity and incomplete or uncertain penetrance.
- **Prenatal testing or PGT:** a heterozygous CDH15 variant should not be the basis for prenatal or preimplantation decisions.
- **Balanced translocations:** carriers of a balanced translocation should be counselled about the reproductive risk of unbalanced offspring, which is a separate issue from CDH15.

## 14. Other Species and Natural Disease

- **Naturally occurring disease:** none found in animals. No OMIA entry was found.
- **Orthologues:** Cdh15 is present in NCBITaxon:10090 (Mus musculus; MGI:106672) and other vertebrates, including NCBITaxon:7955 (Danio rerio).
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

**Mouse Cdh15 knockout** (Hollnagel et al. 2002, Mol Cell Biol, PMID 12052883, [PMC133893](https://pmc.ncbi.nlm.nih.gov/articles/PMC133893)):
- Homozygous mutants were viable and fertile, with no gross developmental defects.
- Muscle development and regeneration were normal.
- Cerebellar contactus adherentia junctions were normal, with increased N-cadherin, consistent with compensation.
- **Recapitulation of the human disease: none.** No ID-relevant phenotype was reported, and heterozygotes were not shown to be abnormal. Cognitive and behavioural testing was not the focus of the study.

**Fetal muscle phenotype** (Golann et al., Stem Cell Reports 2026; Mount Sinai record above): reduced secondary myogenesis and muscle mass. This is relevant to CDH15 biology but not to ID.

**Gaps:**
- No zebrafish, Drosophila, iPSC or organoid models of MRD3 were found.
- MGI lists OMIM:612580 ([MGI](https://informatics.jax.org/disease/OMIM:612580)), but no model recapitulates the disease.
- KIRREL3 models are relevant to the confounding translocation but were not reviewed here.

---

## Summary for the knowledge base

| Item | Value |
|---|---|
| Disease | MONDO:0012946 (intellectual developmental disorder, autosomal dominant 3), OMIM:612580 |
| Gene | HGNC:1754 (CDH15), cadherin-15 / M-cadherin |
| Gene–disease validity | ClinGen **Disputed** (2021). Ambry, Invitae and G2P: Limited. Orphanet: Supportive. |
| Key evidence | PMID 19012874 (human: translocation plus 4 missense variants; in vitro L-cell adhesion loss >80%). PMID 12052883 (mouse knockout, no phenotype). |
| Core phenotype | HP:0001249 (Intellectual disability), mild to severe |
| Inheritance | HP:0000006 (Autosomal dominant inheritance); apparent incomplete penetrance |
| Treatment | Supportive only |

## Sources
- Bhalla et al. 2008, Am J Hum Genet 83:703–713, PMID 19012874: [PMC2668064](https://pmc.ncbi.nlm.nih.gov/articles/PMC2668064), [PubMed](https://www.pubmed.gov/19012874/)
- Hollnagel et al. 2002, Mol Cell Biol, PMID 12052883: [PMC133893](https://pmc.ncbi.nlm.nih.gov/articles/PMC133893)
- ClinGen and GenCC: [GenCC gene page](https://search.thegencc.org/genes/HGNC:1754), [ClinGen GenCC submission](https://search.thegencc.org/submissions/GENCC_000102-HGNC_1754-MONDO_0001071-HP_0000006-GENCC_100005), [ClinGen Dosage](https://dosage.clinicalgenome.org/clingen_gene.cgi?sym=CDH15)
- PanelApp: [Genomics England](https://panelapp.genomicsengland.co.uk/panels/285/gene/CDH15/), [PanelApp Australia](https://panelapp-aus.org/panels/250/gene/CDH15/)
- Golann et al. 2026, Stem Cell Reports: [Mount Sinai Scholars](https://scholars.mssm.edu/en/publications/m-cadherin-regulates-the-formation-of-adherens-junctions-and-seco/)
- Novara et al. 2017 (16q24.3 deletions): [PMC5533198](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533198)
- PMID 28940097 record: [link](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/pubmed.ncbi.nlm.nih.gov/28940097/index.html)
- [MGI OMIM:612580](https://informatics.jax.org/disease/OMIM:612580); [genebe CDH15](https://genebe.net/gene/hg38/CDH15)
- Ontology terms: EBI OLS4 API (https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 8 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19012874` *(abstract only)*: "also has learning and memory difficulties"
  - Text part not found as substring: 'also has learning and memory difficulties' (note: only abstract available for PMID:19012874, full text may contain this excerpt)
- `PMID:19012874` *(abstract only)*: "predominantly located in skeletal muscle and human brain"
  - closest text in source: "We also show that in neuronal cells, human KIRREL3 colocalizes and interacts with the synaptic scaffolding protein, CASK, recently implicated in X-linked brain malformation and ID"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 33 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C15240` - called "Genetic Counseling", "Genetic counseling"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:612580` (7 mentions)
- `ORPHA:178469` (1 mention), reported as "autosomal dominant non-syndromic intellectual disability; group entity, per the Orphanet GenCC submission"
- `DOID:0070033` (1 mention)
- `GARD:0016454` (1 mention)
- `MGI:106672` (1 mention)

35 of 42 terms resolved to a current term; the rest could not be looked up either way.