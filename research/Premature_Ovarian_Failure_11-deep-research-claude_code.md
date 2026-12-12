---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:48:56.321086'
end_time: '2026-12-05T05:54:07.977634'
duration_seconds: 311.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 11
  mondo_id: MONDO:0014843
  category: Mendelian
  causal_genes: ERCC6
  omim_id: OMIM:616946
  synonyms: premature ovarian failure 11; POF11; premature ovarian failure type 11;
    ERCC6 primary ovarian failure; POF11; primary ovarian failure caused by mutation
    in ERCC6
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
  num_turns: 17
  total_cost_usd: 1.0030755850000002
  session_id: faa06ab3-7e03-450e-b55f-05f686dc875f
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 26
  assistant_text_blocks: 2
citation_count: 18
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 20
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 4
  labels_variant: 5
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 3
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 11
- **MONDO ID:** MONDO:0014843 (if available)
- **Causal gene(s):** ERCC6
- **OMIM:** OMIM:616946
- **Synonyms:** premature ovarian failure 11; POF11; premature ovarian failure type 11; ERCC6 primary ovarian failure; POF11; primary ovarian failure caused by mutation in ERCC6
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 11** covering all of the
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

Still gathering sources. The OMIM and PLoS pages are blocked, so I'm trying Europe PMC to get the primary abstracts.

# Premature Ovarian Failure 11 (POF11; OMIM #616946; MONDO:0014843): ERCC6 / CSB‑PGBD3 research report

**Scope and caveats.** POF11 is the OMIM phenotype assigned to heterozygous variants at the **ERCC6** locus (Cockayne syndrome B protein, CSB; OMIM *609413; 10q11). This report covers that disease only. It does not cover other numbered POF loci. The primary paper is about the **CSB‑PGBD3 fusion transcript** that ERCC6 produces, so variant nomenclature differs between sources (see §4).

**Access limits.**
- I could not open the OMIM page, PubMed, the PLoS site, Orphanet or ClinVar directly; the proxy or a bot check blocked them.
- I read the key primary paper (Qin et al. 2015, PMID 26218421) as full text through Europe PMC (PMC4517778). That fetch was cut off at about 40% of the text, but the part read includes Results, Tables 1–2 and most of the Discussion.
- Copyright limits meant most abstracts reached me paraphrased, so few verbatim quotes appear below.
- **Ontology IDs (HPO, GO, CL, UBERON, NCIT, HGNC) were not retrieved in this session.** They are suggestions from standard vocabularies and should be checked before ingestion.

---

## 1. Disease information

