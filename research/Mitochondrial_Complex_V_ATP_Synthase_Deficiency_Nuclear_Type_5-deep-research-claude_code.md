---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T03:08:40.374319'
end_time: '2026-12-31T03:14:05.750211'
duration_seconds: 325.38
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5
  mondo_id: MONDO:0020858
  category: Mendelian
  causal_genes: ATP5F1D
  omim_id: OMIM:618120
  synonyms: MC5DN5; Mitochondrial Complex 5 (ATP Synthase) Deficiency, ATP5F1D Type;
    mitochondrial complex v (atp synthase) deficiency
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
  web_search_requests: 10
  num_turns: 16
  total_cost_usd: 1.0267676749999999
  session_id: 839779e4-e0a6-4b25-9429-1f13e4c1614a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 104
  retrieval_calls: 102
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 8
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 49
  labels_variant: 2
  not_configured: 3
  not_configured_terms:
  - DOID:0070463
  - ORPHA:254913
  - MGI:1913293
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5
- **MONDO ID:** MONDO:0020858 (if available)
- **Causal gene(s):** ATP5F1D
- **OMIM:** OMIM:618120
- **Synonyms:** MC5DN5; Mitochondrial Complex 5 (ATP Synthase) Deficiency, ATP5F1D Type; mitochondrial complex v (atp synthase) deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5** covering all of the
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

I'm verifying ontology IDs and checking for any additional ATP5F1D cases or reviews.

# Mitochondrial complex V (ATP synthase) deficiency, nuclear type 5 (MC5DN5; ATP5F1D-related): research report

**How I scoped this report:** It covers the disease defined by MONDO:0020858 (mitochondrial complex V (ATP synthase) deficiency, nuclear type 5) and OMIM 618120. The causal gene is **ATP5F1D** (HGNC:837, formerly *ATP5D*), which encodes the δ subunit of the F1 part of mitochondrial ATP synthase. Other nuclear types of complex V deficiency, caused by *TMEM70*, *ATP5F1E*, *ATP5F1A*, *ATPAF2* and other genes, appear only as differential diagnoses.

**How much evidence exists:** The disease is defined by one primary paper: Oláhová et al., *Am J Hum Genet* 2018;102(3):494–504, PMID 29478781, PMC6117612. It describes two unrelated patients. My searches found no additional ATP5F1D patients reported between 2019 and 2026. Most quantitative or ontology-related fields therefore rest on n = 2.

**Tool limits:** My direct PubMed and database API calls were blocked in this session. Content comes from web searches, a full-text read of PMC6117612 through a fetch agent, and EBI OLS4 / HGNC REST lookups for ontology IDs. The paper's supplementary data (Figures S1–S9, Tables S1–S3) could not be accessed. The publisher's quoting limits mean abstract quotes below are short verbatim fragments.

---

## 1. Disease information

**Overview.** MC5DN5 is an autosomal recessive mitochondrial disease of oxidative phosphorylation (OXPHOS). Biallelic missense variants in *ATP5F1D* impair assembly of the F1FO ATP synthase, also called complex V. The result is episodic metabolic decompensation: lethargy, metabolic or lactic acidosis, hyperammonemia, hypoglycemia, and 3‑methylglutaconic aciduria. Some patients also have rhabdomyolysis, transient cardiomyopathy or acute encephalopathy.

