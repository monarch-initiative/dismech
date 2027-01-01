---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T06:37:29.445397'
end_time: '2026-12-04T06:44:47.307474'
duration_seconds: 437.86
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Myopathy 19
  mondo_id: MONDO:0032821
  category: Mendelian
  causal_genes: PAX7
  omim_id: OMIM:618578
  synonyms: MYOSCO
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
  web_search_requests: 6
  num_turns: 20
  total_cost_usd: 1.24829558
  session_id: 8c7db27e-8a1e-4f48-9fd3-d5ccb9761805
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 66
  retrieval_calls: 64
  assistant_text_blocks: 3
citation_count: 4
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 2
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:31092906
  relevance_assessed: 15
  on_topic: 11
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 19
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Myopathy 19
- **MONDO ID:** MONDO:0032821 (if available)
- **Causal gene(s):** PAX7
- **OMIM:** OMIM:618578
- **Synonyms:** MYOSCO
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Myopathy 19** covering all of the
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

Still researching: I have the source papers for PAX7 congenital myopathy 19 and am now pulling details from the original 2019 report and the 2024 MRI case report.

Excellent — full text is readable. Continuing.

# Congenital Myopathy 19 (CMYO19 / MYOSCO; PAX7-related congenital myopathy): research report

**Scope.** This report covers MONDO:0032821 / OMIM:618578, "Myopathy, congenital, progressive, with scoliosis" (MYOSCO), also called congenital myopathy 19. **The causal gene is *PAX7*** (paired box 7, chromosome 1p36.13, NCBI Gene 5081). The disease is autosomal recessive and caused by biallelic *PAX7* variants. It is a "satellite cell-opathy": the muscle stem-cell pool fails, rather than the myofibre itself.

**Evidence base.**
- **Primary paper read in full:** Feichtinger et al. 2019 (Genet Med), via a repository PDF of the published article.
- **Other papers read:** Haliloğlu et al. 2024 (J Neuromuscul Dis) and Ganassi et al. 2026 (Cell Death Dis) in full text; Marg et al. 2019 (Nat Commun) partly, as abstract plus a summary of the full text.
- **Databases:** MedGen, the HPO annotation API, EBI-OLS for MONDO, ClinVar (via E-utilities), PanelApp and PhenomeGene.
- **Not reached this session:**
  - The OMIM entry itself, Orphanet, ICD, MeSH and gnomAD gene pages were not opened.
  - The HGNC ID for *PAX7* was not retrieved.
  - Except for HPO terms, ontology IDs (GO, CL, UBERON, NCIT, CHEBI) were not retrieved. Those terms are given **by label only** and should be mapped to IDs before entry.

---

## 1. Disease information

**Overview.** MedGen, using OMIM's definition, describes CMYO19 as "an autosomal recessive skeletal muscle disorder characterized by infantile-onset of progressive muscle weakness and atrophy associated with scoliosis," with variably impaired walking and dysmorphic facial features ([MedGen 1684769](https://www.ncbi.nlm.nih.gov/medgen/1684769)).

The founding report, Feichtinger RG et al., Genet Med 2019;21(11):2521–2531 (PMID **31092906**, DOI 10.1038/s41436-019-0532-z), summarises the disease as follows:
> "The disease was characterized by hypotonia, ptosis, muscular atrophy, scoliosis, and mildly dysmorphic facial features. The disease spectrum ranged from mild to severe and appears to be progressive."
>
> "These findings show that biallelic variants in the master transcription factor PAX7 cause a new type of myopathy that specifically affects satellite cell survival."

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0032821 ("myopathy, congenital, progressive, with scoliosis"; exact synonym "MYOSCO") | EBI-OLS |
| OMIM (phenotype) | 618578 | MedGen, LOVD, PanelApp |
| OMIM (gene) | 167410 (PAX7); allelic variants .0001–.0004 cross-referenced in ClinVar | ClinVar esummary |
| UMLS CUI | C5231417 | MedGen |
| MedGen UID | 1684769 | MedGen |
| GARD | 25753 (as linked from MedGen) | MedGen |
| Orphanet, ICD-10/11, MeSH | Not found in the sources retrieved; no disease-specific ICD code was identified | — |

