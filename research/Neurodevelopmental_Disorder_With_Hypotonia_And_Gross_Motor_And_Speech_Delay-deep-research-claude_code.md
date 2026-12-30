---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T14:01:44.412418'
end_time: '2026-12-30T14:09:19.502592'
duration_seconds: 455.09
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder With Hypotonia And Gross Motor And Speech
    Delay
  mondo_id: MONDO:0859207
  category: Mendelian
  causal_genes: UBE4A
  omim_id: OMIM:619639
  synonyms: not recorded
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
  num_turns: 17
  total_cost_usd: 1.3121237899999996
  session_id: 733334cf-cf34-4193-b42e-af8b6f2d7c4f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 147
  retrieval_calls: 145
  assistant_text_blocks: 4
citation_count: 12
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:37429524
  - PMC:PMC10368927
  relevance_assessed: 7
  on_topic: 1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 39
  not_configured: 2
  not_configured_terms:
  - OMIM:619639
  - MGI:2154580
  service_unreachable: 1
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder With Hypotonia And Gross Motor And Speech Delay
- **MONDO ID:** MONDO:0859207 (if available)
- **Causal gene(s):** UBE4A
- **OMIM:** OMIM:619639
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder With Hypotonia And Gross Motor And Speech Delay** covering all of the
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

Still gathering sources on UBE4A. Next I'm searching for the specific patient variants, then I'll write the report.

Read the saved PDF directly.

Got the full text of the main paper. Now looking up the last few ontology IDs.

# Neurodevelopmental Disorder With Hypotonia And Gross Motor And Speech Delay (NEDHMS; UBE4A-related): research report

**Scope.** This report covers the disease with identifiers MONDO:0859207 and OMIM:619639. Its causal gene is **UBE4A** (HGNC:12499, ubiquitination factor E4A, located at 11q23.3). It does not cover similarly named neurodevelopmental disorders caused by other genes.

**Evidence base.** Almost everything known about this disease comes from one primary paper:

- **Melo US, Bonner D, … Kok F, Byers HM.** "Biallelic UBE4A loss-of-function variants cause intellectual disability and global developmental delay." *Genet Med* 2021;23(4):661–668. **PMID 33420346**; DOI 10.1038/s41436-020-01047-z. I read the full text from an open-access copy hosted by MPG.PuRe. In the rest of this report it is cited as **[Melo 2021]**.

Other sources I used:

