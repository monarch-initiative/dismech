---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T20:36:12.503300'
end_time: '2026-12-09T20:38:44.566827'
duration_seconds: 152.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: COL6A3-Related Dystonia
  mondo_id: MONDO:0014627
  category: Mendelian
  causal_genes: COL6A3
  omim_id: OMIM:616411
  synonyms: dystonia type 27; COL6A3 dystonic disorder; dystonic disorder caused by
    mutation in COL6A3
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
  web_search_requests: 18
  num_turns: 24
  total_cost_usd: 0.8523479650000001
  session_id: 291d8263-94d8-47c9-9eae-550a6cc3edc2
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 26
  assistant_text_blocks: 2
citation_count: 22
reference_validation:
  total_references: 9
  verified: 6
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:26872670
  quotes_not_checkable: 2
  relevance_assessed: 6
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 10
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 8
  not_configured: 1
  not_configured_terms:
  - ORPHA:464440
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** COL6A3-Related Dystonia
- **MONDO ID:** MONDO:0014627 (if available)
- **Causal gene(s):** COL6A3
- **OMIM:** OMIM:616411
- **Synonyms:** dystonia type 27; COL6A3 dystonic disorder; dystonic disorder caused by mutation in COL6A3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **COL6A3-Related Dystonia** covering all of the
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

Still gathering sources: I'm pulling the abstracts of the main COL6A3–dystonia papers and the curation records next.

# COL6A3-related dystonia (DYT27; MONDO:0014627): research report

**How this report was built:** Direct page fetches from PubMed, OMIM and PanelApp all failed (the proxy refused the connections), so every claim below comes from web-search results that showed indexed abstracts, PMC tables and database records. Quoted text is the wording those search results gave, not text checked against the full papers. Where nothing could be found, the section says so.

**Scope:** This report covers the disease named by MONDO:0014627 and OMIM #616411, Dystonia 27 (DYT27). Its causal gene is **COL6A3**, which encodes the α3 chain of collagen VI. It sits at 2q37.3 and has gene OMIM 120250 and HGNC:2213 (COL6A3). It does not cover the COL6A3-related muscle diseases (collagen VI myopathies), except where they are needed for differential diagnosis.

---

## 1. Disease information

**Overview.** OMIM describes DYT27 as "an autosomal recessive neurologic disorder characterized by onset of segmental isolated dystonia, with the condition mainly affecting the craniocervical region and upper limbs" in the first two decades of life. The dystonia may be tremulous, causing head or hand tremor ([OMIM 616411 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/616411); [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/sortByFrequency/12284)).

The disorder was first described by Zech et al. in 2015 (PMID 26004199). Whether COL6A3 truly causes it is **contested**; see the evidence status below.

