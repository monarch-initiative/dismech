---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T10:53:20.169112'
end_time: '2026-12-25T11:01:49.681875'
duration_seconds: 509.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PKDCC-Related Skeletal Dysplasia
  mondo_id: MONDO:0032935
  category: Mendelian
  causal_genes: PKDCC
  omim_id: OMIM:618821
  synonyms: RLSDF; PKDCC-related rhizomelic limb shortening with dysmorphic features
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
  - claude-opus-5-6
  web_search_requests: 9
  num_turns: 29
  total_cost_usd: 1.7156012400000002
  session_id: 78af65ca-7337-409e-b3b6-905696451f76
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 202
  retrieval_calls: 199
  assistant_text_blocks: 2
citation_count: 31
reference_validation:
  total_references: 21
  verified: 20
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.048
  quotes_checked: 10
  quotes_valid: 10
  relevance_assessed: 20
  on_topic: 10
  unresolved_references:
  - DOI:10.1002/ajmg.a.63132
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 104
  verified: 100
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 77
  labels_matching: 76
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:618821
  - MGI:2147077
  - RGD:1311939
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PKDCC-Related Skeletal Dysplasia
- **MONDO ID:** MONDO:0032935 (if available)
- **Causal gene(s):** PKDCC
- **OMIM:** OMIM:618821
- **Synonyms:** RLSDF; PKDCC-related rhizomelic limb shortening with dysmorphic features
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PKDCC-Related Skeletal Dysplasia** covering all of the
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

Now the full texts.

# PKDCC-Related Skeletal Dysplasia (RLSDF; MONDO:0032935; OMIM 618821): Disease Characteristics Report

**Scope and interpretation.** This report covers the autosomal recessive disorder caused by biallelic variants in **PKDCC** (HGNC:25123, 2p21), known as rhizomelic limb shortening with dysmorphic features (RLSDF). PKDCC encodes the secreted tyrosine kinase VLK, also called SgK493.

**Evidence limits**
- I identified 14 molecularly confirmed individuals from 12 families across five publications. This is my own tally, so small-denominator frequencies are imprecise.
- I could not open the full text of the first report (Sajan 2019) or the OMIM, Orphanet and gnomAD pages. Sajan details come from its abstract, search-result excerpts of OMIM, and later papers.
- For Bordoli 2014, Kinoshita 2009, Imuta 2009, Probst 2013 and Kim 2020, I read abstracts only.
- Mohammed 2024 was read as its eLife abstract plus the bioRxiv preprint.

**Evidence tags:** [H] human clinical, [M] model organism, [V] in vitro, [C] computational or database.

---

## 1. Disease Information

