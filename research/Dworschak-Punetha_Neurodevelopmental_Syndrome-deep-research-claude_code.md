---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T04:55:39.423004'
end_time: '2026-12-05T04:59:31.292130'
duration_seconds: 231.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dworschak-Punetha Neurodevelopmental Syndrome
  mondo_id: MONDO:0859260
  category: Mendelian
  causal_genes: PLXNA1
  omim_id: OMIM:619955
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
  web_search_requests: 7
  num_turns: 15
  total_cost_usd: 0.9440513600000001
  session_id: e2d2a8cb-5e34-4d59-b94e-32576f504e5b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 24
  assistant_text_blocks: 3
citation_count: 8
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:34054129
  relevance_assessed: 7
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0859260
    reported_labels:
    - confirmed on MedGen
    ontology_label: Dworschak-Punetha neurodevelopmental syndrome
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dworschak-Punetha Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0859260 (if available)
- **Causal gene(s):** PLXNA1
- **OMIM:** OMIM:619955
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dworschak-Punetha Neurodevelopmental Syndrome** covering all of the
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

I've gathered the key 2021 Genetics in Medicine paper (PMID 34054129). Next I'm pulling its variant table and patient details, plus OMIM, MedGen, KEGG and mouse-model sources.

I now have the full 2021 paper, including Table 1. Last, I'm checking a 2026 case report, the 2017 case report and the mouse-model PMIDs.

