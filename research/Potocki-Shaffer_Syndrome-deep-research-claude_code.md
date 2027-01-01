---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-29T02:56:31.485240'
end_time: '2026-12-29T03:06:06.979170'
duration_seconds: 575.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Potocki-Shaffer Syndrome
  mondo_id: MONDO:0011022
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:601224
  synonyms: 11p11.2 deletion; proximal 11p deletion syndrome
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
  web_search_requests: 5
  num_turns: 25
  total_cost_usd: 1.7141197500000003
  session_id: bfa60873-e3d9-45e0-a510-b9322454b363
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 210
  retrieval_calls: 209
  assistant_text_blocks: 3
citation_count: 62
reference_validation:
  total_references: 51
  verified: 50
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.02
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 50
  on_topic: 32
  off_topic: 3
  off_topic_references:
  - PMID:22899865
  - PMID:16140033
  - PMID:42274306
  unresolved_references:
  - PMID:24129737
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 92
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 66
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 1
  not_configured_terms:
  - OMIM:601224
  service_unreachable: 63
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Potocki-Shaffer Syndrome
- **MONDO ID:** MONDO:0011022 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:601224
- **Synonyms:** 11p11.2 deletion; proximal 11p deletion syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Potocki-Shaffer Syndrome** covering all of the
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

## Result counts

- **Broad query** (esearch, `"Potocki-Shaffer" OR PHF21A OR "proximal 11p deletion"`): **94 total**. All 94 PMIDs came back in one response (retmax 94).
- **PubMed listing** (`"Potocki-Shaffer"`, size=100, MEDLINE format): the page does not show a total count. The two queries are different, so their counts are not comparable.
- **Coverage:** I have full metadata for 23 records from verbatim page text, a title and date for one more, and 13 more from a model-extracted summary of the truncated remainder. I did not get metadata for the other esearch PMIDs.

Sources read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=100&retmode=json&term=%22Potocki-Shaffer%22+OR+PHF21A+OR+%22proximal+11p+deletion%22 and https://pubmed.ncbi.nlm.nih.gov/?term=%22Potocki-Shaffer%22&size=100&format=pubmed (read at offsets 0 and 39909; the rest was summarized, not verbatim). The fallback URL was not needed.

Esearch PMIDs (94): 43060611, 43023432, 42872620, 42868745, 42640988, 42488505, 41968606, 40784402, 40622422, 39941055, 39817906, 39482003, 39395799, 39262995, 38572415, 38562691, 38472694, 38264805, 38255677, 38167072, 37994140, 37904995, 37633153, 37528014, 37463940, 37463833, 36876344, 36873892, 36843358, 36555772, 36321364, 36305691, 36225318, 36158052, 35999597, 35270630, 34879425, 34540896, 33954026, 33836758, 33769443, 33764016, 33126574, 32446308, 31649809, 31523167, 31255281, 30988160, 30910347, 30797056, 30487643, 30105631, 29755455, 29362722, 28571721, 28431867, 28127865, 27855486, 27124303, 27058439, 26333423, 26077434, 25988573, 25653495, 24780589, 24376213, 24010488, 23239541, 22913728, 22822387, 22770980, 22453831, 22347157, 20186793, 20140962, 19439607, 19222835, 18501190, 17687328, 17394647, 17290930, 17085781, 16684532, 16140033, 15852040, 15702131, 15666301, 15325272, 14872200, 14674231, 12457403, 11903336, 11137991, 11017806

## Articles from the PubMed listing

Source key: **V** = verbatim page text. **S** = model-extracted summary of the truncated part, unverified. Titles are quoted as shown on the page.

