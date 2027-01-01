---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T08:17:34.561312'
end_time: '2026-12-28T08:22:50.479734'
duration_seconds: 315.92
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Muscular Dystrophy, Congenital, With Rapid Progression
  mondo_id: MONDO:0009682
  category: Mendelian
  causal_genes: BET1
  omim_id: OMIM:254100
  synonyms: MDRP; BET1-related congenital muscular dystrophy; BET1-related disease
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
  web_search_requests: 7
  num_turns: 13
  total_cost_usd: 0.8530117100000001
  session_id: fddeafb3-edc4-490c-b962-183cca3b65aa
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 103
  retrieval_calls: 101
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 6
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 70
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 52
  not_configured: 1
  not_configured_terms:
  - DOID:0061202
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Muscular Dystrophy, Congenital, With Rapid Progression
- **MONDO ID:** MONDO:0009682 (if available)
- **Causal gene(s):** BET1
- **OMIM:** OMIM:254100
- **Synonyms:** MDRP; BET1-related congenital muscular dystrophy; BET1-related disease
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Muscular Dystrophy, Congenital, With Rapid Progression** covering all of the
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

Bash network is unavailable; I'll use web search instead.

I have the core sources (the 2021 discovery paper, OMIM, HGNC and the ontology lookups) and am writing the report now.

# Congenital Muscular Dystrophy with Rapid Progression (MDRP), caused by BET1: Research Report

**Scope and how I read the request:** This report covers MONDO:0009682 (muscular dystrophy, congenital, with rapid progression), OMIM #254100 (MDRP). Its causal gene is **BET1**, HGNC:14562 (BET1), OMIM *605456, at 7q21.3.

**Limits of the evidence:**
- Only one primary molecular paper has been found: Donkervoort et al., 2021, *EMBO Mol Med*, PMID 34779586, PMC8649873. It describes three patients from two families.
- My searches for later BET1 case reports from 2022 to 2026 found none. Many template sections therefore have no data, and the report says so where that applies.
- My shell tools could not reach the network, so all retrieval went through web search and page fetches. The paper's Results and Discussion sections and the OMIM text were partly read as machine summaries, not word for word. Claims that come only from those summaries are marked **[summary-derived]**.
- Quotation length was limited, so the quotes below are short abstract fragments.

---

## 1. Disease Information