**Synonyms:** congenital myopathy 19; CMYO19; MYOSCO; myopathy, congenital, progressive, with scoliosis. Haliloğlu et al. 2024 also propose "PAX7-RD" and "PAX7-CMYO."

**Source type.** All knowledge comes from individual patient case reports and small case series, then aggregated by OMIM, HPO and MedGen. No registry or EHR-derived data exist.

## 2. Etiology

- **Cause.** The disease is genetic and Mendelian. Biallelic loss-of-function variants in *PAX7* exhaust the postnatal satellite-cell pool (PMID 31092906).
- **Genetic risk factors.** Homozygosity for rare *PAX7* variants. All four founding families were consanguineous (Canada, Germany, Palestine, Saudi Arabia), as was the 2024 Turkish family (first-cousin parents; PMID 39967430).
- **Modifier genes.** No human modifier genes are known. Feichtinger et al. note that background affects the *Pax7*-null mouse phenotype: mice on a C57BL/6 background "fail to thrive and die within 3 weeks postnatal," while mice on a 129 Sv/J background "are able to live up to 6 months." On that basis they suggest "an important influence of genetic modifiers on phenotype severity" (this is inference from mouse work).
- **Possible compensation.** Increased *PAX3* expression in patient muscle (2-fold and 10-fold) is hypothesised to preserve a subset of myogenic cells. This is hypothesis-level.
- **Environmental risk factors, protective factors and gene–environment interactions.** None reported. These are not applicable for this monogenic disorder.

## 3. Phenotypes

