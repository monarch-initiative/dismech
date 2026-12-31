---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T17:31:51.294892'
end_time: '2026-12-14T17:40:46.351658'
duration_seconds: 535.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Olmsted Syndrome, X-Linked
  mondo_id: MONDO:0010486
  category: Mendelian
  causal_genes: MBTPS2
  omim_id: OMIM:300918
  synonyms: Olmsted syndrome, X-linked, X-linked recessive; palmoplantar keratoderma,
    mutilating, with periorificial keratotic plaques, X-linked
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
  num_turns: 23
  total_cost_usd: 1.4991147050000002
  session_id: b5c0d0e6-b1a1-42b9-b300-0b36b08c6b92
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 144
  retrieval_calls: 142
  assistant_text_blocks: 7
citation_count: 18
reference_validation:
  total_references: 29
  verified: 29
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 11
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:25886873
  relevance_assessed: 29
  on_topic: 21
  off_topic: 1
  off_topic_references:
  - PMID:18063795
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 66
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 49
  labels_variant: 2
  not_configured: 3
  not_configured_terms:
  - OMIM:300918
  - DOID:0112012
  - ORPHA:659
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Olmsted Syndrome, X-Linked
- **MONDO ID:** MONDO:0010486 (if available)
- **Causal gene(s):** MBTPS2
- **OMIM:** OMIM:300918
- **Synonyms:** Olmsted syndrome, X-linked, X-linked recessive; palmoplantar keratoderma, mutilating, with periorificial keratotic plaques, X-linked
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Olmsted Syndrome, X-Linked** covering all of the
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

While PubMed records are being pulled, I'll look up ontology terms.

## MBTPS2 PubMed results (esearch count 119)

**Sources and reliability:** The eSearch result is verbatim. Of the eSummary metadata, rows marked * come from a model-extracted summary of the page rather than the verbatim XML, and † marks a title the summary shortened. Two other caveats: a few "MBTPS2" hits are incidental gene-list mentions in unrelated papers, and titles are cut to 125 characters where longer.

**Flags:** O = Olmsted, I = IFAP, K = KFSD, B = BRESHECK, OI = osteogenesis imperfecta, M = mouse, Z = zebrafish, S = S2P/SREBP/ATF6/RIP function, R = review, G = genotype-phenotype, "-" = none or incidental.

