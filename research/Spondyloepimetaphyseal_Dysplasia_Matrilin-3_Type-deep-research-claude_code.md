---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T20:15:56.407139'
end_time: '2026-12-22T20:25:03.248140'
duration_seconds: 546.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spondyloepimetaphyseal Dysplasia, Matrilin-3 Type
  mondo_id: MONDO:0012108
  category: Mendelian
  causal_genes: MATN3
  omim_id: OMIM:608728
  synonyms: SEMD, MATN3-related; SEMD, matrilin-3 type; spondyloepimetaphyseal dysplasia,
    Borochowitz-Cormier-Daire type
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
  web_search_requests: 7
  num_turns: 31
  total_cost_usd: 1.9288677699999994
  session_id: e892106e-9e5f-4e43-a189-30570dc1fff7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 208
  retrieval_calls: 206
  assistant_text_blocks: 4
citation_count: 12
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 82
  verified: 79
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 74
  labels_matching: 74
  not_configured: 2
  not_configured_terms:
  - OMIM:608728
  - MGI:1328350
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spondyloepimetaphyseal Dysplasia, Matrilin-3 Type
- **MONDO ID:** MONDO:0012108 (if available)
- **Causal gene(s):** MATN3
- **OMIM:** OMIM:608728
- **Synonyms:** SEMD, MATN3-related; SEMD, matrilin-3 type; spondyloepimetaphyseal dysplasia, Borochowitz-Cormier-Daire type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spondyloepimetaphyseal Dysplasia, Matrilin-3 Type** covering all of the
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

I could not produce a complete, verified list. PubMed's web page reports 247 results, but I could read only about 80 hits verbatim, and the eutils count is 1,057. The rest of what I list comes from model-written summaries of truncated pages.

**Count discrepancy**
- PubMed web (`?term=MATN3 OR "matrilin-3"&size=200`): the page shows "247 results" and "Page 1 of 2". The second fetch (`size=100&page=2`) shows "Page 2 of 3".
- eutils esearch: `<Count>1057</Count>`, with 200 IDs returned. The eutils response has no titles, authors, or years, so it needs an efetch call to get those fields. I did not run one because you did not ask for it.
- I did not find out why the two counts differ.

**Coverage**
- Verbatim, with PMID, first author, journal and year: web items 1–40, 41 (partial, PMID 41004439), 101–138, and 139 (30307059).
- Not verbatim: web items 41–100 and 140–186 come from the model-extracted summaries. The first summary also says "128 results" and "no count visible", which contradicts the verbatim "247 results", so treat its figures as unreliable.
- Not retrieved at all: web items 187–247.
- The web item numbers are not consistent between the two fetches. The same PMIDs appear under different ranks, so use PMIDs as the stable identifiers.
- Titles are not reproduced, because the source is a non-preapproved page. The topic column is my paraphrase. Look up full titles by PMID.

**Verbatim hits (web page 1, items 1–41)**

| # | PMID | First author | Journal | Year | Topic (paraphrased) |
|---|---|---|---|---|---|
| 1 | 40658013 | Nicolae R | Curr Opin Pediatr | 2025 | Review, short-stature genetics |
| 2 | 9799608 | Belluoccio D | Genomics | 1998 | Cloning of human MATN3 |
| 3 | 20301302 | Briggs MD | GeneReviews | 2003 (upd. 2024) | Autosomal dominant MED |
| 4 | 38520693 | Zhou X | Cell Rep | 2024 | Stroke neuroprotection |
| 5 | 27104523 | Muttigi MS | Int J Mol Sci | 2016 | Review, cartilage and OA |
| 6 | 25667404 | Anthony S | J Am Acad Orthop Surg | 2015 | Review, MED |
| 7 | 16287128 | Cotterill SL | Hum Mutat | 2005 | MED mutations, misfolding |
| 8 | 39353384 | Zhu W | Int Immunopharmacol | 2024 | Stomach adenocarcinoma |
| 9 | 18205203 | Fresquet M | Hum Mutat | 2008 | Exon 2 mutations |
| 10 | 17502381 | Nicolae C | J Biol Chem | 2007 | Collagen fibrils, knockout mice |
| 11 | 25331953 | Yang X | J Biol Chem | 2014 | Chondrocyte hypertrophy, BMP-2 |
| 12 | 32495856 | Lu XD | Eur Rev Med Pharmacol Sci | 2020 | Nucleus pulposus |
| 13 | 33255398 | Muttigi MS | Int J Mol Sci | 2020 | MSC spheroids, hypertrophy |
| 14 | 38230623 | Chen H | J Neuropathol Exp Neurol | 2024 | Hemorrhagic transformation, stroke |
| 15 | 18759284 | Vincourt JB | Arthritis Rheum | 2008 | Expression in OA cartilage |
| 16 | 17242023 | Pullig O | Ann Rheum Dis | 2007 | pT303M variant, CMC1 OA |
| 17 | 22521401 | Vincourt JB | Matrix Biol | 2012 | ECM integration |
| 18 | 23523902 | Klatt AR | Osteoarthritis Cartilage | 2013 | VWA1 domain, IL-6 |
| 19 | 38193601 | Huang Y | FASEB J | 2024 | Gastric cancer, CAFs |
| 20 | 42468716 | Fan C | Cell Signal | 2026 | Disc degeneration, USP5 |
| 21 | 11950247 | Pullig O | Osteoarthritis Cartilage | 2002 | Protein in OA cartilage |
| 22 | 9651330 | Wu JJ | J Biol Chem | 1998 | Oligomers with matrilin-1 |
| 23 | 29343680 | Wu PL | Med Sci Monit | 2018 | Gastric adenocarcinoma prognosis |
| 24 | 22967398 | Jayasuriya CT | Arthritis Res Ther | 2012 | IL-1Ra induction |
| 25 | 31724101 | Shyamasundar LG | Indian J Pediatr | 2020 | SEMD case |
| 26 | 32470407 | Yasin S | Eur J Med Genet | 2020 | SEMD, homozygous variant |
| 27 | 39474586 | Maheshwari A | Newborn (Clarksville) | 2024 | Appears unrelated (milk fat globules) |
| 28 | 39301785 | Li J | Hum Mol Genet | 2024 | Gastric cancer EMT, ASPN |
| 29 | 28556569 | Muttigi MS | J Tissue Eng Regen Med | 2018 | Cartilage regeneration, rat |
| 30 | 19840795 | Klatt AR | FEBS Lett | 2009 | OA gene activation |
| 31 | 34532095 | Li D | J Gastrointest Oncol | 2021 | Gastric carcinoma |
| 32 | 25196597 | Jayasuriya CT | Int J Mol Sci | 2014 | Chondrodysplasia mutations |
| 33 | 16877353 | van der Weyden L | Am J Pathol | 2006 | Functional knockout, mice |
| 34 | 10656920 | Wagener R | Mamm Genome | 2000 | Mouse gene structure |
| 35 | 33227438 | Seifer P | Osteoarthritis Cartilage | 2021 | T298M knock-in mouse |
| 36 | 40744012 | Wang H | Mol Ther | 2025 | Retraction notice (for 28139355) |
| 37 | 14749384 | Ko Y | Mol Cell Biol | 2004 | Dispensable for skeletal growth |
| 38 | 41155349 | Dennis EP | Int J Mol Sci | 2025 | Review, ECM disorders |
| 39 | 34900024 | Wang P | Dis Markers | 2021 | Gastric cancer biomarker |
| 40 | 27533128 | Yilmaz AD | Genet Test Mol Biomarkers | 2016 | TMJ internal derangement |
| 41 | 41004439 | Zhao B | PLoS One | 2025 | Alpha-pinene and MATN3 (first author partly visible) |

