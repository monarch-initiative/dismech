---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T13:14:30.530200'
end_time: '2026-12-25T13:20:55.737293'
duration_seconds: 385.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder With Microcephaly, Seizures, and Neonatal
    Cholestasis
  mondo_id: MONDO:0859216
  category: Mendelian
  causal_genes: VPS50
  omim_id: OMIM:619685
  synonyms: VPS50-related disorder; NDMSCH; VPS50 deficiency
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
  web_search_requests: 3
  num_turns: 14
  total_cost_usd: 1.009738735
  session_id: 06e743fa-5dbe-47ae-8dc0-8a063576922d
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 115
  retrieval_calls: 114
  assistant_text_blocks: 3
citation_count: 7
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 11
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 56
  labels_matching: 56
  not_configured: 1
  not_configured_terms:
  - OMIM:619685
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder With Microcephaly, Seizures, and Neonatal Cholestasis
- **MONDO ID:** MONDO:0859216 (if available)
- **Causal gene(s):** VPS50
- **OMIM:** OMIM:619685
- **Synonyms:** VPS50-related disorder; NDMSCH; VPS50 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder With Microcephaly, Seizures, and Neonatal Cholestasis** covering all of the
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

Getting the abstracts and full-text details for the main VPS50 papers (patient reports, mouse and worm models) now.

I read the Schneeberger et al. 2021 article from the OUP HTML page, which gave verbatim Table 1, Table 2, and the Results patient narratives. The PDF did not work. Hecher 2024 is still abstract-only.

**Sources read**
- `https://academic.oup.com/brain/article-pdf/144/10/3036/41381546/awab206.pdf` redirected (302) to a publisher CDN copy (`watermark02.silverchair.com/awab206.pdf`). The tool returned raw PDF binary and I could not extract text from it, so I did not use it.
- `https://academic.oup.com/brain/article/144/10/3036/6287628` (HTML). I read it in two chunks, offsets 0 and 39933. Text through roughly character 79,866 was verbatim. Later parts came back as a model summary, which I flag below.

**Source reliability.** Table 1, Table 2, the Methods, and the Results narratives through the fibroblast VPS50 data were verbatim. The VPS52/VPS53 percentages and the transferrin receptor (TfR) internalization and recycling percentages were not in the verbatim text. Those numbers came only from an earlier model summary, so I have left them out or marked them as unverified.

## Patient 1 (Family 1)

- **Sex:** Male. Karyotype 46,XY.
- **Ancestry:** "a healthy non-consanguineous couple from southern India". Consanguinity: No.
- **Variant (NM_017667.4 / NP_060137.2):** c.1978-1G>T (intron 21 splice acceptor). Transcript effect r.1978_2058del, p.(Leu660_Leu686del). Fibroblast analysis showed exon 21 skipping, an in-frame 81 bp deletion.
- **Zygosity:** Homozygous. The parents are heterozygous. Sister's genotype unknown (no DNA).
- **Age at last exam:** 2 years. Alive.
- **OFC:** Not recorded at birth. 37 cm (−5.37 z) at 5 months. 37 cm (−10.35 z) at 2 years, with "no increase in OFC".
- **Seizures:** "Seizures suggestive of infantile spasms began at the age of 6 months." Treated with levetiracetam.
- **EEG (7 months, 8 h video):** "bilateral parieto-temporo-occipital and posterior dominant generalized epileptiform abnormalities". One event suggested focal left temporal onset.
- **MRI:** "MRI of the brain showed a hypoplastic corpus callosum" (age 5 months). Basal ganglia and thalami normal on the figure.
- **Liver:** Hepatomegaly and jaundice at 1 month. TBIL 8.7 mg/dl, DBIL 4.5 mg/dl, AST 174, ALT 204, ALP 1189 IU/l. "GGT activity was not determined. No aetiology was identified." Jaundice resolved by 5 months. No biopsy reported.
- **Hearing:** "inconsistent waveforms bilaterally at 85 dB and 105 dB", consistent with auditory pathway dysfunction.
- **Vision:** Severe myopia (−20 D right, −17 D left) with normal fundi.
- **Feeding:** Semisolids taken orally. No feeding tube reported.
- **Other:** Global developmental delay, no head control, absent speech, opisthotonic posturing, irritability, no social smile, squared nasal tip, tiny anterior fontanelle, slate-grey nevi. Perinatal: birth weight 2700 g (−2.1 z), Apgar 5/8/10.
- **Family history:** Older sister, "Older sister with seizures from age 7 days", corpus callosum agenesis, died at about 15 months.
- **Treatments:** Levetiracetam only. No ursodeoxycholic acid reported.
- **Functional:** Fibroblast VPS50 protein about 5% of control. The verbatim text says VPS50 was "at ∼5% and ∼8% respectively, contained almost no VPS50 protein". VPS50 mRNA similar to controls. VPS52 and VPS53 protein significantly reduced. The exact percentages for VPS52/VPS53 and the TfR data are unverified.

