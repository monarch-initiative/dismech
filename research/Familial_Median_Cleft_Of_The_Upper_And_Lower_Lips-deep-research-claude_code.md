---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T20:46:43.494784'
end_time: '2026-12-22T20:53:38.083848'
duration_seconds: 414.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Median Cleft of the Upper and Lower Lips
  mondo_id: MONDO:0014388
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:615892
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
  - claude-opus-5-6
  web_search_requests: 10
  num_turns: 26
  total_cost_usd: 1.4833166800000002
  session_id: 2e903c4e-e004-483b-b605-7006cac26d79
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  tool_calls: 130
  retrieval_calls: 125
  assistant_text_blocks: 3
citation_count: 46
reference_validation:
  total_references: 38
  verified: 36
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.053
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 36
  on_topic: 15
  unresolved_references:
  - PMID:11355272
  - PMC:PMC4215214
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 34
  not_configured: 3
  not_configured_terms:
  - MGI:1096343
  - RGD:1308749
  - OMIM:615892
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Median Cleft of the Upper and Lower Lips
- **MONDO ID:** MONDO:0014388 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:615892
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Median Cleft of the Upper and Lower Lips** covering all of the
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

## Summary

Five of the six targets returned usable data. Two URLs failed: OMIM (403) and NCBI Gene (reCAPTCHA page, no record). Item 3 was read in full. Item 2 was read only about 40% verbatim, and item 1 has no abstracts in that endpoint.

## Failures

- **OMIM, https://www.omim.org/entry/604425**: HTTP 403 Forbidden. Permanent for this fetch, so resending the same URL will fail the same way.
- **NCBI Gene, https://www.ncbi.nlm.nih.gov/gene/431707**: HTTP 200, but the body was a "Checking your browser - reCAPTCHA" interstitial (176 characters) with no gene data. Also a permanent failure for this fetch.

## 1. Citing papers of PMID 23860042

Read: https://www.ebi.ac.uk/europepmc/webservices/rest/MED/23860042/citations?format=json&pageSize=50 (hitCount 14, all 14 listed)

This endpoint returns no abstracts, so no abstract findings or quotes are reported. First author shown; full author lists are in the source.

1. 40756776, Mikhailova T, Garg R. "Chromosome 1p31.1 Deletion: A Case With Developmental Delay..." Case Rep Genet, 2025
2. 40269644, Ai G et al. "Prenatal Ultrasonic Features of Median Cleft of the Lower Lip and Mandible..." J Clin Ultrasound, 2025
3. 38344372, Katyal S et al. "Management of a Rare Tessier 30 Median Mandibular Cleft Anomaly..." Int J Clin Pediatr Dent, 2023
4. 36919534, Şahin Uysal N et al. "The impact of developmental genes in non-syndromic cleft lip and/or palate." J Turk Ger Gynecol Assoc, 2023
5. 33692830, Indencleef K et al. "The Intersection of the Genetic Architectures of Orofacial Clefts and Normal Facial Variation." Front Genet, 2021
6. 32566118, Liu Y et al. "Bone regeneration capacities of alveolar bone mesenchymal stem cells sheet in rabbit calvarial bone defect." J Tissue Eng, 2020
7. 31886431, Saleem K et al. "Assessment of candidate genes and genetic heterogeneity in human non syndromic orofacial clefts..." Heliyon, 2019
8. 30924295, Mohamad Shah NS et al. "Two novel genes TOX3 and COL21A1 in large extended Malay families..." Mol Genet Genomic Med, 2019
9. 29162626, Lansdon LA et al. "Identification of Isthmin 1 as a Novel Clefting and Craniofacial Patterning Gene in Humans." Genetics, 2018
10. 27075944, de Boutray M et al. "Median cleft of the upper lip: A new classification to guide treatment decisions." J Craniomaxillofac Surg, 2016
11. 26868259, Mohamad Shah NS et al. "Discovery of candidate genes for nonsyndromic cleft lip palate through genome-wide linkage analysis..." BMC Genet, 2016
12. 26071365, Cesario JM et al. "Lhx6 and Lhx8 promote palate development through negative regulation of a cell cycle inhibitor gene, p57Kip2." Hum Mol Genet, 2015
13. 27617112, Genovese A et al. "Partial Deletion of Chromosome 1p31.1 Including only the Neuronal Growth Regulator 1 Gene in Two Siblings." J Pediatr Genet, 2015
14. 25190800, Landin Malt A et al. "Identification of a face enhancer reveals direct regulation of LIM homeobox 8 (Lhx8) by WNT/β-catenin signaling." J Biol Chem, 2014

## 2. Search: Lhx8 AND (palate OR cleft OR craniofacial OR mandible)

Read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Lhx8%20AND%20(palate%20OR%20cleft%20OR%20craniofacial%20OR%20mandible))&format=json&resultType=core&pageSize=25

hitCount 29. Only the first 79,600 characters (about 40% of the JSON) were read verbatim, and those cover about 10 records. The rest was seen only through a model-generated summary, which I have not verified. Later pages exist via nextCursorMark.