**Verbatim hits (web page 2, items 101–139)**

| # | PMID | First author | Journal | Year | Topic (paraphrased) |
|---|---|---|---|---|---|
| 101 | 11479597 | Chapman KL | Nat Genet | 2001 | MED, VWA-region mutations |
| 102 | 32025536 | Das L | Bone Rep | 2020 | SEMD, homozygous T120M |
| 103 | 31260448 | Piróg KA | PLoS Genet | 2019 | XBP1, mutant aggregation |
| 104 | 42797444 | Haroutunian G | Pharmaceuticals (Basel) | 2026 | Breast cancer; matched by term only |
| 105 | 25766405 | Etich J | Matrix Biol | 2015 | miR-26a, cartilage ECM |
| 106 | 15588228 | Ko YP | Biochem J | 2005 | Zebrafish matrilins |
| 107 | 11968079 | Briggs MD | Hum Mutat | 2002 | Review, PSACH and MED |
| 108 | 10830110 | Paulsson M | Biochem Soc Trans | 1999 | Review, matrilins |
| 109 | 19531486 | Ehlen HW | J Biol Chem | 2009 | Proteolytic processing |
| 110 | 17517694 | Leighton MP | Hum Mol Genet | 2007 | Murine MED model |
| 111 | 20729554 | Fresquet M | J Biol Chem | 2010 | Matrilin-1 A-domain |
| 112 | 15503005 | Lachman RS | Pediatr Radiol | 2005 | MED overview |
| 113 | 11891674 | Unger S | Am J Med Genet | 2001 | PSACH and MED review |
| 114 | 30080953 | Pettersson M | Hum Mutat | 2018 | IFT81/MATN3 duplications |
| 115 | 25824717 | Briggs MD | Int J Mol Med | 2015 | Review, mouse models |
| 116 | 15121775 | Borochowitz ZU | J Med Genet | 2004 | SEMD, homozygote |
| 117 | 18518980 | Zhang Y | J Orthop Surg Res | 2008 | vWF A-domain |
| 118 | 39850478 | Tailor K | Front Endocrinol (Lausanne) | 2025 | IGF-1 fusion proteins |
| 119 | 38322121 | Oh JH | Int J Biol Sci | 2024 | HOXB2, TNBC |
| 120 | 20428984 | Nundlall S | Cell Stress Chaperones | 2010 | UPR in mouse MED model |
| 121 | 34653508 | Ahn J | Mol Cell Endocrinol | 2022 | Short stature, sequencing |
| 122 | 12736871 | Stefánsson SE | Am J Hum Genet | 2003 | Hand OA genome scan |
| 123 | 30001809 | Ruthard J | Biochem Biophys Res Commun | 2018 | Autoantibodies in OA |
| 124 | 37019085 | Toni L | Horm Res Paediatr | 2024 | SGA short stature genetics |
| 125 | 25518444 | Shahzad M | Avian Dis | 2014 | Chicken tibial dyschondroplasia |
| 126 | 30718100 | Zhang C | Pathol Res Pract | 2019 | Gastric cancer methylation |
| 127 | 15694129 | Hecht JT | Matrix Biol | 2005 | COMP mutations |
| 128 | 36944795 | Li M | Mol Cell Biochem | 2023 | Gastric adenocarcinoma transcriptome |
| 129 | 37809716 | Zhao Z | Heliyon | 2023 | Gastric cancer CAFs |
| 130 | 24312420 | Piróg KA | PLoS One | 2013 | Myopathy, mouse models |
| 131 | 15910695 | Loughlin J | Expert Rev Mol Med | 2005 | Review, OA genetics |
| 132 | 39270498 | Verschoor CP | Oral Oncol | 2024 | Head and neck cancer survival |
| 133 | 28139355 | Wang H | Mol Ther | 2017 | Retracted (see 40744012) |
| 134 | 38800255 | Kitamura T | Cureus | 2024 | MED case |
| 135 | 25782164 | Bleuel J | J Biomech Eng | 2015 | Cyclic strain |
| 136 | 21965141 | Kim OH | Am J Med Genet A | 2011 | MED genotypes, ethnic differences |
| 137 | 16396979 | Min JL | Ann Rheum Dis | 2006 | Polymorphisms, disc and hand OA |
| 138 | 23956175 | Hartley CL | Hum Mol Genet | 2013 | ER stress, V194D |
| 139 | 30307059 | Hosseininia S | J Orthop Res | 2019 | Hip cartilage proteomics |

**Model-summary hits (not verbatim, unverified)**

These are PMID, first author, journal, year, as reported by the summaries.