## Patient 2 (Family 2)

- **Sex:** Male.
- **Ancestry:** Central Europe. "healthy parents from the same region in Austria who were unaware of consanguinity". Consanguinity: not known.
- **Variant:** c.1823_1825delCAA, p.(Thr608del), exon 20 (NM_017667.4). The text calls it a 3-bp deletion c.1823_1825del.
- **Zygosity:** Homozygous. Parents and healthy brother heterozygous.
- **Age at last exam and death:** Last exam at 2 years 2 months. "He died at 32 months of age in a palliative care setting." Table 2 describes it as a sudden unexpected death.
- **OFC:** 33 cm (−1.87 z) at birth. 40.6 cm at 2 years 2 months, z-score −7.65 in Table 2 and −7.53 in the text (discrepancy).
- **Seizures:** Generalized tonic seizures from 25 months, "three to five daily". Described as "generalized tonic seizures marked by staring and conjugated eye deviation". No anti-seizure drug named.
- **EEG:** "EEG recordings were normal in the first year of life." Not repeated later, as the parents chose palliative care.
- **MRI:** Hypoplastic corpus callosum at 12 months, "without other anomalies". At 23 months, "supra- and infratentorial brain atrophy in addition to a hypoplastic corpus callosum".
- **Liver labs:**
  - Day 3: TBIL 13.6 mg/dl. Phototherapy for 24 h.
  - Discharged day 9.
  - At 5 weeks: TBIL 8.08 mg/dl, DBIL 6.49 mg/dl, AST 365, ALT 368, ALP 906, GGT 29 U/l (ref 8–178), bile acids 73.95 µmol/l (ref 0.28–6.50), mild proteinuria.
  - "no biochemical evidence for cholestasis originating in hepatobiliary disease". Sonography and hepatobiliary imaging normal.
  - Table 2 summarizes this as "Transient neonatal conjugated hyperbilirubinemia with normal serum GGT activity".
- **Liver biopsy (day 56):** "intralobular cholestasis, substantial lobular disarray with multinucleation and rosetting of hepatocytes". Scant fibrosis. Bile salt export pump, CEA/CD66 and GGT were "deficient along bile canaliculi and ... prominently displaced to basolateral surfaces". Electron microscopy showed disrupted canaliculi and thickened tight junctions.
- **Hearing:** Normal newborn screening. "alert to sounds".
- **Vision:** Convergent strabismus, bilateral maculopathy, visual impairment (−3 D bilaterally).
- **Feeding:** "Nasogastric tube feeding became necessary from the age of 6 months", then "percutaneous gastrostomy at 12 months of age".
- **Other:** Bilateral cryptorchidism. Multifocal twitching of hands and feet. Recurrent hyperthermia and dehydration crises (hypernatraemia, plasma sodium 164). Respiratory and cardiac decompensation. Mechanical ventilation for 3 days at 22 months for pulmonary oedema. Opisthotonos per Table 1.
- **Treatments:** Low-dose levomepromazine, "effectively abrogated episodes of irritability". Chloral hydrate for irritability and tachycardia. Phototherapy and ampicillin in the neonatal period. No ursodeoxycholic acid reported.
- **Functional:** Fibroblast VPS50 about 8% of control (verbatim, see above). VPS50 mRNA similar to controls. VPS52 and VPS53 protein significantly reduced. TfR total protein unchanged. Internalization normal. Recycling delayed: "relative intracellular TfR proportions were significantly increased in VPS50-deficient fibroblasts". The percentages for TfR internalization and recycling are unverified.

## Discrepancies to note
- Patient 2 OFC z-score: −7.53 in text, −7.65 in Table 2.
- Patient 2 variant: "c.1823_1825delCAA" in Table 2, "c.1823_1825del" in the text.
- Patient 1 exon skipped is exon 21 in Results and exon 22 in the Discussion, per the summary.

## Not obtained
- **Hecher et al. 2024:** Full text is not in Europe PMC (no PMCID). The DOI page is paywalled. I have only the abstract, which I reported in my first message. I have not attempted it since your message concerned Schneeberger.
- **Unverified numbers:** The VPS52/VPS53 percentages and TfR percentages above should be checked against the figures or Supplementary Figure 4 and 5 before use.

# Neurodevelopmental Disorder With Microcephaly, Seizures, and Neonatal Cholestasis (VPS50-related; MONDO:0859216, OMIM:619685)

