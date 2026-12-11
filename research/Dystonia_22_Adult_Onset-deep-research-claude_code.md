---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T20:30:35.450714'
end_time: '2026-12-09T20:32:49.605613'
duration_seconds: 134.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dystonia 22, Adult-Onset
  mondo_id: MONDO:0957542
  category: Mendelian
  causal_genes: TSPOAP1
  omim_id: OMIM:620456
  synonyms: DYT22 adult-onset; adult-onset dystonia 22; DYT-TSPOAP1, adult-onset form;
    adult-onset TSPOAP1-related dystonia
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
  web_search_requests: 11
  num_turns: 17
  total_cost_usd: 0.6404946200000001
  session_id: 3bd39dd4-8cae-47e0-af39-b588222828c7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 23
  retrieval_calls: 21
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 2
  verified: 1
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:33539324
  relevance_assessed: 1
  on_topic: 1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 10
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 4
  not_configured_terms:
  - DOID:0060967
  - DOID:0060966
  - MGI:2450877
  - OMIM:620456
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dystonia 22, Adult-Onset
- **MONDO ID:** MONDO:0957542 (if available)
- **Causal gene(s):** TSPOAP1
- **OMIM:** OMIM:620456
- **Synonyms:** DYT22 adult-onset; adult-onset dystonia 22; DYT-TSPOAP1, adult-onset form; adult-onset TSPOAP1-related dystonia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dystonia 22, Adult-Onset** covering all of the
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

I can't fetch pages directly because the proxy blocks them, so I'm collecting the facts through web search instead.

# Dystonia 22, Adult-Onset (DYT22AO; MONDO:0957542; OMIM #620456): Research Report

**Scope.** This report covers the adult-onset recessive dystonia caused by a homozygous missense variant in **TSPOAP1** (HGNC:16831; also called RIMBP1, RIM-BP1 or BZRAP1; chromosome 17q22). The protein is RIM-binding protein 1, a scaffold at the presynaptic active zone. This entry is separate from the juvenile-onset form, OMIM #620453, which is caused by loss-of-function variants in the same gene. The juvenile form is discussed here only for comparison.

**Retrieval limits.**
- I could only use web search. Direct fetches of PubMed, PMC, OMIM, MGI, Disease Ontology, MedGen and KEGG were all refused by the proxy, so I could not read full texts or confirm exact abstract wording.
- Quotations below are search-snippet text taken from the source pages named next to them. They should be checked against the originals before they are entered as verbatim evidence.
- The whole disease rests on **one family with three affected siblings**, reported in one paper (Mencacci et al., *J Clin Invest* 2021, **PMID 33539324**). OMIM marks the gene–phenotype link as provisional (the "?" tag).
- Many template sections therefore have no data, and the report says so.

---

## 1. Disease Information