| PMID | First author | Year | Journal | Title | Src |
|---|---|---|---|---|---|
| 33126574 | Trajkova S | 2020 | Brain Sci | "New Insights into Potocki-Shaffer Syndrome: Report of Two Novel Cases and Literature Review." | V |
| 36321364 | Yaga T | 2023 | Pediatr Int | "Potocki-Shaffer syndrome revealed in a WAGR syndrome case with multiple exostoses." | V |
| 20140962 | Swarr DT | 2010 | Am J Med Genet A | "Potocki-Shaffer syndrome: comprehensive clinical assessment, review of the literature, and proposals for medical management." | V |
| 30797056 | Wissman SD | 2020 | Eur J Med Genet | "Hypertension in Potocki-Shaffer syndrome: A case report." | V |
| 42872620 | Çalış Karanfil F | 2026 (ahead of print) | Strabismus | "Potocki-Shaffer syndrome associated with Brown syndrome: expansion of the ocular phenotype in a child with an 11p11.2-p11.12 deletion." | V |
| 20186793 | Levenson D | 2010 | Am J Med Genet A | "New information, recommendations for Potocki-Shaffer syndrome." | V |
| 24376213 | Ferrarini A | 2014 | Am J Med Genet A | "Potocki-Shaffer deletion encompassing ALX4 in a patient with frontonasal dysplasia phenotype." | V |
| 28127865 | McCool C | 2017 | Am J Med Genet A | "Potocki-Shaffer syndrome in a child without intellectual disability-The role of PHF21A in cognitive function." | V |
| 34879425 | Delplancq G | 2022 | Neuropediatrics | "The Largest Germline Heterozygous Deletion Encompassing Potocki-Shaffer and WAGR Syndromes Loci to Date: A Case Report." | V |
| 32446308 | Meng Y | 2020 | Hereditas | "Identification of a 6-month-old baby with a combination of WAGR and Potocki-Shaffer contiguous deletion syndromes by SNP array testing." | V |
| 25653495 | Sohn YB | 2015 | J Korean Med Sci | "The first Korean patient with Potocki-Shaffer syndrome: a rare cause of multiple exostoses." | V |
| 23239541 | Montgomery ND | 2013 | Am J Med Genet A | "A 137-kb deletion within the Potocki-Shaffer syndrome interval on chromosome 11p11.2 associated with developmental delay and hypotonia." | V |
| 14674231 | Chien WH | 2003 | Acta Paediatr Taiwan | "Potocki-Shaffer syndrome: report of one case." | V |
| 11903336 | Hall CR | 2001 | Clin Genet | "Familial case of Potocki-Shaffer syndrome associated with microdeletion of EXT2 and ALX4." | V |
| 22913728 | Cohen A | 2012 | Clin Genet | "Intellectual disability and craniofacial anomalies explained: one more gene associated with Potocki-Shaffer syndrome." | V |
| 15702131 | Brémond-Gignac D | 2005 | Eur J Hum Genet | "Combination of WAGR and Potocki-Shaffer contiguous deletion syndromes in a patient with an 11p11.2-p14 deletion." | V |
| 22822387 | Palka C | 2012 | Mol Syndromol | "Delayed Diagnosis of Potocki-Shaffer Syndrome in a Woman with Multiple Exostoses and Mental Retardation." | V |
| 15852040 | Wakui K | 2005 | Eur J Hum Genet | "Construction of a natural panel of 11p11.2 deletions and further delineation of the critical region involved in Potocki-Shaffer syndrome." | V |
| 22770980 | Kim HG | 2012 | Am J Hum Genet | "Translocations disrupting PHF21A in the Potocki-Shaffer-syndrome region are associated with intellectual disability and craniofacial anomalies." | V |
| 28571721 | Porter RS | 2018 | Neuroscience | "Transcriptome Analysis Revealed Impaired cAMP Responsiveness in PHF21A-Deficient Human Cells." | V |
| 15666301 | Chuang L | 2005 | Am J Med Genet A | "Interstitial deletion 11(p11.12p11.2) and analphoid marker formation results in inherited Potocki-Shaffer syndrome." | V |
| 36555772 | Butera A | 2022 | Int J Mol Sci | "PHF21A Related Disorder: Description of a New Case." | V |
| 33769443 | Baugher EC | 2021 | Am J Clin Pathol | "Multiple Osteochondromas Comorbid With Enlarged Parietal Foramina, Elongated Styloid Processes, and Tibiofibular Synostosis." | V |
| 36876344 | Poole RL (S only) | 2023 | Clin Dysmorphol | "The PHF21A neurodevelopmental disorder: an evaluation of clinical data from 13 patients." | V title, S author |
| 24780589 | Romeike BF | 2014 | Clin Neuropathol | "Spectrum of genes involved in a unique case of Potocki Schaffer syndrome with a large chromosome 11 deletion." | S |
| 36158052 | Lee C | 2022 | Mol Syndromol | "Novel Pathogenic Variant (c.1171A>T) in PHF21A in a Female with Intellectual Disability and Craniofacial Anomalies." | S |
| 19222835 | Almind GJ | 2009 | Mol Cytogenet | "11p Microdeletion including WT1 but not PAX6, presenting with cataract, mental retardation, genital abnormalities and seizures: a case report." | S |
| 27058439 | Abdul Jalil MF | 2016 | Clin Neurol Neurosurg | "Congenital biparietal foramina presenting with multiple concussions." | S |
| 33836758 | Chen X | 2021 | BMC Med Genomics | "11p11.12p12 duplication in a family with intellectual disability and craniofacial anomalies." | S |
| 26333423 | Labonne JD | 2015 | Am J Med Genet A | "A microdeletion encompassing PHF21A in an individual with global developmental delay and craniofacial anomalies." | S |
| 17290930 | Romeike BF | 2007 | Clin Neuropathol | "Proximal chromosome 11p contiguous gene deletion syndrome phenotype: case report and review of the literature." | S |
| 30487643 | Hamanaka K | 2019 | Eur J Hum Genet | "De novo truncating variants in PHF21A cause intellectual disability and craniofacial anomalies." | S |
| 39482003 | Chen CP | 2024 | Taiwan J Obstet Gynecol | "Prenatal diagnosis of a 14-Mb 11p11.2-p13 deletion by chromosome microarray analysis in a pregnancy with fetal recombinant..." (truncated on page) | S |
| 31649809 | Kim HG | 2019 | Mol Autism | "Disruption of PHF21A causes syndromic intellectual disability with craniofacial anomalies, epilepsy, hypotonia, and neurobehavioral problems including autism." | S |
| 25988573 | Chen X | 2015 | Mol Reprod Dev | "Derivation of normal diploid human embryonic stem cells from tripronuclear zygotes with analysis of their copy number variation and loss of heterozygosity." | S |
| 11017806 | Wu YQ | 2000 | Am J Hum Genet | "Haploinsufficiency of ALX4 as a potential cause of parietal foramina in the 11p11.2 contiguous gene-deletion syndrome." | S |
| 41968606 | George AM | 2026 | Am J Med Genet A | "High-Resolution Genomic Characterization of WAGR Spectrum Disorder..." (truncated on page) | S |

Notes on the table:
- 36876344: the abstract is cut off at "Potocki-Shaffer syndrome (PSS) is a rare neurodevelopmenta". Its first author comes only from the summary.
- 20186793 and 22913728 have no abstract on the page (a 2010 introductory article and a 2012 comment).
- 36321364 has no abstract on the page.

## Verbatim abstract sentences (PSS and PHF21A articles)

Quotes are from the verbatim page text and are each under 125 characters.

- **33126574 (Trajkova):** "We found 23 full PSS cases (ALX4, EXT2, and PHF21A), 14 cases with EXT2-ALX4, and three with PHF21A only." / "PHF21A is likely to be the causative gene."
- **20140962 (Swarr):** "six patients with the Potocki-Shaffer syndrome were identified and evaluated" / "an association of Potocki-Shaffer syndrome with sensorineural hearing loss and autistic behaviors"
- **30797056 (Wissman):** "While hypertension has been noted in three patients with PSS, it has not been described in most patients with this syndrome."
- **42872620 (Çalış Karanfil):** "This report documents the first known association between Potocki-Shaffer syndrome and Brown syndrome" / "a heterozygous 6.903-Mb deletion at 11p11.2-p11.12"
- **24376213 (Ferrarini):** "Deletions in this region have been described in patients with Potocki-Shaffer syndrome (PSS)"
- **28127865 (McCool):** "haploinsufficiency of PHF21A contributes to the intellectual disability and craniofacial abnormalities in PSS"
- **34879425 (Delplancq):** "We describe here a 9-month-old girl harboring the largest germline heterozygous deletion characterized so far." / "Array-comparative genomic hybridization characterized a 29.6 Mb deletion."
- **32446308 (Meng):** "SNP array revealed a large (26.25 Mb)deletion" (spacing as printed)
- **25653495 (Sohn):** "chromosomal microarray analysis identified an 8.6 Mb deletion at 11p11.2"
- **23239541 (Montgomery):** "Fewer than 40 individuals with PSS have been reported" / "translocations interrupting PHF21A have been associated with intellectual disability and craniofacial anomalies"
- **14674231 (Chien):** "Cytogenetic study revealed deletion of chromosome 11 from p11.12 to p11.2 in this proband and his mother"
- **11903336 (Hall):** "a microdeletion of 11(pll.2p11.2) with multiple exostosis and biparietal foramina without mental retardation" (OCR text as printed)
- **15702131 (Brémond-Gignac):** "The deletion therefore includes EXT2, ALX4, WT1 and PAX6."
- **22822387 (Palka):** "a deletion of ∼2.3 Mb on chromosome 11p11.21" / "the diagnosis was suggested only when we examined her at adult age"
- **15852040 (Wakui):** "The full spectrum of PSS manifests when deletions are at least 2.1 Mb in size" / "at least one gene related to mental retardation is likely located between D11S554 and D11S1385/D11S1319"
- **22770980 (Kim HG):** "the ID and CFA phenotypes are both caused by haploinsufficiency of a single gene, PHF21A, at 11p11.2."
- **28571721 (Porter):** "Genetic evidence has implicated haploinsufficiency of PHF21A, a gene that encodes a histone-binding protein" / "identified 1,885 genes that were commonly misregulated"
- **15666301 (Chuang):** "The deleted region in our case-11p11.12p11.2-is a newly reported site of constitutional neocentromere formation."
- **36555772 (Butera):** "only 14 subjects with microdeletion frameshift or nonsense variants concerning only PHF21A gene have been reported"
- **33769443 (Baugher):** "This report also emphasizes the necessity of further investigation of the pathogenesis of MO and Potocki-Shaffer syndrome."

