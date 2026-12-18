---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:55:30.270248'
end_time: '2026-12-16T18:00:13.258126'
duration_seconds: 282.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 99 With Hypogammaglobulinemia And Autoimmune Cytopenias
  mondo_id: MONDO:0030798
  category: Mendelian
  causal_genes: CTNNBL1
  omim_id: OMIM:619846
  synonyms: IMD99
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
  num_turns: 14
  total_cost_usd: 0.8811877349999999
  session_id: 0fde6857-bdd0-4958-b306-28eddf4e3aeb
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 11
  verified: 9
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.182
  quotes_checked: 9
  quotes_valid: 4
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:32484799
  - PMC:PMC2919239
  - PMID:23343763
  relevance_assessed: 9
  on_topic: 8
  unresolved_references:
  - DOI:10.1172/JCI131297
  - DOI:10.1016/j.jaci.2025.01.005
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 16
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0000178
    reported_labels:
    - 'blood: B cells, platelets'
    ontology_label: blood
  not_configured: 4
  not_configured_terms:
  - OMIM:619846
  - DOID:0061069
  - DOID:628
  - DOID:0050737
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 99 With Hypogammaglobulinemia And Autoimmune Cytopenias
- **MONDO ID:** MONDO:0030798 (if available)
- **Causal gene(s):** CTNNBL1
- **OMIM:** OMIM:619846
- **Synonyms:** IMD99
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 99 With Hypogammaglobulinemia And Autoimmune Cytopenias** covering all of the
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

Gathering sources now: the main 2020 paper was blocked on PMC, so I'm getting it from JCI and pulling the curation and mouse-model pages alongside.

# Immunodeficiency 99 with hypogammaglobulinemia and autoimmune cytopenias (IMD99; OMIM:619846; MONDO:0030798) — research report

**Scope.** This report covers the disease with these identifiers: MONDO:0030798 (immunodeficiency 99 with hypogammaglobulinemia and autoimmune cytopenias), OMIM:619846, causal gene **CTNNBL1** (HGNC:15879), which encodes β‑catenin‑like protein 1. One human patient has been published (Kuhny et al., *J Clin Invest* 2020, PMID 32484799, DOI 10.1172/JCI131297), so most clinical sections describe that single case.

**Retrieval limits.**
- The PMC copy of the main paper was blocked by a captcha. It was read from jci.org instead, and that publisher page restricted verbatim quoting to short excerpts.
- Table 1 (immunoglobulin values) and the supplementary data were not available.
- OMIM, Orphanet, MalaCards and PanelApp pages could not be read directly (blocked, or 403 errors).
- Some details were seen only in a summary of the article's later sections (Methods, the rest of the Discussion, references), not in verbatim text. These are marked **[summary‑derived, unverified]**.

---

## 1. Disease information