- From page 1 summary: 39170027 Li J (Sichuan Da Xue Xue Bao Yi Xue Ban, 2024); 11370843 Kleemann-Fischer D (Arch Biochem Biophys, 2001); 22083516 Bell PA (Arthritis Rheum, 2012); 11102754 Segat D (Matrix Biol, 2000); 39293509 Cho TJ (Eur J Med Genet, 2024); 39991588 Qin C (J Cancer, 2025); 9350998 Belluoccio D (FEBS Lett, 1997); 32831130 Muttigi MS (Stem Cell Res Ther, 2020); 29940371 Liu Q (Acta Biomater, 2018); 29721643 Wiggenhauser PS (Histochem Cell Biol, 2018); 24934313 Babadagli ME (Mol Biol Rep, 2014); 41651153 Woods S (Osteoarthritis Cartilage, 2026); 40392407 Daşar T (Eur J Pediatr, 2025); 21163365 Klatt AR (Int J Biochem Cell Biol, 2011); 28983412 Diab SM (Eur J Rheumatol, 2017); 32264862 Ho TT (BMC Musculoskelet Disord, 2020); 17881354 Fresquet M (J Biol Chem, 2007); 16287859 Budde B (Mol Cell Biol, 2005); 41465495 Dietmar HF (Int J Mol Sci, 2025); 34136064 Guo Z (Oxid Med Cell Longev, 2021); 29483929 Yang H (Cell Mol Biol Lett, 2018); 41073999 Qin C (Cancer Cell Int, 2025); 35583819 Seet LF (J Mol Med, 2022); 40080998 Rodrigues-Braz D (Biomed Pharmacother, 2025); 11896063 Frank S (J Biol Chem, 2002); 20077500 Otten C (Hum Mutat, 2010); 40744138 Guo Y (Neurosci Lett, 2025); 36675026 Dennis EP (Int J Mol Sci, 2023); 41085794 Yang X (J Mol Histol, 2025); 22378539 Groma G (Arthritis Rheum, 2012); 37635810 Long L (J Orthop Translat, 2023); 41050076 Jin Y (Oncol Res, 2025); 15943978 Wagener R (FEBS Lett, 2005); 9287130 Wagener R (FEBS Lett, 1997); 10660556 Klatt AR (J Biol Chem, 2000); 20971668 Michou L (Joint Bone Spine, 2011); 25690340 Cheung CS (Pharm Res, 2015); 38069151 Lee DH (Int J Mol Sci, 2023); 31999490 García-Alvarado FJ (Genet Test Mol Biomarkers, 2020); 24959676 Wang Z (Molecules, 2014); 42163458 Zhao Q (Immunology, 2026); 22973175 Gu J (ScientificWorldJournal, 2012); 26499313 Wang YC (Int J Mol Med, 2015); 42962423 Xu J (J Autoimmun, 2026); 15459972 Mabuchi A (Hum Mutat, 2004); 19554514 Zaucke F (Histol Histopathol, 2009); 16199550 Otten C (J Med Genet, 2005); 10367731 Deák F (Matrix Biol, 1999); 22270056 Zhao J (Bone, 2012); 25462806 Becker AK (Protein Expr Purif, 2015); 12009334 Klatt AR (Matrix Biol, 2002); 35876554 Landolina M (J Vis Exp, 2022); 32633442 Dennis EP (Dev Dyn, 2021); 42074581 Taner HE (Genes (Basel), 2026); 33636111 Pretemer Y (Stem Cell Reports, 2021); 10523672 Aszódi A (Mol Cell Biol, 1999); 24629099 Seo SG (BMC Musculoskelet Disord, 2014); 18193163 Posey KL (Cell Mol Life Sci, 2008); 42716347 Karacicek B (J Affect Disord, 2026).
- From page 2 summary (items 140–186): 23107951 Pan CJ (Colloids Surf B, 2013); 23530037 Brachvogel B (J Biol Chem, 2013); 17156989 Mann HH (Matrix Biol, 2007); 10930403 Zhang Y (J Biol Chem, 2000); 35239706 Liu C (PLoS One, 2022); 30145794 Wang H (J Cell Physiol, 2019); 36012336 Boschiero C (Int J Mol Sci, 2022); 33166667 Timur UT (Osteoarthritis Cartilage, 2021); 31963938 Li P (Int J Mol Sci, 2020); 20578249 Roman-Blas J (J Cell Physiol, 2010); 30740902 Dasa V (Am J Med Genet A, 2019); 28846474 Firner S (J Histochem Cytochem, 2017); 31320639 Hillary RF (Nat Commun, 2019); 39040627 Kobak KA (Osteoarthr Cartil Open, 2024); 22469847 Vincourt JB (Osteoarthritis Cartilage, 2012); 16641049 Eliasson GJ (Scand J Rheumatol, 2006); 14994237 Mäkitie O (Am J Med Genet A, 2004); 14729835 Jackson GC (J Med Genet, 2004); 30543055 Bell PA (Cell Stress Chaperones, 2019); 38239636 Li Z (Front Oncol, 2024); 40821561 Herna C (ACS Omega, 2025); 38596054 Sun J (Heliyon, 2024); 30338787 Zhou JX (Eur Rev Med Pharmacol Sci, 2018); 34663065 Zhou L (ACS Appl Mater Interfaces, 2021); 22941200 Li L (Mol Med Rep, 2012); 37993598 Li X (Wien Klin Wochenschr, 2024); 39150612 Shi Y (Genes Genomics, 2024); 16691584 Itoh T (Am J Med Genet A, 2006); 37766828 Toral López J (Mol Syndromol, 2023); 37766908 Chi XJ (Digit Health, 2023); 15075323 Mann HH (J Biol Chem, 2004); 40069889 Li S (Eur J Med Res, 2025); 28898113 Metwalli KA (J Dent Res, 2018); 38644448 Tanwar N (Med Biol Eng Comput, 2024); 18191556 Blumbach K (Matrix Biol, 2008); 37029310 Gadwal A (Clin Exp Med, 2023); 29231991 Zhou YY (J Cell Biochem, 2018); 33308057 Yiqi Z (Technol Cancer Res Treat, 2020); 32973250 Rajasekaran S (Sci Rep, 2020); 40287480 Oka I (Sci Rep, 2025); 29775757 Paradise CR (Gene, 2018); 17311924 Hills R (J Biol Chem, 2007); 18282772 Pei M (Osteoarthritis Cartilage, 2008); 35096599 Jia X (Front Oncol, 2022); 23956136 Isidor B (Am J Med Genet A, 2013); 31722745 Mehta S (Arthritis Res Ther, 2019). Web item 186 was cut off before its metadata.