The founding cohort is five individuals aged 4–14 years at report (PMID 31092906, Table 2). One further case was reported in 2024 (PMID 39967430). Frequencies below are counts from those sources. The HPO annotations (source PMID 31092906) are retrieved from the [HPO API](https://ontology.jax.org/api/network/annotation/OMIM:618578).

| Phenotype | HPO term (ID) | Frequency (Feichtinger n=5 → HPO; plus 2024 case) | Onset, severity and course |
|---|---|---|---|
| Ptosis | Ptosis (HP:0000508) | 4/4 known (HPO 4/4); present in the 2024 case | Congenital or infantile |
| Axial hypotonia | Axial hypotonia (HP:0008936) | 4/5, infantile onset (HP:0003593); 2024 case: marked neck and trunk flexor weakness | Neonatal or infantile first sign |
| Generalised hypotonia | Generalized hypotonia (HP:0001290) | 3/5 | Infantile |
| Skeletal muscle atrophy | Skeletal muscle atrophy (HP:0003202) | 5/5 ("observed in every individual," mainly trunk/neck and lower limbs) | Progressive |
| Scoliosis | Scoliosis (HP:0002650) | 5/5 (moderate to severe); 2024 case: dextroscoliosis, Cobb angle about 21° | Progressive; Cobb 40°→60° between 2.7 and 4 years (individuals 4–5); 67° at 8.5 years (individual 1) |
| Gait disturbance | Gait disturbance (HP:0001288) | 4/5 | Progressive; individual 1 was wheelchair-bound, then bedridden at 14 years |
| Motor delay | Motor delay (HP:0001270) | Frequent (no count given) | — |
| Respiratory insufficiency due to muscle weakness | HP:0002747 / HP:0002093 | 1/5 in Feichtinger (BiPAP from 4.5 years); 2024 case: nocturnal hypoventilation, BiPAP, FVC 23% predicted at 6 years | Progressive; the main serious complication |
| Dysphagia | Dysphagia (HP:0002015) | 1/5 (gastrostomy); 2024 case: worsening dysphagia at 7 years | — |
| Areflexia | Areflexia (HP:0001284) | 2/5 | — |
| Congenital contracture | HP:0002803 | 1/4; 2024 case: knee, ankle and Achilles contractures | — |
| Decreased fetal movement | HP:0001558 | 1/5; 2024 case also had polyhydramnios | Prenatal |
| Facial hypotonia or myopathic face | Facial hypotonia (HP:0000297) | 1/5; 2024 case: "myopathic face with hypomimia" | — |
| Triangular face | HP:0000325 | 2/5 | — |
| High palate | High palate (HP:0000218) | 2/5 | — |
| Micrognathia | HP:0000347 | 1/5 | — |
| Low-set ears | HP:0000369 | 1/5 | — |
| Posteriorly rotated ears | HP:0000358 | 1/5 | — |
| Depressed nasal ridge | HP:0000457 | 1/5 | — |
| Bell-shaped thorax | HP:0001591 | 1/5 (with diaphragmatic eventration) | — |
| Short stature or growth deficit | (suggest: Short stature) | "most individuals" | Postnatal |
| Other features in 1/5 only (individual 1) | Gaze-evoked horizontal nystagmus (HP:0007979); hearing impairment (HP:0000365); renal atrophy (HP:0012585); hydronephrosis (HP:0000126); cryptorchidism (HP:0000028) | 1/5 each | Possibly coincidental |
| Normal cognition (pertinent negative) | — | "Cognitive development, socialization, and behavior are normal in all patients" (PMID 31092906) | — |
| Normal serum CK (laboratory) | (suggest: normal CK as a negative finding) | All tested | — |

**Quality of life.** No formal measures (EQ-5D, SF-36, PROMIS) have been reported. Functional impact is severe in the worst cases: loss of ambulation, dependence on ventilation, and gastrostomy feeding. Milder cases keep walking with difficulty.

## 4. Genetic and molecular information

**Gene.** *PAX7*, paired box 7, chromosome 1p36.13, NCBI Gene 5081. The OMIM gene entry is 167410 (from ClinVar cross-references); the HGNC ID was not retrieved.
- The protein is a transcription factor with a paired box domain, a homeodomain and an OAR domain.
- *PAX7* mRNA is spliced into three isoforms that differ in the N-terminal sequence and in whether the OAR domain is present (isoform 3 only) (PMID 31092906, Fig. 1).
- Feichtinger et al. report that in ExAC, "15.9 loss-of-function variants are expected, but only 3 variants are found (probability of loss-of-function intolerance [pLI] score of 0.63), all located in exon 8, and none in homozygosity."

**Reported pathogenic variants** (transcript NM_002584.2 unless stated; all germline)

| Variant | Type | Zygosity and patient | gnomAD (2019) | CADD | ClinVar |
|---|---|---|---|---|---|
| c.433C>T, p.Arg145* | Nonsense | Homozygous; individual 1, Canada, male; the most severe case | 0 | 46 | VCV000689506, Pathogenic |
| c.86-1G>A | Splice acceptor (exon 2 skipping, premature stop; Marg et al.) | Homozygous; individual 2, Germany, female | 0 | 25.1 | VCV000689507, Pathogenic |
| c.220C>T, p.Arg74* | Nonsense | Homozygous; individual 3, Palestine, male, died at 7 years | 4.06×10⁻⁶ | 40 | VCV000689508, Pathogenic/Likely pathogenic |
| c.166C>T, p.Arg56Cys | Missense in the paired domain's helix-turn-helix DNA-binding region | Homozygous; individuals 4–5, Saudi siblings | 0 | 35 | VCV000689509, **VUS** (2025) |
| c.801G>A, p.Asn267Lys | Missense, just downstream of the homeodomain | Homozygous; Turkish girl (PMID 39967430) | 1/206,332 alleles, heterozygous only (gnomAD v2.1.1) | 24 | Not checked |
| c.742G>T, p.Glu248* | Nonsense | Published case not identified | — | — | VCV003775439, Pathogenic (2023) |

Notes:
- ClinVar lists further VUS with condition OMIM 618578: R215H, R247C, G102S, T246I, I133T and an intronic c.1402+91T>G. ClinVar entries use NM_001135254.2.
- Matching OMIM allelic variants .0001–.0004 to these four variants is my inference from the ClinVar cross-references.
- **Phenotype expansion (2026).** A non-consanguineous Italian man carried compound heterozygous c.335C>T p.Pro112Leu (paired domain) and c.1328G>A p.Cys443Tyr (NM_001135254.2) (Ganassi et al., Cell Death Dis 2026;17:179, PMID **41611663**). He had adolescent-onset (age 15), asymmetric, FSHD-like weakness. The authors report the variants as "likely causative of an FSHD-like autosomal recessive myopathy." Satellite-cell number and PAX7 protein were normal in this case, which suggests a hypomorphic or dysfunctional mechanism rather than null. ClinVar lists P112L with conflicting classifications.
- **Distinct earlier phenotype (Proskorovski-Ohayon et al., Hum Mutat 2017, PMID 28779497).** Two brothers had a homozygous intron 8 splice variant affecting only isoform 3. They had failure to thrive, hypotonia, severe neurodevelopmental delay, microcephaly, seizures and self-mutilation. Feichtinger et al. note that these brothers were also homozygous for a *KIF21A* missense variant, which may explain the CNS features. Whether this phenotype belongs to CMYO19 is unresolved.

**Functional consequence.** Loss of function (null). In muscle, qPCR showed *PAX7* transcript "not detectable" in individual 1 (consistent with nonsense-mediated decay) and a 15-fold decrease in individual 2. PAX7 protein was undetectable on immunostaining in both (PMID 31092906).

**Other genetic layers.** No modifier genes, epigenetic changes or chromosomal abnormalities have been reported. The somatic *PAX7–FOXO1* fusion in alveolar rhabdomyosarcoma is unrelated (noted in PMID 31092906).

## 5. Environmental information

None. No environmental, lifestyle or infectious contributors are described. These categories are not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic *PAX7* loss-of-function variants (nonsense, splice, or paired-domain missense) **lead to** absent PAX7 mRNA and protein in muscle (shown by qPCR and IHC in individuals 1–2; PMID 31092906). The missense effect is inferred: Arg56 corresponds to PAX6 Arg26 in the helix-turn-helix DNA-binding domain, where the equivalent PAX6 variant abolishes DNA binding.
2. Loss of PAX7 **results in** loss of downstream *MYF5* transcription. *MYF5* was "not detectable" in individual 1 and decreased 22-fold in individual 2. "Immunostaining confirmed a complete absence of PAX7-expressing and MYF5-expressing cells" (PMID 31092906).
3. Without PAX7's anti-apoptotic and maintenance role, the postnatal satellite-cell pool **becomes exhausted**. In mice, Pax7 deletion causes cell-cycle arrest and dysregulated myogenic regulatory factors (von Maltzahn 2013, PMID 24065826). In humans this is inferred from absent PAX7+ cells.
4. Prenatal muscle development is largely spared, because embryonic myogenesis relies mainly on PAX3. Feichtinger et al.: "Prenatal muscle development appears normal in our patient cohort; however, the variants provoke the progressive exhaustion of the satellite cell pool postnatally."
5. Fewer myoblasts and fewer myonuclei donated to fibres (reduced nuclei per myofibre; reduced desmin+ myoblasts; marked drop in proliferating phosphohistone H3+ cells) **lead to** impaired postnatal hypertrophic muscle growth and impaired regeneration.
6. This **results in** myofibre atrophy and fibroadipose replacement, without necrosis or degeneration. CK stays normal.
7. Progressive weakness of axial, neck, respiratory and proximal muscles follows, **leading to** hypotonia, scoliosis, ptosis, respiratory insufficiency and loss of ambulation.

- **Partial compensation (mitigating branch).** A residual PAX7-independent myogenic population (desmin+ myoblasts, MYH3+ regenerating fibres, *PAX3* upregulation) "partially contributes to muscle regeneration" (PMID 31092906). Marg et al. 2019 (Nat Commun, PMID **31852888**) found PAX7-negative CLEC14A+ myogenic cells, including cells from the c.86-1G>A patient, and concluded: "transplanted human cells do not depend on PAX7 for muscle regeneration." Feichtinger et al. suggest this population may be "depleted over time," which would explain progression. This is hypothesis-level.
- **Hypomorphic branch (FSHD-like; one case, PMID 41611663).** Here satellite cells are present but dysfunctional. Variant PAX7 in human myoblasts caused "upregulation of splicing factors" (MYOD1, RBFOX2, DDX17, SRSF5), increased mitochondrial ROS, PGC1α upregulation and reduced S-phase proliferation. DUX4 was undetectable, so this is not FSHD. The evidence here is in vitro overexpression in an immortalised line.

**Checklist**
- **Pathway:** the PAX3/PAX7 → MYF5/MYOD myogenic regulatory factor cascade.
- **Cellular processes:** satellite-cell maintenance and survival, self-renewal, proliferation, and myoblast fusion.
- **Immune involvement:** none in the null form. The FSHD-like case had macrophage-invaded necrotic fibres.
- **Metabolic changes:** none in the null form (OXPHOS normal).
- **Transcriptomics:** muscle qPCR panel (PMID 31092906). In the 2026 case, bulk RNA-seq showed 885 differentially expressed genes, with downregulated respiratory-chain and TCA-cycle genes. No single-cell, spatial, proteomic or metabolomic studies exist.
- **Suggested GO BP terms (labels only):** skeletal muscle satellite cell maintenance involved in skeletal muscle regeneration; satellite cell proliferation; skeletal muscle tissue regeneration; skeletal muscle fiber development; negative regulation of apoptotic process; regulation of transcription by RNA polymerase II.
- **Suggested CL terms (labels only):** skeletal muscle satellite cell; myoblast; skeletal muscle fiber; fibro/adipogenic progenitor (fibroadipose replacement).

## 7. Anatomical structures affected

- **Primary organ: skeletal muscle.** Axial and neck muscles are affected most, then proximal and lower-limb muscles.
  - Imaging in the 2024 case showed generalised hypotrophy with selective involvement of the sternocleidomastoid, paraspinal (erector spinae, iliopsoas), gluteal and thigh muscles (adductors, sartorius, gracilis, semitendinosus). There was a "tigroid pattern" in the vastus lateralis and semitendinosus, with distal sparing (PMID 39967430).
  - The authors propose that "generalized muscle hypotrophy and selective sternocleidomastoid, paraspinal and thigh muscle involvement" may be a "recognizable fingerprint" of early-onset satellite cell-opathies.
- **Secondary involvement:** the spine (scoliosis), respiratory system (diaphragm, restrictive insufficiency), oropharynx (dysphagia), and craniofacial morphology.
- **Isolated findings:** kidney (atrophy or hydronephrosis) and hearing loss, each in one patient; their relevance is uncertain.
- **CNS:** normal.
- **Suggested UBERON labels:** skeletal muscle tissue; sternocleidomastoid; erector spinae muscle group; vastus lateralis; diaphragm; vertebral column; levator palpebrae superioris (ptosis).
- **Cell level:** satellite cells, located between the basal lamina and the sarcolemma.
- **Subcellular level (GO CC labels only):** nucleus (PAX7 is a nuclear transcription factor).
- **Lateralisation:** bilateral and roughly symmetric in congenital cases (2024 MRI "fairly symmetric"). The adult compound-heterozygous case was "clearly asymmetric," worse on the right.

## 8. Temporal development

- **Onset.** Congenital or neonatal to infantile. Some cases have decreased fetal movement or polyhydramnios. Others show hypotonia in the first months, or weakness by 2 years (individual 3). The atypical compound-heterozygous case began in adolescence.
- **Course.** Chronic, lifelong and progressive at a variable rate. Individual 1 walked with a walker until about 5.5 years, then used a wheelchair, and was bedridden at 14 years. Scoliosis progressed and BiPAP became continuous. Individual 3 died at 7 years, and three affected siblings died within the first decade. Individual 2 improved in gross motor skills at 5 years.
- **Remission.** None.
- **Critical period.** Postnatal growth, when satellite cells normally make up about 30% of sublaminar nuclei at birth and fall to under 5% in adult mice (PMID 31092906). This suggests early childhood is the window for any stem-cell-directed therapy (inference).

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HPO HP:0000007; PanelApp "BIALLELIC"). Carrier parents and siblings are unaffected (PMID 39967430; PMID 41611663).
- **Penetrance:** appears complete in homozygotes. **Expressivity** is variable, ranging from mild to lethal in childhood.
- **Not reported:** anticipation, germline mosaicism and founder effects.
- **Consanguinity:** present in every congenital family.
- **Epidemiology:** prevalence and incidence are unknown and ultra-rare. Published cases number about 6–7:
  - 5 in Feichtinger et al.;
  - 1 Turkish patient;
  - the Marg c.86-1G>A patient, who may overlap with Feichtinger's individual 2 (unresolved);
  - 1 adult FSHD-like compound heterozygote.
  
  Haliloğlu et al. refer to "the reported six patients so far."
