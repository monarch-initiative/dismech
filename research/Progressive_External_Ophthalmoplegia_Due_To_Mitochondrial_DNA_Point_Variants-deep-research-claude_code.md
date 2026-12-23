---
provider: claude_code
cached: false
start_time: '2026-12-23T19:49:14.409775'
end_time: '2026-12-23T19:57:20.134556'
duration_seconds: 485.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point
    Variants
  mondo_id: MONDO:0019016
  category: Genetic
  causal_genes: MT-TN
  omim_id: not recorded
  synonyms: maternally-inherited CPEO; maternally-inherited chronic progressive external
    ophthalmoplegia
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
  web_search_requests: 7
  num_turns: 29
  total_cost_usd: 2.020555185
  session_id: 37afea01-c90c-474c-a83b-552b0b241c6f
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 189
  retrieval_calls: 182
  assistant_text_blocks: 2
citation_count: 51
reference_validation:
  total_references: 43
  verified: 43
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 16
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:25503498
  relevance_assessed: 43
  on_topic: 20
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 56
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 50
  not_configured: 3
  not_configured_terms:
  - ORPHA:663
  - GARD:0016479
  - MGI:102479
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants
- **MONDO ID:** MONDO:0019016 (if available)
- **Causal gene(s):** MT-TN
- **OMIM:** not recorded
- **Synonyms:** maternally-inherited CPEO; maternally-inherited chronic progressive external ophthalmoplegia
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants** covering all of the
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

PubMed and curl aren't permitted here, so I'll use web search and the page-fetch tool instead.

# Progressive External Ophthalmoplegia Due to Mitochondrial DNA Point Variants (MONDO:0019016), causal gene MT-TN

## Scope and evidence limits

**Interpretation.** The causal gene is **MT-TN**, the mitochondrial tRNA-asparagine gene: HGNC:7493 (MT-TN). It is not one of the nuclear genes (e.g. POLG, TWNK) behind the "PEO with mtDNA deletions" series. MT-TN evidence comes first. Data from chronic progressive external ophthalmoplegia (CPEO) of other or mixed genotypes are labelled **[CPEO-general]**.