- MedGen 1794241, which reproduces the OMIM description ([link](https://www.ncbi.nlm.nih.gov/medgen/1794241)).
- UniProt entry Q14139.
- HGNC.
- KEGG H02715.
- Mechanistic and mouse papers on UBE4A, each cited by PMID where it comes up.

**Sources I could not reach.** OMIM, ClinVar, PanelApp, LOVD and Orphanet blocked automated access. I searched for case reports published after 2021 and found none. That search was limited, so newer cases may exist.

---

## 1. Disease Information

**Overview.** OMIM, as reproduced in MedGen, describes NEDHMS as "an autosomal recessive disorder characterized by severe global developmental delay apparent from infancy," in which affected individuals have "axial hypotonia and limited ability to walk." The same entry adds:

- some patients are non-ambulatory with lower limb spasticity;
- intellectual development is impaired, and speech is poor or absent;
- seizures, behavioural problems, distal skeletal anomalies and dysmorphic facial features are more variable ([MedGen 1794241](https://www.ncbi.nlm.nih.gov/medgen/1794241)).

The abstract of [Melo 2021] reads: "Eight evaluated individuals presented with syndromic intellectual disability and global developmental delay. Other clinical features included hypotonia, short stature, seizures, and behavior disorder."

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0859207 (neurodevelopmental disorder with hypotonia and gross motor and speech delay) |
| OMIM | 619639 |
| MedGen / UMLS | 1794241 / C5562031 |
| Orphanet | UniProt cross-references Orphanet **88616**, "autosomal recessive non-syndromic intellectual disability". This is a broad group, not a disease-specific code. |
| KEGG | H02715, "Neurodevelopmental disorder with defects of ubiquitin-proteasome system", with NEDHMS as a subgroup ([KEGG](https://www.kegg.jp/entry/H02715)) |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes found. General intellectual disability codes would apply. |

**Synonyms**

- NEDHMS
- UBE4A-related intellectual disability syndrome
- "UBE4A-syndrome", the term used in [Melo 2021]

**Type of evidence.** The data come from individual patients: eight people from four families, described in detailed case reports. No registry or EHR-scale data exist.

## 2. Etiology

**Cause.** The disease is caused by biallelic (homozygous) loss-of-function variants in UBE4A. [Melo 2021]: "These data indicate that biallelic loss-of-function variants in UBE4A cause a novel intellectual disability syndrome, suggesting that UBE4A enzyme activity is required for normal development and neurological function."

**Genetic risk factors**

- **Parental consanguinity.** All four families were consanguineous [Melo 2021, Table 1]:
  - Family A: first cousins
  - Family B: second cousins
  - Family C: first cousins once removed
  - Family D: first cousins
- **Carrier parents.** Both parents of an affected child are obligate heterozygous carriers.

**Environmental risk factors.** None are known. This is a monogenic disorder.

**Protective factors and gene–environment interactions.** None reported. No modifier genes have been described.

## 3. Phenotypes

The frequencies below come from [Melo 2021], Table 1 and the Results and Discussion sections (n = 8; ages 4–20 years at report). In the HPO column, a number of the form 0:xxxxxxx is an HP identifier (for example 0:0001263 is HP:0001263).

| Phenotype | Frequency | Onset / course | HPO (0: = HP:) |
|---|---|---|---|
| Global developmental delay | 8/8. "Neurodevelopment is significantly impaired in all eight individuals and was the primary indication for genetic evaluation in infancy" | Infancy; lifelong | 0:0001263 (Global developmental delay) |
| Intellectual disability, severe | 8/8 graded severe | Childhood | 0:0010864 (Severe intellectual disability) |
| Limited speech: "speech limited to single words or short sentences" | 8/8 | Lifelong | 0:0000750 (Delayed speech and language development); 0:0001344 (Absent speech) |
| Hypotonia: "Severe, infantile hypotonia was noted in all individuals except D-1" | 7/8 | Infancy | 0:0001252 (Hypotonia); 0:0008936 (Axial hypotonia) |
| Delayed gross motor development / non-ambulatory | 6/8 non-ambulatory; "Half … never took independent steps" | Infancy | 0:0002194 (Delayed gross motor development); 0:0002540 (Inability to walk) |
| Loss of ambulation: B-3 at 5 years, C-1 at 3 years, "largely considered secondary to dyspraxia with some contribution from hypotonia" | 2/8 | Early childhood | 0:0002505 (Loss of ambulation) |
| Lower-limb spasticity | 5/8 (A-2, B-1, B-2, B-3, C-1) | Childhood | 0:0002061 (Lower limb spasticity) |
| Seizures, all generalized tonic-clonic | 5/8; onset 10 months to 5 years | Childhood onset | 0:0001250 (Seizure); 0:0025190 (Bilateral tonic-clonic seizure with generalized onset) |
| Behavioural abnormality | 6/8 in total: autistic features 2, ADHD 2, aggression 2 | Childhood | 0:0000708 (Atypical behavior); 0:0000729 (Autistic behavior); 0:0007018 (Attention deficit hyperactivity disorder); 0:0000718 (Aggressive behavior) |
| Short stature | 4/6 in Results ("by mid-childhood"); 5/8 in Discussion | Birth size normal; emerges in mid-childhood | 0:0004322 (Short stature) |
| Overweight or obesity (BMI >25); "compact body habitus" in families B and C | 5/6; BMI range 19.5–35 | Childhood and adolescence | 0:0025502 (Overweight); 0:0001513 (Obesity) |
| Prominent nose with bulbous tip | 8/8 | Becomes more evident by mid-childhood | 0:0000414 (Bulbous nose); 0:0000448 (Prominent nose) |
| Deep-set eyes | 6/8 | Same | 0:0000490 (Deeply set eye) |
| Dental anomalies: large or widely spaced teeth | 5/7 | Same | 0:0000687 (Widely spaced teeth); 0:0001572 (Macrodontia) |
| Upslanted palpebral fissures | 3/8 | Same | 0:0000582 (Upslanted palpebral fissure) |
| "Small, square, puffy hands and short feet" | 5/6 | Same | 0:0200055 (Small hand); 0:0001773 (Short foot) |
| Childhood/adolescent-onset lamellar cataract (only in family B; onset 12–13 years; may not be part of the disorder) | 2/8 | Adolescence | 0:0007971 (Lamellar cataract) |
| Brain MRI normal or nonspecific | 5/8 | n/a | No abnormal term applies |
| Normal head circumference | OFC between −1.3 and +2.0 SD in all individuals | n/a | Microcephaly is not a feature |

Other observations from [Melo 2021]:

- **Age-dependent features.** "Dysmorphic features developed with time in families A and B, becoming more apparent by middle childhood."
- **Regression.** "No other developmental regression is noted" beyond the two individuals who lost walking.

**Quality of life.** No validated QoL instruments (EQ-5D, PedsQL) have been applied to this disorder. The burden can be inferred from the clinical picture: lifelong dependence because of severe ID, very limited speech, mostly non-ambulatory status, seizures and behavioural problems.

## 4. Genetic / Molecular Information

**Gene.** UBE4A:

- HGNC:12499 (aliases UFD2, UBOX2, KIAA0126, E4)
- Location 11q23.3
- NCBI Gene 9354 (from MedGen/MGI)
- UniProt Q14139: 1,066 aa; U-box domain at residues 987–1061; annotated as "Mediates 'Lys-48'-linked polyubiquitination of substrates"; cytoplasmic

**Reported pathogenic variants** [Melo 2021]. All are on transcript NM_004788.3 and all were homozygous.

| Family (ancestry) | cDNA | Protein | Type | Exon (Fig 1c) |
|---|---|---|---|---|
| A (White Brazilian; 2 affected) | c.1206_1207del (c.1206_1207delCA) | p.(Lys403Thrfs*65) | Frameshift | 9 |
| B (Hispanic Guatemalan; 3 affected) | c.1238_1239del (c.1238_1239delGT) | p.(Cys413Phefs*55) | Frameshift | 9 |
| C (Arab, Saudi Arabia; 2 affected) | c.384G>A | p.(Trp128*) | Nonsense | 4 |
| D (Arab, Iraqi; 1 affected) | c.631C>T | p.(Arg211*) | Nonsense | 5 |

- **Recurrence.** The variants are "nonrecurrent", meaning each family has a different variant.
- **Allele frequency.** Variants were filtered at MAF <0.01. The gene showed "no LoF variants in homozygosity based on gnomAD (v2.1.1)." The authors give no exact gnomAD frequencies for the individual variants.
- **Segregation.** All parents were heterozygous, and no tested unaffected sibling was homozygous.
- **ACMG classification.** The paper calls these variants "pathogenic". I could not retrieve their ClinVar classifications because ClinVar blocked automated access.
- **Origin.** All variants are germline.
- **Functional consequence.** Loss of function. "All identified variants are predicted to shorten the UBE4A messenger RNA (mRNA) transcript, resulting in loss of the highly conserved U-box protein functional domain and likely subject to nonsense-mediated mRNA decay." Supporting data:
  - RT-qPCR showed "downregulation of UBE4A transcripts up to 80% in affected fibroblasts samples (A-1 and A-2)."
  - In patient lymphoblastoid cells (LCLs, D-1), "UBE4A transcripts were mostly undetected."
  - Western blot "showed absent UBE4A protein in samples from family A."
- **Earlier report of family C.** Family C had already been described as a candidate-gene family in a Saudi cohort of 337 unsolved ID cases: Anazi et al., *Mol Psychiatry* 2017;22:615–624, cited as ref. 5 in [Melo 2021]. I did not retrieve its PMID.
- **Gene–disease validity.** GenCC lists the association as **strong**, with AR inheritance (per search summary of [GenCC](https://search.thegencc.org/genes/HGNC:12499)). PanelApp Australia lists UBE4A as a Green (high-evidence) gene ([PanelApp](https://panelapp-aus.org/panels/137/gene/UBE4A/)).

**Modifier genes, epigenetics, chromosomal abnormalities**

- No modifier genes have been reported.
- The Mol Metab 2023 paper notes that the UBE4A "promoter region … was found to be hypermethylated in severely obese children" (PMC10368927; PMID 37429524). This relates to obesity, not to NEDHMS.
- 11q23.3 is "a locus commonly deleted in neuroblastoma" [Melo 2021]. No cancer has been seen in the patients; the oldest was 20 at report.
- No constitutional CNVs have been reported for this disease.

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious contributors are known.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic germline truncating variants in UBE4A (exons 4–9) introduce premature stop codons upstream of the U-box (demonstrated [Melo 2021]). This **leads to**:
2. Nonsense-mediated decay of the mRNA, with transcripts reduced by about 80% in fibroblasts and nearly absent in LCLs (NMD itself is inferred; the reduction is demonstrated). This **results in**:
3. Absent UBE4A protein (demonstrated in fibroblasts, family A). Any residual truncated protein would lack the U-box, which is "required for the ubiquitin protein ligase activity" (UniProt Q14139). This **leads to**:
4. Loss of UBE4A E3/E4 ubiquitin-ligase and ubiquitin-chain-elongation activity (inferred from known biochemistry). This **is hypothesised to cause** defects in one or more downstream processes. Which of these drives the neurological phenotype has not been demonstrated:
   - 4a. Impaired ubiquitin-proteasome handling of misfolded proteins and ER-stress responses. "Ufd2 (yeast) and its orthologue UBE4A participates in the UPS pathway, tagging misfolded proteins for proteasome degradation as a response to endoplasmic reticulum (ER) stress" [Melo 2021]. UBE4A also "catalyzes ubiquitination of retrotranslocated NRF1 and promotes its cleavage" and helps maintain proteasome-subunit transcription (PMID 37084817).
   - 4b. Impaired DNA double-strand break repair. UBE4A promotes K48- and K63-linked ubiquitin chains at break sites, which are needed for RAP80/BRCA1 recruitment and end resection (PMID 29499138). [Melo 2021]: "ER-related stress and/or impaired DNA damage repair may contribute to the observed phenotype."
   - 4c. Altered signalling through K63 ubiquitination of Akt/APPL1. Shown in mouse liver and adipose tissue (PMID 37429524), this may contribute to the overweight and obesity seen in patients. That link is inferred.
5. Abnormal neurodevelopment and neuronal function in the CNS, and possibly in skeletal muscle. The cell-level mechanism is not established. This **results in**:
6. The clinical picture of global developmental delay, severe ID, absent or limited speech, hypotonia and spasticity, epilepsy and behavioural disorder.
   - Mice carrying a family-B-like allele show reduced grip strength and impaired prepulse inhibition, which supports neuromuscular and neurobehavioural involvement [Melo 2021].

**Category checklist**

- **Protein dysfunction:** loss of function, with no protein detected. No gain-of-function or dominant-negative mechanism has been seen in patients. A ligase-dead UBE4A behaves as a dominant negative in vitro (PMID 37084817), but this does not apply to the null alleles found in patients.
- **Pathways and GO terms:**
  - GO:0000209 (protein polyubiquitination)
  - GO:0070936 (protein K48-linked ubiquitination)
  - GO:0070534 (protein K63-linked ubiquitination)
  - GO:0085020 (protein K6-linked ubiquitination), via Viperin ubiquitination (PMID 31812350)
  - GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process)
  - GO:0036503 (ERAD pathway)
  - GO:0034976 (response to endoplasmic reticulum stress)
  - GO:0006302 (double-strand break repair)
  - GO:0008286 (insulin receptor signaling pathway), mouse
  - GO:0007399 (nervous system development), at the phenotype level
- **Molecular function:** GO:0061630 (ubiquitin protein ligase activity); GO:0034450 (ubiquitin-ubiquitin ligase activity)
- **Cell types:**
  - CL:0000540 (neuron), inferred
  - CL:0008002 (skeletal muscle fiber), inferred from mouse grip weakness
  - CL:0000057 (fibroblast) and CL:0017005 (lymphoblast): the patient cell types studied
  - CL:0000182 (hepatocyte) and CL:0000136 (adipocyte): mouse metabolic studies
- **Metabolic and immune:** The mouse knockout shows insulin resistance and hepatic steatosis (PMID 37429524). No immune involvement has been reported in patients.
- **Omics, single-cell, CRISPR screens:** None published for this disease.

## 7. Anatomical Structures Affected

- **Primary site:** UBERON:0001017 (central nervous system) and UBERON:0000955 (brain). Imaging is normal or nonspecific in 5/8 patients.
- **Secondary sites:**
  - UBERON:0001134 (skeletal muscle tissue): hypotonia, and reduced grip strength in mice
  - UBERON:0002103 (hindlimb): lower-limb spasticity
  - UBERON:0002398 (manus) and UBERON:0002387 (pes): small hands, short feet
  - UBERON:0000965 (lens of camera-type eye): cataract, uncertain link
  - UBERON:0000966 (retina): retinal dysplasia in mice only
- **Subcellular:** GO:0005737 (cytoplasm); GO:0005634 (nucleus), from IBA annotation and DNA-damage foci; GO:0000151 (ubiquitin ligase complex) (UniProt GO annotations)
- **Laterality:** Findings are bilateral and symmetric (spasticity, mouse cataracts).

## 8. Temporal Development

- **Onset:** Infancy. "Neurologic examination was abnormal in infancy, which brought the children to medical attention" [Melo 2021].
- **Seizure onset:** 10 months to 5 years.
- **Later features:** Short stature, dysmorphic features and overweight emerge by mid-childhood. Cataract in family B began at 12–13 years.
- **Course:** Chronic and largely static. Two children lost the ability to walk at 3 and 5 years; there was no other regression.
- **Missing data:** No natural-history study, staging system or data on remission exist. The oldest reported patient was 20.
- **Critical period:** Early intervention in infancy is the generic window. No disease-specific data exist.

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** Complete among the homozygotes reported (8/8 affected). Heterozygous carriers are unaffected.
- **Expressivity:** Variable, both within and between families. Examples: D-1 had no hypotonia; only some individuals had seizures or spasticity; cataract appeared only in family B.
- **Not reported:** anticipation, germline mosaicism and founder effects. Each family carried a private variant.
- **Prevalence:** Unknown and ultra-rare. Eight patients had been published by 2021.
- **Populations reported:** Brazil, Guatemala, Saudi Arabia and Iraq. All families were consanguineous.
- **Sex ratio:** 4 male, 4 female.
- **Carrier frequency:** Not established.

## 10. Diagnostics

- **Genetic testing:**
  - Exome sequencing found every case: proband ES in family A and trio ES in families B, C and D [Melo 2021]. Suggested term: NCIT:C101295 (Whole Exome Sequencing).
  - Genome sequencing and ID/NDD gene panels that include UBE4A (for example PanelApp Australia's ID panels) are also appropriate.
  - Sanger sequencing confirms the variant and tests segregation.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not diagnostic for this condition, but are standard parts of an ID work-up.
- **Functional confirmation:** RT-qPCR and western blot on fibroblasts or LCLs, which show reduced or absent UBE4A, can support a classification [Melo 2021].
- **Imaging and EEG:** Brain MRI is usually normal or nonspecific (NCIT:C137913 (Magnetic Resonance Imaging of the Brain with and without Contrast)). EEG is indicated when seizures occur (NCIT:C38054 (Electroencephalography)).
- **Biomarkers and laboratory tests:** None specific.
- **Clinical criteria:** None. Diagnosis rests on molecular findings.
- **Differential diagnosis:** Other ubiquitin-pathway neurodevelopmental disorders named in [Melo 2021]:
  - UBE3A (Angelman syndrome): seizures, absent speech, ataxia, happy demeanour
  - UBE2A (X-linked)
  - UBE3B (blepharophimosis-ptosis-ID)
  - HUWE1, HERC2, HECW2, UBR1 and USP7 disorders

  Other recessive ID syndromes with hypotonia and spasticity should also be considered.
- **Screening:** No newborn screening exists. Carrier and cascade testing is possible for relatives of known cases.

## 11. Outcome / Prognosis

- **Survival:** No deaths reported. Patients were alive at ages 4–20. Life expectancy is unknown.
- **Morbidity:**
  - severe ID and lifelong dependence
  - mostly non-ambulatory
  - minimal speech
  - generalized tonic-clonic epilepsy (5/8)
  - behavioural disorders (6/8)
  - overweight or obesity (5/6)
- **Possible complications:** Cataract, with possible age-related penetrance. Long-term oncologic risk is theoretical, given UBE4A's location in a neuroblastoma deletion region; none has been observed. [Melo 2021]: "Additional, longer natural history study may inform potential oncologic risks."
- **Prognostic factors and biomarkers:** None identified.

## 12. Treatment

No disease-specific, gene-based or experimental therapy exists, and I found no clinical trials. Management is supportive. The items below are general practice for severe ID syndromes, not recommendations drawn from evidence specific to this disease:

- **Seizure control:** antiepileptic drugs. NCIT:C264 (Anticonvulsant Agent). No data on which drugs work best.
- **Rehabilitation:**
  - NCIT:C15302 (Physical Therapy), for hypotonia and spasticity
  - NCIT:C121351 (Occupational Therapy)
  - NCIT:C159273 (Speech Language Therapy), including augmentative communication
- **Behavioural and psychiatric care:** for ADHD, autism and aggression.
- **Monitoring:** growth and weight, and ophthalmology, given the cataracts in family B.
- **Pharmacogenomics:** None known.

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling). For carrier couples the recurrence risk is 25% per pregnancy. Carrier testing of relatives is possible, which matters especially in consanguineous families. Prenatal or preimplantation testing is possible once the familial variants are known; I found no NCIT term for preimplantation diagnosis.
- **Secondary prevention:** Early molecular diagnosis by exome sequencing allows early intervention.
- **Tertiary prevention:** Seizure management, physiotherapy to limit contractures, weight management, and eye surveillance.
- **Not applicable:** vaccines and public-health measures.

## 14. Other Species / Natural Disease

- **Naturally occurring disease in animals:** None found in OMIA.
- **Orthologs:**
  - Mouse *Ube4a*: MGI:2154580; NCBI Gene 140630; NCBITaxon:10090 (Mus musculus)
  - Yeast: the prototypic E4, Ufd2, "first identified in *Saccharomyces cerevisiae*"; the U-box is "highly conserved through evolution" [Melo 2021]
  - Paralog: UBE4B
- **Zoonotic relevance:** None.

## 15. Model Organisms

1. **Patient-mimicking knock-in mouse, *Ube4a*^C425Ffs^** [Melo 2021]
   - **Construction:** made by CRISPR/Cas9 on a C57BL/6N background, mimicking family B's p.Cys413Phefs*55. This was a pilot study with 3 male and 3 female homozygotes.
   - **Grip strength:** forelimb and all-limb grip strength was reduced (pooled p = 0.0207 and p = 0.0044).
   - **Prepulse inhibition:** reduced (PPIG p = 0.0186).
   - **Behaviour:** small differences in open field, marble burying and social novelty tests.
   - **Eye:** increased retinal dysplasia at 16 weeks. Cataracts were also seen in control mice, so the mouse "did not resolve whether lenticular opacity is part of the UBE4A spectrum."
   - **Authors' conclusion:** the mice "recapitulate some traits seen in our cases."
   - **Limitations:** very small sample, with ID and seizures not modelled.
2. **Whole-body knockout (UKO)**
   - **Construction:** CRISPR deletion of the exons encoding the U-box (C57BL/6J). Mukherjee et al., *Mol Metab* 2023, PMID 37429524 / PMC10368927.
   - **Phenotype:** mild insulin resistance and hyperinsulinaemia on chow; worse obesity and hepatic steatosis on a high-fat diet.
   - **Mechanism:** reduced K63-linked ubiquitination of Akt and APPL1.
   - **Relevance:** this may model the overweight phenotype. No neurological phenotyping was reported.
3. **IMPC allele *Ube4a*^em1(IMPC)Tcp^**
   - 17 of 24 physiological systems were tested.
   - Significant phenotypes listed include decreased lean mass, impaired glucose tolerance, decreased bone mineral content, increased fat and short tibia ([IMPC](https://mousephenotype.org/data/genes/MGI:2154580)).
   - The IMPC page's phenotype table did not load during my fetch, so I could not verify this list directly.
4. **Patient cell lines:** fibroblasts (A-1, A-2) and an EBV-transformed LCL (D-1) [Melo 2021].
5. **Not found:** zebrafish, Drosophila, iPSC and organoid models.

---

## Key evidence quotes ([Melo 2021], PMID 33420346)

- "We demonstrated that UBE4A loss-of-function variants reduced RNA expression and protein levels in clinical samples."
- "Mice generated to mimic patient-specific Ube4a loss-of-function variant exhibited muscular and neurological/behavioral abnormalities, some of which are suggestive of the clinical abnormalities seen in the affected individuals."
- "Our cohort is small and relatively young; the identification of additional patients will be needed to clarify the natural history and phenotypic spectrum of the UBE4A-related disorder."

## Sources

- Melo et al. 2021, PMID 33420346: https://www.nature.com/articles/s41436-020-01047-z (full text via https://pure.mpg.de/rest/items/item_3289907_3/component/file_3289908/content)
- MedGen 1794241: https://www.ncbi.nlm.nih.gov/medgen/1794241
- UniProt Q14139: https://rest.uniprot.org/uniprotkb/Q14139.txt
- HGNC UBE4A: https://rest.genenames.org/fetch/symbol/UBE4A
- KEGG H02715: https://www.kegg.jp/entry/H02715
- GenCC: https://search.thegencc.org/genes/HGNC:12499
- PanelApp Australia: https://panelapp-aus.org/panels/137/gene/UBE4A/
- Baranes-Bachar et al., *Mol Cell* 2018, PMID 29499138
- Mukherjee et al., *Mol Metab* 2023, PMID 37429524: https://pmc.ncbi.nlm.nih.gov/articles/PMC10368927
- Yuan et al., *Mol Cell* 2020, PMID 31812350
- Hu et al., *BBA Gene Regul Mech* 2023, PMID 37084817
- IMPC/MGI: https://mousephenotype.org/data/genes/MGI:2154580; https://www.informatics.jax.org/marker/MGI:2154580
- EBI OLS4, used to look up all ontology terms: https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 7 |
| On topic | 1 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37429524` *(abstract only)*: "promoter region … was found to be hypermethylated in severely obese children"
  - Text part not found as substring: 'promoter region … was found to be hypermethylated in severely obese children' (note: only abstract available for PMID:37429524, full text may contain this excerpt)
- `PMC:PMC10368927` *(abstract only)*: "promoter region … was found to be hypermethylated in severely obese children"
  - Text part not found as substring: 'promoter region … was found to be hypermethylated in severely obese children' (note: only abstract available for PMID:37429524, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 39 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619639` (1 mention)
- `MGI:2154580` (6 mentions)

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0859207` (2 mentions)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0070534` (1 mention)
- `GO:0006302` (1 mention)
- `CL:0000540` (1 mention)
- `CL:0000057` (1 mention)

40 of 44 terms resolved to a current term; the rest could not be looked up either way.