- **Carrier frequency:** not established. The founding variants were absent or about 4×10⁻⁶ in gnomAD.
- **Geography:** Canada, Germany, Palestine, Saudi Arabia, Turkey and Italy.
- **Sex ratio:** roughly equal (Feichtinger cohort 2 male, 3 female, of whom individual 3 is male).

## 10. Diagnostics

- **CK:** normal. This is a key distinguishing feature from dystrophies: "Normal CK levels were also noted in every other individual tested, suggesting the absence of muscle degeneration/injury" (PMID 31092906). The adult variant case had CK at 1–1.5× the upper limit of normal.
- **EMG:** normal in most patients. Individual 1 had a nonspecific myopathic pattern at 13.5 years. Nerve conduction is normal.
- **Muscle biopsy:**
  - Findings range from near-normal (mild fibre-size variation) to atrophic angulated fibres of both types with fatty replacement exceeding fibrosis, and "absence of myofiber necrosis."
  - Neurogenic-like features (type grouping) can mislead.
  - **Key test:** immunostaining for PAX7 (and MYF5) showing absent satellite cells. The 2024 case was confirmed by re-staining.
  - Haliloğlu et al. suggest antibodies to PAX7, NCAM/CD56 and M-cadherin.
- **MRI:** whole-body muscle MRI shows the pattern described in Section 7. Early thigh MRI can be normal (individual 5).
- **Function tests:** spirometry (FVC), polysomnography, spine radiography (Cobb angle).
- **Genetic testing:** exome sequencing (trio or solo) found all cases. "Targeted gene panels for early-onset muscle diseases (CMDs and CMs) should include PAX7" (PMID 39967430). *PAX7* is rated green (high evidence) on Genomics England PanelApp panel 225 (congenital myopathy) and on PanelApp Australia's paediatric myopathy panel. CMA, karyotype, FISH, mtDNA and repeat testing are not indicated except to exclude differentials (FSHD D4Z4 testing in asymmetric cases).
- **Differential diagnosis:**
  - Other congenital myopathies and congenital muscular dystrophies, for example COL6-RD, which shares the tigroid MRI pattern, and *SELENON*-related rigid spine.
  - Congenital myasthenic syndromes: ptosis and hypotonia overlap; pyridostigmine was ineffective and RNS negative in PAX7 cases.
  - Mitochondrial myopathy: individual 2 had raised lactate, but OXPHOS was normal.
  - Spinal muscular atrophy (SMA) and neurogenic disorders, because biopsy can suggest denervation.
  - Other satellite cell-opathies: *MYMK*, *MEGF10*, *MYOD1* and *MYF5* (the latter with ophthalmoplegia and scoliosis but no weakness).
  - FSHD, for adult asymmetric presentations.
  - DM1 (*DMPK* testing was negative in individual 1).