Verbatim, with abstracts:
- **41075272**, Dack K et al. "Genetic heterogeneity and homogeneity among orofacial cleft subtypes: GWAS in the cleft collective." Hum Mol Genet 2025;34(23):1934-1950. Finds 27 genome-wide regions, including novel LHX8 locus for combined clefts. Quote: "Novel loci include those mapping to LHX8 and TSBP1 (combined clefts)"
- **PPR1013589**, Dack K et al. Preprint (medRxiv, 2025) of the same study.
- **34861428**, Cesario J et al. Gene Expr Patterns 2022;43:119227. Quote: "identify candidate positive targets of LHX in PA1"
- **26071365**, Cesario JM et al. Hum Mol Genet 2015;24(17):5024-5039. Lhx6/Lhx8 mutants have palate outgrowth defects from reduced proliferation. Quote: "Lhx6 and Lhx8 negatively regulate p57(Kip2) expression in the prospective palate area"
- **32546349**, Kim JY, Choung PH. "USP1 inhibitor ML323 enhances osteogenic potential of human dental pulp stem cells." Biochem Biophys Res Commun 2020;530(2):418-424. Quote: "LIM homeobox 8 (LHX8) is expressed during embryonic development of craniofacial tissues, including bone and teeth." (abstract cut off after the first lines)
- **35127681**, Iyyanar PPR et al. Front Cell Dev Biol 2022;10:777887. Alx1-deletion mouse shows frontonasal dysplasia; Lhx6 and Lhx8 are ectopically expressed in lateral nasal processes. Quote: "Using CRISPR/Cas9-mediated genome editing, we have generated an Alx1-deletion mouse model"
- **25239070**, Shimomura T et al. J Biosci Bioeng 2015;119(3):260-266. Retinoic acid down-regulates Lhx8; FGF-8b rescues it. Quote: "Our data suggest that Lhx8 is regulated by RA signaling through FGF signals"
- **25190800**, Landin Malt A et al. J Biol Chem 2014;289(44):30289-30301. Enhancer upstream of Lhx8 is a direct WNT/β-catenin target. Quote: "WNT/β-catenin signaling was indeed essential for the expression of Lhx8 in the maxillary arch cells"
- **30870065**, Gonseth S et al. Epigenetics 2019;14(2):198-213. Cleft lip/palate cases show widespread hypomethylation; LHX8 is among palate-development genes enriched in the DMRs. Quote: "over-representation of genes involved in palate development such as WNT9B, MIR140 and LHX8"
- **26081866**, Zhou C et al. "Lhx8 mediated Wnt and TGFβ pathways in tooth development and regeneration." Biomaterials, 2015 (journal from summary only). The abstract was cut off before the verbatim text, so no abstract finding or quote is verified.

Summary-only, not verified (PMIDs and titles as reported, no quotes): 22405964 (Xenopus median clefts, Dev Biol 2012); 32571211 (MSC positional memory, BMC Genomics 2020); 28232780 (1p31 deletion case, Mol Syndromol 2017); 10611327 (Lhx8-null cleft palate mice, PNAS 1999); 23421592 (TGFβ3-knockout palate transcriptome, BMC Genomics 2013); 26123167 (Runx2/Lhx8 palatal epithelium, Cell Tissue Res 2015); 21462296 (FGF1/FOXE1/TIMP2 cleft study, Birth Defects Res A 2011); 26148970 (Lhx6 and -8 review, FASEB J 2015); 22514539 (TGFβ palatal mesenchyme, Front Physiol 2012); 32566118 (see item 1); PPR163382 (preprint of 32571211); PMC4215214 (J Biol Chem 2014 commentary, no PMID or abstract).

Not read: the final ~22,000 characters, and everything after the first ~40%, except what the summary reports. The tool offered offset 179600 for the last part.

## 3. Search: LHX8 AND (oocyte OR ovarian OR cholinergic)

Read in full: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(LHX8%20AND%20(oocyte%20OR%20ovarian%20OR%20cholinergic))&format=json&resultType=core&pageSize=10

hitCount 92. Only these first 10 records were returned, and more are available via nextCursorMark.

- **42815329**, Cai X et al. Ecotoxicol Environ Saf 2026;324:120862. Prenatal PM2.5 exposure in mice suppresses Lhx8 and disrupts cholinergic and GABAergic homeostasis. Quote: "Lhx8 downregulation disrupted cholinergic and GABAergic homeostasis"
- **41566502**, Sako Y et al. J Ovarian Res 2026;19(1):61. Two women with primary infertility carry heterozygous LHX8 loss-of-function variants (c.778C>T, p.Gln260Ter; c.581-1G>A), with degenerated or immature oocytes. The splice variant came from a fertile mother, indicating incomplete penetrance. Quote: "partial reduction of LHX8 activity compromises oocyte quality". Preprint PPR1105379 is the same work.
- **40670092**, Luo L et al. Tohoku J Exp Med 2026;268(2):231-239. FOXO1 binds the LHX8 promoter and represses it in KGN granulosa cells; LHX8 overexpression reverses the damage. Quote: "FOXO1 reduces viability and promotes apoptosis in granulosa cells by inhibiting LHX8 transcription"
- **42346084**, Czaniera NJ et al. Cells 2026;15(12):1057. LHX8 overexpression differentiates APOE4 and APOE3 iPSCs into cholinergic-like neurons; APOE4 changes timing of differentiation and inflammation. Quote: "APOE4 was associated with accelerated early neuronal differentiation"
- **43176616**, Gonzalez Stivala E et al. Cells 2026;15(23):2187. Piggybac platform with five inducible cassettes, including NGN2/ISL1/LHX8 for forebrain cholinergic neurons. Quote: "All five lines yielded over 85% MAP2-positive neurons by day 15"
- **41109371**, Zhang X et al. Int J Biol Macromol 2025;332(Pt 2):148357. Single-cell atlas of chicken primordial follicle assembly; LHX8 is named among stage-specific germ-cell genes. Quote: "stage-specific genes (KIF11, C14ORF39, LHX8)"
- **41216763**, Jiang Y et al. Animal Models Exp Med 2025;8(11):2053-2068. Brefeldin A impairs oocyte maturation in mice and pigs. Quote: "lowered mRNA levels of key maturation-related genes, LHX8 and GDF9"
- **PPR721932**, Wu Y et al. Research Square preprint, 2023 (DOI 10.21203/rs.3.rs-3323280/v1). Capn3 is a Lhx8 target that impedes cholinergic differentiation of hippocampal NSCs. Quote: "Capn3 may be a downstream target gene, negatively regulated by Lhx8"
- **PPR1146120**, Lee S et al. Research Square preprint, 2026 (DOI 10.21203/rs.3.rs-8588693/v1). Reduced-somatic-cell reconstituted ovarioids. Quote: "showed a significant decrease in follicle-related factors (Nobox, Lhx8, Gdf9, Bmp15)"

