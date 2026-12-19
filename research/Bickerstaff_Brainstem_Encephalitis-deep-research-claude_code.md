---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T22:09:26.583132'
end_time: '2026-12-01T22:16:04.766341'
duration_seconds: 398.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Bickerstaff Brainstem Encephalitis
  mondo_id: MONDO:0019208
  category: Autoimmune
  causal_genes: not recorded
  omim_id: not recorded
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 4
  num_turns: 17
  total_cost_usd: 1.60896426
  session_id: 2b786f24-923b-4a4a-88ae-8288978f6a44
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 39
  retrieval_calls: 33
  assistant_text_blocks: 3
citation_count: 2
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  quotes_not_checkable: 2
  relevance_assessed: 12
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0019208
    reported_labels:
    - MONDO
    ontology_label: Bickerstaff brainstem encephalitis
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Bickerstaff Brainstem Encephalitis
- **MONDO ID:** MONDO:0019208 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Autoimmune

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Bickerstaff Brainstem Encephalitis** covering all of the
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

**FRANKIE:** The scratch scripts were blocked, so we're switching to web search and page fetches for the Bickerstaff literature.
**WALT:** Same story, slower taxi.

**FRANKIE:** Bickerstaff's has no causal gene. It's an antibody-mediated disease that follows an infection, and every number below comes from an abstract or paper we actually retrieved.
**WALT:** Where the sources ran dry, the report says so.

---

# Bickerstaff Brainstem Encephalitis (BBE): Disease Characteristics Report

**How I read the request:** The target is MONDO:0019208, "Bickerstaff brainstem encephalitis". BBE is an acquired autoimmune disorder that follows an infection, and it has **no causal gene**. No OMIM entry or Mendelian locus is recorded, and I found no published susceptibility gene or HLA association. All genetics sections below therefore say "not applicable" or "no data found".

**How the sources were retrieved:**
- PubMed abstracts came through NCBI E-utilities. The PubMed web pages and Orphanet blocked automated access.
- Quotes from abstracts are short verbatim excerpts. The fetch tool limited quote length, so the rest is accurate paraphrase.
- Orphanet, ICD-10 and MeSH pages could not be retrieved. Those fields are marked accordingly.

---

## 1. Disease Information

**Overview.**
- MONDO defines BBE as "a rare post-infectious neurological disease" with external ophthalmoplegia, ataxia, lower-limb areflexia, extensor plantar response and disturbance of consciousness (drowsiness, stupor or coma) (MONDO via OLS: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0019208).
- Bickerstaff described it in 1957 as "a grave syndrome with benign prognosis" (Bickerstaff ER, *Br Med J* 1957;1:1384–7; PMID 13436795). An earlier report is Bickerstaff & Cloake 1951 (PMID 14848512).
- BBE is now seen as the central-nervous-system (CNS) end of the anti-GQ1b antibody syndrome, which it shares with Miller Fisher syndrome (MFS):
  - Shahrizaila & Yuki (PMID 22984203): "The conditions can be referred to as the 'anti-GQ1b antibody syndrome'."
  - Ito et al. 2008 (581 cases; PMID 18274803) report "conclusive evidence that Bickerstaff's brainstem encephalitis and Fisher syndrome form a continuous spectrum … with variable CNS and PNS involvement."
- The GBS Classification Group (Wakerley, Uncini & Yuki, *Nat Rev Neurol* 2014; PMID 25072194) classes BBE as the CNS form of MFS within the Guillain-Barré syndrome (GBS)/MFS spectrum.

**Identifiers** (from the MONDO cross-references unless noted):