**How the research was done:** The disease was researched by its identifiers: MONDO:0859216, OMIM:619685, and the causal gene **VPS50**, HGNC:25956 (VPS50). VPS50 is also called syndetin, and it is the EARP-specific subunit. Sources retrieved in this session:
- PubMed / E-utilities records and abstracts.
- The full text of Schneeberger et al. 2021 (OUP HTML: tables and patient narratives).
- NCBI MedGen.
- Genomics England PanelApp.
- EBI OLS4 lookups, for all ontology CURIEs below.

Several sources could not be read: OMIM (HTTP 403), Orphanet (bot challenge), the full text of Hecher 2024 (paywalled; abstract only), an ACMG "fourth reported case" abstract (404), and PanelApp Australia (403). gnomAD and ClinVar were not queried successfully. Where a section depends on these, it says so.

---

## 1. Disease Information

**Overview.** This is a very rare, autosomal recessive, early-onset neurodevelopmental disorder caused by biallelic loss-of-function variants in **VPS50**. VPS50 encodes the subunit unique to the EARP (endosome-associated recycling protein) tethering complex.

MedGen's definition, attributed to OMIM and Schneeberger 2021, includes:
- severely impaired global development from infancy;
- progressive microcephaly;
- neonatal cholestasis that resolves;
- later feeding difficulties, failure to thrive, hypotonia, seizures, hyperkinetic movements, irritability, and poor eye contact or vision;
- almost no motor or cognitive milestones reached;
- agenesis or hypoplasia of the corpus callosum on imaging;
- possible death in early childhood.