## 4. Aperta record 65997

Read: https://aperta.ulakbim.gov.tr/records/65997

- **Title:** "A homozygous 237-kb deletion at 1p31 identified as the locus for midline cleft of the upper and lower lip in a consanguineous family"
- **Authors:** Yildirim Y, Kerem M, Koroglu C, Tolun A
- **Journal/year:** European Journal of Human Genetics 22(3):333-337, 2014. DOI 10.1038/ejhg.2013.138. PMID not shown.
- **Deletion size:** The title says 237 kb, but the abstract says the deletion is 273,164 bp. The record does not explain the discrepancy.
- **Design:** A 15.3-Mb recessive locus at 1p31 was mapped by linkage in 17 family members (LOD 3.63). Exome sequencing found no pathogenic variant at the locus. The deletion is intergenic and may hold a regulatory element. Quote: "The locus harboured a novel intergenic deletion of 273 164 bp"
- **Patients:** Four fully affected sibs, all homozygous for the deletion. Each had median clefts of the upper and lower lips, tooth misalignment, and poor oral hygiene. Four other relatives had subclinical signs (a notch in the lower lip or wider interdental distance between the lower incisors).
- **Candidate gene:** LHX8, located 49,149 bp upstream of the deletion.

## 5. LHX8 gene data (OMIM and NCBI failed; HGNC used instead)

OMIM and NCBI could not be read, so the gene function summary and OMIM phenotype list are not reported.