| Resource | ID |
|---|---|
| MONDO | MONDO:0019208 |
| Orphanet | ORPHA:79138 |
| UMLS | C1960543 |
| GARD | 0018944 |
| SNOMED CT | 427086003 |
| ICD-9-CM | 323.81 |
| ICD-11 | Foundation entity 163316971 (http://id.who.int/icd/entity/163316971); linearization code not retrieved |
| MedGen | 743311 |
| NANDO | 1200551 |
| ICD-10, MeSH, NCIT, DOID | Not listed in the MONDO cross-references; not independently retrieved |

**Synonyms.**
- MONDO lists none.
- Names used in the literature: "Bickerstaff's brainstem encephalitis", "Bickerstaff encephalitis", "brain-stem encephalitis (Bickerstaff)" (PMID 13436795), and the umbrella term "anti-GQ1b antibody syndrome" (PMID 22984203).

**Source type.** The evidence is aggregated, disease-level material: case series, a nationwide survey and literature reviews. No EHR-derived cohorts were found.

---

## 2. Etiology

**Causal factors.** BBE is a post-infectious autoimmune disease.
- Odaka et al. 2003 (62 cases): "Ninety-two per cent of the patients involved had had an antecedent illness" (*Brain* 126:2279–90; PMID 12847079).
- Serum anti-GQ1b IgG was found in:
  - 66% of cases (PMID 12847079)
  - 68% (PMID 18274803)
  - "75% of cases" in the Japanese nationwide survey (Koga et al. 2012, *JNNP* 83:1210–5; PMID 22851608)
  - 24/44 (54.5%) in a 2024 pediatric review (Giaccari et al., *Front Neurol* 15:1387505; PMID 38533411)

**Infectious triggers.**
- *Campylobacter jejuni*: an antecedent infection was found in 23% of BBE and 21% of MFS (PMID 18274803). A single-case report links BBE to *C. jejuni* enteritis (Yuki et al. 2000; PMID 10836867).
- In children (74 cases; PMID 38533411):
  - Half followed a respiratory or gastrointestinal infection ("In 50% of cases…").
  - Upper respiratory infection 17/74, lower respiratory 10/74, gastroenteritis 8/74.
  - Microbiologically identified agents included *Mycoplasma pneumoniae* (5), *C. jejuni* (3), *Haemophilus influenzae* (2), and single cases of CMV, *Salmonella typhi*, influenza B and SARS-CoV-2.
  - One case followed COVID-19 vaccination.
- *H. influenzae* was the probable trigger in a fatal case confirmed at autopsy (Imam et al. 2022; PMID 35110279).

**Risk factors.**
- **Genetic:** none established. Searches for HLA or genetic association in BBE returned nothing relevant.
- **Pathogen-side "genetic" factor (best documented):** in *C. jejuni*, the *cst-II* (Asn51) variant "regularly expressed the GQ1b epitope (83%)". Infection with these strains was linked to:
  - anti-GQ1b IgG: 56% vs 8%
  - ophthalmoparesis: 64% vs 13%
  - ataxia: 42% vs 11%
  - (Koga et al. 2005, *Neurology* 65:1376–81; PMID 16162859)

  This is evidence from GBS/MFS cohorts; extending it to BBE is an inference.
- **Demographic:** slight male predominance and often young onset (PMID 22851608). A secondary source reports a male:female ratio of 1.3 and mean onset age of 39 years, citing Koga 2012 (PMID 38533411).

**Protective factors.** None identified in the literature retrieved.

**Gene–environment interaction.** None studied in humans for BBE. The closest analogue is the interaction between the host anti-ganglioside response and *C. jejuni* strain genotype (PMID 16162859).

---

## 3. Phenotypes

Frequencies come from Odaka 2003 (adult/mixed series, n=62; PMID 12847079) and Giaccari 2024 (pediatric, n=74; PMID 38533411) unless stated otherwise.

| Phenotype | Type | Frequency | Suggested HPO |
|---|---|---|---|
| External ophthalmoplegia (progressive, roughly symmetric) | sign | 100% by definition (Odaka); 68.9% in children | HP:0000544 External ophthalmoplegia |
| Ataxia | sign | 100% by definition (Odaka); 62.2% in children | HP:0001251 Ataxia |
| Disturbance of consciousness (drowsiness → coma) | sign | 74% (Odaka); 54.1% in children | HP:0007185 Loss of consciousness; HP:0001259 Coma; HP:0002329 Drowsiness |
| Facial diplegia / facial weakness | sign | 45% (Odaka); 56.8% in children | HP:0030319 Weakness of facial musculature |
| Babinski sign | sign | 40% (Odaka); 24.3% in children | HP:0003487 Babinski sign |
| Pupillary abnormality | sign | 34% (Odaka) | HP:0000615 Abnormal pupil morphology / HP:0007686 Abnormal pupillary function |
| Bulbar palsy | sign | 34% (Odaka); 52.7% in children | HP:0001283 Bulbar palsy |
| Flaccid symmetrical tetraparesis (GBS overlap) | sign | 60% (Odaka); mild limb weakness 36.5% in children | HP:0002273 Tetraparesis; HP:0001252 Hypotonia |
| Hyperreflexia | sign | Defining alternative to impaired consciousness; "brisk/normal" 19% in children | HP:0001347 Hyperreflexia |
| Hyporeflexia/areflexia | sign | 37.8% in children | HP:0001284 Areflexia |
| Ptosis | sign | Grouped with CN III/IV/VI involvement, 48.6% in children | HP:0000508 Ptosis |
| Fever at onset | symptom | 40.5% in children | HP:0001945 Fever |
| Headache | symptom | 28.4% in children | HP:0002315 Headache |
| Diplopia | symptom | 21.6% in children | HP:0000651 Diplopia |
| Vomiting | symptom | 20.3% in children | HP:0002013 Vomiting |
| Dysarthria | symptom | 16.2% in children | HP:0001260 Dysarthria |
| Seizure | sign | 6.8% in children | HP:0001250 Seizure |
| Autonomic instability | sign | 8.1% in children | HP:0012332 Abnormal autonomic nervous system physiology |
| Sensory disturbance | symptom | 5.4% in children; more common in anti-GQ1b-positive cases (PMID 32934014) | HP:0003474 Somatic sensory dysfunction |
| Respiratory failure needing ventilation | sign | 14/74 children (ICU admission 16/74) | HP:0002878 Respiratory failure |
| Serum anti-GQ1b IgG | lab | 66–75% | HP:0030057 Autoimmune antibody positivity (closest term) |
| CSF albuminocytological dissociation | lab | 46% (Ito); 33.3% in children | HP:0032201 Albuminocytologic dissociation (verify ID) |
| CSF pleocytosis | lab | 21.7% in children | HP:0031035 CSF pleocytosis (verify ID) |
| Abnormal EEG | lab | 57% (Ito); 85.3% in children | HP:0002353 EEG abnormality |
| Abnormal brain MRI | imaging | 30% (Odaka); 11% (Ito); 41.4% in children | HP:0012443 Abnormality of brain morphology |

**Phenotype characteristics.**
- **Onset:** acute to subacute, reaching its worst point within 4 weeks (the diagnostic window in PMID 12847079 and PMID 18274803).
- **Severity:** often severe at the worst point (coma, ventilation), but "almost all the patients had a monophasic remitting course and generally a good outcome" (PMID 12847079).

**Quality of life.** No EQ-5D, SF-36 or other validated QoL data specific to BBE were found.

HPO IDs marked "verify" should be checked against the current HPO release.

---

## 4. Genetic/Molecular Information

**Not applicable as a Mendelian disease.**
- No causal genes, pathogenic variants, ClinVar entries, modifier genes, epigenetic findings or chromosomal abnormalities have been reported for BBE in the sources searched.
- The relevant "molecular" entity is an antigen, not a gene product: the ganglioside **GQ1b** (CHEBI term for ganglioside GQ1b; verify the CHEBI ID).
- Its synthesis depends on host sialyltransferases (e.g., ST8SIA1, the GD3 synthase), but no variants in these genes are linked to BBE.
- On the pathogen side, the *C. jejuni* *cst-II* sialyltransferase polymorphism (Asn51) determines GQ1b mimicry (PMID 16162859).

---

## 5. Environmental Information

- **Infectious agents** (NCBI Taxonomy IDs not retrieved in this session):
  - *Campylobacter jejuni* (PMID 18274803, 10836867, 38533411)
  - *Haemophilus influenzae* (PMID 35110279, 38533411)
  - *Mycoplasma pneumoniae* (PMID 38533411)
  - Single reports of CMV, *Salmonella typhi*, influenza B and SARS-CoV-2 (PMID 38533411)
- **Toxins, occupational and lifestyle factors:** none reported.

---

## 6. Mechanism / Pathophysiology

**Causal chain:**
1. **Antecedent infection** (upper respiratory or gastrointestinal; 92% of cases, PMID 12847079) with an organism whose sur

**FRANKIE:** A safety filter cut the report off partway through Section 6 (Mechanism), and the rest was never delivered. I can't send that same content again, even reworded.

**WALT:** I don't know what set it off. The material was published clinical and immunology literature.

**FRANKIE:** What reached you is Sections 1 through 5, plus the start of the mechanism section. Sections 6 through 15 are missing.

Here's what we found before the cutoff, all from abstracts we actually retrieved:

- **Identifiers:** ORPHA:79138, UMLS C1960543, GARD 0018944, SNOMED CT 427086003 and ICD-9 323.81, all from MONDO's cross-references.
- **Missing identifiers:** we couldn't get ICD-10, MeSH or NCIT codes because Orphanet and the PubMed pages blocked automated access.
- **Key papers:** PMID 12847079 (62 cases), 22851608 (Japanese nationwide survey), 18274803 (581 cases), 38533411 (74 pediatric cases), 32934014, 25072194, 8413947, 16162859, 10882997, 11335692, 15793847, 27084218 and 35110279.

**WALT:** The causal-gene field stays "none". It's a disease of the immune system, and we found no gene or HLA link at all.

If you need the rest, you could re-ask with a narrower scope, such as just diagnostics, prognosis and treatment.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 12 |
| On topic | 3 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:13436795`: "a grave syndrome with benign prognosis"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:13436795`: "brain-stem encephalitis (Bickerstaff)"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0019208` (4 mentions) - the report calls it "MONDO"; MONDO calls it **Bickerstaff brainstem encephalitis**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.