The authors conclude that the variants are pathogenic, "leading to a Mendelian mitochondrial disease featuring episodic metabolic decompensation" (PMID 29478781; https://pubmed.ncbi.nlm.nih.gov/29478781/).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0020858 (mitochondrial complex V (ATP synthase) deficiency, nuclear type 5) | OLS4 lookup |
| Parent MONDO | MONDO:0014471 (mitochondrial proton-transporting ATP synthase complex deficiency) | OLS4 |
| OMIM | 618120 (phenotype); 603150 (gene) | MedGen https://ncbi.nlm.nih.gov/medgen/C4748269; Genomics England PanelApp https://panelapp.genomicsengland.co.uk/panels/538/gene/ATP5D/ |
| MedGen / UMLS CUI | C4748269 | https://ncbi.nlm.nih.gov/medgen/C4748269 |
| Disease Ontology | DOID:0070463 | https://disease-ontology.org/term/DOID:0070463 |
| Orphanet | No ATP5F1D-specific ORPHA code found. The umbrella entry "mitochondrial proton-transporting ATP synthase complex deficiency" (isolated ATP synthase deficiency) is ORPHA:254913 | NORD/MONDO page https://rarediseases.org/mondo-disease/mitochondrial-proton-transporting-atp-synthase-complex-deficiency/ |
| KEGG Disease | H01369 (ATP synthase deficiency, umbrella entry) | https://www.kegg.jp/entry/H01369 |
| LOVD | Disease #06429 | https://databases.lovd.nl/shared/diseases/06429 |
| ICD-10 / ICD-11 / MeSH | No disease-specific code retrieved. Mitochondrial diseases generally fall under broad "mitochondrial metabolism disorder" codes, but I did not verify a specific code in this session | — |

**Synonyms:** MC5DN5; Mitochondrial complex 5 (ATP synthase) deficiency, nuclear type 5; Mitochondrial complex V (ATP synthase) deficiency, ATP5F1D type (MedGen/GTR: https://ncbi.nlm.nih.gov/medgen/C4748269).

**Type of evidence:** All knowledge comes from individual patient case reports (two probands). No registry or EHR-based aggregate data exist.

---

## 2. Etiology

- **Cause:** The disease is monogenic. It is caused by biallelic (homozygous) germline missense variants in *ATP5F1D* on 19p13.3. Both reported families were consanguineous (first-cousin parents) (PMC6117612).
- **Genetic risk factors:** Two known pathogenic alleles, c.245C>T (p.Pro82Leu) and c.317T>G (p.Val106Gly) on NM_001687.4. Consanguinity is the main family-level risk factor. No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental triggers of decompensation (not causes):** In both patients, febrile or intercurrent illness and catabolic stress set off crises.
  - Patient 2's encephalopathic crisis followed 24 hours of coryza and fever.
  - Patient 2 also had lethargy and vomiting with febrile illnesses, which improved with oral dextrose fluids.
  - Patient 1's recurrent episodes responded to intravenous dextrose (PMC6117612).
- **Protective factors:** None established. Avoiding fasting and giving carbohydrate (dextrose) early during illness appeared to abort or reverse episodes. This is clinical observation in two patients, not a tested intervention.
- **Gene–environment interaction:** The interaction is inferred rather than demonstrated. Illness or fasting raises energy demand on a system that already has residual complex V activity of about 5–16% of control, which tips patients into decompensation. CTD lists no specific interactions for this disease.

---

## 3. Phenotypes

All frequencies are out of the 2 reported patients (P1 = female, onset day 2; P2 = male, onset 4 years 10 months). Source for every row: PMID 29478781 / PMC6117612.

| Phenotype | Suggested HPO term | Frequency | Onset / course / details |
|---|---|---|---|
| Episodic lethargy, decompensation | HP:0001254 (Lethargy) | 2/2 | Episodic, triggered by illness |
| Metabolic acidosis | HP:0001942 (Metabolic acidosis); HP:0004911 (Episodic metabolic acidosis) | 2/2 | P1: severe anion-gap acidosis on day 2 |
| Lactic acidosis | HP:0003128 (Lactic acidosis) | 2/2 | P1: lactate 34 mmol/L at presentation; P2: 5.3 mmol/L, normalized within hours |
| Hyperammonemia | HP:0001987 (Hyperammonemia) | 2/2 | P1: 359 µmol/L (neonatal); P2: peak 262 µmol/L. Did not recur in P1 after the newborn period |
| 3-Methylglutaconic aciduria | HP:0003535 (3-Methylglutaconic aciduria) | 2/2 | Persistent between episodes (P1); persistently mildly raised 3-MGA and 3-methylglutaric acid (P2) |
| Hypoglycemia | HP:0001943 (Hypoglycemia) | 1/2 | P1: glucose 28 mg/dL neonatally |
| Ketoacidosis | HP:0001993 (Ketoacidosis) | 1/2 | P2 |
| Rhabdomyolysis / raised CK | HP:0003201 (Rhabdomyolysis); HP:0003236 (Elevated circulating creatine kinase activity; nearest OLS label) | 1/2 | P1: at least 9 episodes with CK >500 U/L, peak 1,109 U/L |
| Dilated cardiomyopathy | HP:0001644 (Dilated cardiomyopathy) | 1/2 | P1: ages 1–4, resting systolic function later normalized (transient). P2: ECG and echo normal |
| Acute encephalopathy | HP:0001298 (Encephalopathy) | 1/2 | P2: needed ventilation for 2 days, then fully returned to baseline |
| Cerebral edema | HP:0002181 (Cerebral edema) | 1/2 | P2: diffuse cortical, white matter, thalamic and brainstem swelling; resolved on MRI at 1 year |
| Seizure | HP:0001250 (Seizure) | 1/2 | P2: brief tonic-clonic seizure during the crisis |
| Exercise intolerance | HP:0003546 (Exercise intolerance) | 2/2 | P1: improved stamina on supplements. P2: tires easily, uses a wheelchair for long distances |
| Proximal muscle weakness | HP:0003701 (Proximal muscle weakness) | 1/2 | P1 at age 9: proximal 4/5 |
| Ankle flexion contracture | HP:0006466 (Ankle flexion contracture) | 1/2 | P1 |
| Hyporeflexia | HP:0001265 (Hyporeflexia) | 1/2 | P1: reflexes 1+ |
| Developmental delay | HP:0001263 (Global developmental delay) | 1/2 | P1: mild |
| Speech delay | HP:0000750 (Delayed speech and language development) | 1/2 | P2. Full-scale IQ 81 at age 6, with poor attention |
| Short stature | HP:0004322 (Short stature) | 1/2 | P1 |
| Hypotonia | HP:0001252 (Hypotonia) | 1/2 | P2: mild, at first presentation, later resolved |
| Vomiting | HP:0002013 (Vomiting) | 1/2 | P2: with febrile illnesses |
| Pes planus | HP:0001763 (Pes planus) | 1/2 | P2, with pes adductus and gait dyspraxia |
| Amblyopia | HP:0000646 (Amblyopia) | 1/2 | P2: intermittent squint |

**Other features:** P1 had a prominent macular reflex. Muscle histology and complex I–IV activities were normal in both patients.

**Inheritance and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0003623 (Neonatal onset), for P1; HP:0011463 (Childhood onset), for P2.

**Quality of life:** No formal measures (EQ‑5D, SF‑36) have been reported. Qualitatively:
- Recurrent hospitalizations (P1).
- Limited exercise tolerance, with wheelchair use for distance (P2).
- Attention and learning difficulties (P2).
- Both children attended school (P2 in regular school) (PMC6117612).

---

## 4. Genetic and molecular information

**Gene**

| Field | Value |
|---|---|
| Symbol | ATP5F1D: HGNC:837 (ATP synthase F1 subunit delta) |
| Previous symbol | ATP5D |
| Location | 19p13.3 (GRCh38 approximately chr19:1,241,750–1,244,825) |
| Entrez Gene | 513 |
| OMIM gene | 603150 |
| UniProt | P30049 |
| Transcript | NM_001687.4 / NP_001687.1 |
| Protein structure | 4 exons; a 146-amino-acid mature protein after a 22-amino-acid mitochondrial presequence |
| Role | Part of the F1 central stalk (γδε), which couples rotation of the FO c-ring to catalysis |

Sources: HGNC REST; PMC6117612; PMC9474623.

**Pathogenic variants**

| Variant | Type | Zygosity / patient | gnomAD | Classification |
|---|---|---|---|---|
| c.245C>T, p.Pro82Leu | Missense | Homozygous, P1 (Mexican-American, consanguineous) | 1 of 142,292 alleles (1 of 23,192 Latino) | Pathogenic per authors; UniProt VAR_081452 labelled "LP/P" (https://web.expasy.org/variant_pages/VAR_081452.html). ClinVar SCV000453296 / SCV000680464 cited in the paper |
| c.317T>G, p.Val106Gly (exon 3) | Missense | Homozygous, P2 (UK Asian, consanguineous) | Absent | Pathogenic per authors |

Sources: PMC6117612. Both residues are conserved down to *Drosophila*, and SWISS‑MODEL predicts structural disruption for each.

GeneBe reports ClinVar gene-level counts of 2 pathogenic and 6 likely pathogenic missense entries, a LoF o/e of 0.48, and a highest pathogenic-variant allele frequency of about 2.15×10⁻⁶ (https://genebe.net/gene/hg38/ATP5F1D). I did not independently confirm these counts in ClinVar.

**Variant origin and functional consequence**
- Both variants are germline. Biparental inheritance was confirmed by Sanger sequencing.
- No splicing or transcript-abundance change was seen for p.Pro82Leu.
- Functionally the variants are hypomorphic, partial loss of function. The δ protein is present at normal steady-state levels, but complex V assembly fails. The authors' explanation is "an inability of ATP5F1D to bind other F1 subunits correctly" (PMC6117612).
- There is no evidence of gain of function or a dominant-negative effect. Heterozygous parents were healthy.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported. mtDNA in P1 showed no rearrangements or point mutations and had normal copy number.

---

## 5. Environmental information

- **Environmental factors:** None cause the disease. Intercurrent febrile infections, for example an upper respiratory infection (coryza and fever in P2), trigger decompensation (PMC6117612).
- **Lifestyle factors:** Fasting or poor intake. P2 was a fussy eater who relied mainly on formula. Exertion may worsen exercise intolerance; this is inferred.
- **Infectious agents:** No specific pathogen is involved. Any febrile illness acts as a nonspecific trigger.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Initiating lesion:** Biallelic missense variants in *ATP5F1D* (p.Pro82Leu or p.Val106Gly) change residues in the δ subunit of the F1 central stalk. Modelling predicts structural change (PMC6117612; computational evidence).
2. The altered δ subunit **leads to** defective interaction with the other F1 subunits. δ protein levels are normal, but ATP5F1A (α), ATP5F1B (β) and ATP5PO (OSCP) are reduced. This was shown by immunoblot and immunofluorescence in patient fibroblasts and P2's muscle (human in vitro / ex vivo evidence).
3. This **results in** impaired assembly of holo-complex V. BN‑PAGE shows loss of assembled complex V while complexes I–IV are relatively spared. Complex V activity in fibroblasts was 5% of control (P1) and 16% (P2) (Table 1, PMC6117612).
4. **Branch A (structural):** Loss of ATP synthase dimers and oligomers **leads to** a dramatic reduction in mitochondrial cristae, shown in P1 fibroblasts and P1 iPSC-derived cardiomyocytes, which also had smaller mitochondria (p<0.001). The causal link from loss of dimers to loss of cristae is inferred from complex V biology and is not directly measured here.
5. **Branch B (bioenergetic):** Reduced ATP synthesis capacity **results in** impaired maximal respiration under a fatty-acid (palmitate) load in iPSC-derived cardiomyocytes. It is also inferred to **result in** a low energy charge, a high NADH/NAD⁺ ratio and a shift to glycolysis.
6. The bioenergetic deficit **leads to** the metabolic signature:
   - lactic acidosis (pyruvate shunted to lactate);
   - accumulation of TCA intermediates (malic, fumaric and citric acid in P1 plasma and urine);
   - raised long-chain acylcarnitines (C12:1, C14:1, C16), which suggest impaired fatty-acid oxidation;
   - altered sphingolipids (lower ceramides; higher sphingomyelin, lactosylceramide and GM3).

   These are human metabolomic and lipidomic data from one patient. Similar acylcarnitine changes were seen in flies with partial ATPsynδ knockdown.
7. Impaired fatty-acid oxidation and energy failure are **proposed to lead to** hypoglycemia during catabolic stress. The authors present this as exploratory.
8. Hyperammonemia and 3‑methylglutaconic aciduria are **downstream consequences** shared with other complex V defects (TMEM70, ATP5F1E, ATPAF2). Their exact mechanism is not established and is inferred to come from mitochondrial energy failure in liver (urea cycle) and altered mitochondrial membranes or acetyl-CoA flux.
9. **Tissue level:** Energy failure under stress such as fever or fasting **results in**:
   - brain: encephalopathy, cytotoxic or vasogenic cerebral edema, seizure (P2);
   - skeletal muscle: rhabdomyolysis, weakness, exercise intolerance (P1);
   - heart: transient dilated cardiomyopathy (P1).
10. Between crises, residual activity supports near-normal function. The course is episodic, with partial or full recovery after each crisis.

### Checklist detail

- **Pathways:** oxidative phosphorylation; KEGG/Reactome "respiratory electron transport, ATP synthesis by chemiosmotic coupling." GO terms:
  - GO:0006119 (oxidative phosphorylation)
  - GO:0042776 (proton motive force-driven mitochondrial ATP synthesis)
  - GO:0033615 (mitochondrial proton-transporting ATP synthase complex assembly)
  - GO:0042407 (cristae formation)
- **Protein dysfunction:** misassembly, with a partial loss of function of the complex as a whole. The yeast δ subunit is required for mechanical coupling of the c-ring to γ. Assembly without δ produces an FO-mediated proton leak, i.e. uncoupling (yeast; https://pmc.ncbi.nlm.nih.gov/articles/PMC263764).
- **Cellular components:**
  - GO:0045259 (proton-transporting ATP synthase complex)
  - GO:0005743 (mitochondrial inner membrane)
  - GO:0030061 (mitochondrial crista)
- **Cell types:**
  - CL:0000057 (fibroblast): diagnostic tissue
  - CL:0000746 (cardiac muscle cell): iPSC-cardiomyocyte cristae and respiration defect
  - CL:0008002 (skeletal muscle fiber): assembly defect in P2 muscle
  - CL:0000540 (neuron): encephalopathy (inferred)
  - CL:0000182 (hepatocyte): hyperammonemia (inferred)
- **Immune involvement:** none, apart from infection acting as a trigger.
- **Molecular profiling:** plasma metabolomics and lipidomics in P1, compared with 136 controls (Tables S1–S2), plus fly lipidomics in which cardiolipin changes were seen only in flies (PMC6117612).
- **Not reported for this disease:** transcriptomic, proteomic (beyond immunoblots), single-cell, spatial or CRISPR-screen data.

---

## 7. Anatomical structures affected

- **Organ level**
  - Primary: UBERON:0000955 (brain); UBERON:0001134 (skeletal muscle tissue); UBERON:0000948 (heart).
  - Inferred metabolic site: UBERON:0002107 (liver), for hyperammonemia and hypoglycemia.
  - Systems: nervous, muscular, cardiovascular, metabolic.
- **Tissue and cells:** see the CL terms in section 6. UBERON:0002097 (skin of body) is the source of fibroblasts used for diagnosis.
- **Subcellular:** mitochondrial inner membrane and cristae; the ATP synthase complex (GO terms above).
- **Localization and laterality:** P2's brain changes were bilateral and diffuse, mainly cortical and temporal, with cerebellar hemisphere, thalamus, midbrain, pons, corpus callosum and basal ganglia involved. Periventricular white matter was spared (PMC6117612). The systemic features are bilateral and symmetric.

---

## 8. Temporal development

- **Onset:** neonatal (day 2) in P1 and early childhood (4 years 10 months) in P2. Onset is acute, typically during illness (PMC6117612).
- **Course:** episodic or relapsing. P1 had at least 9 decompensations, and there was chronic mild myopathy by age 9.
  - Recovery between episodes was good: P2's MRI changes resolved, and P1's cardiomyopathy normalized.
  - 3‑MGA aciduria persists between episodes.
  - Severe hyperammonemia did not recur in P1 after the neonatal period.
- **Duration:** presumed lifelong. Follow-up reached about 9 years (P1) and early school age (P2).
- **Critical periods:** the neonatal period, and intercurrent febrile illnesses throughout childhood. Prompt treatment of hyperammonemic crises is considered vital in the related TMEM70 disease (cited in PMC6117612). By extension, the same is presumed to apply here.
- **Staging:** no formal staging exists.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007). LOVD: https://databases.lovd.nl/shared/diseases/06429. Orphanet umbrella entry ORPHA:254913.
- **Prevalence and incidence:** unknown; 2 patients reported worldwide. No incidence data exist.
- **Penetrance and expressivity:**
  - Penetrance appears complete in homozygotes, but n = 2.
  - Expressivity is variable: neonatal multi-system crises with myopathy and cardiomyopathy (P1) versus a single childhood encephalopathic crisis (P2).
  - Fly data suggest V106G is functionally more severe than P82L, even though P2's onset was later.
- **Not reported:** anticipation, germline mosaicism, founder effects.
- **Consanguinity:** present in both families (first cousins).
- **Ancestry:** Mexican-American (P1) and UK Asian (P2).
- **Carrier frequency:** very low. p.Pro82Leu has 1 heterozygote in gnomAD (Latino); p.Val106Gly is absent.
- **Sex ratio:** 1 female : 1 male, which is uninformative.

---

## 10. Diagnostics

**Biochemical work-up during a crisis (PMC6117612)**
- Blood gas and anion gap.
- Plasma lactate and pyruvate; ammonia; glucose; CK.
- Urine organic acids, looking for 3‑methylglutaconic, lactic, fumaric and malic acid.
- Plasma acylcarnitines, which showed nonspecific short-, medium- and long-chain elevations.

**Biomarkers:** 3‑MGA aciduria together with hyperammonemia and lactic acidosis is a pointer to complex V deficiency. Relevant chemicals:
- CHEBI:144330 (3-methylglutaconic acid)
- CHEBI:16134 (ammonia)
- CHEBI:24996 (lactate)
- CHEBI:17634 (D-glucose)

**Enzymology**
- Routine muscle spectrophotometry of complexes I–IV is **normal**, and complex V is often not tested. P1's initial fibroblast and muscle studies missed the defect.
- Specific complex V (oligomycin-sensitive ATPase) assay in fibroblasts: 5–16% of control in these patients.
- BN‑PAGE with in-gel activity and immunoblotting for α, β and OSCP subunits shows the assembly defect.
- Electron microscopy shows loss of cristae.

**Imaging and other tests**
- Brain MRI/MRS was normal in P1 as a neonate. In P2 it showed transient diffuse edema.
- Echocardiography to look for cardiomyopathy.
- No EMG or EEG specifics were reported.

**Genetic testing**
- Both diagnoses came from exome sequencing: P1 through research reanalysis of a proband-only clinical exome, P2 through trio exome sequencing (PMC6117612).
- *ATP5F1D* (as ATP5D) is rated **green** in Genomics England PanelApp's mitochondrial complex V deficiency panel (https://panelapp.genomicsengland.co.uk/panels/538/gene/ATP5D/) and appears in its "possible mitochondrial disorder – nuclear genes" panel (539).
- Recommended approach: exome or genome sequencing, or a nuclear mitochondrial gene panel that includes *ATP5F1D*.
- mtDNA testing to exclude *MT-ATP6*/*MT-ATP8*.
- CMA, karyotype, FISH and repeat-expansion testing are not relevant.

**Differential diagnosis**
- Other complex V deficiencies:
  - *TMEM70*: the most common nuclear cause; neonatal encephalocardiomyopathy, hyperammonemia, 3‑MGA.
  - *ATP5F1E*, *ATPAF2*, *ATP5F1A*.
  - *MT-ATP6*: NARP, Leigh syndrome, MILS.
  - *MT-ATP8*.
- Other 3‑MGA-uria disorders.
- Urea cycle disorders and organic acidurias, as causes of hyperammonemia.
- Fatty-acid oxidation defects, as causes of hypoglycemia, rhabdomyolysis and acylcarnitine changes.

Sources: PMC6117612; review PMID 39016153 (https://pubmed.ncbi.nlm.nih.gov/39016153/), which identifies *MT-ATP6* and *TMEM70* as the most common mtDNA and nuclear causes of isolated ATP synthase defects.

**Screening:** no newborn screening exists. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** both patients were alive at last report (about age 9 and early school age). No mortality data exist, and life expectancy is unknown (PMC6117612).
- **Morbidity:** recurrent metabolic crises; rhabdomyolysis; transient dilated cardiomyopathy; chronic mild proximal myopathy with contractures; exercise intolerance; mild developmental, cognitive and attention impairment.
- **Recovery:** acute crises were reversible with treatment. Cardiomyopathy and brain edema resolved.
- **Prognostic factors:** unknown. The authors note that early management of hyperammonemic crises is vital for prognosis in TMEM70 disease. Residual complex V activity (5% vs 16%) did not clearly track with severity in two patients.
- **Quality of life measures:** none reported.

---

## 12. Treatment

There is no disease-specific or approved therapy. Management is supportive and follows general approaches for mitochondrial or energy-metabolism crises. Everything below is observed in the two case reports (PMC6117612); nothing comes from trials.

| Intervention | Use in patients | NCIT term |
|---|---|---|
| IV fluids with dextrose (anti-catabolic) | Both, during crises; episodes responded. Oral dextrose for milder illness (P2) | NCIT:C29107 (IV Fluid); dextrose: no exact NCIT label found (nearest NCIT:C61716, Anhydrous Dextrose) |
| IV lipid | P1, neonatal crisis | — |
| Sodium benzoate 250 mg/kg/day (ammonia scavenger) | P2 | NCIT:C66541 (Sodium Benzoate); CHEBI:113455 (sodium benzoate) |
| IV carnitine 100 mg/kg/day | P2 | NCIT:C26657 (Levocarnitine); CHEBI:17126 (carnitine) |
| Mitochondrial supplements: alpha-lipoic acid, ubiquinone, riboflavin, thiamine, biotin, pantothenic acid, ascorbic acid | P1 long term; "subjective improvement in stamina" (no objective data) | NCIT:C1505 (Dietary Supplement); NCIT:C916 (Coenzyme Q10); NCIT:C808 (Riboflavin); NCIT:C874 (Thiamine). CHEBI:46245 (coenzyme Q10); CHEBI:17015 (riboflavin); CHEBI:15956 (biotin); CHEBI:16494 (lipoic acid) |
| Anticonvulsant (phenobarbital) | P2, for an acute seizure | — |
| Ventilatory support | P2, 2 days | — |
| Speech therapy | P2, for speech delay | Nearest NCIT:C159273 (Speech Language Therapy) |
| Physical therapy (for contractures, weakness) | Suggested, not reported | NCIT:C15302 (Physical Therapy) |

- **Not reported for this disease:** pharmacogenomics, gene therapy, cell therapy, RNA therapy or targeted therapy. No ClinicalTrials.gov trials specific to ATP5F1D were identified.
- **Cautions:** general mitochondrial-disease cautions, such as avoiding prolonged fasting and certain mitochondrial-toxic drugs, are reasonable but were not evaluated for this disease.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240, Genetic Counseling) for consanguineous families. Carrier testing of relatives, and prenatal or preimplantation genetic testing once the familial variants are known. Recurrence risk is 25% per pregnancy for carrier parents.
- **Secondary prevention:** early genomic diagnosis. Testing complex V specifically in patients with 3‑MGA plus hyperammonemia matters, because routine complex I–IV testing is normal.
- **Tertiary prevention:**
  - An emergency or sick-day plan with early carbohydrate (oral or IV dextrose) during febrile illness.
  - Avoiding fasting.
  - Cardiac surveillance by echocardiography, given P1's dilated cardiomyopathy.
  - Monitoring CK and myoglobinuria (HP:0002913, Myoglobinuria) during crises.

  These are inferred from the case course and general practice, not tested.
- **Immunization:** no disease-specific vaccine. Routine immunization is reasonable to reduce febrile triggers, but this is an inference not addressed in the literature.
- **Public-health measures:** not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring animal disease:** none found. No OMIA entry was identified for *ATP5F1D*.
- **Orthologs:**
  - *Drosophila melanogaster* (NCBITaxon:7227) ATPsynδ: 48% identity and 65% similarity with the human protein; DIOPT 10/12 (PMC6117612).
  - Mouse (NCBITaxon:10090) *Atp5f1d* (MGI:1913293).
  - Yeast (NCBITaxon:4932) *ATP16*.
- **Conservation:** the δ subunit and central stalk function are conserved from yeast to human, and both mutated residues are conserved in flies.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Genetic manipulation | Phenotype | Recapitulation |
|---|---|---|---|
| *Drosophila* (NCBITaxon:7227) | UAS-ATPsynδ RNAi with GAL4 drivers; humanized rescue with UAS-ATP5F1D WT, P82L or V106G | Ubiquitous knockdown is lethal. Pan-neuronal (elav) knockdown causes early lethality, rescued by WT but not by either variant. Eye/brain (ey-GAL4) knockdown causes pupal lethality and near-complete loss of the head; WT human ATP5F1D rescues fully, while variants rescue head size but leave eye and antennal defects (glossy, small, bar eyes) and electroretinogram defects. V106G is more severe. Partial knockdown flies show acylcarnitine changes like P1's (C12, C14:1) | Good for testing variant pathogenicity (functional evidence) and the metabolic signature. Does not model systemic crises (PMC6117612) |
| Mouse (NCBITaxon:10090) *Atp5f1d* em1(IMPC)Bay null | CRISPR null allele (IMPC/KOMP, Baylor) | Homozygotes: preweaning lethality with complete penetrance; embryonic lethality before implantation, with blastocysts at E3.5 but none at E7.5 and failure to hatch from the zona pellucida | Shows the gene is essential. Complete loss of function does not model the human hypomorphic disease (https://mousephenotype.org/data/genes/MGI:1913293; https://www.informatics.jax.org/marker/MGI:1913293) |
| Mouse ATP5D KO/KI (male fertility study) | Reported KO/KI lines; allele design not verified | Impaired testicular histology; ATP5D proposed as a male-fertility biomarker | This conflicts with the embryonic lethality of the IMPC null and may reflect a different allele. Not a disease model (PMID 36686378; https://pmc.ncbi.nlm.nih.gov/articles/PMC9848815) |
| Yeast (NCBITaxon:4932) *atp16Δ* / doxycycline-regulated δ | Deletion or repressible allele | Assembly proceeds without δ, but mitochondria are uncoupled by an FO-mediated proton leak. Deletion causes massive destabilization of mtDNA (about 100% petite), which is suppressed by blocking FO assembly (*atp4Δ*) | Mechanistic: δ couples the c-ring to γ (https://pmc.ncbi.nlm.nih.gov/articles/PMC263764; SGD reference https://www.yeastgenome.org/reference/16608846; Giraud & Velours 1994, https://yeastgenome.org/reference/S000057571) |
| Patient cell models | Skin fibroblasts; P1 iPSC-derived cardiomyocytes | Complex V assembly and activity loss, loss of cristae, smaller mitochondria, reduced maximal respiration on palmitate | Best human cellular models (PMC6117612) |

- **Zebrafish and knock-in mice carrying patient variants:** none identified.
- **Model limitations:**
  - Null mice die before implantation, so no viable hypomorphic mammalian model exists.
  - Flies show only developmental (eye, head) readouts.
  - Systemic features such as hyperammonemia, 3‑MGA and episodic crises have not been modelled.
- **Resources:** MGI (MGI:1913293), IMPC, FlyBase (ATPsynδ), SGD (ATP16).

---

## Main citations

- Oláhová M, et al. Biallelic Mutations in ATP5F1D, which Encodes a Subunit of ATP Synthase, Cause a Metabolic Disorder. *Am J Hum Genet.* 2018;102(3):494–504. PMID 29478781; PMC6117612; doi:10.1016/j.ajhg.2018.01.020. https://pubmed.ncbi.nlm.nih.gov/29478781/ (human clinical, in vitro, *Drosophila*)
  - Quote: patient fibroblasts "exhibited impaired assembly of F1FO ATP synthase and subsequent reduced complex V activity."
  - Quote: the variants "rescued the head-size phenotype but recapitulated the eye and antennae defects."
- Tauchmannová K, Pecinová A, Houštěk J, Mráček T. Variability of Clinical Phenotypes Caused by Isolated Defects of Mitochondrial ATP Synthase. *Physiol Res.* 2024;73(Suppl 1):S243–S278. PMID 39016153. https://pubmed.ncbi.nlm.nih.gov/39016153/ (review)
- ATP5D Is a Potential Biomarker for Male Fertility. 2023. PMID 36686378; PMC9848815 (mouse).
- Additional sources:
  - MedGen C4748269
  - Disease Ontology DOID:0070463
  - Genomics England PanelApp
  - LOVD #06429
  - KEGG H01369
  - Orphanet ORPHA:254913 (via NORD)
  - IMPC/MGI MGI:1913293
  - UniProt VAR_081452
  - GeneBe ATP5F1D
  - Yeast δ-subunit papers (PMC263764; SGD refs 16608846, S000057571)
  - OLS4 and HGNC REST for ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 72 |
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

- `NCBITaxon:7227` (2 mentions) - the report calls it "Drosophila melanogaster", "Drosophila"; NCBITaxon calls it **Drosophila melanogaster**
- `NCBITaxon:4932` (2 mentions) - the report calls it "Yeast"; NCBITaxon calls it **Saccharomyces cerevisiae**, and lists "baker's yeast" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"
- `NCBITaxon:7227` - called "Drosophila melanogaster", "Drosophila"
- `MGI:1913293` - called "Atp5f1d", "Resources:** MGI"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070463` (4 mentions), reported as "Disease Ontology"
- `ORPHA:254913` (3 mentions)
- `MGI:1913293` (7 mentions), reported as "Atp5f1d", "Resources:** MGI"

72 of 76 terms resolved to a current term; the rest could not be looked up either way.