**Interpretation:** This report covers Dworschak-Punetha neurodevelopmental syndrome (DWOPNED; OMIM 619955; MONDO:0859260), which is caused by variants in **PLXNA1**. PLXNA1 encodes plexin-A1, a receptor for class 3 semaphorins; NCBI Gene 5361, chromosome 3q21.3. Nearly all the clinical and mechanistic data come from one founding study: Dworschak, Punetha et al., *Genet Med* 2021;23(9):1715–1725, PMID 34054129, doi:10.1038/s41436-021-01196-9 (full text: [PMC8460429](https://pmc.ncbi.nlm.nih.gov/articles/PMC8460429/)). I read the full PDF, including Table 1, from the [SGUL open-access copy](https://openaccess.sgul.ac.uk/id/eprint/113364). I call it "Dworschak 2021" below.

**Ontology IDs:** Apart from MONDO, OMIM, NCBI Gene, ICD-11 and the zebrafish Ensembl IDs, I give ontology terms (HPO, GO, CL, UBERON, NCIT) by **label only**. I did not look up their numeric IDs in this session, so they need to be mapped before entry.

**Pages I could not read:** OMIM (403), ClinVar Miner (proxy refusal) and the PanelApp gene detail.

---

## 1. Disease Information

**Overview.** KEGG H02688 ([kegg.jp/entry/H02688](https://www.kegg.jp/entry/H02688)) describes it as: *"a novel neurodevelopmental syndrome mainly comprising developmental delay, brain, and eye anomalies. It has been reported that mutations in PLXNA1 cause this disease. PLXNA1 encodes plexin A1, a transmembrane protein highly expressed in the developing nervous system."*

MedGen C5677017 ([medgen/1800957](https://www.ncbi.nlm.nih.gov/medgen/1800957)) reproduces the OMIM definition: *"Dworschak-Punetha neurodevelopmental syndrome (DWOPNED) is an autosomal recessive disorder characterized mainly by global developmental delay and mildly impaired intellectual development (IQ range 77 to 85), often with behavioral abnormalities, including autism spectrum disorder and hyperactivity."*

**Identifiers**

| Resource | ID |
|---|---|
| OMIM | 619955 |
| MONDO | MONDO:0859260 (confirmed on MedGen) |
| MedGen | C5677017 |
| KEGG Disease | H02688 |
| ICD-11 | LD90.Y (KEGG) |
| Orphanet | None found |
| MeSH | None found (no specific heading) |
| ICD-10 | None found (no specific code) |

**Synonyms.** DWOPNED. The founding paper calls it a "novel neurodevelopmental disorder with variable cerebral and eye anomalies" (PMID 34054129).

**Source of the data.** The data come from individual patients in published case series, not from aggregated EHR records. There are 10 patients from 7 families (A, C–H), with 9 further patients carrying VUS described in the supplement.

## 2. Etiology

**Causal factors.** The cause is germline variants in PLXNA1, of two kinds:

- **Biallelic variants**, either homozygous or compound heterozygous, mostly in the extracellular domains.
- **Monoallelic de novo missense variants** in the intracellular domains.

Dworschak 2021: *"We propose that different biallelic and monoallelic variants in PLXNA1 result in a novel neurodevelopmental syndrome mainly comprising developmental delay, brain, and eye anomalies."*

**Risk factors.**
- The only established risk factor is genetic, inherited in two ways:
  - Parental heterozygous carrier status for recessive inheritance. Family D was a homozygous frameshift (Fig. 1a).
  - De novo mutation for the dominant form.
- No environmental risk factors are reported.

**Protective factors.** None known.

**Gene–environment interactions.** None reported.

**Other PLXNA1 phenotypes.** Earlier monoallelic de novo PLXNA1 variants were reported in infantile-onset epilepsy, intellectual disability (ID) with autism spectrum disorder (ASD), epileptic encephalopathy and schizophrenia (Dworschak 2021 introduction, refs 16–19). These include Park et al. 2017, *Am J Med Genet A* 173:1951–1954, PMID 28464511 ([PMC5878136](https://pmc.ncbi.nlm.nih.gov/articles/PMC5878136)): a male with infantile-onset epilepsy, Dubowitz-like features and a de novo c.G3184A (p.G1062S) variant. Rare plexin and semaphorin variants have also been linked to severe obesity (van der Klaauw, cited in Dworschak 2021).

## 3. Phenotypes

These come from Dworschak 2021 Table 1 (n=10). Patients were aged 1.9 to 42 years. Overall frequencies quoted from the paper: *"global developmental delay (9/10), congenital anomalies of the brain (6/10), and eye anomalies (7/10). All three patients with monoallelic de novo variants displayed seizures (3/3), but only one of seven patients with biallelic variants (1/7)."*

| Phenotype (HPO label) | Frequency | Notes |
|---|---|---|
| Global developmental delay | 9/10 | One biallelic patient (E:II-1) had *isolated language regression* instead |
| Autism / autistic behavior | 3/7 biallelic | C:II-2, D:II-1, E:II-1 |
| ADHD / hyperactivity | 1/10 | D:II-1 |
| Seizure | 4/10 overall (3/3 monoallelic, 1/7 biallelic) | Types: neonatal-onset atonic (H), generalized tonic-clonic (G), neonatal-onset absence-like (F). A:II-2 had "15 episodes of febrile and nonfebrile seizures between 15 months and 4.5 years" |
| Agenesis of corpus callosum; colpocephaly | 1 | D:II-2 |
| Dysplastic corpus callosum ("mega" CC) | 1 | C:II-2 |
| Thin corpus callosum; brainstem hypoplasia; absent posterior pituitary | 1 | G:II-1 |
| Ventriculomegaly / dysmorphic ventricles; dilated Virchow-Robin spaces | 2–3 | D:II-1, G:II-1 |
| Periventricular leukoencephalopathy; basal ganglia calcification; subcortical/cerebral atrophy | 1 | H:II-1 |
| Subcortical white-matter hyperintensities | 1 | E:II-1 |
| Optic disc hypoplasia | 3 | D:II-1, D:II-2, G:II-1 (with impaired vision) |
| Strabismus | 2 | Family D |
| Ptosis | 3–4 | C:II-2, D (mild), F:II-1 (mild) |
| Nystagmus | 1 | C:II-3 |
| Enophthalmos | 1 | H:II-1 |
| Mild microphthalmia | 1 | D:II-1 (Fig. 1 legend) |
| Sensorineural hearing loss | 2 | C:II-2 unilateral. G:II-1 bilateral, with vestibulocochlear nerve agenesis and cochlear implants |
| Peripheral axonal neuropathy | 1 | D:II-2 |
| Hypotonia | 2 | F, G |
| Spastic paraparesis / pyramidal signs | 1 | H |
| Lower limb hyperreflexia | 1 | E |
| Facial palsy (unilateral) | 1 | G |
| Craniofacial dysmorphism | 3/7 biallelic, 3/3 monoallelic | Features listed below the table |
| Microcephaly | 1 | C:II-2 |
| Macrocephaly | 1 | H |
| Hypopigmented or hyperpigmented skin lesions | 3 | D:II-1, D:II-2, E |
| Renal or urinary anomalies | 2 | Hypoplastic right kidney (A); vesicoureteral reflux (C:II-1) |
| Cardiac anomalies | 2 | Dilated cardiomyopathy (F); dextrocardia and left-sided superior vena cava (G) |
| Esophageal atresia | 1 | G |
| IUGR, joint hypermobility, hand bone and rib anomalies | 1 | F |
| Elevated creatine kinase | 1 | E (laboratory abnormality) |

Craniofacial features seen across the cohort:
- sparse lateral eyebrows
- depressed nasal bridge
- large earlobes
- cupped ears
- short neck
- small teeth
- high forehead
- hypertelorism
- posteriorly rotated ears
- smooth philtrum

**Cognition.** OMIM, via MedGen, gives IQ 77–85 (mild impairment).

**Onset, course and severity.**
- Onset is congenital or infantile. Seizures can begin in the neonatal period.
- The disorder appears static and neurodevelopmental. No progression has been documented.
- Severity varies, and monoallelic patients appear more severe (multisystem anomalies, epilepsy).
- No quality-of-life data exist.

**Phenotype IDs in MedGen.** MedGen's HPO list matches this table. It includes vesicoureteric reflux, unilateral renal hypoplasia, dilated Virchow-Robin spaces, microdontia, elevated circulating CK and the rest.

## 4. Genetic/Molecular Information

**Gene.** PLXNA1 (plexin A1), 3q21.3, NCBI Gene 5361; transcript NM_032242.3. The protein has these domains (Dworschak 2021 Fig. 3):
- Sema domain
- 3 PSI domains
- IPT domains
- transmembrane segment
- GAP C1, RBD and GAP C2 (the intracellular part)

**Variants in Dworschak 2021.** The authors deposited them in ClinVar as VCV000867235–VCV000867245.

| Family | Zygosity | Variant | gnomAD MAF | Domain |
|---|---|---|---|---|
| A | Compound het | c.356T>C p.(Leu119Pro) / c.3230G>A p.(Arg1077His) | Not reported / 0.003% (hom 0) | Sema / IPT (extracellular) |
| C (3 sibs) | Compound het | c.1549C>T p.(Gln517*) / c.2446T>C p.(Cys816Arg) | 0.001% (hom 0) / not reported | PSI region (extracellular) |
| D (2 sibs) | Homozygous | c.1574_1575del p.(Leu525Argfs*23) | Not reported | PSI (extracellular) |
| E | Homozygous | c.2641C>T p.(Arg881Trp) | 0.0004% (hom 0) | IPT (extracellular) |
| F | De novo het | c.3554G>A p.(Arg1185Gln) | 0.001% | Intracellular, just after the TM segment |
| G | De novo het | c.4483C>T p.(Arg1495Trp) | Not reported | Intracellular (RBD region) |
| H | De novo het | c.5242C>T p.(Arg1748Cys) | Not reported | GAP C2 (intracellular) |

**Classification.** The cohort variants are germline. In silico, SIFT, CADD and PolyPhen-2 *"predicted all monoallelic de novo variants and most biallelic variants to be damaging."* The paper gives no formal ACMG class per variant. ClinVar Miner reportedly lists 22 variant records for this condition (6 pathogenic, 3 likely pathogenic), but I saw that only in a search summary because the page itself would not load.

**Additional VUS patients.** The supplement adds 4 biallelic and 5 monoallelic patients whose variants were classed as VUS:
- **Family B:** compound heterozygous missense variants with MAF 0.1%, plus inflammatory changes in the cerebrospinal fluid.
- **Family K (K:II-3):** a homozygous intracellular missense variant.
- **Family L (L:II-3):** a de novo loss-of-function variant with neonatal hypotonia that resolved by 6 months.

**Functional class (hypothesized).**
- **Biallelic:** loss of function. Truncating variants are expected to trigger nonsense-mediated decay, and extracellular missense variants are expected to impair dimerization.
- **Monoallelic intracellular missense:** dominant-negative.

**Constraint.** PLXNA1 has a gnomAD pLI of 1. Even so, healthy heterozygous carriers of loss-of-function variants exist, which argues against haploinsufficiency.

**Population pattern.** gnomAD has 20 individuals homozygous for extracellular missense variants but only 2 homozygous for intracellular ones. This is more skewed than the domain sizes predict (extracellular 1,245 aa vs intracellular 629 aa), which suggests intracellular missense variants are less tolerated.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental Information

No environmental, lifestyle or infectious factors are reported. This is not applicable to a monogenic developmental disorder.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A germline PLXNA1 variant starts the chain. It is either:
   - **(a)** biallelic loss-of-function or missense, mainly in the extracellular Sema, PSI or IPT domains; or
   - **(b)** monoallelic de novo missense in the intracellular domains (around the GAP and RBD regions).
2. Branch (a) **leads to** loss of receptor protein (nonsense-mediated decay of truncated alleles, hypothesized) or to impaired semaphorin-induced dimerization. These are inferred from structural modeling, not demonstrated. Example: Leu525Argfs*23 and Gln517* *"may therefore lack five of those disulfide bonds."*
3. Branch (b) **leads to** a dominant-negative effect on the dimerized receptor's cytoplasmic GAP activity (hypothesized). Supporting evidence:
   - Murine Arg1746, the residue orthologous to human Arg1748, was mutated in cultured cells by Rohm et al. and diminished GAP activity. Dworschak 2021 says this *"suggest[s] that the novel de novo p.(Arg1748Cys) change of patient H:II-1 is functionally abolishing downstream signaling."*
   - Modeling of Arg1495Trp showed a *"gain of helix"* (Fig. 3d).
4. In both branches, loss of semaphorin-3/NRP1 → plexin-A1 signaling **results in** loss of the receptor's GAP activity for Rap and Rac GTPases. Normally, semaphorin binding *"converts the GAP domain to the active state through an allosteric mechanism"* (Dworschak 2021 introduction). The downstream effect is cytoskeletal control of growth-cone collapse and repulsion, which is inferred from the literature rather than tested in this disease.
5. Disrupted guidance of axons and migrating neurons **leads to**:
   - failure of callosal axons to cross the midline (corpus callosum agenesis or dysgenesis);
   - abnormal optic and cranial-nerve development (optic disc hypoplasia; vestibulocochlear nerve agenesis; facial palsy);
   - peripheral axonopathy and reduced dorsal root ganglia.

   This is shown in mouse and zebrafish and inferred in humans.
6. Abnormal brain wiring and abnormal ventricular development (hydrocephalus in zebrafish; enlarged ventricles in patients) **result in** developmental delay, ASD/ADHD and seizures. The extra seizure risk in branch (b) parallels SYNGAP1, a related Ras/Rap GAP. This last step is inferred.

**Molecular pathways.** Semaphorin–plexin signaling and axon guidance (KEGG "Axon guidance"); Rap/Rac small-GTPase regulation.

**Suggested GO terms (labels only).**
- semaphorin-plexin signaling pathway
- axon guidance
- corpus callosum development
- neuron migration
- camera-type eye development
- GTPase activator activity
- semaphorin receptor activity

**Cell types (CL labels).** Neuron; commissural/callosal projection neuron; retinal ganglion cell; sensory (DRG) neuron; GnRH neuron (mouse); oligodendrocyte.

**Not studied.** Immune, metabolic and epigenetic mechanisms, and omics, single-cell or CRISPR data, have not been studied for this disease.

## 7. Anatomical Structures Affected

**Primary.** Brain: corpus callosum, cerebral ventricles, white matter, basal ganglia, brainstem, posterior pituitary. Eye: optic disc/nerve, eyelid, globe.

**Secondary.**
- Inner ear (cranial nerve VIII)
- Peripheral nerves
- Kidney and urinary tract
- Heart
- Esophagus
- Skin
- Skeleton (ribs, hands)

**Suggested UBERON labels.** Corpus callosum; lateral ventricle; optic disc; optic nerve; vestibulocochlear nerve; neurohypophysis; brainstem; kidney; skin of body.

**Subcellular (GO CC).** Plasma membrane; growth cone. Plexin-A1 is a single-pass transmembrane receptor.

**Laterality.** Mostly bilateral (optic disc hypoplasia, hearing loss in patient G). Some findings were unilateral: facial palsy, renal hypoplasia, and hearing loss in patient C:II-2.

## 8. Temporal Development

- **Onset:** congenital or infantile. Seizures began in the neonatal period in 2 patients; in patient A they occurred between 15 months and 4.5 years.
- **Course:** chronic and lifelong. Patients were aged 1.9 to 42 years.
- **Progression:** not documented. No natural-history studies exist.
- **Critical period:** zebrafish data point to an embryonic critical period. The phenotype was evaluated at 2 days post-fertilization, *"the time point… when the phenotype was most prominent."*

## 9. Inheritance and Population

- **Prevalence and incidence:** unknown. Fewer than 20 published patients.
- **Inheritance:** autosomal recessive (OMIM/MedGen definition). Dworschak 2021 also describes de novo monoallelic, autosomal-dominant cases under the same syndrome, and its Purpose explicitly covers *"autosomal dominant and recessive inheritance patterns."* **Discrepancy:** OMIM 619955 is defined as AR only.
- **Consanguinity:** families D and E were homozygous. Their pedigrees suggest consanguinity, but the extracted text does not state it explicitly.
- **Penetrance:** heterozygous parents of biallelic patients were unaffected.
- **Expressivity:** variable, even within families. In family C, only one of three affected siblings had a corpus callosum anomaly.
- **Not reported:** anticipation, mosaicism, founder effects and carrier frequency.
- **Geography:** contributing centers were in the USA, Germany, Saudi Arabia, Pakistan, the UK, France, Australia, Italy and Turkey, per the author list.
- **Sex:** both sexes are affected.

## 10. Diagnostics

**Genetic testing.**
- Diagnosis is by exome sequencing. All patients were found this way, with matching through GeneMatcher and matchbox.
- PLXNA1 is listed on the Genomics England PanelApp intellectual disability panel (panel 285). I could not obtain its rating.
- Genome sequencing or ID/epilepsy panels are also suitable.
- Segregation and trio analysis is essential, given the de novo cases and the VUS problem.
- Not indicated: chromosomal microarray, karyotype, repeat expansion testing and mtDNA testing.

**Clinical work-up**, based on the reported features:
- brain MRI (corpus callosum, ventricles, pituitary)
- ophthalmologic exam (optic disc)
- audiology
- EEG
- nerve conduction studies
- renal ultrasound
- echocardiography
- CK level

There are no biomarkers and no formal diagnostic criteria.

**Differential diagnosis** (inferred, not from a published differential):
- other causes of corpus callosum agenesis or optic nerve hypoplasia (e.g., septo-optic dysplasia spectrum)
- SYNGAP1-related ID
- Dubowitz-like syndromes (Park 2017)
- Kallmann-spectrum disorders involving SEMA3A or PLXNA1

## 11. Outcome/Prognosis

- **Survival:** no data on survival or mortality. The oldest reported patient was 42 years old.
- **Morbidity:** developmental and intellectual disability, epilepsy, visual and hearing impairment (one patient had cochlear implants), and associated malformations.
- **Prognostic factors:** monoallelic intracellular de novo variants appear to predict seizures and greater multisystem involvement (3/3), based on n=3.

## 12. Treatment

There is no disease-specific therapy, and no clinical trials were found. Management is supportive. Inferred NCIT-style labels:
- antiepileptic therapy
- physical/occupational/speech therapy
- behavioral therapy for ASD/ADHD
- cochlear implantation (done in patient G)
- vision services
- surgical repair of malformations (e.g., esophageal atresia)

No pharmacogenomic, gene, RNA or cell therapy has been reported.

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counseling:** recurrence risk is 25% for biallelic families. For de novo cases it is low, with a residual germline-mosaicism risk, which is general counseling knowledge rather than disease-specific.
- **Family planning:** carrier testing of relatives and prenatal or preimplantation testing are possible once the familial variants are known.
- **No newborn screening.**
- **Tertiary prevention:** surveillance of vision, hearing, renal and cardiac status, and seizures.

## 14. Other Species / Natural Disease

- **Naturally occurring animal disease:** none found (OMIA not queried successfully).
- **Orthologs:** mouse *Plxna1*; zebrafish *plxna1a* (ENSDARG00000105452) and *plxna1b* (ENSDARG00000114823). Zebrafish Plexin-A1a is 82% identical to human Plexin-A1 and Plexin-A1b is 73% (Dworschak 2021).
- **Conservation:** human Arg1495 and Arg1748 are evolutionarily conserved (ConSurf). Mouse Arg1746 is the ortholog of human Arg1748.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

**Zebrafish morpholino knockdown** (Dworschak 2021, Fig. 4):

| Readout | plxna1a splice-blocking MO | Control MO |
|---|---|---|
| CNS/eye phenotype at 2 dpf | ~80% (n=270) | 1% (n=222) |
| Eye/head ratio | 0.31±0.007 | 0.48±0.02 |
| Survival at 5 dpf | 71% | 95% (uninjected 98%) |
| Dorsal root ganglia per 500 µm | 3.44±0.49 | 11.1±0.38 |

- Morphants showed hydrocephalus, generalized hypopigmentation, reduced head and eye size, and hypoplasia of the telencephalon, mesencephalon and cerebellum (Tg(-3.1ngn1:GFP) reporter).
- Co-injecting human PLXNA1 mRNA lowered the phenotype rate from 79% to 50% but did not rescue mortality.
- *plxna1b* knockdown also reduced eye size.
- Quote: *"Our zebrafish studies enforce an embryonic role of plxna1a and plxna1b in the development of the central nervous system and the eye."*
- **Limitations:** morpholinos are transient and prone to off-target effects. No stable mutant was used, and no patient alleles were modeled.

**Mouse *Plxna1* null mutants** (summarized in Dworschak 2021):
- abnormal proprioceptive neuron and oligodendrocyte morphology
- slight defasciculation of the optic chiasm
- aberrant crossing of commissural axons
- corpus callosum agenesis
- defects in the olfactory and neuroendocrine reproductive systems
- rarefied cortical interneurons and reduced cortical thickness
- impaired callosal midline crossing at E17.5 and callosal agenesis at P0.5 (Hossain et al., cited as ref 11)

Marcos et al. 2017, *Hum Mol Genet* 26(11):2006–2017, PMID 28334861 ([HAL](https://hal.umontpellier.fr/hal-02073103)): *"the embryonic phenotype of Plxna1-/- mutant mice… though not fully penetrant, resembles that of Kallmann syndrome fetuses."*

**Recapitulation gaps:** it is unknown whether *Plxna1*-null mice are developmentally delayed or have seizures (Dworschak 2021). No knock-in model of the patient variants exists.

**Resources:** MGI (*Plxna1*), ZFIN publication ZDB-PUB-210601-8.

---

### Evidence gaps
- One founding cohort (n=10) carries almost all the evidence. There are no functional assays of the patient variants.
- Inheritance is inconsistent between OMIM (AR) and the original publication (AR plus de novo AD).
- MedGen lists a 2026 case report with pachygyria and polymicrogyria (Das N et al., *Am J Med Genet A*, PMID 41424197). I could not retrieve it.

### Key sources
- Dworschak GC, Punetha J, et al. *Genet Med* 2021. PMID 34054129. [PMC8460429](https://pmc.ncbi.nlm.nih.gov/articles/PMC8460429/); [SGUL full text](https://openaccess.sgul.ac.uk/id/eprint/113364)
- Park K, et al. *Am J Med Genet A* 2017. PMID 28464511. [PMC5878136](https://pmc.ncbi.nlm.nih.gov/articles/PMC5878136)
- Marcos S, et al. *Hum Mol Genet* 2017. PMID 28334861. [HAL record](https://hal.umontpellier.fr/hal-02073103)
- [KEGG H02688](https://www.kegg.jp/entry/H02688)
- [MedGen C5677017](https://www.ncbi.nlm.nih.gov/medgen/1800957)
- [PanelApp PLXNA1, panel 285](https://panelapp.genomicsengland.co.uk/panels/285/gene/PLXNA1/)
- [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Dworschak-Punetha%20neurodevelopmental%20syndrome) (could not be read; counts from a search summary only)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 7 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:34054129`: "novel neurodevelopmental disorder with variable cerebral and eye anomalies"
  - closest text in source: "In conclusion, our study provides evidence that biallelic and monoallelic variants in PLXNA1 result in a novel neurodevelopmental syndrome mainly comprising developmental delay and brain and eye anomalies"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859260` (2 mentions) - the report calls it "confirmed on MedGen"; MONDO calls it **Dworschak-Punetha neurodevelopmental syndrome**