**Not retrieved**
- Web items 187–247.
- Metadata for the 200 eutils IDs, beyond the PMIDs.

**Fetch failures**
None. All three requests returned HTTP 200, and no fetch was retried.

**URLs read**
- https://pubmed.ncbi.nlm.nih.gov/?term=MATN3+OR+%22matrilin-3%22&size=200
- https://pubmed.ncbi.nlm.nih.gov/?term=MATN3+OR+%22matrilin-3%22&size=100&page=2
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=200&term=MATN3+OR+matrilin-3

If you want a complete list with verified titles, authors, journals and years, the next step is an efetch call on the eutils IDs, in batches. I can run that if you want it.

I have the clinical, variant and ontology data. I'm now getting the mechanism, mouse-model and newest patient papers, and then I'll write the report.

# Spondyloepimetaphyseal Dysplasia, Matrilin-3 Type: Disease Characteristics Report

## Scope and evidence limits

This report covers MONDO:0012108 (spondyloepimetaphyseal dysplasia, matrilin-3 type), OMIM 608728. It is the autosomal recessive skeletal dysplasia caused by biallelic variants in **MATN3** (HGNC:6909; matrilin 3). It is distinct from the dominant *MATN3* disorder MONDO:0011765 (multiple epiphyseal dysplasia type 5), OMIM 607078.

**Access limits**
- **Full text read:** only Das 2020 [2]. Taner 2026 [7] and Jayasuriya 2014 [8] were read in part.
- **Index paper (Borochowitz 2004 [1]):** full text was blocked. Its content is cited through OMIM, HPO annotations, Orphanet and UniProt, and it has no abstract to quote.
- **Yasin 2020 [4], Cho 2024 [5], Kakar 2024 [6]:** read as abstracts or search extracts only.
- **Shyamasundar 2020 [3]:** abstract as shown on ResearchGate, plus the OMIM summary. PubMed lists no abstract.
- **OMIM:** read through a mirror copy and largely in summarised form.
- **Quotations** were extracted by a page-reading tool. Check them against the source before using them as exact-match evidence.

**Evidence labels:** [H] human clinical, [M] model organism, [V] in vitro, [C] computational or database.

### Key points

- Six publications describe the condition. They cover at least 13 affected people outside the index family, and HPO annotations of the index family use a denominator of five.
- Typical features are infantile-onset disproportionate short stature, progressive leg bowing (genu varum), lumbar lordosis, platyspondyly, and severe epiphyseal and metaphyseal changes. Extraskeletal disease has not been a feature.
- The best-supported mechanism is retention of mutant matrilin-3 in the chondrocyte endoplasmic reticulum (ER), which disturbs growth-plate function. Most in vivo evidence comes from a mouse model of the related disorder, MED.
- No disease-specific treatment, registered trial or guideline was found. Care is orthopaedic and supportive.

---

## 1. Disease information

**Overview.** MONDO defines the disorder by disproportionate early-onset short stature, bowed lower limbs, short wide long bones with severe epiphyseal and metaphyseal changes, lumbar lordosis, hypoplastic iliac bones, flat ovoid vertebral bodies and normal hands ([OLS/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012108)) [C].

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0012108; parent MONDO:0100510 (spondyloepimetaphyseal dysplasia) |
| OMIM | 608728 (gene entry 602109) |
| Orphanet | 156728 |
| MeSH | C563869 |
| UMLS / MedGen | C1837481 / 325181 |
| GARD | 0010611 |
| SNOMED CT | 719166003 |
| ICD-11 | Foundation entity 1983063881 |
| ICD-10 | No specific code listed in MONDO |

Source: [OLS/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012108).

**Synonyms:** SEMD, MATN3-related; SEMD, matrilin-3 type; spondyloepimetaphyseal dysplasia, Borochowitz-Cormier-Daire type (SEMDBCD).

**Data origin.** The information comes from published family reports and curated disease-level resources, not from EHR data.

---

## 2. Etiology

**Cause.** The disease is monogenic, caused by germline homozygous or compound heterozygous *MATN3* missense variants [1–6].

**Genetic risk factors**
- Carrier parents are the main risk setting. Consanguinity is documented in the index Arab Muslim family (OMIM 608728) [1], a Pakistani family [4], and the Pakistani cohort of Kakar et al. [6].
- Consanguinity is not required. The Das 2020 parents reported none [2], and the Korean cases were compound heterozygotes [5].

**Modifier genes.** None established.

**Environmental risk factors, protective factors and gene–environment interactions.** I found no evidence for any of these in this disease.

---

## 3. Phenotypes

### Index family (HPO annotations from Borochowitz 2004, PMID 15121775) [H]