| PMID | Year | First author | Title | Journal | Flags |
|---|---|---|---|---|---|
| 42844627 | 2026 | Kork H | From Collodion Membrane to Alopecia: An Insight Into IFAP/BRESHECK Syndrome. | Pediatr Dermatol | I, B |
| 42601949 | 2026 | Lim PJ | Diverging pathomechanisms underlying collagen I-related and MBTPS2-related osteogenesis imperfecta: insights from patient-derived fibroblasts and iPSC-based modelling of bone. | Front Endocrinol (Lausanne) | OI, S |
| 42180928 | 2026 | Li X | Lipid metabolism-related gene expression predicts prognostic outcomes in lung adenocarcinoma. | Transl Cancer Res | - |
| 42049259 | 2026 | Ozcan Y | Discovery of a novel hemizygous c.375_389del variant in the MBTPS2 gene in a male patient with keratosis follicularis spinulosa decalvans. | Clin Exp Dermatol | K |
| 41980932 | 2026 | Iwaki T | Long-read RNA sequencing reveals extensive transcript isoform changes in a patient with IFAP syndrome with a recurrent intronic MBTPS2 variant. | Hum Genome Var | I |
| 41974659 | 2026 | Kumar S | Recurrent MBTPS2 variant c.970+5G>A in IFAP syndrome: a mutational hotspot. | Hum Genome Var | I |
| 41409301 | 2025 | Zhang Z | Identification and validation of prognostic genes and prognostic models associated with cutaneous melanoma and integrative stress response. | Front Immunol | - |
| 41389244 | 2025 | Tang M | Endoplasmic reticulum stress-related genes play a role in the prognosis of lung adenocarcinoma. | Discov Oncol | - |
| 41362860 | 2026 (epub 2025) | Sadeghzadeh-Bazargan A | Successful treatment of an MBTPS2-linked Olmsted syndrome patient using erlotinib. | JAAD Case Rep | O |
| 41042951 | 2025 | Qin Q | The autophagy-related gene PEA15 is a potential prognostic biomarker for early-stage endometrial carcinoma. | Int J Biol Markers | - |
| 40960197 | 2026 (epub 2025) | Cuperus E | A novel MBTPS2 missense variant identifying keratosis follicularis spinulosa decalvans in a case of neonatal erythroderma. | J Dtsch Dermatol Ges | K |
| 40945274 | 2025 | Fuentes-Baile M | Insights into histone deacetylase inhibitors-induced cell death in cancer cell lines. | Biomed Pharmacother | - |
| 40877583 | 2025 | Huang H | MBTPS1: a membrane-bound transcription factor protease implicated in the pathogenesis of several skin and skeletal disorders. | Funct Integr Genomics | R, S (MBTPS1, not MBTPS2) |
| 39944801 | 2024 | Mikhailova AD | Reconstruction and computer analysis of the structural and functional organization of the gene network regulating cholesterol biosynthesis... | Vavilovskii Zhurnal Genet Selektsii | - |
| 39912473 | 2024 | Zhang J | The variant c.1670G>A in the SREBF1 gene is associated with unusual clinical manifestations of IFAP syndrome. | Eur J Dermatol | I, S (SREBF1) |
| 39817421* | 2025 | Debaenst S | Crispant analysis in zebrafish as a tool for rapid functional screening of disease-causing genes for bone fragility. | eLife | Z (MBTPS2 content unverified) |
| 39447331* | 2024 | Zhu J | Integrative multiomics analysis identifies key genes regulating intramuscular fat deposition during development. | Poult Sci | - |
| 39430538* | 2024 | Tang T | Exploring the role of endoplasmic reticulum stress in recurrent spontaneous abortion... | Heliyon | - |
| 39127989* | 2024 | Jovanovic M | Update on the Genetics of Osteogenesis Imperfecta. | Calcif Tissue Int | OI, R |
| 38953412* | 2024 | Evin F | Effectiveness of whole exome sequencing analyses in the molecular diagnosis of osteogenesis imperfecta. | J Pediatr Endocrinol Metab | OI |
| 38536562* | 2024 | Mehta P | Exome sequencing identified mutations in the WNT1 and COL1A2 genes in osteogenesis imperfecta cases. | Mol Biol Rep | OI |
| 38281659* | 2024 | Jacinto JGP | Multiple independent de novo mutations are associated with the development of schistosoma reflexum... | Vet J | - |
| 38167084* | 2024 | Liu Y | Integrated multi-omic analysis and experiment reveals the role of endoplasmic reticulum stress in lung adenocarcinoma. | BMC Med Genomics | - |
| 38089015* | 2023 | Bin Rubaian NF | Ichthyosis Follicularis, Alopecia, and Photophobia Syndrome in a Saudi Child: A Case Report. | Clin Cosmet Investig Dermatol | I |
| 38087855* | 2024 | Lan X | Clinicopathologic and trichoscopic features of keratosis follicularis spinulosa decalvans: A case series study. | J Dermatol | K |
| 38014644* | 2024 | Udupa P | Assessing type I collagen expression and quality in cellular models of osteogenesis imperfecta. | Clin Genet | OI |
| 37923657* | 2023 | Caengprasath N | Two novel MBTPS2 missense mutations impairing S2P proteolytic activity lead to IFAP syndrome with new phenotypic anomalies. | J Dermatol Sci | I, S |
| 37797712* | 2023 | Danyukova T | Mice heterozygous for an osteogenesis imperfecta-linked MBTPS2 variant display a compromised subchondral osteocyte lacunocanalicular network... | Bone | M, OI |
| 37305034* | 2023 | Lim PJ | Perturbations in fatty acid metabolism and collagen production infer pathogenicity of a novel MBTPS2 variant in Osteogenesis imperfecta. | Front Endocrinol (Lausanne) | OI, S |
| 37267109* | 2023 | Fei X | The Scap-SREBP1-S1P/S2P lipogenesis signal orchestrates the homeostasis and spatiotemporal activation of NF-κB. | Cell Rep | S |
| 37186395* | 2023 | Takenaka A | Hypercholesterolemia induced by spontaneous oligogenic mutations in rhesus macaques (Macaca mulatta). | J Med Primatol | - |
| 37042943* | 2023 | Migliavacca MP | A Brazilian case of IFAP syndrome with severe congenital ichthyosis and limb malformations caused by a rare variant in MBTPS2. | Rev Paul Pediatr | I |
| 36991255* | 2023 | Tibbo AJ | MBTPS2 acts as a regulator of lipogenesis and cholesterol synthesis through SREBP signalling in prostate cancer. | Br J Cancer | S |
| 36714562* | 2022 | Plachy L | Isolated growth hormone deficiency in children with vertically transmitted short stature: What do the genes tell us? | Front Endocrinol (Lausanne) | - |
| 36586072* | 2022 | Ning B | Construction and validation of a prognostic model for osteosarcoma patients based on autophagy-related genes. | Discov Oncol | - |
| 36539961* | 2023 | Chen G | An intronic splice-site variant in MBTPS2 underlies ichthyosis follicularis with atrichia and photophobia syndrome. | J Dermatol | I |
| 35663062* | 2022 | Tao JH | Reduced serum high-density lipoprotein cholesterol levels and aberrantly expressed cholesterol metabolism genes in colorectal cancer. | World J Clin Cases | - |
| 35396755* | 2022 | Youssefian L | Ichthyosis follicularis syndromes in patients with mutations in GJB2. | Clin Exp Dermatol | - |
| 35221597* | 2022 | Shin JO | A Novel Mutation in the MBTPS2 Gene Resulting in Ichthyosis Follicularis, Atrichia, and Photophobia Syndrome. | Ann Dermatol | I |
| 34902613* | 2022 | Tüysüz B | Osteogenesis imperfecta in 140 Turkish families: Molecular spectrum and comparison of long-term clinical outcome... | Bone | OI |
| 34869345* | 2021 | Zhang MY | Identification of a Five Autophagy Subtype-Related Gene Expression Pattern for Improving the Prognosis of Lung Adenocarcinoma. | Front Cell Dev Biol | - |
| 34655156* | 2022 | Strong A | A novel MBTPS2 variant associated with BRESHECK syndrome impairs sterol-regulated transcription and the endoplasmic reticulum stress response. | Am J Med Genet A | B, S |
| 34521429* | 2021 | Pachikov AN | The non-canonical mechanism of ER stress-mediated progression of prostate cancer. | J Exp Clin Cancer Res | - |
| 34322157* | 2021 | Eckl KM | Cystatin M/E Variant Causes Autosomal Dominant Keratosis Follicularis Spinulosa Decalvans by Dysregulating Cathepsins L and V. | Front Genet | K (not MBTPS2) |
| 34093817* | 2021 | Kang X | An integrative microenvironment approach for laryngeal carcinoma... | J Cancer | - |
| 34093655* | 2021 | Lim PJ | Omics Profiling of S2P Mutant Fibroblasts as a Mean to Unravel the Pathomechanism and Molecular Signatures of X-Linked MBTPS2 Osteogenesis Imperfecta. | Front Genet | OI, S |
| 34007986* | 2022 | Jovanovic M | Osteogenesis Imperfecta: Mechanisms and Signaling Pathways Connecting Classical and Rare OI Types. | Endocr Rev | OI, R |
| 33743732* | 2021 | Caengprasath N | MBTPS2, a membrane bound protease, underlying several distinct skin and bone disorders. | J Transl Med | R, G |
| 33742461* | 2021 | Irurzun I | Ichthyosis follicularis, atrichia and photophobia (IFAP) and hereditary mucoepithelial dysplasia: Two syndromes that share a common clinical spectrum. | Pediatr Dermatol | I |
| 32873769* | 2020 | Zhang F | A Novel Risk Model Based on Autophagy Pathway Related Genes for Survival Prediction in Lung Adenocarcinoma. | Med Sci Monit | - |
| 32497488* | 2020 | Wang H | Mutations in SREBF1, Encoding Sterol Regulatory Element Binding Transcription Factor 1, Cause Autosomal-Dominant IFAP Syndrome. | Am J Hum Genet | I, S (SREBF1) |
| 32482964* | 2020 | Basilious A | Limbal Stem Cell Dysfunction in Ichthyosis Follicularis, Alopecia, and Photophobia Syndrome. | Cornea | I |
| 32255378 | 2022 (epub 2020) | Liu Y | MBTPS2 exacerbates albuminuria in streptozotocin-induced type I diabetic nephropathy by promoting endoplasmic reticulum stress-mediated renal damage. | Arch Physiol Biochem | S |
| 31907960 | 2020 | Murase C | Deep phenotyping of ichthyosis follicularis with atrichia and photophobia syndrome associated with MBTPS2 mutations. | J Dermatol | I |
| 31646662 | 2020 | Chen F | A novel MBTPS2 start codon mutation causes a mild ichthyosis follicularis with atrichia and photophobia phenotype. | Clin Exp Dermatol | I |
| 31326747 | 2019 | Tongkobpetch S | Generation of two human iPSC lines (MDCUi001-A and MDCUi001-B) from dermal fibroblasts of a Thai patient with X-linked osteogenesis imperfecta... | Stem Cell Res | OI |
| 31215178 | 2019 | Jiang Y | A novel mutation in MBTPS2 causes ichthyosis follicularis, alopecia, and photophobia syndrome. | Mol Genet Genomic Med | I |
| 30753492 | 2019 | Plachy L | High Prevalence of Growth Plate Gene Variants in Children With Familial Short Stature Treated With GH. | J Clin Endocrinol Metab | - |
| 30589367 | 2019 | Khan AO | Retinal venous tortuosity in a woman hemizygous for MBTPS2 mutation. | Ophthalmic Genet | - |
| 30431684 | 2019 | Youssefian L | A novel autosomal recessive GJB2-associated disorder: Ichthyosis follicularis, bilateral severe sensorineural hearing loss, and punctate palmoplantar keratoderma. | Hum Mutat | - |
| 30294811 | 2019 | Yang Z | Novel MBTPS2 mutation causes a mild phenotype of ichthyosis follicularis with atrichia and photophobia syndrome in a Chinese pedigree. | J Dermatol | I |
| 30254311 | 2018 | Al-Maskari M | Site-1 protease function is essential for the generation of antibody secreting cells and reprogramming for secretory activity. | Sci Rep | S (S1P) |
| 29951998 | 2019 | Chen C | Novel mutation in MBTPS2 causes keratosis follicularis spinulosa decalvans in a large Chinese family. | Int J Dermatol | K |
| 29489036 | 2018 | Guerra L | Hereditary palmoplantar keratodermas. Part I. Non-syndromic palmoplantar keratodermas: classification, clinical and genetic features. | J Eur Acad Dermatol Venereol | - |
| 28913623 | 2017 | Rasheed M | Updated strategies for the management, pathogenesis and molecular genetics of different forms of ichthyosis syndromes with prominent hair abnormalities. | Arch Dermatol Res | R (IFAP coverage unverified) |
| 28717930 | 2017 | Nemer G | Understanding the phenotypic similarities between IFAP and Olmsted syndrome from a molecular perspective: the interaction of MBTPS2 and TRPV3. | Arch Dermatol Res | I, O, S |
| 28654459 | 2017 | Shakibazad N | Hodgkin Lymphoma in a Patient With IFAP Syndrome: A Case Report and Review of Literature. | J Pediatr Hematol Oncol | I, R |
| 28329493 | 2017 | Ferrari B | Ichthyosis follicularis with alopecia and photophobia syndrome (IFAP): A Case Report. | Dermatol Online J | I |
| 28065261* | 2016 | Zhou R | Expression, Purification, and Enzymatic Characterization of Intramembrane Proteases. | Methods Enzymol | S |
| 27663151* | 2016 | Zhang J | Novel MBTPS2 missense mutation causes a keratosis follicularis spinulosa decalvans phenotype (title †) | Clin Exp Dermatol | K |
| 27449517* | 2016 | Murgiano L | An Intronic MBTPS2 Variant Results in a Splicing Defect in Horses with Brindle Coat Texture. | G3 (Bethesda) | - (horse, not mouse/zebrafish) |
| 27380894* | 2016 | Lindert U | MBTPS2 mutations cause defective regulated intramembrane proteolysis in X-linked osteogenesis imperfecta. | Nat Commun | OI, S, G |
| 26092941* | 2015 | Takashima K | COPI-mediated retrieval of SCAP is crucial for regulating lipogenesis under basal and sterol-deficient conditions. | J Cell Sci | S |
| 25886873* | 2015 | Duchatelet S | Olmsted syndrome: clinical, molecular and therapeutic aspects. | Orphanet J Rare Dis | O, R |
| 25880275* | 2015 | Guan M | Nelfinavir and nelfinavir analogs block site-2 protease cleavage to inhibit castration-resistant prostate cancer. | Sci Rep | S |
| 25685152* | 2015 | Araújo C | A Case of IFAP Syndrome with Severe Atopic Dermatitis. | Case Rep Med | I |
| 25683132* | 2015 | Fong K | Ichthyosis follicularis, atrichia, and photophobia syndrome associated with a new mutation in MBTPS2. | Clin Exp Dermatol | I |
| 24452206* | 2014 | Duchatelet S | A new TRPV3 missense mutation in a patient with Olmsted syndrome and erythromelalgia. | JAMA Dermatol | O (TRPV3, not MBTPS2) |
| 24313295* | 2014 | Wang HJ | Recurrent splice-site mutation in MBTPS2 underlying IFAP syndrome with Olmsted syndrome-like features in a Chinese patient. | Clin Exp Dermatol | I, O, G |
| 24099010* | 2013 | Ye J | Roles of regulated intramembrane proteolysis in virus infection and antiviral immunity. | Biochim Biophys Acta | S |
| 24099006* | 2013 | Kroos L | Biochemical and structural insights into intramembrane metalloprotease mechanisms. | Biochim Biophys Acta | S |
| 24090718* | 2013 | Corujeira S | Expanding the phenotype of IFAP/BRESECK syndrome: a new case with severe hypogammaglobulinemia. | Eur J Med Genet | I, B |
| 23770323* | 2013 | Morohashi Y | Protein trafficking and maturation regulate intramembrane proteolysis. | Biochim Biophys Acta | S |
| 23571157* | 2013 | Rawson RB | The site-2 protease. | Biochim Biophys Acta | S, R |
| 23551428* | 2013 | Izumi K | Novel MBTPS2 missense mutation in the N-terminus transmembrane domain in a patient with ichthyosis (title †) | Pediatr Dermatol | I |
| 23316014* | 2013 | Bornholdt D | Genotype-phenotype correlations emerging from the identification of missense mutations in MBTPS2. | Hum Mutat | G, I, O, K, B |
| 23256041* | 2012 | Denard B | Doxorubicin blocks proliferation of cancer cells through proteolytic activation of CREB3L1. | eLife | S |
| 22931912 | 2013 | Haghighi A | A missense mutation in the MBTPS2 gene underlies the X-linked form of Olmsted syndrome. | J Invest Dermatol | O |
| 22816986* | 2012 | Fong K | MBTPS2 mutation in a British pedigree with keratosis follicularis spinulosa decalvans. | Clin Exp Dermatol | K |
| 22781927* | 2012 | Pietrzak A | IFAP syndrome with severe cutaneous, neurologic and skeletal manifestations due to a novel MBTPS2 mutation (title †) | Eur J Dermatol | I |
| 22690737* | 2013 | Baeza MC | Genetic variants in a lipid regulatory pathway as potential tools for improving the nutritional quality of grass-fed beef. | Anim Genet | - |
| 22540830* | 2012 | Guan M | Nelfinavir inhibits regulated intramembrane proteolysis of sterol regulatory element binding protein-1 (title †) | FEBS J | S |
| 22114848* | 2012 | Rincon G | Polymorphisms in genes in the SREBP1 signalling pathway and SCD are associated with milk fatty acid... (title †) | J Dairy Res | - |
| 22105905* | 2012 | Naiki M | MBTPS2 mutation causes BRESEK/BRESHECK syndrome. | Am J Med Genet A | B |
| 21766605* | 2011 | Sakai J | [Cholesterol feedback: the SREBP pathway]. | Nihon Rinsho | S, R |
| 21600032* | 2011 | Mégarbané H | Ichthyosis follicularis, alopecia, and photophobia (IFAP) syndrome. | Orphanet J Rare Dis | I, R |
| 21426410* | 2011 | Oeffner F | Intronic mutations affecting splicing of MBTPS2 cause ichthyosis follicularis, alopecia and photophobia... (title †) | Exp Dermatol | I |
| 21355074* | 2011 | Guan M | Nelfinavir induces liposarcoma apoptosis through inhibition of regulated intramembrane proteolysis of... (title †) | Clin Cancer Res | S |
| 21315478* | 2011 | Tang L | A novel mutation in MBTPS2 causes a broad phenotypic spectrum of ichthyosis follicularis, atrichia... (title †) | J Am Acad Dermatol | I |
| 21179107* | 2011 | Nakayama J | A Japanese case of ichthyosis follicularis with atrichia and photophobia syndrome with an MBTPS2 mutation. | J Hum Genet | I |
| 20854407* | 2010 | Ding YG | A novel mutation in MBTPS2 causes ichthyosis follicularis, alopecia and photophobia (IFAP) syndrome in a Chinese family. | Br J Dermatol | I |
| 20836086* | 2010 | Chen G | New insights into S2P signaling cascades: regulation, variation, and conservation. | Protein Sci | S, R |
| 20672378* | 2010 | Aten E | Keratosis Follicularis Spinulosa Decalvans is caused by mutations in MBTPS2. | Hum Mutat | K |
| 20501874* | 2010 | Deldicque L | The unfolded protein response is activated in skeletal muscle by high-fat feeding... (title †) | Am J Physiol Endocrinol Metab | - |
| 20171445* | 2010 | Dereure O | [Ichthyosis: the saga continues]. | Ann Dermatol Venereol | - |
| 20052287* | 2010 | Ferrai C | Poised transcription factories prime silent uPA gene prior to activation. | PLoS Biol | - |
| 19689518* | 2009 | Ming A | Ichthyosis follicularis, alopecia, and photophobia (IFAP) syndrome due to mutation of the gene... (title †) | Pediatr Dermatol | I |
| 19638226* | 2009 | Drews D | Developmental expression profile of the YY2 gene in mice. | BMC Dev Biol | M (unrelated to MBTPS2) |
| 19361614 | 2009 | Oeffner F | IFAP syndrome is caused by deficiency in MBTPS2, an intramembrane zinc metalloprotease essential for cholesterol homeostasis and ER stress response. | Am J Hum Genet | I, S, G |
| 19026728 | 2009 | Klar M | Transcriptional activity of the novel identified human yy2 promoter is modified by DNA methylation. | Gene | - |
| 18660489 | 2008 | Lu Y | Multiple genetic variants along candidate pathways influence plasma high-density lipoprotein cholesterol concentrations. | J Lipid Res | - |
| 18559471 | 2008 | Rawson RB | Intriguing parasites and intramembrane proteases. | Genes Dev | S |
| 16377127 | 2006 | Luo C | Rapid evolution of a recently retroposed transcription factor YY2 in mammalian genomes. | Genomics | - |
| 16322567 | 2006 | Kinch LN | Site-2 protease regulated intramembrane proteolysis: sequence homologs suggest an ancient signaling cascade. | Protein Sci | S |
| 12923525 | 2003 | Rawson RB | The SREBP pathway--insights from Insigs and insects. | Nat Rev Mol Cell Biol | S, R |
| 12559757 | 2003 | Weihofen A | Intramembrane-cleaving proteases: controlled liberation of proteins and bioactive peptides. | Trends Cell Biol | S, R |
| 11850408 | 2002 | Lee K | IRE1-mediated unconventional mRNA splicing and S2P-mediated ATF6 cleavage merge to regulate XBP1 in signaling the unfolded protein response. | Genes Dev | S (ATF6) |
| 10500120 | 1999 | Brown MS | A proteolytic pathway that controls the cholesterol content of membranes, cells, and blood. | Proc Natl Acad Sci U S A | S, R |
| 10419520 | 1999 | Zelenski NG | Membrane topology of S2P, a protein required for intramembranous cleavage of sterol regulatory element-binding proteins. | J Biol Chem | S |