**Overview.** IMD99 is an autosomal recessive primary antibody deficiency, clinically a form of CVID with autoimmune cytopenia (CVID+AIC). It is caused by a homozygous missense variant in *CTNNBL1*. The Disease Ontology definition (DOID:0061069) is: "a combined T cell and B cell immunodeficiency characterized by recurrent sinopulmonary infections in early childhood, with homozygous mutation in CTNNBL1 on chromosome 20q11" ([Disease Ontology](https://disease-ontology.org/term/DOID:0061069); [MGI](https://www.informatics.jax.org/disease/OMIM:619846)).

The index paper states: "The patient is a 15-year-old Hispanic female born to nonconsanguineous parents" who "presented in early life with progressive hypogammaglobulinemia, AICs, and recurrent infections" ([JCI, PMID 32484799](https://www.jci.org/articles/view/131297)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0030798 (immunodeficiency 99 with hypogammaglobulinemia and autoimmune cytopenias); exact synonym "IMD99" (OLS4) |
| OMIM (phenotype) | 619846. OMIM uses the "?" prefix for a provisional gene–phenotype link: "?Immunodeficiency 99 with hypogammaglobulinemia and autoimmune cytopenias \| AR \| 3 \| 619846 \| CTNNBL1 \| 611537" (OMIM mirror via search) |
| OMIM (gene) | 611537 |
| Disease Ontology | DOID:0061069. Parents: DOID:628 (combined T cell and B cell immunodeficiency) and DOID:0050737 (autosomal recessive disease) |
| KEGG Disease | Listed under "Disorders of adaptive immunity" (H02526) ([KEGG](https://www.kegg.jp/entry/H02526)) |
| Orphanet, ICD‑10/11, MeSH | No disease‑specific code found. The closest category is CVID (ICD‑10 D83). No specific Orphanet ORPHAcode was retrieved. |

**Synonyms.** IMD99; immunodeficiency 99; CTNNBL1‑associated CVID; CVID with autoimmune cytopenia due to CTNNBL1 deficiency.

**Source of information.** All data come from one individual patient case report plus her family, with functional work in cell lines. There are no aggregated cohort or registry data.

---

## 2. Etiology

**Causal factor.** The cause is a homozygous germline missense variant, NM_030877.4:c.1396A>G, p.Met466Val (M466V), in exon 14 of *CTNNBL1* (hg19 chr20:g.36488304A>G). The variant weakens the CTNNBL1–AID interaction and reduces nuclear AID ([PMID 32484799](https://www.jci.org/articles/view/131297)).

**Genetic risk factors.** The only known risk factor is biallelic inheritance of the M466V allele.
- The father, mother and brother are heterozygous and unaffected, with normal memory B and T cell numbers. The authors describe the pattern as autosomal recessive.
- Allele frequency: "The variant is very rare, with a minor allelic frequency of 7.97 × 10–6 and no homozygotes in the gnomAD database" (PMID 32484799).

**Environmental risk factors.** None described. Infections are consequences of the disease, not causes.

**Protective factors.** None identified, genetic or environmental. Heterozygous carriers are clinically and immunologically normal (PMID 32484799).

**Gene–environment interactions.** Not reported. CTD and GWAS Catalog have no disease‑specific entries.

---

## 3. Phenotypes

All phenotypes come from n = 1, so frequencies cannot be estimated.

| Phenotype | Type | HPO | Onset / course | Source |
|---|---|---|---|---|
| Progressive hypogammaglobulinemia; no specific antibody responses | Lab | HP:0004313 (Decreased circulating immunoglobulin concentration); HP:0032140 (Decreased specific antibody response to vaccination) [summary‑derived] | Early life; progressive | PMID 32484799 |
| Recurrent infections (sinopulmonary per DO and summary) | Sign | HP:0002719 (Recurrent infections); HP:0005425 (Recurrent sinopulmonary infections) | Early childhood | PMID 32484799; DOID:0061069 |
| Immune‑mediated thrombocytopenia (ITP at age ~2 with recurrences, later steroid‑resistant [summary‑derived]) | Sign / lab | HP:0001973 (Autoimmune thrombocytopenia); HP:5210419 (Autoimmune cytopenia) | Early childhood; relapsing | PMID 32484799 |
| Markedly reduced memory B cells (CD19+CD27+); virtually no IgA+ switched cells; most CD27+ cells IgM+ | Lab | HP:0030374 (Decreased memory B cell proportion); HP:0030388 (Decreased class-switched memory B cell proportion) | n/a | PMID 32484799 |
| Expanded CD19hiCD21–/lo B cells | Lab | HP:0033207 (Increased CD21low B cell proportion) | n/a | PMID 32484799 |
| Decreased Tregs (CD4+CD25hiCD127loFOXP3+), which were still functionally suppressive | Lab | HP:0020113 (Decreased regulatory T cell proportion) | n/a | PMID 32484799 |
| Increased circulating CD4+CXCR5+PD‑1hi Tfh‑like cells | Lab | No HPO term found (cell type: CL:0002038, T follicular helper cell) | n/a | PMID 32484799 |
| Lymphadenopathy, with follicular hyperplasia and many germinal centers with attenuated mantle zones on biopsy; ill‑defined granulomas [summary‑derived] | Sign / pathology | HP:0002716 (Lymphadenopathy); HP:0002729 (Follicular hyperplasia); HP:0032252 (Granuloma) | Childhood (by about age 8 [summary‑derived]) | PMID 32484799 |
| Persistent lymphopenia and poor PHA proliferation [summary‑derived] | Lab | HP:0001888 (Decreased total lymphocyte count) | n/a | PMID 32484799 |
| Vitiligo; growth delay [summary‑derived] | Sign | HP:0001045 (Vitiligo) | n/a | PMID 32484799 |

- **Onset:** HP:0011463 (Childhood onset).
- **Quality of life:** No quality‑of‑life instruments have been reported. The burden can be inferred from lifelong immunoglobulin replacement, recurrent infections and refractory thrombocytopenia (bleeding risk), but this is not measured.

---

## 4. Genetic and molecular information

**Gene.** *CTNNBL1*, HGNC:15879; NCBI Gene 56259; Ensembl ENSG00000132792; UniProt Q8WYA6; OMIM 611537.
- Location: 20q11.23 per HGNC. One OMIM‑derived listing gives 20q13.12, which looks like an error.
- Aliases: P14L, NAP ("nuclear associated protein"), NYD‑SP19, C20orf33 (HGNC REST).
- Protein: an armadillo‑repeat protein that associates with the CDC5L/Prp19 complex of the spliceosome (Chandra et al., *Cell Cycle* 2013, PMID 23343763, [PMC3610721](https://pmc.ncbi.nlm.nih.gov/articles/PMC3610721)).
- It was identified as an AID‑interacting partner by Conticello et al., *Mol Cell* 2008 (PMID 18722174), "Interaction between antibody-diversification enzyme AID and spliceosome-associated factor CTNNBL1" (cited in [PMC2919239](https://pmc.ncbi.nlm.nih.gov/articles/PMC2919239)).

**Pathogenic variant**
- p.Met466Val (c.1396A>G), germline, homozygous.
- Methionine 466 is conserved across species except rodents, which carry isoleucine.
- ClinVar classification was not retrieved. Given a single case, it should be treated as likely pathogenic or VUS‑level pending more cases.
- No rsID or CADD score is reported in the paper.

**Functional consequence:** a hypomorphic, partial loss of function specific to AID binding. Points that are directly verifiable on the JCI page:
- CTNNBL1 protein levels are unchanged.
- Binding to CDC5L is preserved.
- AID–CTNNBL1 complexes fall to about 25% of control in patient EBV‑B cell lines and to about 50% in knock‑in Ramos cells.
- "AID nuclear detection was decreased by half in CTNNBL1 466V/V Ramos B cells."
- Thermal stability of CTNNBL1 is reduced (CETSA).

**Gene‑disease validity**
- ClinGen (via GenCC, evaluated 17 May 2022) rated CTNNBL1 for autosomal recessive CVID (MONDO:0015517) as **Limited**: "1 patient from 1 publication," plus about 2.5 points of experimental evidence ([GenCC](https://search.thegencc.org/submissions/GENCC_000102-HGNC_15879-MONDO_0015517-HP_0000007-GENCC_100004); [genebe](https://genebe.net/gene/hg38/CTNNBL1)).
- PanelApp Australia rates it **Amber** (search snippets; the page itself was not accessible) ([PanelApp](https://panelapp-aus.org/panels/222/gene/CTNNBL1/)).
- A 2025 ClinGen curation of primary antibody deficiency genes exists (PMID 39826876, [JACI 2025](https://www.nature.com/nature-index/article/10.1016/j.jaci.2025.01.005)). Whether CTNNBL1 was re‑rated there was not verified.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

- No environmental, lifestyle or toxic causes are known.
- **Infectious agents:** recurrent (sinopulmonary) infections are secondary to the disease. The causative organisms were not specified in the retrieved text.
- **Unrelated function:** CTNNBL1 has a separate reported antiviral role, restricting HIV‑1 DNA integration in cell lines (Liang et al., *Cell Rep* 2022, PMID 35294870). It is not linked to IMD99.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A homozygous *CTNNBL1* c.1396A>G (p.M466V) variant **leads to** a CTNNBL1 protein that is expressed at normal levels but is less thermally stable. *(Demonstrated: patient EBV‑B cells and knock‑in Ramos cells.)*
2. The altered armadillo‑repeat protein **results in** weaker binding to AID (about 25–50% of normal), while binding to CDC5L (Prp19/spliceosome complex) is preserved. *(Demonstrated: co‑IP.)*
3. Weaker CTNNBL1–AID binding **leads to** less AID in the nucleus (about half). *(Demonstrated in Ramos cells.)* That CTNNBL1 acts here as a nuclear‑import or retention partner is **inferred**, partly from Ganesh et al., *J Biol Chem* 2011, which described CTNNBL1 as an NLS‑binding protein [summary‑derived citation].
4. Less nuclear AID **results in** less AID‑mediated deamination at Ig loci. The chain then branches:
   - **4a.** Somatic hypermutation (SHM) is reduced:
     - Patient IgG+ memory B cells average 6.7 VH mutations per clone, versus 18.2 ± 3.0 in 14 healthy donors and 7.6 ± 2.2 in 6 other CVID+AIC patients.
     - Knock‑in Ramos cells show about a 2‑fold reduction (P = 0.0064). Wild‑type, but not 466V, CTNNBL1 rescued SHM (P < 0.0001).
     - *Demonstrated.*
   - **4b.** Class‑switch recombination (CSR) is impaired: virtually no IgA+ switched memory cells, and most CD27+ cells are IgM+. *Observed in the patient. A causal link to the variant is inferred; no Ramos CSR assay was reported.*
5. Defective SHM and CSR **lead to** few class‑switched, affinity‑matured memory B cells and plasma cells. This **results in** progressive hypogammaglobulinemia, absent specific antibody responses and recurrent infections. *(Clinical correlation.)*
6. In parallel, failure of germinal‑center selection or tolerance **leads to** autoreactive B‑cell expansion:
   - expanded CD21lo B cells
   - increased VH4‑34 use (5.4% in the patient vs 1.5% ± 2.4% in healthy donors)
   - expanded circulating Tfh, decreased Treg numbers
   - hyperplastic germinal centers in lymph nodes
   
   This **results in** autoimmune thrombocytopenia. *(Associative; this pattern resembles other CVID+AIC (Romberg et al. 2019, cited by Kuhny et al.). Mechanistic linkage to CTNNBL1 is inferred.)*

**Molecular and cellular checklist**

| Category | Relevant concepts and terms |
|---|---|
| Pathways and processes | GO:0016446 (somatic hypermutation of immunoglobulin genes); GO:0045190 (isotype switching); GO:0006606 (protein import into nucleus); GO:0000398 (mRNA splicing, via spliceosome; CTNNBL1's housekeeping role); GO:0042113 (B cell activation). Despite the name, there is no evidence that the canonical Wnt/β‑catenin pathway is involved. |
| Components | GO:0000974 (Prp19 complex); GO:0005681 (spliceosomal complex); GO:0005634 (nucleus); GO:0005737 (cytoplasm) |
| Cells | CL:0000236 (B cell); CL:0000844 (germinal center B cell); CL:0000787 (memory B cell); CL:0000972 (class switched memory B cell); CL:0002038 (T follicular helper cell); CL:0000815 (regulatory T cell); CL:0000233 (platelet; the target of autoimmune destruction) |
| Protein dysfunction | Hypomorphic missense variant with impaired protein–protein interaction and reduced stability. No PDB structure of the variant was retrieved. |
| Metabolic, epigenetic, omics | None reported. RNA‑seq of CTNNBL1‑null mouse B cells showed "no consistent individual-gene splicing changes" (PMID 23343763). |

**Model and species caveat.**
- Mouse data conflict on CSR: Ctnnbl1 knockout in CH12F3 cells gave normal CSR (Han et al., *J Immunol* 2010, PMID 20585033: "We found normal levels of CSR in CTNNBL1-deficient cells, indicating that CTNNBL1 is dispensable for CSR"), whereas B‑cell conditional knockout reduced IgG1 switching by about one‑third (PMID 23343763).
- Possible explanations are species differences (rodents carry Ile466), redundancy, or a role mainly in SHM.

---

## 7. Anatomical structures

- **Primary:** immune system. UBERON:0000029 (lymph node), including UBERON:0010754 (germinal center); UBERON:0002371 (bone marrow); UBERON:0000178 (blood: B cells, platelets).
- **Secondary:** UBERON:0001004 (respiratory system), the site of sinopulmonary infections; skin (vitiligo, summary‑derived).
- Splenomegaly was not reported in the retrieved text.
- **Subcellular:** nucleus vs cytoplasm (AID distribution); the spliceosome / Prp19 complex.
- **Lateralization:** not applicable (systemic).

---

## 8. Temporal development

- **Onset:** early childhood, with ITP around age 2 (summary‑derived).
- **Course:** progressive hypogammaglobulinemia; relapsing, eventually steroid‑refractory thrombocytopenia; lymphadenopathy appearing later in childhood. The disease is chronic and lifelong.
- No staging, remission data or natural‑history studies exist.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007, Autosomal recessive inheritance). Heterozygous parents and brother are unaffected.
- **Penetrance and expressivity:** unknown (n = 1).
- **Anticipation and mosaicism:** not applicable or not reported.
- **Consanguinity:** absent (nonconsanguineous parents).
- **Ancestry:** Hispanic patient. A Colombian origin was summary‑derived and is unverified.
- **Founder effect:** none known.
- **Prevalence and incidence:** unknown. There is one published case. The predicted homozygote frequency for M466V (gnomAD MAF 7.97 × 10⁻⁶) is around 6 × 10⁻¹¹ (calculated here).
- **Sex ratio:** not determinable.

A Europe PMC search (662 hits for "CTNNBL1", first 50 screened) and web searches found **no additional IMD99 patients published 2021–2026**.

---

## 10. Diagnostics

- **Laboratory:**
  - serum IgG, IgA and IgM
  - specific vaccine antibody titers
  - B‑cell immunophenotyping: CD19, CD27, IgD/IgM/IgA/IgG, CD21
  - T‑cell subsets: Tregs, cTfh
  - lymphocyte proliferation assays
  - platelet counts and antiplatelet workup
- **Research assays:**
  - VH repertoire sequencing of memory B cells for the SHM load (a reduced mutation count is characteristic but not specific)
  - AID–CTNNBL1 co‑IP and nuclear AID quantification
  - CETSA
- **Histopathology:** lymph node with follicular hyperplasia, many germinal centers with attenuated mantle zones, tingible‑body macrophages and epithelioid histiocytes (PMID 32484799).
- **Genetic testing:**
  - The case was found by exome sequencing (the authors are from the Baylor‑Hopkins Center for Mendelian Genomics; [Rutgers CMG listing](https://cmg.rutgers.edu/node/783)).
  - NCIT:C101295 (Whole Exome Sequencing) and IEI/CVID gene panels that include *CTNNBL1*, such as PanelApp CVID and predominantly antibody deficiency panels and GTR‑listed tests ([GTR gene 56259](https://ncbi.nlm.nih.gov/gtr/genes/56259)), are appropriate.
  - CMA, karyotype, FISH, mtDNA and repeat‑expansion testing have no role.
- **Clinical criteria:** ESID or IUIS criteria for CVID, with genetic confirmation.
- **Differential diagnosis:**
  - other monogenic CVID+AIC: CTLA4, LRBA, NFKB1/2, PIK3CD, STAT3 GOF
  - AID (*AICDA*) and *UNG* deficiency (hyper‑IgM with high IgM, not hypogammaglobulinemia)
  - ALPS
  - Evans syndrome
- **Screening:** no newborn screening (KREC/TREC are unlikely to detect it; not studied). Cascade carrier testing in families is possible.

---

## 11. Outcome and prognosis

- No survival, mortality or quality‑of‑life data exist. The patient was alive at age 15.
- Known complications: recurrent infections, refractory thrombocytopenia (bleeding risk), and lymphoproliferation with granulomatous features.
- By analogy with CVID generally, the risks are bronchiectasis and lymphoma. This is not documented for IMD99.

---

## 12. Treatment

Treatments reported in the single case are summary‑derived and unverified: IV corticosteroids, IVIG and romiplostim. No disease‑specific trials exist.

| Intervention | Rationale | NCIT / CHEBI |
|---|---|---|
| Immunoglobulin replacement (IV or SC) | Antibody deficiency; standard CVID care | NCIT:C121331 (Intravenous Immunoglobulin Therapy); NCIT:C2701 (Therapeutic Immune Globulin) |
| Corticosteroids for ITP flares | First‑line ITP therapy; became ineffective in this patient | NCIT:C2322 (Corticosteroid); CHEBI:8382 (prednisone) |
| TPO‑receptor agonist | Steroid‑refractory ITP | NCIT:C52183 (Romiplostim); CHEBI:749606 (romiplostim) |
| Rituximab | Used in CVID‑associated refractory cytopenias generally; **not reported** for IMD99 | NCIT:C1702 (Rituximab) |
| HSCT | Theoretical option for severe refractory disease; **not reported** | NCIT:C15431 (Hematopoietic Cell Transplantation) |
| Antimicrobial prophylaxis and treatment | Infection control; general CVID practice | — |

- **Gene, RNA or targeted therapy:** none.
- **Pharmacogenomics:** none.
- **Clinical trials:** no NCT identifiers specific to CTNNBL1 were found.

---

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240, Genetic Counseling) for families with a known variant. Each pregnancy of carrier parents has a 25% recurrence risk, and prenatal or preimplantation testing is feasible.
- **Tertiary prevention:**
  - immunoglobulin replacement
  - infection prophylaxis
  - monitoring of platelets, lungs and lymphoproliferation
  - avoiding live vaccines while antibody deficient (general IEI guidance, not specific to IMD99)
- No population screening exists.

---

## 14. Other species

- No naturally occurring animal disease is known (OMIA: none found).
- Orthologs are conserved. Rodents carry Ile at position 466; humans and most other species carry Met (PMID 32484799).
- Relevant taxa: NCBITaxon:10090 (Mus musculus), NCBITaxon:9031 (Gallus gallus) and NCBITaxon:4896 (Schizosaccharomyces pombe).
- No zoonotic relevance.

---

## 15. Model organisms and systems

| Model | Findings | Recapitulation |
|---|---|---|
| Mouse germline *Ctnnbl1* knockout (two gene‑trap lines) | Mid‑gestation embryonic lethality; no weaned −/− pups (PMID 23343763) | Not a disease model. Human disease is hypomorphic, not null. |
| Mouse B‑cell conditional knockout (mb1‑Cre; CD19‑Cre), *Ctnnbl1* −/flx | Normal B‑cell development and subsets; delayed exit from quiescence (cyclin D3, CDK6, pRb reduced); about one‑third less IgG1 CSR; AID levels normal; SHM not tested (PMID 23343763) | Partial: mild CSR defect; no hypogammaglobulinemia or autoimmunity reported |
| Mouse CH12F3 *Ctnnbl1*‑null B‑cell line | Normal IgA CSR (PMID 20585033) | Does not recapitulate |
| Chicken DT40 B cells | AID mutants unable to bind CTNNBL1 have reduced IgV diversification (Conticello 2008, PMID 18722174, cited by Kuhny et al.) | Supports a role in SHM and gene conversion |
| Human Ramos B cells, CRISPR knock‑in *CTNNBL1* 466V/V | Halved AID binding and nuclear AID; about 2‑fold lower SHM; rescued by wild‑type CTNNBL1 (PMID 32484799) | Best mechanistic model |
| Patient EBV‑B cell lines | About 4‑fold fewer AID–CTNNBL1 complexes (PMID 32484799) | Patient‑derived |
| *S. pombe ctnnbl1Δ* | Delayed proliferation after nitrogen starvation (PMID 23343763) | Basic biology only |

- MGI lists **0 mouse models** for OMIM:619846 ([MGI](https://www.informatics.jax.org/disease/OMIM:619846)).
- No Ile466Met‑humanized or Met466Val knock‑in mouse has been reported.

---

## Key evidence quotes (short, verbatim)

- "We conclude that CTNNBL1 plays an important role in regulating AID-dependent antibody diversification in humans." (PMID 32484799)
- "AID nuclear detection was decreased by half in CTNNBL1 466V/V Ramos B cells" (PMID 32484799)
- "CTNNBL1 is an armadillo-repeat protein that associates with the CDC5L/Prp19 complex of the spliceosome." (PMID 23343763)
- "ablation of CTNNBL1 in the mouse germline results in mid-gestation embryonic lethality" (PMID 23343763)
- "We found normal levels of CSR in CTNNBL1-deficient cells, indicating that CTNNBL1 is dispensable for CSR." (PMID 20585033)

## Evidence gaps

- Only one patient has been reported.
- ClinGen classifies the gene–disease link as Limited.
- No quantitative immunoglobulin values were retrievable.
- The causal link between the CSR defect and the variant, and the mechanism of autoimmunity, are inferred rather than demonstrated.
- No mechanistic animal model of the human variant exists.

## Sources

- [Kuhny et al., J Clin Invest 2020 (PMID 32484799)](https://www.jci.org/articles/view/131297) · [PMC7410074](https://pmc.ncbi.nlm.nih.gov/articles/PMC7410074) · [PubMed](https://www.pubmed.gov/32484799/)
- [Chandra et al., Cell Cycle 2013 (PMID 23343763)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3610721)
- [Han et al., J Immunol 2010 (PMID 20585033)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2919239)
- [Disease Ontology DOID:0061069](https://disease-ontology.org/term/DOID:0061069) · [MGI OMIM:619846](https://www.informatics.jax.org/disease/OMIM:619846) · [KEGG H02526](https://www.kegg.jp/entry/H02526)
- [GenCC/ClinGen CTNNBL1 – AR CVID (Limited)](https://search.thegencc.org/submissions/GENCC_000102-HGNC_15879-MONDO_0015517-HP_0000007-GENCC_100004) · [genebe CTNNBL1](https://genebe.net/gene/hg38/CTNNBL1) · [ClinGen PAD curation 2025 (PMID 39826876)](https://www.nature.com/nature-index/article/10.1016/j.jaci.2025.01.005)
- [PanelApp Australia CTNNBL1](https://panelapp-aus.org/panels/222/gene/CTNNBL1/) · [NCBI GTR gene 56259](https://ncbi.nlm.nih.gov/gtr/genes/56259) · [Rutgers CMG listing](https://cmg.rutgers.edu/node/783) · [MalaCards](https://malacards.org/card/immunodeficiency_99_with_hypogammaglobulinemia_and_autoimmune_cytopenias)
- EBI OLS4 and HGNC REST, used for the ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 9 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1172/JCI131297` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.jaci.2025.01.005` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32484799` *(abstract only)*: "presented in early life with progressive hypogammaglobulinemia, AICs, and recurrent infections"
  - Text part not found as substring: 'presented in early life with progressive hypogammaglobulinemia, AICs, and recurrent infections' (note: only abstract available for PMID:32484799, full text may contain this excerpt)
- `PMID:32484799` *(abstract only)*: "The variant is very rare, with a minor allelic frequency of 7.97 × 10–6 and no homozygotes in the gnomAD database"
  - closest text in source: "We identified a CVID+AIC patient who displays a rare homozygous missense M466V mutation in β-catenin-like protein 1 (CTNNBL1)"
- `PMC:PMC2919239` *(abstract only)*: "Interaction between antibody-diversification enzyme AID and spliceosome-associated factor CTNNBL1"
  - closest text in source: "CTNNBL1 is one of the few identified AID-interacting factors and has been shown to affect AID-mediated mutation and gene conversion in chicken DT40 cells"
- `PMID:23343763` *(abstract only)*: "no consistent individual-gene splicing changes"
  - closest text in source: "The results indicate that, whereas other RNA splicing-associated factors have been connected to cell cycle progression, CTNNBL1 plays no essential role in cycling cells but does fulfill an evolutionarily conserved function in helping cells to undergo efficient exit from quiescence following activation."
- `PMID:32484799` *(abstract only)*: "AID nuclear detection was decreased by half in CTNNBL1 466V/V Ramos B cells"
  - closest text in source: "We found that the M466V mutation interfered with the association of CTNNBL1 with AID, resulting in decreased AID in the nuclei of patient EBV-transformed B cell lines and of CTNNBL1 466V/V Ramos B cells engineered to express only CTNNBL1 M466V using CRISPR/Cas9 technology"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 17 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000178` (1 mention) - the report calls it "blood: B cells, platelets"; UBERON calls it **blood**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619846` (8 mentions)
- `DOID:0061069` (7 mentions)
- `DOID:628` (1 mention)
- `DOID:0050737` (1 mention)