Source: [MedGen C5562052](https://www.ncbi.nlm.nih.gov/medgen/C5562052).

The founding paper is Schneeberger PE, …, Kutsche K, *Brain* 2021;144:3036–3049, "Biallelic variants in VPS50 cause a neurodevelopmental disorder with neonatal cholestasis" (PMID 34037727, DOI 10.1093/brain/awab206). Abstract: "Both patients had severe developmental delay, postnatal microcephaly, corpus callosum hypoplasia…". The authors proposed the umbrella term "GARP/EARP deficiency".

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859216 (neurodevelopmental disorder with microcephaly, seizures, and neonatal cholestasis) — per MedGen and PanelApp |
| OMIM phenotype | 619685. OMIM 616465 is linked as the gene-level entry for VPS50 (MedGen). |
| MedGen | C5562052 (UID 1794262) |
| NCBI Gene | 55610 (VPS50), cytoband 7q21.2–q21.3 |
| HGNC | HGNC:25956 (VPS50) |
| Orphanet | Not identified; the site was not reachable and MedGen lists no ORPHA code |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes found. Not retrieved. |

**Synonyms:** NEDMSC (the OMIM/MedGen abbreviation); VPS50-related disorder (Hecher 2024 title); VPS50 deficiency; GARP/EARP deficiency (proposed umbrella term, PMID 34037727). The template abbreviation "NDMSCH" did not appear in any retrieved source.

**Type of evidence:** Everything comes from individual published case reports: 3 unrelated families, plus 1 affected sib who was not genotyped. These are summarised in aggregated resources (OMIM, MedGen, PanelApp). There are no EHR or registry data.

---

## 2. Etiology

- **Cause:** Biallelic VPS50 variants, either homozygous or compound heterozygous in trans (PMID 34037727; PMID 38876772).
- **Mechanism class:** Loss of function. Fibroblast VPS50 protein was about 5% and about 8% of control while mRNA was normal (PMID 34037727). In the third patient the protein was absent (PMID 38876772; PanelApp).
- **Genetic risk factors:**
  - **Parental consanguinity or shared regional ancestry.** Patient 2's parents came "from the same region in Austria" and were "unaware of consanguinity". Patient 1's parents from southern India were non-consanguineous but the patient was homozygous (PMID 34037727 full text).
  - **Carrier parents.** Each pregnancy has a 25% recurrence risk, by standard AR inheritance.
- **Environmental risk, protective factors, gene–environment interactions:** None reported. No protective variants or modifier alleles have been described.
- **Possible related heterozygous association (not this disease):** A rare heterozygous missense variant, VPS50 p.Gly169Val, was found in neural tube defect patients. It delayed transferrin recycling in vitro, and vps50 knockdown in zebrafish produced body-axis defects (Shi et al., *Mol Cytogenet* 2019, PMID 30828385): "identified a rare missense heterozygous VPS50 mutation (p. Gly169Val) in NTDs". This is a different, unconfirmed association.

---

## 3. Phenotypes

The phenotypes below come from the 3 molecularly confirmed patients:
- **P1:** Indian male, homozygous c.1978-1G>T.
- **P2:** Austrian male, homozygous p.(Thr608del).
- **P3:** Vietnamese/German female, p.(Lys5*) in trans with a structural variant deleting VPS50.

Sources: PMID 34037727 Tables 1–2; PMID 38876772; PanelApp.

| Phenotype (type) | HPO | Frequency | Onset / course / details |
|---|---|---|---|
| Severe global developmental delay / ID (sign) | HP:0011344 (Severe global developmental delay) | 3/3 | From infancy, non-progressive in acquisition but profound. No head control and no speech in P1. |
| Poor head control | HP:0002421 (Poor head control) | P1 at least (MedGen HPO list) | Infancy |
| Postnatal/progressive microcephaly | HP:0005484 (Secondary microcephaly) | 3/3 | P1: OFC −5.37 SD at 5 mo, −10.35 SD at 2 y ("no increase in OFC"). P2: −1.87 SD at birth, −7.65 SD at 26 mo (−7.53 SD in the text). P3: progressive. |
| Corpus callosum hypoplasia | HP:0002079 (Hypoplasia of the corpus callosum) | 3/3 | On MRI. P1's untested affected sister had agenesis, HP:0001274 (Agenesis of corpus callosum). |
| Brain atrophy / cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | P2 | Supra- and infratentorial atrophy at 23 mo, so progressive |
| Seizures | HP:0001250 (Seizure) | 3/3 | P1: spasm-like seizures from 6 mo, EEG generalized and posterior-dominant epileptiform abnormalities. P2: generalized tonic seizures from 25 mo, 3–5 per day. P3: onset 12 mo. Affected sister: seizures from day 7. |
| Neonatal cholestasis, transient (lab/sign) | HP:0001406 (Intrahepatic cholestasis); HP:0002908 (Conjugated hyperbilirubinemia) | 3/3 | First weeks of life, resolving (P1 by 5 mo). Low or normal GGT: P2 GGT 29 U/l; P3 described as "low gamma-glutamyl transpeptidase cholestasis". |
| Elevated transaminases | HP:0031964 (Elevated circulating alanine aminotransferase concentration); HP:0031956 (Elevated circulating aspartate aminotransferase concentration) | 2/2 with data | P1: AST 174 / ALT 204 IU/l. P2: AST 365 / ALT 368. |
| Raised bile acids | HP:0030984 (Abnormal serum bile acid concentration) | P2 | 73.95 µmol/l (reference 0.28–6.50) |
| Hepatomegaly with jaundice; hyperbilirubinemia | HP:0002904 (Hyperbilirubinemia) | P1, P2 | P1 total bilirubin 8.7 mg/dl. P2 13.6 mg/dl on day 3. |
| Failure to thrive / feeding difficulties | HP:0001508 (Failure to thrive); HP:0011968 (Feeding difficulties) | 3/3 | Persistent. P2 needed an NG tube at 6 mo and a gastrostomy at 12 mo. |
| Irritability | HP:0000737 (Irritability) | 2/3 (P1, P2) | Chronic. Responded to levomepromazine in P2. |
| Opisthotonus | HP:0002179 (Opisthotonus) | P1, P2 | |
| Hyperkinetic movements / multifocal twitching | HP:0002487 (Hyperkinetic movements) | P2 | |
| Hypotonia | HP:0001290 (Generalized hypotonia) | P3 (MedGen definition also lists it) | |
| Hearing impairment | HP:0000407 (Sensorineural hearing impairment) | P3 severe. P1 had abnormal auditory brainstem responses (85–105 dB). | |
| Nystagmus | HP:0000639 (Nystagmus) | P3 (intermittent) | |
| High myopia | HP:0011003 (High myopia) | P1 (−20/−17 D) | |
| Esotropia / convergent strabismus, maculopathy | HP:0000565 (Esotropia) | P2 | |
| Reduced eye contact / visual impairment | HP:0000817 (Reduced eye contact) | Listed in the MedGen definition | |
| Cryptorchidism (bilateral) | HP:0000028 (Cryptorchidism) | P2 | |
| Mild proteinuria | HP:0000093 (Proteinuria) | P2 | |
| Early death | HP:0001522 (Death in infancy) — HPO synonym "Death in early childhood" | P2 died at 32 mo; P1's affected sister died at about 15 mo | P2's death was sudden and unexpected, in a palliative-care setting |

**Inheritance term:** HP:0000007 (Autosomal recessive inheritance).

**Quality of life:** No formal measures (EQ-5D, PedsQL) have been reported. Qualitatively the burden is profound: total dependence, no milestones, tube feeding, intractable irritability, and in P2 recurrent hyperthermia/dehydration crises with hypernatraemia (Na 164) and pulmonary oedema needing ventilation (PMID 34037727).

---

## 4. Genetic / Molecular Information

- **Gene:** VPS50, HGNC:25956 (VPS50), NCBI Gene 55610, 7q21.2–q21.3. Reference transcript NM_017667.4 / NP_060137.2 (PMID 34037727).
- **Related complex subunits:**
  - VPS51, HGNC:1172 (VPS51); VPS52, HGNC:10518 (VPS52); and VPS53, HGNC:25608 (VPS53) are shared between EARP and GARP.
  - VPS54, HGNC:18652 (VPS54) is the GARP-specific subunit.
  - Source: Gershlick et al. 2019, PMID 30624672; Schindler et al. 2015, PMID 25799061.

**Reported pathogenic variants**

| Variant (NM_017667.4) | Type | Zygosity / origin | Effect | Source |
|---|---|---|---|---|
| c.1978-1G>T; r.1978_2058del; p.(Leu660_Leu686del) | Canonical splice acceptor (intron 21); in-frame skipping of exon 21 (81 bp) | Homozygous, germline. Parents heterozygous. | VPS50 protein about 5% of control | PMID 34037727 |
| c.1823_1825del (delCAA); p.(Thr608del) | In-frame deletion (exon 20) | Homozygous, germline. Parents and healthy brother heterozygous. | VPS50 protein about 8% of control | PMID 34037727 |
| c.13A>T; p.(Lys5*) | Nonsense | Heterozygous, paternal | Null allele | PMID 38876772 |
| chr7:g.(88798914_88969132del; 88969133_93232032inv; 93232033_93659940del) (as written in PanelApp) | Complex structural variant: 4.3 Mb inversion flanked by deletions. The ~428 kb telomeric-breakpoint deletion "encompasses the entire VPS50 gene". | Maternal, in trans | Whole-gene deletion. VPS50 protein absent. | PMID 38876772; PanelApp |

- **Functional consequence:** Loss of function with destabilisation of the whole complex. VPS52 and VPS53 were reduced in P1/P2 fibroblasts. In P3, VPS53 was reduced and VPS52 was absent: "VPS53 and VPS52 protein levels were significantly reduced and absent, respectively" (PMID 38876772).
- **ACMG classification / ClinVar entries:** Not retrieved in this session.
- **Gene–disease validity:** Genomics England PanelApp (Cholestasis panel 544) rates VPS50 **Green**, with biallelic MOI and complete penetrance. The rating was promoted from Amber on 11 Dec 2026 on the basis of "3 unrelated individuals reported with biallelic VPS50 variants".
- **Population frequency:** gnomAD was not queried successfully; frequencies are not available here. All variants are germline. There are no somatic data.
- **Modifier genes, epigenetic data:** None reported.
- **Chromosomal abnormalities:** The complex inversion/deletion SV in P3 needed long-read genome sequencing to resolve (PMID 38876772). This shows that VPS50 alleles can be structural and missed by short-read sequencing.

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors have been reported. Not applicable for this monogenic disorder.

In P2, neonatal phototherapy and ampicillin were supportive treatments, not causal factors (PMID 34037727).

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic VPS50 loss-of-function variants** (splice, in-frame deletion, nonsense, whole-gene deletion) **lead to** severe reduction or absence of VPS50/syndetin protein, while mRNA stays normal for the splice and in-frame alleles. *Demonstrated in patient fibroblasts* (PMID 34037727; PMID 38876772).
2. **Loss of VPS50 results in** destabilisation of the EARP heterotetramer, with secondary reduction of VPS52 and VPS53. *Demonstrated* in patient fibroblasts (PMID 34037727; PMID 38876772). Whether GARP is also reduced through depletion of the shared subunits is *inferred*, not shown.
3. **Loss of EARP tethering at recycling endosomes leads to** impaired fusion of endosome-derived carriers. EARP normally binds syntaxin 6 and other cognate SNAREs. Schindler 2015: "EARP contains an uncharacterized protein, syndetin, in place of the Vps54 subunit of GARP" and "Depletion of syndetin or syntaxin 6 delays recycling of internalized transferrin to the cell surface." *Cell lines* (PMID 25799061).
4. **Impaired endocytic recycling results in** delayed return of cargo to the plasma membrane. Patient fibroblasts showed normal transferrin receptor internalization, but "recycling of the receptor to the plasma membrane was significantly delayed". *Demonstrated* (PMID 34037727).
5. The pathway then branches into a liver arm and a brain arm.

   **Liver branch**
   - 5a. In hepatocytes, defective recycling/polarised trafficking **leads to** mis-sorting of apical canalicular proteins. GGT, bile salt export pump and CEA/CD66 were "deficient along bile canaliculi and … prominently displaced to basolateral surfaces". Electron microscopy showed disrupted canaliculi and thickened tight junctions. *Demonstrated in the P2 liver biopsy* (PMID 34037727).
   - 5b. Canalicular dysfunction **results in** low-GGT intrahepatic cholestasis: conjugated hyperbilirubinemia, raised bile acids and transaminases, with giant-cell/rosetting change on biopsy.
   - 5c. The cholestasis resolves within months. The mechanism of this resolution is *unknown* (possibly maturation of compensatory pathways; speculative).

   **Brain branch**
   - 5d. In neurons, loss of VPS50 **leads to** defective acidification of synaptic and dense-core vesicles, through impaired recruitment/assembly of the V-ATPase V1 domain. VPS-50/mVPS50 "control vesicle acidification and hence synaptic function" (*C. elegans* and mouse, PMID 26948874). In mouse knockout neurons, vesicle number was normal but V1 was mislocalized (PMID 38926759).
   - 5e. Defective vesicle loading and neuropeptide processing **result in** impaired synaptic transmission and plasticity. Mosaic hippocampal knockout "altered synaptic transmission and plasticity" and caused cognitive impairment (*mouse*, PMID 38926759).
   - 5f. Together with presumed defects in endosomal recycling during neurodevelopment, this **leads to** postnatal microcephaly, corpus callosum hypoplasia, progressive atrophy, epilepsy and profound developmental delay. The link from the vesicular defect to the human brain malformation is *inferred*.

**Supporting analogy:** Biallelic VPS51 variants, which affect both GARP and EARP, cause an overlapping disorder: microcephaly, epilepsy, pontocerebellar abnormalities, cortical visual impairment and liver dysfunction (PMID 30624672). This supports a shared GARP/EARP-deficiency pathogenesis.

### Checklist detail

- **Pathways and processes:**
  - GO:0032456 (endocytic recycling)
  - GO:1990502 (dense core granule maturation)
  - GO:0097401 (synaptic vesicle lumen acidification)
  - GO:0007163 (establishment or maintenance of cell polarity)
- **Complex / cellular component:**
  - GO:1990745 (EARP complex)
  - GO:0055037 (recycling endosome)
  - For contrast: GO:0000938 (GARP complex)
- **Cell types:**
  - CL:0000182 (hepatocyte)
  - CL:0000540 (neuron)
  - CL:0010012 (cerebral cortex neuron), from the mouse model
  - CL:0000057 (fibroblast), the patient-derived assay cells
- **Protein dysfunction:** Loss of function and complex instability. There is no evidence of gain of function or dominant-negative effects; heterozygous parents are healthy.
- **Metabolic / biochemical:** Raised serum bile acids (CHEBI:3098 (bile acid)) and conjugated bilirubin (CHEBI:16990 (bilirubin IXalpha)). No primary metabolic enzyme defect.
- **Immune, epigenetic, omics, single-cell, CRISPR screens:** No data reported.

---

## 7. Anatomical Structures Affected

- **Primary organs:**
  - Brain, UBERON:0000955 (brain): corpus callosum UBERON:0002336 (corpus callosum), cerebral cortex UBERON:0000956 (cerebral cortex), cerebellum UBERON:0002037 (cerebellum).
  - Liver, UBERON:0002107 (liver), specifically the bile canaliculus UBERON:0001283 (bile canaliculus).
- **Secondary involvement:**
  - Auditory pathway (abnormal ABR in P1; sensorineural hearing loss in P3).
  - Eye (high myopia, maculopathy, strabismus, nystagmus).
  - Gastrointestinal / feeding.
  - Kidney (mild proteinuria).
  - Testis (cryptorchidism).
  - Thermoregulation and autonomic crises (P2).
- **Hippocampal formation:** UBERON:0002421 (hippocampal formation) is implicated in the mouse model only (PMID 38926759).
- **Subcellular:** Recycling endosome, synaptic and dense-core vesicles, and the hepatocyte apical (canalicular) membrane versus basolateral membrane.
- **Lateralization:** Bilateral and symmetric findings (corpus callosum hypoplasia, bilateral cryptorchidism, bilateral ABR abnormalities).

---

## 8. Temporal Development

- **Onset:** Neonatal. Cholestasis appears in the first weeks (P1 at 1 month; P2 hyperbilirubinemia on day 3 and cholestasis at 5 weeks). Developmental delay is evident in infancy. Microcephaly is postnatal: OFC was near-normal at birth in P2 and then fell steeply.
- **Seizure onset:** Ranges from day 7 (affected sister) to 6, 12 and 25 months.
- **Course:**
  - The liver disease is transient and self-limited; P1's jaundice resolved by 5 months.
  - The neurological disease is chronic and progressive in head growth and brain atrophy (P2 MRI at 12 vs 23 months), with minimal developmental gains.
  - The cholestasis resolves, but feeding problems and hypotonia persist (PanelApp summary of P3).
- **Critical periods:** Not defined. Infancy is the presumed window, given postnatal microcephaly.
- **Remission:** Only the hepatic component remits, spontaneously.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive. PanelApp: biallelic, complete penetrance.
- **Expressivity:** Fairly consistent core phenotype. Variable features include seizure age, hearing and eye findings, and survival.
- **Number of cases:** 3 published, genotyped patients from 3 families, plus 1 deceased, ungenotyped affected sister. A "fourth reported case" ACMG abstract was found by search but could not be read.
- **Prevalence / incidence:** Unknown (fewer than 1 per 1,000,000 implied by case count; no formal estimate).
- **Ancestries:** South Indian, Austrian (Central European), Vietnamese/German.
- **Founder effects, carrier frequency:** None known; not retrieved (gnomAD not accessed).
- **Consanguinity:** Possible remote consanguinity in P2.
- **Sex:** 2 male, 1 female (plus the affected sister).
- **Anticipation, germline mosaicism:** None reported.

---

## 10. Diagnostics

- **Laboratory:**
  - Conjugated/direct bilirubin.
  - AST/ALT, ALP.
  - Normal or low GGT despite cholestasis. This is a key clue that separates it from high-GGT biliary disease.
  - Serum bile acids.
  - Urinalysis (proteinuria).
- **Liver biopsy (P2):** Intralobular cholestasis, lobular disarray, multinucleated hepatocytes and rosetting. Immunohistochemistry showed BSEP, CEA/CD66 and GGT absent from canaliculi and displaced basolaterally (PMID 34037727). Hepatobiliary imaging and sonography were normal.
- **Imaging:** Brain MRI shows a hypoplastic corpus callosum, later with supra- and infratentorial atrophy.
- **Electrophysiology:** EEG with generalized and posterior-dominant epileptiform discharges in P1; normal in the first year in P2. ABR for hearing.
- **Functional / research assays:** In fibroblasts, western blotting for VPS50, VPS52 and VPS53, and transferrin receptor recycling assays. These are used to confirm pathogenicity of VUS (PMID 34037727; PMID 38876772).
- **Genetic testing:**
  - Exome or genome sequencing: NCIT:C101295 (Whole Exome Sequencing), NCIT:C101294 (Whole Genome Sequencing).
  - VPS50 is on PanelApp panels (cholestasis panel 544 is Green; it also appears on malformations of cortical development, genetic epilepsy and ID panels).
  - Long-read genome sequencing may be needed when only one allele is found. In P3 the second allele was a complex SV (PMID 38876772).
  - Chromosomal microarray may detect the whole-gene deletion component.
- **Differential diagnosis:**
  - VPS51-related GARP/EARP deficiency (PMID 30624672).
  - Other low-GGT cholestasis disorders (e.g., PFIC types, bile acid synthesis defects), which lack microcephaly and corpus callosum hypoplasia.
  - Other microcephaly–epilepsy syndromes.
  - This list comes from clinical reasoning; no retrieved source gives a formal differential.
- **Screening:** No newborn screening. Carrier and cascade testing is possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:**
  - P2 died at 32 months (sudden, unexpected, in palliative care).
  - P1's affected sister died at about 15 months.
  - P1 was alive at 2 years; P3 was alive at 18 months.
  - MedGen: death in early childhood can occur.
  - No survival statistics exist.
- **Morbidity:** Profound ID, no speech, no head control, tube dependence, refractory irritability, seizures, sensory impairment, autonomic and thermoregulatory crises, and respiratory/cardiac decompensation (P2).
- **Recovery potential:** The liver recovers spontaneously. There is no neurological recovery.
- **Prognostic factors / biomarkers:** None established.

---

## 12. Treatment

No disease-specific therapy exists. Management is supportive (PMID 34037727):
- **Anti-seizure medication:** NCIT:C264 (Anticonvulsant Agent). Levetiracetam was used in P1.
- **Irritability:** Low-dose levomepromazine "effectively abrogated episodes of irritability" (P2). Chloral hydrate was used for irritability and tachycardia.
- **Neonatal jaundice:** Phototherapy (P2).
- **Nutrition:** NG feeding, then gastrostomy, NCIT:C52006 (Gastrostomy).
- **Ursodeoxycholic acid:** NCIT:C1818 (Ursodiol); CHEBI:9907 (ursodeoxycholic acid). Not reported as used in the retrieved text. It is a plausible supportive option for cholestasis, but there is no evidence for it in this disease.
- **Rehabilitation:** Physical, occupational and feeding therapy, NCIT:C15302 (Physical Therapy). This is a general recommendation; no disease-specific outcome data exist.
- **Palliative care:** Was chosen for P2.
- **Not reported:** Gene, cell or RNA therapies, clinical trials (no NCT IDs found), pharmacogenomics, or treatment response rates.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling (NCIT:C15240 (Genetic Counseling)) for carrier couples, with a 25% recurrence risk. Prenatal or preimplantation testing is possible for known familial variants.
- **Cascade carrier testing:** Of relatives.
- **Secondary prevention:** Early exome or genome sequencing in an infant with low-GGT neonatal cholestasis plus falling OFC.
- **Tertiary prevention:**
  - Nutrition and gastrostomy, to address failure to thrive.
  - Seizure control.
  - Hearing and vision surveillance.
  - Monitoring of fluid, sodium and temperature, given P2's hypernatraemic and hyperthermic crises.
- **Vaccines, public health and environmental measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring animal disease:** None reported, and no OMIA entry was found.
- **Dog (NCBITaxon:9615 (Canis lupus familiaris)):** VPS50 came up as a candidate gene in a pilot WGS study of myxomatous mitral valve disease in Maltese dogs (PMID 43094028). This is unrelated to the human phenotype, and its strength was not assessed.
- **Conservation:**
  - VPS50 is conserved from *C. elegans* (VPS-50) to mouse (mVPS50) (PMID 26948874).
  - Zebrafish vps50 is expressed throughout the early embryo, especially the head (PMID 30828385).
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

| Model | Taxon | Type | Main findings | Relevance |
|---|---|---|---|---|
| *vps-50* mutant worm | NCBITaxon:6239 (Caenorhabditis elegans) | Genetic loss of function | VPS-50 is "required for animals to assume the well-fed behavioral state". It controls dense-core vesicle maturation and acidification, likely through V-ATPase assembly. (Paquin…Horvitz, *Curr Biol* 2016, PMID 26948874) | Neuronal vesicle mechanism. No liver or brain malformation phenotype. |
| CRISPR/Cas9 Vps50 knockout: cultured cortical neurons and mosaic hippocampal knockout in vivo | NCBITaxon:10090 (Mus musculus) | Somatic CRISPR knockout | V-ATPase V1 mislocalized, impaired synaptic activity, altered transmission and plasticity, "robust cognitive impairments" (Ahumada-Marchant…Bustos, *BMC Biol* 2024, PMID 38926759; preprint PMID 37461727) | Recapitulates the cognitive/synaptic dysfunction. Does not model microcephaly, corpus callosum hypoplasia or cholestasis, since it is not a germline knockout. |
| vps50 morpholino knockdown | NCBITaxon:7955 (Danio rerio) | Knockdown | Abnormal body-axis phenotypes; the p.Gly169Val mutant behaved as loss of function in rescue experiments (PMID 30828385) | Developmental requirement. Modelled the NTD association, not NEDMSC. |
| Patient fibroblasts | NCBITaxon:9606 (Homo sapiens) | Primary cells | Reduced VPS50, VPS52 and VPS53; delayed transferrin receptor recycling (PMID 34037727; PMID 38876772) | Functional variant validation |
| Cell lines (EARP biology) | Human | In vitro depletion | Syndetin or syntaxin 6 depletion delays transferrin recycling (PMID 25799061) | Defines the mechanism |

**Gaps in the models:** No germline constitutive or liver-specific Vps50 knockout mouse was found in the retrieved literature, and MGI/IMPC were not queried. That leaves the hepatic polarity defect and the microcephaly without an animal model.

---

## Key References (all retrieved this session)

- PMID 34037727: Schneeberger et al., *Brain* 2021. Founding report, 2 patients. https://academic.oup.com/brain/article/144/10/3036/6287628
- PMID 38876772: Hecher et al., *J Med Genet* 2024. Third patient, complex SV in trans with a nonsense variant. DOI 10.1136/jmg-2024-109983
- PMID 25799061: Schindler et al., *Nat Cell Biol* 2015. Discovery of the EARP complex.
- PMID 30624672: Gershlick et al., *Hum Mol Genet* 2019. VPS51 GARP/EARP disorder.
- PMID 26948874: Paquin et al., *Curr Biol* 2016. *C. elegans* and mouse VPS-50.
- PMID 38926759: Ahumada-Marchant et al., *BMC Biol* 2024. Mouse knockout.
- PMID 30828385: Shi et al., *Mol Cytogenet* 2019. VPS50 and neural tube defects; zebrafish.
- [MedGen C5562052](https://www.ncbi.nlm.nih.gov/medgen/C5562052)
- [Genomics England PanelApp – VPS50 (Cholestasis panel)](https://panelapp.genomicsengland.co.uk/panels/544/gene/VPS50/)
- [PanelApp Australia – VPS50](https://panelapp-aus.org/panels/202/gene/VPS50/) — could not be read (HTTP 403)
- [ACMG abstract, "VPS50-Related Neurodevelopmental Disorder: Insights from the Fourth Reported Case"](https://www.acmgmeeting.net/conference-program/emvps50-em-related-neurodevelopmental-disorder-insights-fourth-reported-casebr-br) — page returned 404; only the search snippet was seen

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 56 |
| Terms named correctly | 56 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619685` (2 mentions)

62 of 68 terms resolved to a current term; the rest could not be looked up either way.