**Notes on the flags:**
- Mouse: only 37797712 (Danyukova 2023, heterozygous mice with an OI-linked MBTPS2 variant) is a clear mouse MBTPS2 model. 19638226 is a mouse paper about YY2, not MBTPS2.
- Zebrafish: no paper is clearly an MBTPS2 zebrafish model from the metadata. 39817421 (Debaenst 2025, eLife) is a zebrafish screen for bone-fragility genes and may include MBTPS2, but I could not confirm that.
- Olmsted 2020-2025: the only Olmsted-specific report in that window is 41362860 (erlotinib, JAAD Case Rep, print 2026 Jan, epub 2025 Oct 27). Its eSummary says it has no abstract.

## Abstracts for the named papers

**Reporting limit:** These pages come from a non-preapproved source, so I can't give verbatim abstracts. Below are paraphrases plus short quotes of 125 characters or fewer.

1. **Haghighi 2013, PMID 22931912.** J Invest Dermatol 2013 Feb;133(2):571-3. Authors: Haghighi A, Scott CA, Poon DS, Yaghoobi R, Saleh-Gohari N, Plagnol V, Kelsell DP. The record returned no abstract (a short letter). The title is "A missense mutation in the MBTPS2 gene underlies the X-linked form of Olmsted syndrome." I used the PMID from the 119-record list rather than a separate search.

