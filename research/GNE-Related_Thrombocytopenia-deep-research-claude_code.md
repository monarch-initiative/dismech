---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-09T02:52:38.728181'
end_time: '2026-12-09T02:59:06.863773'
duration_seconds: 388.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GNE-Related Thrombocytopenia
  mondo_id: MONDO:0958325
  category: Mendelian
  causal_genes: GNE
  omim_id: OMIM:620757
  synonyms: GNE-related macrothrombocytopenia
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
  - claude-opus-5-5
  web_search_requests: 9
  num_turns: 19
  total_cost_usd: 1.5024867050000001
  session_id: 28e9fd02-c7fa-4af3-ad34-1162e4b06c2e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 25
  verified: 23
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.08
  relevance_assessed: 23
  on_topic: 12
  unresolved_references:
  - DOI:10.1182/blood-2018-04-847798
  - DOI:10.7499/j.issn.1008-8830.2412065
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 34
  not_configured: 4
  not_configured_terms:
  - OMIM:620757
  - GARD:0027007
  - MEDGEN:1861803
  - UMLS:C5935593
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GNE-Related Thrombocytopenia
- **MONDO ID:** MONDO:0958325 (if available)
- **Causal gene(s):** GNE
- **OMIM:** OMIM:620757
- **Synonyms:** GNE-related macrothrombocytopenia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GNE-Related Thrombocytopenia** covering all of the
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

Still gathering sources; fetching the mouse-model and mechanism papers next, then checking ontology IDs.

# GNE-related thrombocytopenia (THC12): research report

**Scope.** This report covers MONDO:0958325 (thrombocytopenia 12 with or without myopathy), OMIM:620757. The causal gene is **GNE**, HGNC:23657, "glucosamine (UDP-N-acetyl)-2-epimerase/N-acetylmannosamine kinase", at 9p13.3, gene OMIM 603824 (HGNC REST record, retrieved this session).

**Sources and their limits.**
- **PubMed:** the E-utilities calls were denied by the session's permissions, and pubmed.ncbi.nlm.nih.gov sent a browser check. PMIDs below therefore come from PMC article pages or search-result metadata, and each is labelled with how it was obtained.
- **OMIM:** the full text of 620757 could not be fetched (mirror returned HTTP 420). OMIM content appears only as search-engine summaries and is labelled that way.
- **Orphanet, ClinVar, gnomAD and ClinGen** were not reached. No claims below rely on them.
- **Ontology terms** were checked through EBI OLS4 or HGNC in this session.

---

## 1. Disease information

**Overview.** THC12 is an autosomal recessive congenital thrombocytopenia caused by biallelic GNE variants. It is usually severe and often macrothrombocytic. A GNE myopathy (Nonaka/HIBM-type) phenotype appears in a minority of patients, usually later in life. The proposed mechanism is reduced platelet sialylation, leading to faster platelet clearance, mainly in the liver.