- **Formal criteria:** none exist.
- **Screening:** no newborn screening. Cascade carrier testing is possible in families.

## 11. Outcome and prognosis

- **Survival:** no survival statistics exist. One child died at 7 years, and three affected siblings in that family died in the first decade. The other patients were alive at 4–14 years (PMID 31092906) and at 9 years (PMID 39967430).
- **Morbidity:**
  - progressive respiratory failure ("a major complication," per [PhenomeGene](https://phenomegene.org/pax7/professionals/clinical-characteristics/));
  - severe scoliosis;
  - loss of ambulation;
  - dysphagia with recurrent chest infections (2024 case, including an ICU admission at 8 months);
  - growth failure.
- **Prognostic factors:** inferred only.
  - Complete absence of PAX7 transcript (nonsense-mediated decay) went with the most severe course.
  - Higher residual *PAX3*, *MYOD1* and *MYOG* expression went with a milder course.
  - These are small-n observations from PMID 31092906.
- **Quality-of-life instruments:** none reported.

## 12. Treatment

No disease-specific or approved therapy exists, and no clinical trials were identified. Management is supportive. Suggested NCIT labels are given without IDs.

- **Respiratory support.** Nocturnal non-invasive ventilation (BiPAP), progressing to continuous use, was used in individual 1 and in the 2024 case. Suggested NCIT label: noninvasive ventilation.
- **Nutritional support.** Gastrostomy (individual 1). Suggested label: gastrostomy tube placement.
- **Orthopaedic care.** Scoliosis bracing (individual 2), plus surveillance of Cobb angle progression. No spinal fusion is reported in the sources retrieved.
- **Rehabilitation.** Physical and occupational therapy and mobility aids such as a walker or wheelchair, by standard congenital myopathy practice. No PAX7-specific data exist.
- **Ineffective treatment.** Pyridostigmine gave "no response" (individual 2).
- **Experimental and conceptual approaches** (preclinical only):
  - **Cell therapy:** PAX7-independent CLEC14A+ human myogenic cells engrafted in mice (PMID 31852888).
  - **Gene replacement:** *PAX7* gene replacement into residual myogenic cells.
  - **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** genetic counselling for consanguineous families. The recurrence risk is 25% for carrier couples. Carrier testing, prenatal diagnosis or PGT are feasible once the familial variants are known.
- **Secondary prevention:** early diagnosis by exome sequencing or panels that include *PAX7*.
- **Tertiary prevention:** respiratory surveillance (FVC, polysomnography), scoliosis monitoring and swallowing assessment.
- **Not applicable:** immunisation (apart from routine respiratory vaccination as general care), public health and environmental measures.

## 14. Other species and natural disease

- **Animals:** no naturally occurring PAX7 myopathy in animals was identified. OMIA was not searched successfully, so this is unconfirmed.
- **Conservation:** the disease residues (Arg56, Arg74, Arg145 and the c.86-1G acceptor) are conserved across rhesus, mouse, dog, elephant, chicken, *Xenopus* and zebrafish (PMID 31092906, Fig. 1c). Mouse *Pax7* is the ortholog; its NCBI Gene ID was not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model organisms

**Mouse germline *Pax7*⁻/⁻** (Seale P et al., Cell 2000;102:777–786, PMID **11030621**)
> "Cell culture and electron microscopic analysis revealed a complete absence of satellite cells in Pax7(-/-) skeletal muscle."

Mice appear normal at birth but fail to thrive. Lifespan depends on strain: death by about 3 weeks on C57BL/6, survival up to 6 months on 129 Sv/J (as summarised in PMID 31092906). The model recapitulates normal prenatal muscle, postnatal growth failure and satellite-cell loss. Its limitation is early lethality on some backgrounds.

**Mouse conditional or inducible deletion (adult)**
- von Maltzahn J et al., PNAS 2013 (PMID **24065826**): "Pax7 is an absolute requirement for satellite cell function in adult skeletal muscle," with cell-cycle arrest and dysregulated myogenic regulatory factors after deletion.
- Günther S et al., Cell Stem Cell 2013 (PMID **23933088**): Pax7-dependent long-term maintenance of adult muscle stem cells.
- An earlier Lepper et al. 2009 Nature study reported that Pax7 was dispensable for adult regeneration; this is attributed to "escaper" cells. Its PMID was not retrieved.

**Mouse ablation of Pax7+ cells** (DTA/DTR models)
- Lepper C et al., Development 2011 (PMID **21828092**): "elimination of Pax7(+) cells completely blocks regenerative myogenesis."
- Sambasivan R et al., Development 2011 (PMID **21828093**): loss "was not compensated for endogenously by other cell types," and regeneration was rescued by transplanting Pax7+ satellite cells.

These models are useful for studying regeneration, satellite-cell niche biology and cell-replacement therapy. One limitation: human patients keep PAX7-independent myogenic cells, unlike strict ablation in mice.

**Human cellular models**
- Patient-derived PAX7-null myogenic cells (c.86-1G>A) and PAX7-negative CLEC14A+ cells xenografted into mice (Marg et al. 2019, PMID 31852888).
- Immortalised human myoblasts (AB1190) overexpressing P112L+C443Y PAX7 (Ganassi et al. 2026, PMID 41611663).

**Not found:** zebrafish, *Drosophila* or iPSC disease models specific to CMYO19, and IMPC/MGI phenotype records (not retrieved).

---

### Key references
- Feichtinger RG et al. Genet Med 2019;21:2521–2531. PMID 31092906. doi:10.1038/s41436-019-0532-z. Read in full; Tables 1–2 and Figs 1–3.
- Haliloğlu G et al. J Neuromuscul Dis 2024;11(6):1276–1282. PMID 39967430; PMC13108005.
- Ganassi M, Strafella C et al. Cell Death Dis 2026;17:179. PMID 41611663; PMC12876871.
- Marg A et al. Nat Commun 2019;10:5776. PMID 31852888.
- Proskorovski-Ohayon R et al. Hum Mutat 2017;38:1671–1683. PMID 28779497.
- Seale P et al. Cell 2000. PMID 11030621.
- von Maltzahn J et al. PNAS 2013. PMID 24065826.
- Günther S et al. Cell Stem Cell 2013. PMID 23933088.
- Lepper C et al. Development 2011. PMID 21828092.
- Sambasivan R et al. Development 2011. PMID 21828093.
- Ganassi M et al. Exp Cell Res 2022. PMID 34740639 (satellite cell-opathy concept).
- Hayashi S. J Hum Genet 2025. PMID 41193724 (review).
- Databases: [MedGen 1684769](https://www.ncbi.nlm.nih.gov/medgen/1684769); [HPO OMIM:618578](https://ontology.jax.org/api/network/annotation/OMIM:618578); [PanelApp PAX7](https://panelapp.genomicsengland.co.uk/panels/225/gene/PAX7/); [PhenomeGene PAX7](https://phenomegene.org/pax7/professionals/clinical-characteristics/); ClinVar VCV000689506–689509 and VCV003775439.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 15 |
| On topic | 11 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31092906` *(abstract only)*: "Cognitive development, socialization, and behavior are normal in all patients"
  - Text part not found as substring: 'Cognitive development, socialization, and behavior are normal in all patients' (note: only abstract available for PMID:31092906, full text may contain this excerpt)
- `PMID:31092906` *(abstract only)*: "Immunostaining confirmed a complete absence of PAX7-expressing and MYF5-expressing cells"
  - closest text in source: "A lack of PAX7 expression was associated with satellite cell pool exhaustion; however, the presence of residual myoblasts together with regenerating myofibers suggest that a population of PAX7-independent myogenic cells partially contributes to muscle regeneration"
- `PMID:31092906` *(abstract only)*: "Normal CK levels were also noted in every other individual tested, suggesting the absence of muscle degeneration/injury"
  - closest text in source: "Muscle biopsies showed the presence of atrophic fibers and fibroadipose tissue replacement, with the absence of myofiber necrosis"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 21 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0032821` (2 mentions) - the report calls it "myopathy, congenital, progressive, with scoliosis"; exact synonym "MYOSCO"; MONDO calls it **myopathy, congenital, progressive, with scoliosis**
- `HP:0003593` (1 mention) - the report calls it "4/5, infantile onset"; HP calls it **Infantile onset**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

29 of 30 terms resolved to a current term; the rest could not be looked up either way.