2. **Oeffner 2009, PMID 19361614.** Am J Hum Genet 2009 Apr;84(4):459-67. The IFAP locus is mapped to Xp22.11-p22.13. Missense MBTPS2 mutations impair SRE-reporter activation and growth in sterol-free media in five patient mutations. Quote: "The degree of diminished activity correlated with clinical severity as noted in male patients." (96 characters)

3. **Wang 2014, PMID 24313295.** Clin Exp Dermatol 2014 Mar;39(2):158-61. A Chinese IFAP patient carries the recurrent intronic c.671-9T>G variant and also has Olmsted-like keratoderma. The authors note the variant was previously seen in IFAP without keratoderma. Quote: "The concomitance of Olmsted syndrome-like features in this patient with IFAP may challenge the existence" (about 105 characters)

4. **Lebanese IFAP F475S, PMID 28717930 (Nemer 2017).** Arch Dermatol Res 2017 Oct;309(8):637-643. Quote: "We identified a recurrent mutation designated p.F475S in MBTPS2 in the affected individuals." (96 characters) The F475S variant is absent in 100 controls, and MBTPS2 regulates TRPV3. The Mégarbané papers in the list (PMID 21600032, a 2011 Orphanet review) are not F475S studies, and I did not fetch them.

5. **Lindert 2016, PMID 27380894.** Nat Commun 2016 Jul 6;7:11920. X-linked recessive OI caused by MBTPS2 missense variants in two families. The mutant protein is stable but impaired in regulated intramembrane proteolysis of OASIS, ATF6 and SREBP. Quote: "Mutant S2P has normal stability, but impaired functioning in regulated intramembrane proteolysis" (97 characters). The authors also report reduced collagen crosslinks and defective osteoblast differentiation.

6. **Genotype-phenotype review, PMID 23316014 (Bornholdt 2013).** Hum Mutat 2013 Apr;34(4):587-94. Eleven missense variants in 13 families are correlated with phenotype. Quote: "Amino-acid exchanges near the active site are more detrimental to functionality of the enzyme and, clinically," (about 107 characters) The authors report a genotype-phenotype correlation in males across IFAP, KFSD and Olmsted.

7. **Spectrum review, PMID 33743732 (Caengprasath 2021).** J Transl Med 2021 Mar 20;19:114. The review covers IFAP with or without BRESHECK, KFSD, Olmsted syndrome and OI type XIX. Quote: "how mutations in the MBTPS2 gene lead to several human disorders with different phenotypes" (97 characters)

8. **2020-2025 Olmsted reports.** Only PMID 41362860 (2026 print, 2025 epub) is in range. It has no abstract in PubMed.

## Access notes
- The first eSearch and the first eSummary call returned HTTP 429 with Retry-After. The eSearch retry succeeded. One efetch call (PMID 28717930) also returned 429 and succeeded on retry.
- eSummary responses were partly truncated. I read the rest through model-extracted summaries, marked * in the table.

## URLs read
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=MBTPS2&retmax=200
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi (three batches, covering all 119 PMIDs)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=<PMID>&rettype=abstract&retmode=text for 22931912, 19361614, 24313295, 28717930, 27380894, 23316014, 33743732

**Follow-up: efetch for 17367233, 41362860, 36539961, 24313295**

Source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17367233,41362860,36539961,24313295&rettype=abstract&retmode=text

- **17367233:** Yaghoobi R, Omidian M, Sina N, Abtahian SA, Panahi-Bazaz MR. "Olmsted syndrome in an Iranian family: report of two new cases." Arch Iran Med. 2007 Apr;10(2):246-9. This is the Yaghoobi 2007 paper, so the earlier esearch hit 17367233 is confirmed. The abstract reports "two new related male patients", described as "the third familial cases of Olmsted syndrome". One had the full spectrum and the other had early signs. The features listed are symmetrical palmoplantar keratoderma with digit flexion deformities, periorificial keratosis, perianal involvement, onychodystrophy and variable leukokeratosis. The abstract gives no genetic results.
- **41362860:** Sadeghzadeh-Bazargan A et al. "Successful treatment of an MBTPS2-linked Olmsted syndrome patient using erlotinib." JAAD Case Rep. 2025 Oct 27;67:81-84. DOI 10.1016/j.jdcr.2025.10.026; PMCID PMC12682031. The efetch record has no abstract, only the author and affiliation data. The abstract alone therefore gives no age, sex, variant, dose, duration or response.
- **36539961:** Chen G et al. J Dermatol. 2023;50(5):715-719. "An intronic splice-site variant in MBTPS2 underlies ichthyosis follicularis with atrichia and photophobia syndrome." The variant is NM_015884.3:c.970+5G>A, in a Chinese patient with IFAP triad plus painful palmoplantar keratoderma, periorificial keratotic plaques, nail dystrophy and pachyonychia. The authors describe the case as "complicated with X-linked IFAP syndrome and Olmsted syndrome".
- **24313295:** Wang HJ, Tang ZL, Lin ZM, Dai LL, Chen Q, Yang Y. "Recurrent splice-site mutation in MBTPS2 underlying IFAP syndrome with Olmsted syndrome-like features in a Chinese patient." Clin Exp Dermatol. 2014 Mar;39(2):158-61. The variant is the recurrent intronic c.671-9T>G, in a Chinese patient with the IFAP triad plus pachyonychia, palmoplantar and periorificial keratoderma. The abstract says the Olmsted-like features "may challenge the existence of the X-linked form of Olmsted syndrome as an independent condition."

**Full text of 41362860 (erlotinib case)**

- **elink prlinks:** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&id=41362860&cmd=prlinks returned one provider link, PubMed Central (free resource): https://pmc.ncbi.nlm.nih.gov/articles/pmid/41362860/. No publisher (jaadcasereports.org) link was returned.
- **PMC article:** https://pmc.ncbi.nlm.nih.gov/articles/pmid/41362860/ returned an HTTP 200 reCAPTCHA "Checking your browser" interstitial, not the article. I did not retry.
- **PMC search:** https://www.ncbi.nlm.nih.gov/pmc/?term=41362860 returned a 301 redirect to https://pmc.ncbi.nlm.nih.gov/search/?term=41362860. I did not follow it, since it is a search page rather than the article.
- **Publisher:** the publisher URL was not in the elink output, and I did not construct one. The DOI, 10.1016/j.jdcr.2025.10.026, is in the efetch record. A doi.org URL built from it would embed page text, so I did not fetch it. If you want that attempted, give me the exact URL.