Counts are from the [JAX HPO annotation record](https://ontology.jax.org/api/network/annotation/OMIM:608728).

| Phenotype | HPO term | Frequency |
|---|---|---|
| Disproportionate short stature | HP:0008873 (Disproportionate short-limb short stature) | 5/5 |
| Leg bowing | HP:0002979 (Bowing of the legs) | 4/5 |
| Waddling gait | HP:0002515 (Waddling gait) | 4/5 |
| Lumbar lordosis | HP:0002938 (Lumbar hyperlordosis) | 4/5 |
| Reduced elbow extension | HP:0001377 (Limited elbow extension) | 2/5 |
| Femoral bowing | HP:0002980 (Femoral bowing) | 1/5 |
| Flat face | HP:0012368 (Flat face) | 1/5 |
| Pectus excavatum | HP:0000767 (Pectus excavatum) | 1/5 |
| Small thorax | HP:0005257 (Thoracic hypoplasia) | 1/5 |
| Infantile onset | HP:0003593 (Infantile onset) | 4/5 |
| Congenital onset | HP:0003577 (Congenital onset) | 1/5 |

**Radiographic features annotated without a frequency**
- **Spine:** HP:0000926 (Platyspondyly); HP:0003300 (Ovoid vertebral bodies)
- **Epiphyses:** HP:0010582 (Irregular epiphyses); HP:0010585 (Small epiphyses)
- **Metaphyses:** HP:0003016 (Metaphyseal widening); HP:0005054 (Metaphyseal spurs)
- **Long bones:** HP:0003026 (Short long bone); HP:0002983 (Micromelia)
- **Pelvis:** HP:0003180 (Flat acetabular roof); HP:0008794 (Dysplastic iliac wing); HP:0003177 (Squared iliac bones); HP:0003375 (Narrow greater sciatic notch); HP:0003173 (Hypoplastic pubic bone)
- **Ribs:** HP:0000922 (Posterior rib cupping)

### Later reports [H]

| Report | Patients | Findings |
|---|---|---|
| Das 2020 [2] | 2 cousins | Girl aged 13: 98 cm (−8.2 SDS). Boy aged 10: 94 cm (−7.4 SDS). Progressive bowing of the legs and then the arms. Metaphyseal cupping and spurs, dysplastic epiphyses, platyspondyly. Brachydactyly in the girl; coxa vara in the boy. |
| Shyamasundar 2020 [3] | 1 child, 22 months (age from OMIM) | Short stature, rhizomelia, marked joint laxity, genu varum, anterior vertebral notching, platyspondyly |
| Yasin 2020 [4] | 6 in one family | "ranged in heights from 100 to 136 cm (~-6 standard deviation)"; variable varus and valgus deformities; joint dysplasia |
| Cho 2024 [5] | 3 in two families | Short stature, aggravating genu varum, joint laxity, spinal abnormalities |
| Kakar 2024 [6] | One family (DW-20) | SEMD; individual details not retrieved |

**Additional suggested terms**
- HP:0003510 (Severe short stature)
- HP:0002970 (Genu varum)
- HP:0002857 (Genu valgum)
- HP:0001382 (Joint hypermobility)
- HP:0008905 (Rhizomelia)
- HP:0006488 (Bowing of the arm)
- HP:0002812 (Coxa vara)
- HP:0001156 (Brachydactyly)

**Points of disagreement**
- **Hands:** MONDO describes normal hands. The Das 2020 girl had brachydactyly [2], and the OMIM synopsis lists short irregular metacarpals. Hand involvement therefore appears variable.
- **Chest:** the OMIM synopsis lists pectus carinatum, while HPO annotates pectus excavatum (1/5).

**Severity and progression.** Short stature is severe and the bowing is progressive. In both Das patients, limb disproportion and leg bowing had increased at one-year follow-up [2].

**Features reported as absent.** In the Das girl, neuromotor development, hearing, vision, and neurological and cardiovascular examinations were normal [2]. The paper states: "Absence of extraskeletal features is noteworthy."

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. Gait abnormality, limb deformity and very short stature would be expected to affect mobility and daily activities, but this is inference.

---

## 4. Genetic and molecular information

**Gene.** *MATN3* has these identifiers: HGNC:6909, NCBI Gene 4148, Ensembl ENSG00000132031, UniProt O15232, locus 2p24.1, MANE transcript NM_002381.5 ([HGNC](https://rest.genenames.org/fetch/symbol/MATN3)).

**Protein.** The precursor is 486 amino acids long. It has one von Willebrand factor A (vWFA) domain (residues 83–258), four EGF-like domains (264–431) and a coiled coil (456–480) ([UniProt O15232](https://rest.uniprot.org/uniprotkb/O15232.json)).

### Variants reported in SEMD

| Variant (NM_002381.5) | Domain | Zygosity | ClinVar and in silico data |
|---|---|---|---|
| c.910T>A, p.Cys304Ser (rs104893639) | EGF-like 1 | Homozygous [1] | Pathogenic for SEMD (RCV000055879), no assertion criteria; CADD 25.3 |
| c.359C>T, p.Thr120Met (rs397515546) | vWFA | Homozygous [2,3] | Pathogenic for SEMD (RCV001375669) and for MED5 (RCV000055878); CADD 27.7 |
| c.542G>A, p.Arg181Gln (rs778152107) | vWFA | Homozygous [4] | **Uncertain significance** (RCV003730734, 2023, condition not provided); CADD 33 |
| c.361C>T, p.Arg121Trp (rs104893637) | vWFA | Compound heterozygous [5] | Pathogenic for SEMD (RCV004566694), no assertion criteria; Pathogenic/Likely pathogenic for MED5; CADD 29.9 |
| c.659T>C, p.Val220Ala (rs187943382) | vWFA | Compound heterozygous [5] | Pathogenic for SEMD; uncertain significance for MED5 |
| c.584C>G, p.Thr195Arg | vWFA | Homozygous [6] | Likely pathogenic, per the paper |

Sources: [MyVariant.info/ClinVar](https://myvariant.info/v1/query?q=rs104893639) and the cited papers. Domain placement for p.Arg181Gln, p.Val220Ala and p.Thr195Arg follows UniProt coordinates.

**Nomenclature.** OMIM lists p.Cys304Ser as 973T-A, using older numbering. The current HGVS form is c.910T>A.

**Nonsense variant.** ClinVar also holds p.Gln202Ter (rs2527703014) as likely pathogenic for SEMD. I found no clinical publication for it. It matters because it could point to a loss-of-function route.

**Allele frequency (gnomAD exomes, via MyVariant.info)**
- p.Arg181Gln: 1.2 × 10⁻⁵, no homozygotes
- p.Val220Ala: 4.6 × 10⁻⁵
- p.Cys304Ser, p.Thr120Met and p.Arg121Trp: no frequency returned. This does not prove absence from gnomAD.

**A common variant that should not be confused with SEMD alleles.** p.Thr303Met (rs77245812) has an exome frequency of 1.5% with 62 homozygotes. ClinVar lists it as benign for most conditions and as a risk factor for hand osteoarthritis (MONDO:0007704, osteoarthritis susceptibility 2). It lies next to Cys304.

**Origin and variant class.** All variants reported in patients are germline missense changes.

**Functional consequence.** Impaired trafficking and secretion with ER retention is demonstrated for the mouse equivalents of p.Cys304Ser and p.Arg121Trp [9]. UniProt also records intracellular retention for p.Thr120Met.

**Constraint and dosage.** gnomAD v4.0 gives pLI 0 and LOEUF 1.36. ClinGen finds no evidence for haploinsufficiency and has not curated gene–disease validity ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:6909)).

**Epigenetics and chromosomal abnormalities.** I found no disease-specific epigenetic data and no causal chromosomal abnormality for SEMD. A de novo 10.4-kb tandem duplication of exons 2–5 is recorded in OMIM, but for MED5.

---

## 5. Environmental information

No toxic, lifestyle, occupational or infectious contributor was found. These categories are not applicable on current evidence.

Vitamin D deficiency was present in both Das patients (<4 and 12.0 ng/ml), with normal parathyroid hormone [2]. Biochemistry normalised with vitamin D and calcium, yet limb deformity progressed. This suggests a coincidental finding, not a cause.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic *MATN3* missense variants** affect the vWFA domain or the first EGF-like domain [1–6]. This **leads to** misfolded matrilin-3. *Demonstrated for MED A-domain variants [10]; inferred for p.Cys304Ser, which removes one of the cysteines in a disulfide-bonded EGF region.*
2. Misfolding **results in** retention in the ER and reduced secretion. *Demonstrated in transfected chondrocytes for the SEMD mutant C299S (human C304S) and the MED mutant R116W (human R121W) [9].*
3. From here the mechanism branches:
   - **Branch A, ER stress.** Retained protein **triggers** an unfolded protein response. This is followed by reduced chondrocyte proliferation and dysregulated apoptosis. *Demonstrated in homozygous MED knock-in mice [11,12]; inferred for SEMD.*
   - **Branch B, matrix deficiency.** Less secreted matrilin-3 **leads to** disturbed collagen fibril and matrix assembly. *Matrilin effects on fibrils are demonstrated in knockout mice [13]; inferred for SEMD.*
   - **Branch C, disturbed differentiation.** Mutant matrilin-3 **causes** weak chondrogenesis and premature hypertrophy, with an abnormal TGF-β response. *Demonstrated in cells expressing the SEMD mutant [8].*
4. These branches converge and **result in** impaired endochondral ossification at the growth plate and epiphysis. *Inferred in humans; no SEMD growth-plate histology was found.*
5. This **results in** short long bones, small irregular epiphyses, flared metaphyses and platyspondyly. *Radiographically documented [1–3].*
6. Weight-bearing on dysplastic bone, with lax joints, **contributes to** progressive genu varum, lordosis and waddling gait. *Inferred.*

### Supporting detail

**Protein trafficking [V].** Otten et al. reported that "mutants R116W and C299S are retained and accumulate within the endoplasmatic reticulum (ER)", while the osteoarthritis-associated T298M was secreted normally [9]. In a MED study, "mutant matrilin-3 was retained and accumulated within the cell", and mutant A-domains associated with the chaperone ERp72. Cartilage from one MED patient showed dilated ER cisternae containing matrilin-3 [10].

**ER stress [M].**
- In homozygous MED knock-in mice, "Mutant matrilin-3 is retained within the rough endoplasmic reticulum of chondrocytes" [11].
- The stress-response proteins ARMET (MANF) and CRELD2 are upregulated early [12].
- Replacing the two terminal cysteines of the V194D A-domain "prevented aggregation", which points to abnormal disulfide bonding [14].
- Deleting *Xbp1* in cartilage of V194D mice severely worsened growth and increased aggregates, so XBP1 signalling appears protective [15].

**Differentiation [V].**
- "SEMD MATN3 transfection abolished Acan and Col2a1 mRNA levels" in ATDC5 cells, and collagen X rose [8].
- TGF-β failed to restore chondrogenic markers in SEMD cells and strongly induced collagen X [8].
- Synovium-derived stem cells expressing the SEMD mutant contained less glycosaminoglycan [8].
- This study used overexpression, so effect sizes may not reflect patient cartilage.

**BMP signalling [M, V].** Normal matrilin-3 is described "as a novel BMP-2-binding protein and antagonist in the cartilage extracellular matrix" that limits Smad1 signalling and collagen X expression [16]. Loss of this brake could promote hypertrophy in SEMD, but that link is inferred.

**Transcriptomic and metabolic findings [V].** Human stem-cell-derived cartilage with heterozygous *MATN3* mutations showed "abnormal matrix assembly, distended ER". It also had lipid droplets, more cholesterol, raised cholesterol-biosynthesis genes and slightly raised UPR markers [17]. This models MED, not SEMD.

**Why recessive disease is more severe.** Cho et al. propose that "extreme MATN3 dysfunction resulting from dual variants can lead to a specific pattern of SEMD" [5]. This is a hypothesis. Complete *Matn3* loss in mice causes little skeletal disease (section 15), which argues that toxic retained protein matters more than simple absence.

**Not found for SEMD.** Immune involvement, proteomics, lipidomics, single-cell, spatial or CRISPR-screen data.

### Suggested terms

- **Biological process:** GO:0001958 (endochondral ossification); GO:0003417 (growth plate cartilage development); GO:0002062 (chondrocyte differentiation); GO:0003415 (chondrocyte hypertrophy); GO:0035988 (chondrocyte proliferation); GO:0034976 (response to endoplasmic reticulum stress); GO:0030968 (endoplasmic reticulum unfolded protein response); GO:0030198 (extracellular matrix organization); GO:0030199 (collagen fibril organization)
- **Cell type:** CL:0000138 (chondrocyte); CL:1000217 (growth plate cartilage chondrocyte); CL:0000743 (hypertrophic chondrocyte); CL:0000134 (mesenchymal stem cell)

---

## 7. Anatomical structures affected

- **Body system:** skeletal. No primary extraskeletal organ involvement has been reported [2].
- **Tissue:** UBERON:0002418 (cartilage tissue). UniProt states that *MATN3* is expressed only in cartilaginous tissues.
- **Growth regions:** UBERON:0002516 (epiphyseal plate); UBERON:0001437 (epiphysis); UBERON:0001438 (metaphysis)
- **Long bones:** UBERON:0002495 (long bone); UBERON:0000981 (femur); UBERON:0000979 (tibia)
- **Spine:** UBERON:0001130 (vertebral column); UBERON:0002412 (vertebra)
- **Pelvis:** UBERON:0001273 (ilium); UBERON:0001275 (pubis)
- **Subcellular sites:** GO:0005783 (endoplasmic reticulum); GO:0031012 (extracellular matrix)
- **Lateralization:** bowing affected both knees and both elbows in the Das girl [2].

---

## 8. Temporal development

- **Onset:** infantile in 4/5 and congenital in 1/5 of the index family (HPO annotations). [Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/156728) instead lists antenatal and neonatal onset. In the Das family, parents noticed bowing in infancy or at about 1 year [2].
- **Pattern:** insidious, chronic and lifelong.
- **Course:** progressive. Cho et al. describe patients who first looked like MED in early childhood and later developed more severe short stature, genu varum, and long-bone and vertebral changes [5]. Early radiographs may therefore understate the diagnosis.
- **Stages and remission:** no formal staging exists, and no remission has been reported.
- **Critical period:** the years of skeletal growth are the likely window for intervention. This is inference.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** below 1 in 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/156728)). No incidence figure was found.
- **Penetrance:** no unaffected person with a reported SEMD genotype was described in the sources I read. The numbers are too small to give a formal estimate. One recent study describes biallelic variants of uncertain significance with a milder MED-like phenotype (see below).
- **Expressivity:** severe but variable. Heights in one family ranged from 100 to 136 cm [4].
- **Carriers:** heterozygotes had no clinical or radiographic abnormality in the index family (OMIM), and normal height in the Pakistani [4] and Das [2] families.
- **Carrier caution:** p.Thr120Met and p.Arg121Trp are also reported in dominant MED5. Carriers of these alleles should not be assumed to be risk-free.
- **Carrier frequency, sex ratio, anticipation, germline mosaicism:** no data found. Both sexes are affected [2].
- **Founder effects:** not established. The Das family shared two homozygous synonymous *MATN3* variants, which the authors read as shared ancestry [2].
- **Geography:** families are reported from Arab Muslim, Indian, Pakistani and Korean populations [1–6]. This probably reflects ascertainment and consanguinity.

**Boundary with MED.** Taner et al. (2026) found biallelic exon 2 variants of uncertain significance (c.271T>G and c.523A>C) in two unrelated children with an MED-like phenotype. Their heights were −3 SDS and +2 SDS [7]. The authors write that "biallelic variants in MATN3 may be associated with the MED5 phenotype." Biallelic *MATN3* variants therefore may not always produce SEMD.

---

## 10. Diagnostics

**Laboratory tests.** There is no diagnostic biomarker. Calcium–phosphate metabolism, parathyroid hormone, thyroid function and IGF-1 are useful to exclude rickets and endocrine causes, and were essentially normal apart from low vitamin D in the Das patients [2]. That paper's abstract calls vitamin D normal while its text reports deficiency.

**Imaging.** A skeletal survey is the key test. Look for:
- platyspondyly with oval or bullet-shaped vertebrae
- small, irregular epiphyses
- wide, cupped metaphyses with spurs
- hypoplastic pubis and ischium, and dysplastic iliac wings
- coxa vara [2; OMIM 608728]

Bone scan findings differed between the two Das patients, so they are not diagnostic [2].

**Biopsy, functional tests, electrophysiology.** No SEMD-specific findings were found.

**Genetic testing**
- Exome sequencing (NCIT:C101295, Whole Exome Sequencing) made the diagnosis in three reports [2–4], with Sanger confirmation and segregation documented in two of them [2,4].
- Skeletal dysplasia gene panels are a reasonable alternative; a 386-gene panel identified the Kakar family [6].
- *MATN3* is rated Green on the [Genomics England skeletal dysplasia panel](https://panelapp.genomicsengland.co.uk/panels/309/gene/MATN3/). Its inheritance mode was still listed as monoallelic, so pipelines filtering on that mode could miss recessive cases.
- Parental testing is needed to confirm that variants lie on different alleles.
- Single-gene testing suits known families.
- Karyotype, FISH, mitochondrial and repeat-expansion tests have no specific role.
- Genome sequencing could detect structural variants missed by exome, but no SEMD-specific yield data were found.

**Diagnostic criteria.** No formal criteria exist. Das et al. highlight that "Infantile onset of disproportionate dwarfism and progressive bowing of knees and elbows are diagnostic clues" [2].

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:0011765 (multiple epiphyseal dysplasia type 5) | Dominant; milder; joint pain; near-normal height; little spinal or metaphyseal change |
| MONDO:0008322 (pseudoachondroplasia) | *COMP*-related; separated by molecular testing |
| Other SEMDs (e.g. *ACAN*, *TRPV4*, *RPL13* and *RSPRY1* related) | Separated by molecular testing; some SEMDs have eye, hearing, renal, endocrine or cardiac features [2] |
| Severe SEMD of Isidor et al. | Severe short stature, hip flexion contractures, coxa vara; no biallelic *MATN3* variants found [18] |
| Rickets | Abnormal mineral biochemistry; responds to treatment |

**Screening.** No newborn or population screening was identified. Cascade testing is appropriate in known families.

---

## 11. Outcome and prognosis

- **Survival:** no survival or mortality statistics exist. Das et al. describe long-term prognosis as good because extraskeletal involvement is absent [2]. This is author opinion based on few patients.
- **Adult or final height:** severely reduced. Affected members of the Pakistani family measured 100–136 cm, ages not retrieved [4].
- **Morbidity:** limb deformity, abnormal gait and restricted elbow extension.
- **Complications:** early osteoarthritis (HP:0002758, Osteoarthritis) is plausible, given its occurrence in MED and in aged *Matn3*-null mice [19]. Its frequency in SEMD has not been reported in the sources I read.
- **Recovery:** skeletal changes are not expected to reverse.
- **Prognostic factors:** no validated clinical or molecular predictor. No genotype–phenotype correlation can be drawn from so few families.

---

## 12. Treatment

No treatment is proven to alter the disease. No SEMD guideline, response rate or adverse-event data were found.

| Intervention | Term | Evidence |
|---|---|---|
| Orthopaedic assessment and surgery | NCIT:C16186 (Orthopedic Surgical Procedure) | Corrective lower-limb surgery in adolescence is mentioned by Das et al. from the literature [2]; no outcome data |
| Realignment osteotomy | NCIT:C51903 (Osteotomy) | Extrapolated from MED guidance [20] |
| Joint replacement | NCIT:C131579 (Joint Replacement) | Extrapolated from MED, for uncontrolled hip pain or dysfunction [20] |
| Physiotherapy, including hydrotherapy | NCIT:C15302 (Physical Therapy) | Extrapolated from MED [20] |
| Pain control | NCIT:C201959 (Pain Management) | Extrapolated from MED [20] |
| Occupational therapy | NCIT:C121351 (Occupational Therapy) | Reasonable supportive care; no direct evidence |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Standard for recessive disease |

**Vitamin D and calcium.** CHEBI:27300 (vitamin D) corrects deficiency but did not stop skeletal progression [2].

**Growth hormone.** I found no reported use in confirmed SEMD, matrilin-3 type.

**Preclinical approaches (MED models, not SEMD patients)**
- CHEBI:3962 (curcumin) reduced ER stress in a cell model "by promoting the proteasomal degradation mutant matrilin-3" [21] [V].
- Phenylbutyrate (CHEBI:75316, sodium phenylbutyrate) did not increase secretion or improve the long-term phenotype in mice [12] [M]. This is a negative result.

**Trials.** ClinicalTrials.gov returned no studies for "spondyloepimetaphyseal dysplasia" or for "MATN3" when queried in this session. No gene, cell, RNA or immune therapy for this disease was identified, and no pharmacogenomic guidance applies.

---

## 13. Prevention

- **Primary prevention:** only reproductive options apply. For two carrier parents, the recurrence risk is 25% per pregnancy under autosomal recessive inheritance.
- **Prenatal and preimplantation testing:** technically feasible once both familial variants are known. This is standard for monogenic disease and is stated for dominant MED [20]; no SEMD-specific report was found.
- **Carrier testing:** most relevant for relatives and consanguineous couples in affected families.
- **Secondary prevention:** early radiographic and genetic diagnosis avoids unnecessary treatment for presumed rickets.
- **Tertiary prevention:** by extrapolation from MED, this means orthopaedic surveillance for pain and limb deformity, avoiding obesity, and avoiding repetitive joint strain [20].
- **Immunization, public-health and environmental measures:** not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** I found no reported natural animal equivalent of *MATN3* SEMD. OMIA was not queried directly, so this is not a definitive negative.
- **Mouse orthologue:** *Matn3*, MGI:1328350, in NCBITaxon:10090 (Mus musculus). The human protein is 83% identical to the mouse protein (OMIM 602109).
- **Conservation:** Yasin et al. report that the domain containing p.Arg181Gln is highly conserved across orthologues [4]. Matrilins have also been characterised in zebrafish, NCBITaxon:7955 (Danio rerio) (PMID 15588228; title-level information only).
- **Transmission:** not infectious; zoonotic potential is not applicable.

---

## 15. Model organisms

No animal model carrying an SEMD genotype such as mouse C299S was found. The available models inform parts of the mechanism.

| Model | Findings | Relevance to SEMD |
|---|---|---|
| Homozygous *Matn3* MED knock-in mouse (V194D) [11] | Progressive dysplasia with short-limbed dwarfism, ER retention, UPR, reduced proliferation | **Closest in vivo model**, but carries a MED variant |
| V194D with cartilage *Xbp1* deletion [15] | Severely retarded growth, more aggregates | Shows that ER-stress handling modifies severity |
| *Matn3* knockout, Ko 2004 [22] | "Homozygous mutant mice appear normal, are fertile, and show no obvious skeletal malformations." | Does not reproduce SEMD |
| *Matn3* knockout, van der Weyden 2006 [19] | Premature hypertrophy in embryos, higher bone density, more severe osteoarthritis with age; no postnatal chondrodysplasia | Partial; informs hypertrophy and osteoarthritis |
| *Matn1/Matn3* double knockout [13] | Apparently normal skeleton; larger collagen fibrils | Informs matrix role |
| *Matn1–4* quadruple knockout [23] | Normal growth plate; more severe osteoarthritis at 18 months | Argues against simple loss of function as the main driver |
| T298M knock-in mouse [24] | Larger collagen fibrils; predisposition to post-traumatic osteoarthritis | Models the osteoarthritis variant |
| ATDC5 and porcine synovial stem cells expressing C299S [8] | Loss of chondrogenic markers, premature hypertrophy | **Only SEMD-variant differentiation model found** |
| Human stem-cell cartilage with *MATN3* mutations [17] | Abnormal matrix, distended ER, raised cholesterol synthesis | Human MED model; adaptable to SEMD genotypes |

**Limitations.** Knockouts do not show dwarfism, knock-ins carry MED variants, and the SEMD cell work relies on overexpression. A C299S knock-in mouse or patient-derived stem-cell cartilage would address the main gap.

**Resource.** [MGI *Matn3*](https

The report stopped partway through section 15 (Model organisms) because a safety classifier interrupted it. I won't reproduce the withheld part. That includes the end of section 15 and the numbered reference list, so the bracketed citation numbers in the text above currently have no key.

- **Quotes:** check them against the original papers before using them as exact-match evidence. They came through a page-reading tool, and I read only Das 2020 (PMID 32025536) in full.
- **Index paper:** the details from Borochowitz 2004 (PMID 15121775) come from secondary databases, because the full text was blocked.

If you'd like to continue, I can work on a different, narrower piece, such as a specific question about the clinical features, the variants or the diagnostic approach.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 82 |
| Resolved | 79 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 74 |
| Terms named correctly | 74 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608728` (2 mentions)
- `MGI:1328350` (1 mention)

79 of 82 terms resolved to a current term; the rest could not be looked up either way.