**Identifiers**
| Resource | ID |
|---|---|
| MONDO | MONDO:0014627 (dystonia 27) |
| OMIM | #616411 (DYSTONIA 27; DYT27) |
| Orphanet | ORPHA:464440 (reported in cross-references) |
| MedGen | C4225336 |
| GARD | 17819 ([GARD json](https://rarediseases.info.nih.gov/assets/singles/17819.json)) |
| LOVD disease | #04426 ([LOVD](https://databases.lovd.nl/shared/diseases/04426)) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. It would fall under general dystonia codes, but no specific mapping was retrieved. |

**Synonyms:** dystonia 27; DYT27; DYT-27; COL6A3-associated dystonia; early-onset isolated dystonia caused by recessive COL6A3 mutations; COL6A3 dystonic disorder.

**Source of the information:** Everything comes from case and family reports and disease-level databases (OMIM, GenCC/ClinGen, PanelApp). No EHR or registry data exist.

**Evidence status of the gene–disease link**
- **ClinGen, via GenCC: "Limited."** The Congenital Myopathies GCEP first evaluated the link on 24 May 2021 and re-evaluated it on 25 Aug 2025 without changing the classification. The curators note "limited evidence to support this gene-disease relationship" and that the mechanism is unknown ([GenCC submission](https://search.thegencc.org/submissions/GENCC_000102-HGNC_2213-MONDO_0014627-HP_0000007-GENCC_100004)).
- **Lohmann et al., J Neurol 2016 (PMID 26872670), argued against causality.** They wrote that "the relatively high frequency of homozygous carriers of reported mutations in publically available databases calls a causal role for COL6A3 in isolated dystonia into question" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/26872670/); [Springer](https://link.springer.com/doi/10.1007/s00415-016-8046-y)).
- **Genomics England PanelApp** records the dissent ("do not support a pathogenic role of compound heterozygous COL6A3 mutations in dystonia") and notes that OMIM and Gene2Phenotype still list the association ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/847/gene/COL6A3)).

---

## 2. Etiology

- **Causal factors:** Biallelic (mostly compound heterozygous) COL6A3 variants are proposed as the cause.
  - Zech et al. found this in three German families, writing that "all recessive mutation carriers demonstrated early-onset segmental isolated dystonia without muscular disease" and that "loss-of-function mutations affecting a specific region of COL6A3 cause recessive isolated dystonia with underlying neurodevelopmental deficits" (PMID 26004199; [PubMed](https://pubmed.ncbi.nlm.nih.gov/26004199/); [PMC4457951](https://pmc.ncbi.nlm.nih.gov/articles/PMC4457951)).
- **Genetic risk factors:**
  - Biallelic COL6A3 variants. The original families each carried at least one allele in exon 41.
  - No modifier genes or GWAS loci have been reported.
- **Environmental risk factors:** None reported.
- **Protective factors:** None reported, genetic or environmental.
- **Gene–environment interactions:** None reported. No CTD or GxE data specific to DYT27 were found.

---

## 3. Phenotypes

The phenotype data come from about 7 published patients up to 2020 (PMID 32037012), plus single later cases (PMID 37082441). Frequencies are therefore qualitative.

| Phenotype | HPO term | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Dystonia (isolated, segmental) | HP:0001332 (Dystonia) | Childhood to early adulthood | All carriers in the original series | PMID 26004199 |
| Cervical dystonia / torticollis (a common first site) | HP:0000473 (Torticollis); "cervical dystonia" is an HPO synonym | Childhood, adolescence or early adulthood | Frequent first presentation | Jochim et al. 2016 ([TUM](https://mediatum.ub.tum.de/1322471)); [MedGen/HPO](https://ncbi.nlm.nih.gov/medgen/C0079352) |
| Writer's cramp / upper-limb dystonia | HP:0002356 (Writer's cramp) | Childhood to early adulthood | Frequent first presentation | Jochim 2016; [MedGen C0154676](https://ncbi.nlm.nih.gov/medgen/C0154676) |
| Oromandibular dystonia | HP:0012048 (Oromandibular dystonia) | Variable | Present in some carriers (Zech Table 1) | [PMC4457951 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4457951/table/tbl1) |
| Laryngeal dystonia | No HPO ID retrieved | Variable | Present in some carriers | Zech Table 1 |
| Dystonic tremor of the head or hands | HP:0001337 (Tremor) | Variable | "may be tremulous" | OMIM 616411 |
| No muscle disease | — | — | Distinguishes DYT27 from collagen VI myopathies | PMID 26004199 |

- **Pattern:** Jochim et al. describe "an autosomal-recessive entity characterized clinically by an early symptom onset with variable distribution," with "interindividual heterogeneity of distribution and severity" (Mov Disord 2016;31(5):747–750; PMID not retrieved).
- **Age at onset:** In the 2020 review of seven patients, median onset was 22 years (range 6–61) (PMID 32037012; [UniProt citation](https://uniprot.org/citations/32037012)).
- **Quality of life:** No disease-specific data. No EQ-5D or SF-36 studies were found.

---

## 4. Genetic and molecular information

- **Gene:** COL6A3, HGNC:2213 (COL6A3), 2q37.3. It encodes the α3(VI) chain of the collagen VI heterotrimer, GO:0005589 (collagen type VI trimer). Per the GO definition, α1(VI), α2(VI) and α3(VI) chains assemble into beaded fibrils ([AmiGO](https://browser.planteome.org/amigo/term/GO:0005589)).

**Variants reported in the original families** (Zech 2015, [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4457951/table/tbl2) and [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4457951/table/tbl1)):

| Family | Allele 1 | Allele 2 |
|---|---|---|
| F1 | c.9128G>A p.(Arg3043His), exon 41, missense | c.9245C>G p.(Pro3082Arg), exon 42, missense |
| F2 | c.8966−1G>C, canonical splice site; skips exon 41, giving an in-frame deletion p.(Val2989_Lys3077delinsGlu) | c.7502G>A p.(Arg2501His), exon 36 |
| F3 | c.8966−1G>C (same as F2) | c.7660G>A p.(Ala2554Thr), exon 36 |

**Later reports**
- **2020 case (PMID 32037012):** an 8-year-old boy with compound heterozygous variants "in exon 10 and exon 12." PanelApp Australia lists these as p.Gly1517Ser and p.Pro1894Leu ([PanelApp AU](https://panelapp-aus.org/panels/290/gene/COL6A3/)). The exon numbering and the protein positions do not obviously match, so check them against the primary paper.
- **Chinese cervical dystonia cohort (Wu et al., Front Neurol 2023; PMID 37082441; [PMC10110855](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10110855/)):** whole-exome sequencing of 45 patients found 7 candidate COL6A3 variants in 18 patients. One patient was compound heterozygous; the paper reports a "novel deleterious compound heterozygous mutation." Five other missense variants were also listed: c.958G>A p.(Ala320Thr), c.1478T>C p.(Val493Ala), c.1597C>T p.(Arg533Cys), c.1762G>A p.(Asp588Asn) and c.4912G>A p.(Ala1638Thr). The nomenclature in the full text is internally inconsistent.
- **Hungarian focal dystonia cohort (Salamon et al., IJMS 2023; [PMC10341391](https://pmc.ncbi.nlm.nih.gov/articles/PMC10341391)):** 29 COL6A3 variants in 36 of 121 patients. One heterozygous p.(Gln2245Ter) was rated likely pathogenic, but the authors considered it "unlikely to be disease-causing" because only one allele was found.

**Classification and population frequency**
- ClinVar holds VUS and other entries for "Dystonia 27" ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Dystonia%2027/gene/COL6A3/uncertain%20significance)). No variant-level counts were retrieved.
- Lohmann 2016 sequenced exons 41 and 42 in 955 patients. They found homozygous carriers of the reported variants in public databases, which argues against full penetrance or pathogenicity (PMID 26872670). No specific gnomAD frequencies were retrieved.

**Variant origin and functional effect**
- **Origin:** germline.
- **Proposed effect:** loss of function of a specific C-terminal region (exon 41). In the authors' words, "loss-of-function mutations affecting a specific region of COL6A3" (PMID 26004199). Dominant-negative and gain-of-function effects have not been shown.

**Other genetic topics**
- **Modifier genes:** none known.
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none reported.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported. These do not appear to apply to a proposed Mendelian disorder.

---

## 6. Mechanism and pathophysiology

**Causal chain (proposed):**
1. Biallelic germline COL6A3 variants, with at least one allele in exon 41 or the C-terminal region (human genetics, PMID 26004199), **lead to** loss of function of a specific α3(VI) region. In F2 and F3 this is an exon-41-skipping in-frame deletion. The functional loss is inferred from zebrafish modelling, not measured in patient tissue.
2. Loss of that C-terminal region **results in** a neuronal defect rather than a defect in extracellular-matrix deposition:
   - In zebrafish, knocking down the exon-41 ortholog caused "deficits in axonal outgrowth" (motor-neuron pathfinding errors).
   - Knocking down other exons instead "phenocopied collagen deposition mutants" (body curvature) (PMID 26004199; ZFIN ZDB-PUB-150526-6).
   - **Branch:** non-exon-41 loss of function affects matrix deposition, which in humans is associated with muscle disease; that link is inferred.
3. In mice, Col6a3 expression is highly restricted, including a cluster in the basal pontine nuclei (BPN), a motor-control hub. COL6A3 interacts with the cannabinoid receptor 1 (CB1R) complex in a manner that depends on its C-terminal domain (CTD) (Lam et al., J Neurosci 2022;42(8):1557–1573; PMID 34965974; [Helmholtz repository](https://push-zb.helmholtz-munich.de/deliver.php?id=35735)).
4. In Col6a3 CTD-truncation mice, losing the CTD **leads to** deficient endocannabinoid signalling and "impaired homeostasis of excitatory input to the basal pontine nuclei" (mouse; PMID 34965974).
5. Abnormal plasticity in this motor circuit **results in** a "recessive dystonia-like phenotype in both sexes" in mice. By extension, it is proposed to cause early-onset segmental dystonia in humans; this extrapolation is inferred.
6. In the same mice, a CB1R agonist "normalized" the synaptic input and improved motor performance (PMID 34965974). This shows the circuit defect is reversible downstream (mouse only).

**Checklist detail**
- **Pathways:** endocannabinoid / CB1R signalling (mouse) and collagen VI extracellular-matrix assembly.
- **Cell-level processes:** axonogenesis and axon guidance (zebrafish), and synaptic plasticity (mouse).
- **Protein dysfunction:** a region-specific loss of function in the α3(VI) CTD.
- **Cell types:** neurons, specifically spinal motor neurons in zebrafish and BPN neurons in mouse. CL and UBERON terms were not looked up, so none are given.
- **Metabolic, immune and tissue-damage mechanisms:** none reported.
- **Omics, single-cell, CRISPR screens:** no DYT27-specific data found.

---

## 7. Anatomical structures affected

- **Clinical (human):** a nervous-system disorder showing up in the craniocervical muscles (neck, jaw, larynx) and the upper limbs. The dystonia is segmental, with variable distribution and possible asymmetry. Lateralization has not been systematically described.
- **Model evidence:**
  - Mouse: basal pontine nuclei (PMID 34965974); Col6a3 messenger RNA is detectable throughout the adult mouse brain (PMID 26004199).
  - Zebrafish: motor axons (PMID 26004199).
- **Subcellular:** extracellular matrix, collagen type VI trimer GO:0005589 (collagen type VI trimer).
- **Muscle:** not affected ("without muscular disease").

---

## 8. Temporal development

- **Onset:** usually childhood to early adulthood, but the range is 6–61 years with a median of 22 (PMID 32037012). Onset is insidious, often focal (neck or hand) at first.
- **Progression:** may spread to a segmental distribution, as seen in the original German cohort (Jochim 2016). No natural-history study exists.
- **Course:** chronic and lifelong.
- **Remission:** none reported.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance) (OMIM; GenCC). PanelApp now tags the gene as both monoallelic and biallelic.
- **Penetrance:** probably incomplete or uncertain. Homozygous carriers of the reported variants exist in population databases (PMID 26872670).
- **Expressivity:** variable in distribution and severity (Jochim 2016).
- **Anticipation, mosaicism, founder effects:** none reported.
- **Consanguinity:** the reported families were compound heterozygous, so consanguinity is not a feature.
- **Prevalence:** fewer than about 10 well-documented patients. GARD's figure of "~1,000 US cases" is an unexplained estimate and should not be relied on.
- **Populations:** German (3 families), Chinese (1), and an index case from the 2020 report whose origin was not retrieved.
- **Sex ratio and carrier frequency:** not available.

---

## 10. Diagnostics

- **Clinical diagnosis:** recognising isolated dystonia using the standard consensus dystonia classification. No disease-specific criteria exist.
- **Laboratory, imaging, electrophysiology and biopsy:**
  - No disease-specific biomarkers.
  - Muscle disease is absent clinically, which helps separate DYT27 from collagen VI myopathies.
  - No imaging findings were reported.
- **Genetic testing:**
  - Multigene dystonia panels or exome sequencing; COL6A3 is on the PanelApp dystonia panels for England and Australia.
  - Because COL6A3 has many exons and many rare benign variants, confirm two alleles *in trans* by parental or segregation testing.
  - Interpret variants with caution given the "Limited" ClinGen classification.
  - Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion tests are not applicable.
- **Differential diagnosis:**
  - Other isolated dystonias (TOR1A, THAP1, GNAL, ANO3), which are dominant.
  - COL6A3-related Bethlem/Ullrich myopathies, which present with muscle weakness and contractures (the contrast is noted in PMID 26004199).
- **Screening:** no newborn or population screening. Cascade testing of siblings is possible.

---

## 11. Outcome and prognosis

- **Survival:** no data. Isolated dystonia is not expected to shorten life, but this has not been studied for DYT27.
- **Morbidity:** disability from cervical, laryngeal and hand dystonia. No quality-of-life or prognostic biomarker data.

---

## 12. Treatment

The only human treatment evidence is a case series of seven patients (PMID 32037012).

- **Drug therapy:**
  - Most patients responded to **trihexyphenidyl**, an anticholinergic, and **botulinum toxin injections**.
  - **Tetrabenazine** and **levodopa** were ineffective.
  - NCIT and CHEBI terms were not looked up, so none are given.
- **Experimental:**
  - CB1R agonists improved motor performance in Col6a3 CTD-truncation mice (PMID 34965974). This is preclinical only.
  - No NCT trials were identified.
  - No gene, RNA or cell therapies exist.
  - Pharmacogenomic data: none.
- **Supportive care:** physiotherapy and standard dystonia care, including deep brain stimulation. No DYT27-specific outcome data were found.

---

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counselling:** autosomal recessive recurrence risk is 25% for siblings when two pathogenic alleles are confirmed, with the caveat that pathogenicity is uncertain.
- **Prenatal or preimplantation testing:** theoretically possible but questionable given the evidence level.

---

## 14. Other species / natural disease

No naturally occurring COL6A3 dystonia has been found in animals. No OMIA entry was retrieved. NCBI Taxon and ortholog Gene IDs were not looked up.

---

## 15. Model organisms

| Model | Type | Human features reproduced | Limitations | Reference |
|---|---|---|---|---|
| Zebrafish, exon-specific morpholino knockdown | Transient knockdown | Exon-41 knockdown → motor-axon pathfinding deficits; other exons → collagen-deposition-like body curvature | Morpholino artefacts; embryonic only; no dystonia read-out | PMID 26004199 (ZFIN ZDB-PUB-150526-6) |
| Mouse Col6a3 CTD-truncation ("Col6a3CTT") | Knock-in truncation | Recessive dystonia-like motor phenotype in both sexes; abnormal BPN synaptic input; rescued by CB1R agonist | Mouse "dystonia-like" behaviour is only a proxy; it models a truncation, not the patient missense or splice alleles | PMID 34965974 |
| Mouse Col6a1-null | Knockout (a different collagen VI chain) | Behavioural abnormalities and lower brain dopamine and serotonin | Not a dystonia model; different gene | Retrieved via search; no PMID |

---

## Key references (PMIDs as retrieved)

- **PMID 26004199:** Zech M et al. Am J Hum Genet 2015;96(6):883–893. The discovery paper.
- **Jochim A et al.** Mov Disord 2016;31(5):747–750. The clinical phenotype paper; PMID not retrieved.
- **PMID 26872670:** Lohmann K et al. J Neurol 2016;263:730–734. Argues against causality.
- **PMID 32037012:** New case report and literature review, 2020. Source of the treatment-response data.
- **PMID 37082441:** Wu R et al. Front Neurol 2023. Chinese cervical dystonia cohort.
- **PMC10341391:** Salamon et al. IJMS 2023. Hungarian focal dystonia cohort.
- **PMID 34965974:** Lam DD et al. J Neurosci 2022. Col6a3 CTD-truncation mouse and the CB1R mechanism.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 6 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26872670` *(abstract only)*: "the relatively high frequency of homozygous carriers of reported mutations in publically available databases calls a causal role for COL6A3 in isolated dystonia into question"
  - closest text in source: "In conjunction with the relatively high frequency of homozygous carriers of reported mutations in publically available databases, our data call a causal role for variants in COL6A3 in isolated dystonia into question."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s00415-016-8046-y`: "the relatively high frequency of homozygous carriers of reported mutations in publically available databases calls a causal role for COL6A3 in isolated dystonia into question"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC4457951`: "loss-of-function mutations affecting a specific region of COL6A3 cause recessive isolated dystonia with underlying neurodevelopmental deficits"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 10 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 8 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:464440` (1 mention)

8 of 10 terms resolved to a current term; the rest could not be looked up either way.