Result: no patient age or sex, MBTPS2 variant, clinical features, erlotinib dose or duration, response, adverse effects or prior treatments could be read. Those fields are not in the available abstract, and the full text is behind the reCAPTCHA gate. A browser session that can pass the check, or the exact publisher URL, would be needed to report them.

I could not read either Europe PMC full-text XML. Both fetches timed out twice, with "No data for 30s. The site or this network isn't answering."

- **(1) PMC12682031 (erlotinib Olmsted case, Sadeghzadeh-Bazargan et al. 2025):** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12682031/fullTextXML. Failed on the first attempt and on the retry. I have no patient age or sex, variant, clinical features, erlotinib dose or duration, response, adverse effects, prior treatments or mechanistic rationale from this article.
- **(2) PMC7981912 (Caengprasath et al. 2021 review):** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7981912/fullTextXML. Failed on the first attempt and on the retry. I have nothing from this review.

Both failures are timeouts, which is the one case where a single retry is allowed, and I have now used it. I have not tried other URLs for the same articles. The Europe PMC host may be unreachable from this network right now, so trying again later is the sensible next step. Sending the same URLs again before then will probably time out again.

The only content I have on PMC12682031 is the PubMed abstract and metadata from the earlier efetch. That abstract gives the title and authors and nothing about the patient, the variant or the treatment. For the review, the only material I have is the earlier PubMed abstract of Caengprasath et al. (PMID 33743732). It describes the review's scope but not S2P motifs, substrates or Olmsted variants, so I am not reporting those.

I'm fetching the last two sources (the full text of the erlotinib case and UniProt), then I'll write the report.

# Olmsted Syndrome, X-Linked (MONDO:0010486; OMIM:300918; causal gene *MBTPS2*): Research Report

**Scope.** This report covers the X-linked form of Olmsted syndrome (OLMSX) caused by hemizygous variants in ***MBTPS2*** (HGNC:15455), located at Xp22.12. Autosomal Olmsted syndrome caused by *TRPV3* (OLMS1) or *PERP* is a different entry; it appears here only for comparison or where the only evidence available is for Olmsted syndrome in general.

**Limits of the evidence.**
- OLMSX rests on very few patients. The one gene-confirmed family is a single Iranian uncle–nephew pair. A few other patients with *MBTPS2* variants show overlapping IFAP-syndrome and Olmsted-like features.
- Several sources were blocked during retrieval: OMIM, Orphanet, UniProt, the KEGG and LOVD pages, PMC full texts, and the PubMed web pages (the E-utilities interface did work).
- Where I could not retrieve a fact, I say so rather than fill it in from memory.
- Abstract quotes are short excerpts returned through PubMed E-utilities.

---

## 1. Disease Information

**Overview.** MedGen, which reproduces OMIM's summary, describes X-linked Olmsted syndrome (OLMSX) as "a rare keratinization disorder" combining periorificial keratotic plaques with bilateral palmoplantar transgredient keratoderma. Other listed features are diffuse alopecia, oral leukokeratosis, nail dystrophy (onychodystrophy), hyperkeratotic linear streaks, follicular keratosis and constriction of the digits ([MedGen 813075](https://www.ncbi.nlm.nih.gov/medgen/813075), summarising Yaghoobi et al. 2007, PMID 17367233).

