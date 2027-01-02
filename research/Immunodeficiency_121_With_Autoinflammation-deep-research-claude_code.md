---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T21:06:20.535850'
end_time: '2026-12-30T21:16:28.234023'
duration_seconds: 607.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 121 With Autoinflammation
  mondo_id: MONDO:0971001
  category: Mendelian
  causal_genes: PSMB10
  omim_id: OMIM:620807
  synonyms: IMD121; PSMB10-associated severe combined immunodeficiency; PSMB10-associated
    Omenn syndrome; PSMB10-OS; dominant PSMB10 immunoproteasome deficiency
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
  web_search_requests: 5
  num_turns: 15
  total_cost_usd: 1.2911378399999998
  session_id: 187c83c8-c725-4e04-b8f1-34c01711c977
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 171
  retrieval_calls: 169
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 11
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 103
  verified: 61
  not_found: 0
  obsolete: 0
  unverifiable: 40
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 37
  not_configured: 2
  not_configured_terms:
  - DOID:0061087
  - OMIM:620807
  service_unreachable: 37
  obsolescence_unchecked: 14
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 121 With Autoinflammation
- **MONDO ID:** MONDO:0971001 (if available)
- **Causal gene(s):** PSMB10
- **OMIM:** OMIM:620807
- **Synonyms:** IMD121; PSMB10-associated severe combined immunodeficiency; PSMB10-associated Omenn syndrome; PSMB10-OS; dominant PSMB10 immunoproteasome deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 121 With Autoinflammation** covering all of the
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

Read the three primary papers. Now checking the TUB6 mouse paper, the recessive PRAAS5 entry, and ontology IDs.

Fetching two more recent PSMB10 papers (Kuehn 2025, Onat 2026), then I'll write the report.

# Immunodeficiency 121 With Autoinflammation (IMD121; PSMB10-associated SCID/Omenn syndrome): research report

**Scope.** This report covers **MONDO:0971001 (immunodeficiency 121 with autoinflammation)**, OMIM 620807. It is caused by **heterozygous, mostly de novo, dominant-negative variants in *PSMB10*** (HGNC:9538, proteasome 20S subunit beta 10). PSMB10 encodes β2i (also called MECL-1), a subunit of the immunoproteasome and the thymoproteasome. *PSMB10* also causes a different, **autosomal recessive** disease: proteasome-associated autoinflammatory syndrome 5, MONDO:0030924 (proteasome-associated autoinflammatory syndrome 5), OMIM 619175. That disease comes up here only for comparison. Where I say something is "not available", I searched and found nothing.

**How the evidence was gathered.** All findings come from published case reports and case series of human patients, from mouse work, and from in-vitro studies. No registry or EHR data exist. Several of the primary papers came back only partly as verbatim text (see the caveats at the end).

---

## 1. Disease Information

**Overview.** MedGen/OMIM (via [MedGen C5935616 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C5935616/index.html)) describes the disease this way: *"Immunodeficiency-121 with autoinflammation (IMD121) is a complex immunologic disorder characterized clinically by T-, B-, NK+/- severe combined immunodeficiency (SCID) associated with failure to thrive, erythrodermia, diarrhea, and alopecia."*
- It begins in early infancy.
- Laboratory tests show lymphopenia and eosinophilia.
- HSCT is the main treatment, but it is often complicated by severe inflammation after transplant.