**Points to carry into the knowledge base**
- The disease name says "maternally inherited", but I found no MT-TN PEO case with demonstrated maternal transmission. Reported cases are mostly sporadic and often muscle-restricted.
- The MT-TN evidence consists of about a dozen single-patient reports, so phenotype percentages are not reliable.
- MT-TN is one of several mtDNA genes under this entity. Orphanet links 4 genes to ORPHA:663 ([Orphanet](https://www.orpha.net/en/disease/detail/663)); I did not retrieve their names.

**Retrieval limits**
- OMIM, ClinVar, MITOMAP and GeneReviews blocked automated access. No allele frequencies, MITOMAP status or gnomAD data are given.
- Most older papers were read as abstracts only (via Europe PMC). Full text was read for PMID 32869280, PMID 23696415 (in part) and PMID 30897601.
- The full text of Ronchi 2012 (PMID 22189266) was unavailable.
- Quotes are short exact extracts. "(MeSH)" marks patient sex or age taken from indexing terms, not the abstract.

---

## 1. Disease information

**Overview.** This is a mitochondrial myopathy, usually sporadic in MT-TN cases. It causes slowly developing bilateral ptosis and loss of eye movement, often with exercise intolerance or mild limb weakness. In MT-TN disease, a heteroplasmic tRNA-Asn variant impairs mitochondrial protein synthesis in muscle fibres carrying a high mutant load (PMID 9372914; PMID 32869280).

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0019016 (maternally-inherited progressive external ophthalmoplegia) ([OLS](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0019016&ontology=mondo)) |
| Orphanet | ORPHA:663, "Mitochondrial DNA-related progressive external ophthalmoplegia" ([Orphanet](https://www.orpha.net/en/disease/detail/663)) |
| ICD-10 / ICD-11 | H49.4 / 9C82.0 (Orphanet) |
| UMLS / GARD | C0162674 (Orphanet) / GARD:0016479 ([SAIL ontology](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0019016/)) |
| OMIM (disease) | None found, consistent with the request |
| OMIM (gene) | 590010 ([HGNC](https://rest.genenames.org/fetch/symbol/MT-TN)) |
| MeSH | Not retrieved |

- **Synonyms:** maternally-inherited CPEO; maternally-inherited chronic progressive external ophthalmoplegia; mtDNA-related progressive external ophthalmoplegia (Orphanet).
- **Mondo parents:** MONDO:0009637 (inborn mitochondrial myopathy), MONDO:0016387 (mitochondrial oxidative phosphorylation disorder), MONDO:0024458 (disorder of visual system) (SAIL ontology).
- **Data source:** MT-TN information comes from individual case reports. Epidemiology and treatment data come from aggregated cohorts and trials.

---

## 2. Etiology

**Cause.** Heteroplasmic single-nucleotide substitutions, or a single-base deletion, in MT-TN. Visuttijai et al. counted nine earlier MT-TN point mutations, five of which "appeared as isolated PEO with mitochondrial myopathy without demonstrated inheritance". Adding their two gives seven of eleven with this phenotype (PMID 32869280). The authors conclude that "MT-TN is a hot spot for mutations causing sporadic PEO."

**Risk factors**
- **Mutant load in muscle** is the main determinant. Single-fibre thresholds for COX deficiency range from about 74% to over 90% (Section 6).
- **De novo occurrence.** In 105 index patients with mtDNA point mutations of any type, "the de novo frequency was 24.6%" (PMID 27450679). [Not MT-TN-specific]
- **Family history** is typically negative in MT-TN cases (PMID 32869280; PMID 30897601).
- **Environmental risk factors:** none established in the MT-TN literature retrieved.

**Protective factors.** None are established. Low mutant load in a tissue is protective in effect, since fibres below threshold keep COX activity (PMID 32869280).

**Gene-environment interactions.** No MT-TN data were found. Guidance for mitochondrial disease in general advises caution with several drugs (Section 12).

---

## 3. Phenotypes

### MT-TN cases with ophthalmoplegia, ophthalmoparesis or ptosis

| Variant | Patient | Phenotype | PMID |
|---|---|---|---|
| m.5658T>C | Male, adult (MeSH) | Myopathy, bilateral ptosis, ophthalmoparesis; later focal segmental glomerulosclerosis | 23375258 |
| m.5667G>A | Male, adolescent (MeSH) | Isolated CPEO | 30962064 |
| m.5669G>A | Man, 52; symptoms since childhood | Ptosis, PEO, exercise intolerance, weak eye closure | 32869280 |
| m.5690A>G | Female, presented at 13 | CPEO, ptosis, proximal myopathy | 23696415 |
| m.5692 (A-to-G) | Not stated | CPEO | 7980504 |
| m.5698G>A (second reported case) | Male, aged (MeSH) | CPEO with apparently isolated myopathy | 15564038 |
| m.5702delA | Woman, 66; symptoms for many years | Complete ophthalmoplegia, ptosis, slight limb weakness | 32869280 |
| m.5703G>A | Not stated | Isolated ophthalmoplegia | 8254046 |
| m.5703G>A | Female, adolescent (MeSH) | PEO, fatigability, "extremely thin appearance" | 14518831 |
| m.5703G>A | Man, 34; onset at 18 | Myoclonic epilepsy with ragged-red fibres, ataxia, ophthalmoplegia | 30897601 |
| m.5709T>C | Adult woman | Ophthalmoparesis, respiratory impairment | 22189266 |
| m.5728T>C | Not stated | Fatigable ptosis, myasthenia-like picture, myopathy | 31026515 |

### Phenotype annotations

"Frequency" is qualitative and derived from the table above. Case reports are subject to selection bias.

| Phenotype | HPO term | MT-TN evidence | Course |
|---|---|---|---|
| Ophthalmoplegia | HP:0000590 (Progressive external ophthalmoplegia) | Defining; in all rows except m.5728T>C, whose abstract mentions only ptosis | Progressive. Example: upward gaze lost, horizontal gaze limited to 10 degrees (PMID 32869280) |
| Drooping eyelids | HP:0000508 (Ptosis) | Very common; one patient had two ptosis operations (PMID 32869280) | Progressive |
| Exercise intolerance | HP:0003546 (Exercise intolerance) | Common; one patient had "never been able to run more than 50 m" (PMID 32869280) | Chronic |
| Muscle disease | HP:0003198 (Myopathy) | Common | Chronic |
| Limb weakness | HP:0003701 (Proximal muscle weakness) | Some; usually mild in PEO cases (PMID 23696415; PMID 32869280) | Slow |
| Facial weakness | HP:0010628 (Facial palsy) | Occasional (PMID 32869280; PMID 30897601) | Chronic |
| Respiratory impairment | HP:0002747 (Respiratory insufficiency due to muscle weakness) | Rare in PEO (m.5709T>C, PMID 22189266) | Potentially serious |
| Swallowing difficulty | HP:0002015 (Dysphagia) | One syndromic case (PMID 30897601) | Unknown |
| Hearing loss | HP:0000407 (Sensorineural hearing impairment) | One syndromic case, mild (PMID 30897601) | Unknown |
| Muscle wasting | HP:0003202 (Skeletal muscle atrophy) | One syndromic case (PMID 30897601) | Progressive |
| Ataxia | HP:0001251 (Ataxia) | One syndromic case (PMID 30897601) | Progressive |
| Myoclonic seizures | HP:0002123 (Generalized myoclonic seizure) | One syndromic case (PMID 30897601) | Began at 23 |
| Double vision | HP:0000651 (Diplopia) | Not described in the MT-TN reports read; occurs in CPEO generally (PMID 20521878) | Variable |
| Ragged-red fibres | HP:0003200 (Ragged-red muscle fibers) | Common on biopsy | – |
| COX-negative fibres | HP:0003688 (Cytochrome C oxidase-negative muscle fibers) | Near-constant on biopsy | – |
| Raised CK | HP:0003236 (Elevated circulating creatine kinase activity) | Variable: normal in two PEO patients (PMID 32869280); 613 U/L in the syndromic case (PMID 30897601) | – |
| Raised lactate | HP:0002151 (Increased circulating lactate concentration) | Not a reliable sign; resting lactate was normal in the one case reporting it (PMID 30897601) | – |

### Quality of life [CPEO-general]
- In 28 patients with CPEO, "CPEO patients reported a high frequency of severe fatigue (67.9%), pain (96.2%)". Depression affected 32.1% and dependency in daily life 46.4% (PMID 21236670).
- In a study of 20 patients, "Three quarters of patients reported nocturnal sleep dysfunction" (PMID 21819490).

---

## 4. Genetic and molecular information

**Gene.** HGNC:7493 (MT-TN), "mitochondrially encoded tRNA-Asn (AAU/C)"; NCBI Gene 4570; Ensembl ENSG00000210135; OMIM 590010; previous symbol MTTN ([HGNC](https://rest.genenames.org/fetch/symbol/MT-TN)). It encodes a non-coding RNA, so missense, nonsense and frameshift classes do not apply. It spans about m.5657–5729 (PMID 32869280).

### Mutant load and supporting evidence

| Variant | Muscle load | Blood or other tissue | Single-fibre or functional evidence | PMID |
|---|---|---|---|---|
| m.5667G>A | Not in abstract | – | COX-deficient fibres carry about 86–88%; threshold about 74% | 30962064 |
| m.5669G>A (PEO) | 52% | Absent from blood, buccal, urine | COX-deficient 93% vs normal 32%, P<.0001 | 32869280 |
| m.5690A>G | 35% | 0% blood and urine | COX-deficient 86.8% vs positive 27.9%, P<0.0001; scored "Definitely Pathogenic" | 23696415 |
| m.5698G>A | Not in abstract | – | "significant segregation of the 5698G-->A with COX-depleted fibres" | 15564038 |
| m.5702delA | 63% | Absent from blood, buccal, urine | COX-deficient 93% vs normal 57%, P<.0001 | 32869280 |
| m.5703G>A | 69%, 80% and 77% in three patients | Blood 4%, 48% and 61% | Cybrid cells: reduced tRNA-Asn and protein synthesis (PMID 9372914) | 30897601 |
| m.5709T>C | Not in abstract | – | Threshold at least 91.9% | 22189266 |
| m.5728T>C | 41% | Undetectable in blood | – | 31026515 |

### Same gene, different phenotype

These cases show pleiotropy and should not be annotated as PEO.

- **m.5669G>A:** an 11-year-old boy with exercise-related myopathy and a muscle-only variant (PMID 21741368). The same variant caused PEO in an adult (PMID 32869280).
- **m.5670A>G:** early-onset myopathy with 88% muscle load, nocturnal hypoventilation and dilated cardiomyopathy; death at age eight (PMID 39173541).
- **m.5688T>C and m.5691G>A:** "epileptic encephalopathy, ataxia, hypotonia, and bilateral basal ganglia calcification" (PMID 38320662).
- **m.5693T>C:** lethal infantile encephalomyopathy with "a combined deficiency of complexes I and IV" (PMID 15752774).
- **m.5728A>G as written in the abstract:** a 13-year-old boy with multiorgan failure (PMID 16908752).

### Interpretation notes
- **Nomenclature.** m.5692 and m.5728 appear in different sources as A>G and T>C. This probably reflects which strand is reported (my inference). Check against the reference sequence before curation.
- **Classification.** A search summary reported ClinVar listing m.5690A>G as likely pathogenic ([RCV003166595](https://ncbi.nlm.nih.gov/clinvar/RCV003166595)). I could not open the record. Other classifications were not verified.
- **Origin.** The variants are mitochondrial and heteroplasmic. Muscle-only distribution fits a de novo or early somatic event, or loss from dividing tissues. The reports do not separate these.
- **Functional consequence.** Loss of tRNA function (PMID 9372914).
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** none reported for MT-TN PEO in the sources retrieved.

---

## 5. Environmental information

- **Environmental and lifestyle causes:** none found for MT-TN PEO.
- **Infectious agents:** not applicable.
- **Potential aggravators [mitochondrial disease in general]:** the Mitochondrial Medicine Society names anaesthesia and surgery as triggers of decompensation. It states that aminoglycosides "may exacerbate or precipitate the development of hearing loss and should be used with caution" (PMID 28749475).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A heteroplasmic MT-TN variant **alters** a conserved base in the tRNA-Asn stem or loop. *Demonstrated by sequencing.* Examples are m.5669G>A in the T stem and m.5702delA in the anticodon stem (PMID 32869280).
2. The altered base **leads to** abnormal tRNA folding. *Demonstrated in vitro for m.5703G>A*, which "causes a conformational change in the tRNA(Asn)" (PMID 9372914). *Inferred for most other variants.*
3. Abnormal folding **results in** less tRNA-Asn, with a "marked reduction in tRNA(Asn) steady-state levels". Increased degradation by mitochondrial RNases is *proposed*, not proven (PMID 9372914). Reduced levels were also seen in patient tissue with m.5669G>A (PMID 21741368).
4. tRNA-Asn shortage **leads to** defective mitochondrial translation. *Demonstrated in cybrids:* the variant "severely impairs oxidative phosphorylation function and mitochondrial protein synthesis" (PMID 9372914).
5. Reduced synthesis of mtDNA-encoded subunits **results in** combined respiratory chain deficiency. Complexes I and IV were affected in severe MT-TN cases (PMID 15752774; PMID 16908752). *In PEO cases this is shown mainly by COX histochemistry.*
6. The defect **appears only** once mutant load passes a threshold within an individual fibre, **producing** a mosaic of normal and COX-deficient fibres. *Demonstrated by single-fibre studies.*
7. **The pathway then branches by tissue:**
   - **7a. Extraocular and levator muscle.** More COX-deficient fibres accumulate, which **leads to** ptosis and ophthalmoplegia. With m.5667G>A, 41% of extraocular fibres were COX-deficient versus 10% in skeletal muscle (PMID 30962064). *The final step to weakness is inferred.*
   - **7b. Limb and axial muscle.** A lower burden **leads to** exercise intolerance and mild weakness. *Inferred from clinicopathological correlation.*
   - **7c. Respiratory muscle.** Occasional involvement **leads to** respiratory impairment (PMID 22189266). *Inferred.*
   - **7d. Brain, kidney, heart.** Involvement **leads to** syndromic disease (PMID 30897601; PMID 23375258; PMID 39173541). *Higher or wider mutant load is a plausible but unproven explanation.* In m.5658T>C the kidney load was low.

### Why the eye muscles?

Two explanations are supported, and they conflict in part.

- **Easier accumulation of the variant.** For m.5667G>A the threshold was the same in both muscles (74%). The authors suggest "facilitated segregation of the m.5667G>A mutation into extraocular muscle" (PMID 30962064). This is one patient.
- **Lower threshold.** In 13 patients with CPEO, those with mtDNA deletions had 41.6% COX-deficient fibres in extraocular muscle versus 13.7% in skeletal muscle. Single-fibre analysis showed a lower threshold in extraocular muscle (PMID 20164463). [CPEO-general]
- **Fibre type.** In a Twinkle-mutant mouse, type IIB extraocular fibres were selectively vulnerable (PMID 33057669). [Model organism]

### Threshold estimates for COX deficiency

| Variant | Threshold | PMID |
|---|---|---|
| m.5667G>A | 74% in both muscle types | 30962064 |
| m.5669G>A, m.5702delA | Above 80% | 32869280 |
| Moraes 1993 variants (tRNA-Asn and tRNA-Leu) | Above 90% | 8254046 |
| m.5709T>C | At least 91.9% | 22189266 |

### Checklist items
- **Mitophagy:** increased, with reduced respiration and ATP production, for m.5688T>C and m.5691G>A (PMID 38320662). These cause encephalopathy, so relevance to PEO is uncertain.
- **NAD+ metabolism:** systemic NAD+ deficiency in the child with m.5670A>G (PMID 39173541). Not tested in MT-TN PEO.
- **Immune involvement:** none found.
- **Transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial or CRISPR screens:** none found for MT-TN PEO.

### Ontology suggestions
- **GO biological process:** GO:0032543 (mitochondrial translation); GO:0006119 (oxidative phosphorylation); GO:0043039 (tRNA aminoacylation), a possible but undemonstrated contributor; GO:0000423 (mitophagy)
- **Cell types:** CL:0008002 (skeletal muscle fiber)
- **Chemicals:** CHEBI:15422 (ATP); CHEBI:15846 (NAD(+)); CHEBI:22653 (asparagine)

---

## 7. Anatomical structures affected

| Level | Structure | Evidence |
|---|---|---|
| Primary | UBERON:0001601 (extra-ocular muscle) | Direct tissue study, PMID 30962064 |
| Primary | UBERON:0001604 (levator palpebrae superioris) | Inferred from ptosis |
| Secondary | UBERON:0001134 (skeletal muscle tissue) | Deltoid and vastus lateralis biopsies, PMID 32869280 |
| Occasional | UBERON:0001103 (diaphragm) | Inferred from respiratory impairment, PMID 22189266 |
| Occasional | Kidney, nervous system | PMID 23375258; PMID 30897601 |
| Subcellular | GO:0005759 (mitochondrial matrix) | Site of mitochondrial translation (general biology) |
| Subcellular | GO:0045277 (respiratory chain complex IV) | COX deficiency across the reports |

**Laterality.** Usually bilateral. Unilateral ptosis and ophthalmoplegia "is an unusual presentation for CPEO" (PMID 29333908). [CPEO-general]

---

## 8. Temporal development

- **Onset:** Orphanet lists adolescent and adult onset ([ORPHA:663](https://www.orpha.net/en/disease/detail/663)). MT-TN cases include symptoms since childhood (PMID 32869280) and presentation at 13 (PMID 23696415).
- **Pattern:** insidious and chronic.
- **Progression:** slow over decades in isolated PEO. The two patients in PMID 32869280 were assessed at 52 and 66 after many years of symptoms. No longitudinal MT-TN study or staging system was found.
- **Remission:** none reported in MT-TN PEO.
- **Critical period:** none defined.

---

## 9. Inheritance and population

### Epidemiology
- **This disease:** prevalence is listed as unknown (Orphanet). Incidence was not found.
- **Share of PEO cases:** in 89 patients with mitochondrial PEO, point mtDNA mutations accounted for 7%, single large deletions 63% and multiple deletions 26% (PMID 32161153). MT-TN is a subset of that 7%.
- **All mtDNA disease:** "The minimum prevalence rate for mtDNA mutations was 1 in 5,000 (20 per 100,000)", which includes unaffected carriers. Clinically affected adults numbered 9.6 per 100,000 (PMID 25652200; [PMC4737121](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4737121/)).

### Inheritance
- **Formal pattern:** HP:0001427 (Mitochondrial inheritance).
- **Observed pattern for MT-TN:** predominantly sporadic. Moraes et al. found "undetectable levels in maternal relatives" (PMID 8254046). The mother's blood was negative in PMID 30897601. Maternal samples were unavailable in PMID 32869280, so transmission could not be excluded there.
- **Penetrance and expressivity:** dependent on mutant load and tissue. Expressivity is highly variable, as shown by m.5669G>A and m.5703G>A. No penetrance figure exists.
- **Germline mosaicism:** reported for mtDNA point mutations in general. One recurrence was "presumably due to germline mosaicism" (PMID 27450679).
- **Anticipation, founder effects, carrier frequency:** no evidence found. Consanguinity is not relevant to mitochondrial inheritance.

### Demographics
Both sexes are affected. Numbers are too small for a sex ratio, and no ethnic or geographic enrichment was found.

---

## 10. Diagnostics

### Recommended approach
1. **Clinical suspicion:** chronic bilateral ptosis with symmetrical limitation of eye movement, with or without exercise intolerance.
2. **mtDNA sequencing.** "Massively parallel sequencing/NGS of the mtDNA genome is the preferred methodology when testing mtDNA" (PMID 25503498). NCIT:C101293 (Next Generation Sequencing).
3. **Test muscle if blood is negative.** "Skeletal muscle or liver are preferred tissue sources for mtDNA genome sequencing when available" (PMID 25503498). This is critical for MT-TN: m.5669G>A, m.5690A>G, m.5702delA and m.5728T>C were absent from blood.
4. **Test for deletions as well**, since these are the more common cause of PEO (PMID 32161153).
5. **Test nuclear genes** (TWNK, POLG, TK2, RRM2B) if multiple deletions are found (PMID 32161153).
6. **For a novel variant, do single-fibre analysis.** Higher mutant load in COX-deficient fibres is the key pathogenicity evidence throughout the MT-TN literature.

A nuclear exome or panel without adequate mtDNA coverage can miss MT-TN variants. Chromosomal microarray, karyotype, FISH and repeat-expansion testing do not detect them. Repeat testing is useful only for the differential diagnosis.

### Tests

| Test | Findings |
|---|---|
| Muscle biopsy, NCIT:C51895 (Muscle Biopsy) | "Muscle biopsy was the most accurate test, showing mitochondrial changes in 95%" of 89 PEO cases (PMID 32161153). m.5690A>G showed 13% COX-deficient and 5% ragged-red fibres (PMID 23696415) |
| CK | Often normal (PMID 32869280) |
| Lactate | Limited sensitivity (PMID 25503498) |
| FGF21, GDF15 | In children with mitochondrial disease FGF21 had an AUC of 0.87; GDF15 was less specific (PMID 34991945). Not validated for MT-TN PEO |
| EMG | Myogenic changes in one case (PMID 30897601). Increased jitter on single-fibre EMG in m.5728T>C, mimicking myasthenia (PMID 31026515) |
| Cardiac and lung function | Baseline ECG and echocardiogram; lung function as needed (PMID 28749475) |
| Muscle MRI | Fatty infiltration of the posterior thigh and calf in the syndromic case (PMID 30897601) |

No formal diagnostic criteria specific to MT-TN PEO were found.

### Differential diagnosis

| Condition | Distinguishing feature |
|---|---|
| MONDO:0009688 (myasthenia gravis) | Fluctuating weakness and antibodies. Caution: m.5728T>C presented with fatigable ptosis, jitter and a thymic mass (PMID 31026515) |
| MONDO:0010787 (Kearns-Sayre syndrome) | Multisystem disease, usually from an mtDNA deletion; 10% of the PEO cohort (PMID 32161153) |
| MONDO:0008003 (autosomal dominant progressive external ophthalmoplegia) | Dominant family history, multiple mtDNA deletions |
| MONDO:0008116 (oculopharyngeal muscular dystrophy) | Prominent dysphagia, repeat-expansion test (general knowledge; not sourced here) |
| Congenital ptosis | Review early photographs |

**Misdiagnosis is common [CPEO-general].** In a surgical series, "78% (25/32) of patients had been initially misdiagnosed": 15 with congenital ptosis and 10 with ocular myasthenia gravis. The mean lag from first surgery to diagnosis was 6.2 years (PMID 39359531).

**Screening.** No newborn or population screening was found. A negative blood test in a relative does not exclude a muscle-restricted variant.

---

## 11. Outcome and prognosis

- **Survival:** no survival or mortality data exist for MT-TN PEO. The two best-described patients were alive at 52 and 66 (PMID 32869280).
- **Poorer outcomes** occur with childhood-onset, non-PEO MT-TN disease, including deaths in infancy and at age eight (PMID 15752774; PMID 39173541).
- **Morbidity [CPEO-general]:** visual obstruction from ptosis, diplopia, fatigue, pain, low mood and dependency (PMID 21236670).
- **Complications:** corneal exposure after ptosis surgery (PMID 11024427), respiratory impairment (PMID 22189266) and, rarely, kidney disease (PMID 23375258).
- **Recovery:** not expected on current evidence.
- **Prognostic factors:** age at onset, mutant load and extra-muscular involvement are plausible. None is validated, and bulk load is a weak guide: the 35% muscle load with m.5690A>G still caused CPEO (PMID 23696415).

---

## 12. Treatment

No disease-modifying therapy is established. A Cochrane review found "there is currently no clear evidence supporting the use of any intervention in mitochondrial disorders" (PMID 22513923, 2012).

### Surgical and ocular care [CPEO-general]

| Intervention | Outcome | Risk | PMID |
|---|---|---|---|
| Levator resection or frontalis sling | 24 eyes of 12 patients; margin-reflex distance rose from -0.54 to 2.42 mm | Exposure keratopathy in 4 eyes | 32847396 |
| Silicone-rod frontalis sling | 7 patients; "Satisfactory lid height was achieved in all patients." | Corneal erosions in 5 at one month | 18786957 |
| Ptosis repair, complications | 3 patients: "Each presented with chronic corneal ulceration." | Conservative correction advisable (my inference) | 11024427 |
| Strabismus management | 28 patients reviewed; prisms, occlusion, botulinum toxin or surgery. "maximal bilateral surgery significantly improves ocular alignment and may relieve symptoms of diplopia" | – | 20521878 |

No suitable NCIT terms were found for ptosis or strabismus surgery.

### Exercise
NCIT:C62739 (Exercise Intervention); NCIT:C15302 (Physical Therapy). A 2026 systematic review covered 15 studies and 157 patients, with only one randomised trial. Moderate aerobic and resistance training improved oxygen uptake and strength. Responses in point mutations other than m.3243A>G were "variable or adverse" (my paraphrase), so supervised training is sensible for MT-TN patients (PMID 42040635).

### Drugs

- **Elamipretide**, NCIT:C171874 (Elamipretide), CHEBI:233331 (elamipretide)
  - MMPOWER-3 (218 adults, 24 weeks) missed its primary endpoints. The six-minute walk difference was -3.2 m (95% CI -18.7 to 12.3; p=0.69) (PMID 37268435).
  - A post hoc benefit was seen in patients with nuclear replisome variants, not mtDNA variants (PMID 39574155). It therefore does not support use in MT-TN disease.
  - The follow-up phase 3 trial [NCT05162768](https://clinicaltrials.gov/study/NCT05162768) enrolled only nuclear-DNA disease. It is listed as completed, and I found no results.
- **Coenzyme Q10**, NCIT:C916 (Coenzyme Q10), CHEBI:46245 (coenzyme Q10): the Cochrane review included one 30-participant trial and found no clear evidence of benefit (PMID 22513923).
- **Niacin**, CHEBI:15940 (nicotinic acid): one child with m.5670A>G myopathy. Some metabolites normalised, but the disease progressed (PMID 39173541).

### Recruiting trials in primary mitochondrial disease
Status is from ClinicalTrials.gov at retrieval. I did not check eligibility for MT-TN.
- [NCT06451757](https://clinicaltrials.gov/study/NCT06451757): sonlicromanol, phase 3 (KHENERFIN)
- [NCT05650229](https://clinicaltrials.gov/study/NCT05650229): KL1333, phase 2

### Mitochondrial genome editing
No human MT-TN therapy was found. Preclinical work in the m.5024C>T mouse is described in Section 15.

### Supportive care [mitochondrial disease in general] (PMID 28749475)
NCIT:C15747 (Supportive Care)
- Eye examination at diagnosis and every 1–2 years.
- ECG and echocardiogram at baseline, with periodic follow-up.
- "Formal audiology testing should be performed at time of diagnosis and then every 1–2 years."
- Lung function and sleep studies as needed.
- Anaesthetic planning, and caution with aminoglycosides. Valproate is to be avoided especially in POLG disease.

**Pharmacogenomics, cell therapy, RNA therapy and immunotherapy:** no evidence found.

---

## 13. Prevention

- **Primary prevention:** none for sporadic cases. Immunisation and public-health measures have no specific role.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling)
  - If the variant is apparently de novo, "Recurrence risk is low." In four such families, prenatal tests were all negative, as were all 11 oocytes or embryos tested from a fifth mother (PMID 27450679). [mtDNA point mutations in general]
  - Counsel affected women separately. Their own transmission risk is uncertain, and muscle-only variants may not be present in the germline (inference).
  - Affected men are not expected to transmit the variant.
- **Reproductive options for women with a germline pathogenic mtDNA variant:** preimplantation testing led to 16/39 clinical pregnancies and pronuclear transfer to 8/22. After transfer, infant blood load ranged from undetectable to 16% (PMID 40673696). No MT-TN PEO use was identified.
- **Secondary prevention:** early diagnosis with muscle testing, which may avoid repeated surgery and misdiagnosis.
- **Tertiary prevention:** corneal protection after ptosis surgery, plus cardiac, respiratory and hearing surveillance.

---

## 14. Other species and natural disease

- **Orthologue:** the mouse equivalent is catalogued as MGI:102479 (HGNC cross-reference). Species: NCBITaxon:10090 (Mus musculus).
- **Conservation:** affected positions are described as "evolutionary highly conserved bases of the T and anticodon stems" (PMID 32869280).
- **Naturally occurring MT-TN disease in animals:** none found, though OMIA was not searched directly.
- **Transmission:** not applicable; the disease is not infectious.

---

## 15. Model organisms

**No animal model carrying an MT-TN variant was found.**

| Model | Type | What it shows | Limitations | PMID |
|---|---|---|---|---|
| m.5703G>A cybrids | Human osteosarcoma cells with patient mtDNA | Reduced tRNA-Asn, impaired protein synthesis and respiration | Not muscle; no tissue selectivity | 9372914 |
| m.5728A>G cybrids | Human cells with over 55% mutant mtDNA | Supports pathogenicity | Multiorgan phenotype, not PEO | 16908752 |
| m.5024C>T mouse | "a heteroplasmic pathogenic mutation in the alanine tRNA gene of mtDNA" | General model of heteroplasmic tRNA disease | Different tRNA; PEO not reported in the abstract | 27626666 |
| Twinkle-mutant mouse | Nuclear gene model | COX-deficient extraocular fibres increasing with age | Models mtDNA maintenance defects, not tRNA variants | 33057669 |

**Therapeutic use of the m.5024C>T mouse**
- Zinc-finger nucleases: "we induced specific elimination of mutant mtDNA across the heart" (PMID 30250142).
- Base editing has been tested, though the highest dose "induced severe adverse effects in vivo" (PMID 39879319).
- MitoARCUS in muscle lowered mutant load for up to 42 weeks (PMID 41445195).

These tools are sequence-specific and would need redesign for each MT-TN variant (inference).

---

## Evidence quality and gaps

| Topic | Confidence | Reason |
|---|---|---|
| MT-TN variants cause PEO | High | Multiple variants, single-fibre segregation, cybrid data |
| tRNA loss impairs translation | Moderate to high | Direct evidence mainly for m.5703G>A |
| Extraocular muscle selectivity | Moderate | Competing explanations; one MT-TN patient studied |
| Mostly sporadic | Moderate | Maternal testing often missing |
| Phenotype frequency, survival | Very low | Case reports only |
| Treatment effect in MT-TN PEO | Very low | No MT-TN-specific PEO trials |

**Items to verify before curation**
1. ClinVar, MITOMAP and ClinGen classifications and population frequencies.
2. Strand notation for m.5692 and m.5728.
3. The full text of PMID 22189266 for respiratory detail and mutant load.
4. The single-fibre values for m.5690A>G. These came from an automated extraction of the paper, not text I read directly.

---

## References

**MT-TN, human clinical**
- [7980504](https://pubmed.ncbi.nlm.nih.gov/7980504/) Seibel 1994
- [8254046](https://pubmed.ncbi.nlm.nih.gov/8254046/) Moraes 1993
- [14518831](https://pubmed.ncbi.nlm.nih.gov/14518831/) Vives-Bauza 2003
- [15564038](https://pubmed.ncbi.nlm.nih.gov/15564038/) Spinazzola 2004
- [15752774](https://pubmed.ncbi.nlm.nih.gov/15752774/) Coulbault 2005
- [16908752](https://pubmed.ncbi.nlm.nih.gov/16908752/) Meulemans 2006
- [21741368](https://pubmed.ncbi.nlm.nih.gov/21741368/) Bruno 2011
- [22189266](https://pubmed.ncbi.nlm.nih.gov/22189266/) Ronchi 2012
- [23375258](https://pubmed.ncbi.nlm.nih.gov/23375258/) m.5658T>C report, 2013
- [23696415](https://pubmed.ncbi.nlm.nih.gov/23696415/) Blakely 2013
- [30897601](https://pubmed.ncbi.nlm.nih.gov/30897601/) Fu 2019
- [30962064](https://pubmed.ncbi.nlm.nih.gov/30962064/) Schlapakow 2019
- [31026515](https://pubmed.ncbi.nlm.nih.gov/31026515/) Tarnopolsky 2019
- [32869280](https://pubmed.ncbi.nlm.nih.gov/32869280/) Visuttijai 2021
- [38320662](https://pubmed.ncbi.nlm.nih.gov/38320662/) Duan 2024
- [39173541](https://pubmed.ncbi.nlm.nih.gov/39173541/) Aaltio 2024

**In vitro and animal**
- [9372914](https://pubmed.ncbi.nlm.nih.gov/9372914/) Hao 1997
- [27626666](https://pubmed.ncbi.nlm.nih.gov/27626666/) Kauppila 2016
- [30250142](https://pubmed.ncbi.nlm.nih.gov/30250142/) Gammage 2018
- [33057669](https://pubmed.ncbi.nlm.nih.gov/33057669/) Oexner 2020
- [39879319](https://pubmed.ncbi.nlm.nih.gov/39879319/) base editing in mice, 2025
- [41445195](https://pubmed.ncbi.nlm.nih.gov/41445195/) mitoARCUS in mice, 2026

**Cohorts, trials and guidance**
- [11024427](https://pubmed.ncbi.nlm.nih.gov/11024427/) Daut 2000
- [18786957](https://pubmed.ncbi.nlm.nih.gov/18786957/) Ahn 2008
- [20164463](https://pubmed.ncbi.nlm.nih.gov/20164463/) Greaves 2010
- [20521878](https://pubmed.ncbi.nlm.nih.gov/20521878/) Tinley 2010
- [21236670](https://pubmed.ncbi.nlm.nih.gov/21236670/) Smits 2011
- [21819490](https://pubmed.ncbi.nlm.nih.gov/21819490/) Smits 2012
- [22513923](https://pubmed.ncbi.nlm.nih.gov/22513923/) Pfeffer 2012
- [25503498](https://pubmed.ncbi.nlm.nih.gov/25503498/) Parikh 2015
- [25652200](https://pubmed.ncbi.nlm.nih.gov/25652200/) adult prevalence study, 2015
- [27450679](https://pubmed.ncbi.nlm.nih.gov/27450679/) Sallevelt 2017
- [28749475](https://pubmed.ncbi.nlm.nih.gov/28749475/) Parikh 2017
- [29333908](https://pubmed.ncbi.nlm.nih.gov/29333908/) unilateral CPEO report, 2018
- [32161153](https://pubmed.ncbi.nlm.nih.gov/32161153/) Rodríguez-López 2020
- [32847396](https://pubmed.ncbi.nlm.nih.gov/32847396/) Eshaghi 2021
- [34991945](https://pubmed.ncbi.nlm.nih.gov/34991945/) Riley 2022
- [37268435](https://pubmed.ncbi.nlm.nih.gov/37268435/) Karaa 2023
- [39359531](https://pubmed.ncbi.nlm.nih.gov/39359531/) Karimi 2024
- [39574155](https://pubmed.ncbi.nlm.nih.gov/39574155/) Karaa 2024
- [40673696](https://pubmed.ncbi.nlm.nih.gov/40673696/) Hyslop 2025
- [42040635](https://pubmed.ncbi.nlm.nih.gov/42040635/) Wan 2026

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 43 |
| On topic | 20 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25503498` *(abstract only)*: "Massively parallel sequencing/NGS of the mtDNA genome is the preferred methodology when testing mtDNA"
  - Text part not found as substring: 'Massively parallel sequencing/NGS of the mtDNA genome is the preferred methodology when testing mtDNA' (note: only abstract available for PMID:25503498, full text may contain this excerpt)
- `PMID:25503498` *(abstract only)*: "Skeletal muscle or liver are preferred tissue sources for mtDNA genome sequencing when available"
  - Text part not found as substring: 'Skeletal muscle or liver are preferred tissue sources for mtDNA genome sequencing when available' (note: only abstract available for PMID:25503498, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 56 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 50 |
| Terms named correctly | 50 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:663` (3 mentions)
- `GARD:0016479` (1 mention)
- `MGI:102479` (1 mention), reported as "HGNC cross-reference"

52 of 56 terms resolved to a current term; the rest could not be looked up either way.