**Overview.** RLSDF is a congenital skeletal dysplasia. Its hallmark is shortening of the proximal limb segments, mainly the upper arms, with variable facial dysmorphism, short stature and hearing loss.
- The first report described two unrelated patients with homozygous gene-disrupting variants: "Biallelic gene disrupting variants in PKDCC in humans, just like in mice, cause dysmorphic features" ([PMID:30478137](https://pubmed.ncbi.nlm.nih.gov/30478137/), J Med Genet 2019) [H].
- The largest cohort has eight individuals from seven families. It concluded that data "indicate a predominantly upper limb involvement" ([PMID:36896672](https://pmc.ncbi.nlm.nih.gov/articles/PMC10952701/), Clin Genet 2023) [H].

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0032935 (rhizomelic limb shortening with dysmorphic features) | [OLS](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0032935) |
| OMIM disease / gene | 618821 / 614150 | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/PKDCC) |
| MedGen / UMLS | 1720321 / C5394173 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1720321) |
| Orphanet, ICD-10/11, MeSH, SNOMED CT | None found. MedGen lists no Orphanet, SNOMED or ICD code, and the Orphanet page could not be read. MeSH was not checked. | MedGen |

**Synonyms:** RLSDF; rhizomelic limb shortening with dysmorphic features; PKDCC-related rhizomelic limb shortening with dysmorphic features.

**Data origin.** The clinical facts come from individual case reports and small series. Identifiers and curated annotations come from aggregated resources. The current HPO annotation set (27 phenotypes) rests entirely on the two Sajan patients ([JAX HPO](https://ontology.jax.org/api/network/annotation/OMIM:618821)), so it under-represents later findings.

---

## 2. Etiology

- **Primary cause:** germline biallelic PKDCC variants, mostly predicted loss of function (PMID:30478137; PMID:36896672) [H].
- **Gene–disease validity:**
  - GenCC lists Strong (Ambry, Labcorp, PanelApp Australia) and Moderate (G2P) ([GenCC](https://thegencc.org/genes/HGNC:25123)).
  - Genomics England rates it Green for skeletal dysplasia ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/309/gene/PKDCC/)).
  - ClinGen has not published a curation ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:25123)).
- **Risk factors:** the established risk is having two carrier parents. Consanguinity was recorded in 3 of 10 individuals in the 2023 aggregate (PMID:36896672) and in the 2026 Indian family ([PMID:41726362](https://academic.oup.com/jcemcr/article/4/2/luag010/8490169)) [H].
- **Environmental risk factors, protective factors, gene–environment interactions:** none were found in the retrieved literature. One fetal report specifically noted no teratogen exposure ([PMID:37592254](https://pmc.ncbi.nlm.nih.gov/articles/PMC10433562/)) [H].

---

## 3. Phenotypes

### 3.1 Aggregate frequencies

Counts are from Table 1 of PMID:36896672 (8 cohort patients plus the 2 Sajan patients) [H]. Denominators vary with available data.

| Feature | Frequency | HPO term |
|---|---|---|
| Rhizomelia, mainly upper limb | 10/10 | HP:0008905 (Rhizomelia); HP:0004991 (Rhizomelic arm shortening); HP:0005792 (Short humerus) |
| Short stature | 8/10 | HP:0004322 (Short stature) |
| Hypertelorism | 6/9 | HP:0000316 (Hypertelorism) |
| Micrognathia | 5/8 | HP:0000347 (Micrognathia) |
| Flat face | 5/8 | HP:0012368 (Flat face) |
| Short fifth digit | 5/9 | HP:0009237 (Short 5th finger) |
| Hearing loss | 4/8 | HP:0000365 (Hearing impairment) |
| High, broad forehead | 4/9 | HP:0000337 (Broad forehead); HP:0011220 (Prominent forehead) |
| Macrocephaly | 3/7 | HP:0000256 (Macrocephaly) |
| Sloping shoulders | 3/8 | HP:0200021 (Down-sloping shoulder) |
| Patellofemoral dislocation | 3/9 | HP:0002999 (Patellar dislocation) |
| Prominent eyes | 3/10 | HP:0000520 (Proptosis) |

All four later individuals (two fetuses and two siblings) also had rhizomelic shortening (PMID:37592254; [PMID:38860479](https://pmc.ncbi.nlm.nih.gov/articles/PMC11165336/); PMID:41726362). That makes rhizomelia 14/14 by my count. This is partly ascertainment, because rhizomelia prompts testing.

### 3.2 Features seen in single or few patients [H]

The human disease does not clearly cause all of these. Several occurred once, some in consanguineous families where a second recessive cause is possible.

- **Skeletal:**
  - HP:0003027 (Mesomelia), milder than the rhizomelia; HP:0009778 (Short thumb); HP:0001156 (Brachydactyly)
  - HP:0000767 (Pectus excavatum); HP:0002673 (Coxa valga); HP:0000878 (11 pairs of ribs)
  - HP:0002970 (Genu varum). The primary paper says varum; a later review table says valgum (PMID:36896672 versus PMID:37592254).
  - HP:0100490 (Camptodactyly of finger) and HP:0002750 (Delayed skeletal maturation), each in one Indian sibling (PMID:41726362)
- **Joint:** chronic joint pain and limited shoulder movement with a diagnosis of juvenile idiopathic arthritis in one patient (PMID:37592254 review table). Terms: HP:0002829 (Arthralgia), HP:0001369 (Arthritis), HP:0006467 (Limited shoulder movement).
- **Facial:** HP:0000343 (Long philtrum); HP:0000219 (Thin upper lip vermilion); HP:0000574 (Thick eyebrow); HP:0000369 (Low-set ears); HP:0005280 (Depressed nasal bridge); HP:0011800 (Midface retrusion).
- **Cardiac:**
  - HP:0001631 (Atrial septal defect) in one cohort patient
  - Atrial and ventricular defects, HP:0001629 (Ventricular septal defect), surgically corrected at age 3 in one Indian sibling
  - HP:0001655 (Patent foramen ovale) in one Sajan patient, per HPO
- **Abdominal wall:** HP:0001537 (Umbilical hernia) in the Indian family. The abstract attributes it to both siblings; the text describes it only for the girl. HP:0001539 (Omphalocele) occurred in one fetus (PMID:38860479).
- **Endocrine, one patient:** HP:0010627 (Anterior pituitary hypoplasia; the paper says only "hypoplastic pituitary"), growth hormone deficiency, and HP:0031098 (Decreased thyroid-stimulating hormone level) (PMID:36896672). TSH, T4 and IGF-1 were normal in the Indian girl (PMID:41726362).
- **Neurological:** HP:0001252 (Hypotonia), HP:0002188 (Delayed CNS myelination) and HP:0001348 (Brisk reflexes) in one Sajan patient each; HP:0007068 (Inferior cerebellar vermis hypoplasia), asymptomatic, in one cohort patient. No consistent intellectual disability was described in the sources I read.
- **Airway and voice:** HP:0001601 (Laryngomalacia); HP:0001609 (Hoarse voice).
- **Other laboratory and systemic findings:** HP:0001875 (Decreased total neutrophil count), mild, in one patient; HP:0012623 (Stage 1 chronic kidney disease), HP:0001513 (Obesity) and HP:0000956 (Acanthosis nigricans) in one patient.
- **Dental:** enamel pitting in one patient; nearest term HP:0006297 (Enamel hypoplasia).

**Hearing loss type.** One Sajan patient had bilateral mild conductive loss, HP:0000405 (Conductive hearing impairment) (PMID:38860479). The type was not specified for the others in the text I retrieved.

### 3.3 Onset, severity, progression

- **Onset:** HP:0003577 (Congenital onset), detectable prenatally from 16 weeks (PMID:38860479).
- **Severity:** variable.
- **Progression:** limb shortening is a developmental trait. Two features may change with age. Facial features such as proptosis and long philtrum were absent in the one adult, which the authors read as facial evolution. That adult also had bilateral patellofemoral degenerative narrowing (PMID:36896672) [H].

### 3.4 Quality of life

No EQ-5D, SF-36 or similar data were found. Plausible burdens are reach limitation, knee instability and pain, hearing loss and short stature. This is inference, not measured impact.

### 3.5 Conflict in the literature: which Sajan patient had which variant

| Source | p.(Tyr217*) | c.639+1G>T |
|---|---|---|
| Sajan abstract (PMID:30478137) | Patient 1 | Patient 2 |
| [OMIM 614150](https://omim.org/entry/614150) (search excerpt) | Patient 1, a teenager | Patient 2, aged 2 years |
| Wang 2024 (by order of text) | Arthritis, patellar dislocation, kidney disease | Hypotonia, laryngomalacia, conductive hearing loss |
| Yan 2023 table | Hypotonia, laryngomalacia, hearing loss | Arthritis, patellar dislocation, kidney disease |

The ages favour Wang's pairing, because arthritis and depressed mood fit a teenager while feeding difficulty and laryngomalacia fit a 2-year-old. Verify this against the Sajan full text before curating patient-level genotype–phenotype links.

---

## 4. Genetic / Molecular Information

**Gene.** PKDCC, protein kinase domain containing, cytoplasmic. HGNC:25123; NCBI Gene 91461; Ensembl ENSG00000162878; UniProt Q504Y2; MANE transcript NM_138370.3 ([HGNC](https://rest.genenames.org/fetch/symbol/PKDCC)). The approved name is misleading, because the protein is secreted.

### 4.1 Published disease variants (NM_138370.3) [H]

| Variant | Protein | Type | Genotype | Source |
|---|---|---|---|---|
| c.651C>A | p.(Tyr217*) | Nonsense | Homozygous | PMID:30478137 |
| c.639+1G>T | Not determined | Splice donor | Homozygous; also compound het with c.785T>G | PMID:30478137; PMID:36896672 |
| c.939dup | p.(Leu314Thrfs*29) | Frameshift | Homozygous | PMID:36896672 |
| c.228dup | p.(Pro77Alafs*95) | Frameshift | Homozygous | PMID:36896672 |
| c.606dup | p.(Leu203Alafs*96) | Frameshift | Homozygous (two sisters) | PMID:36896672 |
| c.290_320del / c.492del | p.(Leu97Profs*123) / p.(Leu165Serfs*65) | Frameshift / frameshift | Compound het | PMID:36896672 |
| c.785T>G | p.(Leu262Arg) | Missense | Homozygous; also compound het | PMID:36896672 |
| c.380dup | p.(Arg129Alafs*43) | Frameshift | Homozygous | PMID:36896672 |
| c.346del / c.994G>T | p.(Pro117Argfs*113) / p.(Glu332Ter) | Frameshift / nonsense | Compound het | PMID:37592254 |
| c.417_423delinsTCATGGGCTCAGTACAC / c.345G>A | p.(Gly140fs*35) / p.(Trp115*) | Frameshift / nonsense | Compound het | PMID:38860479 |
| c.640-2A>T | Not given | Splice acceptor | Homozygous (two siblings) | PMID:41726362 |

The Wang indel is written here in simplified form; the paper uses non-standard notation. The Yan paper contradicts itself on which parent carried which variant.

### 4.2 Classification and population frequency [C]

- A ClinVar search returned 43 pathogenic or likely pathogenic records for PKDCC. These include multi-gene copy-number changes as well as single-gene truncating and splice variants ([ClinVar query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=PKDCC%5Bgene%5D+AND+(clinsig_pathogenic%5BFilter%5D+OR+clinsig_likely_path%5BFilter%5D)&retmode=json&retmax=100)).
- p.(Leu262Arg), VCV001356178: Pathogenic/Likely pathogenic, multiple submitters, no conflicts. gnomAD exome frequency is 0.00001.
- c.639+1G>T, VCV000522098: Pathogenic/Likely pathogenic, multiple submitters, no conflicts. gnomAD exome frequency is 0.00004.
- c.651C>A, VCV000521769: Pathogenic, single submitter.
- c.640-2A>T, VCV003897945: Likely pathogenic.
- **Constraint:** pLI 0 and LOEUF 1.15, consistent with tolerated heterozygous loss ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:25123), citing gnomAD v4.0).

### 4.3 Origin and functional consequence

- All reported variants are germline. No somatic role is described.
- The proposed mechanism is loss of function. No retrieved human study measured RNA, protein or kinase activity from a patient allele.
- For p.(Leu262Arg), modelling predicted destabilisation of about +2.0 kcal/mol (CADD 29.1). The authors said experimental confirmation would be desirable (PMID:36896672) [C].

### 4.4 Modifiers, epigenetics, chromosomal abnormalities

- **Modifiers:** none proven in humans. In mice, loss of Gli3 worsens the phenotype (PMID:23792766) [M].
- **Regulatory variation:** the common SNP rs6740960 at 2p21 "resides in an enhancer that regulates chondrocytic expression of PKDCC" ([PMID:38483448](https://elifesciences.org/articles/82564), eLife 2024) [V/M]. It is associated with jaw shape and cleft risk. It is not a cause of RLSDF, and its effect as a modifier is untested.
- **Epigenetics:** in heterozygous cells, the SNP's derived A allele carried about 8-fold more H3K27ac in chondrocytes than the T allele ([preprint](https://www.biorxiv.org/content/10.1101/2022.09.05.506587v1.full)) [V]. No disease-specific methylation signature was found.
- **Chromosomal:** a 2p21 deletion could in principle supply one null allele. No published RLSDF case with this genotype was found.

---

## 5. Environmental Information

Not applicable on current evidence. No environmental, lifestyle or infectious contributor was found.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **Biallelic PKDCC variants** *lead to* loss or marked reduction of functional VLK. Inferred from variant type; not measured in patients.
2. **Loss of VLK** *results in* reduced tyrosine phosphorylation of secreted and extracellular proteins. The enzyme activity is demonstrated [V] (PMID:25171405); the deficit in patient cartilage is inferred. The chain then branches.
   - **2a. Hedgehog branch:** loss of VLK *removes* a brake on Smoothened, *causing* altered Hedgehog output. VLK's effect on Smoothened is shown in vitro [V] (PMID:31845979). Its contribution to the human disease is inferred.
   - **2b. Matrix and secretory branch:** loss of VLK *alters* matrix composition. Shown in mouse lung [M] (PMID:36920550); inferred for growth plate.
3. **Altered signalling and matrix** *delay* the transition of chondrocytes to flat columnar and then hypertrophic states. The delay is demonstrated in mice [M] (PMID:19097194; PMID:23792766). Its link to 2a or 2b is not resolved.
4. **Delayed chondrocyte maturation** *leads to* delayed endochondral ossification and a shorter mineralised shaft. Demonstrated in mice [M]. One human fetus showed matching histology [H] (PMID:38860479).
5. **Reduced longitudinal growth** *results in* clinical manifestations:
   - **5a.** Short humeri, and less consistently short femora, *cause* rhizomelia and short stature [H].
   - **5b.** Altered craniofacial cartilage and bone *causes* micrognathia, flat face and hypertelorism. Supported by mouse craniofacial data; inferred in humans.
   - **5c.** Hearing loss: mechanism unknown. A middle-ear ossicle or craniofacial origin is plausible for the conductive case only.
   - **5d.** Joint dislocation and later patellofemoral degeneration: mechanism unknown.

**Why the proximal upper limb is most affected has not been explained.** Human tissue does not show it, and all long bones are shortened in null mice.

### 6.2 Protein function and biochemistry

- VLK is a 493-residue protein with a signal peptide (residues 1–32) and a kinase domain (138–493). It is N-glycosylated and located in the Golgi and extracellularly ([UniProt Q504Y2](https://rest.uniprot.org/uniprotkb/Q504Y2)) [C].
- It is "a secreted protein kinase, with preference for tyrosine, that phosphorylates a broad range of secreted and ER-resident substrate proteins" ([PMID:25171405](https://pubmed.ncbi.nlm.nih.gov/25171405/), Cell 2014) [V].
- UniProt lists MMP1, MMP13, MMP14, MMP19 and ERP29 as substrates.
- Knockdown in human trabecular meshwork cells reduced matrix tyrosine phosphorylation and altered cell shape ([PMID:27591737](https://pubmed.ncbi.nlm.nih.gov/27591737/), 2017) [V].

GO terms:
- GO:0004713 (protein tyrosine kinase activity)
- GO:0018108 (peptidyl-tyrosine phosphorylation)
- GO:0042997 (negative regulation of Golgi to plasma membrane protein transport)

### 6.3 Pathways

- **Hedgehog, GO:0007224 (smoothened signaling pathway):** "Vlk can induce lysosomal degradation of Smoothened, a crucial transmembrane signal transducer of the Hedgehog pathway" ([PMID:31845979](https://pubmed.ncbi.nlm.nih.gov/31845979/), Biochem J 2020) [V].
- **Interaction with Gli3:** "Vlk and Gli3 synergize to control the temporal kinetics of chondrocyte differentiation during long bone development." Double mutants had delayed activation of Ihh, Pth1r and Col10a1 ([PMID:23792766](https://pubmed.ncbi.nlm.nih.gov/23792766/), Differentiation 2013) [M].
- **Direction of effect:** Vlk expression rises when Hedgehog signalling is absent, and VLK itself dampens the pathway. The net effect of VLK loss on Hedgehog output in human growth plate is unknown.

### 6.4 Cellular processes

- "FPC and HC formation was delayed in Pkdcc-/- mutants" (FPC, flat proliferative chondrocytes; HC, hypertrophic chondrocytes) ([PMID:19097194](https://pubmed.ncbi.nlm.nih.gov/19097194/), Dev Dyn 2009) [M].
- In the same mice, "only the mineralized regions were shortened, and the cartilage length was normal" [M].
- Human fetal cartilage showed "increased proliferative chondrocytes, widened proliferative bands, and delayed bone mineralization" (PMID:38860479) [H]. This is a single specimen.

GO terms:
- GO:0002062 (chondrocyte differentiation)
- GO:0003418 (growth plate cartilage chondrocyte differentiation)
- GO:0001958 (endochondral ossification)
- GO:0003416 (endochondral bone growth)
- GO:0030198 (extracellular matrix organization)

Cell types:
- CL:0000138 (chondrocyte)
- CL:0000744 (columnar chondrocyte)
- CL:0000743 (hypertrophic chondrocyte)
- CL:0008019 (mesenchymal cell)
- CL:0011012 (neural crest cell)

### 6.5 Molecular profiling and tissue roles outside the skeleton

- **Lung proteomics:** mesenchymal knockout altered "97 proteins with significantly and at least 1.5-fold differential abundance between genotypes". Fibromodulin and matrilin-4 were increased ([PMID:36920550](https://pubmed.ncbi.nlm.nih.gov/36920550/), 2023) [M].
- **Liver:** hepatocyte-specific knockout caused age-related steatosis, inflammation and perivascular fibrosis ([PMID:35293576](https://pubmed.ncbi.nlm.nih.gov/35293576/), 2022) [M]. No human liver disease has been reported in RLSDF.
- **Neurons:** VLK released at synapses promotes the EphB2–NMDA receptor interaction. Sensory-neuron knockout reduced post-surgical pain without changing sensorimotor performance ([PMID:41264708](https://pubmed.ncbi.nlm.nih.gov/41264708/), Science 2025) [M]. Pain sensitivity in patients has not been studied.
- **Not found:** patient transcriptomics, metabolomics, lipidomics, single-cell or spatial data, or functional screens for this disease. Primary immune or metabolic involvement is not described.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary | UBERON:0000976 (humerus); UBERON:0003606 (limb long bone); UBERON:0002516 (epiphyseal plate) |
| Often affected | UBERON:0000981 (femur); UBERON:0001684 (mandible); UBERON:0002397 (maxilla); UBERON:0002446 (patella) |
| Variable or rare | Ear (compartment usually unspecified; UBERON:0001756 (middle ear) is plausible for conductive loss); heart; pituitary; ventral abdominal wall |
| Mouse only | UBERON:0002048 (lung); UBERON:0001716 (secondary palate); UBERON:0000975 (sternum) |
| Subcellular | GO:0005794 (Golgi apparatus); GO:0005576 (extracellular region) |

**Lateralisation.** Limb shortening is described without asymmetry, and patellofemoral disease was bilateral with worse right-sided change in the adult (PMID:36896672) [H]. Cleft palate has not been reported in the human cases I reviewed, unlike the mouse.

---

## 8. Temporal Development

- **Onset:** congenital. Reported prenatal detection was at 16+3 weeks (PMID:38860479) and 22+1 weeks (PMID:37592254) [H].
- **Course:** chronic and lifelong, broadly stable in pattern. There are no formal stages and no remission.
- **Growth:** both Indian siblings grew 1 cm in 6 months, about 2 cm/year (PMID:41726362). The interval is short and needs cautious interpretation.
- **Later life:** the oldest reported age is 43 years (PMID:36896672). No longitudinal natural history study was found.
- **Critical period:** embryonic and fetal endochondral bone formation, inferred from mouse timing [M].

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:**
  - No population figure exists. The published estimate, "between 1 of 127 and 1 of 721", applies only to clinical cohorts with unexplained skeletal dysplasia.
  - The combined count was 4 of 1,695. The authors call the condition "extremely rare in humans" (PMID:36896672) [H].
  - **Do not record 1/127–1/721 as a general population prevalence.**
- **Incidence and carrier frequency:** not published. Individual alleles are very rare (section 4.2).
- **Penetrance:** appears complete for rhizomelia in reported biallelic individuals, but ascertainment bias is strong. Heterozygous relatives were unaffected (PMID:36896672) [H].
- **Expressivity:** variable, especially for extraskeletal features.
- **Anticipation and germline mosaicism:** none reported.
- **Founder effects:** none proven. Two variants, c.639+1G>T and c.785T>G, recurred in apparently unrelated families.
- **Demographics:** reported families include two from China and one from Hyderabad, India. One c.228dup family was also described as Indian by the 2026 authors. Ancestry was not stated for most others.
- **Sex ratio:** 5 female, 3 male and 2 unreported in the 2023 aggregate. No sex bias can be inferred.

---

## 10. Diagnostics

**Clinical suspicion.** Consider PKDCC when rhizomelia is mainly in the arms and is accompanied by facial dysmorphism, short stature or hearing loss. No standardised diagnostic criteria were found.

**Imaging**
- NCIT:C38092 (Skeletal Survey X-Ray) or NCIT:C38101 (X-Ray Imaging). Short humeri were seen in 6 of 8 cohort cases (PMID:36896672) [H].
- Other radiographic findings, each in one patient: mild coxa valga, 11 rib pairs, patellar subluxation.
- NCIT:C222238 (Fetal Ultrasound Imaging). In one fetus, post-termination humeral length was −5.9 SD and femoral length −3.2 SD (PMID:38860479) [H].

**Laboratory and functional tests.** There is no diagnostic biomarker or enzyme assay. Hearing assessment is reasonable given 4/8 affected. Endocrine testing is reasonable if growth fails, based on one patient with pituitary findings. These are my inferences, not guideline statements.

**Genetic testing**
- **First line:** exome (NCIT:C101295 (Whole Exome Sequencing)) or genome sequencing, or a skeletal dysplasia panel that includes PKDCC. All published diagnoses I could assess used exome, genome or panel sequencing.
- **Technical pitfall:** exon 1 contains a GC-rich, low-complexity region. The c.228dup variant was initially missed as a low-confidence call (PMID:36896672) [H]. Check coverage manually when suspicion is high.
- **Segregation:** parental testing is needed to confirm that two variants are in trans.
- **Microarray:** useful to exclude copy-number causes. It was normal in both fetal cases.
- **Not indicated for this disorder:** mitochondrial, repeat-expansion or methylation testing.

**Differential diagnosis**

| Condition | Note |
|---|---|
| MONDO:0019978 (Robinow syndrome) | Clinically suggested in three cohort families |
| MONDO:0018997 (Noonan syndrome) | Top facial-analysis suggestion in 50% of assessed cases |
| MONDO:0008322 (pseudoachondroplasia) | Initial suspicion in one family |
| MONDO:0009779 (autosomal recessive omodysplasia), MONDO:0015776 (rhizomelic chondrodysplasia punctata), MONDO:0007037 (achondroplasia), MONDO:0007793 (hypochondroplasia) | General rhizomelia differentials that I suggest; not drawn from PKDCC papers |

The first three rows are from PMID:36896672 [H]. Molecular testing separates these conditions.

**Screening.** No newborn or population screening exists. Cascade testing of relatives is appropriate once the family variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** no survival statistics exist. Survival into adulthood is documented to age 43 (PMID:36896672) [H].
- **A claim to treat cautiously:** the 2026 report states that most PKDCC variants are incompatible with life (PMID:41726362). The retrieved data do not support this. Both published fetal cases ended in elective termination, and most reported individuals were alive postnatally.
- **Mouse contrast:** null mice die at birth, but that lethality has not been observed as the usual human outcome.
- **Morbidity:** short stature, hearing loss, patellofemoral instability and degeneration, joint pain, and occasional congenital heart disease.
- **Prognostic factors:** no genotype–phenotype correlation is established. No prognostic biomarker is known.

---

## 12. Treatment

**No disease-modifying therapy exists, and no management guideline was found.** ClinicalTrials.gov returned zero studies for PKDCC ([query](https://clinicaltrials.gov/api/v2/studies?query.term=PKDCC&countTotal=true)).

| Intervention | Evidence in RLSDF | NCIT term |
|---|---|---|
| Growth hormone | Not used in the Indian siblings "due to a lack of evidence and awareness" (PMID:41726362). One other patient had GH deficiency; treatment response was not described in the text I read. | None assigned |
| Cardiac defect repair | Performed at age 3 in one patient (PMID:41726362) | None assigned |
| Orthopaedic care for knee instability or deformity | No outcome data; symptom-based | NCIT:C16186 (Orthopedic Surgical Procedure) |
| Hearing support | No outcome data; symptom-based | NCIT:C183182 (Hearing Aid) |
| Physical and occupational therapy | No outcome data; symptom-based | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Genetic counselling | Provided in published families | NCIT:C15240 (Genetic Counseling) |

Limb lengthening, gene, cell and RNA therapies, and pharmacogenomics have no retrieved evidence in this disorder. VLK is being discussed as a pain target (PMID:41264708), which would mean *reducing* its activity. That is not a treatment for RLSDF.

---

## 13. Prevention

- **Primary:** reproductive options for known carrier couples. Recurrence risk is 25% per pregnancy, and preimplantation testing was offered in one family (PMID:38860479) [H].
- **Prenatal testing works in practice:** after one affected fetus, NCIT:C52009 (Amniocentesis) at 19+2 weeks in the next pregnancy found only one familial variant. That child was unaffected at birth and developing normally at 1 year (PMID:37592254) [H].
- **Partner testing:** relevant in consanguineous families. In one, an affected man's wife was also a carrier, giving a 50% risk per pregnancy (PMID:36896672) [H].
- **Secondary and tertiary:** early hearing, cardiac, growth and knee review is reasonable. This is expert-style inference without outcome data.
- **Immunisation, lifestyle, public health and prophylaxis:** no disease-specific measures apply.

---

## 14. Other Species / Natural Disease

- **Orthologues:** mouse Pkdcc, NCBITaxon:10090 (Mus musculus), NCBI Gene 106522, [MGI:2147077](https://www.informatics.jax.org/marker/MGI:2147077); rat RGD:1311939.
- **Conservation:** VLK was described as "a novel vertebrate-specific PK" (protein kinase) ([PMID:19465597](https://pubmed.ncbi.nlm.nih.gov/19465597/), Development 2009) [M]. Its role in long-bone growth is shared by mouse and human.
- **Naturally occurring animal disease:** none found. My OMIA query failed technically, so this is unverified, not a confirmed absence.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Main findings | Source |
|---|---|---|
| *Pkdcc* null mouse (Imuta) | "including short limbs, cleft palate, sternal dysraphia, and shortened intestine" | PMID:19097194 |
| *Vlk* null mouse (Kinoshita) | "Vlk(-/-) mice display neonatal lethality due to respiratory failure"; also lung defects, delayed endochondral ossification and a suckling defect from cleft palate | PMID:19465597 |
| *Vlk;Gli3* double mutant mouse | "the appearance of columnar and hypertrophic chondrocytes is severely delayed" | PMID:23792766 |
| Mesenchyme-specific knockout mouse | "Most of the homozygous mice died shortly after birth"; fewer alveolar type II cells, smaller bronchi | PMID:36920550 |
| Heterozygous mouse | "changes in Pkdcc dosage are associated with quantitative changes in the maxilla, mandible, and palatine bone shape" | PMID:38483448 |
| Hepatocyte-specific knockout mouse | Age-related steatosis and perivascular fibrosis | PMID:35293576 |
| Human ESC-derived neural crest cells and chondrocytes | Enhancer deletion cut PKDCC expression on that allele by about 60% in chondrocytes but not neural crest cells | PMID:38483448 (preprint text) |

MGI lists 8 alleles: 5 targeted and 3 endonuclease-mediated.

**Recapitulation**

| Feature | Human | Null mouse |
|---|---|---|
| Long-bone shortening | Yes, mainly humeri | Yes, all long bones |
| Delayed chondrocyte maturation and mineralisation | Yes, one fetus | Yes |
| Craniofacial change | Yes, mild to moderate | Yes, severe |
| Cleft palate | Not reported | Yes |
| Neonatal respiratory death | Not typical | Yes |
| Hearing loss | 4/8 | Not described in sources read |
| Ventral midline defects | Umbilical hernia, omphalocele (few) | Sternal dysraphia |

**Limitations.** Neonatal death prevents study of postnatal growth, joint disease, hearing and treatment in null mice. A postnatal cartilage-specific knockout or a p.(Leu262Arg) knock-in would address this. I found neither.

---

## 16. Recent Developments (2023–2026)

- **2023:** the seven-family cohort established the phenotypic range, the first missense allele and the first adult (PMID:36896672).
- **2023–2024:** two prenatal cases were reported, one with growth-plate histology (PMID:37592254; PMID:38860479).
- **2024:** common regulatory variation at PKDCC was linked to facial shape and cleft risk (PMID:38483448). A separate study prioritised PKDCC as a bone mineral density gene "previously unlinked to bone metabolism" ([PMID:38683846](https://pubmed.ncbi.nlm.nih.gov/38683846/), PLoS One).
- **2025:** a PKDCC variant, rs12996954, was proposed to contribute to the shared genetics of osteoporosis and rotator cuff tears ([PMID:40866365](https://pubmed.ncbi.nlm.nih.gov/40866365/), Bone Res). Bone density in RLSDF patients or carriers has not been reported.
- **2026:** a consanguineous Indian sibling pair added the c.640-2A>T splice variant and cardiac septal defects (PMID:41726362).

## 17. Key Gaps for Curation

1. Confirm the Sajan genotype–phenotype pairing from the full text (section 3.5).
2. There is no functional testing of any patient allele, including p.(Leu262Arg).
3. The cause of the proximal upper-limb predominance is unknown.
4. The type and mechanism of hearing loss are mostly undefined.
5. The links to pituitary, kidney, arthritis and neutropenia findings rest on single patients. Mark these as low-confidence associations.
6. I could not confirm whether the [2023 skeletal nosology](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/ajmg.a.63132) lists PKDCC, or in which group.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ajmg.a.63132` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 104 |
| Resolved | 100 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 77 |
| Terms named correctly | 76 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0010627` (1 mention) - the report calls it "Anterior pituitary hypoplasia; the paper says only "hypoplastic pituitary"; HP calls it **Anterior pituitary hypoplasia**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618821` (2 mentions)
- `MGI:2147077` (3 mentions)
- `RGD:1311939` (1 mention)

100 of 104 terms resolved to a current term; the rest could not be looked up either way.