The disease was defined by van der Made et al. in 2024 (PMID 38503300). They found de novo heterozygous *PSMB10* missense variants in six unrelated infants with SCID and Omenn-like features. They concluded that these results *"identify de novo variants in PSMB10 as a monogenic cause of autosomal-dominant SCID-OS within the spectrum of PRAAS-related diseases"* (abstract, as quoted in [PMC11023912](https://pmc.ncbi.nlm.nih.gov/articles/PMC11023912)).

Since then, other reports have widened the phenotype:
- **Liver disease.** Combined immunodeficiency with severe veno-occlusive-disease-like liver disease (Fournier et al., PMID 42170594).
- **Transient T lymphopenia found on newborn screening**, in a child who stayed healthy (Ghosh et al., PMID 41971628).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0971001 (immunodeficiency 121 with autoinflammation) |
| OMIM | 620807 |
| Disease Ontology | DOID:0061087 ([DO](https://disease-ontology.org/term/DOID:0061087/owl)) |
| MedGen | C5935616 |
| Parent concepts | MONDO:0015974 (severe combined immunodeficiency); MONDO:0011338 (Omenn syndrome), phenotypic overlap |
| Orphanet | No IMD121-specific entry found |
| ICD-10/ICD-11 | No specific code found. In practice the general SCID codes would be used (D81.x in ICD-10); I did not verify the exact code |
| MeSH | No specific heading. The general heading "Severe Combined Immunodeficiency" applies; I did not look up its ID |

**Synonyms:** IMD121; PSMB10-associated SCID; PSMB10-associated Omenn syndrome; PSMB10-OS (the term used by van der Made et al., 2024); dominant PSMB10 immunoproteasome deficiency. Kanazawa et al. proposed the umbrella term "PRAAS-ID" for the analogous dominant *PSMB9* disease (PMID 34819510).

---

## 2. Etiology

**Cause.** The disease is purely genetic, from germline heterozygous *PSMB10* variants. In every patient with the SCID/OS or liver-disease form where parents were tested, the variant was de novo:
- 6/6 in PMID 38503300
- 3/3 in PMID 42170594
- 1/1 in PMID 41971628
- 1/1 in PMID 39734035 (variant absent in both parents)

**Genetic risk factors.** The only known risk factor is carrying a pathogenic heterozygous *PSMB10* variant (see §4). Because the variants arise de novo, parental consanguinity does not raise the risk. One family in the Fournier series was consanguineous, but its variant was still de novo.

**Modifiers and protective factors.**
- **Revertant mosaicism protects.** The only long-term survivor in the founding series showed *"genetic rescue through revertant mosaicism overlapping the affected PSMB10 locus"* (PMID 38503300). The mechanism was somatic uniparental disomy of chromosome 16q.
- Onat et al. reported a family with a dominantly segregating splice variant and variable severity, and suggested modifier genes may contribute (PMID 42792891).
- No protective germline variants have been identified.

**Environmental factors and gene–environment interaction.** No environmental cause is known. Infections are triggers and are what drive the disease course:
- Cytomegalovirus (CMV) set off fulminant VOD-like liver failure in one patient (PMID 42170594).
- Varicella-zoster virus (VZV), adenovirus and CMV caused disseminated disease (PMID 38503300).

The β2i subunit is interferon-inducible, so infection-driven interferon signalling is expected to raise demand for immunoproteasome assembly. Fibroblast studies in which IFN-γ worsened assembly defects support this (PMID 41971628), but the clinical link is an inference.

No data are available from CTD, GWAS or other GxE resources.

---

## 3. Phenotypes

Frequencies come from the six-patient founding cohort (van der Made 2024, PMID 38503300, Table 2) unless stated otherwise. Other cases add: 3 patients (Fournier, PMID 42170594), 1 patient (Ghosh, PMID 41971628) and 1 patient (Kuehn, PMID 39734035). Kuehn's NIH patient carries p.G201R, and I could not confirm whether it is a separate person from the AJHG patients.

| Phenotype | HPO | Type | Frequency / details | Onset | Source |
|---|---|---|---|---|---|
| Severe combined immunodeficiency (T−B−NK±) | HP:0004430 (Severe combined immunodeficiency) | Clinical/lab | 6/6 SCID-OS; Fournier PI: T−B−NK+ SCID | Infancy | 38503300; 42170594 |
| Erythroderma / desquamating rash | HP:0001019 (Erythroderma); HP:0040189 (Scaling skin) | Sign | Rash 6/6. Generalized erythroderma with desquamation in 3/6; maculopapular rash in 2/6; mild facial erythema in 1/6. Fournier PIII: atopic dermatitis progressing to erythroderma at 7 months | Rash onset <1–8 weeks | 38503300; 42170594 |
| Diarrhea; intractable diarrhea needing TPN | HP:0002014 (Diarrhea); HP:0002041 (Intractable diarrhea); HP:0033994 (Dependency on parenteral nutrition) | Symptom | 6/6 diarrhea; 2/6 intractable, needing TPN. Fournier PII (from day 15) and PIII (from 4 months) needed parenteral or enteral feeding | Neonatal–infancy | 38503300; 42170594 |
| Failure to thrive | HP:0001508 (Failure to thrive) | Sign | 5/6 | Infancy | 38503300 |
| Alopecia | HP:0001596 (Alopecia) | Sign | 4/5 assessable | Infancy | 38503300 |
| Recurrent / opportunistic infections | HP:0002719 (Recurrent infections) | Clinical | 5/6. Oral candidiasis 3/6 (nearest term HP:0009098 (Recurrent oral thrush)); disseminated or chronic VZV/adenovirus/CMV 3/6 (HP:0032170 (Severe varicella zoster infection), HP:0031692 (Severe cytomegalovirus infection)) | Infancy | 38503300 |
| *Pneumocystis jirovecii* pneumonia | HP:0020102 (Pneumocystis jirovecii pneumonia) | Clinical | 1/6 in AJHG; 2/3 in Fournier (PI, PIII, at 3 months) | ~3 months | 38503300; 42170594 |
| Eosinophilia | HP:0001880 (Increased total eosinophil count) | Lab | Hypereosinophilia 4/6 (720–2,930/µL) | Infancy | 38503300 |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | Sign | 2/6; mild in Fournier PI | Infancy | 38503300; 42170594 |
| Lymphadenopathy | HP:0002716 (Lymphadenopathy) | Sign | 2/6 | Infancy | 38503300 |
| T-cell lymphopenia | HP:0005403 (Decreased total T cell count); HP:0001888 (Decreased total lymphocyte count) | Lab | CD3 below reference in 6/6 (188–1,552/µL). Ghosh: CD3 208/µL at 1 week (from summary) | Neonatal | 38503300; 41971628 |
| Low CD8 / raised CD4:CD8 ratio | HP:5210426 (Decreased total CD8+ T cell count); HP:0033221 (Increased CD4:CD8 ratio) | Lab | Raised ratio in 5/6 (4.5–27.5); progressive loss of CD8 (Kuehn) | Infancy | 38503300; 39734035 |
| Oligoclonal / restricted TCR repertoire; memory skewing | HP:0031430 (Oligoclonal T cell expansion) | Lab | Restricted in all 3 tested; memory phenotype | Infancy | 38503300; 39734035 |
| B lymphopenia | HP:0010976 (Decreased total B cell count) | Lab | Reduced or absent in most; bone-marrow block in B-cell development (individuals 1 and 5) | Infancy | 38503300 |
| Hypogammaglobulinemia | HP:0004313 (Decreased circulating immunoglobulin concentration) | Lab | Low IgG in 6/6 (0.97–5.1 g/L); IgA and IgM low or absent in most | Infancy | 38503300 |
| Hepatic veno-occlusive disease (sinusoidal obstruction) | HP:6000716 (Terminal hepatic lobular vascular occlusion) | Clinical | 3/3 Fournier (one before HSCT, others spontaneous or CMV-triggered); severe VOD after HSCT in AJHG individual 3 | Infancy | 42170594; 38503300 |
| Hepatic fibrosis, ascites, esophageal varices | HP:0001395 (Hepatic fibrosis); HP:0001541 (Ascites); HP:0002040 (Esophageal varix) | Sign/pathology | Fournier PII on histology: perisinusoidal fibrosis, fibrous occlusion of central veins, varices. PIII: refractory ascites | Infancy | 42170594 |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | Lab | PIII: refractory | Infancy | 42170594 |
| Thrombotic microangiopathy | No HP term confirmed | Clinical | Fournier PII (year 1); fatal transplant-associated TMA in AJHG individual 2 | Infancy | 42170594; 38503300 |
| Villous atrophy / enteropathy | HP:0011473 (Villous atrophy) | Pathology | Fournier PII: total villous atrophy at 7 months; long-term enteropathy after HSCT (AJHG individuals 3 and 5) | Infancy | 42170594; 38503300 |
| Encephalopathy | HP:0001298 (Encephalopathy) | Complication | VZV encephalopathy (individual 4, fatal); acute encephalopathy after HSCT (individual 6) | After HSCT | 38503300 |
| Neutropenia (autoimmune, transient) | HP:0001875 (Decreased total neutrophil count) | Lab | Ghosh patient, resolved (from summary) | 3–4 months | 41971628 |

**Onset:** HP:0003623 (Neonatal onset) to HP:0003593 (Infantile onset).

**Severity:** variable but mostly severe. The range runs from transient, asymptomatic T lymphopenia (Ghosh) to fatal SCID-OS or liver failure.

**Quality of life:** no formal QoL instruments have been used. Morbidity is driven by:
- dependence on parenteral nutrition,
- long stays in hospital or intensive care,
- infections,
- complications after HSCT, including end-stage renal disease on hemodialysis and cirrhosis in individual 3 (PMID 38503300).

---

## 4. Genetic/Molecular Information

**Gene.** *PSMB10*, HGNC:9538 (proteasome 20S subunit beta 10), on chromosome 16q22.1 (per MedGen). It encodes β2i/MECL-1, the trypsin-like catalytic subunit of the immunoproteasome and the thymoproteasome. It is interferon-inducible.

**Reported heterozygous variants**

| Variant | Patients | Origin | gnomAD | Evidence |
|---|---|---|---|---|
| c.601G>A p.(Gly201Arg) | 4 (AJHG individuals 1, 2, 4, 6) | De novo | 0 (gnomAD, dbSNP, ExAC) | PMID 38503300 (CADD 35) |
| c.601G>C p.(Gly201Arg) | 1 (individual 3) | De novo | 0 | PMID 38503300 |
| c.166G>C p.(Asp56His) | 1 (individual 5) | De novo | 0 | PMID 38503300 (CADD 28) |
| p.G201R | 1 (NIH patient) | Absent in parents | — | PMID 39734035 |
| p.G209R (c.625G>A, ENST00000358514; cDNA from summary only) | 1 | De novo | Absent (summary) | PMID 41971628 |
| p.Asp205Ala; p.Ser208Phe | 3 (exact patient-to-variant mapping not confirmed verbatim) | De novo | — | PMID 42170594 |
| c.56+1G>A (NM_002801), canonical splice donor | Family with 4 affected members, FMF-like autoinflammation | Dominant segregation | — | PMID 42792891 |

**Nomenclature caveat.** c.601 (G201) and c.625 (G209) are 24 nucleotides (8 codons) apart. This suggests the two papers may number the same glycine on different transcripts or precursor forms. The TUB6 mouse residue G170W is described as homologous to human G209 (PMID 41971628), and one secondary summary gives TUB6 as "c.625G>T p.Gly209Trp, alternative name p.Gly170Trp". **I have not confirmed this equivalence**, so curators should check it against the MANE transcript.

**Clustering.** Gly201, Asp205, Ser208 and Gly209 cluster at the C-terminal end of the β2i propeptide-processed subunit, in the β-ring interface/C-terminal appendage region. Asp56 also lies at the β-ring interface (PMID 38503300). This is an interpretation built from the reported positions.

**Classification.** No ACMG classifications for these variants were retrieved from ClinVar in this session. GenCC lists PSMB10 for IMD121 as autosomal dominant ([GenCC](https://search.thegencc.org/genes/HGNC:9538)). Genomics England PanelApp lists PSMB10 with both monoallelic and biallelic modes ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/1075/gene/PSMB10/)).

**Functional consequence: dominant negative.**
- Fournier: *"Analysis showed poor integration into the proteasome complex of PSMB10 variants, thereby exerting a dominant-negative effect on the PSMB9 subunit"* (PMID 42170594).
- Ghosh: *"Simulations predicted, and biochemical studies confirmed, impaired immunoproteasome assembly and function"* (PMID 41971628).
- The splice variant c.56+1G>A instead lowers full-length transcript (loss of function). Its phenotype is milder and different from SCID, so whether it belongs to IMD121 is uncertain (PMID 42792891).

**Somatic vs germline.** The pathogenic variants are germline (de novo). Somatic events can rescue the phenotype: individual 1 had mosaic UPD of 16q, about 24 Mb in blood (16q21–qter) and about 10 Mb in buccal tissue. These details come from the paper's summary, not verbatim text (PMID 38503300).

**Related genes.**
- PSMB9 (HGNC:9546): the dominant analogue, de novo G156D (PMID 34819510).
- PSMB8 (HGNC:9545): monoallelic PRAAS with immunodeficiency (PMID 42167218).
- Recessive PSMB10 PRAAS5: Sarrabay 2020, PMID 31783057; compound heterozygous PSMB8/PSMB10 patients, PMID 37600812.

**Epigenetics and chromosomal abnormalities.** None described. The 16q UPD is a somatic rescue event, not a cause.

---

## 5. Environmental Information

- **Toxins and lifestyle:** none relevant.
- **Infectious agents:** these are the main complications and triggers, not causes:
  - CMV, NCBITaxon not looked up (CMV triggered VOD in PIII, PMID 42170594)
  - VZV (fatal encephalopathy)
  - adenovirus, norovirus
  - *Pneumocystis jirovecii*
  - *Candida*
  - *Pseudomonas aeruginosa* (fatal sepsis after HSCT)
  - RSV in the Ghosh patient

  Sources: PMIDs 38503300, 42170594, 41971628.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. A heterozygous germline (de novo) missense variant in *PSMB10* (for example p.Gly201Arg, Asp56His, Asp205Ala, Ser208Phe or G209R) **results in** a β2i protein that is expressed but has altered properties. Patient fibroblasts show an extra intermediate band on immunoblot (PMID 38503300).
2. The mutant β2i sits at the β-ring/β-ring interface or C-terminal appendage. It **leads to** poor incorporation into, or stalled assembly of, the 20S immunoproteasome and the thymoproteasome. The evidence is modelling (steric clash with β7/PSMB4), top-down MS (mutant proteoform about 23% vs 77% wild type), and raised assembly chaperones (PMIDs 38503300, 41971628, 42170594). In mice, the TUB6 G170W allele blocks immuno- and thymoproteasome biogenesis (PMID 29654304).
3. Because β1i and β2i depend on each other for co-assembly, the defect **results in a dominant-negative loss** of PSMB9 (β1i), and of fully assembled immunoproteasomes. Effects on PSMB8 vary. Reduced PSMB9 has been shown in HEK293T cells, patient T cells, PBMCs, B-LCLs and fibroblasts (PMIDs 42170594, 39734035, 41971628).
4. **Branch A, thymus (thymic epithelium is shown to express PSMB10; that its loss causes the defect is inferred).**
   - Loss of thymoproteasome and immunoproteasome function in cortical and medullary thymic epithelial cells (PSMB10 is expressed in cTEC/mTEC on scRNA-seq) **leads to** impaired positive selection of CD8 T cells and impaired negative selection of autoreactive T cells.
   - This **results in** T lymphopenia, low CD8, a raised CD4:CD8 ratio and a restricted repertoire (PMID 39734035).
   - Patient HSCs form T cells normally ex vivo in artificial thymic organoids. This points to an "extra-hematopoietic defect, which affects the thymic microenvironment" (PMID 41971628).
5. **Branch B, cell-intrinsic in hematopoietic cells.**
   - Mutant-expressing lymphocytes die selectively (TUB6 mouse, PMID 29654304).
   - Kuehn found slightly impaired generation of CD3+TCRαβ+ cells in organoids and abnormal IL-7 signalling (PMID 39734035).
   - B-cell maturation is impaired, with "near complete block" in bone marrow and limited V(D)J recombination (PMID 38503300).
   - Together these **lead to** T−B−NK± SCID and hypogammaglobulinemia.
6. Oligoclonal, autoreactive memory T cells that escape faulty negative selection **lead to** Omenn-like tissue inflammation: erythroderma, alopecia, enteropathy/diarrhea, eosinophilia and lymphadenopathy. This step is inferred by analogy with classic Omenn syndrome and the authors' interpretation (PMIDs 38503300, 39734035).
7. **Branch C, proteostasis and autoinflammation (partly demonstrated).** Reduced chymotrypsin-like and trypsin-like activity, and accumulation of ubiquitinated proteins (Fournier PIII T cells; Ghosh fibroblasts; both from summaries), place the disease in the PRAAS spectrum. In other PRAAS diseases this drives type I IFN–mediated inflammation. However, the IFN signature in IMD121 was **normal or only mildly raised**: in individual 6, IFI27 was 3× normal and the other ISGs were normal; Fournier PIII was normal. So whether IFN drives the disease in the dominant form is **not established**.
8. **Branch D, endothelium and liver (mechanism unknown, inferred).** A probable endothelial vulnerability **leads to** VOD/sinusoidal obstruction and TMA, both before and after HSCT. Because these occur before transplant, they are not simply conditioning toxicity (PMID 42170594). Because the disease is not purely hematopoietic, it then **results in** severe inflammation after HSCT and high mortality (PMIDs 38503300, 42170594).
9. Immunodeficiency **leads to** opportunistic and disseminated viral infections, which in turn worsen the liver disease (CMV leading to VOD) and cause death.

### Supporting detail

**Pathways (GO):**
- GO:0043248 (proteasome assembly)
- GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process)
- GO:0002474 (antigen processing and presentation of peptide antigen via MHC class I). IFN-treated mutant fibroblasts showed reduced expression of MHC-I antigen-presentation and viral-sensing genes such as TAP2 and OAS1 (PMID 41971628, from summary)
- GO:0045061 (thymic T cell selection)
- GO:0033077 (T cell differentiation in thymus)
- GO:0030183 (B cell differentiation)
- GO:0033151 (V(D)J recombination)
- GO:0060337 (type I interferon-mediated signaling pathway), uncertain role
- GO:0006954 (inflammatory response)

**Protein function:**
- GO:0004298 (threonine-type endopeptidase activity)
- Complex: GO:0005839 (proteasome core complex). No GO "immunoproteasome complex" term was found in OLS.

**Cell types (CL):**
- CL:0000084 (T cell)
- CL:0000625 (CD8-positive, alpha-beta T cell)
- CL:0000624 (CD4-positive, alpha-beta T cell)
- CL:0000236 (B cell)
- CL:0000826 (pro-B cell)
- CL:0000623 (natural killer cell)
- CL:0002293 (epithelial cell of thymus)
- CL:0002364 (cortical thymic epithelial cell)
- CL:0000037 (hematopoietic stem cell)
- CL:0000771 (eosinophil)
- CL:0000057 (fibroblast)
- CL:1000398 (endothelial cell of hepatic sinusoid). This one is inferred from the VOD phenotype

**Molecular profiling:**
- Fibroblast transcriptomics and top-down proteomics (Ghosh)
- Human thymus scRNA-seq showing PSMB10 in TEC subsets (Kuehn)
- PROMIDISα signature clustering with DNA-repair-deficient samples in Fournier PIII. PI also showed reduced radiosensitivity survival, although there were no clinical signs of a DNA-repair disorder (from summary)

No public GEO accession was retrieved. No metabolomics, lipidomics, spatial or CRISPR-screen data exist.

---

## 7. Anatomical Structures Affected

**Primary sites:**
- UBERON:0002370 (thymus)
- UBERON:0002371 (bone marrow), for the B-cell block
- UBERON:0000178 (blood)
- UBERON:0002097 (skin of body)
- UBERON:0002073 (hair follicle), for alopecia
- UBERON:0000160 (intestine) / UBERON:0002108 (small intestine), for villous atrophy
- UBERON:0002107 (liver), for VOD, fibrosis and cirrhosis
- UBERON:0000029 (lymph node)

**Secondary sites:** kidney (TMA, ESRD after HSCT), lung (pneumonitis, PJP) and brain (encephalopathy). I did not look up UBERON IDs for these.

**Subcellular:** proteasome core complex in GO:0005829 (cytosol) and GO:0005634 (nucleus).

**Laterality:** systemic, so not applicable.

---

## 8. Temporal Development

- **Onset:** neonatal to early infancy, from congenital disease.
  - Rash at under 1 to 8 weeks.
  - Diagnosis at 0–13 weeks (PMID 38503300).
  - Diarrhea from day 15; PJP at 3 months (PMID 42170594).
- **Course:** rapidly progressive and often fatal without HSCT in the SCID-OS form. The liver form is relapsing, with VOD flares (Fournier PII had recurrent flares and died in a flare).
- **Exception:** the G209R patient had spontaneous normalisation of T cells and TRECs by about 12 months, with a diverse repertoire (*"the patient developed normal naïve T cell counts and a diverse T cell antigen receptor repertoire"*, PMID 41971628). This was a spontaneous remission.
- **Critical period:** the neonatal window, when newborn TREC screening allows isolation, prophylaxis and planning before infections set in.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Nearly all cases are de novo.
  - The allelic recessive disease PRAAS5 follows HP:0000007 (Autosomal recessive inheritance).
  - One family shows dominant transmission of a splice variant with an FMF-like phenotype (PMID 42792891).
- **Penetrance:** apparently complete for the de novo missense variants. **Expressivity** is variable, from transient lymphopenia to fatal SCID-OS or VOD. No penetrance studies exist.
- **Anticipation:** not described.
- **Germline mosaicism:** not reported. Somatic revertant mosaicism is reported.
- **Founder effects:** none. The recurrent c.601G>A change looks like a mutational hotspot (4 independent de novo events), and c.601G>C is a second change at the same codon. That this is a hotspot is my inference.
- **Epidemiology:** prevalence and incidence are unknown. About 11 heterozygous patients with the SCID/CID/liver form have been published (6 + 1 + 3 + 1, with possible overlap), plus one family with a splice variant.
- **Ancestry:** European; Jewish-Sephardi; North African; mixed German-Japanese.
- **Sex:** 5 males and 1 female in the AJHG series; 1 male and 2 females in Fournier; the Ghosh patient's sex was not captured.
- **Carrier frequency:** not applicable. The variants are absent from gnomAD.

---

## 10. Diagnostics

- **Newborn screening:** low TRECs found individual 6 (PMID 38503300) and the Ghosh patient (PMID 41971628). Van der Made: *"Pathogenic variants in PSMB10 should be sought in SCID newborn screening."*
- **Laboratory tests:**
  - lymphocyte subsets: low T and B cells, low CD8, high CD4:CD8, memory skew, low naive T cells;
  - TCR Vβ / repertoire sequencing (oligoclonal);
  - immunoglobulins (low);
  - eosinophil count (high);
  - PHA proliferation (reduced in 6/6 AJHG patients);
  - liver function tests and Doppler for VOD;
  - an ISG score, which may be normal.
- **Research functional assays:**
  - PSMB9/PSMB10 immunoblot in PBMCs, B-LCLs or fibroblasts (reduced mature β2i and β1i);
  - proteasome activity assays (reduced chymotrypsin-like and trypsin-like activity);
  - native gels for proteasome assembly.
- **Biopsy:**
  - liver: sinusoidal dilatation, perisinusoidal fibrosis, fibrous occlusion of central veins;
  - gut: villous atrophy with lymphocytic infiltrates;
  - bone marrow: block in B-cell development.
- **Genetic testing:**
  - trio WES or WGS was the diagnostic route in all reports;
  - *PSMB10* is on Genomics England PanelApp panels for autoinflammatory disorders, primary immunodeficiency/SCID and inflammatory skin disorders;
  - trio sequencing confirms de novo status;
  - consider testing for somatic UPD or mosaicism (SNP array/haplarithmisis) in long-term survivors.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - Omenn syndrome from RAG1/RAG2, DCLRE1C, IL7R or other genes (V(D)J defects);
  - other SCID forms;
  - PRAAS/CANDLE (PSMB8, PSMB9, PSMA3, POMP, PSMB4), which usually has more interferonopathy features and less SCID;
  - dominant PSMB9 PRAAS-ID (PMID 34819510);
  - VOD with immunodeficiency (SP110, OMIM VODI);
  - maternal engraftment GVHD;
  - DNA-repair SCID (because of radiosensitivity overlap in Fournier PI).

---

## 11. Outcome/Prognosis

- **SCID-OS form:** 6/6 received HSCT. **4/6 died**:
  - TMA at 2 years;
  - VZV encephalopathy in infancy;
  - at 16 years after VOD, cirrhosis and ESRD;
  - at 4 years (sepsis, per summary).

  Of the two survivors, one is an 18-year-old with revertant mosaicism; the other had very short follow-up after HSCT (PMID 38503300).
- **Liver/CID form:** **3/3 died** (PMID 42170594):
  - PI died at day +66 after haplo-HSCT from *P. aeruginosa* sepsis, after fulminant VOD at day +3;
  - PII died in a VOD flare without HSCT;
  - PIII died of fulminant liver failure.
- **Transient form (G209R):** alive and well with normal immunity at 51–66 months of follow-up (the two summaries disagree; PMID 41971628).
- **Prognostic factors suggested by the data:**
  - VOD-like liver disease and endothelial disease (poor);
  - severe inflammatory complications after HSCT;
  - revertant mosaicism (favorable);
  - possibly the specific variant (G209R transient). These variant–outcome links are inferred from a handful of cases.
- **Overall:** mortality is high, about 7 of 10 well-documented patients, depending on how they are counted.

---

## 12. Treatment

No targeted or approved therapy exists, and no clinical trials were found.

| Intervention | NCIT / CHEBI | Evidence / outcome |
|---|---|---|
| Allogeneic HSCT | NCIT:C15431 (Hematopoietic Cell Transplantation) | Standard for SCID. Here it was complicated by severe inflammation, VOD, TMA and GVHD, with 4/6 deaths (38503300) and 1/1 death (42170594). Fournier: *"Very severe endothelial-like disease before and after HSCT and very poor outcomes after HSCT should weigh up the indication of HSCT."* Kuehn notes HSCT is often complicated by poor immune reconstitution (39734035) |
| Conditioning regimens used | Busulfan NCIT:C321 (Busulfan), CHEBI:28901 (busulfan); fludarabine NCIT:C1094 (Fludarabine), CHEBI:94701; treosulfan NCIT:C1257 (Treosulfan), CHEBI:82557 (Treosulfan); ATG NCIT:C278 (Anti-Thymocyte Globulin); alemtuzumab NCIT:C1681 (Alemtuzumab); cyclophosphamide, melphalan, rituximab (terms not looked up) | Varied across the AJHG series. VOD occurred after Flu/Mel and after Bu-based conditioning |
| VOD prophylaxis / treatment | NCIT:C155981 (Defibrotide), CHEBI:753370 (defibrotide) | Given prophylactically to Fournier PI, who still developed fulminant VOD |
| Immunosuppression for liver/TMA/inflammation | NCIT:C2322 (Corticosteroid); NCIT:C1212 (Sirolimus), CHEBI:9168 (sirolimus); NCIT:C406 (Cyclosporine), CHEBI:4031 (cyclosporin A) | Fournier PII: liver disease stabilised for a time, then a fatal flare |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Standard (Fournier PII; Ghosh) |
| Anti-infective prophylaxis | NCIT:C909 (Trimethoprim-Sulfamethoxazole); NCIT:C500 (Fluconazole), CHEBI:46081 (fluconazole) | Ghosh patient; stopped at 12 months after recovery |
| Nutritional support | NCIT:C29484 (Total Parenteral Nutrition) | Intractable diarrhea |
| Protective isolation; delayed live vaccines | — | Ghosh: live MMR and varicella given at 24 months with no adverse event (from summary) |
| Thymus implantation | Not looked up | **Proposed** by Kuehn et al. based on the thymic-epithelial mechanism (39734035). Not yet reported as used |
| JAK inhibitors (baricitinib NCIT:C127012 (Baricitinib), CHEBI:95341 (baricitinib); ruxolitinib NCIT:C77888 (Ruxolitinib)) | — | Used in recessive PRAAS/CANDLE. **No reported use in IMD121**, and the IFN signature is often normal, so the rationale is uncertain |

- **Pharmacogenomics:** not applicable.
- **Gene therapy:** none. A dominant-negative allele would need allele-specific silencing or editing, and the extra-hematopoietic (thymic and endothelial) component limits HSC-based approaches. This last point is my inference.

---

## 13. Prevention

- **Primary prevention:** none possible for de novo variants.
- **Recurrence risk:** low for unaffected parents, but parental germline mosaicism cannot be excluded. Offspring of an affected person have a 50% risk (the splice family shows dominant transmission).
- **Prenatal / preimplantation testing:** possible once the variant is known. No specific guidance has been published.
- **Secondary prevention:** newborn TREC screening, then early diagnosis by WES.
- **Tertiary prevention:**
  - PJP, antifungal and antiviral prophylaxis;
  - IVIG;
  - avoiding live vaccines until immunity recovers;
  - CMV-negative, irradiated blood products (standard SCID practice; not specifically reported for IMD121);
  - CMV surveillance, given that CMV triggered VOD;
  - careful weighing of HSCT and conditioning choices.
- **Genetic counseling:** recommended. No NSGC or ACMG disease-specific guidance exists.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found. OMIA was not searched in detail.
- **Mouse ortholog:** *Psmb10* (MECL-1), in NCBITaxon:10090 (Mus musculus). The TUB6 allele recapitulates the disease (see §15).
- No zoonotic relevance.
- Porcine *PSMB10* has been studied only in genomics and virology contexts (PMIDs 16965406, 31493657), with no disease phenotype.

---

## 15. Model Organisms

**TUB6 mouse** (ENU-induced *Psmb10* p.G170W; Treise et al. 2018, PMID 29654304), NCBITaxon:10090 (Mus musculus).
- **Homozygotes:** *"severe combined immunodeficiency (SCID) and systemic sterile autoinflammation in homozygotes, and a selective T cell defect in heterozygotes"*. They have T−B−NK− SCID, smaller body size and shorter lifespan. Secondary summaries add hyperkeratosis, alopecia, neutrophilic infiltration, lipoatrophy and athymia.
- **Heterozygotes:**
  - selective T-cell defect, with hypothymia and T lymphopenia per Ghosh;
  - CD8 T cells fail to make IFN-γ against *Listeria* LLO91–99;
  - a raised CD4:CD8 ratio.

  This mirrors the human heterozygous phenotype.
- **Mechanism:** *"structural changes in the C-terminal appendage of β2i that prevent the biogenesis of immuno- and thymoproteasomes"*. This causes selective death of cells expressing the mutant.
- **Contrast with knockout:** *Psmb10* knockout mice have no thymic defect or T lymphopenia (cited in PMID 41971628, from summary). This shows that IMD121 is a dominant-negative or toxic assembly disorder, not simple loss of β2i.
- **Limitations:** the mouse lacks a documented VOD/liver or TMA phenotype, and the ENU allele differs from the patient residues. G170W is described as homologous to human G209, with the equivalence caveat noted in §4.
- **Cellular models:**
  - patient dermal fibroblasts, with or without IFN-γ;
  - EBV-B-LCLs;
  - PBMCs;
  - HEK293T overexpression of V5-tagged mutants;
  - artificial thymic organoids from patient CD34+ HSCs (PMIDs 38503300, 39734035, 41971628, 42170594).
- **Other models:** no zebrafish, *Drosophila*, iPSC or organoid models beyond ATO were found. Yeast β2 mutagenesis was used for structural interpretation (PMID 29654304).
- **Resources:** MGI lists OMIM:620807 ([MGI](https://www.informatics.jax.org/disease/OMIM:620807)). I did not verify a TUB6 MGI allele ID.

---

## Key references

| PMID | Citation |
|---|---|
| 38503300 | van der Made CI, …, Hoischen A. *Expanding the PRAAS spectrum: De novo mutations of immunoproteasome subunit β-type 10 in six infants with SCID-Omenn syndrome.* Am J Hum Genet 2024;111(4):791–804. https://pmc.ncbi.nlm.nih.gov/articles/PMC11023912 |
| 39734035 | Kuehn HS, …, Notarangelo LD. *Thymic and T-cell intrinsic critical roles associated with SCID and Omenn syndrome due to a heterozygous variant (G201R) in PSMB10.* J Allergy Clin Immunol 2025;155(4):1378–1385.e2 |
| 42170594 | Fournier B, …, Ebstein F. *Novel de novo dominant PSMB10 variants in three patients with immune deficiency and liver disease.* J Hum Immun 2026;2(1):e20250096. https://rupress.org/jhi/article/2/1/e20250096/278475 |
| 41971628 | Ghosh S, …, Meiners S, Hauck F. *Dominant-negative PSMB10 disrupts immunoproteasome assembly and leads to transient T lymphopenia.* J Hum Immun 2026;2(3):e20250129. https://rupress.org/jhi/article/2/3/e20250129/281735 |
| 42792891 | Onat UI, …, Tahir Turanli E. *A Novel Dominantly Segregating PSMB10 Splice-Site Variant in Familial Autoinflammatory Disease…* Genes 2026;17(9):997 |
| 29654304 | Treise I, …, Busch DH. *Defective immuno- and thymoproteasome assembly causes severe immunodeficiency.* Sci Rep 2018;8:5975. https://www.nature.com/articles/s41598-018-24199-0 |
| 31783057 | Sarrabay G, et al. *PSMB10, the last immunoproteasome gene missing for PRAAS.* J Allergy Clin Immunol 2020;145(3):1015–1017.e6 (recessive PRAAS5, for comparison) |
| 37600812 | *Identification of eight novel proteasome variants in five unrelated cases of PRAAS.* Front Immunol 2023;14:1190104 |
| 34819510 | Kanazawa N, et al. *Heterozygous missense variant of PSMB9 causes neonatal-onset autoinflammation and immunodeficiency.* Nat Commun 2021;12:6819 (analogous dominant disease) |

## Caveats

- **Partial verbatim text.** Full texts of PMIDs 38503300, 42170594 and 41971628 were only partly retrieved as verbatim text. Details marked "from summary" (TUB6 extra features, Ghosh lymphocyte numbers and follow-up length, Fournier mechanistic data and variant-to-patient mapping, the 16q UPD sizes) should be checked against the full articles.
- **Unconfirmed variant equivalence.** That G201R (c.601) and G209R (c.625) are the same residue under different numbering is unconfirmed.
- **Missing classifications.** ClinVar classifications, an Orphanet code, ICD codes and a MeSH ID were not retrieved.
- **Missing HP term.** No HP term was confirmed for thrombotic microangiopathy or for elevated IgE.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 103 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 40 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 37 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0061087` (3 mentions)
- `OMIM:620807` (3 mentions)

### Terms the ontology service could not be reached for

37 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0015974` (1 mention)
- `HP:0004430` (1 mention)
- `HP:0002014` (1 mention)
- `HP:0002041` (1 mention)
- `HP:0001596` (1 mention)
- `HP:0009098` (1 mention)
- `HP:0010976` (1 mention)
- `HP:6000716` (1 mention)
- `HP:0001395` (1 mention)
- `HP:0001541` (1 mention)
- `HP:0001873` (1 mention)
- `HP:0003593` (1 mention)
- `GO:0043161` (1 mention)
- `GO:0002474` (1 mention)
- `GO:0030183` (1 mention)
- `GO:0004298` (1 mention)
- `GO:0005839` (1 mention)
- `CL:0000625` (1 mention)
- `CL:0000623` (1 mention)
- `CL:0000057` (1 mention)
- `UBERON:0002370` (1 mention)
- `UBERON:0002371` (1 mention)
- `UBERON:0002108` (1 mention)
- `GO:0005829` (1 mention)
- `GO:0005634` (1 mention)
- `HP:0000006` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C321` (1 mention)
- `NCIT:C1094` (1 mention)
- `CHEBI:82557` (1 mention)
- `NCIT:C155981` (1 mention)
- `NCIT:C2322` (1 mention)
- `NCIT:C1212` (1 mention)
- `CHEBI:9168` (1 mention)
- `CHEBI:4031` (1 mention)
- `NCIT:C121331` (1 mention)
- `NCIT:C909` (1 mention)

### Terms whose obsolescence could not be checked

14 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0033994` (1 mention)
- `HP:0001508` (1 mention)
- `HP:0033221` (1 mention)
- `HP:0003623` (1 mention)
- `GO:0060337` (1 mention)
- `GO:0006954` (1 mention)
- `CL:0002364` (1 mention)
- `CL:0000037` (1 mention)
- `CL:1000398` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0000029` (1 mention)
- `NCIT:C1257` (1 mention)
- `NCIT:C1681` (1 mention)
- `CHEBI:753370` (1 mention)

61 of 103 terms resolved to a current term; the rest could not be looked up either way.