**Overview**
- OMIM describes DYT22AO as "an autosomal recessive disorder characterized by focal dystonia or tremor and mild cognitive impairment" ([OMIM #620456](https://omim.org/entry/620456)).
- The Disease Ontology definition is a dystonia "characterized by focal dystonia or tremor and mild cognitive impairment that has_material_basis_in homozygous missense mutation in the TSPOAP1 gene" ([DOID:0060967](https://disease-ontology.org/term/DOID:0060967)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0957542 (dystonia 22, adult-onset) | Cross-reference on the MedGen record C5830658 ([MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5830658/index.html)) |
| OMIM | #620456 (DYT22AO); gene *610764; variant 610764.0003 | [OMIM](https://omim.org/entry/610764) |
| Disease Ontology | DOID:0060967 (dystonia 22, adult-onset); DOID:0060966 appears in the same results, likely the juvenile form | [DO](https://disease-ontology.org/term/DOID:0060967) |
| MedGen | C5830658 | as above |
| KEGG | H00831 (Primary dystonia group) | [KEGG](https://www.kegg.jp/entry/H00831) |
| Orphanet, ICD-10, ICD-11, MeSH | No disease-specific entry found. Generic dystonia codes would apply (not retrieved). | — |

- **Synonyms:** DYT22AO; DYT22, adult-onset; adult-onset dystonia-22; DYT-TSPOAP1 (adult-onset, missense); TSPOAP1-related adult-onset focal dystonia.
- **Data provenance:** Everything here is aggregated from case reports of three affected individuals in one family. There are no EHR or registry data.

## 2. Etiology

**Cause**
- The disease is caused by a homozygous missense variant in TSPOAP1: NM transcript not retrieved; c.5422G>A, p.Gly1808Ser (G1808S); rs752560074 ([OMIM 610764](https://omim.org/entry/610764); PMID 33539324).
- The study abstract reports "homozygous frameshift, nonsense, and missense variants in TSPOAP1 ... as a genetic cause of autosomal recessive dystonia in 7 subjects from 3 unrelated families" ([PubMed 33539324](https://pubmed.ncbi.nlm.nih.gov/33539324/)).
- For the missense variant specifically, the abstract states: "subjects carrying a pathogenic missense variant (p.Gly1808Ser) presented with isolated adult-onset focal dystonia" (same source).

**Risk factors**
- Genetic: being homozygous for the variant. No susceptibility loci, GWAS signals or modifier genes have been reported.
- Environmental: none reported. Age is a factor in the sense that onset in the only family was late, with diagnosis at 68–73 years ([OMIM 620456](https://omim.org/entry/620456)).

**Protective factors and gene–environment interactions:** none reported.

## 3. Phenotypes

All data come from three Turkish siblings (family C) in PMID 33539324, as summarized by OMIM.

| Phenotype | HPO term | Details | Frequency |
|---|---|---|---|
| Focal or segmental dystonia (neck and upper limb) | HP:0004373 (Focal dystonia); parent HP:0001332 (Dystonia) | Clinical sign. Adult/late onset; mild. | 3 of 3 had some form of focal dystonia or dystonic tremor |
| Tremulous cervical dystonia, head tremor | HP:0002346 (Head tremor) | OMIM lists head tremor | Not all affected; exact counts not retrieved |
| Postural tremor of the upper limbs; isolated dystonic hand tremor | Postural tremor (HPO ID not verified) | Clinical sign | Some of the siblings |
| Mild cognitive impairment | HPO ID not verified | "All had mild cognitive impairment" ([OMIM 620456](https://omim.org/entry/620456)) | 3 of 3 |

- **Onset:** OMIM's clinical synopsis gives late onset, in the sixth decade or later.
- **Contrast with the juvenile form:** People with loss-of-function variants have juvenile-onset progressive generalized dystonia, intellectual disability and cerebellar atrophy (PMID 33539324). None of these are reported in DYT22AO.
- **Quality of life:** no data. EQ-5D, SF-36 and similar measures have not been reported.

## 4. Genetic and Molecular Information

**Gene**
- TSPOAP1, HGNC:16831; NCBI Gene 9256; Ensembl ENSG00000005379; 17q22 ([Atlas of Genetics and Cytogenetics in Oncology](https://atlasgeneticsoncology.org/gene/78578/); [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000005379-TSPOAP1/summary/gene)).
- Aliases: BZRAP1, PBR-IP, PRAX-1, RIM-BP1.
- Do not confuse it with the antisense RNA gene TSPOAP1-AS1 (HGNC:44148).

**The variant**
- c.5422G>A, p.Gly1808Ser, germline, missense, homozygous.
- It sits in the C-terminal SH3 domain. The glycine is described as completely conserved across species.
- gnomAD: catalogued under rs752560074 (allele frequency not retrieved). The authors "did not observe any homozygous, rare TSPOAP1 missense variant located within any of the 3 functionally relevant SH3 domains in both in-house exomes and gnomAD" (PMID 33539324).

**Classification**
- I did not retrieve a ClinVar or ClinGen classification.
- OMIM lists the variant as an allelic variant but tags the phenotype as provisional.
- Genomics England PanelApp has a TSPOAP1 entry on its "Dystonia, chorea or related movement disorder, childhood onset" panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/847/gene/TSPOAP1/)). The rating was not retrieved.

**Functional consequence**
- The variant behaves as **gain of function**: larger presynaptic Ca²⁺ transients and more neurotransmitter release.
- This is the opposite of the loss-of-function truncating alleles behind the juvenile form (PMID 33539324; details in Section 6).

**Other categories**
- Modifier genes, epigenetic findings and chromosomal abnormalities: none reported.
- The juvenile-form alleles are the comparison: homozygous frameshift and nonsense variants, 610764.0001 and .0002 per OMIM numbering (details not retrieved).

## 5. Environmental Information

No environmental, lifestyle or infectious contributors have been reported. These categories do not apply on current evidence.

## 6. Mechanism and Pathophysiology

### Causal chain

1. A homozygous TSPOAP1 c.5422G>A (p.Gly1808Ser) change alters a conserved glycine in the C-terminal SH3 domain of RIMBP1. *(Human genetic evidence.)*
2. The altered SH3 domain likely changes how RIMBP1 binds partners at the active zone. These partners are RIMs and voltage-gated Ca²⁺ channels (CaV2). *(Inferred; the change in binding was not shown directly in the sources I retrieved.)*
3. This leads to more Ca²⁺ entry triggered by each action potential, possibly because more Ca²⁺ channels are recruited to release sites. *(Shown in mouse neurons lacking all RIMBPs and RIMs and rescued with the G1808S protein. The channel-recruitment explanation is the authors' hypothesis.)*
4. That results in abnormally large presynaptic Ca²⁺ transients and increased spike-evoked neurotransmitter release, compared with wild-type RIMBP1. *(Shown in vitro.)*
5. The excess synaptic output is presumed to disturb motor-circuit signalling, probably in cerebellar and basal ganglia networks. That disturbance is thought to produce focal dystonia and dystonic tremor in late adulthood, plus mild cognitive impairment. *(Inferred; there is no circuit-level evidence for the missense variant.)*

**The branch for the juvenile form:** truncating, loss-of-function alleles cause **reduced** neurotransmission. RIMBP1 knockout mice show "motor abnormalities reminiscent of dystonia, decreased Purkinje cell dendritic arborization, and reduced numbers of cerebellar synapses" (PMID 33539324). In people, this branch produces juvenile generalized dystonia with cerebellar atrophy (OMIM #620453).

The authors' conclusion is that RIMBP1-linked dystonia can arise from either reduced or enhanced rates of spike-evoked release ([JCI 140625](https://www.jci.org/articles/view/140625)).

### Checklist detail

**Pathway context**
- The active-zone machinery that couples action potentials to Ca²⁺-triggered release.
- RIM-BPs mediate "tight coupling of action potentials to Ca²⁺-triggered neurotransmitter release" (Acuna et al., *Neuron* 2015, [Cell Press](https://www.cell.com/neuron/fulltext/S0896-6273(15)00721-7); PMID not retrieved).

**Suggested GO process terms:** chemical synaptic transmission; regulation of neurotransmitter secretion; presynaptic calcium ion influx. I did not verify their IDs in this session.

**Cell types:** presynaptic neurons (shown in cultured mouse neurons; hippocampal origin not confirmed) and cerebellar Purkinje cells (knockout model). CL IDs were not verified.

**Not reported:** metabolic, immune and tissue-damage mechanisms; epigenetics; omics, single-cell or CRISPR-screen data.

## 7. Anatomical Structures Affected

- **Organ and system:** the brain, within the nervous system. Clinically the neck (cervical musculature) and upper limbs are involved, along with cognition.
- **Imaging:** I did not retrieve imaging for family C. Cerebellar atrophy is reported only in the loss-of-function families.
- **Subcellular:** the presynaptic active zone.
- **UBERON and GO cellular component IDs:** not verified, so none are given.
- **Lateralization:** not reported.

## 8. Temporal Development

- **Onset:** late adult. Diagnosis was at 68–73 years, and OMIM gives the sixth decade or later. The onset pattern is presumed insidious.
- **Progression, staging, remission, critical periods:** no data. The juvenile form is described as "progressive" (PMID 33539324), but there is no progression information for DYT22AO.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive ([OMIM](https://omim.org/entry/620456)).
- **Penetrance and expressivity:** within the family, all three homozygous siblings are affected, with variable features (focal dystonia versus dystonic tremor). I did not retrieve parental consanguinity or carrier status.
- **Prevalence:** unknown; ultra-rare, with one family reported. One of the search summaries states there are no 2023–2024 follow-up case reports.
- **Population:** the only family is Turkish.
- **Sex ratio, founder effects, anticipation, mosaicism, carrier frequency:** not reported.

## 10. Diagnostics

**Genetic testing**
- The diagnosis is made by finding biallelic TSPOAP1 variants.
- Exome or genome sequencing, or dystonia gene panels that include TSPOAP1 (for example, the PanelApp childhood-onset dystonia panel), can find it.
- Single-variant or cascade testing is possible for relatives of a known family.
- Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat-expansion testing do not apply.

**Other tests:** no biomarkers, laboratory, EMG or EEG findings specific to this disease have been reported. A cognitive assessment is relevant.

**Differential diagnosis:** other adult-onset isolated focal or cervical dystonias and dystonic tremor (for example, GNAL- and THAP1-related forms; KEGG H00831 lists the dystonia genes), and essential tremor.

**Clinical criteria and screening:** there are no specific diagnostic criteria and no population screening.

## 11. Outcome and Prognosis

There are no data on survival, mortality, quality of life or prognostic markers. Clinically the disease is mild, focal, with late onset. There is no evidence it shortens life, but this has not been studied.

## 12. Treatment

- No treatment studies are specific to TSPOAP1. I did not retrieve any report of treatment response in family C.
- Standard treatment for focal dystonia would apply in principle: botulinum toxin injections, oral drugs, physiotherapy, and deep brain stimulation for refractory cases. None of these have been reported in DYT22AO.
- I did not verify NCIT terms.
- No gene, RNA or targeted therapies and no clinical trials were found.
- Because the mechanism is gain of function with excess Ca²⁺ entry, presynaptic CaV2 modulation is a hypothesis-level target only. It has not been tested.

## 13. Prevention

- Primary prevention is not possible.
- For families: genetic counseling about the 25% recurrence risk to siblings of an affected person, carrier testing, and the option of prenatal or preimplantation testing once the variants are known.
- There are no screening programs.

## 14. Other Species and Natural Disease

- No naturally occurring animal disease is reported. I did not search OMIA.
- The mouse orthologue is *Tspoap1*, MGI:2450877 ([MGI](https://www.informatics.jax.org/marker/MGI:2450877)).
- The glycine at position 1808 is described as conserved across species (PMID 33539324).
- Zoonotic transmission does not apply.

## 15. Model Organisms

**Mouse *Tspoap1* (Rimbp1) knockout** (PMID 33539324)
- Shows motor abnormalities reminiscent of dystonia, reduced Purkinje cell dendritic arborization, fewer cerebellar synapses and reduced neurotransmission.
- This models the **loss-of-function juvenile form, not DYT22AO**.

**Cellular model for the missense variant**
- Mouse neurons lacking all RIMBPs and RIMs, rescued with human or mouse RIMBP1 carrying G1808S.
- It reproduces the gain-of-function synaptic phenotype: larger Ca²⁺ transients and more release.

**Gaps**
- No knock-in mouse for G1808S has been reported, so neither the adult-onset motor phenotype nor the cognitive phenotype has been modelled in vivo.
- No iPSC, zebrafish or fly models were found.

---

### Key references
- Mencacci NE, et al. Biallelic variants in TSPOAP1, encoding the active-zone protein RIMBP1, cause autosomal recessive dystonia. *J Clin Invest.* 2021;131(7):e140625. **PMID 33539324**; PMCID PMC8011894. [PubMed](https://pubmed.ncbi.nlm.nih.gov/33539324/) · [JCI](https://www.jci.org/articles/view/140625) · [bioRxiv preprint](https://www.biorxiv.org/content/10.1101/2020.05.24.086215v1.full)
- OMIM [#620456](https://omim.org/entry/620456) · [clinical synopsis](https://www.omim.org/clinicalSynopsis/620456) · [*610764](https://omim.org/entry/610764) · [#620453 / #620456 comparison table](https://www.omim.org/clinicalSynopsis/table?mimNumber=620456,620453)
- [Disease Ontology DOID:0060967](https://disease-ontology.org/term/DOID:0060967) · [MedGen C5830658 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5830658/index.html) · [MGI OMIM:620456](https://www.informatics.jax.org/disease/OMIM:620456) · [KEGG H00831](https://www.kegg.jp/entry/H00831)
- Acuna C, et al. RIM-BPs mediate tight coupling of action potentials to Ca²⁺-triggered neurotransmitter release. *Neuron* 2015. [Link](https://www.cell.com/neuron/fulltext/S0896-6273(15)00721-7)
- [Genomics England PanelApp: TSPOAP1](https://panelapp.genomicsengland.co.uk/panels/847/gene/TSPOAP1/) · [Human Protein Atlas: TSPOAP1](https://www.proteinatlas.org/ENSG00000005379-TSPOAP1/summary/gene) · [Atlas of Genetics and Cytogenetics in Oncology: TSPOAP1](https://atlasgeneticsoncology.org/gene/78578/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 1 |
| On topic | 1 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33539324` *(abstract only)*: "did not observe any homozygous, rare TSPOAP1 missense variant located within any of the 3 functionally relevant SH3 domains in both in-house exomes and gnomAD"
  - closest text in source: "Here, we describe homozygous frameshift, nonsense, and missense variants in TSPOAP1, which encodes the active-zone RIM-binding protein 1 (RIMBP1), as a genetic cause of autosomal recessive dystonia in 7 subjects from 3 unrelated families"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 10 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0060967` (7 mentions)
- `DOID:0060966` (1 mention)
- `MGI:2450877` (3 mentions)
- `OMIM:620456` (3 mentions)

4 of 10 terms resolved to a current term; the rest could not be looked up either way.