## Summary-only findings (unverified, not quotes)

These come from the model summary of the truncated part, so I have not quoted them. The summary reports these numbers for 36876344 (Poole RL, 2023): postnatal overgrowth in 5/6 (83%), postnatal hypotonia in 7/11 (64%), and at least one afebrile seizure in 6/12 (50%). It also reports 39482003 as encompassing 54 OMIM genes, and 41968606 as finding a dual WAGRSD and PSS diagnosis in 7 patients (6.1%). These need checking against the articles before use.

I've finished most of the source retrieval on Potocki-Shaffer syndrome. I'm making one last attempt at the PHF21A papers that were blocked, then I'll write the report.

# Potocki-Shaffer syndrome (MONDO:0011022; OMIM:601224): disease characteristics report

**Interpretation and causal genes.** Potocki-Shaffer syndrome (PSS) has no single causal gene, so the template's "not recorded" is expected. It is a contiguous gene deletion syndrome at 11p11.2. Three genes explain most of the phenotype: **EXT2** (exostoses), **ALX4** (parietal foramina) and **PHF21A** (intellectual disability and craniofacial anomalies) ([PMID 36555772](https://pubmed.ncbi.nlm.nih.gov/36555772/); [PMID 22770980](https://pubmed.ncbi.nlm.nih.gov/22770980/)).

**Lump/split calls to make before curating**
- **PHF21A-only disease has its own entry:** MONDO:0032883 (intellectual developmental disorder with behavioral abnormalities and craniofacial dysmorphism with or without seizures). PHF21A-only frequencies below are labelled and should not be entered as PSS frequencies.
- **EXT2-ALX4 deletions that spare PHF21A** cause exostoses and foramina with little or no intellectual disability. The literature still calls these PSS.
- **Small deletions containing PHF21A but not EXT2 or ALX4** are published under the PSS name. By mechanism they fit MONDO:0032883 better (my inference).
- **WAGR plus PSS** is a dual contiguous deletion. Wilms tumor risk belongs to the WT1 component, not to PSS.

**Source limits**
- Most primary papers were read as PubMed abstracts through NCBI E-utilities.
- Trajkova 2020 and Kim 2019 were read in part as full text. The feature-level Table 1 of Trajkova could not be fully recovered.
- The OMIM, Orphanet and NORD pages were blocked. Swarr 2010, the main management paper, is paywalled, so its itemized recommendations are missing here.
- Quotes were relayed through a page-reading tool. Check each against PubMed before using it as a `snippet`.

---

## 1. Disease information