**Overview.** MDRP is an autosomal recessive congenital muscular dystrophy (CMD). It starts at or before birth, with reduced fetal movements, neonatal or infantile hypotonia and feeding difficulties. It then progresses quickly to severe weakness, respiratory insufficiency and death in infancy or early childhood. The central nervous system is involved in some patients, including refractory epilepsy in one of the three. MedGen and OMIM say: "The disorder is rapidly progressive, resulting in death in infancy or early childhood." Both attribute it to "homozygous or compound heterozygous mutation in the BET1 gene" ([MedGen 338135](https://ncbi.nlm.nih.gov/medgen/338135); [OMIM 254100 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/254100)).

The discovery paper concludes that "biallelic variants in BET1 cause a severe progressive CMD with CNS involvement." It frames BET1 as "a novel CMD/epilepsy gene" (PMID 34779586; [PMC8649873](https://pmc.ncbi.nlm.nih.gov/articles/PMC8649873/)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0009682 (muscular dystrophy, congenital, with rapid progression) | OLS4 lookup; MedGen |
| OMIM | #254100 MDRP; gene *605456 BET1 | OMIM mirror; HGNC |
| MedGen | 338135 | [MedGen](https://ncbi.nlm.nih.gov/medgen/338135) |
| MeSH | A supplementary concept record [C564983](https://meshb.nlm.nih.gov/record/ui?ui=C564983) came up in search results for this disease. I did not open it, so treat the link as unverified. | MeSH |
| Disease Ontology | DOID:0061202 came up in search results for OMIM 254100 ([DO](https://disease-ontology.org/term/DOID:0061202)). Unverified. | DO |
| Orphanet | Not found. OLS/ORDO returned no hit, and the PhenoDis page leaves the Orphanet field blank ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/10129)). | — |
| ICD-10/ICD-11 | No disease-specific code found. The general congenital muscular dystrophy codes would apply, but I did not confirm them in this session. | — |

**Synonyms:** MDRP; BET1-related congenital muscular dystrophy; BET1-related disease. PanelApp lists BET1 as a green (high-evidence) gene on its congenital muscular dystrophy panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/BET1)).

**History.** OMIM's entry was created in 1986 and last updated in January–February 2024. It cites historical case descriptions made before the gene was known: de Lange 1937, Short 1963 (*Neurology* 13:526) and Wharton 1965 (*Lancet*, "An unusual variety of muscular dystrophy"). OMIM's description of how those cases relate to the BET1 cases is **[summary-derived]**. Whether the historical families had BET1 disease has not been shown molecularly.

**Data source type:** All of the data come from individual published case reports (n=3) and aggregated curation resources (OMIM, MedGen, PanelApp). There are no EHR or registry data.

---

## 2. Etiology

- **Cause:** Germline biallelic loss-of-function variants in *BET1* (PMID 34779586).
  - BET1 is a Qc-SNARE. It works "together with its SNARE complex partners GOSR2, SEC22b, and Syntaxin-5" in fusion of ER-derived vesicles with the ERGIC/cis-Golgi (PMC8649873 abstract).
- **Genetic risk factors:** Biallelic *BET1* variants (see §4). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors:** None known. This is a Mendelian disorder.
- **Protective factors:** None reported, genetic or environmental.
- **Gene–environment interactions:** None reported. CTD has no relevant data for this disease that I found.

---

## 3. Phenotypes

The source for every row is PMID 34779586 (case reports and Table 1), cross-checked with the OMIM clinical synopsis **[summary-derived]**. Frequencies are out of 3 patients.

| Phenotype | HPO term | Frequency | Onset / course |
|---|---|---|---|
| Congenital muscular dystrophy | HP:0003560 (Muscular dystrophy). There is no exact "congenital MD" term. | 3/3 | Congenital; rapidly progressive |
| Decreased fetal movement | HP:0001558 (Decreased fetal movement) | 1/3 (P1) | Prenatal |
| Neonatal hypotonia | HP:0001319 (Neonatal hypotonia) | 3/3 | Birth to first days |
| Generalized hypotonia / severe axial weakness | HP:0001290 (Generalized hypotonia); HP:0003324 (Generalized muscle weakness) | 3/3 | Progressive |
| Feeding difficulties needing gastrostomy | HP:0011968 (Feeding difficulties) | 3/3 | Neonatal or infantile |
| Failure to thrive | HP:0001508 (Failure to thrive) | 1/3 (P3) | 2 months |
| Elevated CK (P1 3,600–6,800 U/l; P2 436–2,361; P3 921 to the 4,000s) | HP:0003236 (Elevated circulating creatine kinase activity) | 3/3 | Persistent |
| Motor delay; never walked | HP:0001270 (Motor delay) | 1/1 who survived past infancy | — |
| Loss of motor milestones (lost rolling and sitting by about 3.5 years) | HP:0002376 (Developmental regression) | 1/3 (P1) | Childhood |
| Respiratory insufficiency, then failure (non-invasive ventilation, then tracheostomy in P1) | HP:0002093 (Respiratory insufficiency) | 3/3 | By 4 months in P2 and P3; ventilated by 4 years in P1 |
| Stridor | HP:0010307 (Stridor) | 1/3 (P2) | Day 11 |
| Tracheomalacia / bronchomalacia | HP:0002779 (Tracheomalacia); HP:0002780 (Bronchomalacia) | 2/3 (P2 and P3) | Infancy |
| Glossoptosis | HP:0000162 (Glossoptosis) | 1/3 (P3) | 4 months |
| Seizures: progressive and refractory to multiple antiseizure medications and ketogenic diet | HP:0001250 (Seizure). No HPO term for drug-resistant epilepsy was retrieved. | 1/3 (P1) | From age 4 |
| Lethargy | HP:0001254 (Lethargy) | 2/3 (P1, P2) | — |
| Delayed speech | HP:0000750 (Delayed speech and language development) | 1/3 (P1) | — |
| Restricted eye movements, especially upgaze | HP:0000602 (Ophthalmoplegia) | 1/3 (P1) | — |
| Poor visual tracking | HP:0025404 (Abnormal visual fixation) is the closest term | 1/3 (P3) | 4 months |
| High myopia; small bilateral cataracts | HP:0011003 (High myopia); HP:0000518 (Cataract) | 1/3 (P1) | — |
| High-arched palate | HP:0000218 (High palate) | 1/3 (P1) | — |
| Joint contractures (fingers, hips, knees, ankles) | HP:0034392 (Joint contracture) | 1/3 (P1) | Progressive |
| Scoliosis | HP:0002650 (Scoliosis) | 1/3 (P1) | — |
| Brain MRI: mild increase in T2 white-matter signal and thin corpus callosum at 28 months (normal at 7 months) | HP:0002500 (Abnormal cerebral white matter morphology); HP:0033725 (Thin corpus callosum) | 1/3. P2 and P3 had normal neonatal MRI. | Evolving |
| Myopathic EMG | HP:0003458 (EMG: myopathic abnormalities) | 1/2 tested. P1 was myopathic; P2 was normal at 3 weeks. | — |
| Dystrophic biopsy: fiber-size variation, increased connective tissue | HP:0003557 (Increased variability in muscle fiber diameter); HP:0100297 (Increased endomysial connective tissue) | 2/2 biopsied | — |
| Reduced glycosylated α-dystroglycan on muscle western blot | HP:0030046 (Hypoglycosylation of alpha-dystroglycan) | 1/1 tested (P1) | — |
| Mild dysmorphism: thin upper lip, preauricular tag, single palmar crease | HP:0000219 (Thin upper lip vermilion); HP:0000384 (Preauricular skin tag); HP:0000954 (Single transverse palmar crease) | 1/3 (P3) | Congenital |
| Death in infancy or childhood (P2 at 4 months, P3 at 7 months, P1 at 5 years) | HP:0001522 (Death in infancy); HP:0003819 (Death in childhood) | 3/3 | — |

**Severity:** Severe in all three patients. Expressivity varied: two died in infancy without seizures, and one survived to 5 years and developed epilepsy.

**Quality of life:** No QoL instruments (EQ-5D, SF-36, PedsQL) have been reported. The impact can only be inferred from the clinical course: total dependence, tube feeding, ventilator dependence and refractory seizures.

---

## 4. Genetic / Molecular Information

**Gene:**
- *BET1*, HGNC:14562 (BET1), "Bet1 golgi vesicular membrane trafficking protein"
- NCBI Gene 10282; Ensembl ENSG00000105829; OMIM 605456; 7q21.3 ([HGNC REST](https://rest.genenames.org/fetch/symbol/BET1))

**Pathogenic variants (PMID 34779586; transcript NM_005868.6):**

| Variant | Type | Patients | gnomAD v2.1.1 | Functional effect |
|---|---|---|---|---|
| c.202G>C, p.(Asp68His); chr7:93994385C>G (hg38) | Missense at the last exonic base; SpliceAI acceptor-loss 0.42; CADD 28.8 | P1, paternal allele | Absent | Exon-4 skipping and aberrant splicing **[summary-derived]**; low protein |
| c.134delC, p.(Ala45Valfs*2); chr7:93999180delG | Frameshift | P1, maternal allele | 24/128,800 alleles in non-Finnish Europeans; no homozygotes. Table 1 gives a different count, possibly from another version. | Truncation, so loss of function |
| c.152T>G, p.(Ile51Ser); chr7:93996314A>C | Missense | P2 and P3, homozygous | 5/259,550 alleles; no homozygotes | Normal protein level. Mislocalized from Golgi toward ER, with lower affinity for ERGIC-53 **[partly summary-derived]**. |

- In P1, combined mutant protein was about 9% of normal **[summary-derived]**. The abstract states: "Due to aberrant splicing and frameshifting, the variants in P1 result in low BET1 protein levels and impaired ER-to-Golgi transport."
- **ACMG/ClinVar classification:** OMIM lists three allelic variants (.0001–.0003). I did not retrieve ClinVar classifications.
- **Origin:** Germline. Variants segregated from both parents in P1, and the siblings P2 and P3 were both homozygous.
- **Functional class:** Hypomorphic or loss of function. No gain-of-function or dominant-negative mechanism has been proposed.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. This section does not apply.

---

## 6. Mechanism / Pathophysiology

**Causal chain:**

1. Biallelic *BET1* variants lead to either reduced BET1 protein or a stable missense protein that is mislocalized and binds poorly. The first comes from aberrant splicing and frameshift (P1). The second is p.Ile51Ser (P2 and P3). *Shown in patient fibroblasts.*
2. Loss of BET1 function **impairs** Qc-SNARE-mediated fusion of ER-derived carriers with the ERGIC/cis-Golgi. This **results in** slower ER-to-Golgi transport of cargo.
   - *Shown:* in P1 fibroblasts, and when BET1 is knocked down in HeLa cells.
   - In P2, BET1 colocalized less with GOSR2 and Syntaxin-5, while colocalization with SEC22b was unchanged.
   - Golgi recovery after brefeldin A (CHEBI:48080, brefeldin A) washout was slowed. The reported half-times were about 59 min (control), 73 min (P1) and 69 min (P2) **[summary-derived]**.
3. **Branch (p.Ile51Ser):** The mutant BET1 binds less well to the cargo receptor ERGIC-53 (LMAN1). This **leads to** ERGIC-53 being mislocalized in P1 and P2 fibroblasts. The abstract states: "The p.(Ile51Ser) BET1 missense resulted in impaired interaction with ERGIC‑53." *Shown by co-immunoprecipitation and immunofluorescence.*
4. Impaired trafficking through the early secretory pathway **probably leads to** defective processing of Golgi-dependent glycoproteins, including α-dystroglycan. Glycosylated α-DG was reduced in P1 muscle and in P1 and P2 fibroblasts.
   - *The reduction is shown. That it causes the disease is inferred*, by analogy with the dystroglycanopathies and with GOSR2- and TRAPPC11-related CMD (Larson et al. 2018, *Skeletal Muscle* 8:17, [PMC5984345](https://pmc.ncbi.nlm.nih.gov/articles/PMC5984345)).
5. A weaker sarcolemma–extracellular-matrix link and/or secretory stress in muscle fibers **results in** dystrophic myofiber degeneration, high CK, fibrosis and progressive weakness. This involves the diaphragm and upper airway muscles and **leads to** respiratory failure and death. *Inferred.*
6. **Branch (CNS):** The same trafficking defect in neurons **probably results in** white-matter changes and refractory epilepsy (P1). *Inferred.* The neuronal mechanism has not been studied.

**Evolutionary support:** Yeast *bet1* is essential for ER-to-Golgi transport. It acts genetically with *BOS1* and *SEC22*, and the yeast ER–Golgi SNARE complex is Sec22p (R), Sed5p (Qa), Bos1p (Qb) and Bet1p (Qc) ([PMC1087233](https://pmc.ncbi.nlm.nih.gov/articles/PMC1087233/figure/fig1); [PMC360773](https://pmc.ncbi.nlm.nih.gov/articles/PMC360773)). In the 2021 paper, a yeast temperature-sensitive *bet1* strain was rescued by the construct orthologous to Ile51Ser **[summary-derived]**. That result suggests the missense allele is hypomorphic in a context-dependent way, not null.

**GO terms:**
- GO:0006888 (endoplasmic reticulum to Golgi vesicle-mediated transport)
- GO:0048280 (vesicle fusion with Golgi apparatus)
- GO:0031201 (SNARE complex)
- GO:0000149 (SNARE binding)
- GO:0006493 (protein O-linked glycosylation). This one applies to the α-DG step, which is inferred.

**Cell types:**
- CL:0008002 (skeletal muscle fiber)
- CL:0000057 (fibroblast), the experimental system
- CL:0000540 (neuron), inferred

**Not available:** transcriptomics, proteomics, metabolomics, lipidomics, single-cell or spatial data, and CRISPR screens. None have been reported for this disease.

---

## 7. Anatomical Structures Affected

- **Primary:**
  - UBERON:0001134 (skeletal muscle tissue). The biopsy site was UBERON:0001377 (quadriceps femoris).
  - UBERON:0000955 (brain)
- **Secondary:**
  - Respiratory system, through weakness of respiratory muscles such as UBERON:0001103 (diaphragm), plus airway malacia
  - Bulbar and feeding function
  - Eye (cataract, myopia, ophthalmoplegia)
  - Skeleton (scoliosis, contractures)
  - The heart was spared: echocardiograms were normal in P1 and P2.
- **CNS sites:**
  - UBERON:0002437 (cerebral hemisphere white matter)
  - UBERON:0002336 (corpus callosum)
- **Subcellular:**
  - GO:0005789 (endoplasmic reticulum membrane)
  - GO:0005793 (endoplasmic reticulum-Golgi intermediate compartment)
  - GO:0000137 (Golgi cis cisterna)
  - GO:0005794 (Golgi apparatus)
- **Laterality:** Bilateral and generalized.

---

## 8. Temporal Development

- **Onset:** Prenatal or congenital. Reduced fetal movements were seen, and all patients were hypotonic at birth.
- **Pattern:** Rapidly progressive.
  - In P1, milestones were gained up to sitting at 12 months. He lost rolling and sitting by about 3.5 years, needed ventilation by 4 years, developed seizures from 4 years and died at 5 years.
  - P2 and P3 had respiratory failure by about 4 months and died at 4 and 7 months.
- **Remission:** None.
- **Staging:** No staging system has been described.
- **Critical period:** The first months of life, when respiratory and feeding support must start.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** Unknown, with three molecularly confirmed patients worldwide (PMID 34779586). No Orphanet prevalence figure was found.
- **Penetrance:** Appears complete in biallelic carriers, but n=3. No phenotype was reported in heterozygous parents.
- **Expressivity:** Variable. Survival ranged from 4 months to 5 years, and epilepsy was present in 1 of 3.
- **Consanguinity:** Both families were reported as non-consanguineous, even though Family 2 was homozygous.
- **Not described:** anticipation, mosaicism and founder effects.
- **Carrier frequency:** Very low, based on the variant counts in §4.
- **Sex:** Two males and one female.
- **Ancestry:** Not stated. The c.134delC allele is most frequent in non-Finnish Europeans in gnomAD.

---

## 10. Diagnostics

- **Laboratory:** Serum CK was raised in all patients (436 to about 6,800 U/l).
- **EMG and ultrasound:** EMG may be myopathic. Ultrasound showed a myopathic pattern in P1.
- **Muscle biopsy:** Dystrophic or nonspecific myopathic. The Figure 1 legend for P1 mentions fiber-size variation, increased connective tissue, rare internal nuclei and type 1 fiber atrophy. Western blot showed reduced glycosylated α-DG. Fibroblast α-DG reduction was milder than in a *LARGE1* control.
- **Brain MRI:** May be normal early. White-matter T2 changes and a thin corpus callosum can appear later.
- **Genetic testing:**
  - Exome or genome sequencing is the practical route, NCIT:C101295 (Whole Exome Sequencing).
  - *BET1* is on the Genomics England CMD panel (green) ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/BET1)).
  - Splice-region variants like c.202G>C should be checked with RNA studies, since cDNA analysis confirmed exon skipping in P1.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing do not apply.
- **Functional or omics confirmation (research only):** BET1, ERGIC-53 and GOSR2 immunofluorescence in fibroblasts, and ER-to-Golgi trafficking assays.
- **Differential diagnosis:**
  - α-dystroglycanopathies (FKRP, LARGE1, POMT1/2 and others). These often have brain malformations, which these patients lacked.
  - GOSR2-related muscular dystrophy or epilepsy (OMIM 620166, "Muscular dystrophy, congenital, with or without seizures" per [PanelApp GOSR2](https://panelapp.genomicsengland.co.uk/panels/207/gene/GOSR2))
  - TRAPPC11-related muscular dystrophy (Larson 2018, PMC5984345)
  - LAMA2-related CMD
  - Congenital myasthenic syndromes
  - Spinal muscular atrophy type 1
- **Diagnostic criteria:** None standardized.
- **Screening:** No newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Mortality:** 3/3 patients died, at 4 months, 7 months and 5 years. P3 died after a respiratory event. The cause of death in P1 was not stated in the text I read.
- **Survival statistics and QoL measures:** None available.
- **Complications:** Respiratory failure, aspiration, contractures, scoliosis and refractory epilepsy.
- **Recovery potential:** None reported.
- **Prognostic factors:** Possibly genotype. The homozygous p.Ile51Ser siblings died in infancy, while the compound heterozygous P1 survived to 5 years. This is speculative with n=3.

---

## 12. Treatment

No disease-modifying therapy exists, and I found no clinical trials. The reported management was supportive (PMID 34779586):
- Gastrostomy, NCIT:C52006 (Gastrostomy)
- Nocturnal non-invasive ventilation, NCIT:C171457 (Non-Invasive Mechanical Ventilation), followed by tracheostomy with ventilation, NCIT:C15341 (Tracheotomy) and NCIT:C70909 (Mechanical Ventilation)
- Multiple antiseizure medications, NCIT:C264 (Anticonvulsant Agent), and ketogenic diet, NCIT:C173168 (Ketogenic Diet). Neither controlled P1's seizures.

General CMD supportive care would reasonably apply, though nothing BET1-specific has been published:
- Physical therapy, NCIT:C15302 (Physical Therapy)
- Contracture and scoliosis management

There is no gene, cell, RNA, targeted or pharmacogenomic therapy for this disease.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling, NCIT:C15240 (Genetic Counseling). The recurrence risk is 25% per pregnancy for carrier couples, as Family 2 shows with two affected siblings.
- **Reproductive options:** Prenatal diagnosis or PGT for known familial variants.
- **Tertiary prevention:** Proactive respiratory, nutritional and seizure management.
- **Not applicable:** vaccines, behavioral interventions and public-health measures.

---

## 14. Other Species / Natural Disease

- No naturally occurring BET1 disease in animals was found. I did not search OMIA directly.
- The gene and mechanism are conserved down to *Saccharomyces cerevisiae*, NCBITaxon:4932 (Saccharomyces cerevisiae), where *BET1* is essential for ER-to-Golgi transport (PMC1087233; PMC360773).
- The disease itself has been described only in NCBITaxon:9606 (Homo sapiens).
- Zoonotic potential does not apply.

---

## 15. Model Organisms

- **Yeast:** In the 2021 study, a temperature-sensitive *bet1* strain was used for complementation of patient-equivalent alleles **[summary-derived]**. Yeast *bet1* null is lethal.
- **Cellular models:** Patient dermal fibroblasts (P1 and P2) and BET1-knockdown HeLa cells, used for trafficking, localization and co-immunoprecipitation assays.
- **Mouse (NCBITaxon:10090, Mus musculus) and zebrafish (NCBITaxon:7955, Danio rerio):**
  - No published *Bet1* disease model was found.
  - The IMPC search surfaced only a *Bet1l* allele with no phenotype calls, not *Bet1*.
  - No iPSC-derived myotubes or organoids have been reported.
- **What the existing models miss:** None reproduces the muscle or CNS phenotype. There is a clear need for a muscle-specific or hypomorphic *Bet1* mouse or zebrafish model.

---

## Key References

1. Donkervoort S et al. (2021) "BET1 variants establish impaired vesicular transport as a cause for muscular dystrophy with epilepsy." *EMBO Mol Med*, doi:10.15252/emmm.202013787. **PMID 34779586**; https://pmc.ncbi.nlm.nih.gov/articles/PMC8649873/ (human clinical and in vitro evidence)
2. OMIM #254100, MDRP (updated 01/2024). Mirror: https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/254100
3. MedGen 338135: https://ncbi.nlm.nih.gov/medgen/338135
4. HGNC BET1 (HGNC:14562): https://rest.genenames.org/fetch/symbol/BET1
5. Genomics England PanelApp, CMD panel, BET1: https://panelapp.genomicsengland.co.uk/panels/207/gene/BET1
6. Larson AA et al. (2018) "TRAPPC11 and GOSR2 mutations associate with hypoglycosylation of α-dystroglycan and muscular dystrophy." *Skeletal Muscle* 8:17. https://pmc.ncbi.nlm.nih.gov/articles/PMC5984345 (I did not retrieve its PMID.)
7. Yeast ER–Golgi SNARE genetics: https://pmc.ncbi.nlm.nih.gov/articles/PMC1087233/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC360773 (model organism evidence)
8. PhenoDis entry: https://iegext02.helmholtz-munich.de/phenodis/disease/show/10129

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 6 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 52 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:14562` - called "BET1", "HGNC BET1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0061202` (3 mentions)

70 of 72 terms resolved to a current term; the rest could not be looked up either way.