**Identifiers** (from the MONDO:0958325 record in OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0958325 (thrombocytopenia 12 with or without myopathy) |
| OMIM | OMIM:620757 |
| GARD | GARD:0027007 |
| MedGen | MEDGEN:1861803 |
| UMLS | UMLS:C5935593 |

- **Synonym:** MONDO's exact synonym is "GNE-related macrothrombocytopenia". The OMIM symbol is THC12 (search summary of OMIM 620757).
- **Orphanet, ICD-10/11, MeSH:** not retrieved. No dedicated codes were found. Assume these fall under generic thrombocytopenia codes until checked.
- **Type of data:** all evidence is aggregated case reports and small family series (about 31 patients in 19 families by 2025, per [Lin & Chen 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12234136)). There are no registry or EHR data.

**Lump/split calls to make explicitly.** GNE underlies three separate MONDO entities:
- MONDO:0958325 (thrombocytopenia 12 with or without myopathy)
- MONDO:0011603 (GNE myopathy)
- MONDO:0010028 (sialuria)

OMIM lumps "with or without myopathy" into THC12. Some myopathy-plus-thrombocytopenia families (Izumi 2014) were first reported as GNE myopathy. Two decisions are needed:
- whether patients with both phenotypes are annotated to THC12, GNE myopathy, or both;
- whether sialuria (a dominant gain-of-function disorder, by model knowledge, not retrieved) is excluded.

The second is a recommendation, not a sourced fact.

## 2. Etiology

**Cause.** The cause is biallelic germline GNE variants, either homozygous (often in consanguineous families) or compound heterozygous. Support:
- [Futterer et al., Blood 2018, PMID 29941673](https://pmc.ncbi.nlm.nih.gov/articles/PMC6238157): "a UK consanguineous family of Pakistani origin with 2 cousins with severe thrombocytopenia" (primary literature).
- [Revel-Vilk et al., Blood 2018, PMID 30171045](https://pmc.ncbi.nlm.nih.gov/articles/PMC6202914): "We have identified 9 affected individuals from 3 unrelated families" (primary literature).

**Risk factors.** The only identified risk factors are genetic: biallelic GNE variants, with consanguinity raising the chance of homozygosity. No environmental risk factors have been reported.

**Possible modifiers (hypothesis only).** [Bottega et al., Haematologica 2022](https://haematologica.org/article/view/haematol.2021.279689/73858) propose that GNE variants might cause thrombocytopenia only together with other genetic factors. They name ANKRD18A, FRMPD1, FLNB and PRKACG as candidates. These are untested leads, not established modifiers.

**Protective factors and gene–environment interactions.** None reported.

## 3. Phenotypes

Phenotype frequencies are given as counts from the case series. HPO terms were checked in OLS4.

| Phenotype | HPO | Frequency, onset and severity | Source |
|---|---|---|---|
| Thrombocytopenia, usually severe | HP:0001873 (Thrombocytopenia) | 29 of 30 patients with recorded counts had severe thrombocytopenia. Onset was "primarily in the neonatal period or early childhood". | Lin & Chen 2025, PMID 40583713 (literature review) |
| Macrothrombocytopenia | HP:0040185 (Macrothrombocytopenia) | 26 of 28 patients tested ("Twenty-six cases presented with macrothrombocytes"). The index case in that report had a normal MPV. | Lin & Chen 2025 |
| Increased MPV | HP:0011877 (Increased mean platelet volume) | MPV of 15.0 and 10.4 fL against a reference of 7.68–10.0 fL (Futterer 2018). MPV of 18.9–19.4 fL in one family (Revel-Vilk 2018). | primary literature |
| Bruising and epistaxis | HP:0000978 (Bruising susceptibility), HP:0000421 (Epistaxis) | "all affected family members report bruising ± epistaxis" (Revel-Vilk 2018) | primary literature |
| Petechiae | HP:0000967 (Petechiae) | The most common bleeding sign in reviewed cases. Bottega's patients had only grade 1 bleeding. | Lin & Chen 2025; Bottega 2022 |
| Menorrhagia, including hemorrhagic corpus luteum | HP:0000132 (Menorrhagia) | Women in Revel-Vilk 2018 had "severe menorrhagia and recurrent episodes of hemorrhagic corpus luteum requiring red cell and platelet transfusions" | primary literature |
| Neonatal intracranial or intraventricular hemorrhage | HP:0002170 (Intracranial hemorrhage), HP:0030746 (Intraventricular hemorrhage) | Futterer's proband had "bilateral intraventricular hemorrhages". Zieger's patient had "intracranial bleeding" after birth. Bottega notes only 2 of 20 reviewed patients had severe or life-threatening bleeding. | PMIDs 29941673, 35052006 |
| Gastrointestinal bleeding (neonate) | HP:0002239 (Gastrointestinal hemorrhage) | One twin had "detectable traces of blood in her stools" | [Li et al. 2020, PMID 33198675](https://pmc.ncbi.nlm.nih.gov/articles/PMC7670786) |
| Abnormal platelet aggregation | HP:0030402 (Abnormal platelet aggregation) | "Platelet aggregation … was severely impaired" in one patient; this was not consistent across reports | [Zieger 2022, PMID 35052006](https://pmc.ncbi.nlm.nih.gov/articles/10064489) |
| Raised immature platelet fraction | No matching HPO term found (OLS4 returned only HP:6001239 "Reduced circulating reticulated platelet count", which is the opposite) | IPF of 87% and 83% (Futterer); 55.2% against a reference of 1.6–4.7% (Revel-Vilk P9); 39–89% (Bottega); all 7 patients tested in the review were raised | primary literature |
| Later-onset GNE myopathy | HP:0002460 (Distal muscle weakness); biopsy HP:0003805 (Rimmed vacuoles) | "4 cases progressed to GNE myopathy in adulthood" (Lin & Chen 2025). Izumi 2014 siblings had a rimmed-vacuole myopathy; OMIM summarizes onset as late teens. | Lin & Chen 2025; Izumi 2014 |

**Inheritance and onset.** HP:0000007 (Autosomal recessive inheritance); HP:0003623 (Neonatal onset).

**Quality of life.** No formal QoL data (EQ-5D, SF-36 or similar) were found. Reported burden includes:
- dependence on regular transfusions in infancy (Bottega 2022);
- weekly transfusions (Zieger 2022);
- "hospitalization" for epistaxis and hematomas (Futterer 2018).

## 4. Genetic and molecular information

**Gene.** GNE (HGNC:23657) encodes a bifunctional enzyme: an N-terminal UDP-GlcNAc 2-epimerase and a C-terminal ManNAc kinase. GO term checked: GO:0009384 (N-acylmannosamine kinase activity). OLS4 returned no hit for the epimerase activity term, so none is given.

**Reported variants.** Variants below are as published. Protein numbering differs between GNE isoforms; Bottega uses NM_001128227.3, and the other papers do not always state a transcript. Normalize to one transcript before entering variants in the KB.

| Report | Variant(s) | Zygosity |
|---|---|---|
| Izumi 2014 (Neuromuscul Disord 24:1068; DOI 10.1016/j.nmd.2014.07.008; PMID not confirmed) | p.V603L / p.G739S | compound heterozygous, with myopathy |
| Futterer 2018 (PMID 29941673) | p.G416R (no c. notation in the text that was read) | homozygous |
| Revel-Vilk 2018 (PMID 30171045), family 1 | c.1516_1517delinsTT, p.Gly475Phe | as published |
| Revel-Vilk 2018, family 2 | c.1457T>C, p.Leu486Pro | homozygous |
| Revel-Vilk 2018, family 3 | c.1649A>G, p.Asn550Ser + c.562C>T, p.His188Tyr | see note below |
| Li 2020 (PMID 33198675) | c.1351C>T, p.Arg451* + c.1330G>T, p.Asp444Tyr | compound heterozygous, twins |
| Zieger 2022 (PMID 35052006) | c.1250C>T, p.Thr417Met + c.1259G>A, p.Arg420Gln | compound heterozygous |
| Noordermeer 2022 (PMID 35255501) | c.1259G>A, p.R420Gln | homozygous, siblings of non-consanguineous parents |
| Bottega 2022 | c.1546_1547delinsAG, p.Val516Arg (P1); c.1724C>G, p.Thr575Arg (P2) | homozygous |
| Huang 2024 (PMID 38237079) | c.1781G>A, p.Cys594Tyr + c.2204C>G, p.Pro735Arg | compound heterozygous |
| Lin & Chen 2025 (PMID 40583713) | c.612G>A, p.Trp204Ter + c.1639G>A, p.Gly547Ser | compound heterozygous |

Note on Revel-Vilk family 3: Bottega reports that p.His188Tyr is in cis with p.Asn550Ser, a known myopathy variant. That would mean family 3 does not have a simple two-allele genotype, and it should be checked before curation.

**Variant classes.** Mostly missense variants clustered in the ManNAc kinase domain. Two nonsense alleles occur, each only in trans with a missense allele: p.Arg451* (Li 2020) and p.Trp204Ter (Lin & Chen 2025). Variant counts reported:
- "27 mutation sites" across 31 patients (Lin & Chen 2025);
- "15 different variants," 7 of them also reported in GNE myopathy (Bottega 2022).

**Genotype–phenotype.** Bottega 2022 describes seven isolated-thrombocytopenia variants (p.Asp444Tyr, p.Gly447Arg, p.Gly506Phe, p.Val516Arg, p.Leu517Pro, p.Thr575Arg, p.Gly578Ser) clustered within about 130 amino acids of the ManNAc kinase domain:
- Asp444, Gly447 and Thr575 sit in the ADP pocket;
- Gly506 and Gly578 are near the substrate site;
- the authors note that in vitro mutation of Asp444 "abolishes kinase function while retaining epimerase activity" (paraphrased by the fetch agent, not an exact quote).

**Functional consequence.** Loss of function in de novo sialic acid synthesis. Huang 2024 (search-result snippet): "Both C594Y and P735R are loss-of-function mutations with respect to de novo sialic acid biosynthesis." Noordermeer 2022 showed that the 420Q construct "did not" restore glycosylation in HEK293 GNE-knockout cells (in vitro).

**Not retrieved:** ClinVar classifications, gnomAD frequencies and ClinGen validity. No ClinGen gene–disease validity curation for THC12 was retrieved, and none should be assumed. Origin is germline; there are no somatic, epigenetic or chromosomal data.

## 5. Environmental information

None reported. This is a monogenic disorder with no known environmental, lifestyle or infectious trigger.

## 6. Mechanism and pathophysiology

**Causal chain.**

1. Biallelic GNE variants, mostly in the ManNAc kinase domain, **lead to** reduced GNE activity in de novo sialic acid synthesis (UDP-GlcNAc to ManNAc to ManNAc-6-P to Neu5Ac). Evidence: in vitro (Huang 2024; Noordermeer 2022 HEK293 rescue failure).
2. Reduced flux to CHEBI:17012 (N-acetylneuraminic acid) and CHEBI:16556 (CMP-N-acetyl-beta-neuraminic acid) **results in** hyposialylated platelet glycoproteins (GO:1990743, protein sialylation). Evidence:
   - Revel-Vilk 2018: "patient platelets demonstrated decreased levels of sialic acid on platelets" (P = .003);
   - Zieger 2022: "a statistically significant decrease in α−2,3-sialic acid", with α-2,6 sialylation raised, which they call of "currently unknown" significance;
   - Noordermeer 2022: increased RCA-1 binding.
   - Bottega 2022 found an abnormal transferrin glycoform pattern, but Noordermeer found normal transferrin glycosylation, so systemic glycosylation findings are inconsistent.
3. Loss of α-2,3 sialic acid **exposes** terminal β-galactose. Zieger 2022: "Loss of α−2,3-sialylation correlated with galactose reciprocal exposure of terminal β-galactose moieties." Noordermeer also found substantial GPIbα clustering.
4. Exposed galactose **leads to** recognition and clearance of platelets in the liver by the Ashwell–Morell receptor on hepatocytes (CL:0000182, hepatocyte) and by macrophage galactose lectin / Kupffer cells (CL:0000091, Kupffer cell). Evidence:
   - Noordermeer 2022 (direct): autologous platelet scan "showed a very short platelet half-life of 16 hours", with a spleen:liver ratio of 0.33 indicating "hepatic sequestration";
   - Zieger 2022: clearance "may be due to increased clearance via lectin receptors" (stated as a hypothesis);
   - the Kupffer-cell step is supported directly only in the Slc35a1 mouse ([Ma et al., Haematologica 2021](https://haematologica.org/article/view/9723)), so applying it to GNE is an inference.
5. Shortened platelet survival **results in** thrombocytopenia with a compensatory production signature: raised IPF (all series) and increased megakaryocytes in bone marrow (Bottega 2022). Noordermeer found normal TPO, which they read as evidence that clearance rather than reduced production drives the thrombocytopenia.
   - **Branch 5b (unresolved):** a production defect may also contribute. Bottega saw "immature, small, hypolobulated" megakaryocytes. Platelet production (GO:0030220, platelet formation) is impaired in the Slc35a1 mouse. The relative contribution of production versus clearance in GNE patients has not been established.
6. Severe thrombocytopenia, plus a platelet function defect in some patients (Zieger 2022: impaired aggregation and reduced CD62P/CD63 secretion), **leads to** mucocutaneous bleeding and, in neonates, intracranial hemorrhage.
7. **Branch 7 (muscle):** reduced sialylation in skeletal muscle fibers (CL:0008002, skeletal muscle fiber) **may lead to** GNE myopathy years later in some patients. Why platelets are hit early and muscle late is unexplained. Bottega hypothesizes that megakaryocytes and platelets are more sensitive to reduced kinase activity or substrate binding (speculative).

**Additional mechanistic evidence.**
- Huang 2024 (mouse): homozygous P735R embryos had "defective angiogenesis" and abnormally accumulated embryonic megakaryocytes in the perineural vascular plexus. This suggests a vascular role for de novo sialylation as well.

**Terms.**
- GO: GO:0046380 (N-acetylneuraminate biosynthetic process); GO:0009384 (N-acylmannosamine kinase activity); GO:1990743 (protein sialylation); GO:0030220 (platelet formation).
- CL: CL:0000233 (platelet); CL:0000556 (megakaryocyte); CL:0000182 (hepatocyte); CL:0000091 (Kupffer cell).
- CHEBI: CHEBI:16264 (UDP-N-acetyl-alpha-D-glucosamine); CHEBI:63153 (N-acetyl-D-mannosamine); CHEBI:17012 (N-acetylneuraminic acid); CHEBI:16556 (CMP-N-acetyl-beta-neuraminic acid).

**Not available:** omics, single-cell or proteomic profiling. A 2021 Frontiers in Immunology report ([PMC8630651](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8630651/)) is titled to describe "moderate complement activation" with decreased platelet sialylation. Its text could not be fetched, so its findings are a lead only.

## 7. Anatomical structures

| Level | Structures |
|---|---|
| Primary | UBERON:0000178 (blood), platelets; UBERON:0002371 (bone marrow), megakaryocytes |
| Clearance organ | UBERON:0002107 (liver); UBERON:0002106 (spleen) contributes less (spleen:liver ratio 0.33, Noordermeer) |
| Secondary | UBERON:0001134 (skeletal muscle tissue), in the minority who develop myopathy; brain, through neonatal hemorrhage |
| Subcellular | GO:0005829 (cytosol), where GNE acts; GO:0005794 (Golgi apparatus), where sialylation takes place. The Golgi localization is model knowledge, not retrieved for this disease. |

## 8. Temporal development

- **Onset:** congenital. Thrombocytopenia is usually found at birth or in the neonatal period. In Bottega 2022, platelets were 5×10⁹/L at birth (P1) and 4×10⁹/L "in the first hours of life" (P2).
- **Course:** lifelong and chronic. No spontaneous remission has been reported.
- **Myopathy:**
  - Bottega notes myopathy "typically appears in the third decade".
  - Homozygotes for p.Gly506Phe or p.Gly578Ser aged 24–42 had only two subclinical myopathy features.
  - Because myopathy can appear years later, a child without myopathy cannot be called "isolated" for life.
- **Critical period:** the neonatal period, because of the intracranial hemorrhage risk (Futterer 2018; Zieger 2022).

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. Carrier parents are unaffected: Zieger 2022 reports the parents each carry one variant and are unaffected, and Noordermeer reports normal platelet counts in the parents.
- **Prevalence:** unknown; ultra-rare. About 31 patients in 19 families had been reported by 2025 (Lin & Chen 2025). Bottega notes that thrombocytopenia has been reported in only a few of the nearly 1,000 people with GNE alterations. This raises the possibility of incomplete penetrance of the platelet phenotype, or of allele specificity; that is an inference.
- **Populations:** families of Pakistani, Egyptian, Moroccan, Israeli, Chinese, German, Dutch and Japanese origin. Consanguinity is common, but compound heterozygotes also occur.
- **Not available:** founder variants for THC12, carrier frequency and sex ratio. Anticipation is not expected and not reported.

## 10. Diagnostics

- **Blood count and smear:** severe thrombocytopenia, often with macrothrombocytes and raised MPV. MPV can be normal (Lin & Chen 2025 index case).
- **Immature platelet fraction:** markedly raised, pointing to consumption or clearance.
- **Platelet lectin flow cytometry (research use):**
  - reduced MAL II / α-2,3 binding (Revel-Vilk);
  - reduced ACG and WGA binding with raised β-galactose exposure (Zieger);
  - increased RCA-1 binding (Noordermeer).
- **Platelet survival scintigraphy:** half-life of 16 h in one patient (Noordermeer).
- **TPO level:** normal in the Noordermeer siblings.
- **Transferrin isoelectric focusing:** abnormal in Bottega 2022 and normal in Noordermeer 2022, so it is not a reliable screen.
- **Bone marrow:** increased megakaryocytes, with immature and hypolobulated forms (Bottega).
- **Genetic testing:** in all published cases the diagnosis came from exome sequencing or thrombocytopenia panels (Futterer: whole-exome sequencing in the UK-GAPP study; Bottega: whole-exome sequencing). Include GNE on inherited thrombocytopenia panels. Specific GTR panels were not retrieved.
- **Myopathy follow-up:** CK at baseline (normal in Bottega's patients). Further muscle surveillance is a reasonable suggestion, not a guideline.
- **Differential diagnosis** (inferred from the literature context):
  - immune thrombocytopenia: Izumi's siblings had raised platelet-associated IgG, which risks misdiagnosis;
  - neonatal alloimmune thrombocytopenia;
  - SLC35A1-CDG (same pathway; Bottega compares the two);
  - other macrothrombocytopenias.
- **Guidelines:** none exist.

## 11. Outcome and prognosis

- **Mortality:**
  - In the 2025 review, 3 patients had HSCT; 2 died and 1 reached a normal platelet count (Lin & Chen 2025).
  - Neonatal intracranial hemorrhage is the main cause of severe morbidity.
  - Survival data are not available.
- **Morbidity:** transfusion dependence, menorrhagia, and possible adult-onset myopathy in some patients (4 of 31 in the 2025 review).
- **Prognostic factors:** none validated. A severe or life-threatening bleeding history was rare, 2 of 20 patients (Bottega 2022).

## 12. Treatment

| Intervention | NCIT | Evidence and response |
|---|---|---|
| Platelet transfusion | NCIT:C15366 (Platelet Transfusion) | Standard support. Futterer used HLA-matched platelets. |
| IVIG | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Ineffective. Bottega: high-dose IVIG and steroids gave no improvement. Review: IVIG and/or steroids "疗效不佳" (poor efficacy) in 12 patients. |
| Corticosteroids | NCIT:C2322 (Corticosteroid) | Ineffective (as above). |
| Romiplostim | NCIT:C52183 (Romiplostim) | Partial response. Noordermeer: "ameliorated bleeding symptoms substantially" but "the platelet count remained low". Bottega: P1 kept platelets above 25×10⁹/L on 4 µg/kg/week; P2 had an "extremely unstable" response at up to 10 µg/kg/week. Zieger: no response. |
| Eltrombopag | NCIT:C71634 (Eltrombopag) | No response in Zieger 2022. Across TPO-RA or rhTPO, 5 of 10 reviewed patients improved (Lin & Chen 2025). |
| Oseltamivir (sialidase inhibitor) | NCIT:C62061 (Oseltamivir) | Ineffective in Zieger 2022 and in 2 patients in the 2025 review. |
| Allogeneic HSCT | NCIT:C15431 (Hematopoietic Cell Transplantation) | Curative for the platelet phenotype in Zieger's patient: "375 G/L" at 11 months after HSCT. Two of 3 reviewed HSCT patients died. HSCT would not be expected to prevent myopathy (inference). |
| Splenectomy | NCIT:C15328 (Splenectomy) | No reports found. Clearance is mainly hepatic, which argues against a benefit (inference). |

**Experimental options.**
- ManNAc or sialic acid (Neu5Ac) supplementation is being developed for GNE myopathy. For THC12 it is only mentioned as a possible future option (Lin & Chen 2025), and no use in THC12 has been reported. Specific NCT numbers were not retrieved.

**Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** carrier testing and genetic counseling for families with a known variant, including prenatal or preimplantation testing. This is reasoning from autosomal recessive inheritance; no THC12-specific guideline exists.
- **Secondary prevention:** cascade testing of siblings. There is no newborn screening.
- **Tertiary prevention:**
  - a delivery and neonatal plan for an at-risk pregnancy, given the neonatal intracranial hemorrhage cases;
  - avoiding antiplatelet drugs;
  - managing menorrhagia;
  - long-term follow-up for myopathy.

These are clinical inferences, not sourced recommendations.

## 14. Other species

No naturally occurring GNE-thrombocytopenia has been reported in animals. OMIA was not searched. Mouse ortholog: *Gne*, NCBITaxon:10090 (Mus musculus); the NCBI Gene ID was not retrieved.

## 15. Model organisms (NCBITaxon:10090, Mus musculus)

| Model | Phenotype | Recapitulates THC12? | Source |
|---|---|---|---|
| Constitutive *Gne*⁻/⁻ | Embryonic lethal: "no Gne−/− mice were born from 16 litters comprising 122 total offspring" (search-result snippet) | No | J Neuromuscul Dis 2025, PMID 41417753 |
| Tamoxifen-inducible systemic *Gne* deletion in adults | "uniform fatality within 30 days of gene deletion with spontaneous bleeding, thrombocytopenia, and anemia" (search-result snippet) | Yes for platelets and bleeding, but more severe than in humans (anemia, death) | PMID 41417753 |
| Skeletal muscle-specific *Gne* deletion | No bleeding and no muscle pathology at 60 or 270 days | No | PMID 41417753 |
| *Gne* P735R knock-in (patient allele) | Homozygotes had "cerebral hemorrhages as early as embryonic day 11" and died at E11.5–E12.5, with defective angiogenesis and accumulated megakaryocytes | Models the neonatal intracranial hemorrhage risk. Adult platelet phenotype not testable. | [Huang et al., Blood Adv 2024;8(4):991–1001, PMID 38237079](https://read.qxmd.com/read/38237079/novel-gne-missense-variants-impair-de-novo-sialylation-and-cause-defective-angiogenesis-in-the-developing-brain-in-mice) |
| Pathway model: megakaryocyte/platelet *Slc35a1*⁻/⁻ (Pf4-Cre) | Thrombocytopenia, impaired megakaryocyte maturation, Kupffer-cell clearance of desialylated platelets | A pathway analog, not GNE | Ma et al. 2021, DOI 10.3324/haematol.2019.225987 |
| HEK293 GNE-knockout cells | Used for variant rescue assays (420Q failed to rescue) | In vitro functional assay | Noordermeer 2022 |

The ab

The report was essentially complete — only the final sentence of the model-organisms section was cut off. Here is that closing sentence and the citation summary:

## 15 (conclusion)

The absence of a viable constitutive knockout and the embryonic lethality of patient-allele knock-ins mean there is **no established adult mouse model of the isolated platelet phenotype**. The best available mimic is the inducible systemic deletion, but it is more severe than human disease (adds anemia and death), and the closest mechanistic model (clearance of desialylated platelets by Kupffer cells) comes from the *Slc35a1* mouse, a different gene in the same pathway.

---

## Citation summary (with how each identifier was obtained)

| Citation | ID source |
|---|---|
| Izumi et al., Neuromuscul Disord 2014;24(12):1068–1072; DOI 10.1016/j.nmd.2014.07.008 | journal metadata via search; **PMID not confirmed** |
| Futterer et al., Blood 2018 — PMID 29941673, DOI 10.1182/blood-2018-04-847798 | PMC6238157 page |
| Revel-Vilk et al., Blood 2018 — PMID 30171045, DOI 10.1182/blood-2018-04-845545 | PMC6202914 page |
| Li et al., BMC Med Genet 2020;21:224 — PMID 33198675, DOI 10.1186/s12881-020-01163-2 | PMC7670786 page |
| Bottega et al., Haematologica 2022;107(3):750–753 — DOI 10.3324/haematol.2021.279689 | journal page; **PMID not confirmed from the article itself** (a later reference list cited it as PMID 34788986 — treat as unverified) |
| Zieger et al., Thromb Haemost 2022;122(7):1139–1146 — PMID 35052006, DOI 10.1055/s-0041-1742207 | PMC10064489 page |
| Noordermeer et al., Blood Adv 2022;6(11):3347–3351 — PMID 35255501, DOI 10.1182/bloodadvances.2021006830 | PMC9198933 page |
| Huang et al., Blood Adv 2024;8(4):991–1001 — PMID 38237079 | search-result metadata |
| Lin & Chen, Zhongguo Dang Dai Er Ke Za Zhi 2025;27(6):723–730 — PMID 40583713, DOI 10.7499/j.issn.1008-8830.2412065 | PMC12234136 page |
| Ma et al., Haematologica 2021;106(3):759–769 — DOI 10.3324/haematol.2019.225987 (*Slc35a1* mouse, pathway analog) | journal model-summary page |
| Frontiers in Immunology 2021 (complement + platelet sialylation) — PMC8630651 | **text not retrievable; findings are a lead only** |
| J Neuromuscul Dis 2025 — PMID 41417753 (inducible *Gne* mouse) | search-result metadata; full text not fetched |

**Key caveats for curation, repeated here so they aren't lost:**
- OMIM 620757 full text was never fetched (HTTP 420); all OMIM content above is from search-engine summaries and should be re-verified against the primary entry.
- PubMed E-utilities and ClinVar/gnomAD/ClinGen/Orphanet were not reachable this session — **no variant classifications, allele frequencies, or ClinGen validity assertions are sourced**, and none should be assumed.
- Variant protein numbering differs by transcript across papers; normalize to one GNE transcript before entering variants.
- The Izumi and Bottega PMIDs are **unconfirmed** and flagged as such.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 23 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1182/blood-2018-04-847798` (1 mention) - Identifier did not resolve to a record
- `DOI:10.7499/j.issn.1008-8830.2412065` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 34 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620757` (2 mentions), reported as "OMIM"
- `GARD:0027007` (1 mention), reported as "GARD"
- `MEDGEN:1861803` (1 mention), reported as "MedGen"
- `UMLS:C5935593` (1 mention), reported as "UMLS"

48 of 53 terms resolved to a current term; the rest could not be looked up either way.