**Overview.** OMIM describes POF11 as follows: "Premature ovarian failure‑11 (POF11) is characterized by secondary amenorrhea and hypergonadotropic ovarian insufficiency, with elevated serum follicle‑stimulating hormone (FSH) levels before age 40 years." OMIM states it is "caused by heterozygous mutation in the ERCC6 gene (609413) on chromosome 10q11" ([OMIM 616946 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/616946), as shown in the search snippet; the full page could not be fetched).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM | #616946 | above |
| MONDO | MONDO:0014843 (given in the brief; NORD shows a MONDO page for "premature ovarian failure 11") | [NORD](https://rarediseases.org/mondo-disease/premature-ovarian-failure-11/) |
| MedGen | C4310783 / 934750 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4310783?cmd=HTOff) |
| LOVD disease | #06075 | [LOVD](https://databases.lovd.nl/shared/diseases/06075) |
| Disease Ontology / MGI | indexed under OMIM:616946 | [MGI](https://www.informatics.jax.org/disease/OMIM:616946) |
| ICD‑10 (umbrella) | E28.3 (primary ovarian failure); not POF11‑specific; not retrieved | — |
| ICD‑11 / MeSH / Orphanet | Umbrella terms only (MeSH "Primary Ovarian Insufficiency"; Orphanet POI). No POF11‑specific Orphanet code was found. Not retrieved. | — |

**Synonyms.** POF11; premature ovarian failure type 11; ERCC6‑related (or CSB‑PGBD3‑related) primary ovarian insufficiency; POI.

**Evidence base.** The evidence is aggregated case and family reports: one family with 4 affected women, 2 sporadic cases, and one further 2‑case family (§4). There are no EHR or registry‑level data.

## 2. Etiology

**Cause.** Monoallelic (heterozygous) germline variants at ERCC6. The variants affect the full‑length CSB protein and/or the CSB‑PGBD3 fusion protein, and impair the response to DNA damage ([Qin et al. 2015, PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778)).
- Qin et al. used whole‑exome sequencing in a non‑consanguineous family with four affected women, then Sanger sequencing in 432 sporadic POF cases.
- They found three novel CSB‑PGBD3 mutations. The mutant proteins showed impaired recruitment to sites of DNA damage.

**Genetic risk factors.** The reported variants are listed in §4. PanelApp Australia rates ERCC6 for "Primary Ovarian Insufficiency/Premature Ovarian Failure" as **Amber (moderate evidence)** ([PanelApp AU](https://panelapp-aus.org/panels/3166/gene/ERCC6/)).

**Environmental risk factors, protective factors and gene–environment interactions.** None specific to POF11 have been reported.
- **Inference, not demonstrated:** CSB works in transcription‑coupled repair of UV and oxidative lesions. Qin et al. used UV, H₂O₂ and laser damage in cell lines. So genotoxic exposures such as chemotherapy, radiation or oxidative stress could plausibly add to the risk in carriers, but no human data exist.
- No GWAS or CTD entries specific to POF11 were retrieved.

## 3. Phenotypes

Frequencies below are counted from 8 heterozygous women with clinical data: 4 familial and 2 sporadic women in Qin 2015, plus 2 in Kuang 2022.

| Phenotype | Suggested HPO (not verified) | Frequency / features | Source |
|---|---|---|---|
| Premature ovarian insufficiency | HP:0008209 | 8/8 (defining) | PMID 26218421; 35975393 |
| Secondary amenorrhea | HP:0000869 | 8/8 with data. Age at amenorrhea 17–37 y (17, 18, 23, 24, 25, 27, 27, 37). Menarche 13–15 y. | PMID 26218421 Table 1; 35975393 |
| Primary amenorrhea | HP:0000786 | One p.V676G (ERCC6) case cited in the Kuang review; that variant is classed likely benign. Not part of the core phenotype. | PMID 35975393 Table 3 |
| Elevated FSH / hypergonadotropic hypogonadism | HP:0008232; HP:0000815 | Index case FSH >40 IU/L twice. Kuang proband FSH 119.3 → 177.0 IU/L, LH 43 → 60 IU/L. | PMID 26218421; 35975393 |
| Undetectable AMH (diminished ovarian reserve) | HP:0031869 (verify) | Kuang proband AMH <0.01 ng/mL on two occasions | PMID 35975393 |
| Female infertility | HP:0008222 | Most carriers had no pregnancy. One familial patient (Ⅲ2) had one birth after 6 years of trying. | PMID 26218421 Table 1 |
| Normal karyotype, stature and intelligence; non‑syndromic | — | Kuang proband 46,XX, normal stature and IQ. No Cockayne syndrome features were reported in carriers. | PMID 35975393 |

**Onset, severity and course.** Onset is adolescent to adult, from 17 to 37 years. Severity is variable within a family: one woman had amenorrhea at 18 and her relative at 37 ([PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778)). The course is progressive and appears irreversible, with FSH rising over 1 year in the Kuang proband ([PMID 35975393](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544206)).

**Quality of life.** No POF11‑specific data. Generic POI morbidity (estrogen deficiency, infertility, bone and cardiovascular risk) is addressed in the 2024 ESHRE/ASRM/CREWHIRL/IMS guideline ([PMID 39647506](https://pubmed.ncbi.nlm.nih.gov/39647506/)).

## 4. Genetic / molecular information

### Gene and locus

**ERCC6** (CSB; OMIM *609413; HGNC:3438; NCBI Gene 2074; IDs not verified here), on 10q11.

### The CSB‑PGBD3 fusion

A PGBD3 piggyBac element sits in intron 5 of ERCC6. It acts as an alternative 3′ terminal exon, so splicing yields a chimeric protein made of CSB exons 1–5 fused to the piggyBac transposase ([Newman et al. 2008, PLoS Genet 4:e1000031, PMC2268245](https://pmc.ncbi.nlm.nih.gov/articles/PMC2268245)).
- The element inserted more than 43 million years ago, and the fusion is conserved and abundant.
- Most CS‑causing CSB mutations still allow the fusion protein to be made.
- The locus makes three products: full‑length CSB, the CSB‑PGBD3 fusion, and a solitary PGBD3 transposase ([PMC3459987](https://pmc.ncbi.nlm.nih.gov/articles/PMC3459987)).

### Reported variants

All are heterozygous and germline.

| Variant (as published) | Region | Type | Patients | Classification | Source |
|---|---|---|---|---|---|
| c.2237G>A, p.G746D (ENST00000515869, fusion transcript) | PGBD3 portion of fusion | missense | 4 affected women in one Han Chinese family, plus an unaffected obligate carrier father | LP in Kuang's review table | PMID 26218421 |
| c.3166G>A, p.V1056I (fusion transcript) | PGBD3 portion | missense | 1 sporadic case (amenorrhea at 25) | LP (Kuang table) | PMID 26218421 |
| c.643G>T, p.E215X (NM_000124.4 p.Glu215Ter) | CSB exon 4 (shared by CSB and the fusion) | nonsense | 1 sporadic case (amenorrhea at 24) | Pathogenic (ClinVar Miner lists it as pathogenic for POF11) | PMID 26218421; [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Premature%20ovarian%20failure%2011/submitter/3/pathogenic) |
| c.2444G>A, p.Gly815Asp (NM_000124.4, exon 13, ATPase domain) | full‑length CSB | missense | Proband aged 19 plus an affected relative; inherited from an unaffected father | LP (PM1+PM2+PP1+PP3) | [PMID 35975393](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544206) |
| c.1769G>T (text says C>T) p.P590L; c.2510G>T p.R837H; c.1389G>T p.Q463H; c.2027T>G p.V676G | full‑length CSB | missense | Single POI cases summarized by Kuang (primary sources not retrieved) | LP / LP / VUS / LB as listed | PMID 35975393 Table 3 |

**Nomenclature warning (my analysis).**
- Qin et al. numbered G746D and V1056I on the *fusion* transcript, where they fall in the PGBD3 part.
- Kuang's Table 3 lists the same c./p. strings as "ERCC6" variants, as though they were on full‑length CSB.
- The codon numbers on the fusion transcript and on canonical NM_000124 do not refer to the same residues. So G746D and V1056I should not be mapped to canonical ERCC6 codons 746 and 1056 without re‑annotation.
- Only E215X lies in sequence shared by both proteins.

**Allele frequency.** G746D was absent from 1000 Genomes and dbSNP build 134 (OMIM snippet). G815D was absent from 1000 Genomes, ExAC and gnomAD, and from 100 controls. The two Qin sporadic variants were absent from 400 controls.

**Functional consequence.** The data are in vitro.
- Mutants were recruited less to laser‑induced DNA damage: 72.94% of cells for wild type vs 22.03% for G746D and 30.30% for V1056I (both p<0.001). E215X did not accumulate at damage sites at all.
- G746D and V1056I bound chromatin with a delay after H₂O₂.
- Cells expressing mutants survived UV less well in clonogenic assays.
- Binding to RNA polymerase II was unchanged for the two missense variants and lost for E215X.

The authors favor a **dominant‑negative** effect over haploinsufficiency. Their reason is that heterozygous carriers in Cockayne syndrome families do not develop POF ([PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778)). Kuang et al. suggest a dominant‑negative or gain‑of‑function effect ([PMID 35975393](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544206)).

**Other genetic layers.** No modifier genes, epigenetic data or chromosomal abnormalities specific to POF11 have been reported. **Allelic disorder:** biallelic ERCC6 loss of function causes Cockayne syndrome B, which is distinct from POF11.

**Contribution to POI overall.** ERCC6 accounts for very little POI. Kuang et al. state that "only seven variants of ERCC6 have been reported in non‑syndromic POI patients." In the largest POI exome study (1,030 patients), known genes explained 18.7% of cases and known plus novel genes 23.5% ([Ke et al., Nat Med 2023, PMID 36732629](https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050)). ERCC6 did not appear in the part of that paper's text that I read. Meiosis and homologous‑recombination genes made up 48.7% of solved cases.

## 5. Environmental information

No environmental, lifestyle or infectious factors specific to POF11 have been reported. For the plausible genotoxic modifiers, see §2.

## 6. Mechanism / pathophysiology

**Causal chain** (from [Qin et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778) unless noted):

1. A heterozygous ERCC6 variant (missense or nonsense) **results in** a mutant CSB‑PGBD3 fusion and/or full‑length CSB protein. *Shown at DNA level.*
2. The mutant protein **leads to** reduced or delayed recruitment to DNA‑damage sites and abnormal chromatin binding after oxidative damage. *Shown in U2OS and HeLa cells.*
   - **Branch A, truncating (E215X):** no accumulation at damage sites and no RNA Pol II binding.
   - **Branch B, PGBD3‑region missense (G746D, V1056I):** delayed recruitment, with RNA Pol II binding preserved.
   - **Branch C, ATPase‑domain missense in full‑length CSB (G815D):** predicted in silico only; no functional data ([PMID 35975393](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544206)).
3. Defective damage response **leads to** less efficient DNA repair and lower survival after UV. *Shown in cell lines.*
4. In the ovary, CSB‑PGBD3 is expressed in **oocyte nuclei** of primordial to antral follicles, not in granulosa cells. *Shown in rhesus macaque ovary.* So the repair defect is **inferred** to act in oocytes.
5. DNA damage building up in long‑lived arrested oocytes **is inferred to lead to** oocyte death and follicle atresia, with damaged follicles accumulating over time. *Inferred, not demonstrated.*
6. Accelerated loss of the follicle pool **results in** loss of ovarian estradiol and inhibin feedback, which **leads to** high FSH and LH, undetectable AMH, secondary amenorrhea and infertility before age 40. *Clinical observation.*

**Pathway context.** The mechanism fits the wider POI theme of DNA repair and meiosis genes (MCM8/MCM9 and others; [PMID 36732629](https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050)). Effects of the PGBD3 fusion on gene expression, such as binding MER85 elements and interferon‑like responses in CSB‑null cells, have been reported in non‑ovarian cells (2012 DNA Repair paper, via [secondary listing](https://www.medchemexpress.com/publications/22483866.html); not verified).

**Suggested terms (not verified).**
- GO: transcription‑coupled nucleotide‑excision repair (GO:0006283); DNA repair (GO:0006281); cellular response to UV (GO:0034644); response to oxidative stress (GO:0006979); ovarian follicle atresia (GO:0001552); oocyte maturation (GO:0001556).
- CL: oocyte (CL:0000023); primary oocyte (CL:0000654); granulosa cell (CL:0000501), which does *not* express the fusion.

**Not available:** metabolic, immune, transcriptomic, proteomic, single‑cell, spatial or CRISPR‑screen data specific to POF11.

## 7. Anatomical structures

- **Primary organ:** ovary (UBERON:0000992), bilateral. Small fibrotic ovaries are typical of POI generally, but no imaging is reported for ERCC6 cases.
- **Tissue:** ovarian follicle (UBERON:0001305), from primordial follicle (UBERON:0000035) onward.
- **Cell:** oocyte nucleus.
- **Subcellular:** nucleus (GO:0005634); DNA‑damage foci / site of DNA damage (GO:0090734).
- **Secondary effects (generic to POI):** bone (osteoporosis risk), cardiovascular system, uterus/endometrium through estrogen deficiency ([PMID 39647506](https://pubmed.ncbi.nlm.nih.gov/39647506/)).

## 8. Temporal development

- **Onset:** after normal menarche at 13–15 years, with insidious secondary amenorrhea between 17 and 37 years. Diagnosis was made at 18–37 years ([PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778); [PMID 35975393](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544206)).
- **Course:** chronic, progressive and lifelong. No spontaneous remission is documented, though one carrier conceived spontaneously after 6 years of trying.
- **Critical window:** the years before follicle depletion. That is the time for fertility counseling or preservation; this is inferred.
- **Staging:** no formal staging system exists.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (OMIM) with **incomplete penetrance and sex limitation**. Unaffected fathers transmitted the variant in both families, and the condition is expressed only in females.
- **Expressivity:** variable, with age at amenorrhea from 18 to 37 years in one family.
- **Anticipation, mosaicism, founder effects, consanguinity:** none reported.
- **Prevalence of POF11:** unknown, probably exceedingly rare; at most about 9 patients from about 4 families are published.
- **Prevalence of POI overall:** 3.7% (95% CI 3.1–4.3) in a 31‑study meta‑analysis ([Golezar et al., Climacteric 2019, DOI 10.1080/13697137.2019.1574738](https://informahealthcare.com/doi/abs/10.1080/13697137.2019.1574738)). Kuang et al. cite about 1% overall and 0.01% under age 20.
- **Populations:** all published POF11 families are **Han Chinese**. The sex ratio is all female by definition.

## 10. Diagnostics

- **Clinical criteria (2024 guideline):** oligo‑ or amenorrhea plus **one elevated FSH >25 IU/L** before age 40. AMH or a repeat FSH is used when the diagnosis is uncertain ([PMID 39647506](https://pubmed.ncbi.nlm.nih.gov/39647506/)).
- **Laboratory tests:** FSH, LH, estradiol, AMH. The Kuang proband had FSH 119–177 IU/L and AMH <0.01 ng/mL.
- **Rule‑outs:** karyotype (46,XX in ERCC6 cases), FMR1 premutation testing, and adrenal/thyroid autoimmunity. These are standard POI work‑up; the guideline says it updated its genetic‑testing recommendations, but I did not retrieve the exact wording.
- **Genetic testing:** a WES or POI gene panel that includes ERCC6 (ERCC6 is on PanelApp AU's POI panel at Amber). Then Sanger confirmation and family segregation, as in [PMID 35975393](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544206).
  - Variants must be annotated on **both** NM_000124 and the CSB‑PGBD3 fusion transcript.
  - CMA, FISH, mtDNA and repeat‑expansion testing are not relevant, apart from FMR1 as a rule‑out.
- **Differential diagnosis:**
  - other monogenic POI (NR5A1, MCM8/9, HFM1, BMP15, FOXL2 and others; [PMID 36732629](https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050));
  - Turner syndrome and X abnormalities;
  - FMR1 premutation;
  - autoimmune or iatrogenic POI;
  - Cockayne syndrome B (biallelic ERCC6; multisystem; not isolated POI).
- **Screening:** no population, newborn or carrier screening exists. Cascade testing of female relatives is possible; this is inferred.

## 11. Outcome / prognosis

- **Survival:** no POF11‑specific data. Mortality is presumably that of POI, where untreated estrogen deficiency raises cardiovascular and bone risk ([PMID 39647506](https://pubmed.ncbi.nlm.nih.gov/39647506/)).
- **Fertility:** markedly reduced; 1 pregnancy among 8 carriers.
- **Prognostic factors:** none known. In Cockayne families, heterozygotes are reported not to develop POF.

## 12. Treatment

There is no POF11‑specific therapy. Management follows the 2024 POI guideline ([PMID 39647506](https://pubmed.ncbi.nlm.nih.gov/39647506/)):

- **Hormone replacement:** estrogen plus progestogen until the average age of menopause. Qin et al.'s patients took estradiol valerate 1–2 mg/day for 21 days with micronized progesterone 200 mg/day for 12 days each month ([PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778)).
  - NCIT suggestions: Hormone Replacement Therapy; Estradiol Valerate; Progesterone. ChEBI: estradiol valerate; progesterone.
- **Other guideline topics:** combined oral contraceptive, testosterone, bone and cardiovascular protection.
- **Fertility:** oocyte donation / IVF. Fertility preservation before depletion is a possible option, inferred.
- **Not available:** gene, cell or RNA therapies, pharmacogenomics, and clinical trials specific to POF11.

## 13. Prevention

- **Primary prevention:** not possible.
- **Counseling:** genetic counseling covering dominant transmission through either parent, incomplete penetrance and sex limitation. Preimplantation or prenatal testing is technically possible.
- **Secondary and tertiary prevention:** early FSH/AMH monitoring of carrier female relatives, with timely HRT to prevent osteoporosis and cardiovascular disease; this is inferred from the guideline framework.
- **Not applicable:** vaccines, public‑health or environmental measures.

## 14. Other species

- No naturally occurring ERCC6‑linked ovarian disease is known in animals (OMIA not retrieved).
- The PGBD3 insertion is primate‑specific: it predates the marmoset–human split, more than 43 million years ago ([PMC2268245](https://pmc.ncbi.nlm.nih.gov/articles/PMC2268245)). **Mice and other non‑primates therefore lack the CSB‑PGBD3 fusion,** which is a key comparative limitation (inferred from the insertion dating).
- The fusion is expressed in rhesus macaque oocytes ([PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778)).
- Zoonotic potential: not applicable.

## 15. Model organisms

- **Mouse Csb mutants:**
  - A truncation knock‑in that mimics a CS‑B patient shows defective transcription‑coupled repair, UV sensitivity and skin‑cancer predisposition ([van der Horst et al., Cell 1997, PMID 9150142](https://pubmed.ncbi.nlm.nih.gov/9150142/)).
  - The null allele Ercc6^tm1Gvh causes postnatal growth retardation ([MGI:1932102](https://www.informatics.jax.org/allele/MGI:1932102)).
  - A study of reproductive performance in NER mutant mice, including CSB, exists ([Utrecht repository](https://dspace.library.uu.nl/handle/1874/8645)), but I did not retrieve its results.
  - No mouse model of POF11 itself (heterozygous, fusion‑specific) was found.
- **Cell models:** U2OS and HeLa cells overexpressing wild‑type or mutant CSB‑PGBD3, used for laser micro‑irradiation, chromatin binding, co‑IP with RNA Pol II, and UV clonogenic survival ([PMID 26218421](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517778)). CSB‑null fibroblasts expressing the fusion have also been used (2012 DNA Repair paper; not verified).
- **Limitations:**
  - Rodents lack the PGBD3 fusion.
  - No in vivo oocyte data exist.
  - Heterozygous mouse ovarian phenotypes are unreported.
  - Variants other than the Qin trio have no functional data.

---

### Key evidence items

- **PMID 26218421** (Qin et al., PLoS Genet 2015; human family and cohort plus in vitro). Three novel CSB‑PGBD3 mutations in 4 familial and 2 of 432 sporadic POF cases. Mutants impaired in recruitment to DNA damage. The fusion localizes to UVA‑induced nuclear repair foci, as evidence that it takes part in DNA repair. (Paraphrased.)
- **PMID 35975393** (Kuang et al., Mol Genet Genomic Med 2022; human family, in silico). Abstract: "A novel heterozygous missense variant, c.2444G > A (p. GLy815Asp) of ERCC6 was identified in the proband."
- **PMID 36732629** (Ke et al., Nat Med 2023; human cohort). Abstract: "We detected 195 pathogenic/likely pathogenic variants in 59 known POI‑causative genes, accounting for 193 (18.7%) cases."
- **PMID 39647506** (ESHRE/ASRM/CREWHIRL/IMS POI guideline 2024; clinical guideline).
- **PMC2268245** (Newman et al., PLoS Genet 2008; molecular). Describes the CSB‑PGBD3 fusion.
- **PMID 9150142** (van der Horst et al., Cell 1997; mouse model).

**Main gaps:** I could not read OMIM, ClinVar or Orphanet records directly. A 55‑patient POI study reporting two heterozygous ERCC6 missense variants (possibly PMID 38310280) was behind a bot check. No POF11‑specific epidemiology, quality‑of‑life, prognosis or treatment data exist.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 9 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0014843` (2 mentions) - the report calls it "given in the brief; NORD shows a MONDO page for "premature ovarian failure 11"; MONDO calls it **premature ovarian failure 11**
- `GO:0006283` (1 mention) - the report calls it "GO: transcription‑coupled nucleotide‑excision repair"; GO calls it **transcription-coupled nucleotide-excision repair**
- `CL:0000023` (1 mention) - the report calls it "CL: oocyte"; CL calls it **oocyte**
- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `UBERON:0001305` (1 mention) - the report calls it "Tissue:** ovarian follicle"; UBERON calls it **ovarian follicle**

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0031869` (1 mention)
- `GO:0005634` (1 mention)
- `MGI:1932102` (3 mentions)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0008222` (1 mention)
- `GO:0006281` (1 mention)
- `CL:0000654` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

20 of 25 terms resolved to a current term; the rest could not be looked up either way.