PSS is a rare, non-recurrent contiguous gene deletion syndrome. Its classic features are multiple exostoses, biparietal foramina and neurodevelopmental delay ([Trajkova 2020, PMID 33126574](https://pubmed.ncbi.nlm.nih.gov/33126574/)). The six-patient clinical series added a characteristic face, myopia, strabismus, sensorineural hearing loss and autistic behaviors ([Swarr 2010, PMID 20140962](https://pubmed.ncbi.nlm.nih.gov/20140962/)).

**History**
- Bartsch 1996 described eight patients from four families with 11p11-p13 deletions ([PMID 8644736](https://pubmed.ncbi.nlm.nih.gov/8644736/)).
- Potocki and Shaffer 1996 reported a de novo, paternally derived deletion: "Deletion 11(p11.2p12) is a rare, yet specific, deletion syndrome" ([PMID 8882796](https://pubmed.ncbi.nlm.nih.gov/8882796/)).

**Identifiers** (structured database, [MONDO via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0011022))

| Resource | ID |
|---|---|
| MONDO | MONDO:0011022 (Potocki-Shaffer syndrome) |
| OMIM / Orphanet | 601224 / 52022 |
| MeSH / UMLS / GARD | C538356 / C1832588 / 0009762 |
| SNOMED CT / DOID / DECIPHER | 702346005 / 0111687 / 34 |
| NCIT | C75456 (label not checked) |
| ICD-11 foundation / ICD-9 | 1587521558 / 758.39 |
| ICD-10 | Not retrieved |

**Synonyms:** 11p11.2 deletion; deletion of chromosome 11p11.2; proximal 11p deletion syndrome; PSS (MONDO); P11pDS ([MedlinePlus](https://medlineplus.gov/genetics/condition/potocki-shaffer-syndrome/)).

**Evidence base:** aggregated case reports, families and small series. I found no EHR-derived or registry-derived cohort.

**Database caution:** the MONDO definition calls intellectual deficit "occasional". Orphanet's HPO annotation also lists HP:0001249 as occasional, yet lists HP:0001263 (Global developmental delay) as very frequent. The clinical series report moderate-to-severe disability (Swarr 2010). The difference probably reflects mixing of PHF21A-sparing families (my inference).

## 2. Etiology

**Cause:** heterozygous deletion at 11p11.2.
- "The full spectrum of PSS manifests when deletions are at least 2.1 Mb in size", spanning D11S1393 to D11S1385/D11S1319 and including EXT2 and ALX4 ([Wakui 2005, PMID 15852040](https://pubmed.ncbi.nlm.nih.gov/15852040/)).
- [ClinGen region ISCA-37441](https://search.clinicalgenome.org/kb/gene-dosage/region/ISCA-37441) scores haploinsufficiency 3 (sufficient) and triplosensitivity 0. It was last evaluated 12/12/2013, before most PHF21A evidence. ClinGen notes that "a definitive critical region for this syndrome has not been determined".

**Genetic risk factor:** a parental rearrangement. In one family, a phenotypically normal mother carried the deletion balanced by a neocentric marker chromosome. Her child inherited only the deleted chromosome 11 ([Chuang 2005, PMID 15666301](https://pubmed.ncbi.nlm.nih.gov/15666301/)).

**Environmental, protective and gene-environment factors:** no supporting evidence found. MedlinePlus states that most cases arise de novo.

## 3. Phenotypes

### 3a. Frequencies in 11p11.2 deletions

The 2020 review covered 40 deletions: 23 full PSS, 14 EXT2-ALX4 only and 3 PHF21A only ([PMID 33126574](https://pubmed.ncbi.nlm.nih.gov/33126574/)). Unreported features may have been counted as absent, so these are probably minimum frequencies (my inference).

| Feature | HPO term | Frequency | Source |
|---|---|---|---|
| Exostoses | HP:0002762 (Multiple exostoses) | 10/10 | HPOA citing PMID 8644736 |
| Parietal foramina | HP:0002697 (Parietal foramina) | 9/11 | HPOA citing PMID 8644736 |
| Intellectual disability | HP:0001249 (Intellectual disability) | 7/10 | HPOA citing PMID 8644736 |
| Developmental delay | HP:0001263 (Global developmental delay) | 22/40 | Trajkova |
| Hypotonia | HP:0001252 (Hypotonia) | 16/40; 5/9 | Trajkova; HPOA |
| Epilepsy | HP:0001250 (Seizure) | 14/40; 2/11 | Trajkova; HPOA |
| Strabismus | HP:0000486 (Strabismus) | 12/40 | Trajkova |
| Nystagmus | HP:0000639 (Nystagmus) | 5/40 | Trajkova |
| Micropenis | HP:0000054 (Micropenis) | 9/28; 5/6 | Trajkova; HPOA |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 8/28 | Trajkova |
| Wormian bones | HP:0002645 (Wormian bones) | 3/6 | HPOA |
| Brachydactyly | HP:0001156 (Brachydactyly) | 5/8 | HPOA citing PMID 15852040 |
| Single palmar crease | HP:0000954 (Single transverse palmar crease) | 5/6 | HPOA citing PMID 8644736 |

HPOA is the [HPO annotation for OMIM:601224](https://ontology.jax.org/api/network/annotation/OMIM:601224).

Two denominators need checking:
- HPOA denominators of 10 and 11 exceed the eight patients in the Bartsch abstract they cite.
- Trajkova uses 28 both for patients with dysmorphic features and for the genitourinary counts in males.

### 3b. Craniofacial features (n=28 with dysmorphism, Trajkova Table 2)

| Feature | HPO term | n (%) | Full PSS / EXT2-ALX4 / PHF21A |
|---|---|---|---|
| Brachycephaly | HP:0000248 (Brachycephaly) | 17 (61) | 14 / 2 / 1 |
| Epicanthus | HP:0000286 (Epicanthus) | 12 (43) | 9 / 1 / 2 |
| Broad forehead | HP:0000337 (Broad forehead) | 12 (43) | 9 / 1 / 1 (sums to 11 in source) |
| Downturned mouth | HP:0002714 (Downturned corners of mouth) | 11 (39) | 11 / 0 / 0 |
| High forehead | HP:0000348 (High forehead) | 10 (36) | 8 / 2 / 0 |
| Prominent nasal bridge | HP:0000426 (Prominent nasal bridge) | 10 (36) | 10 / 0 / 0 |
| Sparse lateral eyebrows | HP:0005338 (Sparse lateral eyebrow) | 9 (32) | 8 / 1 / 0 |
| Short philtrum | HP:0000322 (Short philtrum) | 9 (32) | 7 / 1 / 1 |
| Microcephaly | HP:0000252 (Microcephaly) | 8 (29) | 8 / 0 / 0 |
| Hypoplastic nares | HP:0000430 (Underdeveloped nasal alae) | 6 (21) | 5 / 1 / 0 |
| Broad nasal tip | HP:0000455 (Broad nasal tip) | 5 (18) | 5 / 0 / 0 |
| Telecanthus | HP:0000506 (Telecanthus) | 4 (14) | 4 / 0 / 0 |
| Micrognathia | HP:0000347 (Micrognathia) | 4 (14) | 2 / 1 / 1 |
| Turricephaly | HP:0000262 (Turricephaly) | 3 (11) | 2 / 0 / 1 |

### 3c. Neuroimaging (Trajkova, counts within 40 deletions)

- Corpus callosum: thin in 5, absent in 2, hypoplastic in 1. Terms: HP:0002079 (Hypoplasia of the corpus callosum), HP:0001274 (Agenesis of corpus callosum).
- Prominent CSF spaces: 6.
- Cerebellar cortex or vermis dysplasia or hypoplasia: 5. Term: HP:0001321 (Cerebellar hypoplasia).

The number of patients imaged was not recovered.

### 3d. Less common or single-report features

| Feature | Evidence |
|---|---|
| HP:0000407 (Sensorineural hearing impairment), HP:0000729 (Autistic behavior), HP:0000545 (Myopia) | Six-patient series; counts not in abstract ([PMID 20140962](https://pubmed.ncbi.nlm.nih.gov/20140962/)) |
| HP:0000822 (Hypertension) | Three earlier patients, plus a teenager with elevated renin ([Wissman 2020, PMID 30797056](https://pubmed.ncbi.nlm.nih.gov/30797056/)) |
| HP:0012469 (Infantile spasms) | One boy with onset at 10 months; 323–472 kb PHF21A-region deletion (PMID 33126574) |
| HP:0001363 (Craniosynostosis), coronal | One Korean boy ([PMID 25653495](https://pubmed.ncbi.nlm.nih.gov/25653495/)) |
| Brown syndrome (HP:0031622 (Brown anomaly) is the nearest HPO hit), HP:0001513 (Obesity) | One girl with a 6.903-Mb deletion, 2026 ([PMID 42872620](https://pubmed.ncbi.nlm.nih.gov/42872620/)) |
| HP:0032388 (Periventricular nodular heterotopia), HP:0001639 (Hypertrophic cardiomyopathy) | One patient, the oldest then described. The authors proposed MYBPC3 for the cardiomyopathy, so it is probably not core PSS ([PMID 17290930](https://pubmed.ncbi.nlm.nih.gov/17290930/)) |
| Severe frontonasal dysplasia, alopecia, hypogonadism | One female with a de novo 11p11.12p12 deletion. A second ALX4 hit was suspected but not found ([PMID 24376213](https://pubmed.ncbi.nlm.nih.gov/24376213/)) |
| HP:0001562 (Oligohydramnios) | Reported with combined WAGR-PSS deletions ([PMID 32446308](https://pubmed.ncbi.nlm.nih.gov/32446308/); [PMID 34879425](https://pubmed.ncbi.nlm.nih.gov/34879425/)) |

### 3e. PHF21A-only disorder (comparison; do not merge)

| Feature | Poole 2023, 13 patients ([PMID 36876344](https://pubmed.ncbi.nlm.nih.gov/36876344/)) | Chen 2023, 12 patients ([PMID 37633153](https://pubmed.ncbi.nlm.nih.gov/37633153/)) |
|---|---|---|
| Intellectual disability | All | 100% |
| Overgrowth | 5/6 (83%) | 100% |
| Hypotonia | 7/11 (64%) | 70% |
| Seizures | 6/12 (50%), afebrile | 7/12 (58.33%) |
| ADHD / autism | Behavioral issues in all | 77.78% / 50% |

These cohorts probably overlap, because Chen pooled 11 published cases. Poole found no recognizable facial gestalt. A search-engine extract of that paper says enlarged parietal foramina and multiple exostoses were "notably absent"; I did not see this in the abstract text I retrieved.

### 3f. Onset, course and quality of life

- **Congenital or infantile:** foramina, facial features and hypotonia. The Korean patient had delay, hypotonia and foramina at 6 months, with long-bone exostoses documented at 6 years (PMID 25653495).
- **Epilepsy:** reported onset ranges from 10 months to 8 years in the two new cases of the 2020 review.
- **Quality of life:** no PSS-specific EQ-5D, SF-36 or PROMIS data found. In a self-selected survey of multiple osteochondromas generally, the mean number of surgeries was 7.3 ([PMID 25582066](https://pubmed.ncbi.nlm.nih.gov/25582066/)).

## 4. Genetic and molecular information

| Gene | HGNC / OMIM | Contribution | ClinGen haploinsufficiency |
|---|---|---|---|
| EXT2 | HGNC:3513 (EXT2) / 608210 | Multiple exostoses | [3, sufficient (06/23/2020)](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:3513) |
| ALX4 | HGNC:450 (ALX4) / 605420 | Parietal foramina | [Reopened; no current score displayed](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:450) |
| PHF21A (BHC80) | HGNC:24156 (PHF21A) / 608325 | Intellectual disability, craniofacial anomalies; candidate for epilepsy and overgrowth | [3, sufficient (09/21/2023)](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:24156) |

**Coordinates (GRCh38, ClinGen):** region chr11:43873250-46130899; EXT2 44095678-44251962; ALX4 44260440-44310139; PHF21A 45929319-46121454.

**Genotype-phenotype evidence**
- **EXT2-ALX4 without PHF21A:** a family had exostoses and foramina without intellectual disability or craniofacial anomalies ([Hall 2001, PMID 11903336](https://pubmed.ncbi.nlm.nih.gov/11903336/)). A boy with a PHF21A-sparing deletion had mild delay, anxiety and verbal dyspraxia but no intellectual disability ([McCool 2017, PMID 28127865](https://pubmed.ncbi.nlm.nih.gov/28127865/)).
- **PHF21A disruption alone:** "the ID and CFA phenotypes are both caused by haploinsufficiency of a single gene, PHF21A" ([Kim 2012, PMID 22770980](https://pubmed.ncbi.nlm.nih.gov/22770980/)).
- **ALX4:** identified "as the PFM disease gene in P11pDS" ([Mavrogiannis 2001, PMID 11137991](https://pubmed.ncbi.nlm.nih.gov/11137991/)).
- **Smallest informative deletion:** 137 kb covering SLC35C1, CRY2, MAPK8IP1, PEX16, GYLTL1B and PHF21A, with delay and hypotonia ([Montgomery 2013, PMID 23239541](https://pubmed.ncbi.nlm.nih.gov/23239541/)).
- **Exceptions:** one patient had foramina without ALX4 deletion, which the authors attributed to a possible position effect (Wakui 2005). Trajkova also reports foramina and exostoses in the Chuang family, whose minimal deletion spared ALX4 and EXT2.

**Other candidate genes (weak support)**
- SLC35C1, PEX16 and GYLTL1B were proposed for hypotonia. Trajkova argues against them because their pLI scores are near 0; PHF21A has pLI = 1.0.
- MAPK8IP1 was proposed for adiposity in one patient (PMID 17290930).

**Variant class, origin and frequency**
- PSS is caused by germline heterozygous copy-number loss, acting by loss of function.
- Reported sizes run from 2.3 Mb ([PMID 22822387](https://pubmed.ncbi.nlm.nih.gov/22822387/)) to 29.6 Mb with WAGR (PMID 34879425).
- I did not query gnomAD-SV, ClinVar or DECIPHER variant data.

**PHF21A sequence variants (not PSS)** ([Kim 2019, PMID 31649809](https://pubmed.ncbi.nlm.nih.gov/31649809/); NM_001101802.1)
- c.1955delC, c.1956delT, c.1471dupT, c.2024delA
- c.1738C>T (p.Arg580Ter), seen in two patients
- c.1285G>A (p.Gly429Ser). It lowers splicing efficiency while DNA binding is kept, so "reduced dosage rather than impaired DNA binding likely contributes" ([PMID 40622422](https://pubmed.ncbi.nlm.nih.gov/40622422/)).

**Modifiers and methylation:** no PSS modifier genes and no diagnostic episignature were found.

**Reciprocal duplication:** a ~10.5 Mb 11p11.12p12 duplication segregated with intellectual disability and craniofacial anomalies in one family ([PMID 33836758](https://pubmed.ncbi.nlm.nih.gov/33836758/)). ClinGen scores regional triplosensitivity 0.

## 5. Environmental information

No environmental, lifestyle or infectious contributor was found. This section is effectively not applicable to a constitutional deletion.

## 6. Mechanism and pathophysiology

### Causal chain

1. A germline interstitial deletion at 11p11.2 **results in** hemizygosity for EXT2, ALX4 and PHF21A when it is at least ~2.1 Mb (demonstrated).
2. Hemizygosity **leads to** three largely independent branches.

**Branch A: EXT2 to exostoses**
- 3a. EXT2 loss **reduces** the EXT1-EXT2 heterodimer, the heparan sulfate co-polymerase (enzyme biochemistry demonstrated; reduction in PSS tissue inferred).
- 4a. A further fall in heparan sulfate in growth-plate chondrocytes, probably by somatic second hit, **leads to** disordered cartilage growth (mouse evidence; not tested in PSS lesions).
- 5a. Mixed clones of mutant and wild-type chondrocytes **form** cartilage-capped osteochondromas, causing pain and deformity and, rarely, chondrosarcoma.

**Branch B: ALX4 to parietal foramina**
- 3b. ALX4 loss **reduces** a dosage-sensitive homeodomain transcription factor in skull mesenchyme (human genetics and mouse).
- 4b. This **impairs** ossification of the skull vault (demonstrated).
- 5b. The result is symmetric parietal foramina, which **leave** the brain less protected (concussions in one patient).

**Branch C: PHF21A to neurodevelopmental and craniofacial features**
- 3c. PHF21A loss **weakens** LSD1-CoREST repression. LSD1 occupancy at SCN3A fell and SCN3A was derepressed in patient lymphoblastoid lines.
- 4c. Misregulated neuronal genes **disrupt** brain and craniofacial development (zebrafish and patient cells; exact human cell type inferred).
- 5c. This **results in** intellectual disability, hypotonia, autism, epilepsy and dysmorphism. The specific link from sodium-channel derepression to epilepsy is inferred.

### Evidence detail

**EXT2 branch**
- "the HS co-polymerase is a tightly organized EXT1-EXT2 heterodimer"; EXT2 supplies the GlcNAc transferase activity ([2026 review, PMID 42638461](https://pubmed.ncbi.nlm.nih.gov/42638461/)). Imaging is consistent with a cis-Golgi location ([PMID 22899865](https://pubmed.ncbi.nlm.nih.gov/22899865/)).
- Second hit: mosaic Ext1 inactivation in chondrocytes closely reproduces human disease, whereas simple heterozygotes are "highly resistant to osteochondroma formation, especially in long bones" ([PMID 20534475](https://pubmed.ncbi.nlm.nih.gov/20534475/)).
- Counterpoint: Ext1/Ext2 compound heterozygotes form long-bone lesions, so "a significant, but not complete, loss of Ext expression" may suffice ([PMID 21310272](https://pubmed.ncbi.nlm.nih.gov/21310272/)).
- Pathway modifiers in mice: lower Fgfr3 signaling increased lesion number; altered Wnt/β-catenin signaling reduced size and frequency ([PMID 29545125](https://pubmed.ncbi.nlm.nih.gov/29545125/)).

**PHF21A branch**
- "the PHD finger of BHC80 binds unmethylated H3K4 (H3K4me0)". A mutant that cannot bind H3 fails to restore repression of LSD1 targets ([Lan 2007, PMID 17687328](https://pubmed.ncbi.nlm.nih.gov/17687328/)).
- In vitro, "BHC80 inhibits CoREST/LSD1-mediated demethylation" ([Shi 2005, PMID 16140033](https://pubmed.ncbi.nlm.nih.gov/16140033/)). Its role is therefore not simply activating.
- Transcriptomics in two patient-derived lines: "1,885 genes that were commonly misregulated", with reduced cAMP responsiveness ([Porter 2018, PMID 28571721](https://pubmed.ncbi.nlm.nih.gov/28571721/)).

**Not found:** PSS-specific proteomic, metabolomic, lipidomic, single-cell, spatial or CRISPR-screen data; metabolic or autoimmune mechanisms. One patient with an 8–9.1 Mb deletion had IgA deficiency with no known immunodeficiency gene in the interval (PMID 33126574).

**Suggested terms**

| Branch | GO | CL |
|---|---|---|
| EXT2 | GO:0015012 (heparan sulfate proteoglycan biosynthetic process); GO:0001958 (endochondral ossification) | CL:0000138 (chondrocyte) |
| ALX4 | GO:0001957 (intramembranous ossification); GO:0001649 (osteoblast differentiation) | CL:0000062 (osteoblast); CL:0008019 (mesenchymal cell) |
| PHF21A | GO:0006338 (chromatin remodeling); GO:0140566 (histone reader activity); GO:0045814 (negative regulation of gene expression, epigenetic); GO:0030182 (neuron differentiation); GO:0051402 (neuron apoptotic process) | CL:0000540 (neuron); CL:0011020 (neural progenitor cell) |

Chemical entity: CHEBI:28815 (heparan sulfate).

## 7. Anatomical structures affected

- **Skeleton:** UBERON:0000210 (tetrapod parietal bone), UBERON:0002495 (long bone), UBERON:0001438 (metaphysis), UBERON:0002516 (epiphyseal plate), UBERON:0002222 (perichondrium).
- **Nervous system:** UBERON:0000955 (brain), UBERON:0002336 (corpus callosum), UBERON:0002037 (cerebellum).
- **Other systems:** eye, hearing, male genitalia. Vascular or renal involvement is suggested only by the hypertension reports.
- **Subcellular:** GO:0000139 (Golgi membrane) for EXT2; GO:0005634 (nucleus), GO:0000785 (chromatin) and GO:0000118 (histone deacetylase complex) for PHF21A.
- **Lateralization:** foramina are typically symmetric and paired ([GeneReviews, PMID 20301307](https://pubmed.ncbi.nlm.nih.gov/20301307/)).

## 8. Temporal development

- **Onset:** the deletion is constitutional. Foramina have been seen prenatally in a combined WAGR-PSS case (PMID 34879425).
- **Osteochondromas:** in hereditary multiple osteochondromas generally, median age at diagnosis is three years and nearly all are diagnosed by age 12 ([GeneReviews, updated Jan 2026, PMID 20301413](https://pubmed.ncbi.nlm.nih.gov/20301413/)).
- **Course:** chronic and lifelong. Developmental impairment is generally treated as non-progressive, but I found no longitudinal study to support this. Trajkova describes severe regression in nearly all patients with epilepsy.
- **Critical period:** the authors propose that early recognition of infantile spasms may lower the risk of intellectual disability. This is opinion, not tested in PSS.
- **Diagnostic delay:** one woman with signs since early childhood was diagnosed only in adulthood (PMID 22822387).

## 9. Inheritance and population

- **Prevalence and incidence:** unknown. MedlinePlus (updated April 2026) says "Fewer than 100 cases have been reported in the scientific literature."
- **Inheritance:** autosomal dominant; most cases de novo (MedlinePlus). Familial cases occur (PMIDs 11903336, 15666301).
- **Penetrance:** high for exostoses and foramina in full deletions, but not formally estimated. Incomplete penetrance is documented for ALX4 sequence variants ([PMID 27349084](https://pubmed.ncbi.nlm.nih.gov/27349084/)). Trajkova also suggests it for some PHF21A-related features.
- **Expressivity:** variable, driven mainly by deletion content.
- **Mosaicism:** not established for PSS deletions. A 5% mosaic father transmitted a PHF21A frameshift ([PMID 36555772](https://pubmed.ncbi.nlm.nih.gov/36555772/)). This supports caution when quoting recurrence risk.
- **Anticipation, founder effects, carrier frequency, consanguinity:** no evidence found; not expected for a mostly de novo deletion.
- **Sex ratio and ancestry:** no reliable data. Cases come from several continents.

## 10. Diagnostics

**Genetic testing (synthesis of case literature; no PSS-specific guideline found)**
1. **Chromosomal microarray first.** It defines size and gene content, including PHF21A, WT1 and PAX6.
2. **Karyotype and FISH** in the proband when a rearrangement is possible, and in parents. The Chuang family shows why a parental karyotype matters.
3. **Sequencing with CNV calling** if microarray is negative: EXT1/EXT2 for isolated exostoses, ALX4/MSX2 for isolated foramina, PHF21A for the neurodevelopmental picture.

Mitochondrial and repeat-expansion testing have no role in confirming PSS.

**Reporting pitfall:** check each breakpoint against PHF21A. The combined WAGR-PSS deletion in PMID 32446308 ends at chr11:44,991,839 (hg19). ClinGen places PHF21A at 45,950,870-46,143,005, so that deletion appears to spare it (my coordinate comparison).

**Baseline evaluation:** Swarr's team used skeletal survey, brain MRI, renal ultrasound, blood count, metabolic panel, thyroid studies and urinalysis, plus ophthalmology, ENT, audiology, orthopedic, nephrology and neuropsychology review (PMID 20140962). Trajkova recommends neonatal neurological examination, video-EEG and brain MRI for suspected cases.

**Biomarkers and formal diagnostic criteria:** none found.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| MONDO:0007586 (exostoses, multiple, type 2) | Exostoses without foramina or intellectual disability |
| MONDO:0012309 (parietal foramina 2) | Foramina only, from ALX4 variants |
| MONDO:0032883 (intellectual developmental disorder with behavioral abnormalities and craniofacial dysmorphism with or without seizures) | PHF21A-only; overgrowth is common |
| MONDO:0008681 (WAGR syndrome) | Aniridia, Wilms tumor risk; may coexist |

In a WAGR spectrum cohort of 114 patients, "seven patients (6.1%) were found to have a dual diagnosis" with PSS ([George 2026, PMID 41968606](https://pubmed.ncbi.nlm.nih.gov/41968606/)).

**Screening:** no newborn screening program was identified. Parental testing is the relevant cascade step.

## 11. Outcome and prognosis

- **Survival and life expectancy:** no data found. Adult patients are described, including women in their twenties and older.
- **Morbidity:** driven by intellectual disability, epilepsy, orthopedic burden and sensory impairment.
- **Status epilepticus** occurred at age 12 in one patient, with septic shock (PMID 33126574).
- **Repeated concussion** after minimal trauma occurred in one man with persistent foramina ([PMID 27058439](https://pubmed.ncbi.nlm.nih.gov/27058439/)).
- **Malignant transformation (extrapolated from multiple osteochondromas):**
  - ~2%-10% lifetime (GeneReviews, PMID 20301413)
  - 5% in a 529-patient referral cohort ([PMID 22258776](https://pubmed.ncbi.nlm.nih.gov/22258776/))
  - 2.7% in a patient survey, mean age 28.6 years (PMID 25582066)
  - No PSS-specific rate found. The tumor is MONDO:0008977 (chondrosarcoma).
- **Prognostic factors:** PHF21A inclusion is the best-supported predictor of intellectual disability. Epilepsy, especially spasms, plausibly worsens outcome (inferred).

## 12. Treatment

There is no disease-modifying therapy. Management is supportive and multidisciplinary.

| Problem | Intervention | Evidence |
|---|---|---|
| Painful or deforming osteochondromas | NCIT:C15232 (Excision), including cartilage cap and perichondrium; NCIT:C51903 (Osteotomy) or growth-plate procedures | GeneReviews for multiple osteochondromas (PMID 20301413) |
| Sarcomatous change | Surgical resection | Same |
| Parietal foramina | Usually conservative. Persistent midline defect may need closure; cranioplasty in one PSS patient | GeneReviews (PMID 20301307); PMID 27058439 |
| Infantile spasms | Hormonal therapy, e.g. NCIT:C2282 (Corticotropin), or NCIT:C87611 (Vigabatrin) | General spasms guidance ([PMID 35882373](https://pubmed.ncbi.nlm.nih.gov/35882373/); [PMID 42274306](https://pubmed.ncbi.nlm.nih.gov/42274306/)), not PSS-specific |
| Other epilepsy | NCIT:C264 (Anticonvulsant Agent) | Case-level only |
| Hypertension | NCIT:C247 (ACE Inhibitor) | One patient responded to monotherapy (PMID 30797056) |
| Development and hearing | NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), NCIT:C159273 (Speech Language Therapy), NCIT:C159269 (Special Education), NCIT:C183182 (Hearing Aid) | Standard practice; no PSS trials |

**ACTH caution:** the infant treated with ACTH in the 2020 report developed hypertension needing two drugs. Hypertension is also a reported PSS feature, so blood pressure monitoring is sensible (my inference).

**Seizure response:** in PHF21A-only disease, seizures were controlled by medication in 2/5 (PMID 37633153).

**Experimental**
- Palovarotene for multiple osteochondromas (NCT03442985) was terminated after a partial clinical hold and "showed no clear efficacy signal" ([2025, PMID 41188357](https://pubmed.ncbi.nlm.nih.gov/41188357/)). It should not be listed as a PSS treatment.
- [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.cond=Potocki-Shaffer%20syndrome) returned one study for PSS: NCT01793168, a general rare-disease registry.
- No gene, cell, RNA or immune therapy, and no pharmacogenomic guidance, was found.

## 13. Prevention

- **Primary:** none for de novo deletions. NCIT:C15240 (Genetic Counseling) should cover the 50% transmission risk for a heterozygous carrier and the separate risks of a parental rearrangement.
- **Reproductive options:** prenatal and preimplantation testing once the familial deletion is known. Prenatal microarray has detected a 14-Mb 11p11.2-p13 deletion ([PMID 39482003](https://pubmed.ncbi.nlm.nih.gov/39482003/)). Ultrasound at 18–20 weeks can usually detect parietal defects (PMID 20301307).
- **Secondary, extrapolated from the single-gene conditions:**
  - Assess the skull defect every six to 12 months until its natural history is clear, and avoid "Contact sports in those with a persistent midline bony defect" (PMID 20301307).
  - Assess exostoses clinically for pain, deformity and neurological signs. "there is currently no accepted timeline for surveillance", and screening MRI in asymptomatic people has no proven benefit (PMID 20301413).
  - Add hearing, vision and blood pressure checks, and keep a low threshold for EEG in infants (my synthesis of the reports above).
- **WT1-containing deletions:** Wilms tumor surveillance applies to the WAGR component. One girl with WAGR-PSS developed a left nephroblastoma at 15 months ([PMID 15702131](https://pubmed.ncbi.nlm.nih.gov/15702131/)). I did not retrieve a surveillance protocol.
- **Immunization and public health measures:** not specific to PSS.

## 14. Other species and natural disease

No naturally occurring animal equivalent was identified in the sources retrieved. OMIA was not searched, so this is not evidence of absence. Zoonotic transmission does not apply. The relevant genes are conserved in NCBITaxon:10090 (Mus musculus) and NCBITaxon:7955 (Danio rerio), as the models below show.

## 15. Model organisms

I found no model of the full contiguous deletion. Available models address one gene at a time.

| Model | Findings | Match to human disease |
|---|---|---|
| Ext2 heterozygous mouse ([PMID 16236767](https://pubmed.ncbi.nlm.nih.gov/16236767/)) | "about one-third of the animals formed one or more ectopic bone growths (exostoses)"; homozygotes arrest by E6.0 | Partial |
| Ext1/Ext2 compound heterozygote (PMID 21310272) | Rib and long-bone exostoses | Better lesion distribution |
| Mosaic chondrocyte Ext1 loss (PMID 20534475) | Multiple osteochondromas and deformity | Close for exostoses, but Ext1 rather than Ext2 |
| Alx4 mutant mouse ([PMID 9636085](https://pubmed.ncbi.nlm.nih.gov/9636085/)) | Haploinsufficient polydactyly, strain-dependent | Poor; polydactyly is not a PSS feature |
| Alx4/Msx2 double mutant ([PMID 15198690](https://pubmed.ncbi.nlm.nih.gov/15198690/)) | Additive skull defects; "the major effect is on the frontal bones in mice and the parietal bones in humans" | Partial |
| Conditional Alx4 ([PMID 38481039](https://pubmed.ncbi.nlm.nih.gov/38481039/)) | Neural crest loss reproduces craniofacial defects. An [institutional summary](https://scienceblog.cincinnatichildrens.org/?p=8060) reports parietal foramina at birth after cranial mesoderm loss; the abstract does not mention this | Potentially the best foramina model; confirm in full text |
| phf21a zebrafish knockdown (PMID 22770980) | Craniofacial abnormalities and neuronal apoptosis | Supports the PHF21A branch |
| phf21ab zebrafish knockout ([Wang 2025, PMID 40784402](https://pubmed.ncbi.nlm.nih.gov/40784402/)) | Smaller brain area; "epileptiform discharges in 6 of 25" | Supports the epilepsy link |
| Phf21a knockout mouse | "BHC80 gene knock-out mice died in one day after birth" | Second-hand statement in a zebrafish paper ([PMID 24129737](https://pubmed.ncbi.nlm.nih.gov/24129737/)); primary report not retrieved |

---

## Evidence confidence and open questions

| Claim | Confidence | Basis |
|---|---|---|
| EXT2 loss causes the exostoses | High | Human genetics, mouse, ClinGen 3 |
| ALX4 loss causes the foramina | High | Human genetics, mouse; ClinGen gene review reopened |
| PHF21A loss drives intellectual disability | High | Translocations, sequence variants, PHF21A-sparing deletions, ClinGen 3 |
| PHF21A explains infantile spasms in PSS | Moderate | One small-deletion case, PHF21A-only cohorts, zebrafish |
| PHF21A explains overgrowth | Moderate for PHF21A-only disease, low for full PSS | Postnatal overgrowth in only 4 patients in the PSS review |
| ALX4 explains micropenis | Low | Author suggestion |
| Gene for hearing loss or hypertension | Unknown | No gene assigned in the sources retrieved |

**Items to verify by hand before curation**
- The Swarr 2010 health-maintenance table and per-feature counts.
- Trajkova Table 1 and its supplementary tables.
- Current OMIM and Orphanet text.
- The HPOA denominators noted in section 3a.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 51 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 50 |
| On topic | 32 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:24129737` (3 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:22899865` (3 mentions) - Heparan sulfate biosynthesis: methods for investigation of the heparanosome.
  - shared terms: ext2
- `PMID:16140033` (3 mentions) - Regulation of LSD1 histone demethylase activity by its associated factors.
  - shared terms: gene
- `PMID:42274306` (3 mentions) - Diagnosis and management guidelines for infantile epileptic spasms syndrome around the world: A scoping review and comparative study of international approaches.
  - shared terms: multiple, syndrome

Weighed against this report's own most characteristic terms: `deletion`, `pss`, `phf21a`, `patient`, `foramina`, `found`, `gene`, `exostose`, `alx4`, `intellectual`, `disability`, `trajkova`, `multiple`, `ext2`, `p11`, `parietal`, `feature`, `syndrome`, `craniofacial`, `epilepsy`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 92 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 66 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:601224` (4 mentions)

### Terms the ontology service could not be reached for

63 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001156` (1 mention)
- `HP:0005338` (1 mention)
- `HP:0000430` (1 mention)
- `HP:0000506` (1 mention)
- `HP:0000262` (1 mention)
- `HP:0002079` (1 mention)
- `HP:0001321` (1 mention)
- `HP:0000407` (1 mention)
- `HP:0000729` (1 mention)
- `HP:0000545` (1 mention)
- `HP:0000822` (1 mention)
- `HP:0012469` (1 mention)
- `HP:0001363` (1 mention)
- `HP:0031622` (1 mention)
- `HP:0001513` (1 mention)
- `HP:0032388` (1 mention)
- `HP:0001639` (1 mention)
- `HP:0001562` (1 mention)
- `GO:0015012` (1 mention)
- `GO:0001958` (1 mention)
- `CL:0000138` (1 mention)
- `GO:0001957` (1 mention)
- `GO:0001649` (1 mention)
- `CL:0000062` (1 mention)
- `CL:0008019` (1 mention)
- `GO:0006338` (1 mention)
- `GO:0140566` (1 mention)
- `GO:0045814` (1 mention)
- `GO:0030182` (1 mention)
- `GO:0051402` (1 mention)
- `CL:0000540` (1 mention)
- `CL:0011020` (1 mention)
- `CHEBI:28815` (1 mention)
- `UBERON:0000210` (1 mention)
- `UBERON:0002495` (1 mention)
- `UBERON:0001438` (1 mention)
- `UBERON:0002516` (1 mention)
- `UBERON:0002222` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0002336` (1 mention)
- `UBERON:0002037` (1 mention)
- `GO:0000139` (1 mention)
- `GO:0005634` (1 mention)
- `GO:0000785` (1 mention)
- `GO:0000118` (1 mention)
- `MONDO:0007586` (1 mention)
- `MONDO:0012309` (1 mention)
- `MONDO:0008681` (1 mention)
- `MONDO:0008977` (1 mention)
- `NCIT:C15232` (1 mention)
- `NCIT:C51903` (1 mention)
- `NCIT:C2282` (1 mention)
- `NCIT:C87611` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C247` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C121351` (1 mention)
- `NCIT:C159273` (1 mention)
- `NCIT:C159269` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000486` (1 mention)
- `HP:0000054` (1 mention)
- `HP:0000337` (1 mention)
- `HP:0000426` (1 mention)
- `HP:0000252` (1 mention)
- `HP:0001274` (1 mention)

25 of 92 terms resolved to a current term; the rest could not be looked up either way.