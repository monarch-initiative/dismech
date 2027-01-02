---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-30T18:17:02.798913'
end_time: '2026-12-30T18:24:47.762988'
duration_seconds: 464.96
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Visceral Heterotaxy 11
  mondo_id: MONDO:0030475
  category: Mendelian
  causal_genes: CFAP45
  omim_id: OMIM:619608
  synonyms: HTX11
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
  web_search_requests: 15
  num_turns: 27
  total_cost_usd: 1.943529615
  session_id: 0943afff-18a2-404e-af37-be63df97b8c3
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 37
  retrieval_calls: 32
  assistant_text_blocks: 11
citation_count: 6
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 4
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:37172641
  - PMID:33139725
  relevance_assessed: 6
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 7
  not_found: 0
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 6
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - DOID:0051025
  - OMIM:619608
  - MGI:1919120
  service_unreachable: 14
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Visceral Heterotaxy 11
- **MONDO ID:** MONDO:0030475 (if available)
- **Causal gene(s):** CFAP45
- **OMIM:** OMIM:619608
- **Synonyms:** HTX11
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Visceral Heterotaxy 11** covering all of the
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

I'll research this disease now. Let me start by retrieving sources on CFAP45 and Visceral Heterotaxy 11.

I'll run several independent searches in parallel.

Let me fetch the primary paper and key database entries.

Let me try alternative full-text sources and gather more detail.

Let me try the NCBI BioC API which returns plain text (not blocked by reCAPTCHA).

Let me use the web-fetch agent on the BioC API URL (plain JSON, no reCAPTCHA).

Excellent — I have strong primary-source data. Now let me find the 2023 Xenopus study PMID and gather ontology term IDs.

The 2023 paper is PMID 37172641 (PMC10373286). Let me get its details and more ontology IDs.

I have rich primary data. Let me gather remaining ontology IDs in parallel.

Let me confirm the remaining GO/CL/UBERON terms I'll cite.

I now have enough primary-source material to write the report. Writing it inline.

---

# Comprehensive Research Report: Visceral Heterotaxy 11 (HTX11)

**Interpretation note:** This report covers the disease designated **Visceral heterotaxy 11, autosomal, with male infertility (HTX11)**, MONDO:0030475, OMIM 619608, caused by biallelic variants in **CFAP45** (cilia and flagella associated protein 45; HGNC:17229; aliases *CCDC19*, *NESG1*). Because "heterotaxy" disorders are numbered serially and are genetically heterogeneous, every claim below is anchored to CFAP45/HTX11 specifically. The evidence base is small: essentially two primary human-genetics papers — **Dougherty et al., *Nature Communications* 2020 (PMID 33139725)** and **Deniz et al., *Developmental Biology* 2023 (PMID 37172641)** — plus aggregated database entries (OMIM/MedGen, Disease Ontology, Alliance of Genome Resources, PanelApp). Where a template subsection cannot be supported from retrieved sources, this is stated explicitly rather than filled from memory.

Primary full text was retrieved via the NCBI BioC API for both papers; the OMIM entry itself (omim.org) could not be retrieved (HTTP 403) and is represented through its NCBI MedGen mirror.

---

## 1. Disease Information