The Disease Ontology / MGI definition reads: "A mutilating palmoplantar keratoderma with periorificial keratotic plaques that has_material_basis_in hemizygous mutation in the MBTPS2 gene on chromosome Xp22.12" ([MGI OMIM:300918](https://www.informatics.jax.org/disease/OMIM:300918)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0010486 (Olmsted syndrome, X-linked) | EBI OLS4 |
| OMIM (phenotype) | 300918 | MONDO xref |
| OMIM (gene *MBTPS2*) | 300294 | [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/215/gene/MBTPS2/) |
| Disease Ontology | DOID:0112012 | MGI, MONDO xref |
| UMLS / MedGen | C3806745 / 813075 | MONDO xref, MedGen |
| GARD | 0015273 | MONDO xref |
| Orphanet | ORPHA:659 ("Mutilating palmoplantar keratoderma with periorificial keratotic plaques") | Duchatelet & Hovnanian 2015, PMID 25886873 |
| ICD-10 / ICD-11 / MeSH | Not retrieved | — |

The Orphanet entry ORPHA:659 is the umbrella Olmsted syndrome entry. It covers MIM 614594 and 300918 (PMID 25886873), and MONDO lists no Orphanet cross-reference for MONDO:0010486.

**Synonyms**
- OLMSX
- X-linked Olmsted syndrome
- Olmsted syndrome, X-linked, X-linked recessive
- Palmoplantar keratoderma, mutilating, with periorificial keratotic places, X-linked
- X-linked mutilating palmoplantar keratoderma with periorificial keratotic plaques

These come from the MONDO exact synonyms (OLS4) and the MGI/DO entry.

**Source of the data.** All information comes from aggregated case reports of individual families. There are no registry or EHR-derived data.

**Nosology is contested.** Wang et al. found the recurrent *MBTPS2* c.671-9T>G variant in a patient with IFAP plus Olmsted-like keratoderma, and wrote that this "may challenge the existence of the X-linked form of Olmsted syndrome as an independent condition" (PMID 24313295). A 2020 commentary argues the same overlap ([PMC7292984](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7292984/)).

---

## 2. Etiology

**Causal factor.** OLMSX is caused by germline, hemizygous loss-of-function (hypomorphic) variants in *MBTPS2*. *MBTPS2* encodes site-2 protease (S2P), described as "a zinc metalloprotease essential for cholesterol homeostasis and endoplasmic reticulum stress response" (Duchatelet & Hovnanian 2015, PMID 25886873). The defining report is Haghighi et al., "A missense mutation in the MBTPS2 gene underlies the X-linked form of Olmsted syndrome," *J Invest Dermatol* 2013;133:571–3 (PMID 22931912). PubMed holds no abstract for this letter.

**Genetic risk factors**
- **p.Phe464Ser.** Reported in an Iranian family with 2 affected males, an uncle and his nephew (PMID 25886873, Table 1; Yaghoobi 2007, PMID 17367233). Review tables give the cDNA change as c.1391T>C and place it in transmembrane domain 7 (secondary citation, [PMC9293288](https://pmc.ncbi.nlm.nih.gov/articles/PMC9293288)).
- **c.671-9T>G (intronic, splice-affecting).** Found in a Chinese patient with IFAP plus Olmsted-like palmoplantar and periorificial keratoderma (PMID 24313295). The same variant had earlier been reported in IFAP without Olmsted features (PMID 25886873).
- **c.970+5G>A (NM_015884.3).** Found in a Chinese patient with IFAP plus painful palmoplantar keratoderma, periorificial keratotic plaques, nail dystrophy and pachyonychia. The authors describe the case as "complicated with X-linked IFAP syndrome and Olmsted syndrome" (Chen et al. 2023, PMID 36539961).
- **Inheritance pattern.** Male sex and maternal carrier status are the inheritance-related risk factors, consistent with X-linked recessive transmission.

**Environmental risk factors.** None are known. Mechanical stress at weight-bearing and gripping sites is linked to onset in Olmsted syndrome generally: onset is often "when the child starts to walk and grasp" (PMID 25886873). This is an inferred modifier, not a proven cause.

**Protective factors.** None identified, genetic or environmental.

**Gene–environment interactions.** None documented. One relevant observation in cells is that S2P-deficient mutant cells fail to grow in sterol-depleted media (Oeffner 2009, PMID 19361614). Whether systemic or dietary sterol supply affects the human phenotype has not been studied.

---

## 3. Phenotypes

The frequencies below are mostly qualitative because n is about 2–4 patients. Where a percentage is given, it refers to Olmsted syndrome as a whole, not OLMSX specifically.

| Phenotype | Suggested HPO term | Type | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Symmetrical, mutilating, transgredient palmoplantar keratoderma | HP:0000982 (Palmoplantar keratoderma) | Clinical sign | Infancy/early childhood; progressive | 2/2 in the index family (obligatory) | PMID 17367233; MedGen |
| Painful keratoderma | HP:0012531 (Pain) | Symptom | Chronic | ~50% of all Olmsted syndrome | PMID 25886873 |
| Periorificial keratotic plaques (perioral, perianal) | HP:0033707 (Perioral hyperkeratosis) | Clinical sign | Childhood | Present in the index cases | PMID 17367233 |
| Flexion deformities / constriction of digits (pseudoainhum) | HP:0030044 (Flexion contracture of digit); HP:0009775 (Amniotic constriction ring; "Pseudoainhum" is an exact synonym) | Physical | Progressive | Index family | PMID 17367233; MedGen |
| Autoamputation of digits | HP:0001218 (Autoamputation) | Physical | Late | "Inconsistently reported" in Olmsted syndrome | PMID 25886873 |
| Nail dystrophy | HP:0008404 (Nail dystrophy) | Sign | Childhood | Index family | PMID 17367233 |
| Oral leukokeratosis | HP:0002745 (Oral leukoplakia; "leukokeratosis" is a synonym) | Sign | Variable | Variable in the index family | PMID 17367233 |
| Diffuse alopecia | HP:0001596 (Alopecia) | Sign | Childhood | Reported | MedGen (OMIM summary) |
| Follicular keratosis | HP:0007502 (Follicular hyperkeratosis) | Sign | Childhood | Reported | MedGen |
| Hyperkeratotic linear streaks | HP:0000962 (Hyperkeratosis) | Sign | — | Reported | MedGen |
| Pruritus | HP:0000989 (Pruritus) | Symptom | Chronic | ~16% of all Olmsted syndrome | PMID 25886873 |
| Recurrent bacterial or candidal infections of keratotic areas | HP:0001581 (Recurrent skin infections) | Complication | Chronic | Olmsted syndrome generally | PMID 25886873 |
| Paronychia | HP:0001818 (Paronychia) | Complication | — | Olmsted syndrome generally | PMID 25886873 |
| Blepharitis, meibomian gland dysfunction, alopecia totalis, parakeratosis, acanthosis, subungual hyperkeratosis | MedGen HPO list (CUIs only shown) | Signs / histology | — | Listed | MedGen 813075 |
| IFAP-overlap features (photophobia, atrichia, ichthyosis follicularis) in splice-variant patients | HP:0000613 (Photophobia); HP:0500262 (Atrichia); HP:0008064 (Ichthyosis) | Sign | Neonatal | In *MBTPS2* overlap cases | PMIDs 24313295, 36539961 |
| Cutaneous squamous cell carcinoma (verrucous carcinoma) within keratoderma | HP:0006739 (Squamous cell carcinoma of the skin) | Complication | Adult | Rare, in Olmsted syndrome overall | PMID 25886873 |

**Quality of life.** No EQ-5D, SF-36 or DLQI data exist for OLMSX. Qualitatively, painful and mutilating palmoplantar keratoderma with flexion contractures limits walking and grasping (PMID 25886873). Corneal involvement in Olmsted syndrome is noted in reviews; blindness was mentioned only in an unverified summary and is not confirmed for OLMSX.

---

## 4. Genetic / Molecular Information

**Causal gene.**
- *MBTPS2* (HGNC:15455), "membrane bound transcription factor peptidase, site 2" (OLS/HGNC); OMIM gene 300294; Xp22.12.
- The protein, S2P, is a polytopic Golgi membrane zinc metalloprotease of 519 amino acids ([affinage gene summary](https://affinage.wi.mit.edu/gene/MBTPS2); [UniProt O43462](https://uniprot.org/uniprotkb/O43462/entry), seen in search snippet only).
- Its HEIGH zinc-binding motif lies inside a long hydrophobic segment (Zelenski 1999, PMID 10419520).

**Variants**

| Variant | Type | Phenotype | Classification | Origin |
|---|---|---|---|---|
| c.1391T>C, p.Phe464Ser | Missense (TM7) | OLMSX (index family) | Treated as pathogenic in the literature; ClinVar classification not retrieved | Germline, X-linked; uncle and nephew affected |
| c.671-9T>G | Intronic splice | IFAP ± Olmsted-like features (recurrent) | Reported as pathogenic for IFAP | Germline |
| c.970+5G>A | Intronic splice | IFAP + Olmsted features | Reported as pathogenic | Germline |

- **Population frequency.** gnomAD frequencies were not retrieved. These variants are expected to be absent or ultra-rare. For comparison, the related IFAP variant p.F475S was absent in 100 controls (Nemer 2017, PMID 28717930).
- **Functional consequence: partial loss of function (hypomorphic).** In IFAP, *MBTPS2* missense variants reduced SRE-reporter activation and growth in sterol-free medium. Oeffner et al. reported that "the degree of diminished activity correlated with clinical severity as noted in male patients" (PMID 19361614). In X-linked osteogenesis imperfecta, "mutant S2P has normal stability, but impaired functioning in regulated intramembrane proteolysis" of OASIS, ATF6 and SREBP (Lindert 2016, PMID 27380894). Complete loss is presumed lethal: in the mouse, hemizygous null males die as embryos (PMID 37797712).
- **Genotype–phenotype correlation.** Bornholdt et al. analysed 11 missense variants in 13 families. In males, variant position predicted whether the phenotype was IFAP ± BRESHECK, KFSD, or Olmsted syndrome: "Amino-acid exchanges near the active site are more detrimental to functionality of the enzyme…" (PMID 23316014). The abstract does not identify a specific Olmsted variant.
- **Allelic spectrum of *MBTPS2*.** The same gene underlies IFAP ± BRESHECK, keratosis follicularis spinulosa decalvans (KFSD), OLMSX and osteogenesis imperfecta type XIX (Caengprasath 2021 review, PMID 33743732).
- **Modifier genes.** None proven. *MBTPS2* appears to regulate *TRPV3*, the gene behind autosomal Olmsted syndrome: "a direct regulatory effect of MBTPS2 on TRPV3" (Nemer 2017, PMID 28717930). This offers a possible molecular link between the two forms.
- **Epigenetics.** No disease-specific data. Skewed X-inactivation in carrier females is relevant in principle but was not documented for OLMSX in retrieved sources.
- **Chromosomal abnormalities.** None reported.
- **Somatic vs germline.** Germline only. There are no COSMIC-relevant data.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes. Secondary bacterial and candidal infection of keratotic skin is a complication, not a cause (PMID 25886873). Friction and weight-bearing likely worsen the keratoderma; this is inferred, not demonstrated.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (D = demonstrated in cells, patients or animals; I = inferred)

1. A hemizygous hypomorphic *MBTPS2* variant (for example p.Phe464Ser in TM7) **results in** an S2P protein that is stable but has reduced intramembrane proteolytic activity. (D for other *MBTPS2* missense variants, PMIDs 19361614, 27380894; I for p.Phe464Ser, which has not been tested in retrieved sources.)
2. Reduced S2P activity **leads to** impaired regulated intramembrane proteolysis in the Golgi. Normally S1P cuts first and S2P then cleaves SREBP1/2, ATF6 and the CREB3-family factor OASIS/CREB3L1. (D: PMIDs 27380894, 11850408; Golgi sequence per UniProt summary.)
3. The pathway then branches:
   - **3a.** Less nuclear SREBP **leads to** reduced transcription of sterol-responsive genes and impaired cholesterol homeostasis. (D in cells: reduced SRE-reporter activity and sterol-dependent growth, PMID 19361614.)
   - **3b.** Less ATF6 activation **leads to** a blunted ER-stress (unfolded protein response) response. (D: PMID 27380894; for BRESHECK p.Val256Leu, failure to activate the ER stress response, Strong 2022, PMID 34655156.)
   - **3c.** Altered *MBTPS2*-dependent regulation of *TRPV3* is proposed, and mutant S2P increased cell death (Nemer 2017, PMID 28717930). (D in vitro; disease relevance I.)
4. In keratinocytes, abnormal lipid supply and unresolved ER stress are proposed to **lead to** keratinocyte hyperproliferation and abnormal cornification. MAPK/NF-κB signalling, downstream of EGFR, is suggested as the mediator; this is the rationale for erlotinib (Sadeghzadeh-Bazargan 2025, PMID 41362860, per search summary). (I.)
5. Hyperproliferation and hyperkeratosis at pressure and friction sites **result in** mutilating palmoplantar keratoderma, periorificial plaques, nail dystrophy and constriction bands. In hair follicles, the same defect **results in** follicular keratosis and alopecia. (I for the link to the gene.)
6. Thick, fissured keratotic skin **leads to** pain, secondary infection, contractures and pseudoainhum. Rarely, chronic keratoderma is associated with squamous cell carcinoma (PMID 25886873; association only).

The basis for an Olmsted rather than IFAP phenotype from the same gene is unresolved: "The mechanism by which MBTPS2 mutations lead to IFAP or OS is currently unclear" (PMID 25886873).

**Suggested GO terms**
- GO:0006508 (proteolysis)
- GO:0004222 (metalloendopeptidase activity)
- GO:0032933 (SREBP signaling pathway)
- GO:0042632 (cholesterol homeostasis)
- GO:0006695 (cholesterol biosynthetic process)
- GO:0036500 (ATF6-mediated unfolded protein response)
- GO:0034976 (response to endoplasmic reticulum stress)
- GO:0046890 (regulation of lipid biosynthetic process)
- GO:0030216 (keratinocyte differentiation)
- GO:0008544 (epidermis development)
- GO:0001942 (hair follicle development)

**Cell types (CL)**
- CL:0000312 (keratinocyte)
- CL:0002187 (basal cell of epidermis)
- CL:0002559 (hair follicle cell)
- CL:0000057 (fibroblast), the cell type used in patient-derived studies of *MBTPS2* osteogenesis imperfecta (PMID 34093655)

**Chemical entities.** CHEBI:16113 (cholesterol).

**Omics.** There are no OLMSX transcriptomic, proteomic or single-cell data. Omics profiling of S2P-mutant fibroblasts exists only for *MBTPS2* osteogenesis imperfecta (Lim 2021, PMID 34093655).

---

## 7. Anatomical Structures Affected

- **Primary organ: skin.** Sites are UBERON:0013777 (skin of palm of manus), UBERON:0013778 (skin of sole of pes), UBERON:0001833 (lip), UBERON:0000165 (mouth), UBERON:0012336 (perianal skin) and UBERON:0005928 (external naris).
- **Skin appendages.** UBERON:0001705 (nail), UBERON:0002073 (hair follicle), UBERON:0000403 (scalp).
- **Other.** In Olmsted syndrome generally, the eye can be affected, UBERON:0000964 (cornea), with blepharitis and meibomian dysfunction listed by MedGen. Digits are affected through contractures and constriction.
- **Tissue level.** Epidermis (stratified squamous epithelium), particularly UBERON:0002025 (stratum basale of epidermis), with keratinocytes as the target cells.
- **Subcellular.** GO:0000139 (Golgi membrane), where S2P acts, and GO:0005789 (endoplasmic reticulum membrane), where its substrates originate.
- **Lateralization.** Bilateral and symmetrical ("symmetrical palmoplantar keratoderma," PMID 17367233).

---

## 8. Temporal Development

- **Onset.** Olmsted syndrome "starts usually at birth, in neonatal period or in early childhood, when the child starts to walk and grasp" (PMID 25886873). Suggested terms: HP:0003577 (Congenital onset), HP:0003623 (Neonatal onset), HP:0003593 (Infantile onset). In the OLMSX family, one boy showed "early signs" while his relative had the full spectrum (PMID 17367233), consistent with onset in childhood followed by progression.
- **Course.** "Slow but progressive" and lifelong. No spontaneous remission has been reported. Lesions relapse after surgery (PMID 25886873).
- **Critical period.** Early childhood, when weight-bearing begins, is the period for preventing contractures. This is inferred.

---

## 9. Inheritance and Population

- **Inheritance.** X-linked recessive, HP:0001419 (X-linked recessive inheritance). Affected males are related through females (uncle–nephew; PMID 25886873; LOVD lists the condition as X-linked recessive). One commentary lists OMIM 300918 under X-linked dominant ([PMC7292984](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7292984/)), so sources are not fully consistent.
- **Penetrance and expressivity.** Penetrance appears complete in hemizygous males, but expressivity varies even within the family (full vs early signs; PMID 17367233). Female carrier phenotypes were not documented in the sources I retrieved.
- **Anticipation, germline mosaicism, consanguinity.** Not reported.
- **Prevalence.** Unknown. Olmsted syndrome of all causes is estimated at "less then 1/1000000," with about 73 cases reported up to 2014. Only 2 of these were *MBTPS2* OLMSX, and 63% of all cases were male (PMID 25886873).
- **Geography and founder effects.** The index family is Iranian; the overlap cases are Chinese (PMIDs 24313295, 36539961). There is no evidence of a founder effect.
- **Sex ratio.** Essentially males only.

---

## 10. Diagnostics

- **Clinical diagnosis.** Painful or mutilating palmoplantar keratoderma together with periorificial keratotic plaques; periorificial involvement separates Olmsted syndrome from other keratodermas (PMID 25886873). There are no formal diagnostic criteria.
- **Histopathology** is nonspecific: "epidermal hyperplasia, orthohyperkeratosis, focal parakeratosis, hypergranulosis, acanthosis, and inflammatory infiltration in upper dermis… of limited use" (PMID 25886873).
- **Laboratory.** Serum zinc helps exclude acrodermatitis enteropathica (PMID 25886873). There are no specific biomarkers.
- **Genetic testing.**
  - When differential diagnoses are hard to exclude, "genetic studies are essential to search for a TRPV3 or MBTPS2 mutation" (PMID 25886873).
  - Recommended approach: a palmoplantar keratoderma / ichthyosis panel or exome sequencing that includes *TRPV3*, *MBTPS2* and *PERP*. Intronic splice variants (c.671-9T>G, c.970+5G>A) need intron-flanking coverage, and RNA studies help confirm them. Long-read RNA-seq showed extensive transcript-isoform changes with a recurrent intronic *MBTPS2* variant in IFAP (Iwaki 2026, PMID 41980932).
  - GTR, as linked from MedGen, lists about 16 tests: sequence analysis (12), deletion/duplication analysis (12) and targeted variant analysis (4).
  - Genomics England PanelApp rates *MBTPS2* as Red (low evidence) on its palmoplantar keratoderma panel.
  - Karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not applicable.
- **Differential diagnosis** (PMID 25886873, Table 2):

  | Condition | Gene(s) | Inheritance |
  |---|---|---|
  | Vohwinkel syndrome | *GJB2*, *LOR* | AD |
  | Mal de Meleda | *SLURP1* | AR |
  | Papillon–Lefèvre syndrome | *CTSC* | AR |
  | Haim–Munk syndrome | *CTSC* | AR |
  | Clouston syndrome | *GJB6* | AD |
  | Pachyonychia congenita | *KRT6A/6B/16/17* | AD |
  | Tyrosinemia type II | *TAT* | AR |
  | Acrodermatitis enteropathica | *SLC39A4* | AR |

  Also distinguish autosomal Olmsted syndrome (*TRPV3*), and the allelic disorders IFAP/BRESHECK and KFSD (*MBTPS2*), which present with photophobia, atrichia and follicular ichthyosis.
- **Screening.** No newborn screening. Carrier testing of mothers and female relatives once the familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival.** No mortality data. A reviewer summary said "No reduced life expectancy has been reported" for Olmsted syndrome; this was not verified verbatim.
- **Morbidity.** Chronic pain, limited walking and hand function, contractures, pseudoainhum, recurrent infection, and rare squamous cell carcinoma (verrucous carcinoma, epithelioma cuniculatum) or melanoma at keratotic sites (PMID 25886873).
- **Recovery.** No spontaneous recovery. Partial improvement with treatment (Section 12).
- **Prognostic factors.** By analogy with IFAP, residual S2P activity and variant position may predict severity (PMIDs 19361614, 23316014). This has not been shown for OLMSX itself.

---

## 12. Treatment

"There is currently no specific nor satisfactory treatment for OS. Skin lesions are usually refractory to therapy" (PMID 25886873).

| Intervention | Suggested NCIT / CHEBI term | Evidence and outcome |
|---|---|---|
| Emollients (petrolatum), keratolytics (urea, salicylic acid), topical retinoids, corticosteroids, wet dressings | NCIT:C176632 (Emollient Excipient); CHEBI:16199 (urea); CHEBI:16914 (salicylic acid) | "Poor to moderate improvement" in Olmsted syndrome overall (PMID 25886873) |
| Systemic retinoids (acitretin, etretinate) | NCIT:C985 (Acitretin); NCIT:C68299 (Retinoid); CHEBI:50172 (acitretin) | Partial, transient benefit (PMID 25886873) |
| **Erlotinib (EGFR inhibitor)** | NCIT:C65530 (Erlotinib); CHEBI:114785 (erlotinib) | See below |
| Surgical excision with skin grafting | NCIT:C15232 (Excision); NCIT:C12842 (Skin Graft) | Used in a few Olmsted syndrome patients; lesions recurred (review summary, PMID 25886873) |
| Analgesics and neuropathic-pain agents; treating secondary infection | — | Supportive care (PMID 25886873) |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Recommended for carrier identification |

**Erlotinib evidence**
- **OLMSX.** In the first reported *MBTPS2*-related Olmsted syndrome case treated with erlotinib, scalp, hand and trunk plaques improved markedly by 3 months and generalized scaling was greatly reduced (Sadeghzadeh-Bazargan et al., *JAAD Case Rep* 2025;67:81–84, PMID 41362860, PMC12682031). I could not retrieve the full text, so the patient's variant, dose and adverse events are not reported here.
- **TRPV3 Olmsted syndrome (for comparison).** In 3 patients, hyperkeratosis and pain "disappeared" within 3 months, sustained over 12 months (Greco 2020, PMID 31895432). A 2025 case series covers efficacy and safety (PMID 40615090).

**No other therapies or trials.** No gene, RNA, cell or immunotherapy. No ClinicalTrials.gov trials were identified for OLMSX; the registry was not directly queried. No pharmacogenomic data.

---

## 13. Prevention

- **Primary prevention.** Not possible apart from reproductive options. These include genetic counselling for X-linked recessive inheritance: a carrier mother has a 50% risk per son of an affected male and a 50% risk per daughter of a carrier daughter (standard X-linked recessive risk). Prenatal or preimplantation testing is possible for a known familial variant; no OLMSX-specific guideline was found.
- **Secondary prevention.** Early molecular diagnosis in symptomatic boys. Cascade carrier testing of female relatives.
- **Tertiary prevention.** Pressure offloading and physiotherapy to limit contractures (inferred). Prompt treatment of infections. Surveillance of chronic keratotic sites for squamous cell carcinoma (supported by reported cases, PMID 25886873).
- **Vaccines, public health measures, prophylaxis.** Not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring Olmsted-like disease is documented in animals.
- **Horse (Equus caballus).** An intronic *MBTPS2* splicing variant causes "brindle" coat texture (Murgiano 2016, PMID 27449517). This is a hair-phenotype allele of the orthologous gene, not keratoderma. The NCBITaxon ID was not looked up.
- **Orthologues.** Zebrafish *mbtps2* (formerly *s2p*; [ZFIN ZDB-GENE-030131-6598](https://zfin.org/ZDB-GENE-030131-6598)) in NCBITaxon:7955 (Danio rerio). Mouse *Mbtps2* in NCBITaxon:10090 (Mus musculus).
- **Conservation.** S2P-family intramembrane metalloproteases are ancient and found across all domains of life (Kinch 2006, PMID 16322567). Crystal structures exist only for an archaeal homolog (PMID 18063795).
- **Zoonotic potential.** None.

---

## 15. Model Organisms

- **Mouse** (NCBITaxon:10090):
  - *Mbtps2* N455S knock-in and knockout alleles exist. Hemizygous males die as embryos, so heterozygous females were studied. These showed early osteoarthritis-like changes: thinner subchondral bone, an altered osteocyte network and thicker articular cartilage (Danyukova 2023, PMID 37797712).
  - **No skin, Olmsted or keratoderma phenotype has been reported.** MGI lists 0 models for OMIM:300918.
- **Chinese hamster cells** (NCBITaxon:10029). S2P was originally characterised in hamster cells (UniProt O54862; topology in PMID 10419520). Patient variants have been tested in sterol-dependent growth and SRE-reporter assays (PMID 19361614).
- **Patient fibroblasts and iPSCs.** Only for *MBTPS2* osteogenesis imperfecta: iPSC lines MDCUi001-A/B (PMID 31326747), omics on fibroblasts (PMID 34093655), and iPSC bone modelling (PMID 42601949). No keratinocyte or organoid model of OLMSX exists.
- **Zebrafish.** The *mbtps2* gene is annotated, but no disease model is listed in ZFIN.
- **Limitation.** Embryonic lethality of null males and the absence of any skin phenotype mean

The report above was cut off partway through Section 15 (Model Organisms), so its closing paragraph on model limitations and the final summary are missing. Everything before that point stands as written, including the cited findings and ontology terms in Sections 1–14 and the model-organism entries already listed.

The main gaps in the report itself are:
- **Few patients:** only one family with a gene-confirmed *MBTPS2* variant has been described, an Iranian uncle and nephew with p.Phe464Ser. A few other patients have IFAP syndrome with Olmsted-like features.
- **Erlotinib case not fully read:** I could only see a search summary of the 2025 report of an *MBTPS2* patient treated with erlotinib (PMID 41362860). The patient's variant, the dose and any side effects are not in this report.
- **Sources I couldn't reach:** OMIM, Orphanet, UniProt, ClinVar, gnomAD, KEGG, LOVD and PMC full texts were blocked or not retrieved. As a result there are no ICD-10/ICD-11 or MeSH codes, no ClinVar classifications and no population allele frequencies.
- **Not settled whether it's a separate disease:** several authors question whether X-linked Olmsted syndrome is distinct from IFAP syndrome caused by the same gene (PMID 24313295).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 29 |
| On topic | 21 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:25886873`: "epidermal hyperplasia, orthohyperkeratosis, focal parakeratosis, hypergranulosis, acanthosis, and inflammatory infiltration in upper dermis… of limited use"
  - closest text in source: "Unfortunately, the histopathology of skin sections shows epidermal hyperplasia, orthohyperkeratosis, focal parakeratosis, hypergranulosis, acanthosis, and inflammatory infiltration in upper dermis, which are unspecific and of limited use to orientate the diagnosis"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:18063795` (1 mention) - Structure of a site-2 protease family intramembrane metalloprotease.
  - shared terms: s2p, family

Weighed against this report's own most characteristic terms: `olmsted`, `syndrome`, `mbtps2`, `variant`, `gene`, `keratoderma`, `patient`, `ifap`, `olmsx`, `x-linked`, `s2p`, `cell`, `phenotype`, `feature`, `family`, `keratotic`, `palmoplantar`, `mutation`, `male`, `recurrent`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 51 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002745` (1 mention) - the report calls it "Oral leukoplakia; "leukokeratosis" is a synonym"; HP calls it **Oral leukoplakia**, and lists "Oral leukokeratosis" among its other names
- `NCBITaxon:10029` (1 mention) - the report calls it "Chinese hamster cells"; NCBITaxon calls it **Cricetulus griseus**, and lists "Chinese hamsters" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "Mus musculus", "Mouse"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:300918` (5 mentions)
- `DOID:0112012` (1 mention), reported as "Disease Ontology"
- `ORPHA:659` (2 mentions), reported as "Mutilating palmoplantar keratoderma with periorificial keratotic plaques"

66 of 70 terms resolved to a current term; the rest could not be looked up either way.