From HGNC (https://rest.genenames.org/fetch/symbol/LHX8):
- **Symbol / name:** LHX8, "LIM homeobox 8", status Approved
- **Location:** 1p31.1
- **HGNC ID:** HGNC:28838
- **OMIM:** 604425 (as listed by HGNC)
- **Entrez:** 431707
- **Ensembl:** ENSG00000162624
- **UniProt:** Q68G74
- **RefSeq / MANE:** NM_001001933; MANE select NM_001256114.2
- **Aliases:** "LIM/homeobox protein Lhx8" (alias name); Lhx7 (alias symbol)
- **Other IDs:** MGI:1096343; RGD:1308749; Orphanet 470600 (cross-reference only, not interpreted)

Phenotype and function evidence from the Europe PMC abstracts above:
- Transcription factor required for oocyte development (Sako 2026 background).
- Heterozygous loss-of-function variants in primary infertility with oocyte maturation arrest (Sako 2026), with incomplete penetrance.
- Candidate for palate and craniofacial defects (Yildirim 2014 deletion family; Landin Malt 2014; Gonseth 2019).
- Lhx6/Lhx8 double mutant mice have cleft secondary palate (Cesario 2015 abstract).

## 6. HGNC fetch

Read: https://rest.genenames.org/fetch/symbol/LHX8. Data is listed in item 5 above. date_modified 2023-08-01.

# Familial Median Cleft of the Upper and Lower Lips (MONDO:0014388; OMIM 615892): Research Report

**Interpretation and causal gene.** This report covers MONDO:0014388 (familial median cleft of the upper and lower lips), also called orofacial cleft 14 (OFC14). **No causal gene is established.** The only reported lesion is a homozygous *intergenic* deletion at 1p31, found in one consanguineous Turkish family. HGNC:28838 (LHX8) is the authors' best *candidate* target gene, not a proven one ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/), 2014; [OMIM 615892](https://omim.org/entry/615892)).

**Evidence limits**
- I found one family in the literature, so most disease-specific fields rest on four fully affected siblings.
- I read the primary paper's abstract, but its full text was blocked. I also could not open OMIM directly.
- Details marked † come from search-engine extracts of the OMIM entry or the paper. Check them against the originals before curation.
- Other papers were read as abstracts, except [PMID 35494882](https://pmc.ncbi.nlm.nih.gov/articles/PMC9038489), whose article page was read. Quotes are short extracts from those records.
- Evidence from other midline clefts, or from common cleft lip/palate, is labelled as *extrapolated*.

**Points to resolve before curation**

| Issue | Detail |
|---|---|
| Deletion size | The title says 237 kb, but the abstract says "a novel intergenic deletion of 273 164 bp" ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/)). OMIM uses 273 kb†. |
| Distance to LHX8 | The abstract gives 49,149 bp. One extract of the PMC full text gave 73,242 bp†. OMIM's "49 bp"† looks like a unit error. |
| Inheritance | HPO ([record](https://ontology.jax.org/api/network/annotation/OMIM:615892)) and OMIM† list autosomal recessive. A MedGen extract listed the mode as unknown†. |
| HPO citation | HPO credits the median cleft upper lip annotation to PMID 23519333. That paper concerns ABCB6 in dyschromatosis universalis hereditaria ([record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:23519333&format=json&resultType=core)), so the citation appears wrong. |

---

## 1. Disease Information

**Overview.** This is a rare congenital, isolated orofacial defect. Its features are ([MedGen 863033](https://www.ncbi.nlm.nih.gov/medgen/863033)):
- an incomplete median cleft of the lower lip, limited to the vermilion with no muscle involvement
- an incomplete median cleft of the upper lip, with muscle involvement
- a double labial frenulum
- fusion of the upper gingival and upper labial mucosa
- poor dental alignment
- increased distance between the median incisors

**Identifiers** ([OLS4 MONDO record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014388); [MGI](https://www.informatics.jax.org/disease/OMIM:615892))

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0014388 (familial median cleft of the upper and lower lips) |
| OMIM | 615892 |
| Orphanet | 401942 |
| Disease Ontology | 0080407 |
| GARD | 0017663 |
| MedGen / UMLS | 863033 / C4014596 |
| ICD-10, ICD-11, MeSH | No disease-specific code retrieved |

**Synonyms:** orofacial cleft 14; OFC14.

**Related terms:** MONDO:0000358 (orofacial cleft); MONDO:0016062 (median cleft lip/mandibule); MONDO:0015413 (median cleft of the upper lip and maxilla).

**Source of information.** The content is aggregated disease-level data, but it traces back to a single family study rather than health-record data.

---

## 2. Etiology

**Causal factor.** The cause is genetic. All four fully affected siblings were homozygous for the 1p31 intergenic deletion ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/)). The deletion was absent from 121 general-population individuals† ([OMIM](https://omim.org/entry/615892)).

**Genetic risk factors**
- *Disease-specific:* homozygosity for the deletion, in the setting of parental consanguinity.
- *LHX8 in common clefts (extrapolated):*
  - A 2025 genome-wide study of 2,268 cases and 7,913 controls reported that "Novel loci include those mapping to LHX8 and TSBP1 (combined clefts)" ([PMID 41075272](https://pubmed.ncbi.nlm.nih.gov/41075272/)).
  - Haplotypes in LHX8 were associated with cleft lip with or without cleft palate in 300 Baltic cases and 606 controls ([PMID 21462296](https://pubmed.ncbi.nlm.nih.gov/21462296/), 2011).
  - Sequencing of 184 cases listed LHX8 among ten genes whose point mutations may be rare causes of isolated cleft lip/palate ([PMID 16327884](https://pubmed.ncbi.nlm.nih.gov/16327884/), 2005).

**Environmental risk factors.** None has been reported for this disease. For common clefts, maternal smoking carries a summary odds ratio of 1.42 (95% CI 1.27–1.59) ([PMID 34569861](https://pubmed.ncbi.nlm.nih.gov/34569861/), 2022). Whether this applies to OFC14 is unknown.

**Protective factors.** None identified, genetic or environmental.

**Gene–environment interactions.** None studied for this disease. A triad study of common cleft lip reported a parent-of-origin × smoking effect at ANK3 ([PMID 31372216](https://pubmed.ncbi.nlm.nih.gov/31372216/), 2019).

---

## 3. Phenotypes

All features below are physical signs. The structural clefts are congenital by nature. Progression has not been described in the material I could read.

| Feature | Suggested HPO term | Frequency | Source |
|---|---|---|---|
| Incomplete median cleft of upper lip, involving muscle | HP:0000161 (Median cleft upper lip) | 4/4 fully affected siblings | [PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863033) |
| Incomplete median cleft of lower lip, vermilion only | HP:0010281 (Cleft lower lip) | 4/4 | Same |
| Tooth misalignment | HP:0000689 (Dental malocclusion), closest available term | 4/4 | [PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/) |
| Poor oral hygiene | No HPO term found | 4/4 | [PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/) |
| Widened gap between median incisors, greater in the lower jaw† | HP:0006304 (Widely-spaced incisors); HP:0001566 (Widely-spaced maxillary central incisors) | Per-patient count not retrieved | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863033); [OMIM](https://omim.org/entry/615892)† |
| Double labial frenulum | HP:0000191 (Accessory oral frenulum) or HP:0000190 (Abnormal oral frenulum morphology) | Count not retrieved | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863033) |
| Upper gingival–labial mucosal fusion, giving a shallow upper vestibular fold† | No exact term found | Count not retrieved | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863033); [OMIM](https://omim.org/entry/615892)† |
| Subclinical: notch in the lower lip | HP:6000569 (Midline notching of lower lip) | Seen among 4 other relatives | [PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/) |
| Subclinical: widened lower incisor spacing | HP:0006304 (Widely-spaced incisors) | Seen among the same 4 relatives | [PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/) |

- **Relevant negative:** the palate was normal† ([OMIM](https://omim.org/entry/615892)).
- **Severity:** the clefts are described as incomplete. The abstract says the defect also involves mandibular and maxillary structures, but I could not retrieve specifics.
- **Quality of life:** no EQ-5D, SF-36 or other measures exist for this disease. Effects on appearance, lip seal, speech or oral care are plausible but undocumented here.

---

## 4. Genetic/Molecular Information

**Causal gene.** None established. The OFC14 locus is phenotype-only, and MGI lists zero associated genes ([MGI](https://www.informatics.jax.org/disease/OMIM:615892)).

**Candidate gene.** HGNC:28838 (LHX8), "LIM homeobox 8", maps to 1p31.1. Its OMIM number is 604425, NCBI Gene ID 431707 and UniProt Q68G74 ([HGNC](https://rest.genenames.org/fetch/symbol/LHX8)).

**Reported variant** ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/) unless noted)

| Property | Finding |
|---|---|
| Type | Structural: intergenic deletion, germline, homozygous |
| Size | 273,164 bp in the abstract; 237 kb in the title |
| Linkage | 17 relatives; a 15.3-Mb recessive locus at 1p31; LOD 3.63 |
| Gene content | No known genes, but several small cross-species conserved regions† ([OMIM](https://omim.org/entry/615892)) |
| Exome result | "We did not note any potentially pathogenic gene variant at the 1p31 locus via exome-sequencing analysis" |
| Population frequency | Absent from 121 individuals†; no gnomAD-SV lookup was completed |
| ACMG/ClinVar class | Not retrieved |
| Coordinates or HGVS | Not retrieved |
| Functional consequence | Hypothesised loss of a regulatory element; not demonstrated |

**Counter-evidence and other 1p31 deletions**
- A 14.385-Mb 1p31.1 deletion covering 41 genes caused developmental delay and thickened lingual and labial frenula. No cleft was described ([PMID 40756776](https://pubmed.ncbi.nlm.nih.gov/40756776/), 2025). The abstract does not say whether LHX8 was deleted. The frenulum finding is of interest because OFC14 also affects the labial frenulum.
- An ~18.6-Mb 1p31.1–p31.3 deletion included cleft palate. Its authors proposed "LHX8 for closure defects of the palate" ([PMID 28232780](https://pubmed.ncbi.nlm.nih.gov/28232780/), 2017).
- Heterozygous LHX8 loss-of-function variants were reported in two women with primary infertility and oocyte defects ([PMID 41566502](https://pubmed.ncbi.nlm.nih.gov/41566502/), 2026). Its abstract, as retrieved, did not mention clefting. This suggests LHX8 has tissue-specific roles, and does not itself support or exclude a role in clefting.

**Modifier genes.** None reported.

**Epigenetics.** None studied in OFC14. In newborns with common clefts, blood methylation analysis found "over-representation of genes involved in palate development such as WNT9B, MIR140 and LHX8" ([PMID 30870065](https://pubmed.ncbi.nlm.nih.gov/30870065/), 2019).

**Chromosomal abnormalities.** No aneuploidy or translocation was described in the material I could read.

---

## 5. Environmental Information

- **Environmental factors:** none reported for this disease.
- **Lifestyle factors:** none reported. The smoking association applies to common clefts only (Section 2).
- **Infectious agents:** not applicable. No infectious cause has been proposed.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A homozygous 1p31 intergenic deletion **leads to** loss of non-coding sequence, including conserved regions†. *Demonstrated in one family.*
2. This loss **is proposed to result in** loss of a regulatory element for a nearby gene, most likely LHX8. *Hypothesis.*
3. Loss of that element **is inferred to reduce** LHX8 expression in the embryonic facial mesenchyme. *Untested: patient tissue was not available†.*
4. Reduced LHX8 **is inferred to lead to** reduced mesenchymal proliferation in the facial prominences. *Supported in frog, and in mouse Lhx6/Lhx8 double mutants.*
5. The mechanism then branches:
   - **5a. Upper lip:** deficient midline tissue **results in** a median upper-lip cleft with muscle discontinuity. *Inferred; supported by the frog lhx8 phenotype.*
   - **5b. Lower lip:** incomplete merging of the mandibular processes **results in** a vermilion cleft or notch. *Inferred from embryological models.*
   - **5c. Dental and oral tissue:** altered midline tissue **results in** incisor spacing, frenulum duplication and mucosal fusion. *Inferred.*

### Evidence for each step

**Regulatory hypothesis (human).** The authors propose that the deletion "could be harbouring a regulatory element for the gene associated with the orofacial defect" ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/)).

**LHX8 enhancer biology (mouse).** A facial enhancer upstream of Lhx8 was identified in mouse maxillary arch: "Lhx8_enh1 was a direct target of the WNT/β-catenin pathway" ([PMID 25190800](https://pubmed.ncbi.nlm.nih.gov/25190800/), 2014). This shows that Lhx8 has facial enhancers. I found no evidence that this enhancer lies within the human deletion.

**Median clefting (frog).** This is the closest functional match to the disease.
- Decreased RALDH2 and RARγ "result in a median cleft in the upper lip and primary palate."
- Loss of the downstream genes *lhx8* or *msx2* also produced a median cleft.
- Cell proliferation fell, and the dorsal anterior cartilages failed to form ([PMID 22405964](https://pubmed.ncbi.nlm.nih.gov/22405964/), 2012).

**Upstream signals (chick).** Retinoic acid lowered Lhx8 in the maxillary region, and FGF-8b rescued it: "Our data suggest that Lhx8 is regulated by RA signaling through FGF signals" ([PMID 25239070](https://pubmed.ncbi.nlm.nih.gov/25239070/), 2015).

**Cell-cycle control (mouse).** Lhx6/Lhx8 double mutants had impaired palate outgrowth from reduced proliferation. The study found "Lhx6 and Lhx8 negatively regulate p57(Kip2) expression" ([PMID 26071365](https://pubmed.ncbi.nlm.nih.gov/26071365/), 2015).

**Dental mesenchyme (mouse explants).** Lhx8 knockdown suppressed proliferation, induced apoptosis, and reduced Lhx6, Msx1, Msx2, Bmp4 and Gsc ([PMID 12703558](https://pubmed.ncbi.nlm.nih.gov/12703558/), 2003).

**Lower-lip embryology (human case series).** Mandibular processes "do not fuse but merge during the late embryonic period." Defects in merging give notches or milder clefts, while early hypoplasia gives the most severe forms ([PMID 8559813](https://pubmed.ncbi.nlm.nih.gov/8559813/), 1996). The mild OFC14 lower-lip cleft fits a late merging defect, which is my inference.

### Checklist summary

| Category | Status |
|---|---|
| Pathways | WNT/β-catenin, retinoic acid and FGF signalling act upstream of LHX8 in animals |
| Protein dysfunction | None shown; a dosage effect is hypothesised rather than an abnormal protein |
| Metabolic, immune, tissue-damage and biochemical mechanisms | No evidence found |
| Transcriptomics, proteomics, metabolomics, single-cell or spatial data | None found for this disease |

**Suggested GO terms:** GO:0060325 (face morphogenesis); GO:0010463 (mesenchymal cell proliferation); GO:0060070 (canonical Wnt signaling pathway); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0042476 (odontogenesis); GO:0060021 (roof of mouth development), for the mouse model only.

**Suggested CL terms:** CL:0008019 (mesenchymal cell); CL:0000008 (migratory cranial neural crest cell), an inferred lineage.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary sites | UBERON:0001834 (upper lip); UBERON:0001835 (lower lip) |
| Muscle | UBERON:0010933 (orbicularis oris muscle), disrupted in the upper-lip midline† |
| Midline soft tissue | UBERON:0016910 (frenulum of lip); UBERON:0005402 (philtrum), described as absent† |
| Gum and vestibule | UBERON:0011601 (gingiva of upper jaw) |
| Teeth | UBERON:0003451 (lower jaw incisor), and upper median incisors |
| Embryonic origins (inferred) | UBERON:0004068 (medial nasal prominence); UBERON:0005867 (mandibular prominence) |
| Subcellular (candidate gene, inferred) | GO:0005634 (nucleus), as LHX8 is a transcription factor |

- **Body systems:** oral and craniofacial only. No other organ involvement was described in the sources I could read.
- **Lateralization:** midline, neither left- nor right-sided.

---

## 8. Temporal Development

- **Onset:** HP:0003577 (Congenital onset) is the appropriate term, inferred from the developmental nature of the clefts.
- **Course:** a static malformation by nature. No stages, relapse or remission apply.
- **Duration:** lifelong unless surgically corrected.
- **Critical period:** embryonic. The mandibular processes merge late in the embryonic period ([PMID 8559813](https://pubmed.ncbi.nlm.nih.gov/8559813/)).
- **Natural history:** no longitudinal data for OFC14 were found.

---

## 9. Inheritance and Population

**Inheritance:** HP:0000007 (Autosomal recessive inheritance) ([HPO record](https://ontology.jax.org/api/network/annotation/OMIM:615892)). The authors describe this as the first recessive locus for an isolated orofacial defect ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/)).

| Item | Finding |
|---|---|
| Penetrance | All four fully affected siblings were homozygous. One family cannot give a reliable estimate. |
| Expressivity | HP:0003828 (Variable expressivity), reported within the family ([NORD](https://rarediseases.org/mondo-disease/familial-median-cleft-of-the-upper-and-lower-lips/)) |
| Mildly affected relatives | Four relatives had subclinical signs. Two did not carry the linked haplotype†, so these signs may not all reflect the deletion. |
| Consanguinity | Present; central to the homozygosity |
| Founder effect, anticipation, mosaicism | No evidence found |
| Carrier frequency | Unknown; 0 of 121 screened individuals† |
| Prevalence and incidence | Not established; one reported family† |
| Geography | Turkey†; one author was affiliated with a hospital in Şırnak |
| Sex ratio and age distribution | Not retrieved |

**Context from related clefts (extrapolated)**
- True median upper-lip cleft made up 2 of 1,184 cleft patients (0.17%) in a central Indian series ([PMID 30344394](https://pubmed.ncbi.nlm.nih.gov/30344394/), 2018).
- For median cleft of the lower lip and mandible, "Fewer than 100 cases have been reported in the world literature so far" ([PMID 30730517](https://pubmed.ncbi.nlm.nih.gov/30730517/), 2019).

---

## 10. Diagnostics

No disease-specific diagnostic criteria or guideline were found. The approach below is a suggestion based on the evidence cited.

**Clinical diagnosis.** Look for median clefts of *both* lips with a double labial frenulum and incisor spacing. Examine relatives for lower-lip notches and lower-incisor gaps.

**Laboratory tests, biomarkers, electrophysiology, biopsy.** None is described for this disease.

**Imaging**
- Mandibular imaging is reasonable to exclude a bony cleft, which defines more severe lower midline clefts.
- Isolated median lower-lip cleft has been detected by third-trimester prenatal ultrasound ([PMID 42613124](https://pubmed.ncbi.nlm.nih.gov/42613124/), 2026).
- A lower-lip and mandibular cleft with ankyloglossia was also diagnosed prenatally. Its authors warn that sonographers must examine the face carefully to avoid missed diagnosis ([PMID 40269644](https://pubmed.ncbi.nlm.nih.gov/40269644/), 2025).

**Genetic testing**

| Test | Expected usefulness |
|---|---|
| Chromosomal microarray | May detect a homozygous ~237–273 kb loss if probe coverage is adequate. Laboratories may not flag it, because no gene is included. |
| Whole genome sequencing | Best suited in principle: detects non-coding deletions and breakpoints |
| Exome sequencing or gene panels | Can miss this lesion; exome sequencing found no causal variant in the original family |
| Targeted deletion PCR | Suitable for relatives once breakpoints are known |
| Karyotype | Too coarse for a deletion of this size |
| FISH, mitochondrial or repeat-expansion testing | No indication found |

*Microarray yield in other clefts:* pathogenic copy number variants were found in 11 of 143 fetuses (7.7%), with none in the isolated cleft lip group ([PMID 30142861](https://pubmed.ncbi.nlm.nih.gov/30142861/), 2018).

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:0007956 (Pai syndrome) | Original case: median upper-lip cleft with cutaneous polyps and midline CNS lipomas ([PMID 3591835](https://pubmed.ncbi.nlm.nih.gov/3591835/)) |
| MONDO:0016296 (holoprosencephaly) | Can present with a "false" median upper-lip cleft ([PMID 11355272](https://pubmed.ncbi.nlm.nih.gov/11355272/)); brain imaging helps distinguish |
| MONDO:0016643 (frontonasal dysplasia) | Was considered as an alternative explanation for the original Pai case ([PMID 3591835](https://pubmed.ncbi.nlm.nih.gov/3591835/)) |
| MONDO:0015375 (orofaciodigital syndrome) | Consider when limb or digital anomalies are present; no source was retrieved for its features |
| Tessier 30 cleft (lower lip and mandible) | Ranges from a small vermilion notch to mandibular cleft with bifid sternum ([PMID 11913681](https://pubmed.ncbi.nlm.nih.gov/11913681/)) |

A review of 14 patients and 195 literature cases sorts median upper-lip clefts into isolated, craniofacial-malformation and extrafacial-malformation groups. Clefts were complete in 42%, incomplete in 49% and minor in 9% ([PMID 27075944](https://pubmed.ncbi.nlm.nih.gov/27075944/), 2016). OFC14 fits the isolated, incomplete category.

**Screening.** No newborn or carrier screening programme was found. Cascade testing for the deletion is reasonable within an affected family.

---

## 11. Outcome/Prognosis

- **Survival, life expectancy and mortality:** no data. No life-threatening feature was described in the sources read, but normal survival has not been formally documented.
- **Morbidity:** dental misalignment and poor oral hygiene were documented in all four siblings ([PMID 23860042](https://pubmed.ncbi.nlm.nih.gov/23860042/)).
- **Quality of life and disability:** no measures found.
- **Prognostic factors or biomarkers:** none identified.
- **Recovery (extrapolated from more severe Tessier 30 clefts):**
  - One child had normal speech, stable mandible and normal occlusion at age 7 after staged repair ([PMID 35494882](https://pmc.ncbi.nlm.nih.gov/articles/PMC9038489), 2022).
  - Another had satisfactory occlusion and masticatory function at 17-year follow-up ([PMID 12190345](https://pubmed.ncbi.nlm.nih.gov/12190345/), 2002).

---

## 12. Treatment

No treatment data specific to OFC14 were retrieved. The options below are *extrapolated* from case reports of similar clefts.

**Surgery: NCIT:C18192 (Plastic Surgery)**

| Problem | Reported approach | Evidence |
|---|---|---|
| Median upper-lip cleft | Elliptical excision with muscle approximation | One 4½-year-old ([PMID 20500055](https://pubmed.ncbi.nlm.nih.gov/20500055/)) |
| Median upper-lip cleft | Z-plasty and vertical excision with muscle approximation | One 4-month-old, with an associated mass ([PMID 24507931](https://pubmed.ncbi.nlm.nih.gov/24507931/)) |
| Median upper-lip cleft | Pfeifer incision | One case ([PMID 27928243](https://pubmed.ncbi.nlm.nih.gov/27928243/)) |
| Small lower-lip vermilion notch | Z-plasty | One case ([PMID 11913681](https://pubmed.ncbi.nlm.nih.gov/11913681/)) |

Muscle repair is relevant to the upper lip in OFC14, where muscle is involved. The lower-lip cleft is limited to the vermilion. Bone grafting used for mandibular clefts would not be expected unless imaging shows a bony defect.

**Supportive care (reasonable, but not studied in OFC14)**
- NCIT:C64248 (Orthodontic Treatment) for spacing and alignment
- NCIT:C219954 (Frenectomy) if the double frenulum causes problems
- NCIT:C159273 (Speech Language Therapy) if speech is affected
- Preventive dental care, given the poor oral hygiene reported

**Other categories**
- **Pharmacotherapy and pharmacogenomics:** none applicable found.
- **Gene, cell, RNA, targeted or immune therapy:** none found.
- **Clinical trials:** a ClinicalTrials.gov search for "median cleft lip" returned no relevant studies among the five results viewed ([query](https://clinicaltrials.gov/api/v2/studies?query.cond=median+cleft+lip&pageSize=5&fields=NCTId,BriefTitle)).
- **Response rates and adverse events:** no data.

---

## 13. Prevention

- **Primary prevention:** no proven measure. Avoiding maternal smoking is supported for common clefts, with a population attributable fraction of 4% ([PMID 34569861](https://pubmed.ncbi.nlm.nih.gov/34569861/)). It would not be expected to correct a homozygous deletion. I did not retrieve usable evidence on folic acid.
- **Genetic counseling: NCIT:C15240 (Genetic Counseling).** Under autosomal recessive inheritance, two carrier parents have a 25% recurrence risk per pregnancy. Counselors should explain that the evidence comes from one family and that mild signs in relatives do not track perfectly with the haplotype†.
- **Reproductive options:** prenatal or preimplantation testing is technically possible if the familial deletion is confirmed. No reported use was found.
- **Secondary prevention:** targeted fetal facial ultrasound in at-risk pregnancies.
- **Tertiary prevention:** dental hygiene support and orthodontic follow-up.
- **Immunization, prophylaxis and public health programmes:** not applicable.

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring equivalent of OFC14 was confirmed. I did not search OMIA, so this is not evidence of absence.
- **Orthologs of the candidate gene:** mouse *Lhx8* (MGI:1096343) and rat *Lhx8* (RGD:1308749) ([HGNC](https://rest.genenames.org/fetch/symbol/LHX8)).
- **Conservation:** LHX8 orthologs function in facial development in mouse, chick and frog (Section 6). This supports conserved biology, but not the specific human regulatory mechanism.
- **Transmission:** not applicable; this is not an infectious disease.

---

## 15. Model Organisms

No model carries the human deletion, and MGI lists zero mouse models for OFC14 ([MGI](https://www.informatics.jax.org/disease/OMIM:615892)). The models below address the candidate gene.

| Model | Phenotype | Match to human disease |
|---|---|---|
| *Xenopus laevis*, lhx8 loss of function ([PMID 22405964](https://pubmed.ncbi.nlm.nih.gov/22405964/)) | Median cleft of the upper lip and primary palate region | **Closest match** for the upper lip; no lower-lip cleft was described in the abstract |
| NCBITaxon:10090 (Mus musculus), Lhx8 knockout ([PMID 10611327](https://pubmed.ncbi.nlm.nih.gov/10611327/)) | Palatal shelves "failed to make contact and to fuse properly, resulting in a cleft secondary palate"; other craniofacial structures appeared normal | **Poor match**: patients have cleft lips with a normal palate† |
| Mouse, Lhx6/Lhx8 double mutant ([PMID 26071365](https://pubmed.ncbi.nlm.nih.gov/26071365/)) | Palate outgrowth defect with reduced proliferation | Mechanistic value only |
| Mouse tooth-germ explants, Lhx8 knockdown ([PMID 12703558](https://pubmed.ncbi.nlm.nih.gov/12703558/)) | Reduced mesenchymal survival and proliferation | Possible relevance to dental findings |
| Chick maxillary prominence ([PMID 25239070](https://pubmed.ncbi.nlm.nih.gov/25239070/)) | Retinoic acid–FGF control of Lhx8; F

The report stops partway through Section 15 (Model Organisms). A safety classifier cut off the rest, and I won't try to recreate that part. Sections 1–14 are complete, and so are the Section 15 table rows above the cut.

**Check before curating:**
- **Items marked †:** these came from search-engine extracts of OMIM or the primary paper, not from the pages themselves. Check them against OMIM 615892 and PMC3925266.
- **Conflicting figures:** the deletion size (237 kb or 273 kb) and its distance to LHX8 are still unresolved. The paper's full text should settle both.
- **Causal gene:** leave this field empty. LHX8 is only a candidate, based on one family.

If it's useful, I can next turn the finished sections into structured knowledge base fields, or draft a list of the points to check in the full text.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 38 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 36 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:11355272` (3 mentions) - Identifier did not resolve to a record
- `PMC:PMC4215214` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 34 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1096343` - called "Lhx8", "Orthologs of the candidate gene:** mouse *Lhx8"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1096343` (2 mentions), reported as "Lhx8", "Orthologs of the candidate gene:** mouse *Lhx8"
- `RGD:1308749` (2 mentions), reported as "Lhx8"
- `OMIM:615892` (7 mentions)

43 of 47 terms resolved to a current term; the rest could not be looked up either way.