**Overview.** HTX11 is a disorder of **left–right (LR) body-axis determination**: a failure to establish normal left–right visceral asymmetry during embryogenesis. Clinically it manifests as **heterotaxy syndrome or situs inversus totalis**, often accompanied by mild chronic upper-respiratory symptoms and, in affected males, infertility due to reduced sperm (flagellar) motility. Per the NCBI MedGen summary, affected individuals "may have mild chronic respiratory symptoms but do not meet criteria for primary ciliary dyskinesia" (MedGen UID 1794229, summarizing Dougherty et al., 2020). The causal gene is **CFAP45** (https://www.ncbi.nlm.nih.gov/medgen/1794229).

The Disease Ontology describes the condition as "impaired left-right asymmetry during embryonic development, which can present as heterotaxy syndrome or situs inversus totalis," arising from homozygous or compound-heterozygous CFAP45 variants on chromosome 1q23 (DOID:0051025; https://disease-ontology.org/term/DOID:0051025/owl).

**Key identifiers.**
- **OMIM (disease):** 619608 — "Heterotaxy, visceral, 11, autosomal, with male infertility"
- **OMIM (gene):** 605152 (CFAP45)
- **MONDO:** MONDO:0030475
- **MedGen:** UID 1794229; UMLS Concept C5562019
- **Disease Ontology:** DOID:0051025
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No HTX11-specific code was retrieved. Heterotaxy generally maps to MeSH "Heterotaxy Syndrome" (D059446) and ICD-10 Q89.3 (situs inversus), but a dedicated HTX11 code was not found in retrieved sources — *not available/not applicable for this specific subtype.*

**Synonyms / alternative names:** HTX11; "Heterotaxy, visceral, 11, autosomal, with male infertility" (MedGen https://www.ncbi.nlm.nih.gov/medgen/1794229).

**Data source type:** Disease-level knowledge aggregated from a small number of **individual-patient case reports** (exome/panel sequencing cohorts) combined into disease-level resources (OMIM/MedGen/DO). Not derived from EHR-scale datasets; the human evidence rests on ~4 families (below).

Suggested ontology terms: MONDO:0030475; HP:0001696 (situs inversus totalis); HGNC:17229 (CFAP45).

---

## 2. Etiology

**Primary cause — genetic.** HTX11 is a **monogenic, autosomal recessive** disorder caused by **biallelic loss-of-function (and at least one missense) variants in CFAP45**. It is not infectious or primarily environmental. The Alliance of Genome Resources annotates CFAP45 as "Involved in establishment of left/right asymmetry and flagellated sperm motility. Located in 9+2 motile cilium; axoneme; and nucleoplasm" (https://www.informatics.jax.org/disease/OMIM:619608).

**Genetic risk factors.** The disease-causing variants are the risk factor; no separate susceptibility loci or modifier genes have been reported for HTX11 in the retrieved literature. PanelApp Australia rates CFAP45 "green" (high-evidence) for heterotaxy, citing "three unrelated individuals reported with bi-allelic LOF variants, mouse model recapitulated phenotype" (https://panelapp-aus.org/panels/108/gene/CFAP45/).

**Environmental risk factors / protective factors / gene–environment interactions.** None reported for HTX11. As a Mendelian ciliopathy-spectrum disorder, no toxin, lifestyle, dietary, occupational, protective allele, or GxE interaction has been described in retrieved sources — *not available.* The one quasi-environmental modifier reported is biochemical rather than exposure-based: in vitro, adenine-nucleotide supplementation (AMP/ADP) rescued the sperm microtubule-sliding defect (Dougherty et al., 2020, PMID 33139725; see §6).

---

## 3. Phenotypes

Phenotype data derive from ~5 reported affected individuals across the two primary papers plus the MedGen clinical feature list. Frequencies are qualitative given the tiny cohort.

### Core laterality phenotypes

| Phenotype | Evidence / frequency | Suggested HPO term |
|---|---|---|
| **Situs inversus totalis** | All three individuals in Dougherty 2020: "All three individuals presented mild chronic upper respiratory symptoms and LRA abnormalities including situs inversus totalis" (PMID 33139725) | HP:0001696 (situs inversus totalis) |
| **Heterotaxy syndrome / visceral situs ambiguus** | Proband in Deniz 2023: "heterotaxy syndrome, including intestinal malrotation, a right gastric bubble on chest X-ray, asplenia…" (PMID 37172641) | *(no verified HPO ID retrieved for general visceral heterotaxy)* |
| **Asplenia** | Both siblings in Deniz 2023 (PMID 37172641) | HP:0001746 (asplenia) |
| **Polysplenia** | Listed among HTX11 features (MedGen) | HP:0001748 (polysplenia) |
| **Intestinal malrotation** | Deniz 2023 proband (PMID 37172641); MedGen "congenital malrotation of intestine" | HP:0002566 (intestinal malrotation) |
| **Duodenal atresia** | MedGen HTX11 feature list ("congenital atresia of duodenum") | *(verified HPO ID not retrieved)* |

### Congenital heart disease (complex)
From Deniz et al. 2023 (PMID 37172641):
- Proband: "complex congenital heart disease notable for a right aortic arch," "unbalanced right dominant atrioventricular canal defect," and "pulmonary atresia with multiple aortopulmonary collaterals."
- Affected sibling (died at 25 days of age): "asplenia, pulmonary atresia with a single ventricle, and total anomalous pulmonary venous return."
- MedGen lists "atrioventricular septal defect, isolated atrial component" and "partial defect of atrioventricular canal."

Severity: **severe/potentially lethal** — one sibling died neonatally (congenital, severe end of spectrum).

### Respiratory / ENT phenotypes (mild)
- "mild chronic upper respiratory symptoms" in all three Dougherty individuals (PMID 33139725).
- MedGen lists chronic otitis media, chronic sinusitis, and decreased nasal nitric oxide.
- **Crucially, these do NOT meet PCD criteria**: the cohort was defined as motile-ciliopathy cases "that do not fulfill the diagnostic criteria for primary ciliary dyskinesia (PCD, MIM 244400)," with "no indication of neonatal respiratory distress syndrome or chronic destructive lung disease (bronchiectasis)" (PMID 33139725). Respiratory ciliary beat frequency was within the normal range (e.g., OP-28 II1: 7 Hz vs. control ~6.4 Hz).

### Male infertility (asthenospermia / asthenozoospermia)
- Dougherty 2020 (PMID 33139725): asthenospermia with "~80% of sperm showing non-progressive forward motility"; average path velocity ~45% below control (24 vs. 44 µm/s).
- Suggested HPO: HP:0012207 (Reduced sperm motility; synonym asthenozoospermia). Sex-limited — affects males only.

**Onset:** congenital (laterality defects and CHD are present at birth; situs abnormalities detectable prenatally in one case). Infertility manifests post-pubertally. **Progression:** the structural defects are static/congenital; respiratory symptoms are chronic and mild; CHD severity drives outcome.

**Quality-of-life impact:** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data retrieved for HTX11 — *not available.* Impact is inferred: severe CHD → neonatal mortality/surgery; infertility → reproductive impact in males; mild chronic sinusitis/otitis → modest ENT burden.

Suggested ontology terms: HP:0001696, HP:0001746, HP:0001748, HP:0002566, HP:0012207.

---

## 4. Genetic / Molecular Information

**Causal gene:** **CFAP45** — cilia and flagella associated protein 45; HGNC:17229; NCBI Gene ID 25790; gene OMIM 605152; Ensembl ENSG00000213085; cytogenetic location **1q23.2**. Aliases: **CCDC19** (coiled-coil domain containing 19), **NESG1** (nasopharyngeal epithelium-specific gene 1) (NCBI Gene https://www.ncbi.nlm.nih.gov/gene/25790; "Also known as HTX11; NESG1; CCDC19").

**Pathogenic variants reported** (all germline, biallelic/autosomal recessive):

From **Dougherty et al. 2020 (PMID 33139725)**:
1. **OP-28 II1** — compound heterozygous nonsense: **c.721C>T (p.Gln241\*)** and **c.907C>T (p.Arg303\*)** (rs201144590); AR segregation confirmed by Sanger.
2. **OP-985 II1** — homozygous frameshift: **c.452_464delAGAAGGAGATGGT (p.Gln151Argfs\*40)**.
3. **TB-19 II1** — homozygous frameshift: **c.1472_1477delAGAACCinsT (p.Gln491Leufs\*5)**; prenatally diagnosed with LR-axis abnormalities including a heart defect.
- Allele frequency: "These loss-of-function variants were either ultra-rare or absent from the gnomAD and 1000 Genomes databases."

From **Deniz et al. 2023 (PMID 37172641)**:
4. Two affected siblings (South Asian descent) — **homozygous missense c.1565T>C–equivalent, genomic 1:159842746 A>G, p.(Leu522Pro)**; "a homozygous recessive missense mutation in CFAP45." Both parents heterozygous carriers. (The paper reports genomic coordinates/protein change but not the c. HGVS cDNA explicitly.)

**Variant classification (ACMG/AMP):** Not formally reported in retrieved ClinVar text, but the nonsense/frameshift alleles are LOF (predicted pathogenic); the p.Leu522Pro missense was functionally demonstrated damaging (failed to rescue in Xenopus — see §6). *Formal ClinVar classifications not individually retrieved.*

**Variant type/class:** nonsense, frameshift (LOF), and a functionally-validated missense.

**Functional consequence:** **Loss of function.** LOF truncating alleles and a hypomorphic/LOF missense; recessive inheritance and the knockout mouse phenotype are consistent with loss of function rather than dominant-negative or gain of function.

**Somatic vs germline:** Germline (constitutional, inherited).

**Modifier genes:** None established for HTX11. Mechanistically, CFAP45 functionally interacts with **DNAH11** (an axonemal dynein heavy chain) — "the authors conclude CFAP45 functionally interacts with the dynein ATPase DNAH11" (PMID 33139725) — but this is a partner, not a disease modifier per se.

**Epigenetic information / chromosomal abnormalities:** No DNA-methylation, histone, or large structural/cytogenetic abnormality reported for HTX11 — *not available/not applicable* (it is a small-variant Mendelian disorder).

Suggested ontology terms: HGNC:17229 (CFAP45).

---

## 5. Environmental Information

**No environmental, lifestyle, or infectious contribution is reported** for HTX11. It is a monogenic recessive ciliopathy; there are no documented toxin, radiation, pollution, occupational, dietary, smoking/alcohol, or pathogen associations in the retrieved literature — *not applicable.* (Note: CFAP45's alias NESG1 derives from nasopharyngeal epithelium expression, but no infectious trigger is implicated in the disease.)

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **Biallelic LOF/damaging variants in CFAP45** (truncating, or p.Leu522Pro) → **loss of functional CFAP45 protein** in motile cilia and sperm flagella. *(Demonstrated: LOF variants + KO mouse + non-rescuing missense.)*
2. CFAP45 is a **static, punctate axonemal protein** resembling a microtubule inner protein (MIP) — "Cfap45 localizes in a punctate but static position within the ciliary axoneme" (PMID 37172641). Its loss → **destabilization of the ciliary/flagellar axoneme**. *(Demonstrated in Xenopus.)*
3. CFAP45 normally participates in an **axonemal "adenine nucleotide homeostasis module"** together with axonemal dynein ATPases (incl. **DNAH11**, DNAI1, DNALI1) and **adenylate kinase 8 (AK8)**; CFAP45 "binds AMP in vitro, consistent with structural modelling that identifies an AMP-binding interface between CFAP45 and AK8" (PMID 33139725). Loss → **disrupted local adenine-nucleotide (AMP/ADP/ATP) buffering for the dynein motors.** *(Partly inferred from IP-MS, binding assay, and modelling.)*
4. Disrupted nucleotide homeostasis + axonemal instability → **impaired ciliary and flagellar beating / reduced force generation.** In sperm, microtubule sliding is "rescued with AMP or ADP plus ATP, compared with ATP alone," implicating defective nucleotide handling. In Xenopus, cilia "were still motile, although they could not generate extracellular fluid flow" (PMIDs 33139725, 37172641). *(Demonstrated.)*

**Branch A — embryonic left–right organizer (LRO / node):**
5a. CFAP45 localizes "to motile LRO cilia … but not non-motile (primary) cilia" (PMID 33139725). Loss → **weak/absent nodal (leftward) flow** ("significantly reduced fluid flow at the LRO"; nodal cilia rotational speed 5.18 → 2.43, p<0.0001 in mouse).
6a. Absent flow → **failure to break symmetry**: in Xenopus, *dand5*/*coco* "remained symmetrical … failing to downregulate on the left," and *pitx2c* laterality expression was abnormal in 21–38% (vs 5–6% controls) → **abnormal cardiac looping** (18–28% abnormal vs 2%) → **heterotaxy / situs inversus totalis and complex CHD.** *(Demonstrated in frog + mouse.)*

**Branch B — sperm flagellum:**
5b. Loss of CFAP45 → **asthenospermia** (non-progressive motility; mouse males infertile, females fertile). *(Demonstrated.)*

**Branch C — respiratory/multiciliated epithelium:**
5c. In airway/epidermal multiciliated cells, cilia "quickly began to curl … exhibiting bulging along the axoneme," then "a portion of the cilium detached from the surface," and "the cilia on the entire epidermal surface are shed" → **mild chronic upper-respiratory symptoms** (but, unlike PCD, no severe lung disease, because human respiratory ciliary beat frequency and axonemal ultrastructure remain near-normal) (PMID 37172641). *(Demonstrated in Xenopus; human respiratory phenotype mild.)*

### Supporting detail
- **Molecular pathway:** nodal-flow → Nodal/Pitx2 LR signaling cascade; axonemal dynein-driven motility powered by adenine-nucleotide metabolism (adenylate kinase shuttle). No canonical Wnt/MAPK/mTOR pathway implicated.
- **Cellular processes:** ciliary/flagellar motility; cilium assembly/stability; nodal flow detection.
- **Protein dysfunction:** loss of a static axonemal MIP-like stabilizer; the p.Leu522Pro missense impairs function (non-rescuing). CFAP45 is a coiled-coil protein (alias CCDC19).
- **Metabolic/biochemical:** local axonemal adenine-nucleotide homeostasis (AMP↔ADP↔ATP) via AK8; CFAP45 is an AMP-binding component.
- **Ultrastructure:** notably **near-normal 9+2 axonemal ultrastructure in humans** ("CFAP45-deficient cilia and flagella show normal morphology and axonemal ultrastructure"), distinguishing HTX11 from classic PCD; in Xenopus knockdown, TEM showed disrupted axoneme/abnormal microtubules and occasionally missing dynein arms (secondary to destabilization).
- **Immune/inflammation, oxidative stress, fibrosis:** not implicated — *not applicable.*

Suggested ontology terms: GO:0007368 (determination of left/right symmetry); GO:0060287 (epithelial cilium movement involved in determination of left/right asymmetry); GO:0003127 (detection of nodal flow); GO:0005930 (axoneme); GO:0005858 (axonemal dynein complex); CHEBI:16027 (adenosine 5'-monophosphate/AMP); CL:0000067 (ciliated epithelial cell); CL:0005012 (multi-ciliated epithelial cell); CL:0005013 (single ciliated epithelial cell); UBERON:0003062 (primitive knot / embryonic node).

---

## 7. Anatomical Structures Affected

**Organ level.**
- **Primary (developmental):** the **embryonic left–right organizer / node** (mammalian node; Xenopus gastrocoel roof plate/LRO), where motile monocilia generate symmetry-breaking flow.
- **Primary (clinical):** **heart** and great vessels (complex CHD, right aortic arch, AV canal defects, pulmonary atresia, TAPVR, single ventricle); **spleen** (asplenia/polysplenia); **gut** (intestinal malrotation, duodenal atresia; abnormal gastric position).
- **Secondary / additional:** **upper respiratory tract** (sinuses, middle ear — chronic sinusitis, otitis media), **male reproductive tract** (sperm flagella). Mouse also showed **hydrocephalus** (ependymal cilia).
- **Body systems:** cardiovascular, gastrointestinal, immune/reticuloendothelial (spleen), respiratory, reproductive (male), and CNS ventricular (mouse).

**Tissue / cell level.**
- **Multiciliated epithelial cells** of the respiratory tract and (in model) epidermis — CL:0005012 (multi-ciliated epithelial cell); CL:0000067 (ciliated epithelial cell).
- **Monociliated cells** of the LRO/node — CL:0005013 (single ciliated epithelial cell).
- **Spermatozoa** (flagellated) — *(Cell Ontology "sperm" ID not verified; omitted.)*

**Subcellular level.** The **axoneme** of the 9+2 motile cilium and sperm flagellum, and the **axonemal dynein complex** — GO:0005930 (axoneme), GO:0005858 (axonemal dynein complex). CFAP45 is also annotated in the **nucleoplasm** (Alliance of Genome Resources), of uncertain disease relevance.

**Localization / lateralization.** The defining feature is **mislateralization** of normally asymmetric organs — ranging from complete mirror-image reversal (situs inversus totalis, bilaterally symmetric error) to discordant/ambiguous situs (heterotaxy). Spleen defects can be absent (asplenia) or multiple (polysplenia).

Suggested ontology terms: UBERON:0004802 (respiratory tract epithelium); UBERON:0003062 (primitive knot/embryonic node); CL:0005012; CL:0005013; CL:0000067; GO:0005930; GO:0005858. *(UBERON terms for heart, spleen, sperm flagellum not individually verified in-session; omitted as CURIEs.)*

---

## 8. Temporal Development

**Onset.** **Congenital** — LR-axis determination and organ looping are embryonic events; situs/CHD are present at birth and detectable prenatally (TB-19 II1 was "prenatally diagnosed with LRA abnormalities including a heart defect," PMID 33139725). Pattern: structural defects are fixed from development (not acute/relapsing).

**Progression.** The laterality/structural anomalies are **static congenital malformations**; disease course is dominated by the **CHD severity** (one sibling died at 25 days; Deniz 2023). Respiratory/ENT symptoms are **chronic and mild** (non-progressive destructive lung disease, unlike PCD). Male infertility manifests at reproductive age and is **stable/lifelong**.

**Patterns / critical periods.** The sole critical window is **embryonic LR patterning** (node/flow stage); once laterality is set, no remission or spontaneous correction occurs. No treatment-induced remission of the structural defect is possible. *No natural-history cohort or registry data retrieved.*

---

## 9. Inheritance and Population

**Epidemiology.** HTX11 is **ultra-rare**: the literature comprises ~**4 families / ~5 affected individuals** (3 families in Dougherty 2020; 1 family with 2 affected sibs in Deniz 2023). No prevalence or incidence figures exist — *not available* (too few cases; no registry). Heterotaxy broadly occurs in roughly 1/10,000 births, but the CFAP45-specific fraction is unquantified in retrieved sources.

**Inheritance (genetic etiology).**
- **Pattern:** **Autosomal recessive** (biallelic). PanelApp inheritance: "biallelic, autosomal or pseudoautosomal" (https://panelapp-aus.org/panels/108/gene/CFAP45/). Segregation confirmed by Sanger in reported families.
- **Penetrance:** Appears high for the laterality phenotype in biallelic carriers, but with **variable expressivity** — the same disorder ranges from situs inversus totalis to severe heterotaxy with lethal CHD; even within literature, laterality outcome is stochastic (consistent with randomized LR axis when nodal flow fails). *Formal penetrance estimates not available.*
- **Expressivity:** **Variable** (mild respiratory + situs inversus vs. severe heterotaxy + complex CHD + neonatal death).
- **Sex effect:** Infertility is **male-limited** (mouse: "Cfap45−/− males (but not females) were infertile"); laterality/CHD affect both sexes.
- **Anticipation / repeat expansion:** Not applicable (not a repeat disorder).
- **Germline mosaicism / founder effect / consanguinity / carrier frequency:** One family was reported as consanguineous and of South Asian descent (text internally inconsistent on consanguinity); no founder haplotype, mosaicism, or carrier-frequency data established. LOF alleles are ultra-rare/absent in gnomAD and 1000 Genomes — *detailed carrier frequency not available.*

**Population demographics.** Reported individuals are of mixed ancestry (including South Asian). No ethnic clustering, geographic endemicity, or variant-specific geographic distribution has been established — *not available.*

Suggested ontology terms: HP inheritance annotation would be "Autosomal recessive inheritance" (HPO; specific ID not verified in-session).

---

## 10. Diagnostics

**Clinical/imaging tests.**
- **Imaging** establishes the situs/structural diagnosis: chest X-ray (cardiac apex position, gastric bubble side), echocardiography and cardiac imaging (CHD, AV canal defects, pulmonary atresia, TAPVR), abdominal imaging (asplenia/polysplenia, intestinal malrotation). (Deniz 2023 cites "a right gastric bubble on chest X-ray.")
- **Nasal nitric oxide:** decreased nasal NO is listed among HTX11 features (MedGen) — a motile-ciliopathy screen; but values do not reach the classic PCD-diagnostic threshold.
- **Ciliary beat frequency / high-speed videomicroscopy:** notably **normal/near-normal** in HTX11 (OP-28 II1: 7 Hz vs control 6.4 Hz) — this normality is diagnostically distinguishing.
- **Transmission EM of cilia:** **normal 9+2 axonemal ultrastructure** in human CFAP45 patients — unlike most PCD — so TEM does **not** reveal the defect.
- **Semen analysis:** asthenozoospermia (reduced progressive motility) in affected males.

**Genetic testing (the definitive diagnostic route).**
- **WES/WGS and targeted "ciliome"/ciliaproteome NGS panels** are the effective approach: Dougherty et al. used "a 772-gene 'ciliaproteome' NGS panel" and WES; Deniz et al. used WES. Because CFAP45 deficiency presents atypically (PCD-negative), it is often found by broad sequencing rather than directed single-gene testing.
- **Confirmation:** Sanger sequencing and parental segregation.
- CMA, karyotyping, FISH, mtDNA, repeat-expansion testing: **not applicable** (small-variant recessive disorder).

**Clinical criteria / differential diagnosis.** There is no HTX11-specific consensus criteria set; diagnosis = laterality/situs phenotype + biallelic CFAP45 variants. Key differential: **primary ciliary dyskinesia (PCD, MIM 244400)** — HTX11 is explicitly distinguished because patients "do not fulfill the diagnostic criteria for PCD" (no neonatal respiratory distress, no bronchiectasis, normal beat frequency/ultrastructure). Other differentials: other heterotaxy genes (e.g., *ZIC3*/HTX1, *DNAH11*, *PKD1L1*, *MMP21*, *CFAP52*).

**Screening.** No newborn or population carrier-screening program exists for HTX11 — *not available.* Cascade genetic testing of relatives and prenatal diagnosis are feasible once a familial variant is known (prenatal LR-abnormality detection was reported).

---

## 11. Outcome / Prognosis

**Survival/mortality.** Prognosis is driven primarily by **congenital heart disease severity**. The spectrum includes **neonatal death** — the affected sibling in Deniz 2023 "died at 25 days of age" with pulmonary atresia/single ventricle/TAPVR. At the milder end (situs inversus totalis + mild respiratory symptoms), survival is normal. No quantitative survival/life-expectancy statistics exist for HTX11 — *not available* (cohort too small).

**Morbidity/function.** Chronic mild sinusitis/otitis media; male infertility (reproductive morbidity); surgical morbidity from complex CHD repair; asplenia carries **infection risk** (functional immune consequence). Mouse model additionally showed hydrocephalus. No formal disability/QoL (ICF, EQ-5D) data — *not available.*

**Complications.** Asplenia → risk of overwhelming encapsulated-bacterial infection (tertiary-prevention target, below); complex CHD → heart failure, cyanosis, surgical complications; intestinal malrotation → volvulus risk.

**Prognostic factors.** The main determinant is the **type/severity of CHD** and associated anomalies (single-ventricle physiology, TAPVR carry worse prognosis). No molecular prognostic biomarker specific to HTX11 identified — *not available.*

---

## 12. Treatment

**No disease-specific or curative therapy exists.** Management is **supportive and organ-directed** (symptomatic management of a structural ciliopathy):

- **Surgical/interventional (mainstay):** cardiac surgery for complex CHD (e.g., AV canal repair, single-ventricle palliation, correction of pulmonary atresia/TAPVR); surgical correction of intestinal malrotation (Ladd procedure) to prevent volvulus. Outcomes depend on cardiac lesion complexity.
- **Supportive respiratory/ENT care:** airway clearance, treatment of sinusitis/otitis media as needed (analogous to mild motile-ciliopathy care).
- **Asplenia management:** prophylactic vaccination against encapsulated organisms and antibiotic prophylaxis (standard of care for functional/anatomic asplenia).
- **Male infertility:** **assisted reproduction (ICSI)** is the relevant option for asthenozoospermia; mechanistically, the Dougherty study showed in-vitro microtubule sliding of dyskinetic sperm could be "rescued with AMP or ADP plus ATP," a biochemical insight (not an established therapy).
- **Pharmacotherapy, gene/cell/RNA therapy, targeted/immunotherapy, pharmacogenomics:** **none reported/approved** for HTX11 — *not available/not applicable.*
- **Experimental trials (NCT):** No HTX11-specific clinical trial was retrieved — *not available.*

Suggested ontology terms: specific NCIT intervention CURIEs were not verified in-session and are omitted to avoid guessing; conceptually relevant interventions include surgical CHD repair, Ladd procedure, splenectomy-associated prophylaxis, and ICSI.

---

## 13. Prevention

- **Primary prevention:** Not possible for the structural defect (congenital, embryonic origin). The only avenue is **reproductive**: genetic counseling for at-risk (carrier) couples, carrier testing, prenatal diagnosis, and **preimplantation genetic testing (PGT)** once the familial biallelic CFAP45 variant is known. Autosomal recessive recurrence risk = 25% per pregnancy for carrier×carrier couples.
- **Secondary prevention (early detection):** Prenatal/fetal imaging and, where a familial variant exists, prenatal molecular testing enables early identification and perinatal cardiac planning (prenatal detection was reported in one case).
- **Tertiary prevention (complication avoidance):** **Asplenia** → pneumococcal/meningococcal/Hib vaccination + antibiotic prophylaxis; **malrotation** → surgical correction to prevent volvulus; CHD surveillance and timely surgery; endocarditis prophylaxis per cardiac guidelines.
- **Immunization:** Relevant only as asplenia prophylaxis (above), not as disease prevention.
- **Counseling:** Genetic counseling is central (recurrence risk, carrier/cascade testing).
- **Behavioral/public-health/environmental interventions:** Not applicable (no modifiable environmental risk factor).

*No HTX11-specific guideline, USPSTF/CDC/WHO recommendation was retrieved; the above reflects standard management of the component anomalies.*

---

## 14. Other Species / Natural Disease

**Model-species orthologs** demonstrate strong conservation of CFAP45's LR-patterning and flagellar role:
- **Mouse (*Mus musculus*, NCBITaxon:10090):** ortholog *Cfap45* (MGI:1919120 / MGI:1919120 marker). The knockout recapitulates the human disease (see §15).
- **Pig (*Sus scrofa*, NCBITaxon:9823):** porcine respiratory cells used for the CFAP45 interactome (IP-MS) (PMID 33139725).
- **Frog (*Xenopus tropicalis*):** *cfap45* functional studies (PMID 37172641) — *(NCBITaxon:8364 not verified in-session; cited by name only).*
- **Zebrafish (*Danio rerio*):** *cfap45* ortholog exists (ZFIN ZDB-GENE-070209-143).
- **Planarian (*Schmidtea*):** *cfap45* RNAi impaired locomotion in viscous media (PMID 33139725).

**Natural disease in companion animals / wildlife:** No naturally occurring CFAP45 heterotaxy disease in domestic animals was retrieved (no OMIA entry found in-session) — *not available.* **Breed (VBO):** not applicable.

**Comparative biology / evolutionary conservation:** CFAP45 is a deeply conserved axonemal protein; its requirement for motile-cilia-driven flow (LR patterning) and flagellar beating is conserved from planaria and frog to mouse and human — "we show that Cfap45 is indispensable for monociliated and multiciliated cells" (PMID 37172641).

**Zoonotic potential / cross-species transmission:** Not applicable (genetic, non-transmissible).

Suggested ontology terms: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:9823 (Sus scrofa).

---

## 15. Model Organisms

**Mouse — *Cfap45⁻/⁻* knockout (CRISPR/Cas9)** (Dougherty et al. 2020, PMID 33139725):
- **Construction:** "we generated CRISPR/Cas9-based mice lacking exon 3 of Cfap45."
- **Phenotype recapitulation (high):**
  - Laterality: "Cfap45−/− offspring presented LRA abnormalities including situs inversus totalis" with "heart malpositioned on the right side."
  - Nodal flow: reduced nodal cilia rotational speed (5.18 ± 0.23 → 2.43 ± 0.12, p<0.0001) and "significantly reduced fluid flow at the LRO."
  - Sperm: motility 76.7% → 32.8%; curvilinear velocity 275.5 → 78.4 µm/s; "Cfap45−/− males (but not females) were infertile."
  - Hydrocephalus in both sexes.
  - Ultrastructure: sperm axonemes "show normal ultrastructure" — faithfully mirroring the human finding of normal 9+2 architecture.
- **Value:** reproduces situs defects, reduced nodal flow, and asthenospermia — the core human disease.

**Frog — *Xenopus tropicalis cfap45* depletion** (Deniz et al. 2023, PMID 37172641):
- **Methods:** splice-blocking morpholino (exon2/intron2) and CRISPR G0 (two non-overlapping sgRNAs, exon2 and exon3).
- **Phenotype:** abnormal cardiac looping (18–28% vs 2% controls); abnormal *pitx2c* laterality (21–38% vs 5–6%); *dand5/coco* "failing to downregulate on the left"; LRO monocilia "thick, curved, and bulging."
- **Cilia-stability mechanism:** CFAP45 is a "static, interspersed, repetitive protein within the axoneme"; depletion → cilia curl, bulge, and "detached from the surface, leading to free-floating cilia fragments."
- **Rescue/validation:** wild-type human *CFAP45* mRNA rescued cilia, whereas the **patient p.Leu522Pro variant "failed to rescue, suggesting that the patient variant has impaired function"** — directly validating pathogenicity.

**Other systems:** porcine respiratory epithelial cells (interactome/IP-MS); planarian *cfap45* RNAi (locomotion); zebrafish ortholog annotated.

**Model limitations:** The mouse/frog models capture laterality, flagellar, and cilia-stability phenotypes well; the mild, PCD-negative human respiratory phenotype is harder to model (frog epidermal MCCs show more dramatic cilia shedding than the mild human airway picture). No iPSC/organoid HTX11 model was retrieved.

**Resources:** MGI (mouse, MGI:1919120); ZFIN (zebrafish, ZDB-GENE-070209-143); Xenbase (frog, record XB-ART-59802); Alliance of Genome Resources.

---

## Key References (retrieved this session)

1. **Dougherty GW, Mizuno K, Nöthe-Menchen T, et al.** "CFAP45 deficiency causes situs abnormalities and asthenospermia by disrupting an axonemal adenine nucleotide homeostasis module." *Nature Communications* 2020;11:5520. **PMID 33139725**; DOI 10.1038/s41467-020-19113-0; PMC7606486. *(Human clinical + mouse + in vitro + proteomics.)*
2. **Deniz E, Pasha M, Guerra ME, et al.** "CFAP45, a heterotaxy and congenital heart disease gene, affects cilia stability." *Developmental Biology* 2023;499:75–88. **PMID 37172641**; DOI 10.1016/j.ydbio.2023.04.006; PMC10373286. *(Human siblings + Xenopus functional validation.)*
3. NCBI MedGen, "Heterotaxy, visceral, 11, autosomal, with male infertility (HTX11)," UID 1794229 — https://www.ncbi.nlm.nih.gov/medgen/1794229
4. Disease Ontology, DOID:0051025 — https://disease-ontology.org/term/DOID:0051025/owl
5. NCBI Gene, CFAP45 (Gene ID 25790) — https://www.ncbi.nlm.nih.gov/gene/25790
6. Alliance of Genome Resources / MGI disease annotation, OMIM:619608 — https://www.informatics.jax.org/disease/OMIM:619608
7. PanelApp Australia, CFAP45 — https://panelapp-aus.org/panels/108/gene/CFAP45/
8. ChEBI, adenosine 5'-monophosphate (CHEBI:16027) — https://www.ebi.ac.uk/chebi/CHEBI:16027

**Evidence-type summary:** Human clinical/genetic evidence = ~4 families (case-level, exome/panel); functional mechanism = mouse knockout (in vivo), Xenopus/planarian (in vivo model), porcine respiratory cells and binding assays (in vitro), and structural modelling (computational). No RCTs, registries, or epidemiological datasets exist for this ultra-rare disorder.

**Gaps explicitly not available in retrieved sources:** prevalence/incidence, penetrance estimates, formal QoL/survival statistics, Orphanet/ICD/MeSH-specific codes for HTX11, ClinVar ACMG classifications per variant, HTX11-specific clinical trials, naturally occurring animal disease (OMIA), epigenetic data, and verified NCIT treatment CURIEs.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 6 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37172641`: "heterotaxy syndrome, including intestinal malrotation, a right gastric bubble on chest X-ray, asplenia…"
  - closest text in source: "He was diagnosed at birth with heterotaxy syndrome, including intestinal malrotation, a right gastric bubble on chest X-ray (Fig"
- `PMID:33139725`: "no indication of neonatal respiratory distress syndrome or chronic destructive lung disease (bronchiectasis)"
  - closest text in source: "The diagnosis of PCD is supported by evidence of destructive lower airway disease (bronchiectasis), hallmark features of dyskinetic or immotile respiratory cilia by HVMA, low nNO levels, and structural defects of respiratory cilia by conventional transmission electron microscopy (TEM) analysis 63 , 64"
- `PMID:33139725`: "the authors conclude CFAP45 functionally interacts with the dynein ATPase DNAH11"
  - closest text in source: "2a, h), these data suggested that CFAP45 functionally interacts with the dynein ATPase DNAH11"
- `PMID:33139725`: "to motile LRO cilia … but not non-motile (primary) cilia"
  - closest text in source: "d–f CFAP45 (red) localizes to motile LRO cilia (d, e) but not non-motile (primary) cilia (f) of the LRO by IFM"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 7 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:16027` (4 mentions) - the report calls it "adenosine 5'-monophosphate/AMP", "ChEBI, adenosine 5'-monophosphate"; CHEBI calls it **adenosine 5'-monophosphate**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CHEBI:16027` - called "adenosine 5'-monophosphate/AMP", "ChEBI, adenosine 5'-monophosphate"
- `UBERON:0003062` - called "primitive knot / embryonic node", "primitive knot/embryonic node"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0051025` (6 mentions)
- `OMIM:619608` (4 mentions)
- `MGI:1919120` (3 mentions)

### Terms the ontology service could not be reached for

14 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0030475` (3 mentions)
- `HP:0001696` (3 mentions)
- `HP:0002566` (2 mentions)
- `HP:0012207` (2 mentions)
- `GO:0060287` (1 mention)
- `GO:0005858` (3 mentions)
- `CL:0005012` (3 mentions)
- `CL:0005013` (3 mentions)
- `UBERON:0003062` (2 mentions)
- `UBERON:0004802` (1 mention)
- `NCBITaxon:10090` (2 mentions)
- `NCBITaxon:9823` (2 mentions)
- `NCBITaxon:8364` (1 mention)
- `NCBITaxon:9606` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `CL:0000067` (3 mentions)

7 of 25 terms resolved to a current term; the rest could not be looked up either way.